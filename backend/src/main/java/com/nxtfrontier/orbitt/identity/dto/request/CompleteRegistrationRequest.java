package com.nxtfrontier.orbitt.identity.dto.request;

import lombok.Data;
import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotNull;

@Data
public class CompleteRegistrationRequest {
    @NotNull private String registrationToken;
    @NotNull private String firstName;
    @NotNull private String lastName;
    @NotNull @Email private String email;
    private String webNo;
}