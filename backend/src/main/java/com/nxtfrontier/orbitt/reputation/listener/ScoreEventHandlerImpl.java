package com.nxtfrontier.orbitt.reputation.listener;
import com.nxtfrontier.orbitt.reputation.event.KycVerifiedEvent;
import com.nxtfrontier.orbitt.reputation.entity.ReputationScore;
import com.nxtfrontier.orbitt.reputation.enums.ScoreTier;
import com.nxtfrontier.orbitt.reputation.repository.ReputationScoreRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.context.event.EventListener;
import org.springframework.scheduling.annotation.Async;
import org.springframework.stereotype.Component;

@Slf4j @Component @RequiredArgsConstructor
public class ScoreEventHandlerImpl {
    private final ReputationScoreRepository repository;

    @Async
    @EventListener
    public void handleKycVerified(KycVerifiedEvent event) {
        log.info("TrustScore Event: KYC Verified for user: {}", event.getUserId());
        ReputationScore score = new ReputationScore();
        score.setUserId(event.getUserId());
        score.setScoreValue(10); // initial boost
        score.setTier(ScoreTier.SILVER);
        score.setSignalType("KYC_VERIFIED");
        repository.save(score);
    }
}
