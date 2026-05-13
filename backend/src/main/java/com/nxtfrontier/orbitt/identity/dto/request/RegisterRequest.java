package com.nxtfrontier.orbitt.identity.dto.request;

import lombok.Data;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Email;

@Data
public class RegisterRequest {
    @NotNull private String firstName;
    @NotNull private String lastName;
    @NotNull @Email private String email;
    private String password;          // nullable — only populated for ADMIN/ARBITRATOR path
    @NotNull private String userType; // business, individual, arbitrator, admin
    private String mobile;
    private String webNo;
    private String companyFirmName;
}