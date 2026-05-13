package com.nxtfrontier.orbitt.escrow.entity;

import com.nxtfrontier.orbitt.contract.entity.Contract;
import com.nxtfrontier.orbitt.escrow.enums.EscrowStatus;
import com.nxtfrontier.orbitt.identity.entity.User;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.UUID;

@Entity
@Table(name = "escrow_account")
@Getter @Setter
public class EscrowAccount {
    @Id
    @GeneratedValue(strategy = GenerationType.AUTO)
    @Column(name = "escrow_id")
    private UUID escrowId;

    @OneToOne
    @JoinColumn(name = "contract_id", nullable = false, unique = true)
    private Contract contract;

    @ManyToOne
    @JoinColumn(name = "escrow_agent_id")
    private User escrowAgent;

    @Column(name = "transaction_id")
    private UUID transactionId;

    @Enumerated(EnumType.STRING)
    @Column(name = "escrow_status", nullable = false)
    private EscrowStatus status = EscrowStatus.UNFUNDED;

    @Column(name = "total_amount", nullable = false)
    private BigDecimal totalAmount;

    @Column(name = "amount_released", nullable = false)
    private BigDecimal amountReleased = BigDecimal.ZERO;

    @Column(nullable = false)
    private String currency = "INR";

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
