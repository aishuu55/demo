package com.nxtfrontier.orbitt.identity.dto.request;

import lombok.Data;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Email;

@Data
public class LoginRequest {
    @NotNull @Email private String email;
    @NotNull private String password; // ADMIN / ARBITRATOR only — business users use /auth/login/otp/*
}