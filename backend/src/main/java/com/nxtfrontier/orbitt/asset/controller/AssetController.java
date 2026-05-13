package com.nxtfrontier.orbitt.asset.controller;
import com.nxtfrontier.orbitt.asset.dto.request.RegisterAssetRequest;
import com.nxtfrontier.orbitt.asset.entity.Asset;
import com.nxtfrontier.orbitt.asset.service.AssetService;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController @RequestMapping("/assets") @RequiredArgsConstructor
public class AssetController {
    private final AssetService assetService;
    
    @PostMapping
    public ApiResponse<Asset> registerAsset(@Valid @RequestBody RegisterAssetRequest request) {
        // Mocking authenticated user ID for now
        return ApiResponse.success(assetService.registerAsset(request, UUID.randomUUID()));
    }
}
