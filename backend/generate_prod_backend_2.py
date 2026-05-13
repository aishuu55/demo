import os

base_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/java/com/nxtfrontier/orbitt"

files = {
    # --- ESCROW ---
    f"{base_path}/escrow/enums/EscrowStatus.java": "package com.nxtfrontier.orbitt.escrow.enums; public enum EscrowStatus { UNFUNDED, FUNDED, HELD, RELEASED, REFUNDED, DISPUTED }",
    f"{base_path}/escrow/entity/EscrowAccount.java": """package com.nxtfrontier.orbitt.escrow.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.escrow.enums.EscrowStatus;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.math.BigDecimal;
import java.util.UUID;

@Entity @Table(name = "escrow_account")
@Getter @Setter
public class EscrowAccount extends BaseEntity {
    private UUID contractId;
    private BigDecimal totalAmount;
    private BigDecimal balance;
    @Enumerated(EnumType.STRING) private EscrowStatus status;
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
    f"{base_path}/escrow/dto/request/FundEscrowRequest.java": """package com.nxtfrontier.orbitt.escrow.dto.request;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotNull;
import lombok.Data;
import java.math.BigDecimal;

@Data public class FundEscrowRequest {
    @NotNull @DecimalMin("1.0") private BigDecimal amount;
    @NotNull private String paymentMethod;
    @NotNull private String idempotencyKey;
}
""",
    f"{base_path}/escrow/gateway/PaymentGatewayClient.java": """package com.nxtfrontier.orbitt.escrow.gateway;
import java.math.BigDecimal;
import java.util.UUID;
public interface PaymentGatewayClient {
    String initiateCharge(UUID contractId, BigDecimal amount);
    boolean refund(String gatewayRef, BigDecimal amount);
}
""",
    f"{base_path}/escrow/gateway/RazorpayGatewayClient.java": """package com.nxtfrontier.orbitt.escrow.gateway;
import com.razorpay.Order;
import com.razorpay.RazorpayClient;
import lombok.extern.slf4j.Slf4j;
import org.json.JSONObject;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import java.math.BigDecimal;
import java.util.UUID;

@Slf4j @Service
public class RazorpayGatewayClient implements PaymentGatewayClient {
    // Hardcoded mock secrets for compilation (normally via @Value)
    private final String keyId = "rzp_test_mock";
    private final String keySecret = "mockSecret123";

    @Override
    public String initiateCharge(UUID contractId, BigDecimal amount) {
        log.info("Mock Razorpay initiateCharge for contract: {}, amount: {}", contractId, amount);
        try {
            RazorpayClient razorpay = new RazorpayClient(keyId, keySecret);
            JSONObject orderRequest = new JSONObject();
            orderRequest.put("amount", amount.multiply(new BigDecimal(100)).intValue()); // amount in paise
            orderRequest.put("currency", "INR");
            orderRequest.put("receipt", "txn_" + contractId.toString().substring(0, 8));
            // order creation is mocked to prevent runtime error without real API key
            // Order order = razorpay.orders.create(orderRequest);
            // return order.get("id");
            return "order_mock_" + System.currentTimeMillis();
        } catch (Exception e) {
            log.error("Razorpay error: ", e);
            throw new RuntimeException("Payment Gateway Error");
        }
    }
    
    @Override
    public boolean refund(String gatewayRef, BigDecimal amount) {
        log.info("Mock Razorpay refund for ref: {}, amount: {}", gatewayRef, amount);
        return true;
    }
}
""",
    f"{base_path}/escrow/service/EscrowService.java": """package com.nxtfrontier.orbitt.escrow.service;
import com.nxtfrontier.orbitt.escrow.entity.EscrowAccount;
import com.nxtfrontier.orbitt.escrow.repository.EscrowAccountRepository;
import com.nxtfrontier.orbitt.escrow.enums.EscrowStatus;
import com.nxtfrontier.orbitt.escrow.dto.request.FundEscrowRequest;
import com.nxtfrontier.orbitt.escrow.gateway.PaymentGatewayClient;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.math.BigDecimal;
import java.util.UUID;
import java.util.concurrent.TimeUnit;

@Service @RequiredArgsConstructor
public class EscrowService {
    private final EscrowAccountRepository escrowAccountRepository;
    private final PaymentGatewayClient paymentGatewayClient;
    private final StringRedisTemplate redisTemplate;

    @Transactional
    public EscrowAccount fundEscrow(UUID contractId, FundEscrowRequest request) {
        // Idempotency check via Redis SET NX
        String redisKey = "idempotency:fund:" + request.getIdempotencyKey();
        Boolean isSet = redisTemplate.opsForValue().setIfAbsent(redisKey, "PENDING", 10, TimeUnit.MINUTES);
        if (Boolean.FALSE.equals(isSet)) {
            throw new BusinessRuleException(ErrorCode.IDEMPOTENCY_CONFLICT, "Duplicate fund request detected.");
        }

        EscrowAccount escrow = escrowAccountRepository.findByContractId(contractId)
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Escrow not found"));
            
        if (escrow.getStatus() == EscrowStatus.FUNDED) {
            throw new BusinessRuleException(ErrorCode.ESCROW_ALREADY_FUNDED, "Escrow already funded");
        }

        // Razorpay integration
        String gatewayRef = paymentGatewayClient.initiateCharge(contractId, request.getAmount());

        escrow.setBalance(escrow.getBalance().add(request.getAmount()));
        escrow.setStatus(EscrowStatus.FUNDED);
        
        redisTemplate.opsForValue().set(redisKey, "SUCCESS", 10, TimeUnit.MINUTES);
        return escrowAccountRepository.save(escrow);
    }
}
""",

    # --- REPUTATION / TRUSTSCORE ---
    f"{base_path}/reputation/enums/ScoreTier.java": "package com.nxtfrontier.orbitt.reputation.enums; public enum ScoreTier { BRONZE, SILVER, GOLD, PLATINUM }",
    f"{base_path}/reputation/entity/ReputationScore.java": """package com.nxtfrontier.orbitt.reputation.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.reputation.enums.ScoreTier;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.util.UUID;

@Entity @Table(name = "reputation_score")
@Getter @Setter
public class ReputationScore extends BaseEntity {
    private UUID userId;
    private Integer scoreValue;
    @Enumerated(EnumType.STRING) private ScoreTier tier;
    private String signalType;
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
    f"{base_path}/reputation/event/KycVerifiedEvent.java": """package com.nxtfrontier.orbitt.reputation.event;
import lombok.AllArgsConstructor;
import lombok.Data;
import java.util.UUID;
@Data @AllArgsConstructor public class KycVerifiedEvent { private UUID userId; }
""",
    f"{base_path}/reputation/listener/ScoreEventHandlerImpl.java": """package com.nxtfrontier.orbitt.reputation.listener;
import com.nxtfrontier.orbitt.reputation.event.KycVerifiedEvent;
import com.nxtfrontier.orbitt.reputation.entity.ReputationScore;
import com.nxtfrontier.orbitt.reputation.enums.ScoreTier;
import com.nxtfrontier.orbitt.reputation.repository.ReputationScoreRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.context.event.EventListener;
import org.springframework.scheduling.annotation.Async;
import org.springframework.stereotype.Component;

@Slf4j @Component @RequiredArgsConstructor
public class ScoreEventHandlerImpl {
    private final ReputationScoreRepository repository;

    @Async
    @EventListener
    public void handleKycVerified(KycVerifiedEvent event) {
        log.info("TrustScore Event: KYC Verified for user: {}", event.getUserId());
        ReputationScore score = new ReputationScore();
        score.setUserId(event.getUserId());
        score.setScoreValue(10); // initial boost
        score.setTier(ScoreTier.SILVER);
        score.setSignalType("KYC_VERIFIED");
        repository.save(score);
    }
}
""",

    # --- ASSET ---
    f"{base_path}/asset/enums/AssetAvailabilityStatus.java": "package com.nxtfrontier.orbitt.asset.enums; public enum AssetAvailabilityStatus { AVAILABLE, IN_USE, DISPOSED }",
    f"{base_path}/asset/entity/Asset.java": """package com.nxtfrontier.orbitt.asset.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.asset.enums.AssetAvailabilityStatus;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.math.BigDecimal;
import java.util.UUID;

@Entity @Table(name = "assets")
@Getter @Setter
public class Asset extends BaseEntity {
    private UUID ownerId;
    private String type;
    private BigDecimal valuationAmount;
    private String condition;
    @Enumerated(EnumType.STRING) private AssetAvailabilityStatus status;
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
import lombok.Data;
import jakarta.validation.constraints.NotNull;
import java.math.BigDecimal;
@Data public class RegisterAssetRequest {
    @NotNull private String type;
    @NotNull private BigDecimal valuationAmount;
    private String condition;
}
""",
    f"{base_path}/asset/service/AssetService.java": """package com.nxtfrontier.orbitt.asset.service;
import com.nxtfrontier.orbitt.asset.entity.Asset;
import com.nxtfrontier.orbitt.asset.repository.AssetRepository;
import com.nxtfrontier.orbitt.asset.dto.request.RegisterAssetRequest;
import com.nxtfrontier.orbitt.asset.enums.AssetAvailabilityStatus;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.util.List;
import java.util.UUID;

@Service @RequiredArgsConstructor
public class AssetService {
    private final AssetRepository assetRepository;

    @Transactional
    public Asset registerAsset(RegisterAssetRequest req, UUID ownerId) {
        Asset asset = new Asset();
        asset.setOwnerId(ownerId);
        asset.setType(req.getType());
        asset.setValuationAmount(req.getValuationAmount());
        asset.setCondition(req.getCondition());
        asset.setStatus(AssetAvailabilityStatus.AVAILABLE);
        return assetRepository.save(asset);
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
