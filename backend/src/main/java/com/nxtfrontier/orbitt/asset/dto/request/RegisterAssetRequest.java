package com.nxtfrontier.orbitt.asset.dto.request;
import lombok.Data;
import jakarta.validation.constraints.NotNull;
import java.math.BigDecimal;
@Data public class RegisterAssetRequest {
    @NotNull private String type;
    @NotNull private BigDecimal valuationAmount;
    private String condition;
}
