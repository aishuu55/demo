package com.nxtfrontier.orbitt.identity.dto.request;

import lombok.Data;
import jakarta.validation.constraints.NotNull;

@Data
public class MobileLoginRequest {
    @NotNull private String mobile;
}