package com.nxtfrontier.orbitt.identity.dto.response;

import com.nxtfrontier.orbitt.identity.enums.UserRole;
import com.nxtfrontier.orbitt.identity.enums.KYCStatus;
import lombok.Data;
import java.math.BigDecimal;
import java.util.UUID;

@Data
public class UserDto {
    private UUID userId;
    private String userType;
    private String firstName;
    private String lastName;
    private String email;
    private String webNo;
    private String companyFirmName;
    private KYCStatus kycStatus;
    private UserRole userRole;
    private BigDecimal behaviouralScore;
}
