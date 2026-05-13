import os

base_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/java/com/nxtfrontier/orbitt"
resources_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/resources"

files = {
    # --- UPDATE FLYWAY SCRIPT EXACTLY AS PER LLD CLASS DIAGRAM ---
    f"{resources_path}/db/migration/V1__create_all_tables.sql": """
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    full_name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    mobile VARCHAR(20) UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL,
    user_type VARCHAR(50) NOT NULL,
    kyc_status VARCHAR(50) DEFAULT 'PENDING',
    trust_score DOUBLE PRECISION DEFAULT 0.0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE auth_token (
    token_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id),
    access_token TEXT NOT NULL,
    refresh_token TEXT NOT NULL,
    access_expires_at TIMESTAMP NOT NULL,
    refresh_expires_at TIMESTAMP NOT NULL,
    is_revoked BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE kyc_record (
    kyc_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id),
    document_type VARCHAR(50) NOT NULL,
    document_number VARCHAR(100) NOT NULL,
    document_url VARCHAR(500) NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'PENDING',
    reviewed_by UUID REFERENCES users(id),
    submitted_at TIMESTAMP NOT NULL DEFAULT NOW(),
    verified_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE contracts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    buyer_id UUID NOT NULL REFERENCES users(id),
    seller_id UUID NOT NULL REFERENCES users(id),
    total_amount DECIMAL(15,2) NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'DRAFT',
    signed_by_buyer BOOLEAN DEFAULT FALSE,
    signed_by_seller BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE escrow_account (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    contract_id UUID NOT NULL REFERENCES contracts(id),
    total_amount DECIMAL(15,2) NOT NULL,
    balance DECIMAL(15,2) NOT NULL DEFAULT 0.00,
    status VARCHAR(50) NOT NULL DEFAULT 'UNFUNDED',
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);
""",

    # --- ENUMS (STRICTLY FROM CLASS DIAGRAM) ---
    f"{base_path}/identity/enums/UserRole.java": "package com.nxtfrontier.orbitt.identity.enums; public enum UserRole { USER, BUSINESS, ARBITRATOR, ADMIN }",
    f"{base_path}/identity/enums/UserType.java": "package com.nxtfrontier.orbitt.identity.enums; public enum UserType { INDIVIDUAL, BUSINESS, ARBITRATOR }",
    f"{base_path}/identity/enums/KYCStatus.java": "package com.nxtfrontier.orbitt.identity.enums; public enum KYCStatus { PENDING, UNDER_REVIEW, VERIFIED, REJECTED }",
    f"{base_path}/identity/enums/DocType.java": "package com.nxtfrontier.orbitt.identity.enums; public enum DocType { AADHAAR, PAN, GSTIN, TRADE_LICENCE }",

    # --- USER ENTITY ---
    f"{base_path}/identity/entity/User.java": """package com.nxtfrontier.orbitt.identity.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.identity.enums.UserRole;
import com.nxtfrontier.orbitt.identity.enums.UserType;
import com.nxtfrontier.orbitt.identity.enums.KYCStatus;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

@Entity @Table(name = "users")
@Getter @Setter
public class User extends BaseEntity {
    @Column(nullable = false) private String fullName;
    @Column(unique = true, nullable = false) private String email;
    @Column(unique = true) private String mobile;
    @Column(nullable = false) private String passwordHash;
    @Enumerated(EnumType.STRING) private UserRole role;
    @Enumerated(EnumType.STRING) private UserType userType;
    @Enumerated(EnumType.STRING) private KYCStatus kycStatus;
    private Double trustScore;
    private boolean isActive;
}
""",
    f"{base_path}/identity/repository/UserRepository.java": """package com.nxtfrontier.orbitt.identity.repository;
import com.nxtfrontier.orbitt.identity.entity.User;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.UUID;
public interface UserRepository extends JpaRepository<User, UUID> {
    Optional<User> findByEmail(String email);
    Optional<User> findByMobile(String mobile);
}
""",

    # --- AUTHTOKEN ENTITY ---
    f"{base_path}/identity/entity/AuthToken.java": """package com.nxtfrontier.orbitt.identity.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.time.LocalDateTime;
import java.util.UUID;

@Entity @Table(name = "auth_token")
@Getter @Setter
public class AuthToken extends BaseEntity {
    @Id @GeneratedValue(strategy = GenerationType.UUID)
    @Column(name = "token_id")
    private UUID tokenId;
    
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "user_id")
    private User user;
    
    @Column(columnDefinition = "TEXT") private String accessToken;
    @Column(columnDefinition = "TEXT") private String refreshToken;
    
    private LocalDateTime accessExpiresAt;
    private LocalDateTime refreshExpiresAt;
    private boolean isRevoked;
}
""",
    f"{base_path}/identity/repository/AuthTokenRepository.java": """package com.nxtfrontier.orbitt.identity.repository;
import com.nxtfrontier.orbitt.identity.entity.AuthToken;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.UUID;
public interface AuthTokenRepository extends JpaRepository<AuthToken, UUID> {
    Optional<AuthToken> findByAccessToken(String accessToken);
    Optional<AuthToken> findByRefreshToken(String refreshToken);
}
""",

    # --- KYCRECORD ENTITY ---
    f"{base_path}/identity/entity/KYCRecord.java": """package com.nxtfrontier.orbitt.identity.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.identity.enums.DocType;
import com.nxtfrontier.orbitt.identity.enums.KYCStatus;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.time.LocalDateTime;
import java.util.UUID;

@Entity @Table(name = "kyc_record")
@Getter @Setter
public class KYCRecord extends BaseEntity {
    @Id @GeneratedValue(strategy = GenerationType.UUID)
    @Column(name = "kyc_id")
    private UUID kycId;
    
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "user_id")
    private User user;
    
    @Enumerated(EnumType.STRING) private DocType documentType;
    private String documentNumber;
    private String documentUrl;
    @Enumerated(EnumType.STRING) private KYCStatus status;
    private UUID reviewedBy;
    private LocalDateTime submittedAt;
    private LocalDateTime verifiedAt;
}
""",
    f"{base_path}/identity/repository/KYCRecordRepository.java": """package com.nxtfrontier.orbitt.identity.repository;
import com.nxtfrontier.orbitt.identity.entity.KYCRecord;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.UUID;
public interface KYCRecordRepository extends JpaRepository<KYCRecord, UUID> {}
""",

    # --- AUTH DTOs (Updated with mobile and fullName) ---
    f"{base_path}/identity/dto/request/RegisterRequest.java": """package com.nxtfrontier.orbitt.identity.dto.request;
import lombok.Data;
import jakarta.validation.constraints.NotNull;
@Data public class RegisterRequest { 
    @NotNull private String fullName; 
    @NotNull private String email; 
    @NotNull private String mobile; 
    @NotNull private String password; 
    @NotNull private String userType; // INDIVIDUAL, BUSINESS, ARBITRATOR
}
""",

    # --- AUTH SERVICE ---
    f"{base_path}/identity/service/AuthService.java": """package com.nxtfrontier.orbitt.identity.service;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.entity.AuthToken;
import com.nxtfrontier.orbitt.identity.repository.UserRepository;
import com.nxtfrontier.orbitt.identity.repository.AuthTokenRepository;
import com.nxtfrontier.orbitt.identity.dto.request.RegisterRequest;
import com.nxtfrontier.orbitt.identity.dto.request.LoginRequest;
import com.nxtfrontier.orbitt.identity.dto.request.RefreshTokenRequest;
import com.nxtfrontier.orbitt.identity.dto.response.AuthResponse;
import com.nxtfrontier.orbitt.security.JwtTokenProvider;
import com.nxtfrontier.orbitt.identity.enums.UserRole;
import com.nxtfrontier.orbitt.identity.enums.UserType;
import com.nxtfrontier.orbitt.identity.enums.KYCStatus;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.time.LocalDateTime;

@Service @RequiredArgsConstructor
public class AuthService {
    private final UserRepository userRepository;
    private final AuthTokenRepository tokenRepository;
    private final PasswordEncoder passwordEncoder;
    private final JwtTokenProvider tokenProvider;

    @Transactional
    public AuthResponse register(RegisterRequest req) {
        if (userRepository.findByEmail(req.getEmail()).isPresent()) throw new BusinessRuleException(ErrorCode.INVALID_STATE, "Email already exists");
        if (userRepository.findByMobile(req.getMobile()).isPresent()) throw new BusinessRuleException(ErrorCode.INVALID_STATE, "Mobile already exists");

        User user = new User();
        user.setFullName(req.getFullName());
        user.setEmail(req.getEmail());
        user.setMobile(req.getMobile());
        user.setPasswordHash(passwordEncoder.encode(req.getPassword()));
        user.setRole(UserRole.USER);
        user.setUserType(UserType.valueOf(req.getUserType().toUpperCase()));
        user.setKycStatus(KYCStatus.PENDING);
        user.setTrustScore(0.0);
        user.setActive(true);
        user = userRepository.save(user);
        
        return issueToken(user);
    }

    @Transactional
    public AuthResponse login(LoginRequest req) {
        User user = userRepository.findByEmail(req.getEmail())
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid credentials"));
            
        if (!passwordEncoder.matches(req.getPassword(), user.getPasswordHash())) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid credentials");
        }
        if (!user.isActive()) throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Account deactivated");
        
        return issueToken(user);
    }
    
    @Transactional
    public AuthResponse refresh(RefreshTokenRequest req) {
        AuthToken token = tokenRepository.findByRefreshToken(req.getRefreshToken())
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid refresh token"));
            
        if (token.isRevoked() || token.getRefreshExpiresAt().isBefore(LocalDateTime.now())) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Token expired or revoked");
        }
        
        token.setRevoked(true); // Revoke old token family
        tokenRepository.save(token);
        
        return issueToken(token.getUser());
    }
    
    @Transactional
    public void logout(String accessToken) {
        tokenRepository.findByAccessToken(accessToken).ifPresent(t -> {
            t.setRevoked(true);
            tokenRepository.save(t);
        });
    }

    private AuthResponse issueToken(User user) {
        String accessToken = tokenProvider.generateAccessToken(user.getEmail(), user.getId(), user.getRole().name());
        String refreshToken = tokenProvider.generateRefreshToken(user.getEmail());
        
        AuthToken authTkn = new AuthToken();
        authTkn.setUser(user);
        authTkn.setAccessToken(accessToken);
        authTkn.setRefreshToken(refreshToken);
        authTkn.setAccessExpiresAt(LocalDateTime.now().plusHours(24));
        authTkn.setRefreshExpiresAt(LocalDateTime.now().plusDays(7));
        authTkn.setRevoked(false);
        tokenRepository.save(authTkn);
        
        return new AuthResponse(accessToken, refreshToken);
    }
}
""",

    # --- UPDATE JWT TOKEN PROVIDER ---
    f"{base_path}/security/JwtTokenProvider.java": """package com.nxtfrontier.orbitt.security;
import io.jsonwebtoken.Claims;
import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.SignatureAlgorithm;
import io.jsonwebtoken.security.Keys;
import org.springframework.stereotype.Component;
import java.security.Key;
import java.util.Date;
import java.util.UUID;

@Component
public class JwtTokenProvider {
    private final Key key = Keys.secretKeyFor(SignatureAlgorithm.HS256);
    private final long accessExpiration = 86400000; // 24h

    public String generateAccessToken(String email, UUID userId, String role) {
        Date now = new Date();
        return Jwts.builder()
                .setSubject(email)
                .claim("userId", userId.toString())
                .claim("role", role)
                .setIssuedAt(now)
                .setExpiration(new Date(now.getTime() + accessExpiration))
                .signWith(key)
                .compact();
    }
    
    public String generateRefreshToken(String email) {
        return Jwts.builder()
                .setSubject(email)
                .setIssuedAt(new Date())
                .setExpiration(new Date(System.currentTimeMillis() + 604800000))
                .signWith(key)
                .compact();
    }

    public boolean validateToken(String token) {
        try { Jwts.parser().setSigningKey(key).build().parseClaimsJws(token); return true; }
        catch (Exception ex) { return false; }
    }
    
    public Claims getClaims(String token) {
        return Jwts.parser().setSigningKey(key).build().parseClaimsJws(token).getBody();
    }
}
""",

    # --- UPDATE JWT FILTER TO CHECK DB ---
    f"{base_path}/security/JwtAuthenticationFilter.java": """package com.nxtfrontier.orbitt.security;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.entity.AuthToken;
import com.nxtfrontier.orbitt.identity.repository.AuthTokenRepository;
import io.jsonwebtoken.Claims;
import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import lombok.RequiredArgsConstructor;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.authority.SimpleGrantedAuthority;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Component;
import org.springframework.web.filter.OncePerRequestFilter;
import java.io.IOException;
import java.util.Collections;
import java.util.Optional;

@Component @RequiredArgsConstructor
public class JwtAuthenticationFilter extends OncePerRequestFilter {
    private final JwtTokenProvider tokenProvider;
    private final AuthTokenRepository tokenRepository;

    @Override
    protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, FilterChain filterChain) throws ServletException, IOException {
        String path = request.getRequestURI();
        if (path.startsWith("/auth/")) {
            filterChain.doFilter(request, response);
            return;
        }

        String bearerToken = request.getHeader("Authorization");
        if (bearerToken != null && bearerToken.startsWith("Bearer ")) {
            String jwt = bearerToken.substring(7);
            if (tokenProvider.validateToken(jwt)) {
                // Strictly checking AuthToken table as per LLD
                Optional<AuthToken> tokenOpt = tokenRepository.findByAccessToken(jwt);
                if (tokenOpt.isPresent() && !tokenOpt.get().isRevoked()) {
                    User user = tokenOpt.get().getUser();
                    if (user.isActive()) {
                        UsernamePasswordAuthenticationToken auth = new UsernamePasswordAuthenticationToken(
                            user, null, Collections.singletonList(new SimpleGrantedAuthority("ROLE_" + user.getRole().name()))
                        );
                        SecurityContextHolder.getContext().setAuthentication(auth);
                    }
                }
            }
        }
        filterChain.doFilter(request, response);
    }
}
""",

    # --- KYC CONTROLLER (UPDATE FOR LOGOUT & SUBMIT) ---
    f"{base_path}/identity/controller/AuthController.java": """package com.nxtfrontier.orbitt.identity.controller;
import com.nxtfrontier.orbitt.identity.dto.request.RegisterRequest;
import com.nxtfrontier.orbitt.identity.dto.request.LoginRequest;
import com.nxtfrontier.orbitt.identity.dto.request.RefreshTokenRequest;
import com.nxtfrontier.orbitt.identity.dto.response.AuthResponse;
import com.nxtfrontier.orbitt.identity.service.AuthService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController @RequestMapping("/auth") @RequiredArgsConstructor
public class AuthController {
    private final AuthService authService;

    @PostMapping("/register")
    public ApiResponse<AuthResponse> register(@Valid @RequestBody RegisterRequest request) {
        return ApiResponse.success(authService.register(request));
    }
    @PostMapping("/login")
    public ApiResponse<AuthResponse> login(@Valid @RequestBody LoginRequest request) {
        return ApiResponse.success(authService.login(request));
    }
    @PostMapping("/refresh")
    public ApiResponse<AuthResponse> refresh(@Valid @RequestBody RefreshTokenRequest request) {
        return ApiResponse.success(authService.refresh(request));
    }
    @PostMapping("/logout")
    public ApiResponse<String> logout(HttpServletRequest request) {
        String bearer = request.getHeader("Authorization");
        if (bearer != null && bearer.startsWith("Bearer ")) {
            authService.logout(bearer.substring(7));
            return ApiResponse.success("Logged out successfully");
        }
        return ApiResponse.error("Not authenticated");
    }
}
""",

    # --- KYC DTO AND SERVICE ---
    f"{base_path}/identity/dto/request/KycSubmitRequest.java": """package com.nxtfrontier.orbitt.identity.dto.request;
import lombok.Data;
import jakarta.validation.constraints.NotNull;
@Data public class KycSubmitRequest {
    @NotNull private String documentType; // AADHAAR, PAN, GSTIN
    @NotNull private String documentNumber;
}
""",
    f"{base_path}/identity/service/KycService.java": """package com.nxtfrontier.orbitt.identity.service;
import com.nxtfrontier.orbitt.identity.entity.KYCRecord;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.repository.KYCRecordRepository;
import com.nxtfrontier.orbitt.identity.repository.UserRepository;
import com.nxtfrontier.orbitt.storage.S3StorageService;
import com.nxtfrontier.orbitt.identity.enums.DocType;
import com.nxtfrontier.orbitt.identity.enums.KYCStatus;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;
import java.time.LocalDateTime;
import java.util.UUID;

@Service @RequiredArgsConstructor
public class KycService {
    private final KYCRecordRepository kycRepository;
    private final UserRepository userRepository;
    private final S3StorageService s3StorageService;

    @Transactional
    public KYCRecord submitKyc(UUID userId, String documentType, String documentNumber, MultipartFile file) {
        String s3Url = s3StorageService.uploadDocument(file, userId);
        
        User user = userRepository.findById(userId).orElseThrow();
        user.setKycStatus(KYCStatus.UNDER_REVIEW);
        userRepository.save(user);

        KYCRecord record = new KYCRecord();
        record.setUser(user);
        record.setDocumentType(DocType.valueOf(documentType));
        record.setDocumentNumber(documentNumber);
        record.setDocumentUrl(s3Url);
        record.setStatus(KYCStatus.PENDING);
        record.setSubmittedAt(LocalDateTime.now());
        return kycRepository.save(record);
    }

    @Transactional
    public void verifyKyc(UUID kycId, UUID adminId, boolean approved, String reason) {
        KYCRecord record = kycRepository.findById(kycId)
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "KYC Record not found"));
            
        record.setStatus(approved ? KYCStatus.VERIFIED : KYCStatus.REJECTED);
        record.setReviewedBy(adminId);
        record.setVerifiedAt(LocalDateTime.now());
        kycRepository.save(record);
        
        if (approved) {
            User user = record.getUser();
            user.setKycStatus(KYCStatus.VERIFIED);
            userRepository.save(user);
        }
    }
}
""",

    # --- KYC CONTROLLER ---
    f"{base_path}/identity/controller/KycController.java": """package com.nxtfrontier.orbitt.identity.controller;
import com.nxtfrontier.orbitt.identity.dto.request.KycVerifyRequest;
import com.nxtfrontier.orbitt.identity.entity.KYCRecord;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.service.KycService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import lombok.RequiredArgsConstructor;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import java.util.UUID;

@RestController @RequestMapping("/kyc") @RequiredArgsConstructor
public class KycController {
    private final KycService kycService;

    @PostMapping("/submit")
    public ApiResponse<KYCRecord> submitKyc(
            @RequestParam("documentType") String documentType,
            @RequestParam("documentNumber") String documentNumber,
            @RequestParam("file") MultipartFile file,
            Authentication authentication) {
        User user = (User) authentication.getPrincipal();
        return ApiResponse.success(kycService.submitKyc(user.getId(), documentType, documentNumber, file));
    }

    @PostMapping("/{id}/verify")
    public ApiResponse<String> verifyKyc(@PathVariable UUID id, @RequestBody KycVerifyRequest request, Authentication auth) {
        User admin = (User) auth.getPrincipal();
        kycService.verifyKyc(id, admin.getId(), request.isApproved(), request.getReason());
        return ApiResponse.success("KYC " + (request.isApproved() ? "approved" : "rejected"));
    }
}
"""
}

for path in files.keys():
    dir_path = os.path.dirname(path)
    os.makedirs(dir_path, exist_ok=True)
    with open(path, "w") as f:
        f.write(files[path])

print("Generated strict LLD classes for Sprint 1")
