package com.nxtfrontier.orbitt.contract.service;

import com.nxtfrontier.orbitt.contract.dto.request.ContractRequest;
import com.nxtfrontier.orbitt.contract.dto.request.MilestoneRequest;
import com.nxtfrontier.orbitt.contract.dto.response.ContractDto;
import com.nxtfrontier.orbitt.contract.entity.Contract;
import com.nxtfrontier.orbitt.contract.entity.Milestone;
import com.nxtfrontier.orbitt.contract.enums.ContractStatus;
import com.nxtfrontier.orbitt.contract.event.ContractSignedEvent;
import com.nxtfrontier.orbitt.contract.repository.ContractRepository;
import com.nxtfrontier.orbitt.escrow.service.EscrowService;
import com.nxtfrontier.orbitt.identity.entity.User;
import com.nxtfrontier.orbitt.identity.service.UserService;
import com.nxtfrontier.orbitt.shared.exception.BusinessRuleException;
import com.nxtfrontier.orbitt.shared.exception.ErrorCode;
import lombok.RequiredArgsConstructor;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.UUID;
import java.util.stream.Collectors;

@Service
@RequiredArgsConstructor
public class ContractServiceImpl implements ContractService {
    private final ContractRepository contractRepository;
    private final UserService userService;
    private final EscrowService escrowService;
    private final ApplicationEventPublisher eventPublisher;

    @Override
    @Transactional
    public ContractDto create(UUID buyerId, ContractRequest req) {
        // Guard: assertKycVerified
        userService.assertKycVerified(buyerId);

        // Validate seller exists (using userService or userRepository)
        // For simplicity, we assume the controller or a check here verifies seller.
        
        Contract contract = new Contract();
        contract.setBuyer(new User()); // In a real app, load the full user
        contract.getBuyer().setUserId(buyerId);
        
        contract.setSeller(new User());
        contract.getSeller().setUserId(req.getSellerId());
        
        contract.setTitle(req.getTitle());
        contract.setContractType(req.getContractType());
        contract.setTotalAmount(req.getTotalAmount());
        contract.setStartDate(req.getStartDate());
        contract.setEndDate(req.getEndDate());
        contract.setSpecialConditions(req.getSpecialConditions());
        contract.setStatus(ContractStatus.DRAFT);

        contract = contractRepository.save(contract);
        return mapToDto(contract);
    }

    @Override
    @Transactional
    public ContractDto sign(UUID contractId, UUID signerId) {
        Contract contract = contractRepository.findById(contractId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Contract not found"));

        if (contract.getBuyer().getUserId().equals(signerId)) {
            contract.setSignedByBuyer(true);
        } else if (contract.getSeller().getUserId().equals(signerId)) {
            contract.setSignedBySeller(true);
        } else {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Not a party to this contract");
        }

        if (contract.isSignedByBuyer() && contract.isSignedBySeller()) {
            contract.setStatus(ContractStatus.ACTIVE);
            contract.setDigitallySignedAt(Instant.now());
            
            // Create Escrow
            escrowService.createEscrowAccount(contract);
            
            // Publish Event
            eventPublisher.publishEvent(new ContractSignedEvent(
                    contract.getContractId(), 
                    contract.getBuyer().getUserId(), 
                    contract.getSeller().getUserId(), 
                    contract.getTotalAmount()
            ));
        }

        return mapToDto(contractRepository.save(contract));
    }

    @Override
    public ContractDto getById(UUID contractId) {
        Contract contract = contractRepository.findById(contractId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Contract not found"));
        return mapToDto(contract);
    }

    @Override
    public Page<ContractDto> list(UUID userId, ContractStatus status, Pageable pageable) {
        return contractRepository.findByUserIdAndStatus(userId, status, pageable)
                .map(this::mapToDto);
    }

    @Override
    @Transactional
    public ContractDto addMilestone(UUID contractId, MilestoneRequest req) {
        Contract contract = contractRepository.findById(contractId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Contract not found"));

        if (contract.getStatus() != ContractStatus.DRAFT) {
            throw new BusinessRuleException(ErrorCode.INVALID_STATE, "Can only add milestones to DRAFT contracts");
        }

        Milestone milestone = new Milestone();
        milestone.setContract(contract);
        milestone.setTitle(req.getTitle());
        milestone.setDescription(req.getDescription());
        milestone.setAmount(req.getAmount());
        milestone.setSequenceOrder(req.getSequenceOrder());
        milestone.setDueDate(req.getDueDate());
        milestone.setStatus("PENDING");

        contract.getMilestones().add(milestone);
        return mapToDto(contractRepository.save(contract));
    }

    @Override
    @Transactional
    public ContractDto cancel(UUID contractId, UUID requesterId) {
        Contract contract = contractRepository.findById(contractId)
                .orElseThrow(() -> new BusinessRuleException(ErrorCode.NOT_FOUND, "Contract not found"));

        if (!contract.getBuyer().getUserId().equals(requesterId) && !contract.getSeller().getUserId().equals(requesterId)) {
            throw new BusinessRuleException(ErrorCode.UNAUTHORIZED, "Not a party to this contract");
        }

        if (contract.getStatus() == ContractStatus.COMPLETED || contract.getStatus() == ContractStatus.CANCELLED) {
            throw new BusinessRuleException(ErrorCode.INVALID_STATE, "Cannot cancel a completed or already cancelled contract");
        }

        // Additional check: if escrow is funded, cancellation might need dispute resolution
        // For now, allow cancel if not COMPLETED
        contract.setStatus(ContractStatus.CANCELLED);
        return mapToDto(contractRepository.save(contract));
    }

    private ContractDto mapToDto(Contract contract) {
        ContractDto dto = new ContractDto();
        dto.setContractId(contract.getContractId());
        dto.setBuyerId(contract.getBuyer().getUserId());
        dto.setBuyerName(contract.getBuyer().getFirstName() + " " + contract.getBuyer().getLastName());
        dto.setSellerId(contract.getSeller().getUserId());
        dto.setSellerName(contract.getSeller().getFirstName() + " " + contract.getSeller().getLastName());
        dto.setTitle(contract.getTitle());
        dto.setContractType(contract.getContractType());
        dto.setStatus(contract.getStatus());
        dto.setTotalAmount(contract.getTotalAmount());
        dto.setAmountReleased(contract.getAmountReleased());
        dto.setStartDate(contract.getStartDate());
        dto.setEndDate(contract.getEndDate());
        dto.setSignedByBuyer(contract.isSignedByBuyer());
        dto.setSignedBySeller(contract.isSignedBySeller());
        
        if (contract.getMilestones() != null) {
            dto.setMilestones(contract.getMilestones().stream().map(m -> {
                ContractDto.MilestoneDto mDto = new ContractDto.MilestoneDto();
                mDto.setMilestoneId(m.getMilestoneId());
                mDto.setTitle(m.getTitle());
                mDto.setAmount(m.getAmount());
                mDto.setStatus(m.getStatus());
                mDto.setSequenceOrder(m.getSequenceOrder());
                return mDto;
            }).collect(Collectors.toList()));
        }
        
        return dto;
    }
}
