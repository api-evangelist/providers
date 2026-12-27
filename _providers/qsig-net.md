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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Market intelligence API providing access to signals and analytics.
  name: QSIG API
  slug: qsig-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/qsig-net/hosts/qsig-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qsig-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/qsig-net/vendors/qsig-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qsig-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qsig-net/security/qsig-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qsig-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qsig.net/
coverage:
  checked: '2026-11-22'
  detail: Homepage requires access request and provides no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://qsig.net
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: QSIG.NET provides market intelligence by monitoring 47 global signals including macroeconomic data, on-chain activity, technical indicators, and sentiment. It decodes upcoming movements in gold and cryptocurrency markets, offering users access to exclusive insights. Users can connect their wallets to request clearance and gain intelligence that is not publicly available, positioning themselves ahead of market trends.
layout: provider
modified: '2026-11-22'
name: QSIG.NET
nav: Providers
network: true
overview: QSIG.NET is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Market Intelligence, Cryptocurrency, Gold, Data Analytics, and Signals.
random_paper: 8
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
  coverage:
    artifact_dirs: 6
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
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QSIG.NET Domain Security
  slug: qsig-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: qsig-net
tags:
- Market Intelligence
- Cryptocurrency
- Gold
- Data Analytics
- Signals
website: https://qsig.net/
---
