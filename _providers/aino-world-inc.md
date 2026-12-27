---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/aino-world-inc/plans/aino-world-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aino-world-inc-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/aino-world-inc/security/aino-world-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aino-world-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aino.world
- group: start
  title: ''
  type: SignUp
  url: https://app.aino.world
- group: commercial
  title: ''
  type: Pricing
  url: https://aino.world/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aino.world/tos/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aino.world/tos/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://medium.com/aino-world
- group: operate
  title: ''
  type: Support
  url: https://join.slack.com/t/aino-agents/shared_invite/zt-3sewq187l-6wRo~qYGcIBwE7Cjwsoj3w
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ainotech/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/aino_world
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@aino-world
- group: other
  href: https://artifacts.apis.io/aino-world-inc/privacy/aino-world-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aino-world-inc-privacy-policy.yml
created: '2026-07-17'
description: Aino World Inc. builds Aino, an AI-powered spatial analytics platform for architecture, urban planning, and real estate development teams. Aino automates site research by pulling zoning, parcel, transit, demographic, and environmental data from 10+ sources (Google Maps, Regrid, Rentcast, OpenStreetMap, Overture Maps, Microsoft Planetary Computer, Kontur.io, and the US Census), runs GIS-free spatial analysis, and generates presentation-ready maps and dashboards inside a shared, collaborative workspace. Coverage spans 400+ cities with thousands of reusable data layers and CAD/GeoJSON (DXF) exports. Backed by 500 Global. Programmatic API access is offered on the enterprise Business tier.
image: https://framerusercontent.com/images/7vnYOIbPRwODInaAzUvTifKAEY8.png
layout: provider
modified: '2026-07-17'
name: Aino World
nav: Providers
network: true
overview: 'Aino World is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spatial Analytics, Geospatial, GIS, and Mapping.


  Aino World''s developer surface includes signup flow, pricing, engineering blog, support, YouTube channel, and 8 more developer resources.'
plans:
- name: Aino World Plans Pricing
  plan_count: 4
  slug: aino-world-inc-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aino-world-inc/aino-world-inc-2026-07-25T195359.png
security:
- kind: domain-security
  name: Aino World Domain Security
  slug: aino-world-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aino-world-inc
tags:
- Company
- Spatial Analytics
- Geospatial
- GIS
- Mapping
- Location Intelligence
- Urban Planning
- Real Estate
- Artificial Intelligence
- Data
website: https://aino.world
---
