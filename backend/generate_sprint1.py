import os

base_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/java/com/nxtfrontier/orbitt"
resources_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/resources"

files = {
    # --- UPDATE FLYWAY SCRIPT FOR SPRINT 1 ---
    f"{resources_path}/db/migration/V1__create_all_tables.sql": """
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    company_name VARCHAR(255),
    phone_number VARCHAR(20),
    kyc_status VARCHAR(50) DEFAULT 'PENDING',
    role VARCHAR(50) NOT NULL,
    type VARCHAR(50) NOT NULL,
    token_version INT NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE kyc_record (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id),
    document_type VARCHAR(50) NOT NULL,
    s3_url VARCHAR(500) NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'PENDING',
    rejection_reason VARCHAR(500),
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

CREATE TABLE milestones (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    contract_id UUID NOT NULL REFERENCES contracts(id),
    sequence_order INT NOT NULL,
    amount DECIMAL(15,2) NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'PENDING',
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

CREATE TABLE dispute_case (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    contract_id UUID NOT NULL REFERENCES contracts(id),
    assigned_arbitrator_id UUID REFERENCES users(id),
    status VARCHAR(50) NOT NULL DEFAULT 'OPEN',
    outcome VARCHAR(50),
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE reputation_score (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id),
    score_value INT NOT NULL DEFAULT 50,
    tier VARCHAR(50) NOT NULL DEFAULT 'SILVER',
    signal_type VARCHAR(100),
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE assets (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    owner_id UUID NOT NULL REFERENCES users(id),
    type VARCHAR(100) NOT NULL,
    valuation_amount DECIMAL(15,2) NOT NULL,
    condition VARCHAR(255),
    status VARCHAR(50) NOT NULL DEFAULT 'AVAILABLE',
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);
""",

    # --- UPDATE USER ENTITY ---
    f"{base_path}/identity/entity/User.java": """package com.nxtfrontier.orbitt.identity.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.shared.enums.UserRole;
import com.nxtfrontier.orbitt.shared.enums.UserType;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

@Entity @Table(name = "users")
@Getter @Setter
public class User extends BaseEntity {
    @Column(unique = true, nullable = false) private String email;
    @Column(nullable = false) private String passwordHash;
    private String companyName;
    private String phoneNumber;
    private String kycStatus;
    private Integer tokenVersion = 0;
    @Enumerated(EnumType.STRING) private UserRole role;
    @Enumerated(EnumType.STRING) private UserType type;
}
""",

    # --- KYC RECORD ENTITY ---
    f"{base_path}/identity/entity/KycRecord.java": """package com.nxtfrontier.orbitt.identity.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.util.UUID;

@Entity @Table(name = "kyc_record")
@Getter @Setter
public class KycRecord extends BaseEntity {
    private UUID userId;
    private String documentType;
    private String s3Url;
    private String status;
    private String rejectionReason;
}
""",
    f"{base_path}/identity/repository/KycRecordRepository.java": """package com.nxtfrontier.orbitt.identity.repository;
import com.nxtfrontier.orbitt.identity.entity.KycRecord;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.UUID;
public interface KycRecordRepository extends JpaRepository<KycRecord, UUID> {
    Optional<KycRecord> findTopByUserIdOrderByCreatedAtDesc(UUID userId);
}
""",

    # --- CACHING FOR SESSIONS ---
    f"{base_path}/cache/SessionCacheService.java": """package com.nxtfrontier.orbitt.cache;
import lombok.RequiredArgsConstructor;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.stereotype.Service;
import java.util.concurrent.TimeUnit;
import java.util.UUID;

@Service @RequiredArgsConstructor
public class SessionCacheService {
    private final StringRedisTemplate redisTemplate;
    
    public void createSession(UUID userId, String refreshToken, long durationMs) {
        redisTemplate.opsForValue().set("session:refresh:" + userId, refreshToken, durationMs, TimeUnit.MILLISECONDS);
    }
    
    public boolean validateSession(UUID userId, String refreshToken) {
        String stored = redisTemplate.opsForValue().get("session:refresh:" + userId);
        return refreshToken.equals(stored);
    }
    
    public void flushSession(UUID userId) {
        redisTemplate.delete("session:refresh:" + userId);
    }
}
""",

    # --- JWT TOKEN PROVIDER UPDATED ---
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
    private final long accessExpiration = 86400000; // 24 hours
    private final long refreshExpiration = 604800000; // 7 days

    public String generateAccessToken(String email, UUID userId, int tokenVersion, String role) {
        Date now = new Date();
        return Jwts.builder()
                .setSubject(email)
                .claim("userId", userId.toString())
                .claim("tokenVersion", tokenVersion)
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
                .setExpiration(new Date(System.currentTimeMillis() + refreshExpiration))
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

    # --- SECURITY EXCEPTION HANDLER ---
    f"{base_path}/security/JwtAuthenticationEntryPoint.java": """package com.nxtfrontier.orbitt.security;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.security.core.AuthenticationException;
import org.springframework.security.web.AuthenticationEntryPoint;
import org.springframework.stereotype.Component;
import java.io.IOException;

@Component
public class JwtAuthenticationEntryPoint implements AuthenticationEntryPoint {
    @Override
    public void commence(HttpServletRequest request, HttpServletResponse response, AuthenticationException authException) throws IOException {
        response.setContentType("application/json");
        response.setStatus(HttpServletResponse.SC_UNAUTHORIZED);
        response.getWriter().write("{\\"success\\": false, \\"error\\": \\"UNAUTHORIZED\\"}");
    }
}
""",

    # --- JWT AUTH FILTER ---
    f"{base_path}/security/JwtAuthenticationFilter.java": """package com.nxtfrontier.orbitt.security;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.repository.UserRepository;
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
    private final UserRepository userRepository;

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
                Claims claims = tokenProvider.getClaims(jwt);
                String email = claims.getSubject();
                Integer tokenVersion = claims.get("tokenVersion", Integer.class);

                Optional<User> userOpt = userRepository.findByEmail(email);
                if (userOpt.isPresent()) {
                    User user = userOpt.get();
                    if (user.getTokenVersion().equals(tokenVersion)) {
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

    # --- SECURITY CONFIG UPDATED ---
    f"{base_path}/config/SecurityConfig.java": """package com.nxtfrontier.orbitt.config;
import com.nxtfrontier.orbitt.security.JwtAuthenticationEntryPoint;
import com.nxtfrontier.orbitt.security.JwtAuthenticationFilter;
import lombok.RequiredArgsConstructor;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configuration.EnableWebSecurity;
import org.springframework.security.config.http.SessionCreationPolicy;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.security.web.authentication.UsernamePasswordAuthenticationFilter;

@Configuration
@EnableWebSecurity
@RequiredArgsConstructor
public class SecurityConfig {
    private final JwtAuthenticationFilter jwtAuthenticationFilter;
    private final JwtAuthenticationEntryPoint unauthorizedHandler;

    @Bean
    public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
        http.csrf(csrf -> csrf.disable())
            .exceptionHandling(ex -> ex.authenticationEntryPoint(unauthorizedHandler))
            .sessionManagement(session -> session.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
            .authorizeHttpRequests(auth -> auth
                .requestMatchers("/auth/**").permitAll()
                // Require Auth for all other requests
                .anyRequest().authenticated()
            );
        http.addFilterBefore(jwtAuthenticationFilter, UsernamePasswordAuthenticationFilter.class);
        return http.build();
    }
    @Bean
    public PasswordEncoder passwordEncoder() { return new BCryptPasswordEncoder(); }
}
""",

    # --- AUTH DTOs ---
    f"{base_path}/identity/dto/request/LoginRequest.java": """package com.nxtfrontier.orbitt.identity.dto.request;
import lombok.Data;
import jakarta.validation.constraints.NotNull;
@Data public class LoginRequest { @NotNull private String email; @NotNull private String password; }
""",
    f"{base_path}/identity/dto/request/RefreshTokenRequest.java": """package com.nxtfrontier.orbitt.identity.dto.request;
import lombok.Data;
import jakarta.validation.constraints.NotNull;
import java.util.UUID;
@Data public class RefreshTokenRequest { @NotNull private String email; @NotNull private String refreshToken; }
""",
    f"{base_path}/identity/dto/response/AuthResponse.java": """package com.nxtfrontier.orbitt.identity.dto.response;
import lombok.AllArgsConstructor;
import lombok.Data;
@Data @AllArgsConstructor public class AuthResponse { private String accessToken; private String refreshToken; }
""",

    # --- AUTH SERVICE ---
    f"{base_path}/identity/service/AuthService.java": """package com.nxtfrontier.orbitt.identity.service;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.repository.UserRepository;
import com.nxtfrontier.orbitt.identity.dto.request.RegisterRequest;
import com.nxtfrontier.orbitt.identity.dto.request.LoginRequest;
import com.nxtfrontier.orbitt.identity.dto.request.RefreshTokenRequest;
import com.nxtfrontier.orbitt.identity.dto.response.AuthResponse;
import com.nxtfrontier.orbitt.security.JwtTokenProvider;
import com.nxtfrontier.orbitt.cache.SessionCacheService;
import com.nxtfrontier.orbitt.shared.enums.UserRole;
import com.nxtfrontier.orbitt.shared.enums.UserType;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service @RequiredArgsConstructor
public class AuthService {
    private final UserRepository userRepository;
    private final PasswordEncoder passwordEncoder;
    private final JwtTokenProvider tokenProvider;
    private final SessionCacheService sessionCacheService;

    @Transactional
    public AuthResponse register(RegisterRequest req) {
        if (userRepository.findByEmail(req.getEmail()).isPresent()) {
            throw new BusinessRuleException(ErrorCode.INVALID_STATE, "Email already exists");
        }
        User user = new User();
        user.setEmail(req.getEmail());
        user.setPasswordHash(passwordEncoder.encode(req.getPassword()));
        user.setCompanyName(req.getCompanyName());
        user.setRole(UserRole.BUYER);
        user.setType(UserType.BUSINESS);
        user.setKycStatus("PENDING");
        user.setTokenVersion(0);
        user = userRepository.save(user);
        
        return buildAuthResponse(user);
    }

    public AuthResponse login(LoginRequest req) {
        User user = userRepository.findByEmail(req.getEmail())
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid credentials"));
            
        if (!passwordEncoder.matches(req.getPassword(), user.getPasswordHash())) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid credentials");
        }
        
        return buildAuthResponse(user);
    }
    
    public AuthResponse refresh(RefreshTokenRequest req) {
        User user = userRepository.findByEmail(req.getEmail())
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid user"));
            
        if (!sessionCacheService.validateSession(user.getId(), req.getRefreshToken())) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Invalid or expired refresh token");
        }
        
        return buildAuthResponse(user);
    }
    
    @Transactional
    public void logout(String email) {
        User user = userRepository.findByEmail(email)
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "User not found"));
            
        // Increment token version to invalidate all outstanding JWT access tokens instantly
        user.setTokenVersion(user.getTokenVersion() + 1);
        userRepository.save(user);
        
        // Clear redis refresh tokens
        sessionCacheService.flushSession(user.getId());
    }

    private AuthResponse buildAuthResponse(User user) {
        String accessToken = tokenProvider.generateAccessToken(user.getEmail(), user.getId(), user.getTokenVersion(), user.getRole().name());
        String refreshToken = tokenProvider.generateRefreshToken(user.getEmail());
        // Store in redis for 7 days
        sessionCacheService.createSession(user.getId(), refreshToken, 604800000);
        return new AuthResponse(accessToken, refreshToken);
    }
}
""",

    # --- AUTH CONTROLLER ---
    f"{base_path}/identity/controller/AuthController.java": """package com.nxtfrontier.orbitt.identity.controller;
import com.nxtfrontier.orbitt.identity.dto.request.RegisterRequest;
import com.nxtfrontier.orbitt.identity.dto.request.LoginRequest;
import com.nxtfrontier.orbitt.identity.dto.request.RefreshTokenRequest;
import com.nxtfrontier.orbitt.identity.dto.response.AuthResponse;
import com.nxtfrontier.orbitt.identity.service.AuthService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.*;
import com.nxtfrontier.orbitt.identity.entity.User;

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
    public ApiResponse<String> logout(Authentication authentication) {
        if (authentication != null && authentication.getPrincipal() instanceof User) {
            User user = (User) authentication.getPrincipal();
            authService.logout(user.getEmail());
            return ApiResponse.success("Logged out successfully");
        }
        return ApiResponse.error("Not authenticated");
    }
}
""",

    # --- S3 STORAGE SERVICE MOCK ---
    f"{base_path}/storage/S3StorageService.java": """package com.nxtfrontier.orbitt.storage;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;
import java.util.UUID;

@Slf4j @Service
public class S3StorageService {
    public String uploadDocument(MultipartFile file, UUID userId) {
        log.info("Mock S3 Upload for user {} file {}", userId, file.getOriginalFilename());
        return "https://s3.amazonaws.com/orbitt-kyc/" + userId + "/" + UUID.randomUUID() + "-" + file.getOriginalFilename();
    }
}
""",

    # --- KYC DTO ---
    f"{base_path}/identity/dto/request/KycVerifyRequest.java": """package com.nxtfrontier.orbitt.identity.dto.request;
import lombok.Data;
@Data public class KycVerifyRequest { private boolean approved; private String reason; }
""",

    # --- KYC SERVICE ---
    f"{base_path}/identity/service/KycService.java": """package com.nxtfrontier.orbitt.identity.service;
import com.nxtfrontier.orbitt.identity.entity.KycRecord;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.repository.KycRecordRepository;
import com.nxtfrontier.orbitt.identity.repository.UserRepository;
import com.nxtfrontier.orbitt.reputation.event.KycVerifiedEvent;
import com.nxtfrontier.orbitt.storage.S3StorageService;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;
import java.util.UUID;

@Service @RequiredArgsConstructor
public class KycService {
    private final KycRecordRepository kycRepository;
    private final UserRepository userRepository;
    private final S3StorageService s3StorageService;
    private final ApplicationEventPublisher eventPublisher;

    @Transactional
    public KycRecord submitKyc(UUID userId, String documentType, MultipartFile file) {
        String s3Url = s3StorageService.uploadDocument(file, userId);
        
        KycRecord record = new KycRecord();
        record.setUserId(userId);
        record.setDocumentType(documentType);
        record.setS3Url(s3Url);
        record.setStatus("PENDING");
        return kycRepository.save(record);
    }

    @Transactional
    public void verifyKyc(UUID kycId, boolean approved, String reason) {
        KycRecord record = kycRepository.findById(kycId)
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "KYC Record not found"));
            
        record.setStatus(approved ? "VERIFIED" : "REJECTED");
        record.setRejectionReason(reason);
        kycRepository.save(record);
        
        if (approved) {
            User user = userRepository.findById(record.getUserId()).orElseThrow();
            user.setKycStatus("VERIFIED");
            userRepository.save(user);
            
            // Trigger TrustScore asynchronous update
            eventPublisher.publishEvent(new KycVerifiedEvent(user.getId()));
        }
    }
}
""",

    # --- KYC CONTROLLER ---
    f"{base_path}/identity/controller/KycController.java": """package com.nxtfrontier.orbitt.identity.controller;
import com.nxtfrontier.orbitt.identity.dto.request.KycVerifyRequest;
import com.nxtfrontier.orbitt.identity.entity.KycRecord;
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
    public ApiResponse<KycRecord> submitKyc(
            @RequestParam("documentType") String documentType,
            @RequestParam("file") MultipartFile file,
            Authentication authentication) {
        User user = (User) authentication.getPrincipal();
        return ApiResponse.success(kycService.submitKyc(user.getId(), documentType, file));
    }

    @PostMapping("/{id}/verify")
    public ApiResponse<String> verifyKyc(@PathVariable UUID id, @RequestBody KycVerifyRequest request) {
        kycService.verifyKyc(id, request.isApproved(), request.getReason());
        return ApiResponse.success("KYC " + (request.isApproved() ? "approved" : "rejected"));
    }
}
"""
}

# Ensure base paths exist
for path in files.keys():
    dir_path = os.path.dirname(path)
    os.makedirs(dir_path, exist_ok=True)
    with open(path, "w") as f:
        f.write(files[path])

print(f"Generated {len(files)} files successfully.")
