package com.nxtfrontier.orbitt.contract.event;
import lombok.AllArgsConstructor;
import lombok.Data;
import java.util.UUID;
@Data @AllArgsConstructor public class ContractActivatedEvent { private UUID contractId; private java.math.BigDecimal totalAmount; }
