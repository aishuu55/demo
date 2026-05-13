package com.nxtfrontier.orbitt.identity.entity;

import com.nxtfrontier.orbitt.identity.enums.UserRole;
import com.nxtfrontier.orbitt.identity.enums.KYCStatus;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.UUID;

@Entity
@Table(name = "users")
@Getter @Setter
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.AUTO)
    @Column(name = "user_id")
    private UUID userId;

    @Column(name = "user_type", nullable = false)
    private String userType;

    @Column(name = "first_name", nullable = false)
    private String firstName;

    @Column(name = "last_name", nullable = false)
    private String lastName;

    @Column(nullable = false, unique = true)
    private String email;

    @Column(unique = true)
    private String mobile;

    @Column(name = "web_no")
    private String webNo;

    @Column(name = "company_firm_name")
    private String companyFirmName;

    @Enumerated(EnumType.STRING)
    @Column(name = "kyc_status", nullable = false)
    private KYCStatus kycStatus = KYCStatus.PENDING;

    @Enumerated(EnumType.STRING)
    @Column(name = "user_role", nullable = false)
    private UserRole userRole;

    @Column(name = "behavioural_score")
    private BigDecimal behaviouralScore;

    @Column(name = "rating_review")
    private String ratingReview;

    @Column(name = "created_at", nullable = false, updatable = false)
    private Instant createdAt = Instant.now();

    @Column(name = "updated_at", nullable = false)
    private Instant updatedAt = Instant.now();

    @Column(name = "email_verified", nullable = false)
    private boolean emailVerified = false;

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
