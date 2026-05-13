package com.nxtfrontier.orbitt.identity.repository;

import com.nxtfrontier.orbitt.identity.entity.KYCRecord;
import com.nxtfrontier.orbitt.identity.enums.KYCStatus;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.UUID;

public interface KYCRecordRepository extends JpaRepository<KYCRecord, UUID> {
    Optional<KYCRecord> findByUser_UserId(UUID userId);
    Page<KYCRecord> findByVerificationStatus(KYCStatus status, Pageable pageable);
}
