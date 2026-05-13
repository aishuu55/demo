package com.nxtfrontier.orbitt.identity.repository;

import com.nxtfrontier.orbitt.identity.entity.AuthRecord;
import com.nxtfrontier.orbitt.identity.entity.User;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.UUID;

public interface AuthRecordRepository extends JpaRepository<AuthRecord, UUID> {
    Optional<AuthRecord> findByUser(User user);
    Optional<AuthRecord> findByUser_UserId(UUID userId);
    Optional<AuthRecord> findByUser_Email(String email);
}
