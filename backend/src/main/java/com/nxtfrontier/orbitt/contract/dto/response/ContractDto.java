package com.nxtfrontier.orbitt.contract.dto.response;

import com.nxtfrontier.orbitt.contract.enums.ContractStatus;
import lombok.Data;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;
import java.util.UUID;

@Data
public class ContractDto {
    private UUID contractId;
    private UUID buyerId;
    private String buyerName;
    private UUID sellerId;
    private String sellerName;
    private String title;
    private String contractType;
    private ContractStatus status;
    private BigDecimal totalAmount;
    private BigDecimal amountReleased;
    private Instant startDate;
    private Instant endDate;
    private boolean signedByBuyer;
    private boolean signedBySeller;
    private List<MilestoneDto> milestones;

    @Data
    public static class MilestoneDto {
        private UUID milestoneId;
        private String title;
        private BigDecimal amount;
        private String status;
        private int sequenceOrder;
    }
}
