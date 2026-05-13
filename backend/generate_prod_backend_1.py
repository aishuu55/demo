import os

base_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/java/com/nxtfrontier/orbitt"

# Clean up previously generated files to start fresh for production version
os.system(f"rm -rf {base_path}/*")

files = {
    f"/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/pom.xml": """<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>3.3.5</version>
        <relativePath/>
    </parent>
    <groupId>com.nxtfrontier.orbitt</groupId>
    <artifactId>backend</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>backend</name>
    <properties>
        <java.version>17</java.version>
    </properties>
    <dependencies>
        <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-web</artifactId></dependency>
        <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-data-jpa</artifactId></dependency>
        <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-security</artifactId></dependency>
        <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-validation</artifactId></dependency>
        <dependency><groupId>org.springframework.boot</groupId><artifactId>spring-boot-starter-data-redis</artifactId></dependency>
        <dependency><groupId>org.postgresql</groupId><artifactId>postgresql</artifactId><scope>runtime</scope></dependency>
        <dependency><groupId>org.projectlombok</groupId><artifactId>lombok</artifactId><optional>true</optional></dependency>
        <dependency><groupId>io.jsonwebtoken</groupId><artifactId>jjwt-api</artifactId><version>0.12.3</version></dependency>
        <dependency><groupId>io.jsonwebtoken</groupId><artifactId>jjwt-impl</artifactId><version>0.12.3</version><scope>runtime</scope></dependency>
        <dependency><groupId>io.jsonwebtoken</groupId><artifactId>jjwt-jackson</artifactId><version>0.12.3</version><scope>runtime</scope></dependency>
        <dependency><groupId>com.razorpay</groupId><artifactId>razorpay-java</artifactId><version>1.4.6</version></dependency>
    </dependencies>
    <build>
        <plugins>
            <plugin><groupId>org.springframework.boot</groupId><artifactId>spring-boot-maven-plugin</artifactId>
            <configuration><excludes><exclude><groupId>org.projectlombok</groupId><artifactId>lombok</artifactId></exclude></excludes></configuration>
            </plugin>
        </plugins>
    </build>
</project>
""",

    f"{base_path}/OrbittApplication.java": """package com.nxtfrontier.orbitt;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableAsync;

@SpringBootApplication
@EnableAsync
public class OrbittApplication {
    public static void main(String[] args) {
        SpringApplication.run(OrbittApplication.class, args);
    }
}
""",

    # --- SHARED ---
    f"{base_path}/shared/entity/BaseEntity.java": """package com.nxtfrontier.orbitt.shared.entity;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.time.LocalDateTime;
import java.util.UUID;

@MappedSuperclass
@Getter @Setter
public abstract class BaseEntity {
    @Id @GeneratedValue
    private UUID id;
    @Column(updatable = false)
    private LocalDateTime createdAt;
    private LocalDateTime updatedAt;
    @PrePersist protected void onCreate() { createdAt = LocalDateTime.now(); updatedAt = LocalDateTime.now(); }
    @PreUpdate protected void onUpdate() { updatedAt = LocalDateTime.now(); }
}
""",
    f"{base_path}/shared/dto/ApiResponse.java": """package com.nxtfrontier.orbitt.shared.dto;
import lombok.AllArgsConstructor;
import lombok.Data;

@Data @AllArgsConstructor
public class ApiResponse<T> {
    private boolean success;
    private T data;
    private String error;
    public static <T> ApiResponse<T> success(T data) { return new ApiResponse<>(true, data, null); }
    public static <T> ApiResponse<T> error(String error) { return new ApiResponse<>(false, null, error); }
}
""",
    f"{base_path}/shared/exception/ErrorCode.java": """package com.nxtfrontier.orbitt.shared.exception;
public enum ErrorCode { UNAUTHORIZED, KYC_NOT_VERIFIED, ESCROW_ALREADY_FUNDED, INVALID_STATE, NOT_FOUND, IDEMPOTENCY_CONFLICT }
""",
    f"{base_path}/shared/exception/BusinessRuleException.java": """package com.nxtfrontier.orbitt.shared.exception;
import lombok.Getter;

@Getter
public class BusinessRuleException extends RuntimeException {
    private final ErrorCode errorCode;
    public BusinessRuleException(ErrorCode errorCode, String message) { super(message); this.errorCode = errorCode; }
}
""",
    f"{base_path}/shared/handler/GlobalExceptionHandler.java": """package com.nxtfrontier.orbitt.shared.handler;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ControllerAdvice;
import org.springframework.web.bind.annotation.ExceptionHandler;

@ControllerAdvice
public class GlobalExceptionHandler {
    @ExceptionHandler(BusinessRuleException.class)
    public ResponseEntity<ApiResponse<Void>> handleBusiness(BusinessRuleException ex) {
        return ResponseEntity.badRequest().body(ApiResponse.error(ex.getErrorCode() + ": " + ex.getMessage()));
    }
    @ExceptionHandler(Exception.class)
    public ResponseEntity<ApiResponse<Void>> handleAll(Exception ex) {
        return ResponseEntity.internalServerError().body(ApiResponse.error("INTERNAL_ERROR: " + ex.getMessage()));
    }
}
""",
    f"{base_path}/shared/enums/UserRole.java": "package com.nxtfrontier.orbitt.shared.enums; public enum UserRole { BUYER, SELLER, ARBITRATOR, ADMIN }",
    f"{base_path}/shared/enums/UserType.java": "package com.nxtfrontier.orbitt.shared.enums; public enum UserType { INDIVIDUAL, BUSINESS }",

    # --- SECURITY ---
    f"{base_path}/security/JwtTokenProvider.java": """package com.nxtfrontier.orbitt.security;
import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.SignatureAlgorithm;
import io.jsonwebtoken.security.Keys;
import org.springframework.stereotype.Component;
import java.security.Key;
import java.util.Date;

@Component
public class JwtTokenProvider {
    private final Key key = Keys.secretKeyFor(SignatureAlgorithm.HS256);
    private final long jwtExpirationInMs = 86400000;

    public String generateToken(String email) {
        Date now = new Date();
        Date expiryDate = new Date(now.getTime() + jwtExpirationInMs);
        return Jwts.builder().setSubject(email).setIssuedAt(now).setExpiration(expiryDate).signWith(key).compact();
    }
    public boolean validateToken(String authToken) {
        try { Jwts.parser().setSigningKey(key).build().parseClaimsJws(authToken); return true; }
        catch (Exception ex) { return false; }
    }
    public String getEmailFromJWT(String token) {
        return Jwts.parser().setSigningKey(key).build().parseClaimsJws(token).getBody().getSubject();
    }
}
""",
    f"{base_path}/config/SecurityConfig.java": """package com.nxtfrontier.orbitt.config;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configuration.EnableWebSecurity;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.security.web.SecurityFilterChain;

@Configuration
@EnableWebSecurity
public class SecurityConfig {
    @Bean
    public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
        http.csrf(csrf -> csrf.disable())
            .authorizeHttpRequests(auth -> auth.anyRequest().permitAll()); // Relaxed for dev
        return http.build();
    }
    @Bean
    public PasswordEncoder passwordEncoder() { return new BCryptPasswordEncoder(); }
}
""",

    # --- IDENTITY ---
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
    @Enumerated(EnumType.STRING) private UserRole role;
    @Enumerated(EnumType.STRING) private UserType type;
}
""",
    f"{base_path}/identity/repository/UserRepository.java": """package com.nxtfrontier.orbitt.identity.repository;
import com.nxtfrontier.orbitt.identity.entity.User;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.UUID;
public interface UserRepository extends JpaRepository<User, UUID> {
    Optional<User> findByEmail(String email);
}
""",
    f"{base_path}/identity/dto/request/RegisterRequest.java": """package com.nxtfrontier.orbitt.identity.dto.request;
import lombok.Data;
@Data public class RegisterRequest { private String email; private String password; private String companyName; }
""",
    f"{base_path}/identity/dto/response/AuthResponse.java": """package com.nxtfrontier.orbitt.identity.dto.response;
import lombok.AllArgsConstructor;
import lombok.Data;
@Data @AllArgsConstructor public class AuthResponse { private String accessToken; }
""",
    f"{base_path}/identity/service/AuthService.java": """package com.nxtfrontier.orbitt.identity.service;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.repository.UserRepository;
import com.nxtfrontier.orbitt.identity.dto.request.RegisterRequest;
import com.nxtfrontier.orbitt.identity.dto.response.AuthResponse;
import com.nxtfrontier.orbitt.security.JwtTokenProvider;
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
        userRepository.save(user);
        return new AuthResponse(tokenProvider.generateToken(user.getEmail()));
    }
}
""",
    f"{base_path}/identity/controller/AuthController.java": """package com.nxtfrontier.orbitt.identity.controller;
import com.nxtfrontier.orbitt.identity.dto.request.RegisterRequest;
import com.nxtfrontier.orbitt.identity.dto.response.AuthResponse;
import com.nxtfrontier.orbitt.identity.service.AuthService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

@RestController @RequestMapping("/auth") @RequiredArgsConstructor
public class AuthController {
    private final AuthService authService;
    @PostMapping("/register")
    public ApiResponse<AuthResponse> register(@RequestBody RegisterRequest request) {
        return ApiResponse.success(authService.register(request));
    }
}
""",

    # --- CONTRACT ---
    f"{base_path}/contract/enums/ContractStatus.java": "package com.nxtfrontier.orbitt.contract.enums; public enum ContractStatus { DRAFT, ACTIVE, COMPLETED, CANCELLED, DISPUTED }",
    f"{base_path}/contract/entity/Contract.java": """package com.nxtfrontier.orbitt.contract.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.contract.enums.ContractStatus;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.math.BigDecimal;
import java.util.UUID;

@Entity @Table(name = "contracts")
@Getter @Setter
public class Contract extends BaseEntity {
    private UUID buyerId;
    private UUID sellerId;
    private BigDecimal totalAmount;
    @Enumerated(EnumType.STRING) private ContractStatus status;
    private boolean signedByBuyer;
    private boolean signedBySeller;
}
""",
    f"{base_path}/contract/repository/ContractRepository.java": """package com.nxtfrontier.orbitt.contract.repository;
import com.nxtfrontier.orbitt.contract.entity.Contract;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.UUID;
public interface ContractRepository extends JpaRepository<Contract, UUID> {}
"""
}

# Ensure base paths exist
for path in files.keys():
    dir_path = os.path.dirname(path)
    os.makedirs(dir_path, exist_ok=True)
    with open(path, "w") as f:
        f.write(files[path])

print(f"Generated {len(files)} files successfully.")
