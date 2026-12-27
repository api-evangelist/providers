---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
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
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The EDX Markets institutional trading interface, delivered over the FIX protocol: FIX 5.0 SP2 order entry and drop copy plus FIX and binary (SBE) market data over a FIXT.1.1 session inside a mutually '
  name: EDX Markets FIX API (Order Entry & Market Data)
  slug: edx-markets-fix-api-order-entry-market-data
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.edxmarkets.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://edxmarkets.com/vr-edx-markets/
- group: docs
  title: ''
  type: Documentation
  url: https://edxmarkets.com/vr-edx-markets/
- group: docs
  title: ''
  type: APIReference
  url: https://edxmarkets.com/wp-content/uploads/EDXM-FIX-Order-Entry-Specifications.pdf
- group: operate
  title: ''
  type: Support
  url: https://edxmarkets.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://edxmarkets.com/news-insights/
- group: start
  title: ''
  type: SignUp
  url: https://edxmarkets.com/join-edx-markets/
- group: commercial
  title: ''
  type: Pricing
  url: https://edxmarkets.com/wp-content/uploads/EDX-Markets-Fee-Schedule.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edxmarkets.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edxmarkets.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/edx-markets/authentication/edx-markets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edx-markets-authentication.yml
- group: design
  href: https://artifacts.apis.io/edx-markets/conventions/edx-markets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edx-markets-conventions.yml
- group: design
  href: https://artifacts.apis.io/edx-markets/conformance/edx-markets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edx-markets-conformance.yml
- group: design
  href: https://artifacts.apis.io/edx-markets/errors/edx-markets-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/edx-markets-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/edx-markets/rate-limits/edx-markets-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/edx-markets-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/edx-markets/sandbox/edx-markets-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/edx-markets-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/edx-markets/changelog/edx-markets-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/edx-markets-changelog.yml
- group: design
  href: https://artifacts.apis.io/edx-markets/lifecycle/edx-markets-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/edx-markets-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/edx-markets/security/edx-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edx-markets-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/edx-markets/llms/edx-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edx-markets-llms.txt
- group: commercial
  href: https://artifacts.apis.io/edx-markets/terms/edx-markets-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edx-markets-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edx-markets/privacy/edx-markets-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edx-markets-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/edx-markets/data-license/edx-markets-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/edx-markets-data-license.yml
created: '2026-07-17'
description: EDX Markets is an institutional cryptocurrency exchange that operates the world's only centrally cleared crypto trading venue, combining deep liquidity, transparent markets, low trading costs and ultra-low-latency matching-engine technology. It runs a spot exchange (EDX Markets), a perpetual-futures exchange (EDXM International, based in Singapore), a central clearinghouse with daily net settlement and bankruptcy-remote member accounts (EDXM Global), and a white-label crypto-as-a-service platform (EDX FlowConnect). Connectivity for members is delivered over the FIX protocol — FIX 5.0 SP2 order entry and drop copy plus FIX and binary (SBE) market data, transported over mutually authenticated TLS — rather than a public REST/OpenAPI. EDX is backed by institutional partners and was surfaced through the pantera-capital portfolio.
image: https://edxmarkets.com/wp-content/uploads/EDX_URLPrevew_2024-09-10.jpg
layout: provider
modified: '2026-07-19'
name: EDX Markets
nav: Providers
network: true
overview: 'EDX Markets is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Digital Assets, Exchange, and Trading.


  EDX Markets'' developer surface includes documentation, API reference, support, engineering blog, signup flow, pricing, authentication, and 16 more developer resources.'
random_paper: 5
rate_limits:
- limit_count: 1
  name: EDX Markets Rate Limits
  slug: edx-markets-rate-limits
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 32.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.05
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 33.1
  provenance:
    conformance: first-party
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
screenshot: https://apis.io/screenshots/edx-markets/edx-markets-2026-07-25T212920.png
security:
- kind: authentication
  name: EDX Markets Authentication
  slug: edx-markets-authentication
  summary_line: mutualTLS/fix-session-logon · 2 schemes
- kind: domain-security
  name: EDX Markets Domain Security
  slug: edx-markets-domain-security
  summary_line: TLSv1.3 · DMARC
slug: edx-markets
tags:
- Company
- Cryptocurrency
- Digital Assets
- Exchange
- Trading
- FIX Protocol
- Market Data
- Clearing
- Institutional
website: https://www.edxmarkets.com/
---
