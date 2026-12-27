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
  band: human-only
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
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'FalconX REST trading API for institutional digital-asset execution: price quotes, order placement and execution, trade history, balances, transfers, and trade limits, across OTC, execution-management '
  name: FalconX API
  slug: falconx-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.falconx.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://falconx.stoplight.io
- group: docs
  title: ''
  type: Documentation
  url: https://falconx.stoplight.io
- group: docs
  title: ''
  type: APIReference
  url: https://falconx.stoplight.io
- group: start
  title: ''
  type: SignUp
  url: https://app.falconx.io/login
- group: start
  title: ''
  type: Login
  url: https://app.falconx.io/login
- group: company
  title: ''
  type: Blog
  url: https://www.falconx.io/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.falconx.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.falconx.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.falconx.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.falconx.io/security-report
- group: operate
  title: ''
  type: StatusPage
  url: https://status.falconx.io
- group: auth
  href: https://artifacts.apis.io/falconx/authentication/falconx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/falconx-authentication.yml
- group: design
  href: https://artifacts.apis.io/falconx/lifecycle/falconx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/falconx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/falconx/conformance/falconx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/falconx-conformance.yml
- group: auth
  href: https://artifacts.apis.io/falconx/security/falconx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/falconx-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/falconx/llms/falconx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/falconx-llms.txt
- group: commercial
  href: https://artifacts.apis.io/falconx/terms/falconx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/falconx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/falconx/privacy/falconx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/falconx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/falconx/eligibility/falconx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/falconx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/falconx/ai-preferences/falconx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/falconx-ai-preferences.yml
created: '2026-07-17'
description: FalconX is an institutional digital-asset prime brokerage that provides trading, credit and financing, custody, and market-access services to banks, asset managers, hedge funds, and other financial institutions. The platform offers spot, derivatives, options, and FX execution across 400+ tokens via an OTC desk, an execution-management system, and direct market access (DMA) with cross-margining and one-click borrowing, alongside margin loans, structured products, staking, and ETF liquidity provision. FalconX exposes a REST trading API (api.falconx.io) for price quotes, order execution, trade history, balances, transfers, and trade limits, documented publicly on a Stoplight developer portal and monitored via an Atlassian status page. FalconX entities are regulated as a CFTC-registered swap dealer and a Malta MFSA crypto-asset service provider.
image: https://cdn.prod.website-files.com/651c447abe93254c6451b1b3/6555443ed247940a60323128_FalconX_OpenGraph%20(1).png
layout: provider
modified: '2026-07-19'
name: FalconX
nav: Providers
network: true
overview: 'FalconX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Digital Assets, Prime Brokerage, and Trading.


  FalconX''s developer surface includes documentation, API reference, signup flow, engineering blog, support, authentication, and 15 more developer resources.'
random_paper: 27
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    base: 29.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.19
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 30.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/falconx/falconx-2026-07-25T214203.png
security:
- kind: authentication
  name: FalconX Authentication
  slug: falconx-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: FalconX Domain Security
  slug: falconx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: falconx
tags:
- Company
- Cryptocurrency
- Digital Assets
- Prime Brokerage
- Trading
- Institutional
- Financial Services
- Custody
- Derivatives
- OTC
website: https://www.falconx.io
---
