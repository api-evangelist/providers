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
- description: Backtest360 API providing backtesting, strategy validation, and data services.
  name: Backtest360 API
  slug: backtest360-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/backtest360-com/authentication/backtest360-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/backtest360-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/backtest360-com/conformance/backtest360-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/backtest360-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/backtest360-com/hosts/backtest360-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backtest360-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/backtest360-com/vendors/backtest360-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backtest360-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://backtest360.com/sign-in
- group: auth
  href: https://artifacts.apis.io/backtest360-com/security/backtest360-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backtest360-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://backtest360.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.backtest360.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.backtest360.com/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.backtest360.com/getting-started/install/
- group: operate
  title: ''
  type: Support
  url: https://backtest360.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://x.com/backtest360
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Backtest360
- group: commercial
  title: ''
  type: Pricing
  url: https://backtest360.com/sign-up
created: '2026-10-30'
description: Backtest360 provides a cloud-based backtesting platform for systematic traders, quants, and developers. It offers a REST API, Python client, and MCP to run structured-rule strategies with realistic costs, slippage, and stops. The service includes AI‑assisted analysis, real‑time data controls, and a web UI, currently in private beta as of June 2026.
image: https://backtest360.com/og-image.png
layout: provider
modified: '2026-10-30'
name: backtest360-com
nav: Providers
network: true
overview: 'backtest360-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Trading, and Backtesting.


  backtest360-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 7 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    base: 19.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/backtest360-com/backtest360-com-2026-11-03T121516.png
security:
- kind: authentication
  name: backtest360-com Authentication
  slug: backtest360-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: backtest360-com Domain Security
  slug: backtest360-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: backtest360-com
tags:
- Company
- Fintech
- Trading
- Backtesting
website: https://backtest360.com/
---
