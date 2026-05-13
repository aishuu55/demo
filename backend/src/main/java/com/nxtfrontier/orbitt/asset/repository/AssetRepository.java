package com.nxtfrontier.orbitt.asset.repository;
import com.nxtfrontier.orbitt.asset.entity.Asset;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.UUID;
public interface AssetRepository extends JpaRepository<Asset, UUID> {
    List<Asset> findByOwnerId(UUID ownerId);
}
