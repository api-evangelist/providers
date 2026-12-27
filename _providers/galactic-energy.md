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
  url: https://www.galactic-energy.cn/
- group: company
  title: ''
  type: About
  url: https://www.galactic-energy.cn/index.php/En/List/cid/23
- group: company
  title: Galactic Energy News
  type: Blog
  url: https://www.galactic-energy.cn/index.php/En/List/cid/24
- group: company
  title: ''
  type: Careers
  url: https://www.galactic-energy.cn/index.php/En/List/cid/22
- group: other
  title: 文档中心 — launch vehicle user manuals (PDF, Chinese)
  type: Resources
  url: https://www.galactic-energy.cn/index.php/List/cid/29
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/galactic-energy-stock
- group: auth
  href: https://artifacts.apis.io/galactic-energy/security/galactic-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/galactic-energy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/galactic-energy/llms/galactic-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/galactic-energy-llms.txt
created: '2026-08-04'
description: 'Galactic Energy (星河动力航天 — Galactic Energy (Beijing) Space Technology Co., Ltd.) is a private Chinese commercial launch company founded on 6 February 2018 and headquartered in Beijing E-Town. It builds and flies the Ceres family of solid-propellant small-lift rockets (Ceres-1, the sea-launched Ceres-1S, and the larger 3.35 m Ceres-2) and is developing the partly reusable liquid oxygen/kerosene Pallas-1 and Pallas-2 medium-lift vehicles, the Eros vehicle, the Welkin (苍穹) CQ-series liquid propellant engines, and the Edge attitude and orbital control system. Its public web surface is a corporate marketing site at galactic-energy.cn carrying product pages, a launch plan, completed-mission history, a news feed, careers listings, a Chinese-language document centre of launch-vehicle user manuals (PDF), and an HTML launch-reservation form. Contract discovery on 2026-08-04 found no developer portal, no API documentation and no machine-readable API surface of any kind: every probe for
  OpenAPI/Swagger, GraphQL, MCP, an A2A agent card, /llms.txt, robots.txt and the full /.well-known/ discovery set returned HTTP 404 on every galactic-energy.cn host, and no api./developer./docs. subdomain resolves. This profile is therefore identity and domain-security only.'
image: https://www.galactic-energy.cn/Uploads/2025-09-16/68c841b3566d2.png
layout: provider
modified: '2026-08-04'
name: Galactic Energy
nav: Providers
network: true
overview: 'Galactic Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Spaceflight, and Launch Services.


  Galactic Energy''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/galactic-energy/galactic-energy-2026-08-07T165659.png
security:
- kind: domain-security
  name: Galactic Energy Domain Security
  slug: galactic-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: galactic-energy
tags:
- Company
- Aerospace
- Space
- Spaceflight
- Launch Services
- Small Satellite Launch
- Rocket Engines
- Reusable Launch Vehicles
- Manufacturing
- China
website: https://www.galactic-energy.cn/
---
