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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/micatu/hosts/micatu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/micatu-hosts.yml
- group: other
  href: https://artifacts.apis.io/micatu/vendors/micatu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/micatu-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.micatu.com/blog
- group: auth
  href: https://artifacts.apis.io/micatu/security/micatu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/micatu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.micatu.com/
coverage:
  checked: '2026-12-16'
  detail: The Micatu website serves HTML pages rendered via JavaScript, preventing machine‑readable API specifications from being discovered.
  evidence:
  - status: 200
    url: https://www.micatu.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Micatu is a smart‑grid technology company that develops advanced optical sensing solutions for modern energy infrastructure. Their platform enables real‑time monitoring of power lines, substations and distribution networks using light‑based sensors, providing utilities with higher reliability, faster fault detection, and improved grid efficiency. Micatu’s products integrate with existing grid management systems and support scalable deployment across regional and national networks.
image: https://www.micatu.com/hubfs/MICATU-Logo-Superior-2C-Trans-WT.png
layout: provider
modified: '2026-12-15'
name: Micatu
nav: Providers
network: true
overview: 'Micatu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Grid, Optical-Sensing, Energy Technology, and Real-Time Monitoring.


  Micatu''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 13.2
      score: 3.5
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Micatu Domain Security
  slug: micatu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: micatu
tags:
- Company
- Smart Grid
- Optical-Sensing
- Energy Technology
- Real-Time Monitoring
website: https://www.micatu.com/
---
