package com.nxtfrontier.orbitt.identity.dto.request;



import lombok.Data;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;

@Data
public class InitiateRegistrationRequest {
    @NotNull
    @Pattern(regexp = "^[6-9]\\d{9}$", message = "Invalid Indian mobile number")
    private String mobile;

    @NotNull
    private String userType; // business, individual — NOT admin/arbitrator

    private String companyFirmName; // required if userType = business
}
