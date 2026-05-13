package com.nxtfrontier.orbitt.escrow.listener;

import com.nxtfrontier.orbitt.contract.entity.Contract;
import com.nxtfrontier.orbitt.contract.event.ContractSignedEvent;
import com.nxtfrontier.orbitt.escrow.service.EscrowService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.context.event.EventListener;
import org.springframework.stereotype.Component;

@Slf4j
@Component
@RequiredArgsConstructor
public class ContractActivatedListener {
    // This listener is now redundant as ContractServiceImpl calls escrowService directly,
    // but we'll keep it as an example of event handling if needed for other things.
    // Or just comment it out to avoid double creation.
    
    /*
    @EventListener
    public void handleContractSigned(ContractSignedEvent event) {
        log.info("Contract signed event received for contract: {}", event.getContractId());
        // escrowService.createEscrowAccount(...) logic is already called in ContractServiceImpl.sign
    }
    */
}
