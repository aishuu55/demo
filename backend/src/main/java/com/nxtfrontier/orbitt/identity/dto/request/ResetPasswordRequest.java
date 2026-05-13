package com.nxtfrontier.orbitt.identity.dto.request;

import lombok.Data;
import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotNull;

@Data
public class ResetPasswordRequest {
    @NotNull @Email private String email;
    @NotNull private String otp;
    @NotNull private String newPassword;
}
