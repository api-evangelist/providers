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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Fuelmaps Agentic Access
  operation_count: 59
  slug: fuelmaps-io-agentic-access
  summary_line: 59 operations · 22 acting
api_count: 5
apis:
- description: Public remote MCP server (Streamable HTTP, no authentication) exposing read-only tools for order book snapshots and history, options ranges, market changes, liquidation and gamma levels, market snapsh
  name: Fuelmaps MCP Server
  slug: fuelmaps-mcp-server
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Chart API from Fuelmaps, for chart.
  name: Fuelmaps Chart API
  slug: fuelmaps-io-chart-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Crowd API from Fuelmaps, for crowd.
  name: Fuelmaps Crowd API
  slug: fuelmaps-io-crowd-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Daily API from Fuelmaps, for daily.
  name: Fuelmaps Daily API
  slug: fuelmaps-io-daily-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: Private live probability comparisons and stateless scoring of supplied histories. No forecast, performance certification or trading authorization is provided.
  name: Fuelmaps Forecast scorecards API
  slug: fuelmaps-io-forecast-scorecards-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Gex API from Fuelmaps, for gex.
  name: Fuelmaps Gex API
  slug: fuelmaps-io-gex-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: Aggregated positioning, open interest decomposition and depth scenarios.
  name: Fuelmaps Hyperliquid API
  slug: fuelmaps-io-hyperliquid-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: Historical statistics from authorized hourly data supplied with each request.
  name: Fuelmaps Level studies API
  slug: fuelmaps-io-level-studies-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Liquidations API from Fuelmaps, for liquidations.
  name: Fuelmaps Liquidations API
  slug: fuelmaps-io-liquidations-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Liquidity Persistence API from Fuelmaps, for liquidity persistence.
  name: Fuelmaps Liquidity Persistence API
  slug: fuelmaps-io-liquidity-persistence-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Market Changes API from Fuelmaps, for market changes.
  name: Fuelmaps Market Changes API
  slug: fuelmaps-io-market-changes-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Market Snapshot API from Fuelmaps, for market snapshot.
  name: Fuelmaps Market Snapshot API
  slug: fuelmaps-io-market-snapshot-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: Read-only access to the owner's explicitly shared Base pool changes.
  name: Fuelmaps Market Watch API
  slug: fuelmaps-io-market-watch-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: Per-key monitors for customer-supplied values and heartbeats. Poll for recent events.
  name: Fuelmaps Monitors API
  slug: fuelmaps-io-monitors-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Options Daily API from Fuelmaps, for options daily.
  name: Fuelmaps Options Daily API
  slug: fuelmaps-io-options-daily-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: Depth, imbalance and simulated sweep costs for an authorized snapshot you supply.
  name: Fuelmaps Order book stress API
  slug: fuelmaps-io-order-book-stress-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: An account pass costs 1 native USDC on Base and expires after seven days with no automatic renewal. Direct checkout requires an invoice reference and gas. Owners can instead authorize a single agent p
  name: Fuelmaps Pass API
  slug: fuelmaps-io-pass-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: Use x402 v2 exact with native USDC and an EIP-3009 authorization from a standard Base wallet. PayAI covers settlement gas. Only endpoints ending in /x402 accept PAYMENT-SIGNATURE. A 402 on other paths
  name: Fuelmaps PayAI x402 API
  slug: fuelmaps-io-payai-x402-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: Optional feedback on payment methods for the seven-day pass.
  name: Fuelmaps Payment feedback API
  slug: fuelmaps-io-payment-feedback-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: Periodic threshold alerts for Uniswap v3 pools. The owner receives alerts in the site inbox and optionally by browser push.
  name: Fuelmaps Pool alerts API
  slug: fuelmaps-io-pool-alerts-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Products API from Fuelmaps, for products.
  name: Fuelmaps Products API
  slug: fuelmaps-io-products-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Roc API from Fuelmaps, for roc.
  name: Fuelmaps Roc API
  slug: fuelmaps-io-roc-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Sessions API from Fuelmaps, for sessions.
  name: Fuelmaps Sessions API
  slug: fuelmaps-io-sessions-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The Account API from Fuelmaps, for account.
  name: Fuelmaps Account API
  slug: fuelmaps-io-account-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: Free public checks without account details.
  name: Fuelmaps Availability API
  slug: fuelmaps-io-availability-api
- baseURL: https://fuelmaps.io
  baseurl_source: declared
  description: The On Chain API from Fuelmaps, for on chain.
  name: Fuelmaps On Chain API
  slug: fuelmaps-io-on-chain-api
artifact_total: 42
common:
- group: start
  title: ''
  type: SignUp
  url: https://fuelmaps.io/ai/trade-audit/register-sample.json
- group: agent
  href: https://artifacts.apis.io/fuelmaps-io/agentic-access/fuelmaps-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fuelmaps-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fuelmaps-io/rate-limits/fuelmaps-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fuelmaps-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fuelmaps-io/plans/fuelmaps-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fuelmaps-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fuelmaps-io/rules/fuelmaps-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fuelmaps-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fuelmaps-io/json-ld/fuelmaps-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fuelmaps-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fuelmaps-io/vocabulary/fuelmaps-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fuelmaps-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fuelmaps-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fuelmaps-io/data-model/fuelmaps-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fuelmaps-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/fuelmaps-io/cli/fuelmaps-io-cli.yml
  title: ''
  type: CLI
  url: cli/fuelmaps-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/fuelmaps-io/changelog/fuelmaps-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fuelmaps-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fuelmaps-io/conventions/fuelmaps-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fuelmaps-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fuelmaps-io/conventions/fuelmaps-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fuelmaps-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fuelmaps-io/security/fuelmaps-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fuelmaps-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/fuelmaps-io/lifecycle/fuelmaps-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fuelmaps-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fuelmaps-io/errors/fuelmaps-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fuelmaps-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fuelmaps-io/conformance/fuelmaps-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fuelmaps-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fuelmaps-io/llms/fuelmaps-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fuelmaps-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fuelmaps-io/mcp/fuelmaps-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fuelmaps-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fuelmaps-io/mcp/fuelmaps-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fuelmaps-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fuelmaps-io/well-known/fuelmaps-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fuelmaps-io-security.txt
- group: agent
  href: https://artifacts.apis.io/fuelmaps-io/well-known/fuelmaps-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fuelmaps-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fuelmaps-io/hosts/fuelmaps-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fuelmaps-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fuelmaps-io/integrations/fuelmaps-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fuelmaps-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fuelmaps-io/vendors/fuelmaps-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fuelmaps-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fuelmaps-io/authentication/fuelmaps-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fuelmaps-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fuelmaps-io/security/fuelmaps-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fuelmaps-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fuelmaps-io/security/fuelmaps-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fuelmaps-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fuelmaps.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fuelmaps.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://fuelmaps.io/.well-known/openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fuelmaps.io/ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fuelmaps.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fuelmaps.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://fuelmaps.io/ai/automation/
- group: auth
  title: ''
  type: Authentication
  url: https://fuelmaps.io/auth.md
- group: company
  title: ''
  type: About
  url: https://fuelmaps.io/about/
- group: company
  title: ''
  type: Blog
  url: https://fuelmaps.io/daily/
- group: start
  title: ''
  type: GettingStarted
  url: https://fuelmaps.io/learn/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://fuelmaps.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fuelmaps.io/privacy/
created: '2026-12-25'
description: 'Fuelmaps (fuelmaps.io) publishes crypto derivatives and market-structure data: order book depth and bid share, estimated liquidation levels, options gamma (GEX), max pain and skew, trading sessions, on-chain DEX liquidity on Ethereum, Base, Solana and Hyperliquid, and Polymarket odds for BTC, ETH, SOL, XRP, HYPE and AVAX. Public market data is free, anonymous and read-only over HTTP GET and a public remote MCP server; a private automation API for alerts, monitors, forecasts and analysis reports is unlocked with an owner-issued Bearer key and a 24-hour trial or a 1 USDC weekly pass paid on Base, with single reports sold per call over x402.'
image: https://fuelmaps.io/icon-512.png
json_schemas:
- name: GammaInput
  property_count: 3
  slug: fuelmaps-io-gamma-input
- name: GammaReport
  property_count: 2
  slug: fuelmaps-io-gamma-report
- name: IntelligenceInput
  property_count: 5
  slug: fuelmaps-io-intelligence-input
- name: LiquidityReport
  property_count: 2
  slug: fuelmaps-io-liquidity-report
- name: OptionsReport
  property_count: 2
  slug: fuelmaps-io-options-report
- name: Status
  property_count: 6
  slug: fuelmaps-io-status
- name: YesterdaySessionShiftReport
  property_count: 15
  slug: fuelmaps-io-yesterday-session-shift-report
jsonld:
- class_count: 120
  name: Fuelmaps Io Context
  property_count: 434
  slug: fuelmaps-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at fuelmaps.io; 13 tools listed.
  name: Fuelmaps MCP Server
  slug: fuelmaps
modified: '2026-12-25'
name: Fuelmaps
nav: Providers
network: true
overview: 'Fuelmaps publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Chart API, Crowd API, Daily API, and 23 more. Tagged areas include Company, Cryptocurrency, Market Data, Derivatives, and Liquidations.


  The Fuelmaps catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fuelmaps'' developer surface includes signup flow, CLI, changelog, authentication, documentation, API reference, pricing, and 34 more developer resources.'
plans:
- name: Fuelmaps Plans Pricing
  plan_count: 4
  slug: fuelmaps-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 6
  name: Fuelmaps Rate Limits
  slug: fuelmaps-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Fuelmaps API Rules
  rule_count: 59
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 14
  slug: fuelmaps-io-rules
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.47
      facet: regulatory
      mean: 20.6
      score: 43.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.23
  coverage:
    artifact_dirs: 26
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 67.4
    discoverability: 90.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fuelmaps Authentication
  slug: fuelmaps-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fuelmaps Domain Security
  slug: fuelmaps-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fuelmaps Vulnerability Disclosure
  slug: fuelmaps-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fuelmaps-io
tags:
- Company
- Cryptocurrency
- Market Data
- Derivatives
- Liquidations
- Options
- Order Book
- MCP
- x402
- Analytics
website: https://fuelmaps.io/
---
