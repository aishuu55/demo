package com.nxtfrontier.orbitt.asset.entity;
import com.nxtfrontier.orbitt.shared.entity.BaseEntity;
import com.nxtfrontier.orbitt.asset.enums.AssetAvailabilityStatus;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;
import java.math.BigDecimal;
import java.util.UUID;

@Entity @Table(name = "assets")
@Getter @Setter
public class Asset extends BaseEntity {
    private UUID ownerId;
    private String type;
    private BigDecimal valuationAmount;
    private String condition;
    @Enumerated(EnumType.STRING) private AssetAvailabilityStatus status;
}
