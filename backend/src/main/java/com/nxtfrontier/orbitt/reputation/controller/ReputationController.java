package com.nxtfrontier.orbitt.reputation.controller;
import com.nxtfrontier.orbitt.reputation.entity.ReputationScore;
import com.nxtfrontier.orbitt.reputation.repository.ReputationScoreRepository;
import com.nxtfrontier.orbitt.shared.dto.ApiResponse;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import java.util.UUID;

@RestController @RequestMapping("/reputation") @RequiredArgsConstructor
public class ReputationController {
    private final ReputationScoreRepository repository;
    
    @GetMapping("/{userId}")
    public ApiResponse<ReputationScore> getScore(@PathVariable("userId") UUID userId) {
        var scores = repository.findAllByUserId(userId);
        return scores.isEmpty() ? ApiResponse.success(null) : ApiResponse.success(scores.get(scores.size() - 1));
    }
}
