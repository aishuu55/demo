package com.nxtfrontier.orbitt.identity.dto.request;

import lombok.Data;
import jakarta.validation.constraints.NotNull;

@Data
public class VerifyMobileOtpRequest {
    @NotNull private String registrationToken;
    @NotNull private String otp;
}