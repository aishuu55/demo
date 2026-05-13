package com.nxtfrontier.orbitt.identity.service;

import com.nxtfrontier.orbitt.identity.dto.request.RegisterRequest;
import com.nxtfrontier.orbitt.identity.dto.response.UserDto;
import java.util.UUID;

public interface UserService {
    UserDto register(RegisterRequest req);
    UserDto getById(UUID userId);
    UserDto update(UUID userId, UUID requesterId, RegisterRequest req); // Using RegisterRequest for simplicity or create UpdateRequest
    void deactivate(UUID userId);
    void assertKycVerified(UUID userId);
}
