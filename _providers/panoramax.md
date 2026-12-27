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
- description: This STAC API references data from several Panoramax instances
  name: Panoramax API
  slug: panoramax-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/panoramax/conformance/panoramax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/panoramax-conformance.yml
- group: other
  href: https://artifacts.apis.io/panoramax/hosts/panoramax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/panoramax-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.panoramax.fr/backend/dev/releases/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.panoramax.fr/web-viewer/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.panoramax.fr/web-viewer
- group: auth
  href: https://artifacts.apis.io/panoramax/security/panoramax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panoramax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://panoramax.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://panoramax.fr/docs
- group: company
  title: ''
  type: Blog
  url: https://panoramax.fr/blog
created: '2026-10-28'
description: Panoramax is a French open‑source initiative that federates local authorities, OpenStreetMap contributors, and the French National Geographic Institute (IGN) to create immersive, geocommunicated base views of territories. It provides tools and APIs for photo‑mapping, enabling communities to capture, share, and integrate high‑resolution panoramic imagery into geographic information systems, supporting open data and collaborative mapping projects.
layout: provider
modified: '2026-10-28'
name: Panoramax
nav: Providers
network: true
overview: 'Panoramax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Data, Mapping, Photography, and GIS.


  Panoramax''s developer surface includes changelog, API reference, getting-started guide, documentation, engineering blog, and 4 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.3
      score: 6.9
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 53.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/panoramax/panoramax-2026-11-03T140915.png
security:
- kind: domain-security
  name: Panoramax Domain Security
  slug: panoramax-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: panoramax
tags:
- Company
- Open Data
- Mapping
- Photography
- GIS
website: https://panoramax.fr/
---
