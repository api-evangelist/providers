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
  href: https://artifacts.apis.io/dexterstudios/hosts/dexterstudios-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dexterstudios-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://dexterstudios.com/news/
- group: auth
  href: https://artifacts.apis.io/dexterstudios/security/dexterstudios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dexterstudios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dexterstudios.com
coverage:
  checked: '2026-11-30'
  detail: No public API contracts or documentation were found; the site offers only studio services.
  evidence:
  - status: 406
    url: https://api.dexterstudios.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-30'
description: Dexterstudios is a Korean all‑in‑one content production studio offering a full suite of services including visual effects, virtual production, media art exhibitions, sound design, and immersive digital experiences. Founded in 2013, the company combines cutting‑edge technology with creative talent to deliver projects ranging from film and TV VFX to interactive VR installations and AI‑enhanced media.
image: https://dexteradmin.cafe24.com/wp-content/uploads/2020/04/new-thum.jpg
layout: provider
modified: '2026-11-30'
name: Dexterstudios
nav: Providers
network: true
overview: Dexterstudios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Visual Effects, Virtual Production, Digital Intermediate, Immersive Content, and Sound Design.
random_paper: 31
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.9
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
screenshot: https://apis.io/screenshots/dexterstudios/dexterstudios-2026-12-08T202232.png
security:
- kind: domain-security
  name: Dexterstudios Domain Security
  slug: dexterstudios-domain-security
  summary_line: TLSv1.2
slug: dexterstudios
tags:
- Visual Effects
- Virtual Production
- Digital Intermediate
- Immersive Content
- Sound Design
- Media Production
- Commercial Creatives
website: https://dexterstudios.com
---
