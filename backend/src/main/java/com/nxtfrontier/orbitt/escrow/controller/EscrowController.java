package com.nxtfrontier.orbitt.escrow.controller;

import com.nxtfrontier.orbitt.escrow.dto.request.FundEscrowRequest;
import com.nxtfrontier.orbitt.escrow.entity.EscrowAccount;
import com.nxtfrontier.orbitt.escrow.service.EscrowService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/escrow")
@RequiredArgsConstructor
public class EscrowController {
    private final EscrowService escrowService;

    @PostMapping("/{contractId}/fund")
    public ApiResponse<EscrowAccount> fundEscrow(
            @PathVariable("contractId") UUID contractId,
            @Valid @RequestBody FundEscrowRequest request) {
        return ApiResponse.success(escrowService.fundEscrow(contractId, request));
    }
}
