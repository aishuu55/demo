package com.nxtfrontier.orbitt.security;

import com.nxtfrontier.orbitt.identity.entity.AuthRecord;
import com.nxtfrontier.orbitt.identity.repository.AuthRecordRepository;
import io.jsonwebtoken.Claims;
import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.authority.SimpleGrantedAuthority;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Component;
import org.springframework.web.filter.OncePerRequestFilter;

import java.io.IOException;
import java.util.Collections;
import java.util.Optional;
import java.util.UUID;

@Slf4j
@Component
@RequiredArgsConstructor
public class JwtAuthenticationFilter extends OncePerRequestFilter {

    private final JwtTokenProvider tokenProvider;
    private final AuthRecordRepository authRecordRepository;

    @Override
    protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, FilterChain filterChain)
            throws ServletException, IOException {

        String path = request.getRequestURI();
        if (path.contains("/api/v1/auth/")) {
            filterChain.doFilter(request, response);
            return;
        }

        String bearerToken = request.getHeader("Authorization");
        log.info(">>> PATH: {}", path);
        log.info(">>> Authorization header: {}", bearerToken);

        if (bearerToken != null && bearerToken.startsWith("Bearer ")) {
            String jwt = bearerToken.substring(7);
            boolean valid = tokenProvider.validateToken(jwt);
            log.info(">>> Token valid: {}", valid);

            if (valid) {
                Claims claims = tokenProvider.getClaims(jwt);
                UUID userId = UUID.fromString(claims.get("userId", String.class));
                int tokenVersion = claims.get("tokenVersion", Integer.class);
                log.info(">>> userId: {}, tokenVersion: {}", userId, tokenVersion);

                Optional<AuthRecord> authRecordOpt = authRecordRepository.findByUser_UserId(userId);
                log.info(">>> AuthRecord found: {}", authRecordOpt.isPresent());

                authRecordOpt.ifPresent(authRecord -> {
                    log.info(">>> DB tokenVersion: {}", authRecord.getTokenVersion());
                    if (authRecord.getTokenVersion() == tokenVersion) {
                        UsernamePasswordAuthenticationToken auth = new UsernamePasswordAuthenticationToken(
                                authRecord.getUser(),
                                null,
                                Collections.singletonList(new SimpleGrantedAuthority("ROLE_" + authRecord.getUser().getUserRole().name()))
                        );
                        SecurityContextHolder.getContext().setAuthentication(auth);
                        log.info(">>> Authentication SET for user: {}", userId);
                    } else {
                        log.warn(">>> Token version MISMATCH — DB: {}, JWT: {}", authRecord.getTokenVersion(), tokenVersion);
                    }
                });
            }
        } else {
            log.warn(">>> No Bearer token found in request");
        }

        filterChain.doFilter(request, response);
    }
}