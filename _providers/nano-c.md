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
  href: https://artifacts.apis.io/nano-c/hosts/nano-c-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nano-c-hosts.yml
- group: other
  href: https://artifacts.apis.io/nano-c/vendors/nano-c-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nano-c-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.nano-c.com/news
- group: auth
  href: https://artifacts.apis.io/nano-c/security/nano-c-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nano-c-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nano-c.com
coverage:
  checked: '2026-12-17'
  detail: The website returns a 404 for /openapi.json and no other machine‑readable API spec is available.
  evidence:
  - status: 404
    url: https://www.nano-c.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Nano-C, founded in 2001 and headquartered in Westwood, Massachusetts, develops nanostructured carbon, electronic materials, and specialty chemicals. The company enables smaller, lighter, more durable devices across electronics, energy, and semiconductor industries through advanced carbon-based solutions, ISO‑9001 certification, and collaborations with leading research institutions.
image: http://static1.squarespace.com/static/67361d8a52a1d2334d739d40/t/6a063aa600263c24a7e36f6b/1778793126884/nano-c+logo+clean.png?format=1500w
layout: provider
modified: '2026-12-16'
name: Nano-C
nav: Providers
network: true
overview: Nano-C is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Materials, Nanotechnology, Electronics, Energy, and Semiconductors.
random_paper: 12
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 13.2
      score: 2.3
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.37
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
    discoverability: 50.0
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
  previous_composite: 3.4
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
  name: Nano-C Domain Security
  slug: nano-c-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nano-c
tags:
- Materials
- Nanotechnology
- Electronics
- Energy
- Semiconductors
website: https://www.nano-c.com
---
