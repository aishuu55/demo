package com.nxtfrontier.orbitt.reputation.event;
import lombok.AllArgsConstructor;
import lombok.Data;
import java.util.UUID;
@Data @AllArgsConstructor public class KycVerifiedEvent { private UUID userId; }
