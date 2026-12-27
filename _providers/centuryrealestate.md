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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/centuryrealestate/well-known/centuryrealestate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/centuryrealestate-well-known.yml
- group: other
  href: https://artifacts.apis.io/centuryrealestate/hosts/centuryrealestate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/centuryrealestate-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.centuryrealestate.in/media
- group: company
  title: ''
  type: Blog
  url: https://www.centuryrealestate.in/blog/making-housing-affordable-for-all
- group: auth
  href: https://artifacts.apis.io/centuryrealestate/security/centuryrealestate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centuryrealestate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.centuryrealestate.in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.centuryrealestate.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.centuryrealestate.in/privacy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://centuryrealestate.in
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Century Real Estate is a leading real estate firm based in Bengaluru, India, specializing in the development of residential apartments, villas, plotted developments, and leasing commercial workspaces across Bangalore. The company focuses on delivering high‑quality living and working environments that meet diverse client needs, emphasizing modern design, sustainability, and community‑centric projects.
image: https://www.centuryrealestate.in/assets/images/banners/Dtse8lUFg3oFVCEuOx9UjNPh3MGdtt.jpg
layout: provider
modified: '2026-12-13'
name: Century Real Estate
nav: Providers
network: true
overview: 'Century Real Estate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Builder, Bangalore, Residential, and Commercial.


  Century Real Estate''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.95
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Century Real Estate Domain Security
  slug: centuryrealestate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: centuryrealestate
tags:
- Real Estate
- Builder
- Bangalore
- Residential
- Commercial
website: https://www.centuryrealestate.in
---
