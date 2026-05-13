package com.nxtfrontier.orbitt.reputation.repository;
import com.nxtfrontier.orbitt.reputation.entity.ReputationScore;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.UUID;
public interface ReputationScoreRepository extends JpaRepository<ReputationScore, UUID> {
    List<ReputationScore> findAllByUserId(UUID userId);
}
