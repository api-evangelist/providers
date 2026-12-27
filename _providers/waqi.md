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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: World Air Quality Index (WAQI) Agentic Access
  operation_count: 5
  slug: waqi-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.waqi.info
  baseurl_source: declared
  conformant_ops: 1
  description: Air quality feed endpoints for city, geo, and IP-based queries
  name: World Air Quality Index (WAQI) Feed API
  slug: waqi-feed-api
- baseURL: https://api.waqi.info
  baseurl_source: declared
  conformant_ops: 0
  description: Map tile and station boundary queries
  name: World Air Quality Index (WAQI) Map API
  slug: waqi-map-api
- baseURL: https://api.waqi.info
  baseurl_source: declared
  conformant_ops: 1
  description: Search for monitoring stations by keyword
  name: World Air Quality Index (WAQI) Search API
  slug: waqi-search-api
artifact_total: 18
collections:
- collection_type: open
  name: World Air Quality Index (WAQI) JSON Feed API
  slug: open-waqi-feed-api
- collection_type: open
  name: World Air Quality Index (WAQI) JSON Feed Map API
  slug: open-waqi-map-api
- collection_type: open
  name: World Air Quality Index (WAQI) JSON Feed Search API
  slug: open-waqi-search-api
common:
- group: agent
  href: https://artifacts.apis.io/waqi/agentic-access/waqi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/waqi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/waqi/security/waqi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waqi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/waqi/authentication/waqi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/waqi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://waqi.info/
- group: company
  title: ''
  type: Website
  url: https://aqicn.org/
- group: docs
  title: ''
  type: Documentation
  url: https://aqicn.org/json-api/doc/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/waqi-dev-community
- group: commercial
  title: ''
  type: Pricing
  url: https://aqicn.org/api/
- group: commercial
  href: https://artifacts.apis.io/waqi/plans/waqi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/waqi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/waqi/rate-limits/waqi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/waqi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/waqi/finops/waqi-finops.yml
  title: ''
  type: FinOps
  url: finops/waqi-finops.yml
created: '2026-06-13'
description: The World Air Quality Index (WAQI) REST API provides real-time air quality data, AQI readings, pollutant measurements, and station data for more than 12,000 monitoring stations worldwide. The API delivers city-level and station-level air quality index values for pollutants including PM2.5, PM10, NO2, CO, SO2, and Ozone, along with geo-location queries, weather conditions, and 3-8 day forecast data. Access is free for non-commercial use and requires a token obtained from the Air Quality Open Data Platform.
examples:
- key_count: 2
  name: City Feed Response
  slug: city-feed-response
- key_count: 2
  name: Map Bounds Response
  slug: map-bounds-response
- key_count: 2
  name: Search Response
  slug: search-response
finops:
- has_sources: false
  method: generated
  name: World Air Quality Index (WAQI) Finops
  primary_unit: ''
  service_category: ''
  slug: waqi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/waqi.png
json_schemas:
- name: WAQI Feed Response
  property_count: 2
  slug: waqi-feed-response
jsonld:
- class_count: 3
  name: Waqi Context
  property_count: 44
  slug: waqi-context
layout: provider
modified: '2026-06-13'
name: World Air Quality Index (WAQI)
nav: Providers
network: true
overview: 'World Air Quality Index (WAQI) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Feed API, Map API, and Search API. Tagged areas include Air Quality, AQI, Environment, Pollution, and Real-Time Data.


  The World Air Quality Index (WAQI) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  World Air Quality Index (WAQI)''s developer surface includes authentication, documentation, pricing, and 8 more developer resources.'
plans:
- name: World Air Quality Index (WAQI) Plans Pricing
  plan_count: 2
  slug: waqi-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: World Air Quality Index (WAQI) Rate Limits
  slug: waqi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: World Air Quality Index (WAQI) — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: waqi-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 13.3
      score: 12.4
      weight: 0.15
    base: 32.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.95
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 65.3
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/waqi/waqi-2026-06-20T201226.png
security:
- kind: authentication
  name: World Air Quality Index (WAQI) Authentication
  slug: waqi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: World Air Quality Index (WAQI) Domain Security
  slug: waqi-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: waqi
tags:
- Air Quality
- AQI
- Environment
- Pollution
- Real-Time Data
- Weather
- IoT
- Open Data
website: https://waqi.info/
---
