---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open-Meteo Agentic Access
  operation_count: 9
  slug: open-meteo-agentic-access
  summary_line: 9 operations
api_count: 11
apis:
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Air Quality APIs API from Open-Meteo — 1 operation(s) for air quality apis.
  name: Open-Meteo Air Quality APIs API
  phrasing_intents:
  - id: getV1AirQuality
    intent: Get hourly air quality forecasts
    question: What is the current PM2.5 and ozone level for a location?
  phrasing_ops: 1
  slug: open-meteo-air-quality-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Climate Change APIs API from Open-Meteo — 1 operation(s) for climate change apis.
  name: Open-Meteo Climate Change APIs API
  phrasing_intents:
  - id: getV1Climate
    intent: Get daily climate data for a location
    question: What daily temperature and precipitation did a location see historically and into the future?
  phrasing_ops: 1
  slug: open-meteo-climate-change-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Elevation API API from Open-Meteo — 1 operation(s) for elevation api.
  name: Open-Meteo Elevation API
  phrasing_intents:
  - id: getV1Elevation
    intent: Get terrain elevation for coordinates
    question: What is the elevation of a point on the terrain?
  phrasing_ops: 1
  slug: open-meteo-elevation-api-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Ensemble Forecast APIs API from Open-Meteo — 1 operation(s) for ensemble forecast apis.
  name: Open-Meteo Ensemble Forecast APIs API
  phrasing_intents:
  - id: getV1Ensemble
    intent: Get an ensemble weather forecast
    question: Can I get probabilistic weather forecasts from several models for a location?
  phrasing_ops: 1
  slug: open-meteo-ensemble-forecast-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Flood APIs API from Open-Meteo — 1 operation(s) for flood apis.
  name: Open-Meteo Flood APIs API
  phrasing_intents:
  - id: getV1Flood
    intent: Get a river discharge forecast
    question: What is the forecasted river discharge for a location?
  phrasing_ops: 1
  slug: open-meteo-flood-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Historical Weather APIs API from Open-Meteo — 1 operation(s) for historical weather apis.
  name: Open-Meteo Historical Weather APIs API
  phrasing_intents:
  - id: getV1Archive
    intent: Get historical weather for a location
    question: What was the weather like at a location over a past date range?
  phrasing_ops: 1
  slug: open-meteo-historical-weather-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Marine Weather APIs API from Open-Meteo — 1 operation(s) for marine weather apis.
  name: Open-Meteo Marine Weather APIs API
  phrasing_intents:
  - id: getV1Marine
    intent: Get hourly marine weather forecasts
    question: What wave height, direction and period does the ocean have at a coastal location?
  phrasing_ops: 1
  slug: open-meteo-marine-weather-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Seasonal Forecast APIs API from Open-Meteo — 1 operation(s) for seasonal forecast apis.
  name: Open-Meteo Seasonal Forecast APIs API
  phrasing_intents:
  - id: getV1Seasonal
    intent: Get a seasonal weather forecast
    question: Can I get a seasonal forecast for a location up to 9 months ahead?
  phrasing_ops: 1
  slug: open-meteo-seasonal-forecast-apis-api
- baseURL: https://api.open-meteo.com
  baseurl_source: declared
  description: The Weather Forecast APIs API from Open-Meteo — 1 operation(s) for weather forecast apis.
  name: Open-Meteo Weather Forecast APIs API
  phrasing_intents:
  - id: getV1Forecast
    intent: Get a weather forecast for a location
    question: What will the weather be like in Paris over the next week?
  phrasing_ops: 1
  slug: open-meteo-weather-forecast-apis-api
- baseURL: https://geocoding-api.open-meteo.com
  baseurl_source: declared
  description: The Search API from Open-Meteo, for search.
  name: Open-Meteo Search API
  slug: open-meteo-search-api
- baseURL: https://geocoding-api.open-meteo.com
  baseurl_source: declared
  description: The Get API from Open-Meteo, for get.
  name: Open-Meteo Get API
  slug: open-meteo-get-api
artifact_total: 37
collections:
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs API
  slug: open-open-meteo-air-quality-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Climate Change APIs API
  slug: open-open-meteo-climate-change-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Elevation API API
  slug: open-open-meteo-elevation-api-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Ensemble Forecast APIs API
  slug: open-open-meteo-ensemble-forecast-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Flood APIs API
  slug: open-open-meteo-flood-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Historical Weather APIs API
  slug: open-open-meteo-historical-weather-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Marine Weather APIs API
  slug: open-open-meteo-marine-weather-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Seasonal Forecast APIs API
  slug: open-open-meteo-seasonal-forecast-apis-api
- collection_type: open
  name: Open-Meteo Air Quality Air Quality APIs Weather Forecast APIs API
  slug: open-open-meteo-weather-forecast-apis-api
common:
- group: design
  href: https://artifacts.apis.io/open-meteo/data-model/open-meteo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/open-meteo-data-model.yml
- group: design
  href: https://artifacts.apis.io/open-meteo/rules/open-meteo-rules.yml
  title: ''
  type: Spectral
  url: rules/open-meteo-rules.yml
- group: design
  href: https://artifacts.apis.io/open-meteo/rules/open-meteo-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/open-meteo-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/open-meteo/json-ld/open-meteo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/open-meteo-context.jsonld
- group: design
  href: https://artifacts.apis.io/open-meteo/vocabulary/open-meteo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-meteo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/open-meteo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/open-meteo/errors/open-meteo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/open-meteo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/open-meteo/conformance/open-meteo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-meteo-conformance.yml
- group: other
  href: https://artifacts.apis.io/open-meteo/overlays/open-meteo-air-quality-apis-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/open-meteo-air-quality-apis-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/open-meteo/hosts/open-meteo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-meteo-hosts.yml
- group: build
  href: https://artifacts.apis.io/open-meteo/integrations/open-meteo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/open-meteo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/open-meteo/vendors/open-meteo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-meteo-vendors.yml
- group: build
  href: https://artifacts.apis.io/open-meteo/packages/open-meteo-packages.yml
  title: ''
  type: SDKs
  url: packages/open-meteo-packages.yml
- group: build
  href: https://artifacts.apis.io/open-meteo/packages/open-meteo-packages.yml
  title: ''
  type: Packages
  url: packages/open-meteo-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://open-meteo.com/en/terms
- group: start
  title: ''
  type: Login
  url: https://dashboard.open-meteo.com/login
- group: other
  href: https://artifacts.apis.io/open-meteo/capabilities/open-meteo-capability-edges.yml
  title: Open-Meteo Business Capability Map
  type: CapabilityMap
  url: capabilities/open-meteo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/open-meteo/agentic-access/open-meteo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-meteo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-meteo/security/open-meteo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-meteo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://open-meteo.com
- group: docs
  title: ''
  type: Documentation
  url: https://open-meteo.com/en/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/open-meteo
- group: company
  title: ''
  type: Blog
  url: https://openmeteo.substack.com
- group: commercial
  title: ''
  type: Pricing
  url: https://open-meteo.com/en/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.open-meteo.com
- group: other
  title: ''
  type: X
  url: https://x.com/open_meteo
- group: commercial
  href: https://artifacts.apis.io/open-meteo/plans/open-meteo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-meteo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-meteo/rate-limits/open-meteo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-meteo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-meteo/finops/open-meteo-finops.yml
  title: ''
  type: FinOps
  url: finops/open-meteo-finops.yml
coverage:
  checked: '2026-12-10'
  detail: Provider documentation pages are HTML without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://open-meteo.com/en/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Open-Meteo is an open-source weather API that provides free global weather forecasts, historical reanalysis data, marine conditions, air quality indexes, and long-range climate projections through a simple REST interface requiring no API key for non-commercial use. The service aggregates data from over 30 weather models provided by 15+ national meteorological services including ECMWF, NOAA GFS, DWD ICON, Météo-France, and JMA, delivering resolutions from 1 km to 11 km updated every 1 to 6 hours. Historical data extends back to 1940 via ERA5 reanalysis, giving developers and researchers access to consistent long-term climate records alongside real-time forecasts. Commercial users who need dedicated server capacity, higher throughput, and access to extended APIs such as ensemble forecasts, seasonal outlooks, satellite radiation, and climate change projections can subscribe to paid plans priced at a flat monthly rate with no per-call overage charges. The entire server infrastructure
  is open-source under the AGPLv3 license and can be self-hosted, while the underlying weather data is released under CC BY 4.0.
examples:
- key_count: 9
  name: Open-Meteo Air Quality Example
  slug: open-meteo-air-quality-example
- key_count: 1
  name: Open-Meteo Elevation Example
  slug: open-meteo-elevation-example
- key_count: 2
  name: Open-Meteo Geocoding Example
  slug: open-meteo-geocoding-example
- key_count: 9
  name: Open-Meteo Weather Forecast Example
  slug: open-meteo-weather-forecast-example
finops:
- has_sources: false
  method: generated
  name: Open-Meteo Finops
  primary_unit: ''
  service_category: ''
  slug: open-meteo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-meteo.png
json_schemas:
- name: Open-Meteo Air Quality Response
  property_count: 9
  slug: open-meteo-air-quality-response
- name: Open-Meteo Error Response
  property_count: 2
  slug: open-meteo-error-response
- name: Location
  property_count: 20
  slug: open-meteo-location
- name: SearchResults
  property_count: 2
  slug: open-meteo-search-results
- name: Open-Meteo Weather Response
  property_count: 11
  slug: open-meteo-weather-response
jsonld:
- class_count: 10
  name: Open Meteo Context
  property_count: 59
  slug: open-meteo-context
layout: provider
modified: '2026-09-16'
name: Open-Meteo
nav: Providers
network: true
overview: 'Open-Meteo publishes 11 API contracts indexed on the [APIs.io](https://apis.io/) network, including Air Quality APIs API, Climate Change APIs API, Elevation API, and 8 more. Tagged areas include Weather, Forecast, Historical Weather, Air Quality, and Marine.


  The Open-Meteo catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Open-Meteo''s developer surface includes documentation, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: Open-Meteo Plans Pricing
  plan_count: 4
  slug: open-meteo-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 4
  name: Open-Meteo Rate Limits
  slug: open-meteo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Open-Meteo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: open-meteo-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Open-Meteo API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 8
    warn: 4
  slug: open-meteo-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 42.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.05
  coverage:
    artifact_dirs: 32
    catalog_earned: 71.4
    catalog_earned_first_party: 0.0
    catalog_gap: 43.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 45.5
    contract_quality: 56.6
    developer_ergonomics: 24.9
    discoverability: 71.4
    operational_transparency: 31.0
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 18.2
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/open-meteo/open-meteo-2026-06-20T190840.png
security:
- kind: domain-security
  name: Open-Meteo Domain Security
  slug: open-meteo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: open-meteo
tags:
- Weather
- Forecast
- Historical Weather
- Air Quality
- Marine
- Climate
- Open Source
- Free
website: https://open-meteo.com
---
