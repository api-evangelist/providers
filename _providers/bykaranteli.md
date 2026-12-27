---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ByKaranteli Agentic Access
  operation_count: 85
  slug: bykaranteli-agentic-access
  summary_line: 85 operations
api_count: 1
apis:
- baseURL: https://bykaranteli.com
  baseurl_source: spec
  description: Per-call priced history and depth endpoints, settled in USDC over the x402 protocol on Solana and Base mainnet through the Coinbase CDP facilitator. 13 priced endpoints plus the free catalog at /api/x
  name: ByKaranteli X402 API
  phrasing_intents:
  - id: x402Catalog
    intent: List the paid X402 endpoints
    question: Which paid endpoints does the X402 data catalog list?
  - id: liqmap-levels
    intent: Get the liquidation map for a perp
    question: Which liquidation map shows the largest liquidation prints across exchanges?
  - id: options-flow
    intent: Get BTC or ETH options tape depth
    question: Where is the recorded Deribit and OKX BTC options tape depth?
  - id: flow-vpin
    intent: Get token VPIN history
    question: What is the VPIN history for a token over the past 90 days?
  - id: cot-history
    intent: Get CFTC Commitments of Traders history
    question: Where is the CFTC Commitments of Traders history for crypto futures?
  - id: liquidations-raw
    intent: Get individual liquidation events
    question: Can I pull every individual liquidation event we recorded?
  - id: liquidation-leaderboard-history
    intent: Get the largest liquidation prints per day
    question: Which single liquidation print was the largest each day?
  - id: networks-history
    intent: Get asset network history across venues
    question: Where is the full history of every asset and network row we record?
  phrasing_ops: 36
  slug: bykaranteli-x402-api
- baseURL: https://bykaranteli.com
  baseurl_source: declared
  description: 'The free, no-key public REST surface — 10 endpoints under /api/v1/public/ described by the provider''s own self-describing manifest, plus the /api/public/ index endpoints. Verified 2026-08-11: unauthen'
  name: ByKaranteli Public API
  phrasing_intents:
  - id: getApiPublicIndices
    intent: Get fear, greed, BTC dominance and altseason
    question: How fearful or greedy are crypto traders right now?
  - id: getApiPublicEuphoria
    intent: Get the retail euphoria index
    question: How euphoric are retail traders on Binance right now?
  - id: getApiPublicHeatmap
    intent: Get the Binance funding rate heatmap
    question: What are the funding rates on Binance USDT-margined perps?
  - id: getApiPublicFundingArb
    intent: Get cross-exchange funding spreads
    question: Can I find funding arbitrage opportunities between exchanges?
  - id: getApiPublicPressure
    intent: Get long/short pressure scores
    question: How much long or short pressure is building on each perp?
  - id: getApiPublicPressureBySymbol
    intent: Get pressure for one perp
    question: What is the long/short pressure on Bitcoin perps?
  - id: getApiPublicOi
    intent: Get the open interest board
    question: What is the 5-minute open interest on tracked perps?
  - id: getApiPublicTopMovers
    intent: Get the top 24-hour movers
    question: Which perps had the biggest OI moves in the last 24 hours?
  phrasing_ops: 68
  slug: bykaranteli-public-api
- baseURL: https://bykaranteli.com
  baseurl_source: declared
  description: The Series API from ByKaranteli — 2 operation(s) for series.
  name: ByKaranteli Series API
  phrasing_intents:
  - id: getApiSeriesMetrics
    intent: List the metric keys behind the series
    question: What metric keys does the /api/series endpoint return?
  - id: getApiSeries
    intent: Get a recorded time series
    question: How do I get a price series for a symbol over a period?
  phrasing_ops: 2
  slug: bykaranteli-series-api
- baseURL: https://bykaranteli.com
  baseurl_source: declared
  description: The Usage API from ByKaranteli — 1 operation(s) for usage.
  name: ByKaranteli Usage API
  phrasing_intents:
  - id: getApiV1Usage
    intent: Check my usage plan and quota
    question: Which plan is my API key on and how much of my monthly quota have I used?
  phrasing_ops: 1
  slug: bykaranteli-usage-api
artifact_total: 25
collections:
- collection_type: open
  name: ByKaranteli crypto derivatives data X402 API
  slug: open-bykaranteli-x402-api
common:
- group: other
  href: https://artifacts.apis.io/bykaranteli/capabilities/bykaranteli-capability-edges.yml
  title: ByKaranteli Business Capability Map
  type: CapabilityMap
  url: capabilities/bykaranteli-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/bykaranteli/plans/bykaranteli-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bykaranteli-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/bykaranteli/plans/bykaranteli-plans.yml
  title: ''
  type: Plans
  url: plans/bykaranteli-plans.yml
- group: operate
  href: https://artifacts.apis.io/bykaranteli/rate-limits/bykaranteli-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bykaranteli-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bykaranteli/finops/bykaranteli-finops.yml
  title: ''
  type: FinOps
  url: finops/bykaranteli-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://bykaranteli.com/pricing
- group: company
  title: ''
  type: BlogRSS
  url: https://bykaranteli.com/feed.xml
- group: other
  title: ''
  type: APIsJSON
  url: https://bykaranteli.com/apis.json
- group: other
  title: ''
  type: APIsJSON
  url: https://bykaranteli.com/.well-known/apis.json
- group: design
  href: https://artifacts.apis.io/bykaranteli/rules/bykaranteli-rules.yml
  title: ''
  type: Spectral
  url: rules/bykaranteli-rules.yml
- group: other
  href: https://artifacts.apis.io/bykaranteli/a2a/bykaranteli-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bykaranteli-a2a.yml
- group: other
  href: https://artifacts.apis.io/bykaranteli/hosts/bykaranteli-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bykaranteli-hosts.yml
- group: other
  href: https://artifacts.apis.io/bykaranteli/vendors/bykaranteli-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bykaranteli-vendors.yml
- group: build
  href: https://artifacts.apis.io/bykaranteli/packages/bykaranteli-packages.yml
  title: ''
  type: SDKs
  url: packages/bykaranteli-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bykaranteli.com/terms
- group: auth
  title: ''
  type: Security
  url: https://bykaranteli.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bykaranteli.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://bykaranteli.com/newsroom
- group: auth
  href: https://artifacts.apis.io/bykaranteli/security/bykaranteli-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bykaranteli-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.bykaranteli.com/
- group: commercial
  href: https://artifacts.apis.io/bykaranteli/terms/bykaranteli-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bykaranteli-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bykaranteli/privacy/bykaranteli-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bykaranteli-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bykaranteli/eligibility/bykaranteli-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bykaranteli-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bykaranteli/ai-preferences/bykaranteli-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bykaranteli-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bykaranteli/data-license/bykaranteli-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bykaranteli-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bykaranteli.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.bykaranteli.com/.well-known/agent-skills/index.json
- group: agent
  href: https://artifacts.apis.io/bykaranteli/mcp/bykaranteli-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bykaranteli-mcp.yml
- group: docs
  title: ''
  type: Documentation
  url: https://bykaranteli.com/developers
- group: agent
  href: https://artifacts.apis.io/bykaranteli/agentic-access/bykaranteli-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bykaranteli-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bykaranteli/security/bykaranteli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bykaranteli-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bykaranteli.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://bykaranteli.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://bykaranteli.com/guide
- group: operate
  title: ''
  type: Support
  url: https://t.me/bykaranteli_com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bykarantelicom
- group: commercial
  title: ''
  type: Pricing
  url: https://bykaranteli.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://bykaranteli.com/register
- group: start
  title: ''
  type: Login
  url: https://bykaranteli.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://bykaranteli.com/status
- group: operate
  href: https://artifacts.apis.io/bykaranteli/changelog/bykaranteli-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bykaranteli-changelog.yml
- group: design
  href: https://artifacts.apis.io/bykaranteli/lifecycle/bykaranteli-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bykaranteli-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/bykaranteli/authentication/bykaranteli-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bykaranteli-authentication.yml
- group: design
  href: https://artifacts.apis.io/bykaranteli/conventions/bykaranteli-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bykaranteli-conventions.yml
- group: design
  href: https://artifacts.apis.io/bykaranteli/errors/bykaranteli-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bykaranteli-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/bykaranteli/rate-limits/bykaranteli-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bykaranteli-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bykaranteli/plans/bykaranteli-plans.yml
  title: ''
  type: Plans
  url: plans/bykaranteli-plans.yml
- group: commercial
  href: https://artifacts.apis.io/bykaranteli/finops/bykaranteli-finops.yml
  title: ''
  type: FinOps
  url: finops/bykaranteli-finops.yml
- group: build
  href: https://artifacts.apis.io/bykaranteli/packages/bykaranteli-packages.yml
  title: ''
  type: Packages
  url: packages/bykaranteli-packages.yml
- group: design
  href: https://artifacts.apis.io/bykaranteli/conformance/bykaranteli-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bykaranteli-conformance.yml
- group: design
  href: https://artifacts.apis.io/bykaranteli/vocabulary/bykaranteli-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bykaranteli-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bykaranteli/components/bykaranteli-components.yml
  title: ''
  type: Components
  url: components/bykaranteli-components.yml
- group: agent
  href: https://artifacts.apis.io/bykaranteli/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-08-09'
description: A crypto-derivatives market-structure data platform. Its REST API, which takes a free bearer key from a verified account, surfaces funding rates/arbitrage, open interest, liquidation maps, options (Deribit), ETF flows, order-flow toxicity (VPIN), Coinbase premium, CFTC COT positioning, and Fear & Greed / BTC-dominance indices. It also offers a hosted MCP server, x402 agent-payment endpoints, and CC0 datasets.
examples:
- key_count: 6
  name: ByKaranteli Public Indices
  slug: bykaranteli-public-indices
- key_count: 3
  name: ByKaranteli Public Pressure
  slug: bykaranteli-public-pressure
- key_count: 8
  name: ByKaranteli Public Recent
  slug: bykaranteli-public-recent
- key_count: 4
  name: ByKaranteli V1 Health
  slug: bykaranteli-v1-health
- key_count: 10
  name: ByKaranteli V1 Leaderboard
  slug: bykaranteli-v1-leaderboard
- key_count: 5
  name: ByKaranteli X402 Payment Required
  slug: bykaranteli-x402-payment-required
finops:
- has_sources: true
  method: searched
  name: ByKaranteli Finops
  primary_unit: ''
  service_category: ''
  slug: bykaranteli-finops
  template: false
image: https://bykaranteli.com/brand/icon-192.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bykaranteli.com over HTTP; 20 tools listed.
  name: ByKaranteli MCP Server
  slug: bykaranteli
modified: '2026-10-06'
name: ByKaranteli
nav: Providers
network: true
overview: 'ByKaranteli publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including X402 API, Public API, Series API, and 1 more. Tagged areas include Cryptocurrency, Crypto Derivatives, Market Data, Funding Rates, and Open Interest.


  The ByKaranteli catalog on APIs.io includes 1 Spectral governance ruleset.


  ByKaranteli''s developer surface includes pricing, documentation, API reference, getting-started guide, support, signup flow, changelog, and 46 more developer resources.'
plans:
- name: ByKaranteli Plans Pricing
  plan_count: 12
  slug: bykaranteli-plans-pricing
- name: ByKaranteli Plans
  plan_count: 5
  slug: bykaranteli-plans
- name: ByKaranteli Price Estimates
  plan_count: 0
  slug: bykaranteli-price-estimates
random_paper: 14
rate_limits:
- limit_count: 2
  name: ByKaranteli Rate Limits
  slug: bykaranteli-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: ByKaranteli API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: bykaranteli-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 20.6
      score: 37.7
      weight: 0.15
    base: 63.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.49
  coverage:
    artifact_dirs: 43
    catalog_earned: 61.5
    catalog_earned_first_party: 25.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 33.3
    contract_quality: 66.5
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 37.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bykaranteli/bykaranteli-2026-08-17T080800.png
security:
- kind: authentication
  name: ByKaranteli Authentication
  slug: bykaranteli-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: ByKaranteli Domain Security
  slug: bykaranteli-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ByKaranteli Vulnerability Disclosure
  slug: bykaranteli-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: bykaranteli-funding-carry-scan
  slug: bykaranteli-funding-carry-scan
  url: https://artifacts.apis.io/bykaranteli/skills/bykaranteli-funding-carry-scan.md
- name: bykaranteli-liquidation-forensics
  slug: bykaranteli-liquidation-forensics
  url: https://artifacts.apis.io/bykaranteli/skills/bykaranteli-liquidation-forensics.md
- name: bykaranteli-x402-pay-per-call
  slug: bykaranteli-x402-pay-per-call
  url: https://artifacts.apis.io/bykaranteli/skills/bykaranteli-x402-pay-per-call.md
slug: bykaranteli
tags:
- Cryptocurrency
- Crypto Derivatives
- Market Data
- Funding Rates
- Open Interest
- Liquidations
- Options
- ETF Flows
- Financial Data
- MCP
- x402
- Agents
website: https://www.bykaranteli.com/
---
