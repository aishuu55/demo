package com.nxtfrontier.orbitt.identity.service;

import com.nxtfrontier.orbitt.cache.SessionCacheService;
import com.nxtfrontier.orbitt.identity.dto.request.*;
import com.nxtfrontier.orbitt.identity.dto.response.AuthResponse;
import com.nxtfrontier.orbitt.identity.dto.response.UserDto;
import com.nxtfrontier.orbitt.identity.entity.AuthRecord;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.enums.KYCStatus;
import com.nxtfrontier.orbitt.identity.enums.UserRole;
import com.nxtfrontier.orbitt.identity.repository.AuthRecordRepository;
import com.nxtfrontier.orbitt.identity.repository.UserRepository;
import com.nxtfrontier.orbitt.security.JwtTokenProvider;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import com.nxtfrontier.orbitt.shared.notification.NotificationService;
import io.jsonwebtoken.Claims;
import lombok.RequiredArgsConstructor;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.Instant;
import java.util.Random;
import java.util.UUID;
import java.util.concurrent.TimeUnit;

@Service
@RequiredArgsConstructor
public class AuthService {

    private static final String REG_PREFIX   = "reg:";
    private static final String LOGIN_PREFIX = "login_otp:";
    private static final String EMAIL_PREFIX = "email_verify:";

    private final UserRepository userRepository;
    private final AuthRecordRepository authRecordRepository;
    private final PasswordEncoder passwordEncoder;
    private final JwtTokenProvider tokenProvider;
    private final SessionCacheService sessionCacheService;
    private final NotificationService notificationService;

    // ─────────────────────────────────────────────
    // BUSINESS / USER — OTP-based registration
    // ─────────────────────────────────────────────

    public String initiateRegistration(InitiateRegistrationRequest req) {
        if (userRepository.findByMobile(req.getMobile()).isPresent()) {
            throw new BusinessRuleException(ErrorCode.INVALID_STATE, "Mobile already registered");
        }

        String otp = generateOtp();
        String regToken = UUID.randomUUID().toString();

        // Store: regToken → mobile|userType|companyFirmName|otp
        String sessionVal = req.getMobile() + "|"
                + req.getUserType() + "|"
                + (req.getCompanyFirmName() != null ? req.getCompanyFirmName() : "") + "|"
                + otp;
        sessionCacheService.put(REG_PREFIX + regToken, sessionVal, 10, TimeUnit.MINUTES);

        notificationService.sendSmsOtp(req.getMobile(), otp);
        return regToken;
    }

    public void verifyMobileOtp(VerifyMobileOtpRequest req) {
        String key = REG_PREFIX + req.getRegistrationToken();
        String val = sessionCacheService.get(key);
        if (val == null) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Session expired or invalid token");
        }

        String[] parts = val.split("\\|", -1);
        String storedOtp = parts[3];
        if (!storedOtp.equals(req.getOtp())) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid OTP");
        }

        // Mark mobile as verified — append ":verified" marker
        sessionCacheService.put(key, val + ":verified", 10, TimeUnit.MINUTES);
    }

    @Transactional
    public AuthResponse completeRegistration(CompleteRegistrationRequest req) {
        String key = REG_PREFIX + req.getRegistrationToken();
        String val = sessionCacheService.get(key);

        if (val == null || !val.endsWith(":verified")) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Mobile OTP not verified");
        }
        if (userRepository.findByEmail(req.getEmail()).isPresent()) {
            throw new BusinessRuleException(ErrorCode.INVALID_STATE, "Email already registered");
        }

        String[] parts = val.split("\\|", -1);
        String mobile   = parts[0];
        String userType = parts[1];
        String firmName = parts[2];

        User user = new User();
        user.setMobile(mobile);
        user.setUserType(userType);
        user.setCompanyFirmName(firmName);
        user.setFirstName(req.getFirstName());
        user.setLastName(req.getLastName());
        user.setEmail(req.getEmail());
        user.setWebNo(req.getWebNo());
        user.setKycStatus(KYCStatus.PENDING);
        user.setUserRole("business".equalsIgnoreCase(userType) ? UserRole.BUSINESS : UserRole.USER);
        user = userRepository.save(user);

        // AuthRecord with NO password for business users
        AuthRecord authRecord = new AuthRecord();
        authRecord.setUser(user);
        authRecord.setPasswordHash(null);
        authRecordRepository.save(authRecord);

        // Clean up registration session
        sessionCacheService.delete(key);

        // Trigger async email verification (non-blocking)
        sendEmailVerificationLink(user.getEmail(), user.getUserId());

        return issueTokens(authRecord);
    }

    // ─────────────────────────────────────────────
    // BUSINESS / USER — OTP-based login
    // ─────────────────────────────────────────────

    public void initiateOtpLogin(MobileLoginRequest req) {
        userRepository.findByMobile(req.getMobile())
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Mobile not registered"));

        String otp = generateOtp();
        sessionCacheService.put(LOGIN_PREFIX + req.getMobile(), otp, 5, TimeUnit.MINUTES);
        notificationService.sendSmsOtp(req.getMobile(), otp);
    }

    @Transactional
    public AuthResponse verifyOtpLogin(VerifyMobileLoginRequest req) {
        String key = LOGIN_PREFIX + req.getMobile();
        String storedOtp = sessionCacheService.get(key);

        if (storedOtp == null || !storedOtp.equals(req.getOtp())) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid or expired OTP");
        }

        User user = userRepository.findByMobile(req.getMobile())
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "User not found"));

        AuthRecord authRecord = authRecordRepository.findByUser_UserId(user.getUserId())
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Auth record not found"));

        authRecord.setLastLogin(Instant.now());
        authRecordRepository.save(authRecord);
        sessionCacheService.delete(key);

        return issueTokens(authRecord);
    }

    // ─────────────────────────────────────────────
    // ADMIN / ARBITRATOR — Password-based login
    // ─────────────────────────────────────────────

    @Transactional
    public AuthResponse adminLogin(LoginRequest req) {
        AuthRecord authRecord = authRecordRepository.findByUser_Email(req.getEmail())
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid credentials"));

        UserRole role = authRecord.getUser().getUserRole();
        if (role != UserRole.ADMIN && role != UserRole.ARBITRATOR) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Use OTP login for business accounts");
        }
        if (authRecord.getPasswordHash() == null ||
                !passwordEncoder.matches(req.getPassword(), authRecord.getPasswordHash())) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid credentials");
        }

        authRecord.setLastLogin(Instant.now());
        authRecordRepository.save(authRecord);
        return issueTokens(authRecord);
    }

    // ─────────────────────────────────────────────
    // EMAIL VERIFICATION
    // ─────────────────────────────────────────────

    private void sendEmailVerificationLink(String email, UUID userId) {
        String token = UUID.randomUUID().toString();
        sessionCacheService.put(EMAIL_PREFIX + token, userId.toString(), 24, TimeUnit.HOURS);
        notificationService.sendEmailVerificationLink(email, token);
    }

    @Transactional
    public void verifyEmail(String token) {
        String val = sessionCacheService.get(EMAIL_PREFIX + token);
        if (val == null) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Link expired or invalid");
        }

        UUID userId = UUID.fromString(val);
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "User not found"));

        user.setEmailVerified(true); // add this field to User entity
        userRepository.save(user);
        sessionCacheService.delete(EMAIL_PREFIX + token);
    }

    public void resendEmailVerification(UUID userId) {
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "User not found"));
        if (Boolean.TRUE.equals(user.isEmailVerified())) {
            throw new BusinessRuleException(ErrorCode.INVALID_STATE, "Email already verified");
        }
        sendEmailVerificationLink(user.getEmail(), userId);
    }

    // ─────────────────────────────────────────────
    // TOKEN MANAGEMENT
    // ─────────────────────────────────────────────

    @Transactional
    public AuthResponse refresh(RefreshTokenRequest req) {
        if (!tokenProvider.validateToken(req.getRefreshToken())) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid refresh token");
        }

        Claims claims = tokenProvider.getClaims(req.getRefreshToken());
        UUID userId = UUID.fromString(claims.get("userId", String.class));
        int tokenVersion = claims.get("tokenVersion", Integer.class);

        AuthRecord authRecord = authRecordRepository.findByUser_UserId(userId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.UNAUTHORIZED, "User not found"));

        if (authRecord.getTokenVersion() != tokenVersion) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Token revoked");
        }
        return issueTokens(authRecord);
    }

    @Transactional
    public void logout(UUID userId) {
        AuthRecord authRecord = authRecordRepository.findByUser_UserId(userId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Auth record not found"));
        authRecord.setTokenVersion(authRecord.getTokenVersion() + 1);
        authRecordRepository.save(authRecord);
    }

    // ─────────────────────────────────────────────
    // ADMIN PASSWORD RESET (unchanged logic, kept)
    // ─────────────────────────────────────────────

    public void initiatePasswordReset(String email) {
        if (userRepository.findByEmail(email).isEmpty()) return; // silent — no enumeration

        String otp = generateOtp();
        sessionCacheService.put("otp:" + email, otp, 15, TimeUnit.MINUTES);
        notificationService.sendEmailOtp(email, otp);
    }

    @Transactional
    public void resetPassword(String email, String otp, String newPassword) {
        String cachedOtp = sessionCacheService.get("otp:" + email);
        if (cachedOtp == null || !cachedOtp.equals(otp)) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid or expired OTP");
        }

        AuthRecord authRecord = authRecordRepository.findByUser_Email(email)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "User not found"));

        authRecord.setPasswordHash(passwordEncoder.encode(newPassword));
        authRecord.setTokenVersion(authRecord.getTokenVersion() + 1);
        authRecordRepository.save(authRecord);
        sessionCacheService.delete("otp:" + email);
    }

    // ─────────────────────────────────────────────
    // HELPERS
    // ─────────────────────────────────────────────

    private AuthResponse issueTokens(AuthRecord authRecord) {
        User user = authRecord.getUser();
        String access = tokenProvider.generateAccessToken(
                user.getEmail(), user.getUserId(),
                user.getUserRole().name(), authRecord.getTokenVersion());
        String refresh = tokenProvider.generateRefreshToken(
                user.getEmail(), user.getUserId(), authRecord.getTokenVersion());
        return new AuthResponse(access, refresh);
    }

    private String generateOtp() {
        return String.format("%06d", new Random().nextInt(1_000_000));
    }
}