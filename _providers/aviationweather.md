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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Aviation Weather Center Agentic Access
  operation_count: 20
  slug: aviationweather-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- baseURL: https://aviationweather.gov/api/data
  baseurl_source: declared
  description: Decoded navigational information
  name: Aviation Weather Center Navigational Data API
  slug: aviationweather-navigational-data-api
- baseURL: https://aviationweather.gov/api/data
  baseurl_source: declared
  conformant_ops: 0
  description: Decoded weather information
  name: Aviation Weather Center Weather Data API
  slug: aviationweather-weather-data-api
artifact_total: 51
collections:
- collection_type: open
  name: AviationWeather.gov Navigational Data API
  slug: open-aviationweather-navigational-data-api
- collection_type: open
  name: AviationWeather.gov Navigational Data Weather Data API
  slug: open-aviationweather-weather-data-api
- collection_type: open
  name: AviationWeather.gov API
  slug: open-aviationweather
common:
- group: operate
  href: https://artifacts.apis.io/aviationweather/rate-limits/aviationweather-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aviationweather-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/aviationweather/agentic-access/aviationweather-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aviationweather-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aviationweather/security/aviationweather-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aviationweather-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aviationweather.gov/
- group: other
  title: NOAA / National Weather Service / Aviation Weather Center
  type: Agency
  url: https://www.weather.gov/aviation/awc
- group: other
  title: NOAA NWS NCEP
  type: ParentOrganization
  url: https://www.ncep.noaa.gov/
- group: other
  title: api.weather.gov (National Weather Service general API)
  type: SisterService
  url: https://www.weather.gov/documentation/services-web-api
- group: docs
  title: ''
  type: Documentation
  url: https://aviationweather.gov/data/api/
- group: build
  title: ''
  type: Examples
  url: https://aviationweather.gov/data/example/
- group: operate
  title: ''
  type: Help
  url: https://aviationweather.gov/help/
- group: other
  title: ''
  type: RecentChanges
  url: https://aviationweather.gov/data/api/
- group: docs
  href: https://artifacts.apis.io/aviationweather/openapi/_original/aviationweather-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/aviationweather-openapi.yml
- group: design
  href: https://artifacts.apis.io/aviationweather/vocabulary/aviationweather-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aviationweather-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aviationweather/json-ld/aviationweather-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aviationweather-context.jsonld
- group: design
  href: https://artifacts.apis.io/aviationweather/rules/aviationweather-rules.yml
  title: ''
  type: SpectralRules
  url: rules/aviationweather-rules.yml
- group: other
  title: WIFS API (Weather Information For System)
  type: RelatedService
  url: https://aviationweather.gov/wifs/api?f=html
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weather.gov/privacy
- group: commercial
  title: U.S. Government Work (public domain)
  type: License
  url: https://www.weather.gov/disclaimer
- group: commercial
  href: https://artifacts.apis.io/aviationweather/terms/aviationweather-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aviationweather-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/aviationweather/ai-preferences/aviationweather-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aviationweather-ai-preferences.yml
created: '2026-05-28'
description: The NOAA/NWS Aviation Weather Center (AWC) public data API provides machine-to-machine access to operational aviation weather products including METARs, TAFs, pilot reports (PIREPs/AIREPs), SIGMETs (domestic and international), G-AIRMETs and AIRMETs, Center Weather Advisories (CWAs), TFM convective forecasts (TCFs), area forecasts, area forecast discussions, meteorological information statements (MIS), and reference data for stations, airports, NAVAIDs, fixes, features, and obstacles. Responses are available in raw text, JSON, GeoJSON, XML, and (for METAR/TAF) IWXXM formats.
examples:
- key_count: 4
  name: Aviation Weather Center Airmet Example
  slug: aviationweather-airmet-example
- key_count: 4
  name: Aviation Weather Center Airport Example
  slug: aviationweather-airport-example
- key_count: 4
  name: Aviation Weather Center Airsigmet Example
  slug: aviationweather-airsigmet-example
- key_count: 4
  name: Aviation Weather Center Areafcst Example
  slug: aviationweather-areafcst-example
- key_count: 4
  name: Aviation Weather Center Cwa Example
  slug: aviationweather-cwa-example
- key_count: 4
  name: Aviation Weather Center Dataserver Example
  slug: aviationweather-dataserver-example
- key_count: 4
  name: Aviation Weather Center Fcstdisc Example
  slug: aviationweather-fcstdisc-example
- key_count: 4
  name: Aviation Weather Center Feature Example
  slug: aviationweather-feature-example
- key_count: 4
  name: Aviation Weather Center Fix Example
  slug: aviationweather-fix-example
- key_count: 4
  name: Aviation Weather Center Gairmet Example
  slug: aviationweather-gairmet-example
- key_count: 4
  name: Aviation Weather Center Isigmet Example
  slug: aviationweather-isigmet-example
- key_count: 4
  name: Aviation Weather Center Metar Example
  slug: aviationweather-metar-example
- key_count: 4
  name: Aviation Weather Center Mis Example
  slug: aviationweather-mis-example
- key_count: 4
  name: Aviation Weather Center Navaid Example
  slug: aviationweather-navaid-example
- key_count: 4
  name: Aviation Weather Center Obstacle Example
  slug: aviationweather-obstacle-example
- key_count: 4
  name: Aviation Weather Center Pirep Example
  slug: aviationweather-pirep-example
- key_count: 4
  name: Aviation Weather Center Stationinfo Example
  slug: aviationweather-stationinfo-example
- key_count: 4
  name: Aviation Weather Center Taf Example
  slug: aviationweather-taf-example
- key_count: 4
  name: Aviation Weather Center Tcf Example
  slug: aviationweather-tcf-example
- key_count: 4
  name: Aviation Weather Center Windtemp Example
  slug: aviationweather-windtemp-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aviationweather.png
json_schemas:
- name: AviationWeather AIRMET
  property_count: 8
  slug: aviationweather-airmet
- name: AviationWeather Airport Info
  property_count: 15
  slug: aviationweather-airport
- name: AviationWeather Domestic SIGMET
  property_count: 14
  slug: aviationweather-airsigmet
- name: AviationWeather Center Weather Advisory (CWA)
  property_count: 8
  slug: aviationweather-cwa
- name: AviationWeather Graphical AIRMET (G-AIRMET)
  property_count: 11
  slug: aviationweather-gairmet
- name: AviationWeather International SIGMET
  property_count: 16
  slug: aviationweather-isigmet
- name: AviationWeather METAR Observation
  property_count: 32
  slug: aviationweather-metar
- name: AviationWeather Pilot Report (PIREP/AIREP)
  property_count: 20
  slug: aviationweather-pirep
- name: AviationWeather Station Info
  property_count: 11
  slug: aviationweather-station
- name: AviationWeather Terminal Aerodrome Forecast (TAF)
  property_count: 15
  slug: aviationweather-taf
json_structures:
- name: Aviation Weather Center Airmet Structure
  property_count: 8
  slug: aviationweather-airmet-structure
- name: Aviation Weather Center Airport Structure
  property_count: 15
  slug: aviationweather-airport-structure
- name: Aviation Weather Center Airsigmet Structure
  property_count: 14
  slug: aviationweather-airsigmet-structure
- name: Aviation Weather Center Cwa Structure
  property_count: 8
  slug: aviationweather-cwa-structure
- name: Aviation Weather Center Gairmet Structure
  property_count: 11
  slug: aviationweather-gairmet-structure
- name: Aviation Weather Center Isigmet Structure
  property_count: 16
  slug: aviationweather-isigmet-structure
- name: Aviation Weather Center Metar Structure
  property_count: 32
  slug: aviationweather-metar-structure
- name: Aviation Weather Center Pirep Structure
  property_count: 20
  slug: aviationweather-pirep-structure
- name: Aviation Weather Center Station Structure
  property_count: 11
  slug: aviationweather-station-structure
- name: Aviation Weather Center Taf Structure
  property_count: 15
  slug: aviationweather-taf-structure
jsonld:
- class_count: 39
  name: Aviationweather Context
  property_count: 40
  slug: aviationweather-context
layout: provider
modified: '2026-05-29'
name: Aviation Weather Center
nav: Providers
network: true
overview: 'Aviation Weather Center publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Navigational Data API and Weather Data API. Tagged areas include Aviation, Weather, Government, NOAA, and NWS.


  The Aviation Weather Center catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Aviation Weather Center''s developer surface includes documentation, code examples, and 19 more developer resources.'
random_paper: 25
rate_limits:
- limit_count: 4
  name: Aviation Weather Center Rate Limits
  slug: aviationweather-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Aviation Weather Center — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: aviationweather-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Aviation Weather Center API Rules
  rule_count: 48
  severity_counts:
    error: 14
    hint: 0
    info: 10
    warn: 24
  slug: aviationweather-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 13.3
      score: 12.7
      weight: 0.15
    base: 37.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.5
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 80.8
    developer_ergonomics: 9.5
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aviationweather/aviationweather-2026-06-20T172725.png
security:
- kind: domain-security
  name: Aviation Weather Center Domain Security
  slug: aviationweather-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: aviationweather
tags:
- Aviation
- Weather
- Government
- NOAA
- NWS
- METAR
- TAF
- PIREP
- SIGMET
- AIRMET
- Open Data
- Public APIs
website: https://aviationweather.gov/
---
