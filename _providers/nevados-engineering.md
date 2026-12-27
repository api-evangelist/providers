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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/nevados-engineering/hosts/nevados-engineering-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nevados-engineering-hosts.yml
- group: other
  href: https://artifacts.apis.io/nevados-engineering/vendors/nevados-engineering-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nevados-engineering-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://nevados.solar/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nevados.solar/wp-content/uploads/2024/03/privacy-policy.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://nevados.solar/news/
- group: company
  title: ''
  type: Blog
  url: https://nevados.solar/blog/
- group: auth
  href: https://artifacts.apis.io/nevados-engineering/security/nevados-engineering-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nevados-engineering-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nevados-engineering/security/nevados-engineering-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nevados-engineering-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nevados.solar
coverage:
  checked: '2026-12-16'
  detail: Nevados Engineering provides solar tracking hardware and does not expose a public API.
  evidence:
  - status: 404
    url: https://api.nevados.solar/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Nevados Engineering designs and manufactures advanced solar tracking systems that adapt to any terrain, eliminating the need for costly site grading. Their TRACE™ All‑Terrain Tracker provides durable, high‑performance solar tracking for utility‑scale projects, helping developers, EPCs, and asset owners maximize energy production on flat, sloped, or rolling landscapes. The company focuses on innovative controls, terrain‑aware backtracking, and diffuse‑boost algorithms to deliver reliable, efficient solar power solutions worldwide.
layout: provider
modified: '2026-12-16'
name: Nevados Engineering
nav: Providers
network: true
overview: 'Nevados Engineering is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Solar, Energy, Tracking, Renewables, and Engineering.


  Nevados Engineering''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 13.2
      score: 16.0
      weight: 0.15
    base: 8.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.4
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nevados Engineering Domain Security
  slug: nevados-engineering-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nevados Engineering Vulnerability Disclosure
  slug: nevados-engineering-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nevados-engineering
tags:
- Solar
- Energy
- Tracking
- Renewables
- Engineering
- Company
website: https://nevados.solar
---
