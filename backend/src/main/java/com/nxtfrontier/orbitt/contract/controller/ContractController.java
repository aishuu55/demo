package com.nxtfrontier.orbitt.contract.controller;

import com.nxtfrontier.orbitt.contract.dto.request.ContractRequest;
import com.nxtfrontier.orbitt.contract.dto.request.MilestoneRequest;
import com.nxtfrontier.orbitt.contract.dto.response.ContractDto;
import com.nxtfrontier.orbitt.contract.enums.ContractStatus;
import com.nxtfrontier.orbitt.contract.service.ContractService;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/contracts")
@RequiredArgsConstructor
public class ContractController {
    private final ContractService contractService;

    @PostMapping
    public ApiResponse<ContractDto> createContract(
            @AuthenticationPrincipal User user,
            @Valid @RequestBody ContractRequest request) {
        return ApiResponse.success(contractService.create(user.getUserId(), request));
    }

    @PostMapping("/{id}/sign")
    public ApiResponse<ContractDto> signContract(
            @PathVariable("id") UUID id,
            @AuthenticationPrincipal User user) {
        return ApiResponse.success(contractService.sign(id, user.getUserId()));
    }

    @GetMapping("/{id}")
    public ApiResponse<ContractDto> getContract(@PathVariable("id") UUID id) {
        return ApiResponse.success(contractService.getById(id));
    }

    @GetMapping
    public ApiResponse<Page<ContractDto>> listContracts(
            @AuthenticationPrincipal User user,
            @RequestParam(name = "status", required = false) ContractStatus status,
            Pageable pageable) {
        return ApiResponse.success(contractService.list(user.getUserId(), status, pageable));
    }

    @PostMapping("/{id}/cancel")
    public ApiResponse<ContractDto> cancelContract(
            @PathVariable("id") UUID id,
            @AuthenticationPrincipal User user) {
        return ApiResponse.success(contractService.cancel(id, user.getUserId()));
    }

    @PostMapping("/{id}/milestones")
    public ApiResponse<ContractDto> addMilestone(
            @PathVariable("id") UUID id,
            @Valid @RequestBody MilestoneRequest request) {
        return ApiResponse.success(contractService.addMilestone(id, request));
    }
}
