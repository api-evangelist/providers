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
- description: Public website provides information about Kondor Finance services but no machine‑readable API contract was discovered.
  name: Kondor API
  slug: kondor-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/kondor/hosts/kondor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kondor-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kondor/security/kondor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kondor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kondorfinance.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kondorfinance.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kondorfinance.com/privacy.html
created: '2024-01-01'
description: KONDOR Finance provides professional automated trading Expert Advisors for MetaTrader 5, enabling traders to execute systematic, backtested strategies across major indices such as the S&P 500, NASDAQ 100, and NIKKEI 225, as well as cryptocurrency markets. The platform offers rule‑based algorithmic solutions, educational training, and mentorship for systematic automated trading, targeting both retail and institutional investors seeking to leverage quantitative trading techniques.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kondor.png
layout: provider
modified: '2026-04-28'
name: Kondor
nav: Providers
network: true
overview: Kondor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Algorithmic Trading, Cryptocurrency, Expert Advisors, Finance, and Fintech.
random_paper: 13
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 20.6
      score: 8.1
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kondor/kondor-2026-06-20T184125.png
security:
- kind: domain-security
  name: Kondor Domain Security
  slug: kondor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kondor
tags:
- Algorithmic Trading
- Cryptocurrency
- Expert Advisors
- Finance
- Fintech
- Meta Trader
- Trading
website: https://www.kondorfinance.com
---
