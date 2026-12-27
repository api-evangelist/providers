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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API for prediction market data across Kalshi and Polymarket: full-text search over markets, events, and series; historical orderbook snapshots, top-of-book timeseries, trades, and OHLCV bars; wha'
  name: Oddpool API
  slug: oddpool-api
- baseURL: wss://feeds.oddpool.com/ws
  baseurl_source: declared
  description: Single-connection WebSocket streaming real-time, normalized cross-venue prediction market data (dist, book, trade, and snapshot channels) for macro economic events and crypto (BTC/ETH) markets enriche
  name: Oddpool WebSocket Feeds
  slug: oddpool-websocket-feeds
artifact_total: 5
asyncapis:
- description: Single-connection WebSocket streaming real-time, normalized cross-venue prediction market data from Kalshi and Polymarket. Data is addressed by what (event_key / outcome) not where (venue). Four chann
  name: Oddpool WebSocket Feeds
  slug: oddpool-feeds-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://www.oddpool.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.oddpool.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oddpool.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oddpool.com/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oddpool.com/index.md
- group: commercial
  title: ''
  type: Pricing
  url: https://oddpool.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://oddpool.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oddpool.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oddpool.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://cal.com/team/oddpool/30-minute-meeting
- group: agent
  href: https://artifacts.apis.io/oddpool/llms/oddpool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oddpool-llms.txt
- group: auth
  href: https://artifacts.apis.io/oddpool/authentication/oddpool-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oddpool-authentication.yml
- group: design
  href: https://artifacts.apis.io/oddpool/conventions/oddpool-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oddpool-conventions.yml
- group: design
  href: https://artifacts.apis.io/oddpool/errors/oddpool-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oddpool-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oddpool/data-model/oddpool-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oddpool-data-model.yml
- group: design
  href: https://artifacts.apis.io/oddpool/conformance/oddpool-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oddpool-conformance.yml
- group: design
  href: https://artifacts.apis.io/oddpool/lifecycle/oddpool-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oddpool-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/oddpool/mcp/oddpool-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/oddpool-mcp.yml
- group: docs
  href: https://artifacts.apis.io/oddpool/asyncapi/oddpool-feeds-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/oddpool-feeds-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/oddpool/asyncapi/oddpool-feeds-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/oddpool-feeds-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/oddpool/security/oddpool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oddpool-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/oddpool/terms/oddpool-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oddpool-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oddpool/privacy/oddpool-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oddpool-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oddpool/eligibility/oddpool-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oddpool-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oddpool/ai-preferences/oddpool-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oddpool-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oddpool/data-license/oddpool-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oddpool-data-license.yml
created: '2026-07-17'
description: Oddpool is an institutional-grade data platform for prediction markets, offering unified access to market data across Kalshi and Polymarket through a single REST API and WebSocket feed. It describes itself as "the search engine for prediction markets," normalizing hundreds of thousands of markets into a common model so quant funds, trading desks, and prosumer traders can search markets and events, pull tick-level historical orderbooks and OHLCV bars, track whale trades, detect cross-venue arbitrage, and stream real-time cross-venue probability distributions, orderbooks, and trades. Data is addressed by what (event and outcome keys) rather than by venue-specific tickers. A separate enterprise Reference Data API provides canonical cross-venue identifiers, fungibility classification, and a Wikidata cross-walk for institutional clients.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oddpool.png
layout: provider
modified: '2026-07-20'
name: Oddpool
nav: Providers
network: true
overview: 'Oddpool is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including WebSocket Feeds, and 1 more. Tagged areas include Company, Prediction Markets, Market Data, Financial Data, and Trading.


  The Oddpool catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Oddpool''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, authentication, and 19 more developer resources.'
random_paper: 33
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 40.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.26
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 44.8
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 41.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oddpool/oddpool-2026-08-07T185952.png
security:
- kind: authentication
  name: Oddpool Authentication
  slug: oddpool-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Oddpool Domain Security
  slug: oddpool-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oddpool
tags:
- Company
- Prediction Markets
- Market Data
- Financial Data
- Trading
- Fintech
- Data Aggregation
- WebSocket
- Historical Data
- Kalshi
- Polymarket
- Real-Time
website: https://www.oddpool.com
---
