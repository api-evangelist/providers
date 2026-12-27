---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Normalized cryptocurrency market data covering more than 350 exchanges and 28,000+ assets. Provides trades, quotes, order books, OHLCV time series, exchange rates, and derivatives metrics (funding rat
  name: CoinAPI Market Data API
  slug: market-data-api
- description: CoinAPI's Execution Management System (EMS) is a unified, multi-exchange crypto trading API that lets institutional traders, market makers, and builders place, modify, and cancel orders across many co
  name: CoinAPI EMS Trading API
  slug: ems-trading-api
- description: The Indexes API aggregates data from many exchanges to compute reference rates and benchmark indexes that summarize broad market conditions for a given asset. Useful for derivatives settlement, NAV co
  name: CoinAPI Indexes API
  slug: indexes-api
artifact_total: 9
asyncapis:
- description: Real-time cryptocurrency market data streaming over WebSocket using a Subscribe-Publish model. After establishing the WebSocket connection the client sends a `hello` (or `subscribe`) message containin
  name: CoinAPI Market Data WebSocket API
  slug: coinapi-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/coinapi/plans/coinapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coinapi/rate-limits/coinapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coinapi/finops/coinapi-finops.yml
  title: ''
  type: FinOps
  url: finops/coinapi-finops.yml
- group: auth
  href: https://artifacts.apis.io/coinapi/security/coinapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinapi-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coinapi
- group: company
  title: ''
  type: Website
  url: https://www.coinapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coinapi.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coinapi.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.coinapi.io/general/changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coinapi.io/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/coinapi
- group: company
  title: ''
  type: Blog
  url: https://www.coinapi.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coinapi.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coinapi.io/terms-of-service
- group: agent
  title: ''
  type: LlmsText
  url: https://www.coinapi.io/llms.txt
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.coinapi.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://coinapi.io/.well-known/agent-skills/index.json
created: '2025-03-01'
description: CoinAPI is a financial data and execution platform delivering normalized real-time and historical cryptocurrency market data and trade execution across more than 350 exchanges. Its product family covers a Market Data API (REST, WebSocket, FIX, and flat-file S3 delivery) for trades, quotes, order books, OHLCV, exchange rates, and derivatives metrics; an EMS Trading API (Execution Management System) that lets users place, manage, and route orders across multiple venues through one normalized REST/WebSocket/FIX interface; and Index and Metrics APIs that aggregate cross-exchange data into reference indexes and risk metrics. FIX endpoints (fix.coinapi.io) use GeoDNS to route to the nearest datacenter for low-latency connectivity.
finops:
- has_sources: false
  method: generated
  name: CoinAPI Finops
  primary_unit: request
  service_category: API
  slug: coinapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coinapi.png
layout: provider
modified: '2026-05-29'
name: CoinAPI
nav: Providers
network: true
overview: 'CoinAPI is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Market Data API, and 2 more. Tagged areas include Blockchain, Crypto Indexes, Crypto Metrics, Cryptocurrency, and EMS.


  The CoinAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CoinAPI''s developer surface includes documentation, pricing, changelog, GitHub presence, engineering blog, and 12 more developer resources.'
plans:
- name: CoinAPI Plans Pricing
  plan_count: 3
  slug: coinapi-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: CoinAPI Rate Limits
  slug: coinapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: CoinAPI — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: coinapi-asyncapi-spectral-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    base: 24.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.59
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 40.6
    developer_ergonomics: 8.6
    discoverability: 69.6
    operational_transparency: 23.8
  previous_composite: 22.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coinapi/coinapi-2026-06-20T174721.png
security:
- kind: domain-security
  name: CoinAPI Domain Security
  slug: coinapi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: coinapi
tags:
- Blockchain
- Crypto Indexes
- Crypto Metrics
- Cryptocurrency
- EMS
- Execution Management
- FIX
- Market Data
- Order Book
- REST
- WebSocket
- Real-Time
website: https://www.coinapi.io/
---
