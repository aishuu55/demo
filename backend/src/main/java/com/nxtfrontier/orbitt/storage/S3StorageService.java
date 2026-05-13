package com.nxtfrontier.orbitt.storage;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;
import java.util.UUID;

@Slf4j @Service
public class S3StorageService {
    public String uploadDocument(MultipartFile file, UUID userId) {
        log.info("Mock S3 Upload for user {} file {}", userId, file.getOriginalFilename());
        return "https://s3.amazonaws.com/orbitt-kyc/" + userId + "/" + UUID.randomUUID() + "-" + file.getOriginalFilename();
    }
}
