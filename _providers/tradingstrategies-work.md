---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Backtesting Arena Agentic Access
  operation_count: 140
  slug: tradingstrategies-work-agentic-access
  summary_line: 140 operations · 19 acting
api_count: 1
apis:
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Pay-per-call USDC endpoints for autonomous AI agents. HTTP 402 + EIP-3009 wallet signature. No account, no API key. 28 endpoints from $0.01 (snapshots) to $0.50 (universe-express), settled on Base via
  name: Backtesting Arena Agent (x402) API
  slug: tradingstrategies-work-agent-x402-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: 'CoinGecko Top-200 ranked daily by 3 factor groups: Mean-Reversion (A), Tokenomics (B), Market-Structure (C). Composite 33/33/33. Backtest-Lite validation (bi-weekly basket vs BTC). Free ≤10 / Pro ≤50 '
  name: Backtesting Arena Altcoin Screener API
  slug: tradingstrategies-work-altcoin-screener-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Read your own backtests + shared public ones. Trigger new sync backtests (single + grid + compare). [API Pro tier and up]
  name: Backtesting Arena Backtests API
  slug: tradingstrategies-work-backtests-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: 21 editorial Bitcoin chart indicators (Mayer, MVRV, NUPL, SOPR, Puell, etc.) with methodology docs.
  name: Backtesting Arena Bitcoin Charts API
  slug: tradingstrategies-work-bitcoin-charts-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Asynchronous PDF + Excel reports. Quote → Stripe checkout (Web) → poll status → download. [API Pro tier and up]
  name: Backtesting Arena Custom Reports API
  slug: tradingstrategies-work-custom-reports-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: 'Public transparency tooling: drift log between our two on-chain data sources (BRK vs bgeometrics).'
  name: Backtesting Arena Data Quality API
  slug: tradingstrategies-work-data-quality-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Historical time-series for the 5 daily-snapshot indicators. Tier-staggered range cap (30d Free, 365d Pro, 3650d Power).
  name: Backtesting Arena History API
  slug: tradingstrategies-work-history-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Aggregated cross-asset / cross-strategy analyses. Top-10 in Free, full matrix in Pro.
  name: Backtesting Arena Insights API
  slug: tradingstrategies-work-insights-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Versioned, explainable Knowledge Objects (Market-Intelligence-Platform). ONE generic endpoint covers all types (market_regime, …). Each object carries payload + explanation (factors/weights/confidence
  name: Backtesting Arena Knowledge API
  slug: tradingstrategies-work-knowledge-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Polling + Webhook-Push notifications for state changes (Signal-Alert, Cycle-Band, Pulse-Score, Bullmarket-Stage). [API Pro tier and up — 3 active for Pro, 20 for Power]
  name: Backtesting Arena Live Subscriptions API
  slug: tradingstrategies-work-live-subscriptions-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Daily Macro Regime snapshot — 18 components in 6 tiers (Liquidity / FCI / Risk Appetite / Crypto / Cycle / Inflation) synthesized into composite + 2D-matrix quadrant. FRED-sourced. [Free tier]
  name: Backtesting Arena Macro API
  slug: tradingstrategies-work-macro-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: API self-description + per-caller usage stats. /info works without auth; /usage requires Bearer (Free tier).
  name: Backtesting Arena Meta API
  slug: tradingstrategies-work-meta-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: The On-Chain API from Backtesting Arena — 2 operation(s) for on-chain.
  name: Backtesting Arena On Chain API
  slug: tradingstrategies-work-on-chain-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: BRK (Bitcoin Research Kit) raw on-chain series. Full history from 2009-01-03 — MVRV, Realized Price, SOPR, NUPL, address-supply cohorts, mining metrics.
  name: Backtesting Arena On-Chain Series API
  slug: tradingstrategies-work-on-chain-series-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: 'Single source of truth for term definitions (regime, liquidity, cycle, altcoin_season, …). Each term: definition (EN/DE) + calculation + unit + source + version. Resolves the onto:<term>@<version> ref'
  name: Backtesting Arena Ontology API
  slug: tradingstrategies-work-ontology-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Unauthenticated endpoints supporting the public UI. Fair-use rate-limit via server-side caching. No tier-gating.
  name: Backtesting Arena Public API
  slug: tradingstrategies-work-public-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Live signal status (BUY/SELL/no-signal) for any strategy on any pair on any timeframe. Computed daily by the platform.
  name: Backtesting Arena Signals API
  slug: tradingstrategies-work-signals-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Daily latest values for the 8 cycle / sentiment indicators (Arena Pulse, BTC Cycle, F&G, etc.). [Free tier]
  name: Backtesting Arena Snapshots API
  slug: tradingstrategies-work-snapshots-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: 'Static metadata: 23 strategies, asset universes, supported asset classes. Use before triggering backtests.'
  name: Backtesting Arena Strategy Catalog API
  slug: tradingstrategies-work-strategy-catalog-api
- baseURL: https://tradingstrategies.work
  baseurl_source: declared
  description: Live ATR volatility phase snapshots (low/normal/high/expansion) for 30 assets daily + phase-aware strategy recommendations (top-3 by win-rate in current phase). Phase Snapshots = Free. Recommendations
  name: Backtesting Arena Volatility API
  slug: tradingstrategies-work-volatility-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/tradingstrategies-work/agentic-access/tradingstrategies-work-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tradingstrategies-work-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tradingstrategies-work/plans/tradingstrategies-work-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradingstrategies-work-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tradingstrategies-work/rules/tradingstrategies-work-rules.yml
  title: ''
  type: Spectral
  url: rules/tradingstrategies-work-rules.yml
- group: design
  href: https://artifacts.apis.io/tradingstrategies-work/json-ld/tradingstrategies-work-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tradingstrategies-work-context.jsonld
- group: design
  href: https://artifacts.apis.io/tradingstrategies-work/vocabulary/tradingstrategies-work-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tradingstrategies-work-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tradingstrategies-work/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tradingstrategies-work/data-model/tradingstrategies-work-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tradingstrategies-work-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tradingstrategies-work/security/tradingstrategies-work-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tradingstrategies-work-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/tradingstrategies-work/errors/tradingstrategies-work-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tradingstrategies-work-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tradingstrategies-work/conformance/tradingstrategies-work-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tradingstrategies-work-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tradingstrategies-work/llms/tradingstrategies-work-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradingstrategies-work-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradingstrategies-work/mcp/tradingstrategies-work-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tradingstrategies-work-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tradingstrategies-work/well-known/tradingstrategies-work-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tradingstrategies-work-security.txt
- group: agent
  href: https://artifacts.apis.io/tradingstrategies-work/well-known/tradingstrategies-work-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradingstrategies-work-well-known.yml
- group: other
  href: https://artifacts.apis.io/tradingstrategies-work/hosts/tradingstrategies-work-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradingstrategies-work-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradingstrategies-work/vendors/tradingstrategies-work-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradingstrategies-work-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tradingstrategies-work/authentication/tradingstrategies-work-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tradingstrategies-work-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tradingstrategies-work/security/tradingstrategies-work-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tradingstrategies-work-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tradingstrategies-work/security/tradingstrategies-work-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradingstrategies-work-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradingstrategies.work/
created: '2026-11-26'
description: Backtesting Arena provides a platform to backtest systematic trading strategies on cryptocurrency markets using real market data. Users can test indicators, strategies, and on‑chain analytics without coding, starting for free. The service aims to help traders validate ideas before spending on indicators, offering explainable Bitcoin cycles, macro‑regime analysis, and a suite of technical tools.
image: https://tradingstrategies.work/og/site.png
json_schemas:
- name: ArenaPulseSnapshot
  property_count: 12
  slug: tradingstrategies-work-arena-pulse-snapshot
- name: BtcCycleTimelineResponse
  property_count: 14
  slug: tradingstrategies-work-btc-cycle-timeline-response
- name: HistoryResponse
  property_count: 5
  slug: tradingstrategies-work-history-response
- name: LiveSubscription
  property_count: 11
  slug: tradingstrategies-work-live-subscription
- name: SubscriptionUpdate
  property_count: 5
  slug: tradingstrategies-work-subscription-update
- name: TierEnum
  property_count: 0
  slug: tradingstrategies-work-tier-enum
jsonld:
- class_count: 8
  name: Tradingstrategies Work Context
  property_count: 49
  slug: tradingstrategies-work-context
layout: provider
mcp_servers:
- description: Remote MCP server at tradingstrategies.work.
  name: Backtesting Arena MCP Server
  slug: tradingstrategies-work-mcp-yml
modified: '2026-11-26'
name: Backtesting Arena
nav: Providers
network: true
overview: 'Backtesting Arena publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Agent (x402) API, Altcoin Screener API, Backtests API, and 17 more. Tagged areas include Finance, Cryptocurrency, Backtesting, Trading, and Platform.


  The Backtesting Arena catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Backtesting Arena''s developer surface includes authentication and 19 more developer resources.'
plans:
- name: Backtesting Arena Plans Pricing
  plan_count: 2
  slug: tradingstrategies-work-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Backtesting Arena API Rules
  rule_count: 68
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 10
  slug: tradingstrategies-work-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 20.6
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.58
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 13.4
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 5.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Backtesting Arena Authentication
  slug: tradingstrategies-work-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Backtesting Arena Domain Security
  slug: tradingstrategies-work-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Backtesting Arena Vulnerability Disclosure
  slug: tradingstrategies-work-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: backtest-run
  slug: tradingstrategies-work-backtest-run
  url: https://artifacts.apis.io/tradingstrategies-work/skills/tradingstrategies-work-backtest-run.md
slug: tradingstrategies-work
tags:
- Finance
- Cryptocurrency
- Backtesting
- Trading
- Platform
website: https://tradingstrategies.work/
---
