package com.nxtfrontier.orbitt.identity.service;

import com.nxtfrontier.orbitt.identity.entity.KYCRecord;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.repository.KYCRecordRepository;
import com.nxtfrontier.orbitt.identity.repository.UserRepository;
import com.nxtfrontier.orbitt.identity.dto.request.KycSubmitRequest;
import com.nxtfrontier.orbitt.identity.dto.response.KycDto;
import com.nxtfrontier.orbitt.identity.enums.KYCStatus;
import com.nxtfrontier.orbitt.reputation.event.KycVerifiedEvent;
import com.nxtfrontier.orbitt.storage.S3StorageService;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;

import java.time.Instant;
import java.util.UUID;

@Service
@RequiredArgsConstructor
public class KycService {
    private final KYCRecordRepository kycRepository;
    private final UserRepository userRepository;
    private final S3StorageService s3StorageService;
    private final ApplicationEventPublisher eventPublisher;

    @Transactional
    public KycDto submit(UUID userId, KycSubmitRequest req, MultipartFile file) {
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "User not found"));

        String documentUrl = s3StorageService.uploadDocument(file, userId);

        KYCRecord record = new KYCRecord();
        record.setUser(user);
        record.setDocumentType(req.getDocumentType());
        record.setDocumentNumber(req.getDocumentNumber());
        record.setDocumentUrl(documentUrl);
        record.setVerificationStatus(KYCStatus.PENDING);
        
        record = kycRepository.save(record);
        return mapToDto(record);
    }

    @Transactional
    public KycDto verify(UUID kycId, boolean approved, UUID adminId) {
        KYCRecord record = kycRepository.findById(kycId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "KYC Record not found"));

        User admin = userRepository.findById(adminId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Admin not found"));

        record.setVerificationStatus(approved ? KYCStatus.VERIFIED : KYCStatus.REJECTED);
        record.setVerifiedBy(admin);
        record.setUpdatedAt(Instant.now());
        
        record = kycRepository.save(record);

        User user = record.getUser();
        user.setKycStatus(record.getVerificationStatus());
        userRepository.save(user);

        if (approved) {
            eventPublisher.publishEvent(new KycVerifiedEvent(user.getUserId()));
        }

        return mapToDto(record);
    }

    public KycDto getStatus(UUID userId) {
        KYCRecord record = kycRepository.findByUser_UserId(userId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "KYC not found for user"));
        return mapToDto(record);
    }

    public Page<KycDto> listPending(Pageable pageable) {
        return kycRepository.findByVerificationStatus(KYCStatus.PENDING, pageable)
                .map(this::mapToDto);
    }

    private KycDto mapToDto(KYCRecord record) {
        KycDto dto = new KycDto();
        dto.setKycId(record.getKycId());
        dto.setUserId(record.getUser().getUserId());
        dto.setDocumentType(record.getDocumentType());
        dto.setDocumentNumber(record.getDocumentNumber());
        dto.setDocumentUrl(record.getDocumentUrl());
        dto.setVerificationStatus(record.getVerificationStatus());
        dto.setSubmittedAt(record.getSubmittedAt());
        return dto;
    }
}
