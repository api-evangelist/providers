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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Professional REST + WebSocket trading API for Spot (INR/USDT), USDT-margined Perpetual Futures, HFT, and Options on the CoinSwitch PRO venue. Ed25519 request signing; v2 base path /trade/api/v2.
  name: CoinSwitch PRO Trading API
  slug: coinswitch-pro-trading-api
artifact_total: 5
asyncapis:
- description: ''
  name: Coinswitch Streams Webhooks
  slug: coinswitch-streams-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://coinswitch.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-trading.coinswitch.co/
- group: docs
  title: ''
  type: Documentation
  url: https://api-trading.coinswitch.co/get-started/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://api-trading.coinswitch.co/resources/reference-client
- group: start
  title: ''
  type: GettingStarted
  url: https://api-trading.coinswitch.co/get-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://coinswitch.co/blog
- group: operate
  title: ''
  type: Support
  url: https://coinswitch.co/faqs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coinswitch.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coinswitch.co/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coinswitch.co/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://api-trading.coinswitch.co/resources/changelog
- group: operate
  href: https://artifacts.apis.io/coinswitch/changelog/coinswitch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coinswitch-changelog.yml
- group: operate
  href: https://artifacts.apis.io/coinswitch/lifecycle/coinswitch-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coinswitch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coinswitch/lifecycle/coinswitch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coinswitch-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/coinswitch/authentication/coinswitch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinswitch-authentication.yml
- group: operate
  href: https://artifacts.apis.io/coinswitch/rate-limits/coinswitch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinswitch-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coinswitch/errors/coinswitch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinswitch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coinswitch/conventions/coinswitch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coinswitch-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinswitch/asyncapi/coinswitch-streams-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coinswitch-streams-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/coinswitch/mcp/coinswitch-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coinswitch-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coinswitch/llms/coinswitch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinswitch-llms.txt
- group: build
  href: https://artifacts.apis.io/coinswitch/packages/coinswitch-packages.yml
  title: ''
  type: Packages
  url: packages/coinswitch-packages.yml
- group: auth
  href: https://artifacts.apis.io/coinswitch/security/coinswitch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinswitch-domain-security.yml
- group: other
  href: https://artifacts.apis.io/coinswitch/privacy/coinswitch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coinswitch-privacy-policy.yml
created: '2026-07-17'
description: CoinSwitch is one of India's largest retail crypto investing platforms, based in Bengaluru and backed by a16z, Paradigm, and Ribbit Capital. Alongside its consumer buy/sell app it operates CoinSwitch PRO, a professional trading venue that exposes a public REST and WebSocket API for programmatic trading. The CoinSwitch PRO API (base https://coinswitch.co/trade/api/v2) covers Spot trading on INR and USDT pairs, USDT-margined Perpetual Futures with up to 100x leverage, low-latency High-Frequency Trading (HFT) endpoints, and Options (private beta). Developers can place, cancel, and track orders, read portfolios and trading fees, and subscribe to real-time order, balance, and candlestick streams over Socket.IO. Requests authenticate with an API key and an Ed25519 request signature (X-AUTH-APIKEY / X-AUTH-SIGNATURE / X-AUTH-EPOCH), with reference signing implementations published for Python, Java, Go, and Node.js.
image: https://api-trading.coinswitch.co/img/social-card.png
layout: provider
modified: '2026-07-18'
name: CoinSwitch
nav: Providers
network: true
overview: 'CoinSwitch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Cryptocurrency Exchange, Trading, and Fintech.


  The CoinSwitch catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  CoinSwitch''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 17 more developer resources.'
random_paper: 3
rate_limits:
- limit_count: 17
  name: CoinSwitch Rate Limits
  slug: coinswitch-rate-limits
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 20.6
      score: 14.4
      weight: 0.15
    base: 40.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.92
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 39.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coinswitch/coinswitch-2026-07-25T210036.png
security:
- kind: authentication
  name: CoinSwitch Authentication
  slug: coinswitch-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: CoinSwitch Domain Security
  slug: coinswitch-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: coinswitch
tags:
- Company
- Cryptocurrency
- Cryptocurrency Exchange
- Trading
- Fintech
- Futures
- Spot Trading
- WebSocket
- India
website: https://coinswitch.co
---
