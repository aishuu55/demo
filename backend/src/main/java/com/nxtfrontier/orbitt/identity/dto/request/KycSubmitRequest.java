package com.nxtfrontier.orbitt.identity.dto.request;
import lombok.Data;
import jakarta.validation.constraints.NotNull;
@Data public class KycSubmitRequest {
    @NotNull private String documentType; // AADHAAR, PAN, GSTIN
    @NotNull private String documentNumber;
}
