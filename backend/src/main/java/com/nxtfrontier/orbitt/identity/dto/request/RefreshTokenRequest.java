package com.nxtfrontier.orbitt.identity.dto.request;
import lombok.Data;
import jakarta.validation.constraints.NotNull;
import java.util.UUID;
@Data public class RefreshTokenRequest { @NotNull private String email; @NotNull private String refreshToken; }
