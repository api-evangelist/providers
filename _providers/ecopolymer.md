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
  href: https://artifacts.apis.io/ecopolymer/hosts/ecopolymer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecopolymer-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ecopolymer.com/ru/news/
- group: auth
  href: https://artifacts.apis.io/ecopolymer/security/ecopolymer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecopolymer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ecopolymer.com/ru/
coverage:
  checked: '2026-11-30'
  detail: No public developer documentation or API endpoints were discovered for Ecopolymer.
  evidence:
  - status: 0
    url: https://api.ecopolymer.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: Ecopolymer is a Russian manufacturing company specializing in equipment for wastewater treatment and water preparation. With over 35 years of experience, the plant produces a wide range of products from stainless steel and polymer materials, offering modern equipment, quality service, and installation support. The company emphasizes reliable, innovative solutions made in Russia for water infrastructure projects.
image: https://www.ecopolymer.com/images/logo.svg
layout: provider
modified: '2026-11-30'
name: Ecopolymer
nav: Providers
network: true
overview: Ecopolymer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Water Treatment, Equipment, Russia, and Industrial.
random_paper: 7
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.95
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
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ecopolymer Domain Security
  slug: ecopolymer-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ecopolymer
tags:
- Manufacturing
- Water Treatment
- Equipment
- Russia
- Industrial
website: https://www.ecopolymer.com/ru/
---
