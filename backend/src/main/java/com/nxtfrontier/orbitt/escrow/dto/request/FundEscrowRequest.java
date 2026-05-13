package com.nxtfrontier.orbitt.escrow.dto.request;
import jakarta.validation.constraints.DecimalMin;
import jakarta.validation.constraints.NotNull;
import lombok.Data;
import java.math.BigDecimal;

@Data public class FundEscrowRequest {
    @NotNull @DecimalMin("1.0") private BigDecimal amount;
    @NotNull private String paymentMethod;
    @NotNull private String idempotencyKey;
}
