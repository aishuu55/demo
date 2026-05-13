package com.nxtfrontier.orbitt.dispute.service;

import com.nxtfrontier.orbitt.dispute.entity.DisputeCase;
import com.nxtfrontier.orbitt.dispute.repository.DisputeCaseRepository;
import com.nxtfrontier.orbitt.dispute.enums.DisputeStatus;
import com.nxtfrontier.orbitt.dispute.dto.request.RaiseDisputeRequest;
import com.nxtfrontier.orbitt.dispute.dto.request.ResolveDisputeRequest;
import com.nxtfrontier.orbitt.contract.entity.Contract;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.util.UUID;

@Service
@RequiredArgsConstructor
public class DisputeService {
    private final DisputeCaseRepository disputeCaseRepository;

    @Transactional
    public DisputeCase raiseDispute(RaiseDisputeRequest request) {
        DisputeCase dispute = new DisputeCase();
        
        Contract contract = new Contract();
        contract.setContractId(request.getContractId());
        dispute.setContract(contract);
        
        dispute.setDisputeReason(request.getReason());
        dispute.setStatus(DisputeStatus.OPEN);
        
        return disputeCaseRepository.save(dispute);
    }

    @Transactional
    public DisputeCase assignArbitrator(UUID disputeId, UUID arbitratorId) {
        DisputeCase dispute = disputeCaseRepository.findById(disputeId)
            .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Dispute not found"));
        
        User arbitrator = new User();
        arbitrator.setUserId(arbitratorId);
        dispute.setAssignedArbitrator(arbitrator);
        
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
