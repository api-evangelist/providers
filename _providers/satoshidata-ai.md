---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: satoshidata-ai Agentic Access
  operation_count: 96
  slug: satoshidata-ai-agentic-access
  summary_line: 96 operations · 16 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The batch API from satoshidata-ai — 1 operation(s) for batch.
  name: satoshidata-ai Batch API
  phrasing_intents:
  - id: risk_check_batch
    intent: Screen a batch of addresses for risk
    question: Can I screen up to 100 Bitcoin addresses for OFAC and one-hop exposure at once?
  phrasing_ops: 1
  slug: satoshidata-ai-batch-api
- description: Paid API-key bridge checkout, plan, and payment status surfaces.
  name: satoshidata-ai Billing API
  phrasing_intents:
  - id: billing_catalog
    intent: Browse the paid billing plans
    question: Which paid plans and payment rails are available for API keys?
  - id: billing_checkout_create
    intent: Buy an API key with Bitcoin
    question: How do I pay for a paid API key with Bitcoin?
  - id: billing_redeem
    intent: Redeem a test code for a real key
    question: Can I get a real API key without paying Bitcoin?
  - id: billing_checkout_status
    intent: Check a checkout's status
    question: Has my Bitcoin checkout completed?
  - id: billing_checkout_refresh
    intent: Reissue payment instructions for a checkout
    question: My checkout expired; can I get new payment instructions?
  phrasing_ops: 5
  slug: satoshidata-ai-billing-api
- description: The chain API from satoshidata-ai — 2 operation(s) for chain.
  name: satoshidata-ai Chain API
  phrasing_intents:
  - id: chain_awakenings
    intent: List dormant UTXO spend events
    question: Which Bitcoin UTXOs have been spent after sitting dormant for a while?
  - id: supply_distribution
    intent: Get BTC supply distribution by age and balance
    question: How is the Bitcoin supply distributed by age band and address balance?
  phrasing_ops: 2
  slug: satoshidata-ai-chain-api
- description: Community-submitted wallet reports, payment-backed publishing, and voting.
  name: satoshidata-ai Community API
  phrasing_intents:
  - id: community_report_create
    intent: Create a payment-backed community report
    question: How do I report a suspicious Bitcoin address to the community?
  - id: community_report_status
    intent: Check a community report's payment status
    question: Has the payment for my community report been confirmed on-chain?
  - id: qr_code_png
    intent: Render a QR code for data
    question: Can I turn a Bitcoin address into a scannable QR code?
  - id: community_report_vote
    intent: Vote on a published community report
    question: Can I upvote or downvote a published community report?
  - id: community_reports
    intent: List community reports for a wallet
    question: What community reports have been published for a Bitcoin address?
  phrasing_ops: 5
  slug: satoshidata-ai-community-api
- description: OpenAPI and public discovery metadata for the current bridge state.
  name: satoshidata-ai Discovery API
  phrasing_intents:
  - id: capabilities
    intent: List the agent capabilities
    question: What does the satoshidata.ai agent API currently support?
  - id: beta_status
    intent: Check public beta status
    question: Is public beta mode still active?
  - id: billing_catalog
    intent: List paid plans and payment rails
    question: What paid plans and Bitcoin payment rails are available?
  - id: agent_card_discovery
    intent: Get the A2A agent card
    question: Where is the machine-readable agent card for agent frameworks?
  - id: x402_discovery
    intent: Get the x402 capability manifest
    question: Where is the x402 capability manifest for USDC payment planning?
  - id: mcp_discovery
    intent: Get the MCP server card
    question: What does the MCP server card say for crawlers and registries?
  - id: glama_discovery
    intent: Get the Glama directory claim
    question: Where is the verification file for the Glama MCP directory listing?
  phrasing_ops: 7
  slug: satoshidata-ai-discovery-api
- description: The entities API from satoshidata-ai — 1 operation(s) for entities.
  name: satoshidata-ai Entities API
  phrasing_intents:
  - id: label_search
    intent: Search labeled entities by label
    question: How do I find entities that carry a given label?
  phrasing_ops: 1
  slug: satoshidata-ai-entities-api
- description: The feedback API from satoshidata-ai — 1 operation(s) for feedback.
  name: satoshidata-ai Feedback API
  phrasing_intents:
  - id: submit_feedback
    intent: Submit a label correction or data-quality report
    question: How do I report a missing label on a Bitcoin address?
  phrasing_ops: 1
  slug: satoshidata-ai-feedback-api
- description: Operational status, freshness, and service discovery.
  name: satoshidata-ai Health API
  phrasing_intents:
  - id: api_health
    intent: Check API liveness
    question: Is the Satoshidata API up right now?
  - id: api_health_full
    intent: Run a full API health diagnostic
    question: How fresh are the market, FX and Vault data the API is reporting?
  - id: beta_status
    intent: Check public beta status
    question: Is public beta mode still active?
  phrasing_ops: 3
  slug: satoshidata-ai-health-api
- description: The labels API from satoshidata-ai — 1 operation(s) for labels.
  name: satoshidata-ai Labels API
  phrasing_intents:
  - id: label_search
    intent: Search labeled entities
    question: How do I find labels for a Bitcoin address or transaction?
  phrasing_ops: 1
  slug: satoshidata-ai-labels-api
- description: Price, mempool, derivatives, and transaction lookup endpoints.
  name: satoshidata-ai Market API
  phrasing_intents:
  - id: fees_recommended
    intent: Get recommended Bitcoin fee rates
    question: What fee should I pay to confirm a Bitcoin transaction quickly?
  - id: mempool_stats
    intent: Get Bitcoin mempool stats
    question: How big is the Bitcoin mempool right now?
  - id: mempool_fee_distribution
    intent: Get the Bitcoin mempool fee distribution
    question: What fee-rate histogram does the Bitcoin mempool show?
  - id: mempool_tx
    intent: Inspect an unconfirmed Bitcoin transaction
    question: Can I check whether a Bitcoin transaction is still in the mempool?
  - id: mempool_stress
    intent: Get the Bitcoin mempool stress index
    question: How stressed is the Bitcoin mempool right now?
  - id: block_detail
    intent: Get Bitcoin block metadata and coinbase attribution
    question: Who mined a particular Bitcoin block and what did the coinbase spend?
  - id: recent_blocks
    intent: Get recently mined Bitcoin blocks
    question: What were the most recently mined Bitcoin blocks?
  - id: projected_blocks
    intent: Preview the next Bitcoin blocks from the mempool
    question: Which transactions are likely to be in the next Bitcoin block?
  phrasing_ops: 43
  slug: satoshidata-ai-market-api
- description: On-chain and lane-specific metric payloads.
  name: satoshidata-ai Metrics API
  phrasing_intents:
  - id: onchain_stats
    intent: Get a live on-chain intelligence snapshot
    question: What does the blockchain look like right now?
  phrasing_ops: 1
  slug: satoshidata-ai-metrics-api
- description: The risk API from satoshidata-ai — 4 operation(s) for risk.
  name: satoshidata-ai Risk API
  phrasing_intents:
  - id: address_evidence_pack
    intent: Get a free evidence report for a Bitcoin address
    question: Can I get a free sectioned evidence report for a Bitcoin address?
  - id: risk_check
    intent: Screen a Bitcoin address for risk signals
    question: Can I screen a Bitcoin address for risk signals before accepting a payment?
  - id: risk_check_batch
    intent: Screen up to 100 Bitcoin addresses in one request
    question: Can I screen a batch of Bitcoin addresses for risk signals at once?
  - id: wallet_risk_exposure_oracle_v1_wallets__address__risk_exposure_get
    intent: Read a government sanctions risk exposure summary
    question: Can I read a government sanctions risk exposure summary for a wallet?
  phrasing_ops: 4
  slug: satoshidata-ai-risk-api
- description: The sanctions API from satoshidata-ai — 3 operation(s) for sanctions.
  name: satoshidata-ai Sanctions API
  phrasing_intents:
  - id: sanctions_ofac_compliance_tier_v1_sanctions_ofac_compliance_tier_get
    intent: Check my OFAC sanctions compliance tier
    question: What sanctions compliance tier does satoshidata.ai assign to my wallet?
  - id: sanctions_ofac_coverage_v1_sanctions_ofac_coverage_get
    intent: Check OFAC sanctions coverage
    question: How many OFAC-sanctioned addresses does satoshidata.ai cover?
  - id: wallet_sanctions_exposure_v1_wallets__address__sanctions_exposure_get
    intent: Score a wallet's sanctions exposure
    question: How exposed is a Bitcoin wallet to OFAC sanctions?
  phrasing_ops: 3
  slug: satoshidata-ai-sanctions-api
- description: Bitcoin proof-of-existence endpoints for hash intake, status, proof download, and verification.
  name: satoshidata-ai Timestamping API
  phrasing_intents:
  - id: timestamp_hash
    intent: Anchor a hash on Bitcoin
    question: How do I get a file or data anchored on Bitcoin with a timestamp?
  - id: timestamp_quote
    intent: Get a timestamp fee quote
    question: How much will it cost to anchor a hash on Bitcoin?
  - id: timestamp_status
    intent: Check a hash's timestamp status
    question: Has my anchored hash been confirmed on Bitcoin yet?
  - id: timestamp_proof
    intent: Download an OpenTimestamps proof
    question: Where do I download the detached proof after anchoring?
  - id: verify_timestamp
    intent: Verify an OpenTimestamps proof
    question: Can I verify a detached OpenTimestamps proof against Bitcoin?
  phrasing_ops: 5
  slug: satoshidata-ai-timestamping-api
- description: Chain intelligence endpoints for trust, summary, detail, and source depth.
  name: satoshidata-ai Wallets API
  phrasing_intents:
  - id: wallets_index
    intent: List wallet endpoints
    question: Which wallet endpoints does satoshidata.ai expose?
  - id: wallet_trust_safety
    intent: Get a wallet's trust card
    question: Is this Bitcoin wallet flagged for risky activity?
  - id: wallet_surveillance_status
    intent: Check a wallet for dust-ping campaigns
    question: Has this wallet been targeted by on-chain dust-ping surveillance?
  - id: wallet_flow_graph
    intent: Render a wallet's transaction flow graph
    question: Can I see the value flow into and out of a wallet?
  - id: wallet_overview
    intent: Get a wallet's live balance and activity
    question: What is the current balance and UTXO count of a wallet?
  - id: wallet_transactions
    intent: List recent transactions for a wallet
    question: What are the most recent transactions into and out of a wallet?
  - id: wallet_pnl
    intent: Get a wallet's average-cost P&L
    question: What is the average-cost profit and loss for a wallet?
  - id: wallet_dashboard
    intent: Get a wallet's P&L and equity curve
    question: What is the estimated profit and loss on this Bitcoin wallet?
  phrasing_ops: 25
  slug: satoshidata-ai-wallets-api
artifact_total: 67
common:
- group: other
  href: https://artifacts.apis.io/satoshidata-ai/capabilities/satoshidata-ai-capability-edges.yml
  title: satoshidata-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/satoshidata-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/satoshidata-ai/mcp/satoshidata-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/satoshidata-ai-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/satoshidata-ai/agentic-access/satoshidata-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/satoshidata-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/satoshidata-ai/rules/satoshidata-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/satoshidata-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/satoshidata-ai/json-ld/satoshidata-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/satoshidata-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/satoshidata-ai/vocabulary/satoshidata-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/satoshidata-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/satoshidata-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/satoshidata-ai/data-model/satoshidata-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/satoshidata-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/satoshidata-ai/changelog/satoshidata-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/satoshidata-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/satoshidata-ai/security/satoshidata-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/satoshidata-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/satoshidata-ai/authentication/satoshidata-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/satoshidata-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/satoshidata-ai/errors/satoshidata-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/satoshidata-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/satoshidata-ai/conformance/satoshidata-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/satoshidata-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/satoshidata-ai/llms/satoshidata-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/satoshidata-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/satoshidata-ai/a2a/satoshidata-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/satoshidata-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/satoshidata-ai/well-known/satoshidata-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/satoshidata-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/satoshidata-ai/well-known/satoshidata-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/satoshidata-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/satoshidata-ai/hosts/satoshidata-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/satoshidata-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/satoshidata-ai/vendors/satoshidata-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/satoshidata-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/satoshidata-ai/packages/satoshidata-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/satoshidata-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/satoshidata-ai/packages/satoshidata-ai-packages.yml
  title: ''
  type: Packages
  url: packages/satoshidata-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/satoshidata-ai/security/satoshidata-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/satoshidata-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/satoshidata-ai/security/satoshidata-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satoshidata-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://satoshidata.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://satoshidata.ai/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://satoshidata.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://satoshidata.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://satoshidata.ai/docs/#getting-started
- group: operate
  title: ''
  type: Support
  url: https://satoshidata.ai/support
- group: company
  title: ''
  type: Blog
  url: https://satoshidata.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wrbtc
- group: operate
  title: ''
  type: Roadmap
  url: https://satoshidata.ai/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://satoshidata.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://satoshidata.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://satoshidata.ai/privacy
- group: build
  title: ''
  type: Postman
  url: https://satoshidata.ai/postman
- group: commercial
  href: https://artifacts.apis.io/satoshidata-ai/terms/satoshidata-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/satoshidata-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/satoshidata-ai/privacy/satoshidata-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/satoshidata-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/satoshidata-ai/eligibility/satoshidata-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/satoshidata-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/satoshidata-ai/ai-preferences/satoshidata-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/satoshidata-ai-ai-preferences.yml
created: '2026-10-30'
description: SatoshiData.ai provides a Bitcoin chain intelligence API designed for AI agents and developers. It offers wallet trust-safety analysis, on-chain signals, transaction verification, Bitcoin timestamping, and a discovery layer for machine-readable data. The service runs in a public beta, offering free access with optional paid tiers for higher limits. Documentation includes a quick-start guide, API reference, and examples. The platform emphasizes privacy, security, and transparent pricing.
image: https://satoshidata.ai/logo.png
json_schemas:
- name: AddressEvidencePackResponse
  property_count: 15
  slug: satoshidata-ai-address-evidence-pack-response
- name: AgentCardDiscoveryResponse
  property_count: 11
  slug: satoshidata-ai-agent-card-discovery-response
- name: ApiHealthFullResponse
  property_count: 39
  slug: satoshidata-ai-api-health-full-response
- name: ApiHealthResponse
  property_count: 39
  slug: satoshidata-ai-api-health-response
- name: BatchAddressRequest
  property_count: 1
  slug: satoshidata-ai-batch-address-request
- name: BetaStatusResponse
  property_count: 14
  slug: satoshidata-ai-beta-status-response
- name: BillingCatalogResponse
  property_count: 21
  slug: satoshidata-ai-billing-catalog-response
- name: BillingCheckoutCreateResponse
  property_count: 16
  slug: satoshidata-ai-billing-checkout-create-response
- name: BillingCheckoutRefreshResponse
  property_count: 16
  slug: satoshidata-ai-billing-checkout-refresh-response
- name: BillingCheckoutStatusResponse
  property_count: 16
  slug: satoshidata-ai-billing-checkout-status-response
- name: BillingRedeemResponse
  property_count: 16
  slug: satoshidata-ai-billing-redeem-response
- name: CapabilitiesResponse
  property_count: 26
  slug: satoshidata-ai-capabilities-response
- name: ChainAwakeningsResponse
  property_count: 15
  slug: satoshidata-ai-chain-awakenings-response
- name: CheckoutCreateRequest
  property_count: 3
  slug: satoshidata-ai-checkout-create-request
- name: CommunityReportCreateRequest
  property_count: 6
  slug: satoshidata-ai-community-report-create-request
- name: CommunityReportCreateResponse
  property_count: 6
  slug: satoshidata-ai-community-report-create-response
- name: CommunityReportStatusResponse
  property_count: 4
  slug: satoshidata-ai-community-report-status-response
- name: CommunityReportVoteRequest
  property_count: 2
  slug: satoshidata-ai-community-report-vote-request
- name: CommunityReportVoteResponse
  property_count: 6
  slug: satoshidata-ai-community-report-vote-response
- name: CommunityReportsResponse
  property_count: 5
  slug: satoshidata-ai-community-reports-response
- name: FeedbackSubmitRequest
  property_count: 14
  slug: satoshidata-ai-feedback-submit-request
- name: LabelSearchResponse
  property_count: 8
  slug: satoshidata-ai-label-search-response
- name: McpDiscoveryResponse
  property_count: 10
  slug: satoshidata-ai-mcp-discovery-response
- name: NetworkIntelligenceResponse
  property_count: 37
  slug: satoshidata-ai-network-intelligence-response
- name: OnchainStatsResponse
  property_count: 12
  slug: satoshidata-ai-onchain-stats-response
- name: RiskCheckBatchResponse
  property_count: 8
  slug: satoshidata-ai-risk-check-batch-response
- name: RiskCheckResponse
  property_count: 14
  slug: satoshidata-ai-risk-check-response
- name: RiskExposureOracleResponse
  property_count: 16
  slug: satoshidata-ai-risk-exposure-oracle-response
- name: SanctionsOfacComplianceTierV1SanctionsOfacComplianceTierGet200Response
  property_count: 2
  slug: satoshidata-ai-sanctions-ofac-compliance-tier-v1-sanctions-ofac-compliance-tier-get200-response
- name: SanctionsOfacCoverageV1SanctionsOfacCoverageGet200Response
  property_count: 2
  slug: satoshidata-ai-sanctions-ofac-coverage-v1-sanctions-ofac-coverage-get200-response
- name: SubmitFeedbackResponse
  property_count: 6
  slug: satoshidata-ai-submit-feedback-response
- name: SupplyDistributionResponse
  property_count: 20
  slug: satoshidata-ai-supply-distribution-response
- name: TimestampHashResponse
  property_count: 12
  slug: satoshidata-ai-timestamp-hash-response
- name: TimestampProofResponse
  property_count: 4
  slug: satoshidata-ai-timestamp-proof-response
- name: TimestampQuoteResponse
  property_count: 21
  slug: satoshidata-ai-timestamp-quote-response
- name: TimestampStatusResponse
  property_count: 12
  slug: satoshidata-ai-timestamp-status-response
- name: TimestampVerifyRequest
  property_count: 2
  slug: satoshidata-ai-timestamp-verify-request
- name: VerifyTimestampResponse
  property_count: 6
  slug: satoshidata-ai-verify-timestamp-response
- name: WalletOverviewResponse
  property_count: 34
  slug: satoshidata-ai-wallet-overview-response
- name: WalletSanctionsExposureV1WalletsAddressSanctionsExposureGet200Response
  property_count: 2
  slug: satoshidata-ai-wallet-sanctions-exposure-v1-wallets-address-sanctions-exposure-get200-response
- name: WalletSummaryResponse
  property_count: 39
  slug: satoshidata-ai-wallet-summary-response
- name: WalletTrustSafetyResponse
  property_count: 35
  slug: satoshidata-ai-wallet-trust-safety-response
- name: X402DiscoveryResponse
  property_count: 12
  slug: satoshidata-ai-x402-discovery-response
jsonld:
- class_count: 120
  name: Satoshidata Ai Context
  property_count: 179
  slug: satoshidata-ai-context
layout: provider
modified: '2026-10-30'
name: satoshidata-ai
nav: Providers
network: true
overview: 'satoshidata-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Batch API, Billing API, Chain API, and 12 more. Tagged areas include Bitcoin, Artificial Intelligence, Finance, Chain-Intelligence, and Company.


  The satoshidata-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  satoshidata-ai''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 33 more developer resources.'
plans:
- name: satoshidata-ai Plans Pricing
  plan_count: 0
  slug: satoshidata-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: satoshidata-ai Rate Limits
  slug: satoshidata-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: satoshidata-ai API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: satoshidata-ai-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.4
  coverage:
    artifact_dirs: 38
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 62.1
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/satoshidata-ai/satoshidata-ai-2026-11-03T142734.png
security:
- kind: authentication
  name: satoshidata-ai Authentication
  slug: satoshidata-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: satoshidata-ai Domain Security
  slug: satoshidata-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: satoshidata-ai Vulnerability Disclosure
  slug: satoshidata-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: health-skill
  slug: satoshidata-ai-health-skill
  url: https://artifacts.apis.io/satoshidata-ai/skills/satoshidata-ai-health-skill.md
slug: satoshidata-ai
tags:
- Bitcoin
- Artificial Intelligence
- Finance
- Chain-Intelligence
- Company
website: https://satoshidata.ai/
---
