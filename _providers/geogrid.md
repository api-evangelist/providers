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
  href: https://artifacts.apis.io/geogrid/security/geogrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geogrid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.egeogrid.com
- group: company
  title: ''
  type: About
  url: https://www.egeogrid.com/company/about/
- group: operate
  title: ''
  type: Support
  url: https://www.egeogrid.com/support/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.egeogrid.com/media/press/
- group: company
  title: ''
  type: Newsletter
  url: https://egeogrid.stibee.com/
created: '2026-07-17'
description: Geogrid Co., Ltd. is a South Korean smart-building water technology company behind BLOS ("Building Oasis"), an integrated building-level water purification and monitoring system. BLOS delivers drinkable water from every tap using chemical-free ionization to eliminate rust, scale, and biofilm, and pairs it with real-time monitoring of water quality, usage, carbon emissions, and consumption plus predictive analytics for pipe condition, contamination risk, and filter replacement. Geogrid targets schools, hotels and resorts, public institutions, and healthcare facilities, and offers a BLOS Care membership service. The company is based at Seoul Startup Hub Seongsu, holds 21 registered patents, and has been recognized with venture certification, ESG awards, and selection as a Korean representative for WSA 2026. This profile was surfaced as a 500 Global portfolio lead and enriched from the company's public website.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/geogrid.png
layout: provider
modified: '2026-07-19'
name: GeoGrid
nav: Providers
network: true
overview: 'GeoGrid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water Management, Water Purification, Smart Buildings, and IoT.


  GeoGrid''s developer surface includes support, engineering blog, and 4 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 4.1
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
screenshot: https://apis.io/screenshots/geogrid/geogrid-2026-08-07T165645.png
security:
- kind: domain-security
  name: GeoGrid Domain Security
  slug: geogrid-domain-security
  summary_line: TLSv1.3 · DMARC
slug: geogrid
tags:
- Company
- Water Management
- Water Purification
- Smart Buildings
- IoT
- Water Quality Monitoring
- ESG
- South Korea
website: https://www.egeogrid.com
---
