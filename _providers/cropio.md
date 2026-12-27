---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Create, list, get, update, and delete fields, field groups, field shapes (boundaries in multiple geo formats), and land parcels. Fields carry calculated/legal/tillable area, administrative location, a
  name: Cropio Fields API
  slug: cropio-fields-api
- description: Manage crops (name, season type, base crop, color scheme), seasons (year, start/end date), production cycles, and growth stage / growth scale tracking used to plan and record what is planted on a fiel
  name: Cropio Crops API
  slug: cropio-crops-api
- description: Read-only access to per-field and per-field-group satellite images - capture date, source satellite, cloud/cirrus/data coverage, and min/max/mean NDVI values - plus NDVI grid data for zoning and veget
  name: Cropio Satellite Imagery API
  slug: cropio-satellite-imagery-api
- description: Read-only weather station data (real and virtual stations) keyed by geoposition, including a rolling 24-hour hourly current_weather array (precipitation, air temperature, and related measurements) and
  name: Cropio Weather API
  slug: cropio-weather-api
- description: Create and manage scouting tasks and manual tasks assigned to a field and a responsible user, plus the field scout reports, scout report points, and plant threat findings recorded against them, and ag
  name: Cropio Scouting & Tasks API
  slug: cropio-scouting-and-tasks-api
- description: Manage machines, implements, and machine tasks (driver, work type, field, start/end time), plus GPS logger data - raw and hourly-aggregated positions, speed, and distance per machine - polled over HTT
  name: Cropio Machinery & Telematics API
  slug: cropio-machinery-telematics-api
- description: 'Read and write yield maps (per-field moisture/yield/applied property maps tied to a field work result), harvest weighings and transportations, and productivity/yield estimates and their history, used '
  name: Cropio Yield & Harvest API
  slug: cropio-yield-and-harvest-api
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/cropio/security/cropio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cropio-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cropio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cropio
- group: company
  title: ''
  type: Website
  url: https://operations.cropwise.com
- group: docs
  title: ''
  type: Documentation
  url: https://cropwiseoperations.docs.apiary.io/
- group: commercial
  href: https://artifacts.apis.io/cropio/plans/cropio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cropio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cropio/rate-limits/cropio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cropio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cropio/finops/cropio-finops.yml
  title: ''
  type: FinOps
  url: finops/cropio-finops.yml
created: '2026-07-03'
description: Cropio was an independent Eastern European farm management and precision agriculture platform (fields, satellite/NDVI imagery, weather, scouting, machinery telematics, and yield) founded in 2013. Syngenta acquired Cropio in September 2019 and folded it into its Cropwise digital agriculture portfolio; the product now operates as Cropwise Operations, and cropio.com redirects to operations.cropwise.com. The original Cropio API v3 was not shut down - it continues to run as the documented Cropwise Operations Platform API v3, reachable at operations.cropwise.com/api/v3 (the legacy cropio.com/api/v3 host has redirected there since April 1, 2022). It is a per-account HTTP JSON REST API (not a self-serve developer marketplace) - a Cropwise Operations login is required to obtain a USER_API_TOKEN, and there is no published self-signup API key flow or API-specific price list. Syngenta separately launched a broader "Cropwise Open Platform" for partners in 2025, which is a distinct, newer
  developer program outside the scope of this entry.
finops:
- has_sources: true
  method: generated
  name: Cropio Finops
  primary_unit: ''
  service_category: Agriculture Technology and Farm Management
  slug: cropio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cropio.png
layout: provider
modified: '2026-07-03'
name: Cropio
nav: Providers
network: true
overview: 'Cropio is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, AgTech, Precision Agriculture, Farm Management, and Satellite Imagery.


  Cropio''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: Cropio Plans Pricing
  plan_count: 3
  slug: cropio-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Cropio Rate Limits
  slug: cropio-rate-limits
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 11.6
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
screenshot: https://apis.io/screenshots/cropio/cropio-2026-07-25T210746.png
security:
- kind: domain-security
  name: Cropio Domain Security
  slug: cropio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cropio
tags:
- Agriculture
- AgTech
- Precision Agriculture
- Farm Management
- Satellite Imagery
- NDVI
- Weather
- Telematics
- Syngenta
- Cropwise
website: https://operations.cropwise.com
---
