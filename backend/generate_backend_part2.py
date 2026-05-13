import os

base_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/java/com/nxtfrontier/orbitt"

files = {
    f"{base_path}/escrow/dto/request/FundEscrowRequest.java": """package com.nxtfrontier.orbitt.escrow.dto.request;
import java.math.BigDecimal;
public class FundEscrowRequest {
    private BigDecimal amount;
    private String paymentMethod;
    private String idempotencyKey;
    public BigDecimal getAmount() { return amount; }
    public void setAmount(BigDecimal amount) { this.amount = amount; }
    public String getPaymentMethod() { return paymentMethod; }
    public void setPaymentMethod(String paymentMethod) { this.paymentMethod = paymentMethod; }
    public String getIdempotencyKey() { return idempotencyKey; }
    public void setIdempotencyKey(String idempotencyKey) { this.idempotencyKey = idempotencyKey; }
}
""",

    f"{base_path}/escrow/service/EscrowService.java": """package com.nxtfrontier.orbitt.escrow.service;

import com.nxtfrontier.orbitt.escrow.entity.EscrowAccount;
import com.nxtfrontier.orbitt.escrow.repository.EscrowAccountRepository;
import com.nxtfrontier.orbitt.escrow.enums.EscrowStatus;
import com.nxtfrontier.orbitt.escrow.dto.request.FundEscrowRequest;
import org.springframework.stereotype.Service;
import java.math.BigDecimal;
import java.util.UUID;

@Service
public class EscrowService {
    private final EscrowAccountRepository escrowAccountRepository;

    public EscrowService(EscrowAccountRepository escrowAccountRepository) {
        this.escrowAccountRepository = escrowAccountRepository;
    }

    public EscrowAccount createEscrow(UUID contractId, BigDecimal totalAmount) {
        EscrowAccount escrow = new EscrowAccount();
        escrow.setContractId(contractId);
        escrow.setTotalAmount(totalAmount);
        escrow.setBalance(BigDecimal.ZERO);
        escrow.setStatus(EscrowStatus.UNFUNDED);
        return escrowAccountRepository.save(escrow);
    }

    public EscrowAccount fundEscrow(UUID contractId, FundEscrowRequest request) {
        EscrowAccount escrow = escrowAccountRepository.findByContractId(contractId)
            .orElseThrow(() -> new RuntimeException("Escrow not found"));
        if (escrow.getStatus() == EscrowStatus.FUNDED) {
            throw new RuntimeException("ESCROW_ALREADY_FUNDED");
        }
        escrow.setBalance(escrow.getBalance().add(request.getAmount()));
        escrow.setStatus(EscrowStatus.FUNDED);
        return escrowAccountRepository.save(escrow);
    }

    public EscrowAccount freezeEscrow(UUID contractId) {
        EscrowAccount escrow = escrowAccountRepository.findByContractId(contractId)
            .orElseThrow(() -> new RuntimeException("Escrow not found"));
        escrow.setStatus(EscrowStatus.DISPUTED);
        return escrowAccountRepository.save(escrow);
    }
}
""",

    f"{base_path}/escrow/controller/EscrowController.java": """package com.nxtfrontier.orbitt.escrow.controller;

import com.nxtfrontier.orbitt.escrow.dto.request.FundEscrowRequest;
import com.nxtfrontier.orbitt.escrow.entity.EscrowAccount;
import com.nxtfrontier.orbitt.escrow.service.EscrowService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController
@RequestMapping("/escrow")
public class EscrowController {
    private final EscrowService escrowService;

    public EscrowController(EscrowService escrowService) {
        this.escrowService = escrowService;
    }

    @PostMapping("/{contractId}/fund")
    public ApiResponse<EscrowAccount> fundEscrow(@PathVariable UUID contractId, @RequestBody FundEscrowRequest request) {
        return ApiResponse.success(escrowService.fundEscrow(contractId, request));
    }
}
""",

    f"{base_path}/dispute/dto/request/RaiseDisputeRequest.java": """package com.nxtfrontier.orbitt.dispute.dto.request;
import java.util.UUID;
public class RaiseDisputeRequest {
    private UUID contractId;
    private String reason;
    public UUID getContractId() { return contractId; }
    public void setContractId(UUID contractId) { this.contractId = contractId; }
    public String getReason() { return reason; }
    public void setReason(String reason) { this.reason = reason; }
}
""",

    f"{base_path}/dispute/dto/request/ResolveDisputeRequest.java": """package com.nxtfrontier.orbitt.dispute.dto.request;
import com.nxtfrontier.orbitt.dispute.enums.DisputeOutcome;
public class ResolveDisputeRequest {
    private DisputeOutcome outcome;
    private Double splitRatio;
    public DisputeOutcome getOutcome() { return outcome; }
    public void setOutcome(DisputeOutcome outcome) { this.outcome = outcome; }
    public Double getSplitRatio() { return splitRatio; }
    public void setSplitRatio(Double splitRatio) { this.splitRatio = splitRatio; }
}
""",

    f"{base_path}/dispute/service/DisputeService.java": """package com.nxtfrontier.orbitt.dispute.service;

import com.nxtfrontier.orbitt.dispute.entity.DisputeCase;
import com.nxtfrontier.orbitt.dispute.repository.DisputeCaseRepository;
import com.nxtfrontier.orbitt.dispute.enums.DisputeStatus;
import com.nxtfrontier.orbitt.dispute.dto.request.RaiseDisputeRequest;
import com.nxtfrontier.orbitt.dispute.dto.request.ResolveDisputeRequest;
import com.nxtfrontier.orbitt.escrow.service.EscrowService;
import org.springframework.stereotype.Service;
import java.util.UUID;

@Service
public class DisputeService {
    private final DisputeCaseRepository disputeCaseRepository;
    private final EscrowService escrowService;

    public DisputeService(DisputeCaseRepository disputeCaseRepository, EscrowService escrowService) {
        this.disputeCaseRepository = disputeCaseRepository;
        this.escrowService = escrowService;
    }

    public DisputeCase raiseDispute(RaiseDisputeRequest request) {
        DisputeCase dispute = new DisputeCase();
        dispute.setContractId(request.getContractId());
        dispute.setStatus(DisputeStatus.OPEN);
        disputeCaseRepository.save(dispute);
        escrowService.freezeEscrow(request.getContractId());
        return dispute;
    }

    public DisputeCase assignArbitrator(UUID disputeId, UUID arbitratorId) {
        DisputeCase dispute = disputeCaseRepository.findById(disputeId)
            .orElseThrow(() -> new RuntimeException("Dispute not found"));
        dispute.setAssignedArbitratorId(arbitratorId);
        dispute.setStatus(DisputeStatus.UNDER_REVIEW);
        return disputeCaseRepository.save(dispute);
    }

    public DisputeCase resolveDispute(UUID disputeId, ResolveDisputeRequest request) {
        DisputeCase dispute = disputeCaseRepository.findById(disputeId)
            .orElseThrow(() -> new RuntimeException("Dispute not found"));
        dispute.setOutcome(request.getOutcome());
        dispute.setStatus(DisputeStatus.RESOLVED);
        return disputeCaseRepository.save(dispute);
    }
}
""",

    f"{base_path}/dispute/controller/DisputeController.java": """package com.nxtfrontier.orbitt.dispute.controller;

import com.nxtfrontier.orbitt.dispute.entity.DisputeCase;
import com.nxtfrontier.orbitt.dispute.service.DisputeService;
import com.nxtfrontier.orbitt.dispute.dto.request.RaiseDisputeRequest;
import com.nxtfrontier.orbitt.dispute.dto.request.ResolveDisputeRequest;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController
@RequestMapping("/disputes")
public class DisputeController {
    private final DisputeService disputeService;

    public DisputeController(DisputeService disputeService) {
        this.disputeService = disputeService;
    }

    @PostMapping
    public ApiResponse<DisputeCase> raiseDispute(@RequestBody RaiseDisputeRequest request) {
        return ApiResponse.success(disputeService.raiseDispute(request));
    }

    @PostMapping("/{id}/assign/{arbitratorId}")
    public ApiResponse<DisputeCase> assignArbitrator(@PathVariable UUID id, @PathVariable UUID arbitratorId) {
        return ApiResponse.success(disputeService.assignArbitrator(id, arbitratorId));
    }

    @PostMapping("/{id}/resolve")
    public ApiResponse<DisputeCase> resolveDispute(@PathVariable UUID id, @RequestBody ResolveDisputeRequest request) {
        return ApiResponse.success(disputeService.resolveDispute(id, request));
    }
}
""",

    f"{base_path}/reputation/service/TrustScoreService.java": """package com.nxtfrontier.orbitt.reputation.service;

import com.nxtfrontier.orbitt.reputation.entity.ReputationScore;
import com.nxtfrontier.orbitt.reputation.repository.ReputationScoreRepository;
import com.nxtfrontier.orbitt.reputation.enums.ScoreTier;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.UUID;

@Service
public class TrustScoreService {
    private final ReputationScoreRepository repository;

    public TrustScoreService(ReputationScoreRepository repository) {
        this.repository = repository;
    }

    public ReputationScore getLatestScore(UUID userId) {
        List<ReputationScore> scores = repository.findAllByUserId(userId);
        if (scores.isEmpty()) {
            ReputationScore score = new ReputationScore();
            score.setUserId(userId);
            score.setScoreValue(50);
            score.setTier(ScoreTier.SILVER);
            return score;
        }
        return scores.get(scores.size() - 1);
    }
}
""",

    f"{base_path}/reputation/controller/ReputationController.java": """package com.nxtfrontier.orbitt.reputation.controller;

import com.nxtfrontier.orbitt.reputation.entity.ReputationScore;
import com.nxtfrontier.orbitt.reputation.service.TrustScoreService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController
@RequestMapping("/reputation")
public class ReputationController {
    private final TrustScoreService trustScoreService;

    public ReputationController(TrustScoreService trustScoreService) {
        this.trustScoreService = trustScoreService;
    }

    @GetMapping("/{userId}")
    public ApiResponse<ReputationScore> getScore(@PathVariable UUID userId) {
        return ApiResponse.success(trustScoreService.getLatestScore(userId));
    }
}
"""
}

for path in files.keys():
    dir_path = os.path.dirname(path)
    os.makedirs(dir_path, exist_ok=True)
    with open(path, "w") as f:
        f.write(files[path])

print(f"Generated {len(files)} files successfully.")
