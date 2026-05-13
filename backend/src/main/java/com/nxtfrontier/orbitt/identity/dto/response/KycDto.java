package com.nxtfrontier.orbitt.identity.dto.response;

import com.nxtfrontier.orbitt.identity.enums.KYCStatus;
import lombok.Data;
import java.time.Instant;
import java.util.UUID;

@Data
public class KycDto {
    private UUID kycId;
    private UUID userId;
    private String documentType;
    private String documentNumber;
    private String documentUrl;
    private KYCStatus verificationStatus;
    private Instant submittedAt;
}
