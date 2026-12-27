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
- description: 'Single REST surface for vehicle specifications, VIN history, MOT records, parts fitment, valuations and property listings. Operations could not be enumerated: the API reference is behind a sign-in and'
  name: PlotAPI REST API
  slug: plotapi-rest-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/plotapi/security/plotapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plotapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plotapi.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plotapi.co/dashboard/docs
- group: docs
  title: ''
  type: Documentation
  url: https://plotapi.co/dashboard/docs
- group: start
  title: ''
  type: SignUp
  url: https://plotapi.co/dashboard
- group: company
  title: ''
  type: Blog
  url: https://plotapi.co/blog
created: '2026-08-19'
description: Automotive and property data API. The published surface covers US VIN histories and vehicle specifications, UK MOT records, auto parts fitment catalogues, vehicle valuations, and property listings for the UK and US markets, served as typed JSON over a single REST endpoint. Positioned for AI agents and for developers who would otherwise integrate several gated data sources separately. The product is real and live; what is not public is the interface — documentation, the API reference and key issuance all sit behind an account sign-in, and the machine-readable artifacts the site advertises are not currently served.
layout: provider
modified: '2026-08-19'
name: PlotAPI
nav: Providers
network: true
overview: 'PlotAPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Vehicle Data, VIN, MOT, and Auto Parts.


  PlotAPI''s developer surface includes documentation, signup flow, engineering blog, and 3 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - north-america
    - united-kingdom-ireland
  previous_composite: 10.5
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
screenshot: https://apis.io/screenshots/plotapi/plotapi-2026-09-02T151541.png
security:
- kind: domain-security
  name: PlotAPI Domain Security
  slug: plotapi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plotapi
tags:
- Automotive
- Vehicle Data
- VIN
- MOT
- Auto Parts
- Vehicle Valuation
- Real Estate
- Property Data
- United Kingdom
- United States
website: https://plotapi.co
---
