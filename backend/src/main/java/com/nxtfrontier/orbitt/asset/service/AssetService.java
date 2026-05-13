package com.nxtfrontier.orbitt.asset.service;
import com.nxtfrontier.orbitt.asset.entity.Asset;
import com.nxtfrontier.orbitt.asset.repository.AssetRepository;
import com.nxtfrontier.orbitt.asset.dto.request.RegisterAssetRequest;
import com.nxtfrontier.orbitt.asset.enums.AssetAvailabilityStatus;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.util.List;
import java.util.UUID;

@Service @RequiredArgsConstructor
public class AssetService {
    private final AssetRepository assetRepository;

    @Transactional
    public Asset registerAsset(RegisterAssetRequest req, UUID ownerId) {
        Asset asset = new Asset();
        asset.setOwnerId(ownerId);
        asset.setType(req.getType());
        asset.setValuationAmount(req.getValuationAmount());
        asset.setCondition(req.getCondition());
        asset.setStatus(AssetAvailabilityStatus.AVAILABLE);
        return assetRepository.save(asset);
    }
}
