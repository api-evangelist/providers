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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/otonomi/hosts/otonomi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/otonomi-hosts.yml
- group: other
  href: https://artifacts.apis.io/otonomi/vendors/otonomi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/otonomi-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://otonomi.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://developer.otonomi.com/
- group: auth
  href: https://artifacts.apis.io/otonomi/security/otonomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otonomi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otonomi.com/
coverage:
  checked: '2026-12-18'
  detail: The provider’s documentation pages are rendered via JavaScript and contain no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://otonomi.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Otonomi, founded in 2016 under Otonomi Web A.Ş., operates a Turkish digital vehicle listing platform specializing in new and used motorized road vehicles. The service connects dealers and private sellers with buyers, offering a secure marketplace for cars, motorcycles, vans, trucks, and electric vehicles. It provides tools such as price analysis, insurance quotes, and escrow services, aiming to ensure trustworthy transactions. Otonomi has grown to host thousands of listings and supports mobile apps on iOS and Android, positioning itself as Turkey’s leading motor vehicle sales portal.
image: https://otonomi.com/og
layout: provider
modified: '2026-12-18'
name: Otonomi
nav: Providers
network: true
overview: 'Otonomi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Otonomi''s developer surface includes documentation and 5 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.81
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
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
  name: Otonomi Domain Security
  slug: otonomi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: otonomi
tags:
- Company
website: https://otonomi.com/
---
