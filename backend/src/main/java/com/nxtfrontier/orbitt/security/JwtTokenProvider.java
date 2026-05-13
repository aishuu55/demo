package com.nxtfrontier.orbitt.security;

import io.jsonwebtoken.Claims;
import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.SignatureAlgorithm;
import io.jsonwebtoken.security.Keys;
import org.springframework.stereotype.Component;
import java.security.Key;
import java.util.Date;
import java.util.UUID;

@Component
public class JwtTokenProvider {
    private final Key key = Keys.secretKeyFor(SignatureAlgorithm.HS256);
    private final long accessExpiration = 86400000; // 24h
    private final long refreshExpiration = 604800000; // 7 days

    public String generateAccessToken(String email, UUID userId, String role, int tokenVersion) {
        Date now = new Date();
        return Jwts.builder()
                .setSubject(email)
                .claim("userId", userId.toString())
                .claim("role", role)
                .claim("tokenVersion", tokenVersion)
                .setIssuedAt(now)
                .setExpiration(new Date(now.getTime() + accessExpiration))
                .signWith(key)
                .compact();
    }
    
    public String generateRefreshToken(String email, UUID userId, int tokenVersion) {
        Date now = new Date();
        return Jwts.builder()
                .setSubject(email)
                .claim("userId", userId.toString())
                .claim("tokenVersion", tokenVersion)
                .setIssuedAt(now)
                .setExpiration(new Date(now.getTime() + refreshExpiration))
                .signWith(key)
                .compact();
    }

    public boolean validateToken(String token) {
        try { 
            Jwts.parser().setSigningKey(key).build().parseClaimsJws(token); 
            return true; 
        } catch (Exception ex) { 
            return false; 
        }
    }
    
    public Claims getClaims(String token) {
        return Jwts.parser().setSigningKey(key).build().parseClaimsJws(token).getBody();
    }
}
