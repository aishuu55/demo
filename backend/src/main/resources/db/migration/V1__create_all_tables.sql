
-- Orbitt Platform — Full Schema Implementation
-- Baseline Schema V1.0

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. user_types
CREATE TABLE user_types (
    user_type_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    type_name VARCHAR(50) NOT NULL,
    description TEXT,
    attr_types JSONB,
    CONSTRAINT pk_user_types PRIMARY KEY (user_type_id),
    CONSTRAINT uq_user_types_name UNIQUE (type_name)
);

-- Seed user_types
INSERT INTO user_types (type_name, description) VALUES
('individual', 'Individual trader or buyer'),
('business', 'Registered business / MSME'),
('arbitrator', 'Certified dispute arbitrator');

-- 2. users
CREATE TABLE users (
    user_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    user_type VARCHAR(50) NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL,
    web_no VARCHAR(20),
    company_firm_name VARCHAR(255),
    kyc_status VARCHAR(30) NOT NULL DEFAULT 'PENDING',
    user_role VARCHAR(50) NOT NULL,
    behavioural_score DECIMAL(5,2),
    rating_review TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    CONSTRAINT pk_users PRIMARY KEY (user_id),
    CONSTRAINT uq_users_email UNIQUE (email),
    CONSTRAINT fk_users_type FOREIGN KEY (user_type) REFERENCES user_types(type_name) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT chk_users_kyc_status CHECK (kyc_status IN ('PENDING','VERIFIED','REJECTED')),
    CONSTRAINT chk_users_score CHECK (behavioural_score IS NULL OR behavioural_score BETWEEN 0 AND 100)
);

-- 3. authentication_system
CREATE TABLE authentication_system (
    auth_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    last_login TIMESTAMP,
    token_version INT NOT NULL DEFAULT 0,
    CONSTRAINT pk_auth PRIMARY KEY (auth_id),
    CONSTRAINT uq_auth_user UNIQUE (user_id),
    CONSTRAINT fk_auth_user FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE ON UPDATE CASCADE
);

-- 4. kyc_record
CREATE TABLE kyc_record (
    kyc_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL,
    document_type VARCHAR(50) NOT NULL,
    document_number VARCHAR(100) NOT NULL,
    document_url TEXT NOT NULL,
    file_id UUID,
    verification_status VARCHAR(30) NOT NULL DEFAULT 'PENDING',
    verified_by UUID,
    submitted_at TIMESTAMP NOT NULL DEFAULT NOW(),
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    CONSTRAINT pk_kyc PRIMARY KEY (kyc_id),
    CONSTRAINT fk_kyc_user FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT fk_kyc_verifier FOREIGN KEY (verified_by) REFERENCES users(user_id) ON DELETE SET NULL,
    CONSTRAINT chk_kyc_doc_type CHECK (document_type IN ('AADHAAR','PAN','GSTIN','PASSPORT','OTHER')),
    CONSTRAINT chk_kyc_status CHECK (verification_status IN ('PENDING','VERIFIED','REJECTED'))
);

-- 5. contracts
CREATE TABLE contracts (
    contract_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    buyer_id UUID NOT NULL,
    seller_id UUID NOT NULL,
    escrow_id UUID,
    contract_type VARCHAR(50) NOT NULL,
    contract_status VARCHAR(30) NOT NULL DEFAULT 'DRAFT',
    title VARCHAR(255) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE,
    total_amount DECIMAL(15,2) NOT NULL,
    currency VARCHAR(10) NOT NULL DEFAULT 'INR',
    special_conditions TEXT,
    renew_conditions TEXT,
    amount_released DECIMAL(15,2) NOT NULL DEFAULT 0.00,
    signed_by_buyer BOOLEAN NOT NULL DEFAULT FALSE,
    signed_by_seller BOOLEAN NOT NULL DEFAULT FALSE,
    digitally_signed_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    color_id VARCHAR(30),
    order_id VARCHAR(100),
    CONSTRAINT pk_contracts PRIMARY KEY (contract_id),
    CONSTRAINT fk_contract_buyer FOREIGN KEY (buyer_id) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT fk_contract_seller FOREIGN KEY (seller_id) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT chk_contract_parties CHECK (buyer_id <> seller_id),
    CONSTRAINT chk_contract_status CHECK (contract_status IN ('DRAFT','ACTIVE','COMPLETED','CANCELLED','DISPUTED')),
    CONSTRAINT chk_contract_type CHECK (contract_type IN ('SUPPLY','SERVICE','RENTAL')),
    CONSTRAINT chk_contract_amount CHECK (total_amount > 0),
    CONSTRAINT chk_contract_released CHECK (amount_released >= 0 AND amount_released <= total_amount),
    CONSTRAINT chk_contract_dates CHECK (end_date IS NULL OR end_date >= start_date)
);

-- 6. contract_milestones
CREATE TABLE contract_milestones (
    milestone_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    contract_id UUID NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    amount DECIMAL(15,2) NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'PENDING',
    sequence_order INT NOT NULL,
    due_date DATE,
    completed_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    CONSTRAINT pk_milestones PRIMARY KEY (milestone_id),
    CONSTRAINT fk_milestone_contract FOREIGN KEY (contract_id) REFERENCES contracts(contract_id) ON DELETE CASCADE,
    CONSTRAINT chk_milestone_amount CHECK (amount > 0),
    CONSTRAINT chk_milestone_status CHECK (status IN ('PENDING', 'IN_PROGRESS', 'COMPLETED', 'CANCELLED'))
);

-- 7. escrow_account
CREATE TABLE escrow_account (
    escrow_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    contract_id UUID NOT NULL,
    escrow_agent_id UUID,
    transaction_id UUID,
    escrow_status VARCHAR(30) NOT NULL DEFAULT 'UNFUNDED',
    total_amount DECIMAL(15,2) NOT NULL,
    amount_released DECIMAL(15,2) NOT NULL DEFAULT 0.00,
    currency VARCHAR(10) NOT NULL DEFAULT 'INR',
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    CONSTRAINT pk_escrow PRIMARY KEY (escrow_id),
    CONSTRAINT uq_escrow_contract UNIQUE (contract_id),
    CONSTRAINT fk_escrow_contract FOREIGN KEY (contract_id) REFERENCES contracts(contract_id) ON DELETE RESTRICT,
    CONSTRAINT fk_escrow_agent FOREIGN KEY (escrow_agent_id) REFERENCES users(user_id) ON DELETE SET NULL,
    CONSTRAINT chk_escrow_status CHECK (escrow_status IN ('UNFUNDED','FUNDED','HELD','RELEASED','DISPUTED')),
    CONSTRAINT chk_escrow_amount CHECK (total_amount > 0),
    CONSTRAINT chk_escrow_released CHECK (amount_released >= 0 AND amount_released <= total_amount)
);

-- 8. assets
CREATE TABLE assets (
    asset_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    owner_id UUID NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    asset_type VARCHAR(50) NOT NULL,
    category VARCHAR(100),
    valuation_amount DECIMAL(15,2),
    currency VARCHAR(10),
    location VARCHAR(255),
    serial_number VARCHAR(100),
    condition_status VARCHAR(30),
    availability_status VARCHAR(30) NOT NULL DEFAULT 'AVAILABLE',
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    CONSTRAINT pk_assets PRIMARY KEY (asset_id),
    CONSTRAINT fk_asset_owner FOREIGN KEY (owner_id) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT chk_asset_type CHECK (asset_type IN ('EQUIPMENT','INVENTORY','PROPERTY')),
    CONSTRAINT chk_asset_condition CHECK (condition_status IS NULL OR condition_status IN ('NEW','GOOD','FAIR','POOR')),
    CONSTRAINT chk_asset_availability CHECK (availability_status IN ('AVAILABLE','IN_USE','DISPOSED')),
    CONSTRAINT chk_asset_valuation CHECK (valuation_amount IS NULL OR valuation_amount > 0)
);

-- 9. transactions
CREATE TABLE transactions (
    transaction_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    contract_id UUID,
    buyer_id UUID NOT NULL,
    seller_id UUID NOT NULL,
    asset_id UUID,
    transaction_type VARCHAR(50) NOT NULL,
    total_amount DECIMAL(15,2) NOT NULL,
    currency VARCHAR(10) NOT NULL DEFAULT 'INR',
    status VARCHAR(30) NOT NULL DEFAULT 'PENDING',
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    CONSTRAINT pk_transactions PRIMARY KEY (transaction_id),
    CONSTRAINT fk_txn_contract FOREIGN KEY (contract_id) REFERENCES contracts(contract_id) ON DELETE RESTRICT,
    CONSTRAINT fk_txn_buyer FOREIGN KEY (buyer_id) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT fk_txn_seller FOREIGN KEY (seller_id) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT fk_txn_asset FOREIGN KEY (asset_id) REFERENCES assets(asset_id) ON DELETE SET NULL,
    CONSTRAINT chk_txn_type CHECK (transaction_type IN ('ESCROW_FUND','RELEASE','REFUND','DIRECT')),
    CONSTRAINT chk_txn_status CHECK (status IN ('PENDING','COMPLETED','FAILED','REVERSED')),
    CONSTRAINT chk_txn_amount CHECK (total_amount > 0)
);

-- 10. dispute_case
CREATE TABLE dispute_case (
    dispute_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    contract_id UUID,
    transaction_id UUID,
    raised_by_user_id UUID NOT NULL,
    against_user_id UUID NOT NULL,
    assigned_arbitrator_id UUID,
    dispute_id_ref UUID,
    resolution_outcome VARCHAR(50),
    resolution_summary TEXT,
    evidence_links TEXT[],
    status VARCHAR(30) NOT NULL DEFAULT 'OPEN',
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    CONSTRAINT pk_dispute PRIMARY KEY (dispute_id),
    CONSTRAINT fk_dispute_contract FOREIGN KEY (contract_id) REFERENCES contracts(contract_id) ON DELETE RESTRICT,
    CONSTRAINT fk_dispute_txn FOREIGN KEY (transaction_id) REFERENCES transactions(transaction_id) ON DELETE RESTRICT,
    CONSTRAINT fk_dispute_raised_by FOREIGN KEY (raised_by_user_id) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT fk_dispute_against FOREIGN KEY (against_user_id) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT fk_dispute_arbitrator FOREIGN KEY (assigned_arbitrator_id) REFERENCES users(user_id) ON DELETE SET NULL,
    CONSTRAINT chk_dispute_parties CHECK (raised_by_user_id <> against_user_id),
    CONSTRAINT chk_dispute_outcome CHECK (resolution_outcome IS NULL OR resolution_outcome IN ('BUYER_WIN','SELLER_WIN','SPLIT','WITHDRAWN')),
    CONSTRAINT chk_dispute_status CHECK (status IN ('OPEN','UNDER_REVIEW','RESOLVED','CLOSED'))
);

-- 11. payments
CREATE TABLE payments (
    payment_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    transaction_id UUID NOT NULL,
    payer_id UUID NOT NULL,
    amount DECIMAL(15,2) NOT NULL,
    currency VARCHAR(10) NOT NULL DEFAULT 'INR',
    payment_method VARCHAR(50) NOT NULL,
    payment_status VARCHAR(30) NOT NULL DEFAULT 'INITIATED',
    transaction_ref VARCHAR(255),
    refund_id VARCHAR(255),
    remarks TEXT,
    linked_dispute_id UUID,
    completed_at TIMESTAMP,
    payment_type VARCHAR(50) NOT NULL,
    CONSTRAINT pk_payments PRIMARY KEY (payment_id),
    CONSTRAINT fk_pay_txn FOREIGN KEY (transaction_id) REFERENCES transactions(transaction_id) ON DELETE RESTRICT,
    CONSTRAINT fk_pay_payer FOREIGN KEY (payer_id) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT fk_pay_dispute FOREIGN KEY (linked_dispute_id) REFERENCES dispute_case(dispute_id) ON DELETE SET NULL,
    CONSTRAINT chk_pay_method CHECK (payment_method IN ('UPI','NEFT','IMPS','CARD','WALLET')),
    CONSTRAINT chk_pay_status CHECK (payment_status IN ('INITIATED','SUCCESS','FAILED','REFUNDED')),
    CONSTRAINT chk_pay_type CHECK (payment_type IN ('ESCROW','DIRECT','REFUND')),
    CONSTRAINT chk_pay_amount CHECK (amount > 0)
);

-- 12. reputation_score
CREATE TABLE reputation_score (
    score_id UUID NOT NULL DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL,
    trust_score_id VARCHAR(50),
    transaction_id UUID,
    dispute_id UUID,
    score_value DECIMAL(5,2) NOT NULL,
    score_reason TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    CONSTRAINT pk_rep_score PRIMARY KEY (score_id),
    CONSTRAINT fk_rep_user FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT fk_rep_txn FOREIGN KEY (transaction_id) REFERENCES transactions(transaction_id) ON DELETE SET NULL,
    CONSTRAINT fk_rep_dispute FOREIGN KEY (dispute_id) REFERENCES dispute_case(dispute_id) ON DELETE SET NULL,
    CONSTRAINT chk_rep_score_range CHECK (score_value BETWEEN 0 AND 100)
);

-- 13. Indexes
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_kyc_pending ON users(kyc_status) WHERE kyc_status = 'PENDING';
CREATE INDEX idx_contracts_buyer_status ON contracts(buyer_id, contract_status);
CREATE INDEX idx_contracts_seller_status ON contracts(seller_id, contract_status);
CREATE INDEX idx_rep_user_date ON reputation_score(user_id, created_at DESC);
CREATE INDEX idx_dispute_arbitrator_status ON dispute_case(assigned_arbitrator_id, status) WHERE assigned_arbitrator_id IS NOT NULL;
CREATE INDEX idx_transactions_contract ON transactions(contract_id, created_at DESC);
CREATE INDEX idx_kyc_user_status ON kyc_record(user_id, verification_status);
