---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documentation for INDmoney financial platform
  name: INDmoney API
  slug: indmoney-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/indmoney/hosts/indmoney-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indmoney-hosts.yml
- group: other
  href: https://artifacts.apis.io/indmoney/vendors/indmoney-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indmoney-vendors.yml
- group: auth
  href: https://artifacts.apis.io/indmoney/security/indmoney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indmoney-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.indmoney.com/
coverage:
  checked: '2026-12-04'
  detail: Main website renders docs via JavaScript, no machine‑readable OpenAPI spec found
  evidence:
  - status: 200
    url: https://www.indmoney.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: INDmoney is a personal finance platform launched in 2019, offering Indian users a unified app to track investments, manage portfolios, and access US and Indian stock markets, ETFs, mutual funds, IPOs, and more. The service provides goal planning, financial insights, and a seamless trading experience across multiple asset classes, aiming to democratize financial services for Indian investors.
layout: provider
modified: '2026-12-04'
name: INDmoney
nav: Providers
network: true
overview: INDmoney is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment, Personal Finance, Stock Trading, and Fintech.
random_paper: 27
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 20.6
      score: 4.2
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indmoney/indmoney-2026-12-08T220414.png
security:
- kind: domain-security
  name: INDmoney Domain Security
  slug: indmoney-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: indmoney
tags:
- Finance
- Investment
- Personal Finance
- Stock Trading
- Fintech
website: https://www.indmoney.com/
---
