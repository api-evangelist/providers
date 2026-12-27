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
- group: company
  title: ''
  type: Website
  url: https://www.terawatt-technology.com/
- group: operate
  title: ''
  type: Support
  url: https://www.terawatt-technology.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/terawatt-technology-inc
- group: auth
  href: https://artifacts.apis.io/terawatt-technology/security/terawatt-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terawatt-technology-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/terawatt-technology/llms/terawatt-technology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terawatt-technology-llms.txt
coverage:
  checked: '2026-08-30'
  detail: TeraWatt Technology manufactures lithium-ion battery cells for EV, eVTOL and grid-storage OEMs; its entire public surface is a four-anchor Webflow marketing site (Vision, News, Careers, Contact) with no developer section, and api./developer./docs.terawatt-technology.com do not resolve in DNS at all.
  evidence:
  - status: 200
    url: https://www.terawatt-technology.com/
  - status: 404
    url: https://www.terawatt-technology.com/openapi.json
  - status: 404
    url: https://www.terawatt-technology.com/.well-known/api-catalog
  - status: 404
    url: https://www.terawatt-technology.com/.well-known/agent-card.json
  - status: 404
    url: https://www.terawatt-technology.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-30'
description: 'TeraWatt Technology Inc. is a next-generation lithium-ion battery company founded in 2020 by Ken Ogata (CEO) and Yifan Tang, headquartered in California with an R&D center in Santa Clara and operations in Japan, including its first mass-production facility in Shizuoka. The company develops, manufactures and commercializes lithium-ion cells engineered for ultra-high energy density, high power output, improved safety and competitive cost, aimed at electric vehicles, drones, eVTOL aircraft and grid-scale energy-storage systems. It closed a Series C round with investors including Khosla Ventures, Temasek, JIC Venture Growth Investments, JBIC, JERA and ITOCHU Technology Ventures. TeraWatt Technology is a hardware manufacturer: it publishes no public API, developer portal, machine-readable contract or SDK, which was verified by probing its only public host rather than assumed.'
image: https://cdn.prod.website-files.com/62c28e77ff36a9cee41c7444/62c928f69749a0f46b7f2eb7_web-tab-thumbnail.png
layout: provider
modified: '2026-08-30'
name: TeraWatt Technology
nav: Providers
network: true
overview: 'TeraWatt Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Batteries, Energy Storage, Lithium-Ion, and Electric Vehicles.


  TeraWatt Technology''s developer surface includes support and 4 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/terawatt-technology/terawatt-technology-2026-09-02T163128.png
security:
- kind: domain-security
  name: TeraWatt Technology Domain Security
  slug: terawatt-technology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: terawatt-technology
tags:
- Company
- Batteries
- Energy Storage
- Lithium-Ion
- Electric Vehicles
- Manufacturing
- Clean Energy
- Hardware
website: https://www.terawatt-technology.com/
---
