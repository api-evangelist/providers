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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: LI.FI Agentic Access
  operation_count: 33
  slug: lifi-agentic-access
  summary_line: 33 operations · 6 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Intent-based execution API for the LI.FI solver marketplace. Integrators request quotes and submit orders; solvers publish standing quote inventory and fill intents. Built on the Open Intents Framewor
  name: LI.FI Intents Order Server API
  slug: lifi-intents-order-server-api
- baseURL: https://li.quest
  baseurl_source: declared
  description: The advanced API from LI.FI — 3 operation(s) for advanced.
  name: LI.FI Advanced API
  phrasing_intents:
  - id: postV1AdvancedPossibilities
    intent: Get cross-chain swap possibilities
    question: Which chains, bridges and exchanges can I use to move tokens?
  - id: postV1AdvancedRoutes
    intent: Find cross-chain routes for a token transfer
    question: Which cross-chain routes can I use to bridge USDC from Ethereum to Polygon?
  - id: postV1AdvancedStepTransaction
    intent: Get transaction data for a route step
    question: How do I get the transaction for a step in a cross-chain route?
  phrasing_ops: 3
  slug: lifi-advanced-api
- baseURL: https://li.quest
  baseurl_source: declared
  conformant_ops: 0
  description: The Analytics API from LI.FI — 4 operation(s) for analytics.
  name: LI.FI Analytics API
  phrasing_intents:
  - id: getV1AnalyticsWalletsByWalletAddress
    intent: List a wallet's transactions
    question: Which cross-chain transfers has a particular wallet made?
  - id: getV1AnalyticsTransfers
    intent: List transfers
    question: What cross-chain transfers happened between two chains?
  - id: getV2AnalyticsTransfers
    intent: Paginate filtered transfers
    question: Can I page through many transfers with a cursor?
  - id: getV1AnalyticsTransfersSummary
    intent: Summarize cross-chain token receipts on a chain
    question: How much of a token did wallets receive via cross-chain transfers on a given chain?
  phrasing_ops: 4
  slug: lifi-analytics-api
- baseURL: https://li.quest
  baseurl_source: declared
  conformant_ops: 0
  description: The Chains API from LI.FI — 1 operation(s) for chains.
  name: LI.FI Chains API
  phrasing_intents:
  - id: getV1Chains
    intent: List supported chains
    question: Which blockchains does LI.FI support for swaps?
  phrasing_ops: 1
  slug: lifi-chains-api
- baseURL: https://li.quest
  baseurl_source: declared
  description: The Connections API from LI.FI — 1 operation(s) for connections.
  name: LI.FI Connections API
  phrasing_intents:
  - id: getV1Connections
    intent: List cross-chain transfer connections
    question: What are the possible ways to send a token from Ethereum to Solana?
  phrasing_ops: 1
  slug: lifi-connections-api
- baseURL: https://earn.li.fi
  baseurl_source: contract
  description: The Earn Chains API from LI.FI — 1 operation(s) for earn chains.
  name: LI.FI Earn Chains API
  phrasing_intents:
  - id: ChainsController_getChains_v1
    intent: List chains with Earn vaults
    question: Which chains currently have at least one Earn vault?
  phrasing_ops: 1
  slug: lifi-earn-chains-api
- baseURL: https://earn.li.fi
  baseurl_source: contract
  description: The Earn Portfolio API from LI.FI — 1 operation(s) for earn portfolio.
  name: LI.FI Earn Portfolio API
  phrasing_intents:
  - id: PortfolioController_getPositions_v1
    intent: Get a user's DeFi portfolio positions
    question: Which DeFi positions does a user hold across all supported protocols and chains?
  phrasing_ops: 1
  slug: lifi-earn-portfolio-api
- baseURL: https://earn.li.fi
  baseurl_source: contract
  description: The Earn Protocols API from LI.FI — 1 operation(s) for earn protocols.
  name: LI.FI Earn Protocols API
  phrasing_intents:
  - id: ProtocolsController_getProtocols_v1
    intent: List protocols with vaults
    question: Which DeFi protocols have vaults available right now?
  phrasing_ops: 1
  slug: lifi-earn-protocols-api
- baseURL: https://earn.li.fi
  baseurl_source: contract
  description: The Earn Vaults API from LI.FI — 2 operation(s) for earn vaults.
  name: LI.FI Earn Vaults API
  phrasing_intents:
  - id: VaultsController_getVault_v1
    intent: Get a vault's details
    question: What are the full details of a single vault on a given chain?
  - id: VaultsController_listVaults_v1
    intent: List vaults with filtering
    question: Which vaults on a chain pay the highest APY?
  phrasing_ops: 2
  slug: lifi-earn-vaults-api
- baseURL: https://li.quest
  baseurl_source: declared
  conformant_ops: 0
  description: The Gas API from LI.FI — 5 operation(s) for gas.
  name: LI.FI Gas API
  phrasing_intents:
  - id: getV1GasStatus
    intent: Check the status of a gas refilling transaction
    question: Has the gas refilling transaction I started actually gone through?
  - id: getV1GasRefetch
    intent: Refetch a gas refilling transaction
    question: A gas refilling transaction was missed by the relayer, can I trigger it again?
  - id: getV1GasSuggestionByChain
    intent: Get a gas suggestion for a chain
    question: How much gas should I send on a given chain to cover a transaction?
  - id: getV1GasPrices
    intent: Get gas prices for all enabled chains
    question: What are the current gas prices across all chains?
  - id: getV1GasPricesByChainId
    intent: Get gas price for one chain
    question: What is the gas price on a specific chain right now?
  phrasing_ops: 5
  slug: lifi-gas-api
- baseURL: https://li.quest
  baseurl_source: declared
  description: The Integrators API from LI.FI — 2 operation(s) for integrators.
  name: LI.FI Integrators API
  phrasing_intents:
  - id: getV1IntegratorsByIntegratorId
    intent: Get an integrator's collected fees
    question: How much has my integrator collected in fees across all chains?
  - id: getV1IntegratorsByIntegratorIdWithdrawByChainId
    intent: Request a fee withdrawal
    question: How do I withdraw collected fees from a chain?
  phrasing_ops: 2
  slug: lifi-integrators-api
- baseURL: https://li.quest
  baseurl_source: declared
  conformant_ops: 0
  description: The Quote API from LI.FI — 4 operation(s) for quote.
  name: LI.FI Quote API
  phrasing_intents:
  - id: getV1Quote
    intent: Get a cross-chain swap quote
    question: How much will I receive when bridging USDC from Ethereum to Polygon?
  - id: getV1QuoteToAmount
    intent: Quote how much to send for a target amount
    question: How much do I need to send to get exactly 100 USDC on the destination chain?
  - id: postV1QuoteContractCall
    intent: Quote a single cross-chain contract call (deprecated)
    question: Can I still use the deprecated single contract call quote for a cross-chain interaction?
  - id: postV1QuoteContractCalls
    intent: Quote multiple cross-chain contract calls
    question: Can I bridge, swap and call several contracts on the destination chain in one quote?
  phrasing_ops: 4
  slug: lifi-quote-api
- baseURL: https://li.quest
  baseurl_source: declared
  description: The Relayer API from LI.FI — 3 operation(s) for relayer.
  name: LI.FI Relayer API
  phrasing_intents:
  - id: getV1RelayerStatusByTaskId
    intent: Check a cross-chain transfer's status
    question: Has my cross-chain transfer been relayed yet?
  - id: getV1RelayerQuote
    intent: Get a quote for a cross-chain token transfer
    question: How much will I get for a cross-chain token swap?
  - id: postV1RelayerRelay
    intent: Submit a signed Permit2 transaction to a relayer
    question: How do I send a gasless transaction through a relayer?
  phrasing_ops: 3
  slug: lifi-relayer-api
- baseURL: https://li.quest
  baseurl_source: declared
  conformant_ops: 0
  description: The Status API from LI.FI — 1 operation(s) for status.
  name: LI.FI Status API
  phrasing_intents:
  - id: getV1Status
    intent: Check a cross-chain transfer's status
    question: Has my cross-chain transfer been completed yet?
  phrasing_ops: 1
  slug: lifi-status-api
- baseURL: https://li.quest
  baseurl_source: declared
  conformant_ops: 0
  description: The Token API from LI.FI — 1 operation(s) for token.
  name: LI.FI Token API
  phrasing_intents:
  - id: getV1Token
    intent: Look up a token by address or symbol
    question: What is the name and decimals of a token on a given chain?
  phrasing_ops: 1
  slug: lifi-token-api
- baseURL: https://li.quest
  baseurl_source: declared
  description: The Tokens API from LI.FI — 1 operation(s) for tokens.
  name: LI.FI Tokens API
  phrasing_intents:
  - id: getV1Tokens
    intent: List tokens across chains
    question: Which tokens are supported across all chains?
  phrasing_ops: 1
  slug: lifi-tokens-api
- baseURL: https://li.quest
  baseurl_source: declared
  conformant_ops: 0
  description: The Tools API from LI.FI — 1 operation(s) for tools.
  name: LI.FI Tools API
  phrasing_intents:
  - id: getV1Tools
    intent: List bridges and exchanges available for swaps
    question: Which cross-chain bridges and exchanges can I use for swaps?
  phrasing_ops: 1
  slug: lifi-tools-api
- baseURL: https://order.li.fi
  baseurl_source: declared
  description: The Call Data API from LI.FI — 1 operation(s) for call data.
  name: LI.FI Call Data API
  phrasing_intents:
  - id: getV1CalldataParse
    intent: Parse transaction call data
    question: How do I decode the call data of a cross-chain transaction?
  phrasing_ops: 1
  slug: lifi-call-data-api
artifact_total: 47
collections:
- collection_type: open
  name: LI.FI Earn advanced API
  slug: open-lifi-advanced-api
- collection_type: open
  name: LI.FI Earn advanced Analytics API
  slug: open-lifi-analytics-api
- collection_type: open
  name: LI.FI Earn advanced Calldata API
  slug: open-lifi-calldata-api
- collection_type: open
  name: LI.FI Earn advanced Chains API
  slug: open-lifi-chains-api
- collection_type: open
  name: LI.FI Earn advanced Connections API
  slug: open-lifi-connections-api
- collection_type: open
  name: LI.FI Earn advanced Earn Chains API
  slug: open-lifi-earn-chains-api
- collection_type: open
  name: LI.FI Earn advanced Earn Portfolio API
  slug: open-lifi-earn-portfolio-api
- collection_type: open
  name: LI.FI Earn advanced Earn Protocols API
  slug: open-lifi-earn-protocols-api
- collection_type: open
  name: LI.FI Earn advanced Earn Vaults API
  slug: open-lifi-earn-vaults-api
- collection_type: open
  name: LI.FI Earn advanced Gas API
  slug: open-lifi-gas-api
- collection_type: open
  name: LI.FI Earn advanced Integrators API
  slug: open-lifi-integrators-api
- collection_type: open
  name: LI.FI Earn advanced Quote API
  slug: open-lifi-quote-api
- collection_type: open
  name: LI.FI Earn advanced Relayer API
  slug: open-lifi-relayer-api
- collection_type: open
  name: LI.FI Earn advanced Status API
  slug: open-lifi-status-api
- collection_type: open
  name: LI.FI Earn advanced Token API
  slug: open-lifi-token-api
- collection_type: open
  name: LI.FI Earn advanced Tokens API
  slug: open-lifi-tokens-api
- collection_type: open
  name: LI.FI Earn advanced Tools API
  slug: open-lifi-tools-api
common:
- group: commercial
  href: https://artifacts.apis.io/lifi/plans/lifi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lifi-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.li.fi/feed
- group: company
  title: ''
  type: Website
  url: https://li.fi
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.li.fi
- group: docs
  title: ''
  type: Documentation
  url: https://docs.li.fi
- group: docs
  title: ''
  type: APIReference
  url: https://docs.li.fi/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.li.fi/introduction/introduction
- group: operate
  title: ''
  type: Support
  url: https://li.fi/contact-us
- group: company
  title: ''
  type: Blog
  url: https://blog.li.fi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lifinance
- group: commercial
  title: ''
  type: Pricing
  url: https://li.fi/plans/
- group: start
  title: ''
  type: SignUp
  url: https://portal.li.fi
- group: commercial
  title: ''
  type: TermsOfService
  url: https://li.fi/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://li.fi/legal/privacy-policy/
- group: operate
  href: https://artifacts.apis.io/lifi/changelog/lifi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lifi-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.li.fi
- group: design
  href: https://artifacts.apis.io/lifi/lifecycle/lifi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lifi-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.li.fi/introduction/learn-more/security-and-audits
- group: auth
  href: https://artifacts.apis.io/lifi/security/lifi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lifi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lifi/security/lifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lifi/authentication/lifi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lifi-authentication.yml
- group: build
  href: https://artifacts.apis.io/lifi/packages/lifi-packages.yml
  title: ''
  type: Packages
  url: packages/lifi-packages.yml
- group: build
  href: https://artifacts.apis.io/lifi/packages/lifi-packages.yml
  title: ''
  type: SDKs
  url: packages/lifi-packages.yml
- group: build
  href: https://artifacts.apis.io/lifi/cli/lifi-cli.yml
  title: ''
  type: CLI
  url: cli/lifi-cli.yml
- group: design
  href: https://artifacts.apis.io/lifi/components/lifi-components.yml
  title: ''
  type: Components
  url: components/lifi-components.yml
- group: start
  href: https://artifacts.apis.io/lifi/sandbox/lifi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lifi-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/lifi/mcp/lifi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lifi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lifi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lifi/agentic-access/lifi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lifi-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/lifi/llms/lifi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lifi-llms.txt
- group: agent
  href: https://artifacts.apis.io/lifi/well-known/lifi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lifi-well-known.yml
- group: operate
  href: https://artifacts.apis.io/lifi/rate-limits/lifi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lifi-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lifi/errors/lifi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lifi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lifi/conventions/lifi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lifi-conventions.yml
- group: design
  href: https://artifacts.apis.io/lifi/conformance/lifi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lifi-conformance.yml
- group: design
  href: https://artifacts.apis.io/lifi/data-model/lifi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lifi-data-model.yml
- group: other
  href: https://artifacts.apis.io/lifi/overlays/lifi-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lifi-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/lifi/terms/lifi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lifi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lifi/privacy/lifi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lifi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lifi/eligibility/lifi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lifi-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lifinance/lifi-agent-skills
created: '2026-07-17'
description: LI.FI is the routing and execution layer for cross-chain liquidity, payments, swaps and yield. A single integration gives an application access to more than 100 aggregated bridges, DEXs, DEX aggregators and intent-based solvers across 58+ chains spanning EVM, Solana, Bitcoin, SUI and TRON. The LI.FI API returns an optimal route plus a ready-to-sign, unsigned transaction; the product set extends to Composer for one-click DeFi deposits across 20+ protocols, Earn for yield discovery and portfolio tracking, an intent/solver marketplace built on the Open Intents Framework, an embeddable Widget, a TypeScript SDK, a CLI and a hosted MCP server for AI agents.
finops:
- has_sources: true
  method: derived
  name: LI.FI Finops
  primary_unit: ''
  service_category: ''
  slug: lifi-finops
  template: true
image: https://docs.li.fi/logo/dark.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.li.quest over HTTP; 19 tools listed.
  name: LI.FI MCP Server
  slug: lifi
modified: '2026-10-06'
name: LI.FI
nav: Providers
network: true
overview: 'LI.FI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Advanced API, Analytics API, Chains API, and 15 more. Tagged areas include Company, Web3, Blockchain, Cross-Chain, and Bridge.


  The LI.FI catalog on APIs.io includes 1 Spectral governance ruleset.


  LI.FI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: LI.FI Plans Pricing
  plan_count: 2
  slug: lifi-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: LI.FI Rate Limits
  slug: lifi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: LI.FI API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 6
    warn: 8
  slug: lifi-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.47
  coverage:
    artifact_dirs: 38
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 58.5
    contract_governance: 18.2
    contract_quality: 55.5
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lifi/lifi-2026-07-25T225052.png
security:
- kind: authentication
  name: LI.FI Authentication
  slug: lifi-authentication
  summary_line: apiKey · 5 schemes
- kind: domain-security
  name: LI.FI Domain Security
  slug: lifi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LI.FI Vulnerability Disclosure
  slug: lifi-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: Compare multiple LI.FI routes and execute a chosen one step by step
  slug: lifi-compare-routes-and-execute
  url: https://artifacts.apis.io/lifi/skills/lifi-compare-routes-and-execute.md
- name: Execute a cross-chain token transfer with LI.FI
  slug: lifi-cross-chain-transfer
  url: https://artifacts.apis.io/lifi/skills/lifi-cross-chain-transfer.md
- name: Discover a yield vault and deposit into it with LI.FI Earn and Composer
  slug: lifi-discover-and-deposit-yield
  url: https://artifacts.apis.io/lifi/skills/lifi-discover-and-deposit-yield.md
slug: lifi
tags:
- Company
- Web3
- Blockchain
- Cross-Chain
- Bridge
- DEX Aggregation
- DeFi
- Payments
- Liquidity
- Yield
- Intents
- Agents
- Cryptocurrency
website: https://li.fi
---
