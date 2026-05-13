package com.nxtfrontier.orbitt.dispute.dto.request;
import com.nxtfrontier.orbitt.dispute.enums.DisputeOutcome;
import lombok.Data;
import jakarta.validation.constraints.NotNull;
@Data public class ResolveDisputeRequest { @NotNull private DisputeOutcome outcome; private Double splitRatio; }
