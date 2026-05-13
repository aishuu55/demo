package com.nxtfrontier.orbitt.dispute.dto.request;
import lombok.Data;
import jakarta.validation.constraints.NotNull;
import java.util.UUID;
@Data public class RaiseDisputeRequest { @NotNull private UUID contractId; @NotNull private String reason; }
