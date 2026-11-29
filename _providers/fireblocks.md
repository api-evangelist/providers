---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 255
  human_in_the_loop: 4
  name: Fireblocks Agentic Access
  operation_count: 513
  slug: fireblocks-agentic-access
  summary_line: 513 operations · 255 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Create and manage vault accounts, asset wallets, deposit addresses, attached tags, and balance inquiries. Vaults are the root container for MPC-secured keys, balances, and transactions inside a Firebl
  name: Fireblocks Vaults API
  slug: fireblocks-vaults-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Create, cancel, drop, and query digital-asset transactions across all supported chains. Every transaction passes the workspace Policy Engine, is signed by the MPC quorum, and is broadcast under Firebl
  name: Fireblocks Transactions API
  slug: fireblocks-transactions-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Deploy, mint, burn, and manage tokens across the chains supported by Fireblocks Tokenization Engine. Covers ERC-20 fungible tokens, multichain stablecoins, asset tokenization, smart contract managemen
  name: Fireblocks Tokenization API
  slug: fireblocks-tokenization-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Execute and track staking operations across multiple proof-of-stake chains. Browse staking providers and validators, initiate stake / unstake / withdraw / claim-rewards actions, and query position sta
  name: Fireblocks Staking API
  slug: fireblocks-staking-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Discover, index, and manage non-fungible tokens held in the workspace's vault accounts. List owned NFTs, fetch token-level metadata, refresh ownership state, and update token-spam classification.
  name: Fireblocks NFTs API
  slug: fireblocks-nfts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: AML transaction screening, Travel Rule VASP messaging (FATF Recommendation 16), address registry lookups, and the workspace Policy Editor (Beta and V2). Wire third-party screening providers (Chainalys
  name: Fireblocks Compliance and Policy API
  slug: fireblocks-compliance-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: Receive push notifications when workspace events occur — TRANSACTION_CREATED, TRANSACTION_STATUS_UPDATED, VAULT_ACCOUNT_ADDED, EMBEDDED_WALLET_DEVICE_PAIRED, SMART_TRANSFER events, and more. Each even
  name: Fireblocks Webhooks API
  slug: fireblocks-webhooks-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Approval Requests API from fireblocks — 2 operation(s) for approval requests.
  name: fireblocks Approval Requests API
  slug: fireblocks-approval-requests-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Blockchains & Assets API from fireblocks — 8 operation(s) for blockchains & assets.
  name: fireblocks Blockchains & Assets API
  slug: fireblocks-blockchains-assets-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Contract Interactions API from fireblocks — 4 operation(s) for contract interactions.
  name: fireblocks Contract Interactions API
  slug: fireblocks-contract-interactions-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Contract Templates API from fireblocks — 5 operation(s) for contract templates.
  name: fireblocks Contract Templates API
  slug: fireblocks-contract-templates-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Cosigners (Beta) API from fireblocks — 5 operation(s) for cosigners (beta).
  name: fireblocks Cosigners (Beta) API
  slug: fireblocks-cosigners-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Deployed Contracts API from fireblocks — 5 operation(s) for deployed contracts.
  name: fireblocks Deployed Contracts API
  slug: fireblocks-deployed-contracts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Exchange Accounts API from fireblocks — 7 operation(s) for exchange accounts.
  name: fireblocks Exchange Accounts API
  slug: fireblocks-exchange-accounts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Fiat Accounts API from fireblocks — 4 operation(s) for fiat accounts.
  name: fireblocks Fiat Accounts API
  slug: fireblocks-fiat-accounts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Job Management API from fireblocks — 6 operation(s) for job management.
  name: fireblocks Job Management API
  slug: fireblocks-job-management-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Keys (Beta) API from fireblocks — 2 operation(s) for keys (beta).
  name: fireblocks Keys (Beta) API
  slug: fireblocks-keys-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Payments - Flows API from fireblocks — 5 operation(s) for payments - flows.
  name: fireblocks Payments - Flows API
  slug: fireblocks-payments-flows-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Payments - Payout API from fireblocks — 3 operation(s) for payments - payout.
  name: fireblocks Payments - Payout API
  slug: fireblocks-payments-payout-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Policy Editor (Beta) API from fireblocks — 3 operation(s) for policy editor (beta).
  name: fireblocks Policy Editor (Beta) API
  slug: fireblocks-policy-editor-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Policy Editor V2 (Beta) API from fireblocks — 2 operation(s) for policy editor v2 (beta).
  name: fireblocks Policy Editor V2 (Beta) API
  slug: fireblocks-policy-editor-v2-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Tags API from fireblocks — 2 operation(s) for tags.
  name: fireblocks Tags API
  slug: fireblocks-tags-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Webhooks V2 API from fireblocks — 9 operation(s) for webhooks v2.
  name: fireblocks Webhooks V2 API
  slug: fireblocks-webhooks-v2-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Admin Quorum API from Fireblocks — 1 operation(s) for admin quorum.
  name: Fireblocks Admin Quorum API
  slug: fireblocks-admin-quorum-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Api User API from Fireblocks — 2 operation(s) for api user.
  name: Fireblocks Api User API
  slug: fireblocks-api-user-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Approvals (Beta) API from Fireblocks — 6 operation(s) for approvals (beta).
  name: Fireblocks Approvals (Beta) API
  slug: fireblocks-approvals-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Audit Logs API from Fireblocks — 1 operation(s) for audit logs.
  name: Fireblocks Audit Logs API
  slug: fireblocks-audit-logs-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Blockchain link (Beta) API from Fireblocks — 6 operation(s) for blockchain link (beta).
  name: Fireblocks Blockchain link (Beta) API
  slug: fireblocks-blockchain-link-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Canton (Beta) API from Fireblocks — 2 operation(s) for canton (beta).
  name: Fireblocks Canton (Beta) API
  slug: fireblocks-canton-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Compliance Orchestrator (Beta) API from Fireblocks — 4 operation(s) for compliance orchestrator (beta).
  name: Fireblocks Compliance Orchestrator (Beta) API
  slug: fireblocks-compliance-orchestrator-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Compliance Screening Configuration API from Fireblocks — 2 operation(s) for compliance screening configuration.
  name: Fireblocks Compliance Screening Configuration API
  slug: fireblocks-compliance-screening-configuration-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Connected Accounts API from Fireblocks — 11 operation(s) for connected accounts.
  name: Fireblocks Connected Accounts API
  slug: fireblocks-connected-accounts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Console User API from Fireblocks — 2 operation(s) for console user.
  name: Fireblocks Console User API
  slug: fireblocks-console-user-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Contacts API from Fireblocks — 1 operation(s) for contacts.
  name: Fireblocks Contacts API
  slug: fireblocks-contacts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Contracts API from Fireblocks — 3 operation(s) for contracts.
  name: Fireblocks Contracts API
  slug: fireblocks-contracts-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Earn API from Fireblocks — 6 operation(s) for earn.
  name: Fireblocks Earn API
  slug: fireblocks-earn-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Embedded Wallets API from Fireblocks — 20 operation(s) for embedded wallets.
  name: Fireblocks Embedded Wallets API
  slug: fireblocks-embedded-wallets-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The External wallets API from Fireblocks — 4 operation(s) for external wallets.
  name: Fireblocks External wallets API
  slug: fireblocks-external-wallets-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Gas stations API from Fireblocks — 4 operation(s) for gas stations.
  name: Fireblocks Gas stations API
  slug: fireblocks-gas-stations-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Genie (Beta) API from Fireblocks — 2 operation(s) for genie (beta).
  name: Fireblocks Genie (Beta) API
  slug: fireblocks-genie-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Internal wallets API from Fireblocks — 5 operation(s) for internal wallets.
  name: Fireblocks Internal wallets API
  slug: fireblocks-internal-wallets-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Key Link (Beta) API from Fireblocks — 8 operation(s) for key link (beta).
  name: Fireblocks Key Link (Beta) API
  slug: fireblocks-key-link-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Network connections API from Fireblocks — 11 operation(s) for network connections.
  name: Fireblocks Network connections API
  slug: fireblocks-network-connections-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Off exchanges API from Fireblocks — 5 operation(s) for off exchanges.
  name: Fireblocks Off exchanges API
  slug: fireblocks-off-exchanges-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Onchain Data API from Fireblocks — 8 operation(s) for onchain data.
  name: Fireblocks Onchain Data API
  slug: fireblocks-onchain-data-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The OTA (Beta) API from Fireblocks — 1 operation(s) for ota (beta).
  name: Fireblocks OTA (Beta) API
  slug: fireblocks-ota-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Policy Editor V2 API from Fireblocks — 2 operation(s) for policy editor v2.
  name: Fireblocks Policy Editor V2 API
  slug: fireblocks-policy-editor-v2-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Reports (Beta) API from Fireblocks — 2 operation(s) for reports (beta).
  name: Fireblocks Reports (Beta) API
  slug: fireblocks-reports-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Reset device API from Fireblocks — 1 operation(s) for reset device.
  name: Fireblocks Reset device API
  slug: fireblocks-reset-device-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Security Posture Management API from Fireblocks — 2 operation(s) for security posture management.
  name: Fireblocks Security Posture Management API
  slug: fireblocks-security-posture-management-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Smart Transfer API from Fireblocks — 15 operation(s) for smart transfer.
  name: Fireblocks Smart Transfer API
  slug: fireblocks-smart-transfer-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Tempo (Beta) API from Fireblocks — 1 operation(s) for tempo (beta).
  name: Fireblocks Tempo (Beta) API
  slug: fireblocks-tempo-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Trading API from Fireblocks — 10 operation(s) for trading.
  name: Fireblocks Trading API
  slug: fireblocks-trading-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Travel Rule API from Fireblocks — 8 operation(s) for travel rule.
  name: Fireblocks Travel Rule API
  slug: fireblocks-travel-rule-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The TRLink API from Fireblocks — 24 operation(s) for trlink.
  name: Fireblocks TR Link API
  slug: fireblocks-trlink-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The User groups (Beta) API from Fireblocks — 2 operation(s) for user groups (beta).
  name: Fireblocks User groups (Beta) API
  slug: fireblocks-user-groups-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Users API from Fireblocks — 1 operation(s) for users.
  name: Fireblocks Users API
  slug: fireblocks-users-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The UTXO Management (Beta) API from Fireblocks — 4 operation(s) for utxo management (beta).
  name: Fireblocks UTXO Management (Beta) API
  slug: fireblocks-utxo-management-beta-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Web3 connections API from Fireblocks — 3 operation(s) for web3 connections.
  name: Fireblocks Web3 connections API
  slug: fireblocks-web3-connections-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The whitelist ip addresses API from Fireblocks — 1 operation(s) for whitelist ip addresses.
  name: Fireblocks whitelist ip addresses API
  slug: fireblocks-whitelist-ip-addresses-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Workspace API from Fireblocks — 2 operation(s) for workspace.
  name: Fireblocks Workspace API
  slug: fireblocks-workspace-api
- baseURL: https://api.fireblocks.io/v1
  baseurl_source: declared
  description: The Workspace Status (Beta) API from Fireblocks — 1 operation(s) for workspace status (beta).
  name: Fireblocks Workspace Status (Beta) API
  slug: fireblocks-workspace-status-beta-api
artifact_total: 183
collections:
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests API
  slug: postman-fireblocks-approval-requests-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Blockchains & Assets API
  slug: postman-fireblocks-blockchains-assets-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Compliance API
  slug: postman-fireblocks-compliance-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Connected Accounts (Beta) API
  slug: postman-fireblocks-connected-accounts-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Contract Interactions API
  slug: postman-fireblocks-contract-interactions-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Contract Templates API
  slug: postman-fireblocks-contract-templates-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Cosigners (Beta) API
  slug: postman-fireblocks-cosigners-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests dApp Connections API
  slug: postman-fireblocks-dapp-connections-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Deployed Contracts API
  slug: postman-fireblocks-deployed-contracts-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Exchange Accounts API
  slug: postman-fireblocks-exchange-accounts-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Fiat Accounts API
  slug: postman-fireblocks-fiat-accounts-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Fireblocks Network API
  slug: postman-fireblocks-fireblocks-network-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Gas Station API
  slug: postman-fireblocks-gas-station-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Job Management API
  slug: postman-fireblocks-job-management-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Key Link API
  slug: postman-fireblocks-key-link-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Keys (Beta) API
  slug: postman-fireblocks-keys-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests NFTs API
  slug: postman-fireblocks-nfts-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Off Exchange API
  slug: postman-fireblocks-off-exchange-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Payments - Flows API
  slug: postman-fireblocks-payments-flows-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Payments - Payout API
  slug: postman-fireblocks-payments-payout-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Policy Editor (Beta) API
  slug: postman-fireblocks-policy-editor-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Policy Editor V2 (Beta) API
  slug: postman-fireblocks-policy-editor-v2-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Smart Transfers API
  slug: postman-fireblocks-smart-transfers-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Staking API
  slug: postman-fireblocks-staking-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Tags API
  slug: postman-fireblocks-tags-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Tokenization API
  slug: postman-fireblocks-tokenization-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Trading (Beta) API
  slug: postman-fireblocks-trading-beta-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Transactions API
  slug: postman-fireblocks-transactions-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Vaults API
  slug: postman-fireblocks-vaults-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Webhooks API
  slug: postman-fireblocks-webhooks-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Webhooks V2 API
  slug: postman-fireblocks-webhooks-v2-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted Contracts API
  slug: postman-fireblocks-whitelisted-contracts-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted External Wallets API
  slug: postman-fireblocks-whitelisted-external-wallets-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted Internal Wallets API
  slug: postman-fireblocks-whitelisted-internal-wallets-api
- collection_type: postman
  name: Fireblocks Blockchains and Assets Approval Requests Workspace Management API
  slug: postman-fireblocks-workspace-management-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests API
  slug: open-fireblocks-approval-requests-api
- collection_type: open
  name: Fireblocks Blockchains and Assets API
  slug: open-fireblocks-assets-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Blockchains & Assets API
  slug: open-fireblocks-blockchains-assets-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Compliance API
  slug: open-fireblocks-compliance-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Connected Accounts (Beta) API
  slug: open-fireblocks-connected-accounts-beta-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Contract Interactions API
  slug: open-fireblocks-contract-interactions-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Contract Templates API
  slug: open-fireblocks-contract-templates-api
- collection_type: open
  name: Fireblocks Smart Contracts API
  slug: open-fireblocks-contracts-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Cosigners (Beta) API
  slug: open-fireblocks-cosigners-beta-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests dApp Connections API
  slug: open-fireblocks-dapp-connections-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Deployed Contracts API
  slug: open-fireblocks-deployed-contracts-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Exchange Accounts API
  slug: open-fireblocks-exchange-accounts-api
- collection_type: open
  name: Fireblocks Exchange and Fiat Accounts API
  slug: open-fireblocks-exchange-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Fiat Accounts API
  slug: open-fireblocks-fiat-accounts-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Fireblocks Network API
  slug: open-fireblocks-fireblocks-network-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Gas Station API
  slug: open-fireblocks-gas-station-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Job Management API
  slug: open-fireblocks-job-management-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Key Link API
  slug: open-fireblocks-key-link-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Keys (Beta) API
  slug: open-fireblocks-keys-beta-api
- collection_type: open
  name: Fireblocks Network and Off-Exchange API
  slug: open-fireblocks-network-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests NFTs API
  slug: open-fireblocks-nfts-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Off Exchange API
  slug: open-fireblocks-off-exchange-api
- collection_type: open
  name: Fireblocks Payments API
  slug: open-fireblocks-payments-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Payments - Flows API
  slug: open-fireblocks-payments-flows-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Payments - Payout API
  slug: open-fireblocks-payments-payout-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Policy Editor (Beta) API
  slug: open-fireblocks-policy-editor-beta-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Policy Editor V2 (Beta) API
  slug: open-fireblocks-policy-editor-v2-beta-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Smart Transfers API
  slug: open-fireblocks-smart-transfers-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Staking API
  slug: open-fireblocks-staking-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Tags API
  slug: open-fireblocks-tags-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Tokenization API
  slug: open-fireblocks-tokenization-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Trading (Beta) API
  slug: open-fireblocks-trading-beta-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Transactions API
  slug: open-fireblocks-transactions-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Vaults API
  slug: open-fireblocks-vaults-api
- collection_type: open
  name: Fireblocks Whitelisted Wallets API
  slug: open-fireblocks-wallets-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Webhooks API
  slug: open-fireblocks-webhooks-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Webhooks V2 API
  slug: open-fireblocks-webhooks-v2-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted Contracts API
  slug: open-fireblocks-whitelisted-contracts-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted External Wallets API
  slug: open-fireblocks-whitelisted-external-wallets-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Whitelisted Internal Wallets API
  slug: open-fireblocks-whitelisted-internal-wallets-api
- collection_type: open
  name: Fireblocks Workspace Management API
  slug: open-fireblocks-workspace-api
- collection_type: open
  name: Fireblocks Blockchains and Assets Approval Requests Workspace Management API
  slug: open-fireblocks-workspace-management-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fireblocks.com/pricing
- group: company
  title: ''
  type: Website
  url: https://www.fireblocks.com/
- group: other
  href: https://artifacts.apis.io/fireblocks/capabilities/fireblocks-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fireblocks-capability-edges.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.fireblocks.com/changelog
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fireblocks/overview
- group: agent
  href: https://artifacts.apis.io/fireblocks/agentic-access/fireblocks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fireblocks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fireblocks/security/fireblocks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fireblocks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fireblocks/security/fireblocks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fireblocks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fireblocks/authentication/fireblocks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fireblocks-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.fireblocks.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.fireblocks.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.fireblocks.com/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.fireblocks.com/reference/api-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fireblocks.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fireblocks
- group: docs
  title: ''
  type: OpenAPI
  url: https://github.com/fireblocks/fireblocks-openapi-spec
- group: docs
  title: ''
  type: OpenAPI
  url: https://github.com/fireblocks/fireblocks-ncw-open-api-spec
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fireblocks.io
- group: company
  title: ''
  type: About
  url: https://www.fireblocks.com/about
- group: operate
  title: ''
  type: ContactForm
  url: https://www.fireblocks.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.fireblocks.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fireblocks.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fireblocks.com/legal/privacy-notice
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.fireblocks.com/
- group: company
  title: ''
  type: Blog
  url: https://www.fireblocks.com/blog/
- group: company
  title: ''
  type: News
  url: https://www.fireblocks.com/newsroom/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fireblocks/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/fireblocks
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Fireblocks
- group: other
  title: ''
  type: CaseStudies
  url: https://www.fireblocks.com/customer-stories/
- group: other
  title: ''
  type: Events
  url: https://www.fireblocks.com/events/
- group: learn
  title: ''
  type: Training
  url: https://academy.fireblocks.com/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-sdk-js
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/ts-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-sdk-py
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/py-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/java-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-web3-provider
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/hardhat-fireblocks
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-defi-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-defi-sdk-py
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-json-rpc
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/solana-web3-adapter
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/fireblocks-xrp-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/hbar-fireblocks-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/cardano-raw-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/move-fireblocks-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/stacks-fireblocks-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/seismic-sdk
- group: build
  title: ''
  type: CLI
  url: https://github.com/fireblocks/fireblocks-cli
- group: build
  title: ''
  type: CLI
  url: https://github.com/fireblocks/homebrew-fireblocks-cli
- group: build
  title: ''
  type: Tools
  url: https://github.com/fireblocks/recovery
- group: build
  title: ''
  type: Tools
  url: https://github.com/fireblocks/fireblocks-key-recovery-tool
- group: build
  title: ''
  type: Tools
  url: https://github.com/fireblocks/fireblocks-agent
- group: build
  title: ''
  type: Tools
  url: https://github.com/fireblocks/fireblocks-mcp
- group: build
  title: ''
  type: Tools
  url: https://github.com/fireblocks/x402-facilitator
- group: build
  title: ''
  type: Tools
  url: https://github.com/fireblocks/x402-agent
- group: build
  title: ''
  type: Tools
  url: https://github.com/fireblocks/mpc-lib
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/developers-hub
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/retail-demo
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/tokenization-lab
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/ncw-web-demo
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/ncw-web-demo-v2
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/ncw-backend-demo
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/android-ncw-demo
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/ncw-ios-sdk
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/ncw-ios-demo
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/react-native-ncw-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/fireblocks/ew-ios-sdk
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/ew-node-demo
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/ew-backend-demo
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/plugin-based-callback-handler
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/btc_tx_validation
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/fireblocks/eth_tx_validation
- group: commercial
  title: ''
  type: Plans
  url: https://plans/fireblocks-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://rate-limits/fireblocks-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://finops/fireblocks-finops.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/fireblocks/fireblocks-network-link/blob/b2b60ccd079efe2f3ec327a632850791cddb9ee6/v2/openapi/fireblocks-openapi-ruleset.yaml
created: '2026-05-25'
description: Fireblocks is an institutional digital-asset and stablecoin infrastructure company providing MPC-secured custody, wallets (custodial and non-custodial / embedded), payments, tokenization, staking, smart contracts, off-exchange settlement, and DeFi security to trading firms, fintechs, exchanges, payment service providers, banks, financial institutions, and Web3 companies. The Fireblocks REST API exposes 236+ operations across 15 surface areas — Vaults, Transactions, Wallets, Assets, Exchange, Tokenization, Contracts, Staking, NFTs, Payments, Network/Off-Exchange, Compliance, Gas Station, Workspace Management, and Webhooks — alongside the separate Non-Custodial Wallet (NCW) API for embedded wallets.
features:
- Institutional-grade digital-asset custody secured by Multi-Party Computation (MPC)
- Vault account hierarchy with 100+ blockchains and 1000s of assets supported
- Workspace Policy Engine — quorum-based transaction authorization rules
- Webhooks V2 with replay-from-history and RSA-SHA512 signature verification
- Fireblocks Network — point-to-point connectivity layer between Fireblocks workspaces and exchanges
- Off-Exchange — collateral remains in MPC custody while mirroring balances to exchanges
- Tokenization Engine — deploy/mint/burn fungible tokens and stablecoins across chains (3-30 bps on AUC)
- Staking — managed validators for ETH, SOL, ADA, DOT, KSM, NEAR, TEZOS, MATIC, and more
- Smart Transfers — atomic multi-leg asset settlement between two counterparties
- Payments Platform and Agentic Payments Suite (agent-initiated payments)
- Embedded Wallets / Non-Custodial Wallets (NCW) — wallet-as-a-service with mobile and web SDKs
- Gas Station — auto-fuel native-asset balances so contract calls don't fail for lack of gas
- dApp Connections via WalletConnect with full policy-engine + simulation protection
- DeFi security suite — transaction simulation, contract whitelisting, dApp protection
- Travel Rule (FATF R.16) compliance with TRLink partner integrations
- AML transaction screening with Chainalysis / Elliptic / TRM Labs integration
- Compliance & AML integrations, address registry, screening events
- Multi-language SDKs — TypeScript (fireblocks-sdk-js, ts-sdk), Python (fireblocks-sdk-py, py-sdk), Java
- EIP-1193 Web3 provider, Hardhat plugin, Solana web3.js adapter
- Chain-specific SDKs for XRPL, Hedera, Cardano, Movement, Stacks, Seismic
- Fireblocks CLI plus Homebrew tap
- Fireblocks Agent — on-prem external key management
- Fireblocks MCP Server for AI agents
- x402 Payment Facilitator and x402 Agent for HTTP 402 micropayments
- Open-source MPC cryptography library (mpc-lib)
- Recovery Utility and Key Recovery Tool for disaster recovery
- JWT signing with RSA 4096 private key — per-request token with body-hash claim
- Sandbox environment with pre-funded test assets and communal test co-signer
- 'Production and Sandbox base URLs: https://api.fireblocks.io/v1, https://sandbox-api.fireblocks.io/v1'
- 'Pricing tiers: Developer Sandbox (free), Essentials ($699/mo + $1M outbound), Pro (from $18k/yr), Enterprise, Enterprise+'
finops:
- has_sources: true
  method: derived
  name: Fireblocks Finops
  primary_unit: workspace
  service_category: ''
  slug: fireblocks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fireblocks.png
json_schemas:
- name: Fireblocks Transaction
  property_count: 26
  slug: fireblocks-transaction
- name: Fireblocks Vault Account
  property_count: 6
  slug: fireblocks-vault-account
- name: Fireblocks Webhook Event
  property_count: 4
  slug: fireblocks-webhook-event
jsonld:
- class_count: 0
  name: Fireblocks Context
  property_count: 12
  slug: fireblocks-context
layout: provider
modified: '2026-09-16'
name: Fireblocks
nav: Providers
network: true
overview: 'Fireblocks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including Vaults API, Transactions API, Tokenization API, and 59 more. Tagged areas include Digital Assets, Custody, Vault, Transaction, and Tokenization.


  The Fireblocks catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Fireblocks'' developer surface includes pricing, changelog, authentication, developer portal, documentation, getting-started guide, engineering blog, and 71 more developer resources.'
plans:
- name: Fireblocks Plans Pricing
  plan_count: 2
  slug: fireblocks-plans-pricing
- name: Fireblocks Price Estimates
  plan_count: 0
  slug: fireblocks-price-estimates
random_paper: 20
rate_limits:
- limit_count: 6
  name: Fireblocks Rate Limits
  slug: fireblocks-rate-limits
rules:
- authorship: provider
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Fireblocks — fireblocks network link rules
  rule_count: 10
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 0
  slug: fireblocks-fireblocks-network-link-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fireblocks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fireblocks-jsonschema-spectral-rules
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 62.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.06
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.4
    catalog_earned_first_party: 26.0
    catalog_gap: 32.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 54.5
    contract_quality: 72.4
    developer_ergonomics: 70.2
    discoverability: 75.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 68.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 65.6
      total: 90
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/fireblocks/fireblocks-2026-06-20T181228.png
security:
- kind: authentication
  name: Fireblocks Authentication
  slug: fireblocks-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Fireblocks Domain Security
  slug: fireblocks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fireblocks Trust Center
  slug: fireblocks-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
slug: fireblocks
tags:
- Digital Assets
- Custody
- Vault
- Transaction
- Tokenization
- Stablecoins
website: https://www.fireblocks.com/
---
