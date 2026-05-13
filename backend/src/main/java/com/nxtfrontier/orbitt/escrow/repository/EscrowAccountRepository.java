package com.nxtfrontier.orbitt.escrow.repository;

import com.nxtfrontier.orbitt.escrow.entity.EscrowAccount;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
import java.util.UUID;

public interface EscrowAccountRepository extends JpaRepository<EscrowAccount, UUID> {
    Optional<EscrowAccount> findByContract_ContractId(UUID contractId);
}
