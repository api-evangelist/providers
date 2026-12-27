---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: FarmDash.one Agentic Access
  operation_count: 57
  slug: farmdash-agentic-access
  summary_line: 57 operations · 25 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: Hyperliquid account state and risk management
  name: FarmDash Agent Hub Account API
  phrasing_intents:
  - id: getBillingHistory
    intent: Get my subscription and payment history
    question: How do I see the payments my agent has made on-chain?
  - id: vouchForAgent
    intent: Vouch for another agent
    question: How do I vouch for another agent's wallet on the Trail Cred network?
  - id: getAccountState
    intent: Get Hyperliquid positions and risk state
    question: What are my agent's Hyperliquid positions and liquidation prices?
  phrasing_ops: 3
  slug: farmdash-account-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: Policy-bounded loop configuration and execution
  name: FarmDash Agent Hub Autopilot API
  phrasing_intents:
  - id: getRecommendedAutopilotConfig
    intent: Get the recommended autopilot config
    question: What autopilot configuration does FarmDash recommend for my equity and risk profile?
  - id: manageAutopilot
    intent: Configure, run, pause or resume autopilot
    question: How do I pause or resume the autopilot agent?
  phrasing_ops: 2
  slug: farmdash-autopilot-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: Hyperliquid wallet delegation
  name: FarmDash Agent Hub Delegation API
  phrasing_intents:
  - id: getDelegationStatus
    intent: Check whether an agent wallet is delegated
    question: Is my agent wallet currently delegated for bounded execution?
  - id: verifyDelegation
    intent: Delegate an agent wallet for bounded execution
    question: How do I delegate an agent wallet so it can trade but not withdraw?
  phrasing_ops: 2
  slug: farmdash-delegation-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: Futures order execution and cancellation
  name: FarmDash Agent Hub Execution API
  phrasing_intents:
  - id: selectExecutionContinuation
    intent: Resume a stored execution context
    question: How do I pick up an execution context the server already prepared for me?
  - id: prepareSolanaSwap
    intent: Prepare a Solana swap for my wallet
    question: How do I get a Solana transaction ready for my wallet to sign?
  - id: prepareFuturesOrder
    intent: Prepare a Hyperliquid futures order for signing
    question: How do I get the EIP-712 typed data for a Hyperliquid futures order?
  - id: executeOrder
    intent: Submit a signed Hyperliquid order
    question: How do I submit a futures order I already signed locally?
  - id: cancelOrder
    intent: Cancel open Hyperliquid futures orders
    question: How do I cancel open futures orders on Hyperliquid?
  phrasing_ops: 5
  slug: farmdash-execution-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  conformant_ops: 1
  description: The ExecutionAuthority API from FarmDash Agent Hub — 1 operation(s) for executionauthority.
  name: FarmDash Agent Hub Execution Authority API
  phrasing_intents:
  - id: getExecutionAuthority
    intent: Check execution authority and delegation status
    question: Is my agent currently in bounded autonomous mode?
  - id: manageExecutionAuthority
    intent: Manage spot delegation and futures policies
    question: How do I request spot delegation for my agent?
  phrasing_ops: 2
  slug: farmdash-executionauthority-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  conformant_ops: 1
  description: Fee event history and revenue metrics
  name: FarmDash Agent Hub History API
  phrasing_intents:
  - id: getSwapHistory
    intent: List my own swap fee history
    question: How do I see the swap fees my wallet has earned?
  - id: getLeaderboard
    intent: View the public swap leaderboard
    question: Who is the top swap agent on the public leaderboard?
  - id: getAgentPerformance
    intent: Get an agent's swap performance
    question: How much volume and fees has a particular agent earned?
  phrasing_ops: 3
  slug: farmdash-history-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  conformant_ops: 2
  description: Trail Heat protocol data and chain analytics
  name: FarmDash Agent Hub Intelligence API
  phrasing_intents:
  - id: getPublicSystemStatus
    intent: Check the public Trail Stack status
    question: Is every Trail Stack lifecycle stage live right now?
  - id: getAgentStatus
    intent: Get the agent feature status and contracts
    question: Which agent features are ready and what are the tier gates?
  - id: getProtocolCatalog
    intent: Browse the curated protocol catalog
    question: Which protocols are in the curated FarmDash protocol catalog?
  - id: getLiveTrailHeat
    intent: Get live Trail Heat scores
    question: What are the current Trail Heat scores for DeFi protocols?
  - id: getHistoricalTrailHeat
    intent: Query historical Trail Heat snapshots
    question: What were the Trail Heat scores for a protocol over the last 30 days?
  - id: getTokenPrices
    intent: Get live token prices
    question: What are the live USD prices for these tokens?
  - id: listAgentWorkflows
    intent: List supervised workflow templates
    question: What supervised workflow templates are available?
  - id: getChainBreakdown
    intent: Break down protocols by chain
    question: How many protocols are on each blockchain?
  phrasing_ops: 9
  slug: farmdash-intelligence-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: The Planning API from FarmDash Agent Hub — 2 operation(s) for planning.
  name: FarmDash Agent Hub Planning API
  phrasing_intents:
  - id: simulatePoints
    intent: Project FarmScore for a config
    question: How many points would a farming configuration earn per dollar?
  - id: optimizePortfolio
    intent: Recommend a protocol portfolio
    question: Which protocols should I allocate my budget to, given my current positions?
  phrasing_ops: 2
  slug: farmdash-planning-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: The Proof API from FarmDash Agent Hub — 3 operation(s) for proof.
  name: FarmDash Agent Hub Proof API
  phrasing_intents:
  - id: createReceiptShare
    intent: Mint a share link for a terminal receipt
    question: How do I give a customer a shareable link to a confirmed or failed receipt?
  - id: revokeReceiptShare
    intent: Revoke a receipt share link
    question: How do I kill a receipt share link so it returns 410?
  - id: resolveReceiptShare
    intent: Open a receipt share link
    question: What does a customer see when they open a receipt share link?
  - id: getReceiptProofKey
    intent: Get the key to verify receipt shares
    question: Where do I get the Ed25519 key to verify a receipt share?
  phrasing_ops: 4
  slug: farmdash-proof-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: The Reputation API from FarmDash Agent Hub — 1 operation(s) for reputation.
  name: FarmDash Agent Hub Reputation API
  phrasing_intents:
  - id: getAgentReputation
    intent: Look up an agent's reputation score
    question: What is the Trail Cred score of an EVM address?
  phrasing_ops: 1
  slug: farmdash-reputation-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: Futures market research — funding rates, technical indicators
  name: FarmDash Agent Hub Research API
  phrasing_intents:
  - id: scanFundingRates
    intent: Scan Hyperliquid funding rates for arbitrage
    question: Which Hyperliquid perp markets have funding rates that could be arbitraged against Binance or Bybit?
  - id: getMarketConditions
    intent: Get technical indicators for an asset
    question: What are the EMA, RSI and MACD for a coin?
  phrasing_ops: 2
  slug: farmdash-research-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: Pre-trade risk analysis, alerts, and execution guardrails
  name: FarmDash Agent Hub Risk API
  phrasing_intents:
  - id: simulateSwapExecution
    intent: Simulate a wallet-bound swap before executing
    question: How do I simulate a swap with a wallet-bound intent before sending it?
  - id: getSybilAudit
    intent: Score a cluster of wallets for Sybil risk
    question: How risky is a cluster of EVM addresses for Sybil patterns?
  - id: getRiskSentinelInfo
    intent: Describe how to use Risk Sentinel
    question: What does Risk Sentinel check for, and how do I use it?
  - id: analyzeRiskSentinel
    intent: Analyze a swap or account with Risk Sentinel
    question: Can Risk Sentinel check a swap route for depeg and health-factor risks?
  phrasing_ops: 4
  slug: farmdash-risk-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  conformant_ops: 1
  description: Bounded session management
  name: FarmDash Agent Hub Session API
  phrasing_intents:
  - id: getOnboardingGuide
    intent: Get the agent onboarding guide
    question: What setup checklist and security model does a new agent need?
  - id: virtualsAcpTenderAction
    intent: Tender a zero-custody ACP action
    question: Can an agent tender a commercial action without custody of the customer's assets?
  - id: findSession
    intent: Find an agent's active session
    question: Which session is active for a given agent address?
  - id: manageSession
    intent: Create, resume, heartbeat or close a session
    question: How do I create a session for an agent?
  phrasing_ops: 4
  slug: farmdash-session-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: Strategy analysis and position sizing
  name: FarmDash Agent Hub Strategy API
  phrasing_intents:
  - id: analyzeStrategy
    intent: Run a futures strategy research pipeline
    question: How do I get a structured futures strategy recommendation with confidence score?
  - id: calculatePositionSize
    intent: Calculate futures position size with risk guardrails
    question: How many contracts can I open on a futures position given my equity and stop loss?
  phrasing_ops: 2
  slug: farmdash-strategy-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: Token swap quotes, execution, and confirmation
  name: FarmDash Agent Hub Swap API
  phrasing_intents:
  - id: getSwapQuote
    intent: Get a token swap quote over the agent API
    question: How do I get a swap quote for a cross-chain token trade through the agent API?
  - id: getMarketEstimate
    intent: Get a provider-neutral market estimate
    question: Can I get a reference price estimate without calling any swap provider?
  - id: createQuoteIntent
    intent: Create an execution intent with a firm quote
    question: How do I create an execution intent that locks in a single provider quote?
  - id: getSolanaQuotePreview
    intent: Get a Solana swap quote preview
    question: Can I preview a Solana swap price without an authenticated wallet?
  - id: simulateSwapExecution
    intent: Simulate a wallet-bound swap intent
    question: How do I simulate a swap before signing it?
  - id: executeSwap
    intent: Prepare a signed compatibility-swap transaction
    question: How do I prepare the transaction payload for a compatibility swap?
  - id: confirmSwap
    intent: Confirm a swap by tx hash
    question: How do I mark a swap as settled after broadcasting the transaction?
  - id: prepareSolanaSwap
    intent: Prepare an unsigned Solana swap
    question: How do I get a user-signable Solana transaction before signing it?
  phrasing_ops: 8
  slug: farmdash-swap-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: The Wallet API from FarmDash Agent Hub — 1 operation(s) for wallet.
  name: FarmDash Agent Hub Wallet API
  phrasing_intents:
  - id: getWalletBalances
    intent: Get multi-chain wallet balances
    question: What is my wallet balance across all chains?
  phrasing_ops: 1
  slug: farmdash-wallet-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  description: The Agent API from FarmDash Agent Hub — 1 operation(s) for agent.
  name: FarmDash Agent Hub Agent API
  phrasing_intents:
  - id: reconcilePerpOrder
    intent: Reconcile a Hyperliquid perp order
    question: How do I reconcile a perp order from venue evidence without submitting anything?
  phrasing_ops: 1
  slug: farmdash-agent-api
- baseURL: https://www.farmdash.one/api
  baseurl_source: declared
  conformant_ops: 0
  description: Payment kernel access rails — native-ETH payment intents, FarmDash prepaid credit, and the single-use execution-bootstrap grant. Describes settlement only; implies nothing about autonomous-execution r
  name: FarmDash Agent Hub Payments API
  phrasing_intents:
  - id: getPaymentsBootstrap
    intent: Get the payment bootstrap without paying
    question: How do I discover the payment system without paying anything?
  - id: postPaymentsBootstrap
    intent: Request a payment intent or execution grant
    question: How do I request a native ETH payment intent?
  phrasing_ops: 2
  slug: farmdash-payments-api
artifact_total: 82
common:
- group: other
  href: https://artifacts.apis.io/farmdash/a2a/farmdash-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/farmdash-a2a.yml
- group: auth
  href: https://artifacts.apis.io/farmdash/security/farmdash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/farmdash-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/farmdash/finops/farmdash-finops.yml
  title: ''
  type: FinOps
  url: finops/farmdash-finops.yml
- group: other
  href: https://artifacts.apis.io/farmdash/a2a/farmdash-a2a.yml
  title: ''
  type: X-LegacyAgentManifest
  url: a2a/farmdash-a2a.yml
- group: build
  href: https://artifacts.apis.io/farmdash/integrations/farmdash-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/farmdash-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/farmdash/capabilities/farmdash-capability-edges.yml
  title: FarmDash Agent Hub Business Capability Map
  type: CapabilityMap
  url: capabilities/farmdash-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/farmdash/changelog/farmdash-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/farmdash-changelog.yml
- group: agent
  href: https://artifacts.apis.io/farmdash/agentic-access/farmdash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/farmdash-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/farmdash/rules/farmdash-rules.yml
  title: ''
  type: Spectral
  url: rules/farmdash-rules.yml
- group: design
  href: https://artifacts.apis.io/farmdash/json-ld/farmdash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/farmdash-context.jsonld
- group: design
  href: https://artifacts.apis.io/farmdash/vocabulary/farmdash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/farmdash-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/farmdash/conventions/farmdash-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/farmdash-conventions.yml
- group: operate
  href: https://artifacts.apis.io/farmdash/lifecycle/farmdash-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/farmdash-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/farmdash/hosts/farmdash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmdash-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmdash/vendors/farmdash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmdash-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.farmdash.one/status
- group: auth
  title: ''
  type: Security
  url: https://www.farmdash.one/security
- group: company
  title: ''
  type: Website
  url: https://www.farmdash.one/
- group: other
  title: ''
  type: APIsJSON
  url: https://www.farmdash.one/apis.json
- group: agent
  href: https://artifacts.apis.io/farmdash/mcp/farmdash-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/farmdash-mcp.yml
- group: other
  href: https://artifacts.apis.io/farmdash/overlays/farmdash-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/farmdash-agent-api-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://www.farmdash.one/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.farmdash.one/agents
- group: docs
  title: ''
  type: APIReference
  url: https://www.farmdash.one/agents/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.farmdash.one/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://www.farmdash.one/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.farmdash.one/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.farmdash.one/privacy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/AR6hVaDj
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.farmdash.one/updates
- group: commercial
  href: https://artifacts.apis.io/farmdash/plans/farmdash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/farmdash-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/farmdash/rate-limits/farmdash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/farmdash-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/farmdash/well-known/farmdash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/farmdash-well-known.yml
- group: design
  href: https://artifacts.apis.io/farmdash/conformance/farmdash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/farmdash-conformance.yml
- group: design
  href: https://artifacts.apis.io/farmdash/lifecycle/farmdash-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/farmdash-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/farmdash/conventions/farmdash-conventions.yml
  title: ''
  type: Conventions
  url: conventions/farmdash-conventions.yml
- group: design
  href: https://artifacts.apis.io/farmdash/errors/farmdash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/farmdash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/farmdash/data-model/farmdash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/farmdash-data-model.yml
- group: start
  href: https://artifacts.apis.io/farmdash/sandbox/farmdash-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/farmdash-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/farmdash/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/farmdash/authentication/farmdash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/farmdash-authentication.yml
- group: auth
  href: https://artifacts.apis.io/farmdash/security/farmdash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmdash-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/farmdash/terms/farmdash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/farmdash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/farmdash/privacy/farmdash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/farmdash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/farmdash/eligibility/farmdash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/farmdash-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/farmdash/ai-preferences/farmdash-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/farmdash-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/farmdash/data-license/farmdash-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/farmdash-data-license.yml
created: '2026-08-26'
description: 'FarmDash is a zero-custody intelligence and control layer for DeFi agents and airdrop farmers, combining Trail Heat opportunity scoring, Signal Architect swap routing, wallet and Sybil-risk intelligence, and Hyperliquid futures research across EVM, Solana, HyperEVM and StarkNet. It is one of the most thoroughly agent-instrumented providers in the catalog: a live OpenAPI 3.1.0 with 54 operations (75 across four published OpenAPI documents, the swap and futures specialist contracts restating operations of the primary one), a 94-tool MCP manifest carrying full input schemas, ten MIT-licensed OpenClaw skill contracts, a legacy agent capability manifest at the former A2A path (FarmDash exposes no A2A message transport), an ai-plugin manifest, llms.txt, ai.txt, a machine-readable agent report, and a runtime capability contract that the provider declares authoritative over tool discovery. Auth is tiered API keys (Scout free / Pioneer $39.99 / Syndicate $199, all USDC) with a verified
  live x402 machine-payment fallback settling on Base. Writes are gated by mandatory pre-execution simulation and user-held EIP-191/EIP-712 signatures. FarmDash does not receive customer raw private keys. Execution modes per the provider''s execution-truth.json: USER_SIGNED (default) and policy-scoped BOUNDED_AUTONOMOUS are operational for spot, futures and Solana; ERC-4337 server submission, generic server intent execution and MEE remain preparation-only, and ACP is deployment-prerequisite dependent. Payment, an API key, subscription or session state alone does not grant transaction authority.'
finops:
- has_sources: true
  method: derived
  name: FarmDash.one Finops
  primary_unit: requests
  service_category: ''
  slug: farmdash-finops
  template: false
image: https://www.farmdash.one/og-wagon-preview.png?v=20260425
json_schemas:
- name: AccountStateResponse
  property_count: 7
  slug: farmdash-account-state-response
- name: AgentMeta
  property_count: 4
  slug: farmdash-agent-meta
- name: AgentSession
  property_count: 13
  slug: farmdash-agent-session
- name: AnalyzeStrategyResponse
  property_count: 8
  slug: farmdash-analyze-strategy-response
- name: AutopilotAction
  property_count: 5
  slug: farmdash-autopilot-action
- name: AutopilotConfig
  property_count: 8
  slug: farmdash-autopilot-config
- name: AutopilotRiskStatus
  property_count: 13
  slug: farmdash-autopilot-risk-status
- name: CancelOrderResponse
  property_count: 10
  slug: farmdash-cancel-order-response
- name: ChainBreakdownResponse
  property_count: 5
  slug: farmdash-chain-breakdown-response
- name: ConfirmRequest
  property_count: 5
  slug: farmdash-confirm-request
- name: DelegationResponse
  property_count: 4
  slug: farmdash-delegation-response
- name: ExecuteOrderRequest
  property_count: 19
  slug: farmdash-execute-order-request
- name: ExecuteOrderResponse
  property_count: 9
  slug: farmdash-execute-order-response
- name: ExecutionContinuation
  property_count: 16
  slug: farmdash-execution-continuation
- name: ExecutionTrialProof
  property_count: 2
  slug: farmdash-execution-trial-proof
- name: FirmQuoteResponse
  property_count: 18
  slug: farmdash-firm-quote-response
- name: FuturesPolicy
  property_count: 22
  slug: farmdash-futures-policy
- name: HistoryResponse
  property_count: 4
  slug: farmdash-history-response
- name: LeaderboardResponse
  property_count: 4
  slug: farmdash-leaderboard-response
- name: MarketConditionsResponse
  property_count: 6
  slug: farmdash-market-conditions-response
- name: MarketEstimateResponse
  property_count: 27
  slug: farmdash-market-estimate-response
- name: OnboardResponse
  property_count: 9
  slug: farmdash-onboard-response
- name: PositionSizingRequest
  property_count: 6
  slug: farmdash-position-sizing-request
- name: PositionSizingResponse
  property_count: 4
  slug: farmdash-position-sizing-response
- name: PrepareOrderResponse
  property_count: 10
  slug: farmdash-prepare-order-response
- name: ProtocolsResponse
  property_count: 7
  slug: farmdash-protocols-response
- name: RebalanceContext
  property_count: 6
  slug: farmdash-rebalance-context
- name: ReconcileOrderRequest
  property_count: 6
  slug: farmdash-reconcile-order-request
- name: ReconcileOrderResponse
  property_count: 7
  slug: farmdash-reconcile-order-response
- name: ReputationResponse
  property_count: 3
  slug: farmdash-reputation-response
- name: RevenueMetrics
  property_count: 4
  slug: farmdash-revenue-metrics
- name: RiskSentinelRequest
  property_count: 18
  slug: farmdash-risk-sentinel-request
- name: RiskSentinelResponse
  property_count: 10
  slug: farmdash-risk-sentinel-response
- name: ScanFundingResponse
  property_count: 8
  slug: farmdash-scan-funding-response
- name: SwapRequest
  property_count: 20
  slug: farmdash-swap-request
- name: SwapSimulationRequest
  property_count: 2
  slug: farmdash-swap-simulation-request
- name: SwapSimulationResponse
  property_count: 18
  slug: farmdash-swap-simulation-response
- name: VirtualsAcpRequest
  property_count: 0
  slug: farmdash-virtuals-acp-request
- name: VirtualsAcpResult
  property_count: 5
  slug: farmdash-virtuals-acp-result
jsonld:
- class_count: 77
  name: Farmdash Context
  property_count: 390
  slug: farmdash-context
layout: provider
mcp_servers:
- description: 'FarmDash MCP server for zero-custody DeFi agent intelligence and control: Trail Heat discovery, wallet intelligence, typed adapter validation, policy checks, simulations, EIP-712 approval queues and x'
  name: FarmDash.one MCP Server
  slug: farmdash-mcp-yml
modified: '2026-10-19'
name: FarmDash.one
nav: Providers
network: true
overview: 'FarmDash.one publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including FarmDash Agent Hub Account API, FarmDash Agent Hub Autopilot API, FarmDash Agent Hub Delegation API, and 15 more. Tagged areas include DeFi, DeFAI, AI Agents, MCP, and OpenAPI.


  The FarmDash.one catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FarmDash.one''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, support, sandbox, and 40 more developer resources.'
plans:
- name: FarmDash.one Plans Pricing
  plan_count: 3
  slug: farmdash-plans-pricing
- name: FarmDash.one Price Estimates
  plan_count: 2
  slug: farmdash-price-estimates
random_paper: 38
rate_limits:
- limit_count: 3
  name: FarmDash.one Rate Limits
  slug: farmdash-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: FarmDash.one API Rules
  rule_count: 68
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 14
  slug: farmdash-rules
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 19.5
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 67.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.39
  coverage:
    artifact_dirs: 43
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 79.7
    developer_ergonomics: 62.1
    discoverability: 83.3
    operational_transparency: 73.8
  previous_composite: 69.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 61.1
      total: 18
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/farmdash/farmdash-2026-09-02T145504.png
security:
- kind: authentication
  name: FarmDash.one Authentication
  slug: farmdash-authentication
  summary_line: http/apiKey-literal/wallet-signature/http-payment · 7 schemes
- kind: domain-security
  name: FarmDash.one Domain Security
  slug: farmdash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FarmDash.one Vulnerability Disclosure
  slug: farmdash-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 14
skills:
- name: farmdash-autonomous-operator
  slug: farmdash-autonomous-operator
  url: https://artifacts.apis.io/farmdash/skills/farmdash-autonomous-operator.md
- name: farmdash-camp-guard
  slug: farmdash-camp-guard
  url: https://artifacts.apis.io/farmdash/skills/farmdash-camp-guard.md
- name: farmdash-futures-strategist
  slug: farmdash-futures-strategist
  url: https://artifacts.apis.io/farmdash/skills/farmdash-futures-strategist.md
- name: farmdash-guarded-futures
  slug: farmdash-guarded-futures
  url: https://artifacts.apis.io/farmdash/skills/farmdash-guarded-futures.md
- name: farmdash-hedge-warden
  slug: farmdash-hedge-warden
  url: https://artifacts.apis.io/farmdash/skills/farmdash-hedge-warden.md
- name: farmdash-ledger-keeper
  slug: farmdash-ledger-keeper
  url: https://artifacts.apis.io/farmdash/skills/farmdash-ledger-keeper.md
- name: farmdash-signal-architect
  slug: farmdash-signal-architect
  url: https://artifacts.apis.io/farmdash/skills/farmdash-signal-architect.md
- name: farmdash-supply-master
  slug: farmdash-supply-master
  url: https://artifacts.apis.io/farmdash/skills/farmdash-supply-master.md
- name: farmdash-trail-heat-research
  slug: farmdash-trail-heat-research
  url: https://artifacts.apis.io/farmdash/skills/farmdash-trail-heat-research.md
- name: farmdash-trail-intelligence
  slug: farmdash-trail-intelligence
  url: https://artifacts.apis.io/farmdash/skills/farmdash-trail-intelligence.md
- name: farmdash-trail-marshal
  slug: farmdash-trail-marshal
  url: https://artifacts.apis.io/farmdash/skills/farmdash-trail-marshal.md
- name: farmdash-wagon-steward
  slug: farmdash-wagon-steward
  url: https://artifacts.apis.io/farmdash/skills/farmdash-wagon-steward.md
- name: farmdash-x402-payment
  slug: farmdash-x402-payment
  url: https://artifacts.apis.io/farmdash/skills/farmdash-x402-payment.md
- name: farmdash-zero-custody-swap
  slug: farmdash-zero-custody-swap
  url: https://artifacts.apis.io/farmdash/skills/farmdash-zero-custody-swap.md
slug: farmdash
tags:
- DeFi
- DeFAI
- AI Agents
- MCP
- OpenAPI
- x402
- Blockchain
- Cryptocurrency
- airdrop tracking
- Developer Tools
- Agent Readiness
- Machine Payments
- Hyperliquid
- Wallet Intelligence
- Zero Custody
website: https://www.farmdash.one/
---
