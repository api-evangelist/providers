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
  - scopes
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
    event_surface_described: false
    idempotency: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST and WebSocket API for the Globe cryptocurrency exchange, covering public market data and candle/trade history plus authenticated access to orders, positions, spot balances and account overviews.
  name: Globe Exchange API
  slug: globe-exchange-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/globe/rate-limits/globe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/globe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/globe/plans/globe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/globe-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/globe/conventions/globe-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/globe-conventions.yml
- group: design
  href: https://artifacts.apis.io/globe/conventions/globe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/globe-conventions.yml
- group: auth
  href: https://artifacts.apis.io/globe/authentication/globe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/globe-authentication.yml
- group: auth
  href: https://artifacts.apis.io/globe/scopes/globe-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/globe-scopes.yml
- group: design
  href: https://artifacts.apis.io/globe/lifecycle/globe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/globe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/globe/errors/globe-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/globe-error-codes.yml
- group: design
  href: https://artifacts.apis.io/globe/errors/globe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/globe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/globe/conformance/globe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/globe-conformance.yml
- group: other
  href: https://artifacts.apis.io/globe/hosts/globe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globe-hosts.yml
- group: other
  href: https://artifacts.apis.io/globe/vendors/globe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/globe-vendors.yml
- group: build
  href: https://artifacts.apis.io/globe/packages/globe-packages.yml
  title: ''
  type: SDKs
  url: packages/globe-packages.yml
- group: build
  href: https://artifacts.apis.io/globe/packages/globe-packages.yml
  title: ''
  type: Packages
  url: packages/globe-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://globe.exchange/trade/account/security
- group: auth
  href: https://artifacts.apis.io/globe/security/globe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globe.exchange
- group: start
  title: ''
  type: DeveloperPortal
  url: https://globe.exchange/developers
- group: docs
  title: ''
  type: APIReference
  url: https://globe.exchange/developers
- group: operate
  title: ''
  type: Support
  url: https://globe.exchange/support
- group: commercial
  title: ''
  type: Pricing
  url: https://globe.exchange/fees
- group: company
  title: ''
  type: Blog
  url: https://medium.com/globe-official
- group: start
  title: ''
  type: SignUp
  url: https://globe.exchange/register
- group: start
  title: ''
  type: Login
  url: https://globe.exchange/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://globe.exchange/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://globe.exchange/legal/privacy-policy
created: '2026-12-16'
description: Globe (globe.exchange, also known as GlobeDX) is a Y Combinator-backed cryptocurrency exchange offering spot markets and perpetual futures trading across desktop, Android and iOS, with staking, a launchpad, rewards and an affiliate program. Its developer API provides JSON REST endpoints and authenticated WebSocket connections for market data, historical candles and trades, orders, positions and account balances, using API keys with a passphrase and secret.
image: https://globe.exchange/img/favicon/apple-icon-180x180.png
layout: provider
modified: '2026-12-16'
name: Globe
nav: Providers
network: true
overview: 'Globe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Cryptocurrency Exchange, Derivatives, and Perpetual Futures.


  Globe''s developer surface includes authentication, API reference, support, pricing, engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: Globe Plans Pricing
  plan_count: 1
  slug: globe-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Globe Rate Limits
  slug: globe-rate-limits
scopes:
- name: Globe Scopes
  scope_count: 5
  slug: globe-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 20.6
      score: 39.9
      weight: 0.15
    base: 33.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.29
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.1
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 39.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Globe Authentication
  slug: globe-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Globe Domain Security
  slug: globe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: globe
tags:
- Company
- Cryptocurrency
- Cryptocurrency Exchange
- Derivatives
- Perpetual Futures
- Trading
- Market Data
- WebSocket
website: https://globe.exchange
---
