package com.nxtfrontier.orbitt.contract.dto.request;

import lombok.Data;
import jakarta.validation.constraints.NotNull;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.UUID;

@Data
public class ContractRequest {
    @NotNull private UUID sellerId;
    @NotNull private String title;
    @NotNull private String contractType; // SUPPLY, SERVICE, RENTAL
    @NotNull private BigDecimal totalAmount;
    @NotNull private Instant startDate;
    private Instant endDate;
    private String specialConditions;
}
