---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Stormglass Agentic Access
  operation_count: 10
  slug: stormglass-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Solar and lunar astronomical data including sunrise, sunset, moon phases
  name: Stormglass Astronomy API
  slug: stormglass-astronomy-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Biological and oceanographic data including chlorophyll and nutrients
  name: Stormglass Bio API
  slug: stormglass-bio-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Global elevation and bathymetry data
  name: Stormglass Elevation API
  slug: stormglass-elevation-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Marine environment data including waves, currents, and water temperature
  name: Stormglass Marine API
  slug: stormglass-marine-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Solar radiation and UV index data
  name: Stormglass Solar API
  slug: stormglass-solar-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Tidal data including extremes, sea level, and tide station listings
  name: Stormglass Tides API
  slug: stormglass-tides-api
- baseURL: https://api.stormglass.io/v2
  baseurl_source: declared
  description: Point weather forecasts and historical weather data
  name: Stormglass Weather API
  slug: stormglass-weather-api
artifact_total: 38
collections:
- collection_type: postman
  name: Stormglass Astronomy API
  slug: postman-stormglass-astronomy-api
- collection_type: postman
  name: Stormglass Astronomy Bio API
  slug: postman-stormglass-bio-api
- collection_type: postman
  name: Stormglass Astronomy Elevation API
  slug: postman-stormglass-elevation-api
- collection_type: postman
  name: Stormglass Astronomy Marine API
  slug: postman-stormglass-marine-api
- collection_type: postman
  name: Stormglass Astronomy Solar API
  slug: postman-stormglass-solar-api
- collection_type: postman
  name: Stormglass Astronomy Tides API
  slug: postman-stormglass-tides-api
- collection_type: postman
  name: Stormglass Astronomy Weather API
  slug: postman-stormglass-weather-api
- collection_type: open
  name: Stormglass Astronomy API
  slug: open-stormglass-astronomy-api
- collection_type: open
  name: Stormglass Astronomy Bio API
  slug: open-stormglass-bio-api
- collection_type: open
  name: Stormglass Astronomy Elevation API
  slug: open-stormglass-elevation-api
- collection_type: open
  name: Stormglass Astronomy Marine API
  slug: open-stormglass-marine-api
- collection_type: open
  name: Stormglass Astronomy Solar API
  slug: open-stormglass-solar-api
- collection_type: open
  name: Stormglass Astronomy Tides API
  slug: open-stormglass-tides-api
- collection_type: open
  name: Stormglass Astronomy Weather API
  slug: open-stormglass-weather-api
- collection_type: open
  name: Stormglass API
  slug: open-stormglass
common:
- group: commercial
  href: https://artifacts.apis.io/stormglass/plans/stormglass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stormglass-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stormglass/rate-limits/stormglass-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stormglass-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stormglass/finops/stormglass-finops.yml
  title: ''
  type: FinOps
  url: finops/stormglass-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/stormglass/overview
- group: agent
  href: https://artifacts.apis.io/stormglass/agentic-access/stormglass-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stormglass-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stormglass/security/stormglass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stormglass-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stormglass/authentication/stormglass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stormglass-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stormglassio
- group: start
  title: ''
  type: Portal
  url: https://stormglass.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stormglass.io/
- group: start
  title: ''
  type: Signup
  url: https://stormglass.io/register
- group: commercial
  title: ''
  type: Pricing
  url: https://stormglass.io/pricing
- group: company
  title: ''
  type: Website
  url: https://stormglass.io/
- group: company
  title: ''
  type: Blog
  url: https://stormglass.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stormglass.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stormglass.io/privacy-policy/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/stormglass
- group: commercial
  href: https://artifacts.apis.io/stormglass/terms/stormglass-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stormglass-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stormglass/eligibility/stormglass-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stormglass-eligibility.yml
created: '2025-05-02'
description: Stormglass provides a global marine and weather API delivering high-resolution forecasts, historical data, and environmental measurements for any coordinate on Earth. The platform aggregates data from multiple authoritative sources including NOAA, ECMWF, DWD, and others to provide weather point forecasts, marine data, tidal information, solar and astronomical data, biological oceanographic data, and elevation/bathymetry data. Used widely for maritime navigation, renewable energy forecasting, outdoor activity planning, and environmental monitoring applications.
examples:
- key_count: 2
  name: Stormglass Get Astronomy Point Example
  slug: stormglass-get-astronomy-point-example
- key_count: 2
  name: Stormglass Get Tide Extremes Example
  slug: stormglass-get-tide-extremes-example
- key_count: 2
  name: Stormglass Get Weather Point Example
  slug: stormglass-get-weather-point-example
finops:
- has_sources: true
  method: derived
  name: Stormglass Finops
  primary_unit: subscription
  service_category: ''
  slug: stormglass-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stormglass.png
json_schemas:
- name: Tide Extremes Response
  property_count: 2
  slug: stormglass-tide-extremes
- name: Weather Point Response
  property_count: 2
  slug: stormglass-weather-point
json_structures:
- name: Stormglass Weather Point Structure
  property_count: 0
  slug: stormglass-weather-point-structure
jsonld:
- class_count: 16
  name: Stormglass Context
  property_count: 19
  slug: stormglass-context
layout: provider
modified: '2026-05-19'
name: Stormglass
nav: Providers
network: true
overview: 'Stormglass publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Astronomy API, Bio API, Elevation API, and 4 more. Tagged areas include Astronomy, Bio, Climate, Elevation, and Forecasting.


  The Stormglass catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Stormglass'' developer surface includes authentication, developer portal, documentation, signup flow, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Stormglass Plans Pricing
  plan_count: 5
  slug: stormglass-plans-pricing
- name: Stormglass Price Estimates
  plan_count: 0
  slug: stormglass-price-estimates
random_paper: 11
rate_limits:
- limit_count: 5
  name: Stormglass Rate Limits
  slug: stormglass-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Stormglass — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: stormglass-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Stormglass API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 5
  slug: stormglass-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 44.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.9
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.5
    catalog_earned_first_party: 12.0
    catalog_gap: 44.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 13.6
    contract_quality: 67.9
    developer_ergonomics: 25.0
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/stormglass/stormglass-2026-06-20T194607.png
security:
- kind: authentication
  name: Stormglass Authentication
  slug: stormglass-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Stormglass Domain Security
  slug: stormglass-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stormglass
tags:
- Astronomy
- Bio
- Climate
- Elevation
- Forecasting
- Marine
- Ocean
- Solar
- Tides
- Weather
- Wind
website: https://stormglass.io/
---
