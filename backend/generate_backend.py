import os

base_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/java/com/nxtfrontier/orbitt"
resources_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/resources"

files = {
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

    # shared
    f"{base_path}/shared/entity/BaseEntity.java": """package com.nxtfrontier.orbitt.shared.entity;

import jakarta.persistence.Column;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.Id;
import jakarta.persistence.MappedSuperclass;
import jakarta.persistence.PrePersist;
import jakarta.persistence.PreUpdate;
import java.time.LocalDateTime;
import java.util.UUID;

@MappedSuperclass
public abstract class BaseEntity {
    @Id
    @GeneratedValue
    private UUID id;

    @Column(name = "created_at", updatable = false)
    private LocalDateTime createdAt;

    @Column(name = "updated_at")
    private LocalDateTime updatedAt;

    public UUID getId() { return id; }
    public void setId(UUID id) { this.id = id; }
    public LocalDateTime getCreatedAt() { return createdAt; }
    public LocalDateTime getUpdatedAt() { return updatedAt; }

    @PrePersist
    protected void onCreate() {
        createdAt = LocalDateTime.now();
        updatedAt = LocalDateTime.now();
    }

    @PreUpdate
    protected void onUpdate() {
        updatedAt = LocalDateTime.now();
    }
}
""",

    f"{base_path}/shared/enums/UserRole.java": """package com.nxtfrontier.orbitt.shared.enums;
public enum UserRole { BUYER, SELLER, ARBITRATOR, ADMIN }
""",

    f"{base_path}/shared/enums/UserType.java": """package com.nxtfrontier.orbitt.shared.enums;
public enum UserType { INDIVIDUAL, BUSINESS }
""",

    f"{base_path}/shared/dto/ApiResponse.java": """package com.nxtfrontier.orbitt.shared.dto;

public class ApiResponse<T> {
    private boolean success;
    private T data;
    private String error;

    public ApiResponse(boolean success, T data, String error) {
        this.success = success;
        this.data = data;
        this.error = error;
    }

    public static <T> ApiResponse<T> success(T data) { return new ApiResponse<>(true, data, null); }
    public static <T> ApiResponse<T> error(String error) { return new ApiResponse<>(false, null, error); }

    public boolean isSuccess() { return success; }
    public T getData() { return data; }
    public String getError() { return error; }
}
""",

    f"{base_path}/shared/exception/BusinessRuleException.java": """package com.nxtfrontier.orbitt.shared.exception;

public class BusinessRuleException extends RuntimeException {
    private final ErrorCode errorCode;
    public BusinessRuleException(ErrorCode errorCode) { super(errorCode.name()); this.errorCode = errorCode; }
    public BusinessRuleException(ErrorCode errorCode, String message) { super(message); this.errorCode = errorCode; }
    public ErrorCode getErrorCode() { return errorCode; }
}
""",
    
    f"{base_path}/shared/exception/ErrorCode.java": """package com.nxtfrontier.orbitt.shared.exception;
public enum ErrorCode { KYC_NOT_VERIFIED, ESCROW_ALREADY_FUNDED, CONTRACT_NOT_IN_DRAFT, UNAUTHORIZED, NOT_FOUND, DUPLICATE_RESOURCE }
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
    public ResponseEntity<ApiResponse<Void>> handleBusinessRuleException(BusinessRuleException ex) {
        return ResponseEntity.badRequest().body(ApiResponse.error(ex.getMessage()));
    }
    
    @ExceptionHandler(Exception.class)
    public ResponseEntity<ApiResponse<Void>> handleException(Exception ex) {
        return ResponseEntity.internalServerError().body(ApiResponse.error(ex.getMessage()));
    }
}
""",

    # config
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
            .authorizeHttpRequests(auth -> auth
                .requestMatchers("/auth/**").permitAll()
                .anyRequest().permitAll() // Temporary for testing/development
            );
        return http.build();
    }

    @Bean
    public PasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder();
    }
}
""",

    # identity
    f"{base_path}/identity/entity/User.java": """package com.nxtfrontier.orbitt.identity.entity;

import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.shared.enums.UserRole;
import com.nxtfrontier.orbitt.shared.enums.UserType;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.Table;

@Entity
@Table(name = "users")
public class User extends BaseEntity {
    private String email;
    private String passwordHash;
    private String companyName;
    private String phoneNumber;
    private String kycStatus;

    @Enumerated(EnumType.STRING)
    private UserRole role;
    
    @Enumerated(EnumType.STRING)
    private UserType type;

    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }
    public String getPasswordHash() { return passwordHash; }
    public void setPasswordHash(String passwordHash) { this.passwordHash = passwordHash; }
    public String getCompanyName() { return companyName; }
    public void setCompanyName(String companyName) { this.companyName = companyName; }
    public String getPhoneNumber() { return phoneNumber; }
    public void setPhoneNumber(String phoneNumber) { this.phoneNumber = phoneNumber; }
    public String getKycStatus() { return kycStatus; }
    public void setKycStatus(String kycStatus) { this.kycStatus = kycStatus; }
    public UserRole getRole() { return role; }
    public void setRole(UserRole role) { this.role = role; }
    public UserType getType() { return type; }
    public void setType(UserType type) { this.type = type; }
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

public class RegisterRequest {
    private String email;
    private String password;
    
    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }
    public String getPassword() { return password; }
    public void setPassword(String password) { this.password = password; }
}
""",

    f"{base_path}/identity/dto/response/AuthResponse.java": """package com.nxtfrontier.orbitt.identity.dto.response;

public class AuthResponse {
    private String accessToken;
    public AuthResponse(String accessToken) { this.accessToken = accessToken; }
    public String getAccessToken() { return accessToken; }
}
""",

    f"{base_path}/identity/service/AuthService.java": """package com.nxtfrontier.orbitt.identity.service;

import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.repository.UserRepository;
import com.nxtfrontier.orbitt.identity.dto.request.RegisterRequest;
import com.nxtfrontier.orbitt.identity.dto.response.AuthResponse;
import com.nxtfrontier.orbitt.shared.enums.UserRole;
import com.nxtfrontier.orbitt.shared.enums.UserType;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;

@Service
public class AuthService {
    private final UserRepository userRepository;
    private final PasswordEncoder passwordEncoder;

    public AuthService(UserRepository userRepository, PasswordEncoder passwordEncoder) {
        this.userRepository = userRepository;
        this.passwordEncoder = passwordEncoder;
    }

    public AuthResponse register(RegisterRequest req) {
        if (userRepository.findByEmail(req.getEmail()).isPresent()) {
            throw new RuntimeException("Email already exists");
        }
        User user = new User();
        user.setEmail(req.getEmail());
        user.setPasswordHash(passwordEncoder.encode(req.getPassword()));
        user.setRole(UserRole.BUYER);
        user.setType(UserType.INDIVIDUAL);
        user.setKycStatus("PENDING");
        userRepository.save(user);
        return new AuthResponse("mock-jwt-token");
    }
}
""",

    f"{base_path}/identity/controller/AuthController.java": """package com.nxtfrontier.orbitt.identity.controller;

import com.nxtfrontier.orbitt.identity.dto.request.RegisterRequest;
import com.nxtfrontier.orbitt.identity.dto.response.AuthResponse;
import com.nxtfrontier.orbitt.identity.service.AuthService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/auth")
public class AuthController {
    private final AuthService authService;

    public AuthController(AuthService authService) {
        this.authService = authService;
    }

    @PostMapping("/register")
    public ApiResponse<AuthResponse> register(@RequestBody RegisterRequest request) {
        return ApiResponse.success(authService.register(request));
    }
}
""",

    # contract
    f"{base_path}/contract/enums/ContractStatus.java": """package com.nxtfrontier.orbitt.contract.enums;
public enum ContractStatus { DRAFT, ACTIVE, COMPLETED, CANCELLED, DISPUTED }
""",

    f"{base_path}/contract/enums/MilestoneStatus.java": """package com.nxtfrontier.orbitt.contract.enums;
public enum MilestoneStatus { PENDING, IN_PROGRESS, COMPLETED }
""",

    f"{base_path}/contract/entity/Contract.java": """package com.nxtfrontier.orbitt.contract.entity;

import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.contract.enums.ContractStatus;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.Table;
import java.math.BigDecimal;
import java.util.UUID;

@Entity
@Table(name = "contracts")
public class Contract extends BaseEntity {
    private UUID buyerId;
    private UUID sellerId;
    private BigDecimal totalAmount;
    
    @Enumerated(EnumType.STRING)
    private ContractStatus status;
    
    private boolean signedByBuyer;
    private boolean signedBySeller;

    public UUID getBuyerId() { return buyerId; }
    public void setBuyerId(UUID buyerId) { this.buyerId = buyerId; }
    public UUID getSellerId() { return sellerId; }
    public void setSellerId(UUID sellerId) { this.sellerId = sellerId; }
    public BigDecimal getTotalAmount() { return totalAmount; }
    public void setTotalAmount(BigDecimal totalAmount) { this.totalAmount = totalAmount; }
    public ContractStatus getStatus() { return status; }
    public void setStatus(ContractStatus status) { this.status = status; }
    public boolean isSignedByBuyer() { return signedByBuyer; }
    public void setSignedByBuyer(boolean signedByBuyer) { this.signedByBuyer = signedByBuyer; }
    public boolean isSignedBySeller() { return signedBySeller; }
    public void setSignedBySeller(boolean signedBySeller) { this.signedBySeller = signedBySeller; }
}
""",

    f"{base_path}/contract/entity/Milestone.java": """package com.nxtfrontier.orbitt.contract.entity;

import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.contract.enums.MilestoneStatus;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.Table;
import java.math.BigDecimal;
import java.util.UUID;

@Entity
@Table(name = "milestones")
public class Milestone extends BaseEntity {
    private UUID contractId;
    private Integer sequenceOrder;
    private BigDecimal amount;
    
    @Enumerated(EnumType.STRING)
    private MilestoneStatus status;

    public UUID getContractId() { return contractId; }
    public void setContractId(UUID contractId) { this.contractId = contractId; }
    public Integer getSequenceOrder() { return sequenceOrder; }
    public void setSequenceOrder(Integer sequenceOrder) { this.sequenceOrder = sequenceOrder; }
    public BigDecimal getAmount() { return amount; }
    public void setAmount(BigDecimal amount) { this.amount = amount; }
    public MilestoneStatus getStatus() { return status; }
    public void setStatus(MilestoneStatus status) { this.status = status; }
}
""",

    f"{base_path}/contract/repository/ContractRepository.java": """package com.nxtfrontier.orbitt.contract.repository;

import com.nxtfrontier.orbitt.contract.entity.Contract;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.UUID;

public interface ContractRepository extends JpaRepository<Contract, UUID> {}
""",

    f"{base_path}/contract/repository/MilestoneRepository.java": """package com.nxtfrontier.orbitt.contract.repository;

import com.nxtfrontier.orbitt.contract.entity.Milestone;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.UUID;

public interface MilestoneRepository extends JpaRepository<Milestone, UUID> {
    List<Milestone> findByContractIdOrderBySequenceOrder(UUID contractId);
}
""",

    # escrow
    f"{base_path}/escrow/enums/EscrowStatus.java": """package com.nxtfrontier.orbitt.escrow.enums;
public enum EscrowStatus { UNFUNDED, FUNDED, HELD, RELEASED, REFUNDED, DISPUTED }
""",

    f"{base_path}/escrow/entity/EscrowAccount.java": """package com.nxtfrontier.orbitt.escrow.entity;

import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.escrow.enums.EscrowStatus;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.Table;
import java.math.BigDecimal;
import java.util.UUID;

@Entity
@Table(name = "escrow_account")
public class EscrowAccount extends BaseEntity {
    private UUID contractId;
    private BigDecimal totalAmount;
    private BigDecimal balance;
    
    @Enumerated(EnumType.STRING)
    private EscrowStatus status;

    public UUID getContractId() { return contractId; }
    public void setContractId(UUID contractId) { this.contractId = contractId; }
    public BigDecimal getTotalAmount() { return totalAmount; }
    public void setTotalAmount(BigDecimal totalAmount) { this.totalAmount = totalAmount; }
    public BigDecimal getBalance() { return balance; }
    public void setBalance(BigDecimal balance) { this.balance = balance; }
    public EscrowStatus getStatus() { return status; }
    public void setStatus(EscrowStatus status) { this.status = status; }
}
""",

    f"{base_path}/escrow/repository/EscrowAccountRepository.java": """package com.nxtfrontier.orbitt.escrow.repository;

import com.nxtfrontier.orbitt.escrow.entity.EscrowAccount;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.UUID;

public interface EscrowAccountRepository extends JpaRepository<EscrowAccount, UUID> {
    Optional<EscrowAccount> findByContractId(UUID contractId);
}
""",

    # dispute
    f"{base_path}/dispute/enums/DisputeStatus.java": """package com.nxtfrontier.orbitt.dispute.enums;
public enum DisputeStatus { OPEN, UNDER_REVIEW, RESOLVED, CLOSED, WITHDRAWN }
""",

    f"{base_path}/dispute/enums/DisputeOutcome.java": """package com.nxtfrontier.orbitt.dispute.enums;
public enum DisputeOutcome { BUYER_WIN, SELLER_WIN, SPLIT, WITHDRAWN }
""",

    f"{base_path}/dispute/entity/DisputeCase.java": """package com.nxtfrontier.orbitt.dispute.entity;

import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.dispute.enums.DisputeStatus;
import com.nxtfrontier.orbitt.dispute.enums.DisputeOutcome;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.Table;
import java.util.UUID;

@Entity
@Table(name = "dispute_case")
public class DisputeCase extends BaseEntity {
    private UUID contractId;
    private UUID assignedArbitratorId;
    
    @Enumerated(EnumType.STRING)
    private DisputeStatus status;
    
    @Enumerated(EnumType.STRING)
    private DisputeOutcome outcome;

    public UUID getContractId() { return contractId; }
    public void setContractId(UUID contractId) { this.contractId = contractId; }
    public UUID getAssignedArbitratorId() { return assignedArbitratorId; }
    public void setAssignedArbitratorId(UUID assignedArbitratorId) { this.assignedArbitratorId = assignedArbitratorId; }
    public DisputeStatus getStatus() { return status; }
    public void setStatus(DisputeStatus status) { this.status = status; }
    public DisputeOutcome getOutcome() { return outcome; }
    public void setOutcome(DisputeOutcome outcome) { this.outcome = outcome; }
}
""",

    f"{base_path}/dispute/repository/DisputeCaseRepository.java": """package com.nxtfrontier.orbitt.dispute.repository;

import com.nxtfrontier.orbitt.dispute.entity.DisputeCase;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.UUID;

public interface DisputeCaseRepository extends JpaRepository<DisputeCase, UUID> {
    List<DisputeCase> findByContractId(UUID contractId);
}
""",

    # reputation
    f"{base_path}/reputation/enums/ScoreTier.java": """package com.nxtfrontier.orbitt.reputation.enums;
public enum ScoreTier { BRONZE, SILVER, GOLD, PLATINUM }
""",

    f"{base_path}/reputation/entity/ReputationScore.java": """package com.nxtfrontier.orbitt.reputation.entity;

import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.reputation.enums.ScoreTier;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.Table;
import java.util.UUID;

@Entity
@Table(name = "reputation_score")
public class ReputationScore extends BaseEntity {
    private UUID userId;
    private Integer scoreValue;
    
    @Enumerated(EnumType.STRING)
    private ScoreTier tier;

    public UUID getUserId() { return userId; }
    public void setUserId(UUID userId) { this.userId = userId; }
    public Integer getScoreValue() { return scoreValue; }
    public void setScoreValue(Integer scoreValue) { this.scoreValue = scoreValue; }
    public ScoreTier getTier() { return tier; }
    public void setTier(ScoreTier tier) { this.tier = tier; }
}
""",

    f"{base_path}/reputation/repository/ReputationScoreRepository.java": """package com.nxtfrontier.orbitt.reputation.repository;

import com.nxtfrontier.orbitt.reputation.entity.ReputationScore;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.UUID;

public interface ReputationScoreRepository extends JpaRepository<ReputationScore, UUID> {
    List<ReputationScore> findAllByUserId(UUID userId);
}
""",

    # asset
    f"{base_path}/asset/enums/AssetAvailabilityStatus.java": """package com.nxtfrontier.orbitt.asset.enums;
public enum AssetAvailabilityStatus { AVAILABLE, IN_USE, DISPOSED }
""",

    f"{base_path}/asset/entity/Asset.java": """package com.nxtfrontier.orbitt.asset.entity;

import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.asset.enums.AssetAvailabilityStatus;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.Table;
import java.math.BigDecimal;
import java.util.UUID;

@Entity
@Table(name = "assets")
public class Asset extends BaseEntity {
    private UUID ownerId;
    private String type;
    private BigDecimal valuationAmount;
    private String condition;

    @Enumerated(EnumType.STRING)
    private AssetAvailabilityStatus status;

    public UUID getOwnerId() { return ownerId; }
    public void setOwnerId(UUID ownerId) { this.ownerId = ownerId; }
    public String getType() { return type; }
    public void setType(String type) { this.type = type; }
    public BigDecimal getValuationAmount() { return valuationAmount; }
    public void setValuationAmount(BigDecimal valuationAmount) { this.valuationAmount = valuationAmount; }
    public String getCondition() { return condition; }
    public void setCondition(String condition) { this.condition = condition; }
    public AssetAvailabilityStatus getStatus() { return status; }
    public void setStatus(AssetAvailabilityStatus status) { this.status = status; }
}
""",

    f"{base_path}/asset/repository/AssetRepository.java": """package com.nxtfrontier.orbitt.asset.repository;

import com.nxtfrontier.orbitt.asset.entity.Asset;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.UUID;

public interface AssetRepository extends JpaRepository<Asset, UUID> {
    List<Asset> findByOwnerId(UUID ownerId);
}
""",

    f"{base_path}/asset/dto/request/RegisterAssetRequest.java": """package com.nxtfrontier.orbitt.asset.dto.request;

import java.math.BigDecimal;

public class RegisterAssetRequest {
    private String type;
    private BigDecimal valuationAmount;
    private String condition;

    public String getType() { return type; }
    public void setType(String type) { this.type = type; }
    public BigDecimal getValuationAmount() { return valuationAmount; }
    public void setValuationAmount(BigDecimal valuationAmount) { this.valuationAmount = valuationAmount; }
    public String getCondition() { return condition; }
    public void setCondition(String condition) { this.condition = condition; }
}
""",

    f"{base_path}/asset/service/AssetService.java": """package com.nxtfrontier.orbitt.asset.service;

import com.nxtfrontier.orbitt.asset.entity.Asset;
import com.nxtfrontier.orbitt.asset.repository.AssetRepository;
import com.nxtfrontier.orbitt.asset.dto.request.RegisterAssetRequest;
import com.nxtfrontier.orbitt.asset.enums.AssetAvailabilityStatus;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.UUID;

@Service
public class AssetService {
    private final AssetRepository assetRepository;

    public AssetService(AssetRepository assetRepository) {
        this.assetRepository = assetRepository;
    }

    public Asset registerAsset(RegisterAssetRequest req, UUID ownerId) {
        Asset asset = new Asset();
        asset.setOwnerId(ownerId);
        asset.setType(req.getType());
        asset.setValuationAmount(req.getValuationAmount());
        asset.setCondition(req.getCondition());
        asset.setStatus(AssetAvailabilityStatus.AVAILABLE);
        return assetRepository.save(asset);
    }

    public List<Asset> getUserAssets(UUID ownerId) {
        return assetRepository.findByOwnerId(ownerId);
    }

    public void deregisterAsset(UUID assetId) {
        Asset asset = assetRepository.findById(assetId)
            .orElseThrow(() -> new RuntimeException("Asset not found"));
        asset.setStatus(AssetAvailabilityStatus.DISPOSED);
        assetRepository.save(asset);
    }
}
""",

    f"{base_path}/asset/controller/AssetController.java": """package com.nxtfrontier.orbitt.asset.controller;

import com.nxtfrontier.orbitt.asset.dto.request.RegisterAssetRequest;
import com.nxtfrontier.orbitt.asset.entity.Asset;
import com.nxtfrontier.orbitt.asset.service.AssetService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/assets")
public class AssetController {
    private final AssetService assetService;

    public AssetController(AssetService assetService) {
        this.assetService = assetService;
    }

    @PostMapping
    public ApiResponse<Asset> registerAsset(@RequestBody RegisterAssetRequest request) {
        // Mocking user ID for now
        return ApiResponse.success(assetService.registerAsset(request, UUID.randomUUID()));
    }

    @GetMapping("/user/{id}")
    public ApiResponse<List<Asset>> getUserAssets(@PathVariable UUID id) {
        return ApiResponse.success(assetService.getUserAssets(id));
    }

    @DeleteMapping("/{id}")
    public ApiResponse<String> deregisterAsset(@PathVariable UUID id) {
        assetService.deregisterAsset(id);
        return ApiResponse.success("Asset deregistered");
    }
}
""",

    f"{resources_path}/application.yml": """spring:
  datasource:
    url: jdbc:postgresql://localhost:5432/orbitt
    username: postgres
    password: password
  jpa:
    hibernate:
      ddl-auto: update
    show-sql: true
    properties:
      hibernate:
        format_sql: true
server:
  port: 8080
"""
}

# Ensure base paths exist
for path in files.keys():
    dir_path = os.path.dirname(path)
    os.makedirs(dir_path, exist_ok=True)
    with open(path, "w") as f:
        f.write(files[path])

print(f"Generated {len(files)} files successfully.")
