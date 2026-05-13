package com.nxtfrontier.orbitt.dispute.controller;
import com.nxtfrontier.orbitt.dispute.entity.DisputeCase;
import com.nxtfrontier.orbitt.dispute.service.DisputeService;
import com.nxtfrontier.orbitt.dispute.dto.request.RaiseDisputeRequest;
import com.nxtfrontier.orbitt.dispute.dto.request.ResolveDisputeRequest;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController @RequestMapping("/disputes") @RequiredArgsConstructor
public class DisputeController {
    private final DisputeService disputeService;

    @PostMapping
    public ApiResponse<DisputeCase> raiseDispute(@Valid @RequestBody RaiseDisputeRequest request) {
        return ApiResponse.success(disputeService.raiseDispute(request));
    }

    @PostMapping("/{id}/assign/{arbitratorId}")
    public ApiResponse<DisputeCase> assignArbitrator(@PathVariable("id") UUID id, @PathVariable("arbitratorId") UUID arbitratorId) {
        return ApiResponse.success(disputeService.assignArbitrator(id, arbitratorId));
    }

    @PostMapping("/{id}/resolve")
    public ApiResponse<DisputeCase> resolveDispute(@PathVariable("id") UUID id, @Valid @RequestBody ResolveDisputeRequest request) {
        return ApiResponse.success(disputeService.resolveDispute(id, request));
    }
}
