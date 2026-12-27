---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Solana Agentic Access
  operation_count: 52
  slug: solana-agentic-access
  summary_line: 52 operations · 11 acting
api_count: 1
apis:
- description: SPL Token-oriented JSON-RPC methods for the Solana blockchain. Provides getTokenAccountBalance to return the token balance for an SPL Token account, getTokenAccountsByDelegate to find accounts with ma
  name: Solana RPC Tokens API
  slug: solana-rpc-tokens-api
- description: Transaction-oriented JSON-RPC methods for the Solana blockchain. Includes sendTransaction to submit a signed transaction to the network, simulateTransaction to test a transaction without broadcasting,
  name: Solana RPC Transactions API
  slug: solana-rpc-transactions-api
- description: Block and slot-oriented JSON-RPC methods for the Solana blockchain. Includes getBlock to retrieve a confirmed block at a given slot, getBlockCommitment for commitment level of a slot, getBlockHeight f
  name: Solana RPC Blocks API
  slug: solana-rpc-blocks-api
- description: Cluster and validator-oriented JSON-RPC methods for the Solana network. Includes getClusterNodes for the list of nodes in the cluster, getEpochInfo and getEpochSchedule for epoch data, getGenesisHash,
  name: Solana RPC Cluster API
  slug: solana-rpc-cluster-api
- description: Economics and staking-oriented JSON-RPC methods for the Solana blockchain. Includes getInflationGovernor to retrieve current inflation parameters, getInflationRate for the specific inflation values fo
  name: Solana RPC Economics API
  slug: solana-rpc-economics-api
- description: Real-time WebSocket subscription API for the Solana blockchain. Provides event-driven notifications for accounts (accountSubscribe, programSubscribe), transactions (logsSubscribe, signatureSubscribe),
  name: Solana RPC WebSocket Subscriptions API
  slug: solana-rpc-websocket-api
- baseURL: https://api.mainnet.solana.com
  baseurl_source: declared
  description: Methods for querying account state, balances, and program ownership
  name: Solana Accounts API
  phrasing_intents:
  - id: getAccountInfo
    intent: Get the account info for a public key
    question: What does a given Solana account contain on chain?
  - id: getBalance
    intent: Get the lamport balance of an account
    question: How many lamports does a specific account have?
  - id: getLargestAccounts
    intent: List the largest accounts by balance
    question: Which accounts hold the most lamports on the network?
  - id: getMinimumBalanceForRentExemption
    intent: Get the rent-exempt balance for an account size
    question: How much lamports does an account need to avoid rent?
  - id: getMultipleAccounts
    intent: Fetch several accounts in one call
    question: Can I fetch information for many accounts at once?
  - id: getProgramAccounts
    intent: List accounts owned by a program
    question: Which accounts belong to a specific program?
  phrasing_ops: 6
  slug: solana-accounts-api
- baseURL: https://api.mainnet.solana.com
  baseurl_source: declared
  description: Methods for querying blocks, slots, and ledger information
  name: Solana Blocks API
  phrasing_intents:
  - id: getBlock
    intent: Get a confirmed ledger block
    question: How do I see the transactions in a confirmed block?
  - id: getBlockCommitment
    intent: Get commitment for a block
    question: How committed is a particular block?
  - id: getBlockHeight
    intent: Get the current block height
    question: What block height is the current Solana node on?
  - id: getBlockProduction
    intent: Get recent block production
    question: How many blocks has each validator produced recently?
  - id: getBlocks
    intent: List confirmed blocks between slots
    question: Which blocks were confirmed between two slots?
  - id: getBlocksWithLimit
    intent: List confirmed blocks from a slot
    question: Can I get the next N confirmed blocks starting at a slot?
  - id: getBlockTime
    intent: Estimate when a block was produced
    question: When was a confirmed block actually produced?
  - id: getFirstAvailableBlock
    intent: Find the lowest unpurged block slot
    question: Which slot is the first confirmed block my node still has on disk?
  phrasing_ops: 10
  slug: solana-blocks-api
- baseURL: https://api.mainnet.solana.com
  baseurl_source: declared
  description: Methods for querying cluster nodes, validators, and network state
  name: Solana Cluster API
  phrasing_intents:
  - id: getClusterNodes
    intent: List nodes participating in the cluster
    question: Which nodes are currently participating in the Solana cluster?
  - id: getEpochInfo
    intent: Get information about the current epoch
    question: Which epoch is the cluster in right now?
  - id: getEpochSchedule
    intent: Get the cluster's epoch schedule
    question: What is the epoch schedule in this cluster's genesis config?
  - id: getGenesisHash
    intent: Get the cluster's genesis hash
    question: What is the genesis hash of the cluster I'm connected to?
  - id: getHealth
    intent: Check whether the node is healthy
    question: Is the Solana node I'm connected to healthy right now?
  - id: getHighestSnapshotSlot
    intent: Get the highest slot the node has snapshots for
    question: What is the highest slot this node has a snapshot for?
  - id: getIdentity
    intent: Get the node's identity public key
    question: Which identity public key does the node I'm connected to use?
  - id: getLeaderSchedule
    intent: Get the leader schedule for an epoch
    question: What is the leader schedule for an epoch?
  phrasing_ops: 15
  slug: solana-cluster-api
- baseURL: https://api.mainnet.solana.com
  baseurl_source: declared
  description: Methods for querying inflation, staking, and supply information
  name: Solana Economics API
  phrasing_intents:
  - id: getInflationGovernor
    intent: Get the inflation governor settings
    question: Which inflation governor parameters are in effect on Solana?
  - id: getInflationRate
    intent: Get inflation rates for the current epoch
    question: What inflation rate is the network paying in the current epoch?
  - id: getInflationReward
    intent: Get staking rewards for a list of addresses
    question: How much staking reward did my addresses earn in a given epoch?
  - id: getStakeMinimumDelegation
    intent: Get the minimum stake delegation
    question: What is the smallest amount of lamports I can delegate to a stake account?
  - id: getSupply
    intent: Get the current SOL supply
    question: What is the current total and circulating SOL supply?
  phrasing_ops: 5
  slug: solana-economics-api
- baseURL: https://api.mainnet.solana.com
  baseurl_source: declared
  description: Methods for querying SPL Token accounts, balances, and supply
  name: Solana Tokens API
  phrasing_intents:
  - id: getTokenAccountBalance
    intent: Get the balance of an SPL Token account
    question: How much of a token does a particular SPL Token account hold?
  - id: getTokenAccountsByDelegate
    intent: List SPL Token accounts delegated to a delegate
    question: Which SPL Token accounts have a given delegate approved?
  - id: getTokenAccountsByOwner
    intent: List SPL Token accounts owned by an address
    question: What SPL Token accounts belong to a particular owner?
  - id: getTokenLargestAccounts
    intent: List the largest SPL Token accounts
    question: Which accounts hold the most of a given SPL Token?
  - id: getTokenSupply
    intent: Get the total supply of an SPL Token mint
    question: What is the total supply of an SPL Token?
  phrasing_ops: 5
  slug: solana-tokens-api
- baseURL: https://api.mainnet.solana.com
  baseurl_source: declared
  description: Methods for sending, simulating, and querying transactions
  name: Solana Transactions API
  phrasing_intents:
  - id: sendTransaction
    intent: Send a signed transaction to the cluster
    question: How do I broadcast a signed transaction to the Solana network?
  - id: simulateTransaction
    intent: Simulate a transaction without broadcasting
    question: Can I preview the outcome of a transaction before sending it?
  - id: getTransaction
    intent: Get details of a confirmed transaction
    question: How do I see the outcome of a transaction that's already confirmed?
  - id: getSignaturesForAddress
    intent: List transaction signatures involving an address
    question: Which transactions have involved a particular public key?
  - id: getSignatureStatuses
    intent: Check statuses of transaction signatures
    question: Have my recent transaction signatures already been confirmed?
  - id: getFeeForMessage
    intent: Estimate the fee a message will cost
    question: What fee will the network charge for a particular message?
  - id: getLatestBlockhash
    intent: Get the latest blockhash and valid height
    question: What is the latest blockhash and last valid block height for a transaction?
  - id: isBlockhashValid
    intent: Check whether a blockhash is still valid
    question: Has the blockhash I built my transaction on expired?
  phrasing_ops: 11
  slug: solana-transactions-api
arazzos:
- description: Read an account's size and lamports, then look up the rent-exempt minimum for that size.
  name: Solana Check Whether an Account Is Rent Exempt
  slug: solana-account-rent-exemption-workflow
- description: List an address's recent transaction signatures and expand the newest one into full detail.
  name: Solana Page an Address's Transaction History
  slug: solana-address-transaction-history-workflow
- description: Resolve the current slot, fetch its block, and read the block's timestamp and commitment.
  name: Solana Inspect a Confirmed Block at the Current Slot
  slug: solana-block-inspection-workflow
- description: Probe an RPC node's health, version, current slot, epoch position, and block height.
  name: Solana Run a Cluster Health and Readiness Check
  slug: solana-cluster-health-check-workflow
- description: Check node health, record a balance, request an airdrop, confirm it, and verify the balance moved.
  name: Solana Request a Devnet Airdrop and Confirm Funding
  slug: solana-devnet-airdrop-workflow
- description: Fetch a blockhash, price a message, sample recent priority fees, and re-check blockhash validity.
  name: Solana Estimate Transaction Fees and Priority Fees
  slug: solana-fee-estimation-workflow
- description: Read epoch position and schedule, fetch the leader schedule, and identify the current and upcoming leaders.
  name: Solana Resolve the Current Epoch's Leader Schedule
  slug: solana-leader-schedule-workflow
- description: Find the node's earliest available block and minimum retained slot, then walk a page of blocks.
  name: Solana Discover the Available Ledger Range and Backfill Blocks
  slug: solana-ledger-backfill-range-workflow
- description: Pull recent performance samples, the running transaction count, block production, and the node list.
  name: Solana Sample Network Performance and Block Production
  slug: solana-network-performance-workflow
- description: Read total and circulating supply, profile the largest accounts, and read inflation and staking floors.
  name: Solana Snapshot Network Supply and Staking Economics
  slug: solana-network-supply-economics-workflow
- description: Read a node's identity, genesis hash, version, snapshot slots, and shred-processing high-water marks.
  name: Solana Identify a Node and Its Cluster and Snapshot State
  slug: solana-node-identity-snapshot-workflow
- description: Verify an address is an executable program, list the accounts it owns, and batch-read the first of them.
  name: Solana Scan a Program's Owned Accounts
  slug: solana-program-accounts-scan-workflow
- description: Fetch a blockhash, simulate a signed transaction, send it, poll to finality, and read it back.
  name: Solana Submit a Transaction and Confirm It
  slug: solana-send-transaction-lifecycle-workflow
- description: List the token accounts a delegate can spend from, resolve one balance, and inspect the account.
  name: Solana Audit Token Accounts Delegated to an Address
  slug: solana-token-delegate-audit-workflow
- description: Read a mint's total supply, list its 20 largest token accounts, and inspect the top holder.
  name: Solana Analyze an SPL Token Mint and Its Largest Holders
  slug: solana-token-mint-analytics-workflow
- description: Read the current epoch, list current and delinquent vote accounts, and resolve inflation rewards.
  name: Solana Audit Validator Vote Accounts and Inflation Rewards
  slug: solana-validator-rewards-workflow
- description: Read a wallet's lamport balance, enumerate its SPL Token accounts, and price one token account.
  name: Solana Snapshot a Wallet's SOL and SPL Token Holdings
  slug: solana-wallet-portfolio-workflow
artifact_total: 65
collections:
- collection_type: postman
  name: Solana JSON-RPC Accounts API
  slug: postman-solana-accounts-api
- collection_type: postman
  name: Solana JSON-RPC Accounts Blocks API
  slug: postman-solana-blocks-api
- collection_type: postman
  name: Solana JSON-RPC Accounts Cluster API
  slug: postman-solana-cluster-api
- collection_type: postman
  name: Solana JSON-RPC Accounts Economics API
  slug: postman-solana-economics-api
- collection_type: postman
  name: Solana JSON-RPC Accounts Tokens API
  slug: postman-solana-tokens-api
- collection_type: postman
  name: Solana JSON-RPC Accounts Transactions API
  slug: postman-solana-transactions-api
- collection_type: open
  name: Solana JSON-RPC Accounts API
  slug: open-solana-accounts-api
- collection_type: open
  name: Solana JSON-RPC Accounts Blocks API
  slug: open-solana-blocks-api
- collection_type: open
  name: Solana JSON-RPC Accounts Cluster API
  slug: open-solana-cluster-api
- collection_type: open
  name: Solana JSON-RPC Accounts Economics API
  slug: open-solana-economics-api
- collection_type: open
  name: Solana JSON-RPC Accounts Tokens API
  slug: open-solana-tokens-api
- collection_type: open
  name: Solana JSON-RPC Accounts Transactions API
  slug: open-solana-transactions-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/anza-xyz/kit/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/anza-xyz/kit/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/anza-xyz/kit/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/anza-xyz/kit/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/anza-xyz/kit/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/solana/overview
- group: agent
  href: https://artifacts.apis.io/solana/agentic-access/solana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solana-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/solana/security/solana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solana.com/
- group: start
  title: ''
  type: Portal
  url: https://solana.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://solana.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://solana.com/docs/intro/quick-start
- group: other
  title: Solana RPC Overview
  type: RPC
  url: https://solana.com/docs/rpc
- group: auth
  title: Public endpoints require no API key; private RPC providers require API keys
  type: Authentication
  url: https://solana.com/docs/rpc
- group: auth
  href: https://artifacts.apis.io/solana/authentication/solana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solana-authentication.yml
- group: build
  title: Official JavaScript/TypeScript SDKs
  type: SDKs
  url: https://solana.com/docs/clients/official/javascript
- group: build
  title: '@solana/kit (Recommended TypeScript SDK)'
  type: SDKs
  url: https://www.npmjs.com/package/@solana/kit
- group: build
  title: '@solana/web3.js (Legacy TypeScript SDK)'
  type: SDKs
  url: https://www.npmjs.com/package/@solana/web3.js
- group: build
  title: '@solana/client (Headless Runtime)'
  type: SDKs
  url: https://www.npmjs.com/package/@solana/client
- group: build
  title: '@solana/react-hooks (React Integration)'
  type: SDKs
  url: https://www.npmjs.com/package/@solana/react-hooks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solana-labs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solana-foundation
- group: build
  title: '@solana/kit SDK Repository'
  type: GitHubRepository
  url: https://github.com/anza-xyz/kit
- group: build
  title: '@solana/web3.js SDK Repository'
  type: GitHubRepository
  url: https://github.com/solana-foundation/solana-web3.js
- group: operate
  title: ''
  type: StatusPage
  url: https://status.solana.com/
- group: operate
  title: Solana Changelog
  type: ChangeLog
  url: https://solanacompass.com/learn/Changelog
- group: company
  title: ''
  type: Blog
  url: https://solana.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solana.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solana.com/privacy-policy
- group: operate
  href: https://artifacts.apis.io/solana/rate-limits/solana-rpc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solana-rpc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/solana/plans/solana-plans.yml
  title: ''
  type: Plans
  url: plans/solana-plans.yml
- group: commercial
  href: https://artifacts.apis.io/solana/finops/solana-finops.yml
  title: ''
  type: FinOps
  url: finops/solana-finops.yml
- group: docs
  href: https://artifacts.apis.io/solana/openapi/_original/solana-rpc-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/solana-rpc-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/solana/overlays/solana-rpc-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solana-rpc-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/solana/packages/solana-packages.yml
  title: ''
  type: Packages
  url: packages/solana-packages.yml
- group: agent
  href: https://artifacts.apis.io/solana/well-known/solana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solana-well-known.yml
- group: agent
  href: https://artifacts.apis.io/solana/mcp/solana-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/solana-mcp.yml
- group: agent
  href: https://artifacts.apis.io/solana/llms/solana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solana-llms.txt
- group: agent
  href: https://artifacts.apis.io/solana/llms/solana-llms-full.txt
  title: llms-full.txt (inline docs corpus)
  type: LLMsTxt
  url: llms/solana-llms-full.txt
- group: design
  href: https://artifacts.apis.io/solana/conformance/solana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solana-conformance.yml
- group: design
  href: https://artifacts.apis.io/solana/errors/solana-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solana-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solana/lifecycle/solana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solana-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/solana/changelog/solana-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/solana-changelog.yml
- group: design
  href: https://artifacts.apis.io/solana/conventions/solana-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solana-conventions.yml
- group: design
  href: https://artifacts.apis.io/solana/data-model/solana-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solana-data-model.yml
- group: start
  href: https://artifacts.apis.io/solana/sandbox/solana-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/solana-sandbox.yml
- group: build
  href: https://artifacts.apis.io/solana/cli/solana-cli.yml
  title: ''
  type: CLI
  url: cli/solana-cli.yml
- group: docs
  href: https://artifacts.apis.io/solana/json-schema/solana-rpc-schemas.json
  title: ''
  type: JSONSchema
  url: json-schema/solana-rpc-schemas.json
- group: build
  href: https://artifacts.apis.io/solana/examples/solana-rpc-examples.json
  title: ''
  type: Examples
  url: examples/solana-rpc-examples.json
- group: design
  href: https://artifacts.apis.io/solana/vocabulary/solana-rpc-vocabulary.json
  title: ''
  type: Vocabulary
  url: vocabulary/solana-rpc-vocabulary.json
- group: design
  href: https://artifacts.apis.io/solana/json-ld/solana-rpc-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/solana-rpc-context.jsonld
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-send-transaction-lifecycle-workflow.yml
  title: Solana Submit a Transaction and Confirm It
  type: Arazzo
  url: arazzo/solana-send-transaction-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-devnet-airdrop-workflow.yml
  title: Solana Request a Devnet Airdrop and Confirm Funding
  type: Arazzo
  url: arazzo/solana-devnet-airdrop-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-wallet-portfolio-workflow.yml
  title: Solana Snapshot a Wallet's SOL and SPL Token Holdings
  type: Arazzo
  url: arazzo/solana-wallet-portfolio-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-address-transaction-history-workflow.yml
  title: Solana Page an Address's Transaction History
  type: Arazzo
  url: arazzo/solana-address-transaction-history-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-fee-estimation-workflow.yml
  title: Solana Estimate Transaction Fees and Priority Fees
  type: Arazzo
  url: arazzo/solana-fee-estimation-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-account-rent-exemption-workflow.yml
  title: Solana Check Whether an Account Is Rent Exempt
  type: Arazzo
  url: arazzo/solana-account-rent-exemption-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-token-mint-analytics-workflow.yml
  title: Solana Analyze an SPL Token Mint and Its Largest Holders
  type: Arazzo
  url: arazzo/solana-token-mint-analytics-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-token-delegate-audit-workflow.yml
  title: Solana Audit Token Accounts Delegated to an Address
  type: Arazzo
  url: arazzo/solana-token-delegate-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-program-accounts-scan-workflow.yml
  title: Solana Scan a Program's Owned Accounts
  type: Arazzo
  url: arazzo/solana-program-accounts-scan-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-cluster-health-check-workflow.yml
  title: Solana Run a Cluster Health and Readiness Check
  type: Arazzo
  url: arazzo/solana-cluster-health-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-node-identity-snapshot-workflow.yml
  title: Solana Identify a Node and Its Cluster and Snapshot State
  type: Arazzo
  url: arazzo/solana-node-identity-snapshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-block-inspection-workflow.yml
  title: Solana Inspect a Confirmed Block at the Current Slot
  type: Arazzo
  url: arazzo/solana-block-inspection-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-ledger-backfill-range-workflow.yml
  title: Solana Discover the Available Ledger Range and Backfill Blocks
  type: Arazzo
  url: arazzo/solana-ledger-backfill-range-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-leader-schedule-workflow.yml
  title: Solana Resolve the Current Epoch's Leader Schedule
  type: Arazzo
  url: arazzo/solana-leader-schedule-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-network-performance-workflow.yml
  title: Solana Sample Network Performance and Block Production
  type: Arazzo
  url: arazzo/solana-network-performance-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-validator-rewards-workflow.yml
  title: Solana Audit Validator Vote Accounts and Inflation Rewards
  type: Arazzo
  url: arazzo/solana-validator-rewards-workflow.yml
- group: design
  href: https://artifacts.apis.io/solana/arazzo/solana-network-supply-economics-workflow.yml
  title: Solana Snapshot Network Supply and Staking Economics
  type: Arazzo
  url: arazzo/solana-network-supply-economics-workflow.yml
- group: commercial
  href: https://artifacts.apis.io/solana/terms/solana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solana/privacy/solana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solana/eligibility/solana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solana-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/solana/ai-preferences/solana-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/solana-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/solana/data-license/solana-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/solana-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/solana-foundation/solana-dev-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/solana-foundation/eth-to-sol-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/solana-foundation/pay
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/solana-foundation/solana-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/solana-foundation/pay-kit
created: '2026-06-13'
description: Solana is a high-performance blockchain platform designed for fast, secure, and scalable decentralized applications and marketplaces. It exposes a JSON-RPC 2.0 API over HTTP and WebSocket for querying accounts, transactions, programs, token balances, blocks, and cluster state, as well as submitting and simulating transactions. Three public clusters are available — Mainnet, Devnet, and Testnet — with dedicated API nodes for each environment.
examples:
- key_count: 5
  name: Solana Rpc Examples
  slug: solana-rpc-examples
features:
- description: Standard JSON-RPC 2.0 protocol over HTTP POST to cluster API nodes
  name: JSON-RPC 2.0 over HTTP
- description: Real-time push notifications for accounts, transactions, blocks, and cluster events
  name: WebSocket Subscriptions
- description: Mainnet (production), Devnet (development), and Testnet (validator testing) environments
  name: Three Network Clusters
- description: processed, confirmed, and finalized commitment levels for all applicable methods
  name: Commitment Levels
- description: Full support for querying SPL Token accounts, balances, delegates, and supply
  name: SPL Token Support
- description: Simulate transactions before broadcasting to catch errors without consuming fees
  name: Transaction Simulation
- description: Query recent prioritization fees to optimize transaction landing time
  name: Priority Fees
- description: Request free SOL airdrops on Devnet and Testnet for development and testing
  name: Airdrop (Devnet/Testnet)
finops:
- has_sources: true
  method: generated
  name: Solana Finops
  primary_unit: transaction / request
  service_category: Blockchain Infrastructure
  slug: solana-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solana.png
json_schemas:
- name: Solana JSON-RPC API Schemas
  property_count: 0
  slug: solana-rpc-schemas
jsonld:
- class_count: 17
  name: Solana Rpc Context
  property_count: 56
  slug: solana-rpc-context
layout: provider
modified: '2026-06-20'
name: Solana
nav: Providers
network: true
overview: 'Solana publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, Blocks API, Cluster API, and 9 more. Tagged areas include Solana, Blockchain, Cryptocurrency, Web3, and DeFi.


  The Solana catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Solana''s developer surface includes developer portal, documentation, getting-started guide, authentication, changelog, engineering blog, sandbox, and 71 more developer resources.'
plans:
- name: Solana Plans
  plan_count: 3
  slug: solana-plans
random_paper: 38
rate_limits:
- limit_count: 5
  name: Solana Rpc Rate Limits
  slug: solana-rpc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Solana — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: solana-jsonschema-spectral-rules
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: base
      contribution: 2.95
      facet: open_source
      score: 89.6
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.09
  coverage:
    artifact_dirs: 43
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 44.7
    contract_governance: 28.0
    contract_quality: 63.1
    developer_ergonomics: 91.2
    discoverability: 73.2
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 89.6
  previous_composite: 64.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/solana/solana-2026-06-20T194144.png
security:
- kind: authentication
  name: Solana Authentication
  slug: solana-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Solana Domain Security
  slug: solana-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: solana
tags:
- Solana
- Blockchain
- Cryptocurrency
- Web3
- DeFi
- Transaction
- Tokens
use_cases:
- description: Query token balances, account states, and submit transactions for decentralized finance apps
  name: DeFi Application Backend
- description: Retrieve program accounts and token account data to power NFT discovery and trading
  name: NFT Marketplace Integration
- description: Stream block and transaction data via subscriptions for real-time analytics pipelines
  name: Blockchain Analytics
- description: Check balances, fetch transaction history, sign and send transactions for wallet apps
  name: Wallet Development
- description: Monitor cluster health, epoch schedules, slot leaders, and vote accounts
  name: Validator Monitoring
- description: Interact with SPL Token program to create and manage fungible and non-fungible tokens
  name: Token Issuance
website: https://solana.com/
---
