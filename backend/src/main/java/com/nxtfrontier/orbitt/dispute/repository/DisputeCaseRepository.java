package com.nxtfrontier.orbitt.dispute.repository;
import com.nxtfrontier.orbitt.dispute.entity.DisputeCase;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.UUID;
public interface DisputeCaseRepository extends JpaRepository<DisputeCase, UUID> {}
