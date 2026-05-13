package com.nxtfrontier.orbitt.identity.dto.request;

import lombok.Data;
import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotNull;

@Data
public class EmailRequest {
    @NotNull @Email private String email;
}
