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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Air Quality Programmatic APIs Agentic Access
  operation_count: 6
  slug: air-quality-programmatic-apis-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://tiles.aqicn.org/tiles
  baseurl_source: spec
  description: The Air Quality Programmatic APIs Real Time Air Quality Tile API API from Air Quality Programmatic APIs — 1 operation(s) for air quality programmatic apis real time air quality tile api.
  name: Air Quality Programmatic APIs Air Quality Programmatic APIs Real Time Air Quality Tile API
  slug: air-quality-programmatic-apis-air-quality-programmatic-apis-real-time-air-quality-tile-api-api
- baseURL: https://api.waqi.info
  baseurl_source: spec
  conformant_ops: 1
  description: The Stations API from Air Quality Programmatic APIs — 5 operation(s) for stations.
  name: Air Quality Programmatic APIs Stations API
  slug: air-quality-programmatic-apis-stations-api
artifact_total: 63
collections:
- collection_type: open
  name: Air Quality Programmatic APIs Real-time Air Quality Tile Air Quality Programmatic APIs Real Time Air Quality Tile API API
  slug: open-air-quality-programmatic-apis-air-quality-programmatic-apis-real-time-air-quality-tile-api-api
- collection_type: open
  name: Air Quality Programmatic APIs Real-time Air Quality Tile Air Quality Programmatic APIs Real Time Air Quality Tile API Cities API
  slug: open-air-quality-programmatic-apis-cities-api
- collection_type: open
  name: Air Quality Programmatic APIs Real-time Air Quality Tile Air Quality Programmatic APIs Real Time Air Quality Tile API Geolocation API
  slug: open-air-quality-programmatic-apis-geolocation-api
- collection_type: open
  name: Air Quality Programmatic APIs Real-time Air Quality Tile Air Quality Programmatic APIs Real Time Air Quality Tile API Map API
  slug: open-air-quality-programmatic-apis-map-api
- collection_type: open
  name: Air Quality Programmatic APIs Real-time Air Quality Tile Air Quality Programmatic APIs Real Time Air Quality Tile API Search API
  slug: open-air-quality-programmatic-apis-search-api
- collection_type: open
  name: Air Quality Programmatic APIs Real-time Air Quality Tile Air Quality Programmatic APIs Real Time Air Quality Tile API Stations API
  slug: open-air-quality-programmatic-apis-stations-api
- collection_type: open
  name: Air Quality Programmatic APIs Real-time Air Quality Tile API
  slug: open-air-quality-programmatic-apis
common:
- group: commercial
  href: https://artifacts.apis.io/air-quality-programmatic-apis/plans/air-quality-programmatic-apis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/air-quality-programmatic-apis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/air-quality-programmatic-apis/rate-limits/air-quality-programmatic-apis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/air-quality-programmatic-apis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/air-quality-programmatic-apis/finops/air-quality-programmatic-apis-finops.yml
  title: ''
  type: FinOps
  url: finops/air-quality-programmatic-apis-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://aqicn.org/blog/
- group: company
  title: ''
  type: Website
  url: https://www.aqicn.org/
- group: agent
  href: https://artifacts.apis.io/air-quality-programmatic-apis/agentic-access/air-quality-programmatic-apis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/air-quality-programmatic-apis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/air-quality-programmatic-apis/security/air-quality-programmatic-apis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/air-quality-programmatic-apis-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/air-quality-programmatic-apis/authentication/air-quality-programmatic-apis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/air-quality-programmatic-apis-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/USEPA
- group: operate
  title: AQICN FAQ
  type: FAQ
  url: https://aqicn.org/faq/
- group: auth
  title: AQICN API Token
  type: Authentication
  url: https://aqicn.org/data-platform/token/
- group: start
  title: AQICN Map
  type: Portal
  url: https://aqicn.org/map/
- group: start
  title: AQICN Data Platform
  type: Portal
  url: https://aqicn.org/data-platform/
- group: commercial
  title: AQICN Terms of Use
  type: TermsOfService
  url: https://aqicn.org/api/tos/
- group: design
  href: https://artifacts.apis.io/air-quality-programmatic-apis/rules/aqicn-spectral-rules.yml
  title: AQICN Spectral Rules
  type: SpectralRules
  url: rules/aqicn-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/air-quality-programmatic-apis/vocabulary/aqicn-vocabulary.yaml
  title: AQICN Vocabulary
  type: Vocabulary
  url: vocabulary/aqicn-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aqicn.org/integrations
- group: commercial
  href: https://artifacts.apis.io/air-quality-programmatic-apis/terms/air-quality-programmatic-apis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/air-quality-programmatic-apis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/air-quality-programmatic-apis/eligibility/air-quality-programmatic-apis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/air-quality-programmatic-apis-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/air-quality-programmatic-apis/data-license/air-quality-programmatic-apis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/air-quality-programmatic-apis-data-license.yml
created: '2024-11-07'
description: Air Quality Programmatic APIs provide real-time and forecast air quality data from 11,000+ monitoring stations in 1,000+ cities worldwide. APIs deliver Air Quality Index (AQI) measurements for PM2.5, PM10, NO2, CO, SO2, and ozone pollutants. Provided by AQICN (World Air Quality Index project) in partnership with the US EPA and global environmental agencies. Data is available via JSON API and map tile API for visualization.
examples:
- key_count: 2
  name: Aqicn Aqi Station Example
  slug: aqicn-aqi-station-example
- key_count: 2
  name: Aqicn Attribution Example
  slug: aqicn-attribution-example
- key_count: 3
  name: Aqicn City Info Example
  slug: aqicn-city-info-example
- key_count: 1
  name: Aqicn Forecast Data Example
  slug: aqicn-forecast-data-example
- key_count: 4
  name: Aqicn Forecast Day Example
  slug: aqicn-forecast-day-example
- key_count: 4
  name: Aqicn Pollutant Data Example
  slug: aqicn-pollutant-data-example
- key_count: 4
  name: Aqicn Station Data Example
  slug: aqicn-station-data-example
- key_count: 2
  name: Aqicn Station Search Result Example
  slug: aqicn-station-search-result-example
- key_count: 3
  name: Aqicn Time Info Example
  slug: aqicn-time-info-example
features:
- description: Live air quality index readings from 11,000+ monitoring stations updated continuously.
  name: Real-Time AQI Data
- description: Data from 1,000+ cities worldwide including US EPA, China MEP, Europe EEA, and other monitoring networks.
  name: Global Coverage
- description: Pollutant-specific AQI for PM2.5, PM10, nitrogen dioxide, carbon monoxide, sulfur dioxide, and ozone.
  name: Multi-Pollutant Data
- description: 3-8 day air quality forecasts for major monitoring stations.
  name: Air Quality Forecasts
- description: Find nearest stations by latitude/longitude, city name, or IP-based geolocation.
  name: Geolocation Queries
- description: Raster map tiles for overlaying real-time AQI data on web maps (Leaflet, Google Maps, etc.).
  name: Map Tile API
- description: Search and discover monitoring stations by name or location within a geographic boundary.
  name: Station Search
- description: Current weather conditions co-located with air quality measurements.
  name: Weather Data
finops:
- has_sources: false
  method: generated
  name: Air Quality Programmatic APIs Finops
  primary_unit: request
  service_category: API
  slug: air-quality-programmatic-apis-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/air-quality-programmatic-apis.png
integrations:
- description: Integrate AQI map tiles with Leaflet.js for interactive air quality maps.
  name: Leaflet Maps
- description: Overlay AQI data on Google Maps using the tile API.
  name: Google Maps
- description: Data aggregated from US EPA AirNow monitoring network.
  name: US EPA AirNow
- description: Complementary open air quality data platform with API access.
  name: OpenAQ
json_schemas:
- name: AQIStation
  property_count: 2
  slug: aqicn-aqi-station
- name: Attribution
  property_count: 2
  slug: aqicn-attribution
- name: CityInfo
  property_count: 3
  slug: aqicn-city-info
- name: ForecastData
  property_count: 1
  slug: aqicn-forecast-data
- name: ForecastDay
  property_count: 4
  slug: aqicn-forecast-day
- name: PollutantData
  property_count: 6
  slug: aqicn-pollutant-data
- name: StationData
  property_count: 7
  slug: aqicn-station-data
- name: StationSearchResult
  property_count: 2
  slug: aqicn-station-search-result
- name: TimeInfo
  property_count: 3
  slug: aqicn-time-info
json_structures:
- name: Aqicn Aqi Station Structure
  property_count: 2
  slug: aqicn-aqi-station-structure
- name: Aqicn Attribution Structure
  property_count: 2
  slug: aqicn-attribution-structure
- name: Aqicn City Info Structure
  property_count: 3
  slug: aqicn-city-info-structure
- name: Aqicn Forecast Data Structure
  property_count: 1
  slug: aqicn-forecast-data-structure
- name: Aqicn Forecast Day Structure
  property_count: 4
  slug: aqicn-forecast-day-structure
- name: Aqicn Pollutant Data Structure
  property_count: 6
  slug: aqicn-pollutant-data-structure
- name: Aqicn Station Data Structure
  property_count: 7
  slug: aqicn-station-data-structure
- name: Aqicn Station Search Result Structure
  property_count: 2
  slug: aqicn-station-search-result-structure
- name: Aqicn Time Info Structure
  property_count: 3
  slug: aqicn-time-info-structure
jsonld:
- class_count: 11
  name: Aqicn Context
  property_count: 24
  slug: aqicn-context
layout: provider
modified: '2026-10-06'
name: Air Quality Programmatic APIs
nav: Providers
network: true
overview: 'Air Quality Programmatic APIs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Air Quality Programmatic APIs Real Time Air Quality Tile API and Stations API. Tagged areas include Air Quality, Environment, EPA, Open Data, and Public Health.


  The Air Quality Programmatic APIs catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Air Quality Programmatic APIs'' developer surface includes engineering blog, authentication, FAQ, developer portal, and 16 more developer resources.'
plans:
- name: Air Quality Programmatic APIs Plans Pricing
  plan_count: 3
  slug: air-quality-programmatic-apis-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Air Quality Programmatic APIs Rate Limits
  slug: air-quality-programmatic-apis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Air Quality Programmatic APIs — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: air-quality-programmatic-apis-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Air Quality Programmatic APIs API Rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: air-quality-programmatic-apis-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Air Quality Programmatic APIs — aqicn rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 5
  slug: aqicn-spectral-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 13.3
      score: 16.1
      weight: 0.15
    base: 32.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.78
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 37.0
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 66.7
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/air-quality-programmatic-apis/air-quality-programmatic-apis-2026-06-20T171420.png
security:
- kind: authentication
  name: Air Quality Programmatic APIs Authentication
  slug: air-quality-programmatic-apis-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Air Quality Programmatic APIs Domain Security
  slug: air-quality-programmatic-apis-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: air-quality-programmatic-apis
tags:
- Air Quality
- Environment
- EPA
- Open Data
- Public Health
- IoT
- Government Data
- Real-Time Data
use_cases:
- description: Build apps that show users real-time air quality for their location with health recommendations.
  name: Air Quality Mobile Apps
- description: Create web dashboards visualizing air quality trends across cities and regions.
  name: Environmental Monitoring Dashboards
- description: Access historical and real-time air quality data for epidemiological and public health research.
  name: Public Health Research
- description: Integrate air quality data into smart city platforms and IoT systems for environmental management.
  name: Smart City Integration
- description: Provide air quality-based recommendations for outdoor activities in fitness and weather apps.
  name: Outdoor Activity Planning
website: https://www.aqicn.org/
---
