package com.nxtfrontier.orbitt.identity.entity;

import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.time.Instant;
import java.util.UUID;

@Entity
@Table(name = "authentication_system")
@Getter @Setter
public class AuthRecord {
    @Id
    @GeneratedValue(strategy = GenerationType.AUTO)
    @Column(name = "auth_id")
    private UUID authId;

    @OneToOne
    @JoinColumn(name = "user_id", nullable = false, unique = true)
    private User user;

    @Column(name = "password_hash")
    private String passwordHash;

    @Column(name = "last_login")
    private Instant lastLogin;

    @Column(name = "token_version", nullable = false)
    private int tokenVersion = 0;
}
