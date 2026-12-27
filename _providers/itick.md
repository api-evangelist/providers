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
  - sandbox
  trial: false
  try_now: true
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Token-authenticated REST and WebSocket API for real-time and historical financial market data across crypto, forex, indices, stock, future, and fund product lines.
  name: iTick Market Data API
  slug: itick-market-data-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/itick/rate-limits/itick-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/itick-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/itick/security/itick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itick-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itick.org/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://itick.org/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.itick.org/en
- group: docs
  title: ''
  type: APIReference
  url: https://docs.itick.org/en/api-url
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.itick.org/en/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://itick.org/en/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.itick.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/itick-org
- group: company
  title: ''
  type: Blog
  url: https://itick.org/en/blog
- group: start
  title: ''
  type: SignUp
  url: https://itick.org/en/dashboard
- group: operate
  title: ''
  type: Support
  url: https://itick.org/en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://itick.org/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://itick.org/en/privacy
- group: build
  href: https://artifacts.apis.io/itick/packages/itick-packages.yml
  title: ''
  type: Packages
  url: packages/itick-packages.yml
- group: build
  href: https://artifacts.apis.io/itick/packages/itick-packages.yml
  title: ''
  type: SDKs
  url: packages/itick-packages.yml
- group: design
  href: https://artifacts.apis.io/itick/components/itick-components.yml
  title: ''
  type: Components
  url: components/itick-components.yml
- group: commercial
  href: https://artifacts.apis.io/itick/plans/itick-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/itick-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/itick/lifecycle/itick-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/itick-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/itick/conformance/itick-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itick-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/itick/terms/itick-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/itick-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/itick/privacy/itick-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/itick-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/itick/eligibility/itick-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/itick-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/itick/ai-preferences/itick-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/itick-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/itick/data-license/itick-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/itick-data-license.yml
created: '2026-09-16'
description: Real-time and historical financial market data across stocks, forex, indices, crypto, futures, and funds, delivered via REST, WebSocket, and FIX interfaces, plus a hosted MCP server and embeddable AI agent chat.
layout: provider
mcp_servers:
- description: ''
  name: iTick MCP Server
  slug: mcp
modified: '2026-09-16'
name: iTick
nav: Providers
network: true
overview: 'iTick is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Data, Market Data, Stocks, Foreign Exchange, and Cryptocurrency.


  iTick''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, support, and 19 more developer resources.'
plans:
- name: iTick Plans Pricing
  plan_count: 4
  slug: itick-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: iTick Rate Limits
  slug: itick-rate-limits
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 37.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.04
  coverage:
    artifact_dirs: 25
    catalog_earned: 59.0
    catalog_earned_first_party: 24.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 71.7
    operational_transparency: 52.4
  previous_composite: 38.0
  provenance:
    conformance: derived
    mcp: first-party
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
screenshot: https://apis.io/screenshots/itick/itick-2026-10-11T105904.png
security:
- kind: authentication
  name: iTick Authentication
  slug: itick-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: iTick Domain Security
  slug: itick-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: itick
tags:
- Financial Data
- Market Data
- Stocks
- Foreign Exchange
- Cryptocurrency
- Indices
- Futures
- Fund
- Real-Time Data
- WebSocket
- FIX Protocol
- Fintech
- Quantitative Trading
- MCP Server
website: https://itick.org/en
---
