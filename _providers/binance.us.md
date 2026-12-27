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
api_count: 3
apis:
- description: The Binance.US REST API is the primary programmatic interface to the exchange. It exposes general system and exchange information, market and trade data (recent/aggregate/historical trades, order book
  name: Binance.US REST API
  slug: rest-api
- baseURL: wss://ws-api.binance.us/ws-api/v3
  baseurl_source: declared
  description: The Binance.US WebSocket API is a request/response API delivered over a persistent WebSocket connection at wss://ws-api.binance.us/ws-api/v3. It is functionally equivalent to the REST API — the same p
  name: Binance.US WebSocket API
  slug: websocket-api
- baseURL: wss://stream.binance.us:9443
  baseurl_source: declared
  description: Binance.US WebSocket Streams deliver real-time market data and account events over persistent WebSocket connections at wss://stream.binance.us:9443. Market data streams include aggregate trade, raw tr
  name: Binance.US WebSocket Streams
  slug: websocket-streams
artifact_total: 10
asyncapis:
- description: The Binance.US WebSocket API is a request/response API delivered over a persistent WebSocket connection. It is functionally equivalent to the REST API — same features, same parameters, same status and
  name: Binance.US WebSocket API
  slug: binance.us-websocket-api-asyncapi
- description: Binance.US WebSocket Streams deliver real-time market data and account events over persistent WebSocket connections. Streams can be consumed as a single raw stream at /ws/<streamName> or as a combined
  name: Binance.US WebSocket Streams
  slug: binance.us-websocket-streams-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/binance.us/security/binance.us-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/binance.us-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/binance.us/security/binance.us-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/binance.us-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/binance.us/security/binance.us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/binance.us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.binance.us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.binance.us/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.binance.us/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.binance.us/#rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.binance.us/#introduction
- group: operate
  title: ''
  type: Support
  url: https://support.binance.us/en
- group: company
  title: ''
  type: Blog
  url: https://blog.binance.us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/binance-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.binance.us/fees
- group: start
  title: ''
  type: SignUp
  url: https://www.binance.us/register
- group: start
  title: ''
  type: Login
  url: https://www.binance.us/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.binance.us/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.binance.us/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.binance.us/status
- group: auth
  title: ''
  type: Compliance
  url: https://www.binance.us/compliance
- group: auth
  title: ''
  type: Security
  url: https://www.binance.us/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/binance.us/well-known/binance.us-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/binance.us-security.txt
- group: agent
  href: https://artifacts.apis.io/binance.us/well-known/binance.us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/binance.us-well-known.yml
- group: auth
  href: https://artifacts.apis.io/binance.us/authentication/binance.us-authentication.yml
  title: ''
  type: Authentication
  url: authentication/binance.us-authentication.yml
- group: design
  href: https://artifacts.apis.io/binance.us/conventions/binance.us-conventions.yml
  title: ''
  type: Conventions
  url: conventions/binance.us-conventions.yml
- group: design
  href: https://artifacts.apis.io/binance.us/errors/binance.us-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/binance.us-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/binance.us/rate-limits/binance.us-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/binance.us-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/binance.us/lifecycle/binance.us-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/binance.us-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/binance.us/changelog/binance.us-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/binance.us-changelog.yml
- group: design
  href: https://artifacts.apis.io/binance.us/conformance/binance.us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/binance.us-conformance.yml
- group: build
  href: https://artifacts.apis.io/binance.us/packages/binance.us-packages.yml
  title: ''
  type: Packages
  url: packages/binance.us-packages.yml
- group: agent
  href: https://artifacts.apis.io/binance.us/llms/binance.us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/binance.us-llms.txt
- group: docs
  href: https://artifacts.apis.io/binance.us/asyncapi/binance.us-websocket-streams-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/binance.us-websocket-streams-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/binance.us/terms/binance.us-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/binance.us-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/binance.us/privacy/binance.us-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/binance.us-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/binance.us/compliance/binance.us-compliance.yml
  title: ''
  type: Attestations
  url: compliance/binance.us-compliance.yml
created: '2026-08-07'
description: Binance.US (operated by BAM Trading Services, Inc.) is a U.S.-regulated digital asset marketplace offering spot trading, staking, OTC and custodial services across 100+ cryptocurrencies. Its public developer program exposes a signed REST API at api.binance.us covering exchange and system information, market and trade data, user account data, spot order management (including OCO and cancel-replace), wallet deposits and withdrawals, dust conversion, referrals, staking, OTC quoting, Custodial Solution and Credit Line endpoints, plus a functionally equivalent WebSocket API and real-time WebSocket market-data and user-data streams. Authentication is HMAC SHA-256 request signing with an X-MBX-APIKEY header, and the platform publishes a full error-code registry, symbol/exchange filter rules, weighted IP and order rate limits, and a dated changelog in its official GitHub documentation repository.
image: https://public.cstatic.us/static/images/binance_previewImage.png
layout: provider
modified: '2026-08-07'
name: Binance.US
nav: Providers
network: true
overview: 'Binance.US is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including WebSocket API, WebSocket Streams, and 1 more. Tagged areas include Company, Cryptocurrency, Digital Assets, Exchange, and Trading.


  The Binance.US catalog on APIs.io includes 2 event-driven AsyncAPI specifications.


  Binance.US''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 27 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 0
  name: Binance.US Rate Limits
  slug: binance.us-rate-limits
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 20.6
      score: 33.7
      weight: 0.15
    base: 47.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.78
  coverage:
    artifact_dirs: 22
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 42.2
    developer_ergonomics: 46.5
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 49.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/binance.us/binance.us-2026-08-07T162440.png
security:
- kind: authentication
  name: Binance.US Authentication
  slug: binance.us-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Binance.US Domain Security
  slug: binance.us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Binance.US Vulnerability Disclosure
  slug: binance.us-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Binance.US Trust Center
  slug: binance.us-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: binance.us
tags:
- Company
- Cryptocurrency
- Digital Assets
- Exchange
- Trading
- Market Data
- Financial Services
- WebSocket
- Custody
- Staking
- Real-Time
website: https://www.binance.us
---
