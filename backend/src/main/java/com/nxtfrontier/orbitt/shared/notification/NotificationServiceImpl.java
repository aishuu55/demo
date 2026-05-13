package com.nxtfrontier.orbitt.shared.notification;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.mail.SimpleMailMessage;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
@Slf4j
public class NotificationServiceImpl implements NotificationService {

    private final JavaMailSender mailSender;

    @Override
    public void sendEmailOtp(String email, String otp) {
        try {
            SimpleMailMessage message = new SimpleMailMessage();
            message.setFrom("no-reply@orbitt.com");
            message.setTo(email);
            message.setSubject("Orbitt - Password Reset OTP");
            message.setText("Your OTP for password reset is: " + otp + ". It is valid for 15 minutes.");
            mailSender.send(message);
            log.info("OTP email sent to {}", email);
        } catch (Exception e) {
            log.error("Failed to send OTP email to {}: {}", email, e.getMessage());
            // In production, we might want to throw an exception here
        }
    }

    @Override
    public void sendSmsOtp(String mobile, String otp) {
        // Placeholder for SMS provider integration (e.g., Twilio, AWS SNS)
        log.info("Sending SMS OTP {} to mobile {}", otp, mobile);
        System.out.println("[SMS MOCK] To: " + mobile + " | Message: Your Orbitt OTP is " + otp);
    }

    @Override
    public void sendEmailVerificationLink(String email, String token) {
        // TODO: implement via AWS SES
        // Link format: https://app.orbitt.in/verify-email?token={token}
        log.info("Email verification link for {}: token={}", email, token);
    }


}
