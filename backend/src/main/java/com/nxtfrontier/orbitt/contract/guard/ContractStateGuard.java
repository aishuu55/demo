package com.nxtfrontier.orbitt.contract.guard;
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
