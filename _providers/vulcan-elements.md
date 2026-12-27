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
- group: auth
  href: https://artifacts.apis.io/vulcan-elements/security/vulcan-elements-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vulcan-elements-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vulcanelements.com/
- group: company
  title: ''
  type: Blog
  url: https://vulcanelements.com/updates/
- group: company
  title: ''
  type: BlogRSS
  url: https://vulcanelements.com/feed/
- group: company
  title: ''
  type: Careers
  url: https://vulcanelements.com/careers/
coverage:
  checked: '2026-08-05'
  detail: Vulcan Elements manufactures physical sintered NdFeB rare earth magnets, and its entire web presence is a three-page WordPress marketing site (home, Benson site expansion, careers) plus an updates feed — /api, /developers, /docs and every /.well-known/ path return a hard 404, and no api., docs. or developer. subdomain resolves at all.
  evidence:
  - status: 404
    url: https://vulcanelements.com/developers
  - status: 404
    url: https://vulcanelements.com/api
  - status: 404
    url: https://vulcanelements.com/openapi.json
  - status: 404
    url: https://vulcanelements.com/.well-known/agent-card.json
  - status: 200
    url: https://vulcanelements.com/page-sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'Vulcan Elements is a United States manufacturer of sintered permanent neodymium-iron-boron (NdFeB) rare earth magnets, founded in 2023 and headquartered in Research Triangle Park, North Carolina. The company produces high-performance rare earth magnets domestically for defense and commercial applications — the components that convert electricity into motion in motors, drones, robotics, vehicles and consumer electronics — as an alternative to a supply chain concentrated in China. In 2025 it announced a $65 million Series A, a $620 million loan from the Pentagon''s Office of Strategic Capital, and a $1.4 billion partnership with the U.S. government and ReElement Technologies to build a vertically integrated domestic magnet supply chain, including a nearly $1 billion, 1,000-job magnet factory in Benson, Johnston County, North Carolina. Vulcan Elements is a physical-goods manufacturer: it publishes no public API, developer portal, SDK or machine-readable specification.'
image: https://vulcanelements.com/wp-content/uploads/2024/06/header-logo.svg
layout: provider
modified: '2026-08-05'
name: Vulcan Elements
nav: Providers
network: true
overview: 'Vulcan Elements is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Rare Earth Magnets, Advanced Materials, and Critical Minerals.


  Vulcan Elements'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
  coverage:
    artifact_dirs: 5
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vulcan-elements/vulcan-elements-2026-09-02T170323.png
security:
- kind: domain-security
  name: Vulcan Elements Domain Security
  slug: vulcan-elements-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vulcan-elements
tags:
- Company
- Manufacturing
- Rare Earth Magnets
- Advanced Materials
- Critical Minerals
- Supply Chain
- Defense
- Hardware
website: https://vulcanelements.com/
---
