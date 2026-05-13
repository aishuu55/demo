package com.nxtfrontier.orbitt.dispute.entity;

import com.nxtfrontier.orbitt.dispute.enums.DisputeStatus;
import com.nxtfrontier.orbitt.dispute.enums.DisputeOutcome;
import com.nxtfrontier.orbitt.contract.entity.Contract;
import com.nxtfrontier.orbitt.identity.entity.User;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.time.Instant;
import java.util.UUID;

@Entity
@Table(name = "dispute_case")
@Getter @Setter
public class DisputeCase {
    @Id
    @GeneratedValue(strategy = GenerationType.AUTO)
    @Column(name = "dispute_id")
    private UUID disputeId;

    @ManyToOne
    @JoinColumn(name = "contract_id", nullable = false)
    private Contract contract;

    @ManyToOne
    @JoinColumn(name = "raised_by", nullable = false)
    private User raisedBy;

    @ManyToOne
    @JoinColumn(name = "assigned_arbitrator_id")
    private User assignedArbitrator;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false)
    private DisputeStatus status = DisputeStatus.OPEN;

    @Enumerated(EnumType.STRING)
    private DisputeOutcome outcome;

    @Column(name = "dispute_reason", nullable = false)
    private String disputeReason;

    @Column(name = "arbitrator_notes")
    private String arbitratorNotes;

    @Column(name = "created_at", nullable = false, updatable = false)
    private Instant createdAt = Instant.now();

    @Column(name = "updated_at", nullable = false)
    private Instant updatedAt = Instant.now();

    @PrePersist
    protected void onCreate() {
        createdAt = Instant.now();
        updatedAt = Instant.now();
    }

    @PreUpdate
    protected void onUpdate() {
        updatedAt = Instant.now();
    }
}
