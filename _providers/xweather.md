---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: verified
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Xweather Agentic Access
  operation_count: 10
  slug: xweather-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Air quality index and pollutant data
  name: Xweather Air Quality API
  slug: xweather-air-quality-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Severe weather alerts and warnings
  name: Xweather Alerts API
  slug: xweather-alerts-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Current and historical weather conditions
  name: Xweather Conditions API
  slug: xweather-conditions-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Wildfire data
  name: Xweather Fires API
  slug: xweather-fires-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Weather forecasts
  name: Xweather Forecasts API
  slug: xweather-forecasts-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Lightning strike data and nowcasts
  name: Xweather Lightning API
  slug: xweather-lightning-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Marine and ocean weather data
  name: Xweather Maritime API
  slug: xweather-maritime-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Weather station observations
  name: Xweather Observations API
  slug: xweather-observations-api
- baseURL: https://data.api.xweather.com
  baseurl_source: declared
  description: Tropical cyclone and hurricane data
  name: Xweather Tropical API
  slug: xweather-tropical-api
artifact_total: 73
collections:
- collection_type: open
  name: Xweather Weather Air Quality API
  slug: open-xweather-air-quality-api
- collection_type: open
  name: Xweather Weather Air Quality Alerts API
  slug: open-xweather-alerts-api
- collection_type: open
  name: Xweather Weather Air Quality Conditions API
  slug: open-xweather-conditions-api
- collection_type: open
  name: Xweather Weather Air Quality Fires API
  slug: open-xweather-fires-api
- collection_type: open
  name: Xweather Weather Air Quality Forecasts API
  slug: open-xweather-forecasts-api
- collection_type: open
  name: Xweather Weather Air Quality Lightning API
  slug: open-xweather-lightning-api
- collection_type: open
  name: Xweather Weather Air Quality Maritime API
  slug: open-xweather-maritime-api
- collection_type: open
  name: Xweather Weather Air Quality Observations API
  slug: open-xweather-observations-api
- collection_type: open
  name: Xweather Weather Air Quality Tropical API
  slug: open-xweather-tropical-api
- collection_type: open
  name: Xweather Weather API
  slug: open-xweather-weather-api
common:
- group: other
  href: https://artifacts.apis.io/xweather/capabilities/xweather-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/xweather-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/xweather/plans/xweather-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xweather-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xweather/rate-limits/xweather-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xweather-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xweather/finops/xweather-finops.yml
  title: ''
  type: FinOps
  url: finops/xweather-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.xweather.com/blog/category/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.xweather.com/feed.xml
- group: agent
  href: https://artifacts.apis.io/xweather/agentic-access/xweather-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xweather-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xweather/security/xweather-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xweather-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xweather/authentication/xweather-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xweather-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vaisala-xweather
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xweather
- group: company
  title: ''
  type: Website
  url: https://xweather.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.xweather.com/docs/weather-api
- group: docs
  title: ''
  type: APIReference
  url: https://www.xweather.com/docs/weather-api/endpoints
- group: auth
  title: ''
  type: Authentication
  url: https://www.xweather.com/docs/weather-api/getting-started/authentication
- group: start
  title: ''
  type: Signup
  url: https://www.xweather.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.xweather.com/weather-api
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/openapi/xweather-weather-api-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/json-schema/xweather-location-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/json-schema/xweather-conditions-observation-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/json-schema/xweather-forecast-period-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/json-schema/xweather-alert-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/json-schema/xweather-lightning-strike-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/json-schema/xweather-air-quality-observation-schema.json
- group: design
  title: ''
  type: JSONStructure
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/json-structure/xweather-weather-api-structure.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/json-ld/xweather-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/vocabulary/xweather-vocabulary.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/rules/xweather-rules.yml
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/examples/xweather-get-conditions-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/examples/xweather-get-forecasts-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/examples/xweather-get-alerts-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/examples/xweather-get-lightning-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/examples/xweather-get-air-quality-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/examples/xweather-list-tropical-cyclones-example.json
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/xweather/refs/heads/main/examples/xweather-get-maritime-example.json
- group: company
  title: ''
  type: Blog
  url: https://www.xweather.com/blog
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/vaisala-xweather/xweather-agent-skills
created: '2024-11-08'
description: Xweather, a Vaisala company, provides weather data APIs delivering science-backed, hyper-local weather intelligence for operational applications. The Xweather Weather API exposes current conditions, forecasts, severe weather alerts, lightning data, air quality, observations, wildfire information, tropical cyclone tracks, and maritime weather through a single REST API. Authentication uses a client_id and client_secret passed as query parameters or HTTP headers.
examples:
- key_count: 3
  name: Xweather Get Air Quality Example
  slug: xweather-get-air-quality-example
- key_count: 3
  name: Xweather Get Alerts Example
  slug: xweather-get-alerts-example
- key_count: 3
  name: Xweather Get Conditions Example
  slug: xweather-get-conditions-example
- key_count: 3
  name: Xweather Get Forecasts Example
  slug: xweather-get-forecasts-example
- key_count: 3
  name: Xweather Get Lightning Example
  slug: xweather-get-lightning-example
- key_count: 3
  name: Xweather Get Maritime Example
  slug: xweather-get-maritime-example
- key_count: 3
  name: Xweather List Tropical Cyclones Example
  slug: xweather-list-tropical-cyclones-example
features:
- description: Current surface weather observations for any location worldwide.
  name: Real-Time Conditions
- description: Forecast records out to 15 days with hourly and daily granularity.
  name: Hourly and Daily Forecasts
- description: Government-issued alerts, watches, and warnings with severity, urgency, and certainty.
  name: Severe Weather Alerts
- description: Cloud-to-ground and in-cloud lightning strike data from Vaisala's global detection network.
  name: Global Lightning Network
- description: Probabilistic short-term lightning threat used to drive stop-work and all-clear automation.
  name: Lightning Threat Nowcast
- description: AQI values, primary pollutant, and detailed pollutant breakdowns for monitoring and reporting.
  name: Air Quality
- description: Marine weather including waves, swell, sea-surface temperature, and sea state.
  name: Maritime Weather
- description: Active wildfire incident records and perimeters for situational awareness.
  name: Wildfire Data
- description: Active tropical cyclone tracks, intensity, and forecast cones.
  name: Tropical Cyclones
finops:
- has_sources: true
  method: derived
  name: Xweather Finops
  primary_unit: ''
  service_category: ''
  slug: xweather-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xweather.png
integrations:
- description: Tile and overlay services for visualizing Xweather data on web and mobile maps.
  name: AerisWeather Mapping
- description: Underlying global lightning detection infrastructure feeding the Xweather lightning APIs.
  name: Vaisala Lightning Network
- description: Severe-weather alert payloads align with CAP severity, urgency, and certainty fields.
  name: Common Alerting Protocol
- description: Surface observations are derived from the international METAR observation standard.
  name: METAR
json_schemas:
- name: AirQualityObservation
  property_count: 5
  slug: xweather-air-quality-observation
- name: AirQualityResponse
  property_count: 1
  slug: xweather-air-quality-response
- name: Alert
  property_count: 6
  slug: xweather-alert
- name: AlertsResponse
  property_count: 1
  slug: xweather-alerts-response
- name: ConditionsObservation
  property_count: 26
  slug: xweather-conditions-observation
- name: ConditionsRecord
  property_count: 7
  slug: xweather-conditions-record
- name: ConditionsResponse
  property_count: 1
  slug: xweather-conditions-response
- name: FiresResponse
  property_count: 1
  slug: xweather-fires-response
- name: ForecastPeriod
  property_count: 20
  slug: xweather-forecast-period
- name: ForecastsResponse
  property_count: 1
  slug: xweather-forecasts-response
- name: LightningResponse
  property_count: 1
  slug: xweather-lightning-response
- name: LightningStrike
  property_count: 9
  slug: xweather-lightning-strike
- name: LightningThreatsResponse
  property_count: 1
  slug: xweather-lightning-threats-response
- name: Location
  property_count: 11
  slug: xweather-location
- name: MaritimeResponse
  property_count: 1
  slug: xweather-maritime-response
- name: ObservationsResponse
  property_count: 1
  slug: xweather-observations-response
- name: TropicalCyclonesResponse
  property_count: 1
  slug: xweather-tropical-cyclones-response
json_structures:
- name: Xweather Weather Api Structure
  property_count: 3
  slug: xweather-weather-api-structure
jsonld:
- class_count: 0
  name: Xweather Context
  property_count: 66
  slug: xweather-context
layout: provider
modified: '2026-10-06'
name: Xweather
nav: Providers
network: true
overview: 'Xweather publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Air Quality API, Alerts API, Conditions API, and 6 more. Tagged areas include Air Quality, Company, Data, Forecast, and Lightning.


  The Xweather catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Xweather''s developer surface includes engineering blog, authentication, documentation, API reference, signup flow, pricing, code examples, and 30 more developer resources.'
plans:
- name: Xweather Plans Pricing
  plan_count: 1
  slug: xweather-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Xweather Rate Limits
  slug: xweather-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Xweather — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: xweather-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Xweather API Rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 1
    info: 0
    warn: 6
  slug: xweather-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 45.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.6
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.5
    catalog_earned_first_party: 8.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.6
  facets:
    access_clarity: 36.2
    contract_governance: 19.7
    contract_quality: 68.6
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/xweather/xweather-2026-06-20T201723.png
security:
- kind: authentication
  name: Xweather Authentication
  slug: xweather-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Xweather Domain Security
  slug: xweather-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xweather
tags:
- Air Quality
- Company
- Data
- Forecast
- Lightning
- Maritime
- Observations
- Severe Weather
- Weather
- Climate
- Satellite
- Mapping
- REST
use_cases:
- description: Automatically pause and resume outdoor construction work using lightning threat nowcasts.
  name: Construction Lightning Safety
- description: Drive ramp closures and re-openings around lightning, severe weather, and visibility thresholds.
  name: Aviation Ground Operations
- description: Manage stadium and event evacuations and re-entries based on lightning and severe weather.
  name: Outdoor Sports and Events
- description: Plan grid operations, crew dispatch, and storm restoration around forecasts and alerts.
  name: Energy and Utilities
- description: Optimize routing and dispatch decisions using maritime, road weather, and severe weather feeds.
  name: Logistics and Routing
- description: Use historical and real-time storm and lightning data for claims and underwriting.
  name: Insurance and Risk
- description: Aggregate AQI and pollutant feeds for ESG and regulatory reporting.
  name: Environmental Reporting
website: https://xweather.com
---
