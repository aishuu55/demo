package com.nxtfrontier.orbitt.contract.event;

import lombok.AllArgsConstructor;
import lombok.Data;
import java.math.BigDecimal;
import java.util.UUID;

@Data
@AllArgsConstructor
public class ContractSignedEvent {
    private UUID contractId;
    private UUID buyerId;
    private UUID sellerId;
    private BigDecimal totalAmount;
}
