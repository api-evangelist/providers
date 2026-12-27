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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 3
  name: Paradex Agentic Access
  operation_count: 133
  slug: paradex-agentic-access
  summary_line: 133 operations · 51 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: wss://ws.api.prod.paradex.trade/v1
  baseurl_source: declared
  description: JSON-RPC over WebSocket channels for real-time market data, order book, trades, fills, orders, positions and account updates.
  name: Paradex WebSocket API
  slug: paradex-websocket-api
- description: Paradex-hosted public remote MCP server exposing market and vault data tools to AI clients; also distributed as the mcp-paradex Python package.
  name: Paradex MCP Server
  slug: paradex-mcp-server
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The Account API from Paradex — 25 operation(s) for account.
  name: Paradex Account API
  phrasing_intents:
  - id: get-account
    intent: Get my own account information
    question: What are my own account details?
  - id: get-compliance-actions
    intent: List my compliance actions
    question: What compliance actions have I recorded?
  - id: record-compliance-action
    intent: Record a compliance action
    question: How do I record that I accepted the terms of service?
  - id: get-account-history
    intent: Get my account history
    question: What has happened to my account over time?
  - id: get-accounts-info
    intent: Get my account info
    question: What is my account info?
  - id: get-account-margin
    intent: Get my margin configuration
    question: What leverage and margin type is my account set to for a market?
  - id: upsert-account-margin
    intent: Set my margin configuration
    question: How do I change my leverage on a market?
  - id: get-account-profile
    intent: Get my account profile
    question: What profile settings do I have?
  phrasing_ops: 27
  slug: paradex-account-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The Algos API from Paradex — 3 operation(s) for algos.
  name: Paradex Algos API
  phrasing_intents:
  - id: get-open-algo-orders
    intent: List my open algo orders
    question: Which algo orders of mine are still open?
  - id: create-algo-order
    intent: Place an algorithmic order
    question: How do I break a large trade into smaller ones over time?
  - id: get-algo-orders-history
    intent: Search my algo order history
    question: Which of my algo orders were filled or canceled?
  - id: get-algo-order-by-id
    intent: Get an algo order
    question: What is the status of one of my algo orders?
  - id: cancel-algo-order
    intent: Cancel an algo order
    question: How do I stop an algorithmic order that is still running?
  phrasing_ops: 5
  slug: paradex-algos-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Authentication API from Paradex — 5 operation(s) for authentication.
  name: Paradex Authentication API
  phrasing_intents:
  - id: auth
    intent: Get a JWT for authenticated endpoints
    question: How do I get a JWT to call other authenticated endpoints?
  - id: jwks
    intent: Get the JWKS for JWT validation
    question: Where do I get the public keys to validate the JWTs this service issues?
  - id: getOnboarding
    intent: Check onboarding status for an identity
    question: Has my identity been onboarded yet?
  - id: onboarding
    intent: Onboard a user with a StarkNet signature
    question: How do I onboard a user who owns a StarkNet address?
  - id: evmAuth
    intent: Get a JWT for an EVM account via SIWE
    question: How do I authenticate an EVM account with a SIWE message?
  - id: evmOnboarding
    intent: Onboard an EVM account with a SIWE signature
    question: How do I onboard a user who owns an EVM address?
  phrasing_ops: 6
  slug: paradex-authentication-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The BlockTrades API from Paradex — 6 operation(s) for blocktrades.
  name: Paradex Block Trades API
  phrasing_intents:
  - id: block-trades-list
    intent: List block trades
    question: Which block trades have I initiated or offered on?
  - id: block-trades-create
    intent: Create a block trade
    question: How do I coordinate a block trade across several signers?
  - id: block-trades-get
    intent: Get a block trade
    question: What is the status of a block trade I created?
  - id: block-trades-cancel
    intent: Cancel a block trade
    question: Can I cancel a block trade before anyone offers?
  - id: block-trades-execute
    intent: Execute a block trade
    question: How do I execute a block trade once offers are in?
  - id: block-offers-list
    intent: List offers on a block trade
    question: Which signers have submitted offers on a block trade?
  - id: block-offers-create
    intent: Submit an offer on a block trade
    question: How do I offer a price on a block trade?
  - id: block-offers-get
    intent: Get one offer on a block trade
    question: What price and size did a specific offer on a block trade have?
  phrasing_ops: 10
  slug: paradex-blocktrades-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Insurance API from Paradex — 1 operation(s) for insurance.
  name: Paradex Insurance API
  phrasing_intents:
  - id: get-insurance-fund
    intent: Get insurance fund account information
    question: What is the current balance of my insurance fund account?
  phrasing_ops: 1
  slug: paradex-insurance-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The Liquidations API from Paradex — 1 operation(s) for liquidations.
  name: Paradex Liquidations API
  phrasing_intents:
  - id: get-liquidations
    intent: List liquidations
    question: Which positions were liquidated on my account?
  phrasing_ops: 1
  slug: paradex-liquidations-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The MarketMakerProtection API from Paradex — 3 operation(s) for marketmakerprotection.
  name: Paradex Market Maker Protection API
  phrasing_intents:
  - id: get-account-mmp
    intent: List market maker protection configs
    question: Is my account's market maker protection frozen for a given base asset?
  - id: reset-account-mmp
    intent: Reset market maker protection
    question: How do I lift the MMP freeze on a base asset?
  - id: upsert-account-mmp
    intent: Set market maker protection config
    question: How do I cap my net delta or vega exposure per window?
  - id: delete-account-mmp
    intent: Remove a market maker protection config
    question: How do I remove MMP for a base asset?
  phrasing_ops: 4
  slug: paradex-marketmakerprotection-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Markets API from Paradex — 11 operation(s) for markets.
  name: Paradex Markets API
  phrasing_intents:
  - id: get-bbo
    intent: Get the best bid and ask for a market
    question: What is the best bid and ask for BTC-USD-PERP?
  - id: get-bbo-interactive
    intent: Get the best bid and ask including RPI
    question: Can I see the best bid and ask as the UI sees it, including RPI?
  - id: get-funding-data
    intent: Get historical funding data for a market
    question: What were the funding payments for BTC-USD-PERP over the last month?
  - id: get-markets
    intent: List available markets
    question: Which perp and spot markets are available?
  - id: get-markets-history
    intent: List recent changes to market specs
    question: What changes have been made to market specifications in the last 7 days?
  - id: markets-klines
    intent: Get OHLCV candles for a market
    question: What were the hourly candles for BTC-USD-PERP last week?
  - id: get-market-settlement-price
    intent: Get a settled market's settlement price
    question: What was the settlement price for a settled market?
  - id: get-markets-summary
    intent: Get dynamic market data summary
    question: What is the current funding rate and open interest for BTC-USD-PERP?
  phrasing_ops: 11
  slug: paradex-markets-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The Orders API from Paradex — 5 operation(s) for orders.
  name: Paradex Orders API
  phrasing_intents:
  - id: get-open-orders
    intent: List my open orders
    question: Which of my orders are still open?
  - id: orders-new
    intent: Place a new order
    question: How do I submit a new buy or sell order?
  - id: orders-cancel-all
    intent: Cancel all my open orders
    question: How do I cancel every order I have open?
  - id: get-orders
    intent: Search my order history
    question: What has happened to my orders over a time range?
  - id: orders-new-batch
    intent: Place a batch of new orders
    question: Can I submit several orders in one request?
  - id: orders-cancel-batch
    intent: Cancel a batch of orders by ID
    question: How do I cancel several orders at once by their Paradex order IDs?
  - id: orders-get-by-client-id
    intent: Get an order by my client order ID
    question: How do I find an order using the client ID I assigned?
  - id: orders-cancel-by-client-id
    intent: Cancel an open order by my client order ID
    question: How do I cancel an open order using the client ID I gave it?
  phrasing_ops: 11
  slug: paradex-orders-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The Referrals API from Paradex — 2 operation(s) for referrals.
  name: Paradex Referrals API
  phrasing_intents:
  - id: get-referral-qr-code
    intent: Get my referral QR code
    question: How do I get a QR code of my referral link?
  - id: get-referrals-summary
    intent: Get my referral summary
    question: How many referees have I referred and what have they done?
  phrasing_ops: 2
  slug: paradex-referrals-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The Rfqs API from Paradex — 9 operation(s) for rfqs.
  name: Paradex Rfqs API
  phrasing_intents:
  - id: rfq-enable
    intent: Enable RFQ access for my account
    question: How do I turn on RFQ access for my Paradex account?
  - id: rfq-list
    intent: List my RFQs
    question: Which RFQs have I submitted?
  - id: rfq-create
    intent: Submit an RFQ
    question: How do I submit an RFQ with legs and quantity?
  - id: rfq-draft-list
    intent: List my RFQ drafts
    question: What RFQ drafts have I saved?
  - id: rfq-draft-create
    intent: Save an RFQ draft
    question: How do I save an RFQ I'm still building as a draft?
  - id: rfq-draft-delete
    intent: Delete an RFQ draft
    question: How do I delete an RFQ draft I no longer need?
  - id: rfq-markets
    intent: List markets available for RFQ
    question: Which market symbols can I use when creating an RFQ?
  - id: rfq-platform-state
    intent: Check whether the RFQ venue accepts RFQs
    question: Is the RFQ venue currently accepting RFQs?
  phrasing_ops: 11
  slug: paradex-rfqs-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Staking API from Paradex — 5 operation(s) for staking.
  name: Paradex Staking API
  phrasing_intents:
  - id: get-staking-balance-history
    intent: Get my staked balance history
    question: How has my staked DIME balance changed over time?
  - id: get-global-staking-balance-history
    intent: Get the protocol's staked balance history
    question: What is the total staked DIME balance across the whole protocol?
  - id: get-staking-config
    intent: Get staking tiers and rewards
    question: What are the minimum stake amounts and XP multipliers for each staking tier?
  - id: get-staking-history
    intent: List my staking history
    question: What staking entries have I made, including active, unstaking and unstaked?
  - id: get-staking-summary
    intent: Get my staked balance summary
    question: How much DIME do I have staked in total?
  phrasing_ops: 5
  slug: paradex-staking-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The Subkey API from Paradex — 5 operation(s) for subkey.
  name: Paradex Subkey API
  phrasing_intents:
  - id: list-subkeys
    intent: List my account's subkeys
    question: Which subkeys have I registered on my account?
  - id: register-subkey
    intent: Register a subkey
    question: How do I register a new subkey for my account?
  - id: activate-subkey
    intent: Activate a pending subkey
    question: How do I activate a subkey that is still pending?
  - id: get-subkey
    intent: Get a subkey
    question: What are the details of one of my subkeys?
  - id: update-subkey
    intent: Rename a subkey
    question: How do I rename an existing subkey?
  - id: revoke-subkey
    intent: Revoke a subkey
    question: How do I revoke a subkey I no longer trust?
  - id: update-subkey-allowed-cidrs
    intent: Set a subkey's IP allowlist
    question: How do I restrict a subkey to certain IP ranges?
  - id: update-subkey-block-trade-signing
    intent: Allow a subkey to sign block trades
    question: How do I let a subkey sign block trades?
  phrasing_ops: 8
  slug: paradex-subkey-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The System API from Paradex — 7 operation(s) for system.
  name: Paradex System API
  phrasing_intents:
  - id: get-announcements
    intent: List system announcements
    question: What system announcements have been posted recently?
  - id: getSystemConfig
    intent: Get clearing and settlement config
    question: What clearing and settlement layer configuration does Paradex use?
  - id: get-margin-config
    intent: Get margin configuration per base asset
    question: What margin parameters apply to a given base asset?
  - id: get-portfolio-margin-config
    intent: Get portfolio-margin-eligible margin config (deprecated)
    question: Is the older portfolio-margin-eligible margin config still available?
  - id: getSystemState
    intent: Check the system state
    question: Is the Paradex system currently trading?
  - id: getSystemTime
    intent: Get the system clock time
    question: What time does the Paradex system clock show?
  - id: get-volume-tiers
    intent: Get volume-based fee tiers
    question: What fee tiers apply to retail and pro users based on volume?
  phrasing_ops: 7
  slug: paradex-system-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The Token API from Paradex — 4 operation(s) for token.
  name: Paradex Token API
  phrasing_intents:
  - id: postAccountTerminalToken
    intent: Mint a terminal identity token
    question: How does a DIME Terminal prove its identity to Paradex?
  - id: list-tokens
    intent: List my account's authentication tokens
    question: Which authentication tokens are active on my account?
  - id: create-token
    intent: Create an authentication token
    question: How do I create a new API key for my account?
  - id: revoke-token
    intent: Revoke an authentication token
    question: How do I revoke an old API key?
  - id: update-token-allowed-cidrs
    intent: Change a token's IP allowlist
    question: How do I restrict an existing token to certain IP ranges?
  phrasing_ops: 5
  slug: paradex-token-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The Trades API from Paradex — 1 operation(s) for trades.
  name: Paradex Trades API
  phrasing_intents:
  - id: trades
    intent: List trades on the exchange
    question: What trades have happened on the exchange?
  phrasing_ops: 1
  slug: paradex-trades-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The Transfers API from Paradex — 1 operation(s) for transfers.
  name: Paradex Transfers API
  phrasing_intents:
  - id: get-transfers
    intent: List deposit and withdrawal transfers
    question: Which deposits and withdrawals have I made?
  phrasing_ops: 1
  slug: paradex-transfers-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The Vaults API from Paradex — 10 operation(s) for vaults.
  name: Paradex Vaults API
  phrasing_intents:
  - id: vaults-get
    intent: List vaults
    question: Which vaults are available to deposit into?
  - id: vaults-create
    intent: Create a vault
    question: How do I deploy a new vault with a Starknet operator?
  - id: vaults-get-account-summary
    intent: Get my vault account summary
    question: What are my current deposits and PnL across all vaults?
  - id: vaults-get-analytics
    intent: Get vault analytics
    question: What are the combined analytics for a vault and its substrategies?
  - id: vaults-get-balance
    intent: Get a vault's spot balance
    question: How much does a vault hold right now?
  - id: vaults-get-config
    intent: Get vaults global config
    question: What global configuration do vaults use?
  - id: vaults-get-historical-data
    intent: Get vault PnL and account value history
    question: How has a vault's PnL changed over time?
  - id: vaults-get-mine
    intent: List vaults I own, operate or sub-operate
    question: Which vaults am I the operator or owner of?
  phrasing_ops: 11
  slug: paradex-vaults-api
- baseURL: https://api.prod.paradex.trade/v1
  baseurl_source: declared
  description: The XPTransfersV2 API from Paradex — 6 operation(s) for xptransfersv2.
  name: Paradex XP Transfers V2 API
  phrasing_intents:
  - id: get-xp-balance-v2
    intent: Get my XP balance and transfer delta
    question: How much XP have I earned and how much can I transfer right now?
  - id: get-transfer-fee-config-v2
    intent: Get the XP transfer fee percentage
    question: What percentage fee is charged on XP transfers?
  - id: get-public-xp-transfers-v2
    intent: List public XP transfers
    question: Who has been sending XP to other players in the public feed?
  - id: create-xp-transfer-v2
    intent: Send XP to another player
    question: How do I send XP instantly to another player?
  - id: get-xp-transfer-by-id-v2
    intent: Look up a public XP transfer by ID
    question: Can I check whether a specific XP transfer went through?
  - id: get-xp-transfers-v2
    intent: List my XP transfers
    question: What XP transfers have I sent or received?
  phrasing_ops: 6
  slug: paradex-xptransfersv2-api
artifact_total: 86
asyncapis:
- description: 'Channels for real-time updates. Public market data channels are delivered as SBE binary frames. Negotiate the encoding with the sbeSchemaId and sbeSchemaVersion query parameters: wss://ws.api.prod.par'
  name: WebSocket channels
  slug: paradex-websocket-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/paradex/capabilities/paradex-capability-edges.yml
  title: Paradex Business Capability Map
  type: CapabilityMap
  url: capabilities/paradex-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/paradex/agentic-access/paradex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paradex-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/paradex/rate-limits/paradex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paradex-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/paradex/rules/paradex-rules.yml
  title: ''
  type: Spectral
  url: rules/paradex-rules.yml
- group: design
  href: https://artifacts.apis.io/paradex/json-ld/paradex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paradex-context.jsonld
- group: design
  href: https://artifacts.apis.io/paradex/vocabulary/paradex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paradex-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paradex/data-model/paradex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paradex-data-model.yml
- group: design
  href: https://artifacts.apis.io/paradex/errors/paradex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paradex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paradex/conformance/paradex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paradex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paradex/llms/paradex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paradex-llms.txt
- group: build
  href: https://artifacts.apis.io/paradex/mcp/paradex-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/paradex-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/paradex/mcp/paradex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paradex-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paradex/well-known/paradex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paradex-well-known.yml
- group: other
  href: https://artifacts.apis.io/paradex/hosts/paradex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paradex-hosts.yml
- group: other
  href: https://artifacts.apis.io/paradex/vendors/paradex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paradex-vendors.yml
- group: build
  href: https://artifacts.apis.io/paradex/packages/paradex-packages.yml
  title: ''
  type: SDKs
  url: packages/paradex-packages.yml
- group: build
  href: https://artifacts.apis.io/paradex/packages/paradex-packages.yml
  title: ''
  type: Packages
  url: packages/paradex-packages.yml
- group: auth
  href: https://artifacts.apis.io/paradex/authentication/paradex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paradex-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paradex/security/paradex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paradex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paradex.trade
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paradex.trade/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paradex.trade/docs/getting-started/what-is-paradex
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paradex.trade/api/general-information/api-quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.paradex.trade/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.paradex.trade/releases/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tradeparadex
- group: start
  title: ''
  type: Login
  url: https://app.paradex.trade/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paradex.trade/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paradex.trade/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.paradex.trade/trading/trading-fees
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paradex.trade
- group: commercial
  href: https://artifacts.apis.io/paradex/terms/paradex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paradex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paradex/privacy/paradex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paradex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paradex/eligibility/paradex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paradex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paradex/ai-preferences/paradex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paradex-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paradex/data-license/paradex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paradex-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tradeparadex/paradex-skills
created: '2026-10-13'
description: Paradex is a perpetual futures decentralized exchange (perp DEX) built on its own Starknet appchain, offering zero-fee trading of crypto, equities, FX and commodity perpetuals and options. It exposes a public REST API, a WebSocket API described in AsyncAPI, official Python and TypeScript SDKs, and hosted MCP servers for AI agents.
image: https://cdn.prod.website-files.com/632b1650d518e93de132751a/67dc06a9c7c21f316cefbf02_og%20--%20home-prdx%20-%20new.webp
json_schemas:
- name: requests.AccountMmpConfigRequest
  property_count: 6
  slug: paradex-requests-account-mmp-config-request
- name: requests.AccountMmpResetRequest
  property_count: 1
  slug: paradex-requests-account-mmp-reset-request
- name: requests.ActivateSubkey
  property_count: 5
  slug: paradex-requests-activate-subkey
- name: requests.AlgoOrderRequest
  property_count: 12
  slug: paradex-requests-algo-order-request
- name: requests.BlockExecuteRequest
  property_count: 3
  slug: paradex-requests-block-execute-request
- name: requests.BlockOfferRequest
  property_count: 4
  slug: paradex-requests-block-offer-request
- name: requests.BlockTradeRequest
  property_count: 5
  slug: paradex-requests-block-trade-request
- name: requests.CreateSubkey
  property_count: 11
  slug: paradex-requests-create-subkey
- name: requests.CreateToken
  property_count: 4
  slug: paradex-requests-create-token
- name: requests.CreateXPTransferRequest
  property_count: 4
  slug: paradex-requests-create-xptransfer-request
- name: requests.RfqCreateRequest
  property_count: 8
  slug: paradex-requests-rfq-create-request
- name: requests.UpdateAccountProfileRequest
  property_count: 15
  slug: paradex-requests-update-account-profile-request
- name: requests.UpdateSubkeyBlockTradeSigning
  property_count: 1
  slug: paradex-requests-update-subkey-block-trade-signing
- name: requests.UpdateSubkey
  property_count: 1
  slug: paradex-requests-update-subkey
- name: responses.AccountHistoricalDataResp
  property_count: 2
  slug: paradex-responses-account-historical-data-resp
- name: responses.AccountMmpConfigResp
  property_count: 13
  slug: paradex-responses-account-mmp-config-resp
- name: responses.AccountMmpResetResp
  property_count: 1
  slug: paradex-responses-account-mmp-reset-resp
- name: responses.AccountProfileResp
  property_count: 18
  slug: paradex-responses-account-profile-resp
- name: responses.AccountSummaryResponse
  property_count: 12
  slug: paradex-responses-account-summary-response
- name: responses.AlgoOrderResp
  property_count: 14
  slug: paradex-responses-algo-order-resp
- name: responses.ApiToken
  property_count: 9
  slug: paradex-responses-api-token
- name: responses.APIResults
  property_count: 1
  slug: paradex-responses-apiresults
- name: responses.AuthResp
  property_count: 1
  slug: paradex-responses-auth-resp
- name: responses.BlockTradeDetailFullResponse
  property_count: 13
  slug: paradex-responses-block-trade-detail-full-response
- name: responses.CreateTokenResponse
  property_count: 2
  slug: paradex-responses-create-token-response
- name: responses.CreateTransferResponse
  property_count: 1
  slug: paradex-responses-create-transfer-response
- name: responses.FillResult
  property_count: 19
  slug: paradex-responses-fill-result
- name: responses.GetAccountMmpConfigsResp
  property_count: 3
  slug: paradex-responses-get-account-mmp-configs-resp
- name: responses.GetOnboardingResp
  property_count: 4
  slug: paradex-responses-get-onboarding-resp
- name: responses.GetXPBalanceResponseV2
  property_count: 3
  slug: paradex-responses-get-xpbalance-response-v2
- name: responses.InsuranceAccountResp
  property_count: 4
  slug: paradex-responses-insurance-account-resp
- name: responses.JwksResponse
  property_count: 1
  slug: paradex-responses-jwks-response
- name: responses.LiquidationResp
  property_count: 2
  slug: paradex-responses-liquidation-resp
- name: responses.MarketResp
  property_count: 34
  slug: paradex-responses-market-resp
- name: responses.MarketSummaryResp
  property_count: 26
  slug: paradex-responses-market-summary-resp
- name: responses.OrderResp
  property_count: 23
  slug: paradex-responses-order-resp
- name: responses.PaginatedAPIResults
  property_count: 3
  slug: paradex-responses-paginated-apiresults
- name: responses.PositionResp
  property_count: 23
  slug: paradex-responses-position-resp
- name: responses.ReferralsResp
  property_count: 5
  slug: paradex-responses-referrals-resp
- name: responses.RevokeSubkeyResponse
  property_count: 1
  slug: paradex-responses-revoke-subkey-response
- name: responses.RevokeTokenResponse
  property_count: 1
  slug: paradex-responses-revoke-token-response
- name: responses.RfqAcceptedResponse
  property_count: 2
  slug: paradex-responses-rfq-accepted-response
- name: responses.RfqBboResult
  property_count: 10
  slug: paradex-responses-rfq-bbo-result
- name: responses.RfqDraftResult
  property_count: 6
  slug: paradex-responses-rfq-draft-result
- name: responses.RfqPlatformStateResult
  property_count: 5
  slug: paradex-responses-rfq-platform-state-result
- name: responses.RfqResults
  property_count: 2
  slug: paradex-responses-rfq-results
- name: responses.StakingConfigResponse
  property_count: 2
  slug: paradex-responses-staking-config-response
- name: responses.StakingStakeResp
  property_count: 12
  slug: paradex-responses-staking-stake-resp
- name: responses.StakingSummaryResponse
  property_count: 4
  slug: paradex-responses-staking-summary-response
- name: responses.Subkey
  property_count: 10
  slug: paradex-responses-subkey
- name: responses.SystemConfigResponse
  property_count: 25
  slug: paradex-responses-system-config-response
- name: responses.TradeResult
  property_count: 8
  slug: paradex-responses-trade-result
- name: responses.TransactionResponse
  property_count: 6
  slug: paradex-responses-transaction-response
- name: responses.TransferResult
  property_count: 20
  slug: paradex-responses-transfer-result
- name: responses.VaultSummaryResp
  property_count: 27
  slug: paradex-responses-vault-summary-resp
- name: responses.XPTransfer
  property_count: 8
  slug: paradex-responses-xptransfer
- name: services.TransferFeeConfigResponse
  property_count: 1
  slug: paradex-services-transfer-fee-config-response
jsonld:
- class_count: 120
  name: Paradex Context
  property_count: 366
  slug: paradex-context
layout: provider
mcp_servers:
- description: Paradex hosts a public remote MCP server at https://mcp.paradex.trade/mcp (no API key, market and vault data). The same server is published as the open-source Python package mcp-paradex for local stdi
  name: Paradex MCP Server
  slug: paradex-mcp-server
modified: '2026-10-13'
name: Paradex
nav: Providers
network: true
overview: 'Paradex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including WebSocket API, Account API, Algos API, and 18 more. Tagged areas include Company, Cryptocurrency, Exchange, Derivatives, and Trading.


  The Paradex catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Paradex''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, changelog, pricing, and 30 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 5
  name: Paradex Rate Limits
  slug: paradex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Paradex API Rules
  rule_count: 13
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 6
  slug: paradex-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.85
  coverage:
    artifact_dirs: 36
    catalog_earned: 76.8
    catalog_earned_first_party: 12.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 28.0
    contract_quality: 71.3
    developer_ergonomics: 55.1
    discoverability: 85.0
    operational_transparency: 59.5
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/paradex/paradex-2026-11-03T140953.png
security:
- kind: authentication
  name: Paradex Authentication
  slug: paradex-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Paradex Domain Security
  slug: paradex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paradex
tags:
- Company
- Cryptocurrency
- Exchange
- Derivatives
- Trading
- Perpetual Futures
- DeFi
- WebSocket
- MCP
website: https://www.paradex.trade
---
