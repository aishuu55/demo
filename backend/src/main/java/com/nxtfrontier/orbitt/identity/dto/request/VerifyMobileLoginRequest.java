package com.nxtfrontier.orbitt.identity.dto.request;

import lombok.Data;
import jakarta.validation.constraints.NotNull;

@Data
public class VerifyMobileLoginRequest {
    @NotNull private String mobile;
    @NotNull private String otp;
}