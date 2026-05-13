package com.nxtfrontier.orbitt.reputation.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.reputation.enums.ScoreTier;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.util.UUID;

@Entity @Table(name = "reputation_score")
@Getter @Setter
public class ReputationScore extends BaseEntity {
    private UUID userId;
    private Integer scoreValue;
    @Enumerated(EnumType.STRING) private ScoreTier tier;
    private String signalType;
}
