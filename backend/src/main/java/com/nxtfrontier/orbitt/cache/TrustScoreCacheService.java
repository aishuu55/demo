package com.nxtfrontier.orbitt.cache;
import lombok.RequiredArgsConstructor;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.stereotype.Service;
import java.util.concurrent.TimeUnit;
import java.util.UUID;

@Service @RequiredArgsConstructor
public class TrustScoreCacheService {
    private final StringRedisTemplate redisTemplate;
    
    public void setScore(UUID userId, String scoreJson) {
        redisTemplate.opsForValue().set("score:user:" + userId, scoreJson, 300, TimeUnit.SECONDS);
    }
    
    public String getScore(UUID userId) {
        return redisTemplate.opsForValue().get("score:user:" + userId);
    }
    
    public void invalidate(UUID userId) {
        redisTemplate.delete("score:user:" + userId);
    }
}
