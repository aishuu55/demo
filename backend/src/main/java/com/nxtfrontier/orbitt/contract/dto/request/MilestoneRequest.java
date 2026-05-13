package com.nxtfrontier.orbitt.contract.dto.request;

import lombok.Data;
import jakarta.validation.constraints.NotNull;
import java.math.BigDecimal;
import java.time.Instant;

@Data
public class MilestoneRequest {
    @NotNull private String title;
    private String description;
    @NotNull private BigDecimal amount;
    @NotNull private int sequenceOrder;
    private Instant dueDate;
}
