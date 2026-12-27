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
  href: https://artifacts.apis.io/peregrineenergysolutions/hosts/peregrineenergysolutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peregrineenergysolutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/peregrineenergysolutions/vendors/peregrineenergysolutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peregrineenergysolutions-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peregrineenergysolutions/security/peregrineenergysolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peregrineenergysolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peregrineenergysolutions.com
coverage:
  checked: '2026-12-14'
  detail: The company provides no public developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://www.peregrineenergysolutions.com/
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Peregrine Energy Solutions is an American utility‑scale battery storage and grid resilience company. It advances U.S. energy independence by deploying large‑scale battery energy storage systems that strengthen grid reliability, support data centers, and boost AI‑driven economic growth. The firm creates domestic jobs, supplies local supply chains, and delivers economic benefits across U.S. regions through its projects.
image: http://static1.squarespace.com/static/6241c4c0df8c73237ad85ab2/t/6495f0a6e62cf50d22c05477/1687548070465/main+peregrine+logo+%28after%29.png?format=1500w
layout: provider
modified: '2026-12-14'
name: Peregrine Energy Solutions
nav: Providers
network: true
overview: Peregrine Energy Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Battery Storage, Grid Resilience, AI Infrastructure, and United States.
random_paper: 19
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 13.2
      score: 2.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.19
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peregrine Energy Solutions Domain Security
  slug: peregrineenergysolutions-domain-security
  summary_line: TLSv1.3 · HSTS
slug: peregrineenergysolutions
tags:
- Energy
- Battery Storage
- Grid Resilience
- AI Infrastructure
- United States
website: https://peregrineenergysolutions.com
---
