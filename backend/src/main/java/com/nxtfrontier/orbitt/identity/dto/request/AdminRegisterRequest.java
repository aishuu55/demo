package com.nxtfrontier.orbitt.identity.dto.request;

import lombok.Data;
import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;

@Data
public class AdminRegisterRequest {
    @NotNull private String firstName;
    @NotNull private String lastName;
    @NotNull @Email private String email;
    @NotNull @Size(min = 8) private String password;
    @NotNull private String userType; // arbitrator, admin
    private String mobile;
}