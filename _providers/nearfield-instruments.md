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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nearfield-instruments/well-known/nearfield-instruments-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nearfield-instruments-well-known.yml
- group: other
  href: https://artifacts.apis.io/nearfield-instruments/hosts/nearfield-instruments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nearfield-instruments-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.nearfieldinstruments.com/news/
- group: auth
  href: https://artifacts.apis.io/nearfield-instruments/security/nearfield-instruments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nearfield-instruments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nearfieldinstruments.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://nearfieldinstruments.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Nearfield Instruments (NFI) develops high‑throughput atomic force microscopy systems for nano‑electronics metrology, offering solutions like QUADRA, Sidewall Imaging Mode, and Lightning Mode. The company provides advanced 3D scanning probe metrology, a technology academy, and comprehensive support for industry‑level throughput and atom‑scale resolution.
layout: provider
modified: '2026-12-14'
name: Nearfield Instruments
nav: Providers
network: true
overview: Nearfield Instruments is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Metrology, Microscopy, Nanotechnology, Instruments, and Netherlands.
random_paper: 11
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.62
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nearfield Instruments Domain Security
  slug: nearfield-instruments-domain-security
  summary_line: TLSv1.2 · DMARC
slug: nearfield-instruments
tags:
- Metrology
- Microscopy
- Nanotechnology
- Instruments
- Netherlands
website: https://nearfieldinstruments.com
---
