package com.nxtfrontier.orbitt.contract.repository;

import com.nxtfrontier.orbitt.contract.entity.Contract;
import com.nxtfrontier.orbitt.contract.enums.ContractStatus;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import java.util.UUID;

public interface ContractRepository extends JpaRepository<Contract, UUID> {
    @Query("SELECT c FROM Contract c WHERE (c.buyer.userId = :userId OR c.seller.userId = :userId) " +
           "AND (:status IS NULL OR c.status = :status)")
    Page<Contract> findByUserIdAndStatus(@Param("userId") UUID userId, @Param("status") ContractStatus status, Pageable pageable);

    @Query("SELECT c FROM Contract c WHERE c.buyer.userId = :buyerId AND c.status IN :statuses")
    Page<Contract> findActiveByBuyer(@Param("buyerId") UUID buyerId, @Param("statuses") java.util.List<ContractStatus> statuses, Pageable pageable);
}
