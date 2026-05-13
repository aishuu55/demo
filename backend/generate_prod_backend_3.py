import os

base_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/java/com/nxtfrontier/orbitt"
resources_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/resources"

files = {
    # --- FLYWAY MIGRATION ---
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

    # --- APPLICATION PROPERTIES WITH FLYWAY ---
    f"{resources_path}/application.yml": """spring:
  datasource:
    url: jdbc:postgresql://localhost:5432/orbitt
    username: postgres
    password: password
  jpa:
    hibernate:
      ddl-auto: validate
    show-sql: true
  flyway:
    enabled: true
    baseline-on-migrate: true
  redis:
    host: localhost
    port: 6379
server:
  port: 8080
""",

    # --- CONTRACT GUARDS & EVENTS ---
    f"{base_path}/contract/guard/ContractStateGuard.java": """package com.nxtfrontier.orbitt.contract.guard;
import com.nxtfrontier.orbitt.contract.entity.Contract;
import com.nxtfrontier.orbitt.contract.enums.ContractStatus;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import org.springframework.stereotype.Component;

@Component
public class ContractStateGuard {
    public void assertDraft(Contract contract) {
        if (contract.getStatus() != ContractStatus.DRAFT) {
            throw new BusinessRuleException(ErrorCode.INVALID_STATE, "Contract must be in DRAFT state");
        }
    }
}
""",
    f"{base_path}/contract/event/ContractActivatedEvent.java": """package com.nxtfrontier.orbitt.contract.event;
import lombok.AllArgsConstructor;
import lombok.Data;
import java.util.UUID;
@Data @AllArgsConstructor public class ContractActivatedEvent { private UUID contractId; private java.math.BigDecimal totalAmount; }
""",
    f"{base_path}/contract/service/ContractService.java": """package com.nxtfrontier.orbitt.contract.service;
import com.nxtfrontier.orbitt.contract.entity.Contract;
import com.nxtfrontier.orbitt.contract.repository.ContractRepository;
import com.nxtfrontier.orbitt.contract.enums.ContractStatus;
import com.nxtfrontier.orbitt.contract.guard.ContractStateGuard;
import com.nxtfrontier.orbitt.contract.event.ContractActivatedEvent;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.util.UUID;

@Service @RequiredArgsConstructor
public class ContractService {
    private final ContractRepository contractRepository;
    private final ContractStateGuard stateGuard;
    private final ApplicationEventPublisher eventPublisher;

    @Transactional
    public Contract signContract(UUID contractId, boolean isBuyer) {
        Contract contract = contractRepository.findById(contractId)
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Contract not found"));
        
        stateGuard.assertDraft(contract);
        
        if (isBuyer) contract.setSignedByBuyer(true);
        else contract.setSignedBySeller(true);

        if (contract.isSignedByBuyer() && contract.isSignedBySeller()) {
            contract.setStatus(ContractStatus.ACTIVE);
            eventPublisher.publishEvent(new ContractActivatedEvent(contract.getId(), contract.getTotalAmount()));
        }
        return contractRepository.save(contract);
    }
}
""",

    # --- ESCROW EVENT LISTENER ---
    f"{base_path}/escrow/listener/ContractActivatedListener.java": """package com.nxtfrontier.orbitt.escrow.listener;
import com.nxtfrontier.orbitt.contract.event.ContractActivatedEvent;
import com.nxtfrontier.orbitt.escrow.entity.EscrowAccount;
import com.nxtfrontier.orbitt.escrow.enums.EscrowStatus;
import com.nxtfrontier.orbitt.escrow.repository.EscrowAccountRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.context.event.EventListener;
import org.springframework.stereotype.Component;
import java.math.BigDecimal;

@Slf4j @Component @RequiredArgsConstructor
public class ContractActivatedListener {
    private final EscrowAccountRepository escrowAccountRepository;

    @EventListener
    public void handleContractActivated(ContractActivatedEvent event) {
        log.info("Creating unfunded Escrow for active contract: {}", event.getContractId());
        EscrowAccount escrow = new EscrowAccount();
        escrow.setContractId(event.getContractId());
        escrow.setTotalAmount(event.getTotalAmount());
        escrow.setBalance(BigDecimal.ZERO);
        escrow.setStatus(EscrowStatus.UNFUNDED);
        escrowAccountRepository.save(escrow);
    }
}
""",

    # --- CACHE ---
    f"{base_path}/cache/TrustScoreCacheService.java": """package com.nxtfrontier.orbitt.cache;
import lombok.RequiredArgsConstructor;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.stereotype.Service;
import java.util.concurrent.TimeUnit;
import java.util.UUID;

@Service @RequiredArgsConstructor
public class TrustScoreCacheService {
    private final StringRedisTemplate redisTemplate;
    
    public void setScore(UUID userId, String scoreJson) {
        redisTemplate.opsForValue().set("score:user:" + userId, scoreJson, 300, TimeUnit.SECONDS);
    }
    
    public String getScore(UUID userId) {
        return redisTemplate.opsForValue().get("score:user:" + userId);
    }
    
    public void invalidate(UUID userId) {
        redisTemplate.delete("score:user:" + userId);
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
