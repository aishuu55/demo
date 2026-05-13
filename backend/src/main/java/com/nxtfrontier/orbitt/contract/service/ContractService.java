package com.nxtfrontier.orbitt.contract.service;

import com.nxtfrontier.orbitt.contract.dto.request.ContractRequest;
import com.nxtfrontier.orbitt.contract.dto.request.MilestoneRequest;
import com.nxtfrontier.orbitt.contract.dto.response.ContractDto;
import com.nxtfrontier.orbitt.contract.enums.ContractStatus;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import java.util.UUID;

public interface ContractService {
    ContractDto create(UUID buyerId, ContractRequest req);
    ContractDto sign(UUID contractId, UUID signerId);
    ContractDto getById(UUID contractId);
    Page<ContractDto> list(UUID userId, ContractStatus status, Pageable pageable);
    ContractDto addMilestone(UUID contractId, MilestoneRequest req);
    ContractDto cancel(UUID contractId, UUID requesterId);
}
