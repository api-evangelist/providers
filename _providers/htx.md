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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.huobi.pro
  baseurl_source: declared
  description: The HTX Spot REST API provides HTTP access to reference data (system status, symbols, currencies, chains), market data (klines, tickers, depth, trades, 24h summaries), account and balance information,
  name: HTX Spot REST API
  slug: htx-spot-api
- description: The HTX WebSocket API provides a two-way real-time channel for subscribing to market data (klines, market depth, trade detail, best bid/offer) and to authenticated account and order update topics. Pub
  name: HTX WebSocket API
  slug: htx-websocket-api
artifact_total: 6
asyncapis:
- description: 'AsyncAPI 2.6 specification for Huobi (HTX) public WebSocket Market Data API and WebSocket v2 Asset & Order subscription API. ## Envelope conventions ### Market data (v1, /ws) - Subscribe: `{ "sub": "<'
  name: Huobi / HTX WebSocket API
  slug: htx-websocket-asyncapi
common:
- group: operate
  href: https://artifacts.apis.io/htx/lifecycle/htx-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/htx-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/htx/integrations/htx-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/htx-integration-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.htx.com/news/
- group: company
  title: ''
  type: Website
  url: https://htx.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.htx.com/en-us/opend/
- group: docs
  title: ''
  type: Documentation
  url: https://www.htx.com/en-us/opend/newApiPages/
- group: docs
  title: ''
  type: APIReference
  url: https://huobiapi.github.io/docs/spot/v1/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.htx.com/support/360000203002
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HuobiRDCenter
- group: operate
  title: ''
  type: Support
  url: https://www.htx.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.htx.com/support/360000298561/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.htx.com/en-us/about/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://www.htx.com/en-us/register/
- group: operate
  href: https://artifacts.apis.io/htx/changelog/htx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/htx-changelog.yml
- group: build
  href: https://artifacts.apis.io/htx/packages/htx-packages.yml
  title: ''
  type: Packages
  url: packages/htx-packages.yml
- group: build
  href: https://artifacts.apis.io/htx/packages/htx-packages.yml
  title: ''
  type: SDKs
  url: packages/htx-packages.yml
- group: auth
  href: https://artifacts.apis.io/htx/authentication/htx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/htx-authentication.yml
- group: design
  href: https://artifacts.apis.io/htx/conventions/htx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/htx-conventions.yml
- group: design
  href: https://artifacts.apis.io/htx/errors/htx-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/htx-error-codes.yml
- group: design
  href: https://artifacts.apis.io/htx/lifecycle/htx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/htx-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/htx/rate-limits/htx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/htx-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/htx/conformance/htx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/htx-conformance.yml
- group: auth
  href: https://artifacts.apis.io/htx/security/htx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/htx-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/htx/terms/htx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/htx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/htx/eligibility/htx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/htx-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/htx/data-license/htx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/htx-data-license.yml
created: '2026-07-17'
description: HTX (formerly Huobi Global) is a cryptocurrency exchange founded in 2013 that offers spot trading, futures and derivatives, margin trading, trading bots, copy trading, and earn/staking products across BTC, ETH, XRP and 600+ digital assets. HTX exposes a public developer platform (HTX Open Platform) with a REST API and a WebSocket streaming API covering market data, account and wallet management, sub-user administration, spot and conditional order placement, and cross/isolated margin lending. Requests are authenticated with an AccessKey and an HMAC-SHA256 (Signature Version 2) request signature. Official client SDKs are published under the HuobiRDCenter GitHub organization for Java, Python, Go, C++ and C#, with separate contract/futures variants. HTX was surfaced as a portfolio company of Hongshan (formerly Sequoia Capital China).
image: https://www.htx.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: HTX
nav: Providers
network: true
overview: 'HTX is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Spot REST API, and 1 more. Tagged areas include Company, Technology, Cryptocurrency, Cryptocurrency Exchange, and Trading.


  The HTX catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  HTX''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, changelog, and 19 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 2
  name: HTX Rate Limits
  slug: htx-rate-limits
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 43.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.29
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 4.5
    contract_quality: 43.8
    developer_ergonomics: 62.8
    discoverability: 66.1
    operational_transparency: 45.2
  previous_composite: 44.3
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/htx/htx-2026-07-25T221552.png
security:
- kind: authentication
  name: HTX Authentication
  slug: htx-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: HTX Domain Security
  slug: htx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: htx
tags:
- Company
- Technology
- Cryptocurrency
- Cryptocurrency Exchange
- Trading
- Digital Assets
- Blockchain
- Financial Services
- Market Data
- WebSocket
website: https://htx.com
---
