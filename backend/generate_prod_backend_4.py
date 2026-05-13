import os

base_path = "/home/kanthraju/Desktop/NxtFrontier/dev/final-orbitt/orbitt-system/backend/src/main/java/com/nxtfrontier/orbitt"

files = {
    # --- ASSET CONTROLLER ---
    f"{base_path}/asset/controller/AssetController.java": """package com.nxtfrontier.orbitt.asset.controller;
import com.nxtfrontier.orbitt.asset.dto.request.RegisterAssetRequest;
import com.nxtfrontier.orbitt.asset.entity.Asset;
import com.nxtfrontier.orbitt.asset.service.AssetService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController @RequestMapping("/assets") @RequiredArgsConstructor
public class AssetController {
    private final AssetService assetService;
    
    @PostMapping
    public ApiResponse<Asset> registerAsset(@Valid @RequestBody RegisterAssetRequest request) {
        // Mocking authenticated user ID for now
        return ApiResponse.success(assetService.registerAsset(request, UUID.randomUUID()));
    }
}
""",

    # --- ESCROW CONTROLLER ---
    f"{base_path}/escrow/controller/EscrowController.java": """package com.nxtfrontier.orbitt.escrow.controller;
import com.nxtfrontier.orbitt.escrow.dto.request.FundEscrowRequest;
import com.nxtfrontier.orbitt.escrow.entity.EscrowAccount;
import com.nxtfrontier.orbitt.escrow.service.EscrowService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController @RequestMapping("/escrow") @RequiredArgsConstructor
public class EscrowController {
    private final EscrowService escrowService;
    
    @PostMapping("/{contractId}/fund")
    public ApiResponse<EscrowAccount> fundEscrow(@PathVariable UUID contractId, @Valid @RequestBody FundEscrowRequest request) {
        return ApiResponse.success(escrowService.fundEscrow(contractId, request));
    }
}
""",

    # --- CONTRACT CONTROLLER ---
    f"{base_path}/contract/controller/ContractController.java": """package com.nxtfrontier.orbitt.contract.controller;
import com.nxtfrontier.orbitt.contract.entity.Contract;
import com.nxtfrontier.orbitt.contract.service.ContractService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController @RequestMapping("/contracts") @RequiredArgsConstructor
public class ContractController {
    private final ContractService contractService;
    
    @PostMapping("/{id}/sign")
    public ApiResponse<Contract> signContract(@PathVariable UUID id, @RequestParam boolean isBuyer) {
        return ApiResponse.success(contractService.signContract(id, isBuyer));
    }
}
""",

    # --- REPUTATION CONTROLLER ---
    f"{base_path}/reputation/controller/ReputationController.java": """package com.nxtfrontier.orbitt.reputation.controller;
import com.nxtfrontier.orbitt.reputation.entity.ReputationScore;
import com.nxtfrontier.orbitt.reputation.repository.ReputationScoreRepository;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController @RequestMapping("/reputation") @RequiredArgsConstructor
public class ReputationController {
    private final ReputationScoreRepository repository;
    
    @GetMapping("/{userId}")
    public ApiResponse<ReputationScore> getScore(@PathVariable UUID userId) {
        var scores = repository.findAllByUserId(userId);
        return scores.isEmpty() ? ApiResponse.success(null) : ApiResponse.success(scores.get(scores.size() - 1));
    }
}
""",

    # --- DISPUTE MODULE ---
    f"{base_path}/dispute/enums/DisputeStatus.java": "package com.nxtfrontier.orbitt.dispute.enums; public enum DisputeStatus { OPEN, UNDER_REVIEW, RESOLVED, CLOSED, WITHDRAWN }",
    f"{base_path}/dispute/enums/DisputeOutcome.java": "package com.nxtfrontier.orbitt.dispute.enums; public enum DisputeOutcome { BUYER_WIN, SELLER_WIN, SPLIT, WITHDRAWN }",
    f"{base_path}/dispute/entity/DisputeCase.java": """package com.nxtfrontier.orbitt.dispute.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.dispute.enums.DisputeStatus;
import com.nxtfrontier.orbitt.dispute.enums.DisputeOutcome;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.util.UUID;

@Entity @Table(name = "dispute_case")
@Getter @Setter
public class DisputeCase extends BaseEntity {
    private UUID contractId;
    private UUID assignedArbitratorId;
    @Enumerated(EnumType.STRING) private DisputeStatus status;
    @Enumerated(EnumType.STRING) private DisputeOutcome outcome;
}
""",
    f"{base_path}/dispute/repository/DisputeCaseRepository.java": """package com.nxtfrontier.orbitt.dispute.repository;
import com.nxtfrontier.orbitt.dispute.entity.DisputeCase;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.UUID;
public interface DisputeCaseRepository extends JpaRepository<DisputeCase, UUID> {}
""",
    f"{base_path}/dispute/dto/request/RaiseDisputeRequest.java": """package com.nxtfrontier.orbitt.dispute.dto.request;
import lombok.Data;
import jakarta.validation.constraints.NotNull;
import java.util.UUID;
@Data public class RaiseDisputeRequest { @NotNull private UUID contractId; @NotNull private String reason; }
""",
    f"{base_path}/dispute/dto/request/ResolveDisputeRequest.java": """package com.nxtfrontier.orbitt.dispute.dto.request;
import com.nxtfrontier.orbitt.dispute.enums.DisputeOutcome;
import lombok.Data;
import jakarta.validation.constraints.NotNull;
@Data public class ResolveDisputeRequest { @NotNull private DisputeOutcome outcome; private Double splitRatio; }
""",
    f"{base_path}/dispute/service/DisputeService.java": """package com.nxtfrontier.orbitt.dispute.service;
import com.nxtfrontier.orbitt.dispute.entity.DisputeCase;
import com.nxtfrontier.orbitt.dispute.repository.DisputeCaseRepository;
import com.nxtfrontier.orbitt.dispute.enums.DisputeStatus;
import com.nxtfrontier.orbitt.dispute.dto.request.RaiseDisputeRequest;
import com.nxtfrontier.orbitt.dispute.dto.request.ResolveDisputeRequest;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.util.UUID;

@Service @RequiredArgsConstructor
public class DisputeService {
    private final DisputeCaseRepository disputeCaseRepository;

    @Transactional
    public DisputeCase raiseDispute(RaiseDisputeRequest request) {
        DisputeCase dispute = new DisputeCase();
        dispute.setContractId(request.getContractId());
        dispute.setStatus(DisputeStatus.OPEN);
        return disputeCaseRepository.save(dispute);
    }

    @Transactional
    public DisputeCase assignArbitrator(UUID disputeId, UUID arbitratorId) {
        DisputeCase dispute = disputeCaseRepository.findById(disputeId)
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Dispute not found"));
        dispute.setAssignedArbitratorId(arbitratorId);
        dispute.setStatus(DisputeStatus.UNDER_REVIEW);
        return disputeCaseRepository.save(dispute);
    }

    @Transactional
    public DisputeCase resolveDispute(UUID disputeId, ResolveDisputeRequest request) {
        DisputeCase dispute = disputeCaseRepository.findById(disputeId)
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Dispute not found"));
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
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController @RequestMapping("/disputes") @RequiredArgsConstructor
public class DisputeController {
    private final DisputeService disputeService;

    @PostMapping
    public ApiResponse<DisputeCase> raiseDispute(@Valid @RequestBody RaiseDisputeRequest request) {
        return ApiResponse.success(disputeService.raiseDispute(request));
    }

    @PostMapping("/{id}/assign/{arbitratorId}")
    public ApiResponse<DisputeCase> assignArbitrator(@PathVariable UUID id, @PathVariable UUID arbitratorId) {
        return ApiResponse.success(disputeService.assignArbitrator(id, arbitratorId));
    }

    @PostMapping("/{id}/resolve")
    public ApiResponse<DisputeCase> resolveDispute(@PathVariable UUID id, @Valid @RequestBody ResolveDisputeRequest request) {
        return ApiResponse.success(disputeService.resolveDispute(id, request));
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
