package com.nxtfrontier.orbitt.identity.controller;

import com.nxtfrontier.orbitt.identity.dto.request.*;
import com.nxtfrontier.orbitt.identity.dto.response.AuthResponse;
import com.nxtfrontier.orbitt.identity.dto.response.UserDto;
import com.nxtfrontier.orbitt.identity.service.AuthService;
import com.nxtfrontier.orbitt.identity.service.UserService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import com.nxtfrontier.orbitt.security.JwtTokenProvider;
import io.jsonwebtoken.Claims;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.UUID;

@RestController
@RequestMapping("/api/v1/auth")
@RequiredArgsConstructor
public class AuthController {

    private final AuthService authService;
    private final UserService userService;
    private final JwtTokenProvider tokenProvider;

    // ─────────────────────────────────────────────────────────────────
    // BUSINESS / USER — OTP-based registration (3 steps)
    // ─────────────────────────────────────────────────────────────────

    @PostMapping("/register/initiate")
    public ApiResponse<String> initiateRegistration(
            @Valid @RequestBody InitiateRegistrationRequest request) {
        String regToken = authService.initiateRegistration(request);
        return ApiResponse.success(regToken);
    }

    @PostMapping("/register/verify-mobile")
    public ApiResponse<String> verifyMobileOtp(
            @Valid @RequestBody VerifyMobileOtpRequest request) {
        authService.verifyMobileOtp(request);
        return ApiResponse.success("Mobile verified successfully");
    }

    @PostMapping("/register/complete")
    public ApiResponse<AuthResponse> completeRegistration(
            @Valid @RequestBody CompleteRegistrationRequest request) {
        return ApiResponse.success(authService.completeRegistration(request));
    }

    // ─────────────────────────────────────────────────────────────────
    // BUSINESS / USER — OTP-based login
    // ─────────────────────────────────────────────────────────────────

    @PostMapping("/login/otp/send")
    public ApiResponse<String> sendLoginOtp(
            @Valid @RequestBody MobileLoginRequest request) {
        authService.initiateOtpLogin(request);
        return ApiResponse.success("OTP sent");
    }

    @PostMapping("/login/otp/verify")
    public ApiResponse<AuthResponse> verifyLoginOtp(
            @Valid @RequestBody VerifyMobileLoginRequest request) {
        return ApiResponse.success(authService.verifyOtpLogin(request));
    }

    // ─────────────────────────────────────────────────────────────────
    // ADMIN / ARBITRATOR — Password-based login
    // ─────────────────────────────────────────────────────────────────

    @PostMapping("/login")
    public ApiResponse<AuthResponse> adminLogin(
            @Valid @RequestBody LoginRequest request) {
        return ApiResponse.success(authService.adminLogin(request));
    }

    // ─────────────────────────────────────────────────────────────────
    // ADMIN / ARBITRATOR — Registration (internal use)
    // ─────────────────────────────────────────────────────────────────

    @PostMapping("/register")
    public ApiResponse<UserDto> adminRegister(
            @Valid @RequestBody RegisterRequest request) {
        return ApiResponse.success(userService.register(request));
    }

    // ─────────────────────────────────────────────────────────────────
    // EMAIL VERIFICATION
    // ─────────────────────────────────────────────────────────────────

    @GetMapping("/email/verify")
    public ApiResponse<String> verifyEmail(@RequestParam String token) {
        authService.verifyEmail(token);
        return ApiResponse.success("Email verified successfully");
    }

    @PostMapping("/email/resend")
    public ApiResponse<String> resendEmailVerification(HttpServletRequest request) {
        UUID userId = extractUserIdFromRequest(request);
        authService.resendEmailVerification(userId);
        return ApiResponse.success("Verification email sent");
    }

    // ─────────────────────────────────────────────────────────────────
    // TOKEN MANAGEMENT
    // ─────────────────────────────────────────────────────────────────

    @PostMapping("/refresh")
    public ApiResponse<AuthResponse> refresh(
            @Valid @RequestBody RefreshTokenRequest request) {
        return ApiResponse.success(authService.refresh(request));
    }

    @PostMapping("/logout")
    public ApiResponse<String> logout(HttpServletRequest request) {
        UUID userId = extractUserIdFromRequest(request);
        if (userId == null) {
            return ApiResponse.error("Not authenticated");
        }
        authService.logout(userId);
        return ApiResponse.success("Logged out successfully");
    }

    // ─────────────────────────────────────────────────────────────────
    // PASSWORD RESET — Admin/Arbitrator only
    // ─────────────────────────────────────────────────────────────────

    @PostMapping("/forgot-password")
    public ApiResponse<String> forgotPassword(
            @Valid @RequestBody EmailRequest request) {
        authService.initiatePasswordReset(request.getEmail());
        return ApiResponse.success("OTP sent if email exists");
    }

    @PostMapping("/reset-password")
    public ApiResponse<String> resetPassword(
            @Valid @RequestBody ResetPasswordRequest request) {
        authService.resetPassword(
                request.getEmail(), request.getOtp(), request.getNewPassword());
        return ApiResponse.success("Password reset successful");
    }

    // ─────────────────────────────────────────────────────────────────
    // HELPER
    // ─────────────────────────────────────────────────────────────────

    private UUID extractUserIdFromRequest(HttpServletRequest request) {
        String bearer = request.getHeader("Authorization");
        if (bearer != null && bearer.startsWith("Bearer ")) {
            String token = bearer.substring(7);
            if (tokenProvider.validateToken(token)) {
                Claims claims = tokenProvider.getClaims(token);
                return UUID.fromString(claims.get("userId", String.class));
            }
        }
        return null;
    }
}