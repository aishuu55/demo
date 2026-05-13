package com.nxtfrontier.orbitt.identity.controller;

import com.nxtfrontier.orbitt.identity.dto.request.KycSubmitRequest;
import com.nxtfrontier.orbitt.identity.dto.request.KycVerifyRequest;
import com.nxtfrontier.orbitt.identity.dto.response.KycDto;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.service.KycService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/kyc")
@RequiredArgsConstructor
public class KycController {

    private final KycService kycService;

    @PostMapping(value = "/submit", consumes = "multipart/form-data")
    public ApiResponse<KycDto> submitKyc(
            @AuthenticationPrincipal User user,
            @RequestPart("file") MultipartFile file,
            @RequestParam("documentType") String documentType,
            @RequestParam("documentNumber") String documentNumber) {

        KycSubmitRequest request = new KycSubmitRequest();
        request.setDocumentType(documentType);
        request.setDocumentNumber(documentNumber);
        return ApiResponse.success(kycService.submit(user.getUserId(), request, file));
    }

    @GetMapping("/{userId}/status")
    public ApiResponse<KycDto> getKycStatus(@PathVariable("userId") UUID userId) {
        return ApiResponse.success(kycService.getStatus(userId));
    }

    @GetMapping("/pending")
    @PreAuthorize("hasRole('ADMIN')")
    public ApiResponse<Page<KycDto>> listPending(Pageable pageable) {
        return ApiResponse.success(kycService.listPending(pageable));
    }

    @PatchMapping("/{kycId}/verify")
    @PreAuthorize("hasRole('ADMIN')")
    public ApiResponse<KycDto> verifyKyc(
            @PathVariable("kycId") UUID kycId,
            @AuthenticationPrincipal User admin,
            @RequestBody @Valid KycVerifyRequest request) {
        return ApiResponse.success(kycService.verify(kycId, request.isApproved(), admin.getUserId()));
    }
}