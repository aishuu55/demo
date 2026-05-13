package com.nxtfrontier.orbitt.cache;

import lombok.RequiredArgsConstructor;
import org.springframework.data.redis.core.StringRedisTemplate;
import org.springframework.stereotype.Service;

import java.util.concurrent.TimeUnit;
import java.util.UUID;

@Service
@RequiredArgsConstructor
public class SessionCacheService {

    private final StringRedisTemplate redisTemplate;

    // ─── existing session methods (unchanged) ───────────────────────

    public void createSession(UUID userId, String refreshToken, long durationMs) {
        redisTemplate.opsForValue().set(
                "session:refresh:" + userId, refreshToken, durationMs, TimeUnit.MILLISECONDS
        );
    }

    public boolean validateSession(UUID userId, String refreshToken) {
        String stored = redisTemplate.opsForValue().get("session:refresh:" + userId);
        return refreshToken.equals(stored);
    }

    public void flushSession(UUID userId) {
        redisTemplate.delete("session:refresh:" + userId);
    }

    // ─── generic methods used by AuthService ────────────────────────

    public void put(String key, String value, long duration, TimeUnit unit) {
        redisTemplate.opsForValue().set(key, value, duration, unit);
    }

    public String get(String key) {
        return redisTemplate.opsForValue().get(key);
    }

    public void delete(String key) {
        redisTemplate.delete(key);
    }
}