package com.nxtfrontier.orbitt.escrow.gateway;
import java.math.BigDecimal;
import java.util.UUID;
public interface PaymentGatewayClient {
    String initiateCharge(UUID contractId, BigDecimal amount);
    boolean refund(String gatewayRef, BigDecimal amount);
}
