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
  href: https://artifacts.apis.io/prologium/security/prologium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prologium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prologium.com/
- group: company
  title: ''
  type: About
  url: https://prologium.com/about/
- group: company
  title: ''
  type: Blog
  url: https://prologium.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://prologium.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://prologium.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prologium.com/privacy-cookie/
- group: company
  title: ''
  type: Careers
  url: https://prologium.com/careers-apac/
- group: company
  title: ''
  type: Investors
  url: https://prologium.com/investors/
- group: auth
  title: ''
  type: Certifications
  url: https://prologium.com/certification/
- group: other
  title: ''
  type: Products
  url: https://prologium.com/products/
- group: other
  title: ''
  type: Technology
  url: https://prologium.com/tech/core-technology/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/13667317
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ProLogium
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/prologium
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/prologium.tech/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/prologium_stock/
- group: other
  href: https://artifacts.apis.io/prologium/privacy/prologium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prologium-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: ProLogium manufactures solid-state lithium ceramic battery cells, modules and packs — its site is a WordPress marketing and investor-relations presence with no developer section, and every contract-discovery path (/openapi.json, /swagger.json, /api-docs, /graphql, /llms.txt, /.well-known/agent-card.json) returns the same WordPress 404 template on both prologium.com and prologium.com.tw.
  evidence:
  - status: 404
    url: https://prologium.com/openapi.json
  - status: 404
    url: https://prologium.com/.well-known/agent-card.json
  - status: 404
    url: https://prologium.com/developers
  - status: 404
    url: https://prologium.com/llms.txt
  - status: 200
    url: https://prologium.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'ProLogium Technology Co., Ltd. is a Taiwanese energy-innovation company founded in 2006 that develops and manufactures next-generation solid-state lithium ceramic batteries built around a 100% ceramic separator. It commercialized its first solid-state cells in 2013, opened the world''s first giga-level solid-state lithium ceramic battery plant in Taoyuan, Taiwan in 2024, and operates a European R&D center at Paris-Saclay with a planned gigafactory in Dunkirk, France. Its product lines span FLCB, PLCB and LLCB cells plus battery modules and packs, targeting electric vehicles, energy storage systems, robotics, and consumer and industrial applications. ProLogium is a hardware manufacturer: it publishes no developer portal, no public API, and no machine-readable API contract of any kind.'
image: https://prologium.com/wp-content/uploads/2021/04/ProLogium-Group-fav.png
layout: provider
modified: '2026-08-05'
name: ProLogium Technology
nav: Providers
network: true
overview: 'ProLogium Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery, Solid-State Battery, Energy Storage, and Electric Vehicles.


  ProLogium Technology''s developer surface includes engineering blog, support, YouTube channel, and 15 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - taiwan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prologium/prologium-2026-09-02T152136.png
security:
- kind: domain-security
  name: ProLogium Technology Domain Security
  slug: prologium-domain-security
  summary_line: TLSv1.3
slug: prologium
tags:
- Company
- Battery
- Solid-State Battery
- Energy Storage
- Electric Vehicles
- Manufacturing
- Hardware
- Automotive
- Taiwan
website: https://prologium.com/
---
