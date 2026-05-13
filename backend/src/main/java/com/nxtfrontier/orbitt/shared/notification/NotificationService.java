package com.nxtfrontier.orbitt.shared.notification;

public interface NotificationService {
    void sendEmailOtp(String email, String otp);
    void sendSmsOtp(String mobile, String otp);
    void sendEmailVerificationLink(String email, String token);

}
