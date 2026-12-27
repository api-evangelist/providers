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
  - sandbox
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
api_count: 3
apis:
- description: REST API for trading, order management, RFQ, account balances and transactions, transfers/deposits/withdrawals, custody (sFOX SAFE), staking, post-trade settlement, market data, and reporting. Bearer-
  name: sFOX REST API
  slug: sfox-rest-api
- baseURL: https://ws.sfox.com
  baseurl_source: declared
  description: Real-time streaming API for market data (order book, trades, ticker) and private account data (open orders, trades, balances, post-trade settlement). Authenticate then subscribe to feeds.
  name: sFOX WebSocket API
  slug: sfox-websocket-api
- description: 'White-label REST + WebSocket API for businesses: end-user management, KYC/KYB and Enhanced Due Diligence, bank-account linking (Plaid), ACH (Dwolla) and wire payments, withdrawals, transfers, monetiza'
  name: sFOX Connect API
  slug: sfox-connect-api
artifact_total: 7
asyncapis:
- description: 'Real-time streaming API for sFOX. Clients connect over WSS, authenticate with their API key (for private feeds), then subscribe/unsubscribe to feeds via a JSON control message: { "type": "subscribe", '
  name: sFOX WebSocket API
  slug: sfox-websocket-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://www.sfox.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sfox.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sfox.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sfox.com/rest-api/rest-endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sfox.com/introduction/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.sfox.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.sfox.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://trade.sfox.com/signup
- group: start
  title: ''
  type: Login
  url: https://trade.sfox.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sfox.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sfox.com/privacy/
- group: auth
  href: https://artifacts.apis.io/sfox/authentication/sfox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sfox-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sfox/llms/sfox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sfox-llms.txt
- group: agent
  href: https://artifacts.apis.io/sfox/mcp/sfox-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sfox-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sfox/well-known/sfox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sfox-well-known.yml
- group: design
  href: https://artifacts.apis.io/sfox/errors/sfox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sfox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sfox/lifecycle/sfox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sfox-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sfox/rate-limits/sfox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sfox-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sfox/conventions/sfox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sfox-conventions.yml
- group: design
  href: https://artifacts.apis.io/sfox/conformance/sfox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sfox-conformance.yml
- group: design
  href: https://artifacts.apis.io/sfox/data-model/sfox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sfox-data-model.yml
- group: start
  href: https://artifacts.apis.io/sfox/sandbox/sfox-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sfox-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/sfox/security/sfox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sfox-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/sfox/changelog/sfox-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sfox-changelog.yml
- group: docs
  href: https://artifacts.apis.io/sfox/asyncapi/sfox-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/sfox-websocket-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/sfox/asyncapi/sfox-websocket-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/sfox-websocket-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/sfox/terms/sfox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sfox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sfox/privacy/sfox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sfox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sfox/eligibility/sfox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sfox-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sfox/data-license/sfox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sfox-data-license.yml
created: '2026-07-17'
description: sFOX is a unified crypto prime brokerage and infrastructure platform for professional and institutional investors — asset managers, hedge funds, family offices, and financial institutions. It aggregates liquidity from 30+ providers across 80+ markets for smart-routed best execution, and combines that with bankruptcy-remote custody (sFOX SAFE, via SAFE Trust Company), staking, credit, and post-trade settlement in one platform. sFOX exposes a REST API, a WebSocket streaming API, and a FIX API for trading, account management, RFQ, transfers, custody, staking, market data, and reporting; a separate white-label "Connect" API covers end-user onboarding, KYC/KYB, bank linking (Plaid/Dwolla), payments, withdrawals, and SSO for businesses building crypto products.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sfox.png
layout: provider
modified: '2026-07-21'
name: Sfox
nav: Providers
network: true
overview: 'Sfox is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including REST API, WebSocket API, and 1 more. Tagged areas include Company, Cryptocurrency, Prime Brokerage, Trading, and Digital Asset Custody.


  The Sfox catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Sfox''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 23 more developer resources.'
random_paper: 8
rate_limits:
- limit_count: 2
  name: Sfox Rate Limits
  slug: sfox-rate-limits
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 20.6
      score: 33.2
      weight: 0.15
    base: 42.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 43.8
    developer_ergonomics: 60.5
    discoverability: 78.6
    operational_transparency: 40.5
  previous_composite: 44.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sfox/sfox-2026-08-17T081823.png
security:
- kind: authentication
  name: Sfox Authentication
  slug: sfox-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sfox Domain Security
  slug: sfox-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sfox
tags:
- Company
- Cryptocurrency
- Prime Brokerage
- Trading
- Digital Asset Custody
- Liquidity
- Staking
- Institutional
- Financial Services
- Market Data
- WebSocket
- FIX
- Real-Time
website: https://www.sfox.com/
---
