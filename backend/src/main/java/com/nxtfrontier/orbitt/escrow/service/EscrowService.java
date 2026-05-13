package com.nxtfrontier.orbitt.escrow.service;

import com.nxtfrontier.orbitt.contract.entity.Contract;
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

@Service
@RequiredArgsConstructor
public class EscrowService {
    private final EscrowAccountRepository escrowAccountRepository;
    private final PaymentGatewayClient paymentGatewayClient;
    private final StringRedisTemplate redisTemplate;

    @Transactional
    public EscrowAccount createEscrowAccount(Contract contract) {
        if (escrowAccountRepository.findByContract_ContractId(contract.getContractId()).isPresent()) {
            throw new BusinessRuleException(ErrorCode.INVALID_STATE, "Escrow already exists for this contract");
        }

        EscrowAccount escrow = new EscrowAccount();
        escrow.setContract(contract);
        escrow.setTotalAmount(contract.getTotalAmount());
        escrow.setStatus(EscrowStatus.UNFUNDED);
        escrow.setCurrency(contract.getCurrency());
        
        return escrowAccountRepository.save(escrow);
    }

    @Transactional
    public EscrowAccount fundEscrow(UUID contractId, FundEscrowRequest request) {
        String redisKey = "idempotency:fund:" + request.getIdempotencyKey();
        Boolean isSet = redisTemplate.opsForValue().setIfAbsent(redisKey, "PENDING", 10, TimeUnit.MINUTES);
        if (Boolean.FALSE.equals(isSet)) {
            throw new BusinessRuleException(ErrorCode.IDEMPOTENCY_CONFLICT, "Duplicate fund request detected.");
        }

        EscrowAccount escrow = escrowAccountRepository.findByContract_ContractId(contractId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Escrow not found"));

        if (escrow.getStatus() == EscrowStatus.FUNDED) {
            throw new BusinessRuleException(ErrorCode.INVALID_STATE, "Escrow already funded");
        }

        // Razorpay integration placeholder
        String gatewayRef = paymentGatewayClient.initiateCharge(contractId, request.getAmount());

        // For now, assume success
        escrow.setAmountReleased(BigDecimal.ZERO); // Balance logic might differ
        escrow.setStatus(EscrowStatus.FUNDED);
        
        redisTemplate.opsForValue().set(redisKey, "SUCCESS", 10, TimeUnit.MINUTES);
        return escrowAccountRepository.save(escrow);
    }
}
