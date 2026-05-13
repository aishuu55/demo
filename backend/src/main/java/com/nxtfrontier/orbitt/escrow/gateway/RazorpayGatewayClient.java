package com.nxtfrontier.orbitt.escrow.gateway;
import com.razorpay.Order;
import com.razorpay.RazorpayClient;
import lombok.extern.slf4j.Slf4j;
import org.json.JSONObject;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import java.math.BigDecimal;
import java.util.UUID;

@Slf4j @Service
public class RazorpayGatewayClient implements PaymentGatewayClient {
    // Hardcoded mock secrets for compilation (normally via @Value)
    private final String keyId = "rzp_test_mock";
    private final String keySecret = "mockSecret123";

    @Override
    public String initiateCharge(UUID contractId, BigDecimal amount) {
        log.info("Mock Razorpay initiateCharge for contract: {}, amount: {}", contractId, amount);
        try {
            RazorpayClient razorpay = new RazorpayClient(keyId, keySecret);
            JSONObject orderRequest = new JSONObject();
            orderRequest.put("amount", amount.multiply(new BigDecimal(100)).intValue()); // amount in paise
            orderRequest.put("currency", "INR");
            orderRequest.put("receipt", "txn_" + contractId.toString().substring(0, 8));
            // order creation is mocked to prevent runtime error without real API key
            // Order order = razorpay.orders.create(orderRequest);
            // return order.get("id");
            return "order_mock_" + System.currentTimeMillis();
        } catch (Exception e) {
            log.error("Razorpay error: ", e);
            throw new RuntimeException("Payment Gateway Error");
        }
    }
    
    @Override
    public boolean refund(String gatewayRef, BigDecimal amount) {
        log.info("Mock Razorpay refund for ref: {}, amount: {}", gatewayRef, amount);
        return true;
    }
}
