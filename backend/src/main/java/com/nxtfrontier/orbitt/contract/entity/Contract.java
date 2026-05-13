package com.nxtfrontier.orbitt.contract.entity;

import com.nxtfrontier.orbitt.contract.enums.ContractStatus;
import com.nxtfrontier.orbitt.identity.entity.User;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

@Entity
@Table(name = "contracts")
@Getter @Setter
public class Contract {
    @Id
    @GeneratedValue(strategy = GenerationType.AUTO)
    @Column(name = "contract_id")
    private UUID contractId;

    @ManyToOne
    @JoinColumn(name = "buyer_id", nullable = false)
    private User buyer;

    @ManyToOne
    @JoinColumn(name = "seller_id", nullable = false)
    private User seller;

    @Column(name = "escrow_id")
    private UUID escrowId;

    @Column(name = "contract_type", nullable = false)
    private String contractType; // SUPPLY, SERVICE, RENTAL

    @Enumerated(EnumType.STRING)
    @Column(name = "contract_status", nullable = false)
    private ContractStatus status = ContractStatus.DRAFT;

    @Column(nullable = false)
    private String title;

    @Column(name = "start_date", nullable = false)
    private Instant startDate;

    @Column(name = "end_date")
    private Instant endDate;

    @Column(name = "total_amount", nullable = false)
    private BigDecimal totalAmount;

    @Column(nullable = false)
    private String currency = "INR";

    @Column(name = "special_conditions")
    private String specialConditions;

    @Column(name = "renew_conditions")
    private String renewConditions;

    @Column(name = "amount_released", nullable = false)
    private BigDecimal amountReleased = BigDecimal.ZERO;

    @Column(name = "signed_by_buyer", nullable = false)
    private boolean signedByBuyer = false;

    @Column(name = "signed_by_seller", nullable = false)
    private boolean signedBySeller = false;

    @Column(name = "digitally_signed_at")
    private Instant digitallySignedAt;

    @Column(name = "created_at", nullable = false, updatable = false)
    private Instant createdAt = Instant.now();

    @Column(name = "updated_at", nullable = false)
    private Instant updatedAt = Instant.now();

    @OneToMany(mappedBy = "contract", cascade = CascadeType.ALL, orphanRemoval = true)
    private List<Milestone> milestones = new ArrayList<>();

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
