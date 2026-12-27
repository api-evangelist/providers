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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: TAAPI.IO Agentic Access
  operation_count: 268
  slug: taapi-io-agentic-access
  summary_line: 268 operations · 3 acting
api_count: 1
apis:
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Cycle indicators
  name: TAAPI.IO Cycle API
  slug: taapi-io-cycle-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Divergence indicators
  name: TAAPI.IO Divergence API
  slug: taapi-io-divergence-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Calculate technical indicators — either one indicator per request (Single) or multiple indicators across multiple assets in a single round-trip (Bulk).
  name: TAAPI.IO Indicator Calls API
  slug: taapi-io-indicator-calls-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Calculate indicators over a list of provided candles instead of fetching them from an exchange. You must provide your own OHLCV data.
  name: TAAPI.IO Manual Candles API
  slug: taapi-io-manual-candles-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Raw OHLCV (Open, High, Low, Close, Volume) candle data from supported exchanges and markets.
  name: TAAPI.IO Market Data API
  slug: taapi-io-market-data-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Market Structure indicators
  name: TAAPI.IO Market Structure API
  slug: taapi-io-market-structure-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Math indicators
  name: TAAPI.IO Math API
  slug: taapi-io-math-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Momentum indicators
  name: TAAPI.IO Momentum API
  slug: taapi-io-momentum-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Pattern Recognition - Advanced indicators
  name: TAAPI.IO Pattern Recognition - Advanced API
  slug: taapi-io-pattern-recognition-advanced-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Pattern Recognition - Simple indicators
  name: TAAPI.IO Pattern Recognition - Simple API
  slug: taapi-io-pattern-recognition-simple-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Endpoints to discover available exchanges and supported market symbols.
  name: TAAPI.IO Reference Data API
  slug: taapi-io-reference-data-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Statistics indicators
  name: TAAPI.IO Statistics API
  slug: taapi-io-statistics-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Trend indicators
  name: TAAPI.IO Trend API
  slug: taapi-io-trend-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Volatility indicators
  name: TAAPI.IO Volatility API
  slug: taapi-io-volatility-api
- baseURL: https://v2.taapi.io
  baseurl_source: declared
  description: Volume indicators
  name: TAAPI.IO Volume API
  slug: taapi-io-volume-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/taapi-io/capabilities/taapi-io-capability-edges.yml
  title: TAAPI.IO Business Capability Map
  type: CapabilityMap
  url: capabilities/taapi-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/taapi-io/agentic-access/taapi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taapi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/taapi-io/rate-limits/taapi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/taapi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/taapi-io/plans/taapi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taapi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/taapi-io/rules/taapi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/taapi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/taapi-io/json-ld/taapi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taapi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/taapi-io/vocabulary/taapi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taapi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/taapi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/taapi-io/data-model/taapi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taapi-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/taapi-io/authentication/taapi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taapi-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/taapi-io/errors/taapi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taapi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taapi-io/conformance/taapi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taapi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taapi-io/llms/taapi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taapi-io-llms.txt
- group: other
  href: https://artifacts.apis.io/taapi-io/hosts/taapi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taapi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/taapi-io/vendors/taapi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taapi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/taapi-io/packages/taapi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/taapi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/taapi-io/packages/taapi-io-packages.yml
  title: ''
  type: Packages
  url: packages/taapi-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.taapi.io/
- group: auth
  href: https://artifacts.apis.io/taapi-io/security/taapi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taapi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://taapi.io/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://taapi.io/documentation/openapi/
- group: start
  title: ''
  type: GettingStarted
  url: https://taapi.io/documentation/
- group: operate
  title: ''
  type: Support
  url: https://taapi.io/contact/
- group: company
  title: ''
  type: Blog
  url: https://taapi.io/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://taapi.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taapi.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taapi.io/privacy-policy/
created: '2026-11-11'
description: TAAPI.IO provides a comprehensive Technical Analysis Indicators API for crypto and US stocks, offering over 250 indicators, real‑time OHLCV candles, and chart pattern detection. The service supports REST and WebSocket endpoints, multiple exchanges (Binance, Bybit, Kraken, Gate.io) and US equities, with high uptime, global usage, and no credit‑card required to start. It targets developers building trading bots, analytics platforms, and financial applications.
image: https://taapi.io/assets/images/og-default.png
json_schemas:
- name: Candle
  property_count: 7
  slug: taapi-io-candle
- name: PendingResponse
  property_count: 2
  slug: taapi-io-pending-response
jsonld:
- class_count: 3
  name: Taapi Io Context
  property_count: 10
  slug: taapi-io-context
layout: provider
modified: '2026-11-11'
name: TAAPI.IO
nav: Providers
network: true
overview: 'TAAPI.IO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Cycle API, Divergence API, Indicator Calls API, and 12 more. Tagged areas include Company, Finance, Cryptocurrency, and Technical Analysis.


  The TAAPI.IO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TAAPI.IO''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: TAAPI.IO Plans Pricing
  plan_count: 4
  slug: taapi-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: TAAPI.IO Rate Limits
  slug: taapi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: TAAPI.IO API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 12
  slug: taapi-io-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.9
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 24.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 55.2
    discoverability: 64.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TAAPI.IO Authentication
  slug: taapi-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TAAPI.IO Domain Security
  slug: taapi-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: taapi-io-manual-candles-upload
  slug: taapi-io-manual-candles-upload
  url: https://artifacts.apis.io/taapi-io/skills/taapi-io-manual-candles-upload.md
slug: taapi-io
tags:
- Company
- Finance
- Cryptocurrency
- Technical Analysis
website: https://taapi.io/
---
