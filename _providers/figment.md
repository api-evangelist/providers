---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 1
  name: Figment Agentic Access
  operation_count: 129
  slug: figment-agentic-access
  summary_line: 129 operations · 80 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted Model Context Protocol server served from Figment's own documentation host at docs.figment.io/mcp, exposing the Figment documentation and API reference to MCP clients. The endpoint is OAuth-pro
  name: Figment Documentation MCP Server
  slug: figment-documentation-mcp-server
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Addresses API from Figment — 1 operation(s) for addresses.
  name: Figment Addresses API
  phrasing_intents:
  - id: tracked-address-create
    intent: Track an account address for fees
    question: How do I start tracking an account address for fee calculations?
  phrasing_ops: 1
  slug: figment-addresses-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Aptos API from Figment — 1 operation(s) for aptos.
  name: Figment Aptos API
  phrasing_intents:
  - id: aptos-stake
    intent: Get a staking transaction
    question: How do I get the transaction for staking APT on Aptos?
  phrasing_ops: 1
  slug: figment-aptos-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Avalanche API from Figment — 5 operation(s) for avalanche.
  name: Figment Avalanche API
  phrasing_intents:
  - id: broadcast-avalanche-tx
    intent: Broadcast an Avalanche transaction
    question: How do I send a signed Avalanche transaction to the network?
  - id: build-avalanche-delegate-tx
    intent: Delegate AVAX to a validator
    question: How do I stake AVAX on a validator for a set period?
  - id: build-avalanche-export-tx
    intent: Export AVAX from C-Chain to P-Chain
    question: How do I move AVAX from the C-Chain to the P-Chain?
  - id: build-avalanche-import-tx
    intent: Build an Avalanche C-chain import transaction
    question: How do I move a native token from the P-Chain to the C-Chain?
  - id: build-avalanche-self-bond-tx
    intent: Self-bond AVAX to a validator
    question: How do I stake my own AVAX on a validator I run?
  phrasing_ops: 5
  slug: figment-avalanche-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Blockfrost Projects API from Figment — 2 operation(s) for blockfrost projects.
  name: Figment Blockfrost Projects API
  phrasing_intents:
  - id: get-blockfrost-projects
    intent: List Blockfrost projects
    question: Which projects are registered with Blockfrost?
  - id: add-blockfrost-project
    intent: Add a project to Blockfrost
    question: How do I register a new project with Blockfrost?
  - id: remove-blockfrost-projects
    intent: Remove a Blockfrost project
    question: How do I unregister a project from Blockfrost?
  phrasing_ops: 3
  slug: figment-blockfrost-projects-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Cardano API from Figment — 12 operation(s) for cardano.
  name: Figment Cardano API
  phrasing_intents:
  - id: cardano-broadcast-fireblocks-transaction
    intent: Broadcast a Fireblocks-signed Cardano transaction
    question: How do I broadcast a Cardano transaction that Fireblocks signed?
  - id: cardano-broadcast-transaction
    intent: Broadcast a signed Cardano transaction
    question: How do I broadcast a Cardano transaction that already has a signature?
  - id: cardano-epoch
    intent: Get a Cardano epoch
    question: What is the current Cardano epoch number?
  - id: cardano-pools
    intent: List Cardano stake pools
    question: Which stake pools are available on Cardano?
  - id: cardano-rewards-withdrawals
    intent: Get Cardano rewards withdrawals
    question: Has my stake rewards withdrawal been processed?
  - id: cardano-delegate
    intent: Delegate stake to a pool
    question: How do I delegate my stake to a stake pool?
  - id: cardano-transfer
    intent: Send ADA from one address to another
    question: How do I send ADA from my wallet to someone else?
  - id: cardano-transfers
    intent: List Cardano transfers
    question: What Cardano transfers have been made on my account?
  phrasing_ops: 12
  slug: figment-cardano-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Cosmos API from Figment — 6 operation(s) for cosmos.
  name: Figment Cosmos API
  phrasing_intents:
  - id: broadcast-cosmos-tx
    intent: Broadcast a signed Cosmos transaction
    question: How do I submit a signed Cosmos transaction to a network?
  - id: createCosmosClaimRewardsTransaction
    intent: Claim staking rewards
    question: How do I claim rewards from my delegations?
  - id: createCosmosDelegateTransaction
    intent: Delegate tokens to a validator
    question: How do I stake my tokens with a validator?
  - id: createCosmosTransferTransaction
    intent: Transfer tokens between accounts
    question: How do I send tokens from one Cosmos account to another?
  - id: createCosmosUndelegateTransaction
    intent: Undelegate tokens from a validator
    question: How do I withdraw staked tokens from a validator?
  - id: atom-rewards
    intent: Get ATOM rewards for delegators
    question: How much ATOM reward has each delegator earned?
  phrasing_ops: 6
  slug: figment-cosmos-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Ethereum API from Figment — 20 operation(s) for ethereum.
  name: Figment Ethereum API
  phrasing_intents:
  - id: create-validators
    intent: Create new Ethereum validators
    question: How do I create new Ethereum validators with Figment?
  - id: get-validators
    intent: List Ethereum validators
    question: Which validators are active on a network?
  - id: broadcast-staking-tx
    intent: Broadcast a staking transaction
    question: How do I broadcast a staking transaction?
  - id: ethereum-validators-summary
    intent: Summarize Ethereum validators
    question: What is the validator status summary for a network?
  - id: ethereum-activity
    intent: List Ethereum staking activity
    question: What staking activity has my organization had?
  - id: eth-rewards
    intent: Get Ethereum validator rewards
    question: How much reward did my validators earn?
  - id: eth-withdrawals
    intent: Get Ethereum validator withdrawals
    question: How much has my validator withdrawn?
  - id: exit-validators
    intent: Exit validators
    question: How do I exit validators?
  phrasing_ops: 21
  slug: figment-ethereum-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The NEAR API from Figment — 6 operation(s) for near.
  name: Figment NEAR API
  phrasing_intents:
  - id: near-rewards
    intent: Get NEAR staking rewards for delegators
    question: How much NEAR did my delegator accounts earn in staking rewards between two epochs?
  - id: near-broadcast-tx
    intent: Broadcast a NEAR transaction
    question: How do I send a NEAR transaction to the network?
  - id: near-delegate
    intent: Delegate NEAR to a validator
    question: How do I stake my NEAR by delegating it to a validator?
  - id: near-get-stakes
    intent: List NEAR stakes on a network
    question: Which validators am I staking my NEAR on?
  - id: near-undelegate
    intent: Undelegate NEAR from a validator
    question: How do I withdraw staked NEAR from a validator?
  - id: near-withdraw
    intent: Withdraw unstaked NEAR from a validator
    question: How can I withdraw NEAR I previously unstaked from a validator?
  phrasing_ops: 6
  slug: figment-near-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Osmosis API from Figment — 3 operation(s) for osmosis.
  name: Figment Osmosis API
  phrasing_intents:
  - id: broadcast-osmosis-tx
    intent: Broadcast an Osmosis transaction
    question: How do I send a signed Osmosis transaction to the network?
  - id: createOsmosisDelegateTransaction
    intent: Delegate Osmosis tokens to a validator
    question: How do I stake Osmosis tokens on a validator?
  - id: createOsmosisUndelegateTransaction
    intent: Undelegate Osmosis tokens from a validator
    question: How do I withdraw staked Osmosis tokens from a validator?
  phrasing_ops: 3
  slug: figment-osmosis-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Partners - Ethereum API from Figment — 1 operation(s) for partners - ethereum.
  name: Figment Partners - Ethereum API
  phrasing_intents:
  - id: partner_ethereum_validators
    intent: List Ethereum validators
    question: Which Ethereum validators are on my partner account?
  phrasing_ops: 1
  slug: figment-partners-ethereum-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Polkadot API from Figment — 4 operation(s) for polkadot.
  name: Figment Polkadot API
  phrasing_intents:
  - id: polkadot-rewards
    intent: Get Polkadot rewards for stash accounts
    question: How much DOT did my stash accounts earn over a time range?
  - id: polkadot-add-nomination-proxy
    intent: Add a proxy for a nominator
    question: How do I set up a proxy so my controller can nominate for me?
  - id: polkadot-revoke-nomination-proxy
    intent: Revoke a nomination proxy
    question: How do I remove a proxy so my controller can no longer nominate for me?
  - id: polkadot-rewards-rates
    intent: Get Polkadot reward rates
    question: What is the current Polkadot reward rate?
  phrasing_ops: 4
  slug: figment-polkadot-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Polygon API from Figment — 1 operation(s) for polygon.
  name: Figment Polygon API
  phrasing_intents:
  - id: matic-rewards
    intent: Claim MATIC rewards for delegators
    question: How do I claim MATIC rewards for my delegators?
  phrasing_ops: 1
  slug: figment-polygon-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Portfolio API from Figment — 1 operation(s) for portfolio.
  name: Figment Portfolio API
  phrasing_intents:
  - id: portfolio
    intent: Get my portfolio
    question: What is in my portfolio?
  phrasing_ops: 1
  slug: figment-portfolio-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Rewards API from Figment — 6 operation(s) for rewards.
  name: Figment Rewards API
  phrasing_intents:
  - id: get-ethereum-net-rewards
    intent: Get net staking rewards for Ethereum
    question: How much net staking reward did I earn on Ethereum between two dates?
  - id: get-injective-rewards
    intent: Get Injective rewards for a period
    question: How much Injective reward did I earn between two dates?
  - id: get-sui-rewards
    intent: Get Sui staking rewards for a period
    question: How much Sui staking reward did I earn between two dates?
  - id: get-avalanche-rewards
    intent: Get Avalanche staking rewards for a period
    question: How much Avalanche staking reward did I earn between two dates?
  - id: get-sui-rewards-rates
    intent: Get Sui staking reward rates
    question: What is the current Sui staking reward rate?
  - id: get-cardano-rewards-rates
    intent: Get Cardano staking reward rates
    question: What is the current Cardano staking reward rate?
  phrasing_ops: 6
  slug: figment-rewards-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Solana API from Figment — 12 operation(s) for solana.
  name: Figment Solana API
  phrasing_intents:
  - id: solana-stake
    intent: Stake SOL into a validator
    question: How do I stake my SOL into a validator?
  - id: solana-broadcast
    intent: Broadcast a Solana transaction
    question: How do I send a raw transaction to the Solana network?
  - id: solana-undelegate
    intent: Undelegate a staked account
    question: How do I undelegate a staked account from its validator?
  - id: solana-withdraw
    intent: Withdraw staked SOL
    question: How do I withdraw SOL from a staked account?
  - id: solana-stakes
    intent: List staked accounts
    question: Which stake accounts does my organization hold?
  - id: sol-rewards
    intent: Get staking rewards
    question: How much staking reward am I earning?
  - id: sol-rewards-rates
    intent: Get staking reward rates
    question: What is the current staking reward rate?
  - id: solana-allocated-rewards
    intent: Calculate allocated staking rewards
    question: How much staking reward did I earn over a date range?
  phrasing_ops: 12
  slug: figment-solana-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Stablecoins API from Figment — 6 operation(s) for stablecoins.
  name: Figment Stablecoins API
  phrasing_intents:
  - id: opentrade-approve-tx
    intent: Approve a vault deposit
    question: How do I approve a USDC deposit into an Opentrade vault?
  - id: opentrade-get-address-balance
    intent: Get a depositor's vault balance
    question: How much USDC does a depositor hold in a vault?
  - id: opentrade-deposit-tx
    intent: Deposit USDC into a vault
    question: How do I deposit USDC into an Opentrade vault?
  - id: opentrade-redeem-tx
    intent: Redeem vault shares for USDC
    question: How do I redeem vault shares back into USDC?
  - id: get-opentrade-rewards
    intent: Get Opentrade rewards for a period
    question: How much Opentrade yield did I earn between two dates?
  - id: opentrade-apr
    intent: Get a vault's annual percentage rate
    question: What is the current APR of an Opentrade vault?
  phrasing_ops: 6
  slug: figment-stablecoins-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Staking Flows API from Figment — 3 operation(s) for staking flows.
  name: Figment Staking Flows API
  phrasing_intents:
  - id: create-flow
    intent: Start a new staking flow
    question: How do I start a new staking flow?
  - id: get-flows
    intent: List staking flows
    question: Which staking flows are available?
  - id: get-flow
    intent: Get a staking flow
    question: What are the details of one staking flow?
  - id: flow-next
    intent: Advance a staking flow
    question: How do I move a staking flow to its next step?
  phrasing_ops: 4
  slug: figment-staking-flows-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Statements API from Figment — 1 operation(s) for statements.
  name: Figment Statements API
  phrasing_intents:
  - id: get-statements
    intent: Get a month's statements
    question: How do I pull the statements for a given month?
  phrasing_ops: 1
  slug: figment-statements-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Sui API from Figment — 4 operation(s) for sui.
  name: Figment Sui API
  phrasing_intents:
  - id: broadcast-sui-tx
    intent: Broadcast a signed Sui transaction
    question: How do I send a signed Sui transaction onto the network?
  - id: build-sui-stake-tx
    intent: Delegate Sui to a validator
    question: How do I stake Sui to a validator?
  - id: sui-get-stakes
    intent: List a delegator's Sui stakes
    question: Which Sui stakes does a delegator hold?
  - id: sui-withdraw-tx
    intent: Withdraw staked Sui
    question: How do I withdraw staked Sui from a validator?
  phrasing_ops: 4
  slug: figment-sui-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Transactions API from Figment — 1 operation(s) for transactions.
  name: Figment Transactions API
  phrasing_intents:
  - id: postInjectiveTransactionsBroadcast
    intent: Broadcast a signed transaction
    question: How do I broadcast a signed transaction to the Injective chain?
  phrasing_ops: 1
  slug: figment-transactions-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Validators API from Figment — 1 operation(s) for validators.
  name: Figment Validators API
  phrasing_intents:
  - id: list-validators
    intent: List validators visible to my organization
    question: Which validators can my organization see?
  phrasing_ops: 1
  slug: figment-validators-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Vaulta API from Figment — 5 operation(s) for vaulta.
  name: Figment Vaulta API
  phrasing_intents:
  - id: broadcast-vaulta-tx
    intent: Broadcast a Vaulta staking transaction
    question: How do I broadcast a staking transaction on Vaulta?
  - id: vaulta-stake-tx
    intent: Stake on Vaulta
    question: How do I stake on Vaulta?
  - id: vaulta-unstake-tx
    intent: Unstake from Vaulta
    question: How do I unstake REX from Vaulta?
  - id: vaulta-vote-tx
    intent: Vote on Vaulta
    question: How do I vote on Vaulta?
  - id: vaulta-withdraw-tx
    intent: Withdraw from Vaulta
    question: How do I withdraw A from Vaulta?
  phrasing_ops: 5
  slug: figment-vaulta-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The Vaults API from Figment — 19 operation(s) for vaults.
  name: Figment Vaults API
  phrasing_intents:
  - id: create-vault-transactions
    intent: Create a validator vault
    question: How do I create a new validator vault on a network?
  - id: set-region
    intent: Provision validators in a region
    question: How do I move the validators of an existing vault into a different region?
  - id: configure-figment-vault
    intent: Configure a Figment validator vault
    question: How do I configure a Figment validator vault for a network?
  - id: update-allowlist-transactions
    intent: Update a validator vault's allowlist
    question: How do I add or remove validator addresses from a vault's allowlist?
  - id: deposit-transactions
    intent: Deposit ETH into a validator vault
    question: How do I deposit ETH into a validator vault?
  - id: create-withdraw-transactions
    intent: Withdraw ETH from a validator vault
    question: How do I withdraw ETH from a validator vault?
  - id: create-claim-withdrawal-transactions
    intent: Claim a validator vault withdrawal
    question: How do I claim an exit queue withdrawal from a validator vault?
  - id: show-allowlist
    intent: List a validator vault's allowlist
    question: Which validator addresses are on a vault's allowlist?
  phrasing_ops: 19
  slug: figment-vaults-api
- baseURL: https://api.figment.io
  baseurl_source: declared
  description: The x402 API from Figment — 5 operation(s) for x402.
  name: Figment X402 API
  phrasing_intents:
  - id: getX402Supported
    intent: Check which X402 features are supported
    question: Which X402 protocol features does this facilitator support?
  - id: postX402Verify
    intent: Verify an X402 payment envelope
    question: How do I validate an X402 payment envelope before settling it?
  - id: postX402Settle
    intent: Settle an X402 payment
    question: How do I settle an X402 payment once it's verified?
  - id: getX402PartnerAnalytics
    intent: Get partner settlement analytics
    question: How many settlements has my partner organization done on a network?
  - id: getX402SettlementReports
    intent: Get daily settlement reports
    question: What payments settled on my organization each day?
  phrasing_ops: 5
  slug: figment-x402-api
artifact_total: 62
collections:
- collection_type: open
  name: Figment Addresses API
  slug: open-figment-addresses-api
- collection_type: open
  name: Figment Aptos API
  slug: open-figment-aptos-api
- collection_type: open
  name: Figment Avalanche API
  slug: open-figment-avalanche-api
- collection_type: open
  name: Figment Blockfrost Projects API
  slug: open-figment-blockfrost-projects-api
- collection_type: open
  name: Figment Cardano API
  slug: open-figment-cardano-api
- collection_type: open
  name: Figment Cosmos API
  slug: open-figment-cosmos-api
- collection_type: open
  name: Figment Ethereum API
  slug: open-figment-ethereum-api
- collection_type: open
  name: Figment NEAR API
  slug: open-figment-near-api
- collection_type: open
  name: Figment Osmosis API
  slug: open-figment-osmosis-api
- collection_type: open
  name: Figment Partners - Ethereum API
  slug: open-figment-partners-ethereum-api
- collection_type: open
  name: Figment Polkadot API
  slug: open-figment-polkadot-api
- collection_type: open
  name: Figment Polygon API
  slug: open-figment-polygon-api
- collection_type: open
  name: Figment Portfolio API
  slug: open-figment-portfolio-api
- collection_type: open
  name: Figment Rewards API
  slug: open-figment-rewards-api
- collection_type: open
  name: Figment Solana API
  slug: open-figment-solana-api
- collection_type: open
  name: Figment Stablecoins API
  slug: open-figment-stablecoins-api
- collection_type: open
  name: Figment Staking Flows API
  slug: open-figment-staking-flows-api
- collection_type: open
  name: Figment Statements API
  slug: open-figment-statements-api
- collection_type: open
  name: Figment Sui API
  slug: open-figment-sui-api
- collection_type: open
  name: Figment Transactions API
  slug: open-figment-transactions-api
- collection_type: open
  name: Figment Validators API
  slug: open-figment-validators-api
- collection_type: open
  name: Figment Vaulta API
  slug: open-figment-vaulta-api
- collection_type: open
  name: Figment Vaults API
  slug: open-figment-vaults-api
- collection_type: open
  name: Figment X402 API
  slug: open-figment-x402-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.figment.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.figment.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.figment.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.figment.io/reference/getting-started-1
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.figment.io/reference/getting-started-1
- group: operate
  title: ''
  type: Support
  url: https://www.figment.io/company/meet-with-us/
- group: company
  title: ''
  type: Blog
  url: https://www.figment.io/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/figment-networks
- group: start
  title: ''
  type: SignUp
  url: https://app.figment.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.figment.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.figment.io/general-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.figment.io/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.figment.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.figment.io/changelog
- group: operate
  href: https://artifacts.apis.io/figment/changelog/figment-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/figment-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.figment.io/
- group: auth
  href: https://artifacts.apis.io/figment/security/figment-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/figment-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.figment.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/figment/well-known/figment-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/figment-security.txt
- group: auth
  href: https://artifacts.apis.io/figment/security/figment-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/figment-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/figment/security/figment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/figment-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/figment/well-known/figment-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/figment-well-known.yml
- group: agent
  href: https://artifacts.apis.io/figment/llms/figment-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/figment-llms.txt
- group: agent
  href: https://artifacts.apis.io/figment/llms/figment-www-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/figment-www-llms.txt
- group: build
  href: https://artifacts.apis.io/figment/packages/figment-packages.yml
  title: ''
  type: Packages
  url: packages/figment-packages.yml
- group: build
  href: https://artifacts.apis.io/figment/packages/figment-packages.yml
  title: ''
  type: SDKs
  url: packages/figment-packages.yml
- group: design
  href: https://artifacts.apis.io/figment/components/figment-components.yml
  title: ''
  type: Components
  url: components/figment-components.yml
- group: start
  href: https://artifacts.apis.io/figment/sandbox/figment-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/figment-sandbox.yml
- group: design
  href: https://artifacts.apis.io/figment/lifecycle/figment-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/figment-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/figment/conformance/figment-conformance.yml
  title: ''
  type: Conformance
  url: conformance/figment-conformance.yml
- group: design
  href: https://artifacts.apis.io/figment/conventions/figment-conventions.yml
  title: ''
  type: Conventions
  url: conventions/figment-conventions.yml
- group: design
  href: https://artifacts.apis.io/figment/conventions/figment-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/figment-conventions.yml
- group: auth
  href: https://artifacts.apis.io/figment/authentication/figment-authentication.yml
  title: ''
  type: Authentication
  url: authentication/figment-authentication.yml
- group: design
  href: https://artifacts.apis.io/figment/errors/figment-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/figment-problem-types.yml
- group: design
  href: https://artifacts.apis.io/figment/data-model/figment-data-model.yml
  title: ''
  type: DataModel
  url: data-model/figment-data-model.yml
- group: operate
  href: https://artifacts.apis.io/figment/rate-limits/figment-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/figment-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/figment/mcp/figment-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/figment-mcp.yml
- group: build
  href: https://artifacts.apis.io/figment/mcp/figment-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/figment-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/figment/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/figment/agentic-access/figment-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/figment-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/figment/overlays/figment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/figment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/figment/compliance/figment-compliance.yml
  title: ''
  type: Attestations
  url: compliance/figment-compliance.yml
created: '2026-08-04'
description: 'Figment is an institutional staking infrastructure provider that runs validators and staking services across 40+ proof-of-stake networks for asset managers, exchanges, custodians, wallets, banks and protocol foundations. Its developer surface is a single REST API at api.figment.io that abstracts network-specific staking mechanics behind one contract: build ready-to-sign staking, delegation, undelegation, withdrawal, exit, compound and consolidation transactions; broadcast them; and read back stakes, validators, activities, balances, rewards, reward rates, statements and portfolio data. Coverage includes Ethereum (including Pectra 0x02 compounding validators and Figment Validator Vaults), Solana, Cardano, Cosmos, Osmosis, Injective, NEAR, Polkadot, Polygon, Avalanche, Sui, Aptos, Vaulta, OpenTrade stablecoin yield vaults, and an x402 payment facilitator. Figment also publishes Elements, a React component library for embeddable staking widgets, and a documentation MCP server
  for agents.'
image: https://www.figment.io/wp-content/uploads/2024/06/Site-Preview.jpg
layout: provider
mcp_servers:
- description: Model Context Protocol endpoint served at Figment's documentation host. A GET returns "This URL can only be accessed with a MCP client." (HTTP 200, text/html); a JSON-RPC POST returns HTTP 401 with {"
  name: Figment MCP Server
  slug: figment-docs
modified: '2026-08-04'
name: Figment
nav: Providers
network: true
overview: 'Figment publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Addresses API, Aptos API, Avalanche API, and 22 more. Tagged areas include Staking, Blockchain, Digital Assets, Proof of Stake, and Validator.


  The Figment catalog on APIs.io includes 1 Spectral governance ruleset.


  Figment''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 35 more developer resources.'
random_paper: 26
rate_limits:
- limit_count: 2
  name: Figment Rate Limits
  slug: figment-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Figment API Rules
  rule_count: 47
  severity_counts:
    error: 32
    hint: 0
    info: 4
    warn: 11
  slug: figment-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.44
  coverage:
    artifact_dirs: 33
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 49.5
    developer_ergonomics: 52.9
    discoverability: 71.7
    operational_transparency: 47.6
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/figment/figment-2026-08-07T165258.png
security:
- kind: authentication
  name: Figment Authentication
  slug: figment-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Figment Domain Security
  slug: figment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Figment Vulnerability Disclosure
  slug: figment-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Figment Trust Center
  slug: figment-trust-center
  summary_line: SOC 2 Type II, ISO Certificate
skill_count: 5
skills:
- name: Exit Ethereum validators and reconcile withdrawals with Figment
  slug: figment-exit-ethereum-validators
  url: https://artifacts.apis.io/figment/skills/figment-exit-ethereum-validators.md
- name: Operate Figment Validator Vaults for omnibus ETH staking
  slug: figment-manage-vaults
  url: https://artifacts.apis.io/figment/skills/figment-manage-vaults.md
- name: Report staking rewards and reconcile statements with Figment
  slug: figment-report-rewards
  url: https://artifacts.apis.io/figment/skills/figment-report-rewards.md
- name: Provision and fund Ethereum validators with Figment
  slug: figment-stake-ethereum
  url: https://artifacts.apis.io/figment/skills/figment-stake-ethereum.md
- name: Stake, unstake and withdraw SOL with Figment
  slug: figment-stake-solana
  url: https://artifacts.apis.io/figment/skills/figment-stake-solana.md
slug: figment
tags:
- Staking
- Blockchain
- Digital Assets
- Proof of Stake
- Validator
- Institutional Finance
- Rewards Reporting
- Ethereum
- Solana
- Web3 Infrastructure
- Custody
- x402
website: https://www.figment.io/
---
