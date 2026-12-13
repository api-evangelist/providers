---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Solcast Agentic Access
  operation_count: 25
  slug: solcast-agentic-access
  summary_line: 25 operations · 4 acting
api_count: 2
apis:
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: Live and forecast aggregated generation data for grid collections and sub-aggregations.
  name: Solcast Aggregations API
  phrasing_intents:
  - id: getForecastAggregations
    intent: Get forecast data for a grid aggregation
    question: How much solar generation is forecast for my grid collection over the next week?
  - id: getLiveAggregations
    intent: Get live data for a grid aggregation
    question: What is the current solar generation for my grid collection?
  phrasing_ops: 2
  slug: solcast-aggregations-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: Solar irradiance, PV power, and weather forecasts up to 14 days ahead.
  name: Solcast Forecast Data API
  phrasing_intents:
  - id: getForecastRadiationAndWeather
    intent: Get solar irradiance and weather forecasts
    question: How much solar irradiance and what weather conditions are forecast for a location over the next 14 days?
  - id: getForecastRooftopPvPower
    intent: Get basic rooftop PV power forecasts
    question: How much power will a rooftop solar system produce over the next 14 days?
  - id: getForecastAdvancedPvPower
    intent: Get advanced PV power forecasts for a registered site
    question: How do I get high-spec PV forecasts for a registered solar site?
  - id: getForecastSoilingKimber
    intent: Get soiling losses with the Kimber model
    question: How much soiling loss will a site accumulate over time?
  - id: getForecastSoilingHsu
    intent: Get soiling losses with the HSU model
    question: Can I forecast soiling losses with Solcast's HSU model?
  phrasing_ops: 5
  slug: solcast-forecast-data-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: Historical solar radiation and weather data from 2007-01-01 up to 7 days before present.
  name: Solcast Historic Data API
  phrasing_intents:
  - id: getHistoricRadiationAndWeather
    intent: Get historical irradiance and weather
    question: How much solar irradiance and weather did a location get over a past period?
  - id: getHistoricRooftopPvPower
    intent: Get historical rooftop PV power
    question: How much rooftop solar power did a location produce historically?
  - id: getHistoricAdvancedPvPower
    intent: Get historical advanced PV power for a site
    question: How much high-spec PV power did a registered solar site produce historically?
  - id: getHistoricSoilingKimber
    intent: Get historical soiling (Kimber model)
    question: How clean has a location's solar panels been historically?
  - id: getHistoricSoilingHsu
    intent: Get historic soiling estimates for a site
    question: How dirty has my solar panel been over time?
  phrasing_ops: 5
  slug: solcast-historic-data-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: Real-time solar irradiance, PV power, and weather estimated actuals (last 7 days, updated every 5 minutes).
  name: Solcast Live Data API
  phrasing_intents:
  - id: getLiveRadiationAndWeather
    intent: Get live irradiance and weather for a location
    question: What is the current solar irradiance and weather at a given latitude and longitude?
  - id: getLiveRooftopPvPower
    intent: Get live rooftop PV power for a location
    question: How much rooftop solar power is being generated at a location right now?
  - id: getLiveAdvancedPvPower
    intent: Get live advanced PV power for a registered site
    question: What does the advanced PV model show for a registered solar power site?
  - id: getLiveSoilingKimber
    intent: Get live soiling estimates with the Kimber model
    question: How dirty are solar panels at a location over time?
  - id: getLiveSoilingHsu
    intent: Get live soiling estimates with the HSU model
    question: Can I get soiling estimates with Solcast's HSU model?
  phrasing_ops: 5
  slug: solcast-live-data-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: CRUD management of registered PV power sites for use with the advanced PV power model.
  name: Solcast PV Power Sites API
  phrasing_intents:
  - id: listPvPowerSites
    intent: List my PV power sites
    question: Which PV power sites have I registered for the advanced PV model?
  - id: getPvPowerSite
    intent: Get one PV power site
    question: What are the specifications of a specific PV power site?
  - id: createPvPowerSite
    intent: Create a PV power site
    question: How do I register a new solar power site for the advanced PV model?
  - id: patchPvPowerSite
    intent: Partially update a PV power site
    question: Can I change just the azimuth of an existing PV power site?
  - id: updatePvPowerSite
    intent: Replace a PV power site's specs
    question: How do I overwrite all the settings of an existing PV power site?
  - id: deletePvPowerSite
    intent: Delete a PV power site
    question: How do I permanently remove a PV power site?
  phrasing_ops: 6
  slug: solcast-pv-power-sites-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: Typical Meteorological Year data computed from 2007 to 2023 satellite observations.
  name: Solcast TMY Data API
  phrasing_intents:
  - id: getTmyRadiationAndWeather
    intent: Get a location's Typical Meteorological Year weather
    question: What solar irradiance and weather did a location get over a Typical Meteorological Year?
  - id: getTmyRooftopPvPower
    intent: Get a Typical Meteorological Year of rooftop solar power
    question: What does a typical meteorological year of rooftop solar production look like for my site?
  phrasing_ops: 2
  slug: solcast-tmy-data-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: The Forecast API from Solcast, for forecast.
  name: Solcast Forecast API
  slug: solcast-forecast-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: The Geographic API from Solcast, for geographic.
  name: Solcast Geographic API
  slug: solcast-geographic-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: The Grid Aggregations API from Solcast, for grid aggregations.
  name: Solcast Grid Aggregations API
  slug: solcast-grid-aggregations-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: The Historic API from Solcast, for historic.
  name: Solcast Historic API
  slug: solcast-historic-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: The Live API from Solcast, for live.
  name: Solcast Live API
  slug: solcast-live-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: The Resources API from Solcast, for resources.
  name: Solcast Resources API
  slug: solcast-resources-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: The Schedule API from Solcast, for schedule.
  name: Solcast Schedule API
  slug: solcast-schedule-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: The Soiling Losses API from Solcast, for soiling losses.
  name: Solcast Soiling Losses API
  slug: solcast-soiling-losses-api
- baseURL: https://api.solcast.com.au
  baseurl_source: declared
  description: The TMY API from Solcast, for tmy.
  name: Solcast TMY API
  slug: solcast-tmy-api
artifact_total: 51
collections:
- collection_type: postman
  name: Solcast Aggregations API
  slug: postman-solcast-aggregations-api
- collection_type: postman
  name: Solcast Aggregations Forecast Data API
  slug: postman-solcast-forecast-data-api
- collection_type: postman
  name: Solcast Aggregations Historic Data API
  slug: postman-solcast-historic-data-api
- collection_type: postman
  name: Solcast Aggregations Live Data API
  slug: postman-solcast-live-data-api
- collection_type: postman
  name: Solcast Aggregations PV Power Sites API
  slug: postman-solcast-pv-power-sites-api
- collection_type: postman
  name: Solcast Aggregations TMY Data API
  slug: postman-solcast-tmy-data-api
- collection_type: open
  name: Solcast Aggregations API
  slug: open-solcast-aggregations-api
- collection_type: open
  name: Solcast Aggregations Forecast Data API
  slug: open-solcast-forecast-data-api
- collection_type: open
  name: Solcast Aggregations Historic Data API
  slug: open-solcast-historic-data-api
- collection_type: open
  name: Solcast Aggregations Live Data API
  slug: open-solcast-live-data-api
- collection_type: open
  name: Solcast Aggregations PV Power Sites API
  slug: open-solcast-pv-power-sites-api
- collection_type: open
  name: Solcast Aggregations TMY Data API
  slug: open-solcast-tmy-data-api
- collection_type: open
  name: Solcast API
  slug: open-solcast
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solcast.com/terms-of-use
- group: design
  href: https://artifacts.apis.io/solcast/rules/solcast-rules.yml
  title: ''
  type: Spectral
  url: rules/solcast-rules.yml
- group: design
  href: https://artifacts.apis.io/solcast/rules/solcast-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/solcast-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/solcast/json-ld/solcast-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solcast-context.jsonld
- group: design
  href: https://artifacts.apis.io/solcast/vocabulary/solcast-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/solcast-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/solcast/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/solcast/data-model/solcast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solcast-data-model.yml
- group: operate
  href: https://artifacts.apis.io/solcast/changelog/solcast-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/solcast-changelog.yml
- group: operate
  href: https://artifacts.apis.io/solcast/lifecycle/solcast-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/solcast-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/solcast/lifecycle/solcast-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solcast-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/solcast/errors/solcast-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solcast-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solcast/conformance/solcast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solcast-conformance.yml
- group: other
  href: https://artifacts.apis.io/solcast/overlays/solcast-aggregations-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solcast-aggregations-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/solcast/hosts/solcast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/solcast-hosts.yml
- group: other
  href: https://artifacts.apis.io/solcast/vendors/solcast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/solcast-vendors.yml
- group: build
  href: https://artifacts.apis.io/solcast/packages/solcast-packages.yml
  title: ''
  type: Packages
  url: packages/solcast-packages.yml
- group: other
  href: https://artifacts.apis.io/solcast/capabilities/solcast-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/solcast-capability-edges.yml
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/dnv/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/solcast/overview
- group: agent
  href: https://artifacts.apis.io/solcast/agentic-access/solcast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solcast-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/solcast/security/solcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solcast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/solcast/authentication/solcast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solcast-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://solcast.com
- group: start
  title: ''
  type: Portal
  url: https://solcast.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.solcast.com.au/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solcast
- group: other
  title: ''
  type: X
  url: https://twitter.com/solcastapi
- group: company
  title: ''
  type: Blog
  url: https://solcast.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://solcast.com/pricing/irradiance-weather
- group: operate
  title: ''
  type: StatusPage
  url: https://status.solcast.com/
- group: commercial
  href: https://artifacts.apis.io/solcast/plans/solcast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solcast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/solcast/rate-limits/solcast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solcast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/solcast/finops/solcast-finops.yml
  title: ''
  type: FinOps
  url: finops/solcast-finops.yml
- group: build
  title: ''
  type: SDKs
  url: https://solcast.com/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://solcast.com/changelog
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Solcast
- group: build
  title: ''
  type: API Toolkit
  url: https://toolkit.solcast.com.au/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solcast.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/solcast/privacy/solcast-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solcast-privacy-policy.yml
created: '2025-05-02'
description: Solcast is a solar and renewable energy data company, acquired by DNV in 2023, that provides high-resolution, satellite-derived solar irradiance, PV power, weather forecasting, and historical climate data via a developer API. Its data covers live, forecast, historical, and typical meteorological year (TMY) datasets for rooftop PV, advanced PV, grid aggregations, and soiling models globally.
examples:
- key_count: 2
  name: Solcast Create Pv Power Site Example
  slug: solcast-create-pv-power-site-example
- key_count: 2
  name: Solcast Get Forecast Radiation And Weather Example
  slug: solcast-get-forecast-radiation-and-weather-example
- key_count: 2
  name: Solcast Get Forecast Rooftop Pv Power Example
  slug: solcast-get-forecast-rooftop-pv-power-example
- key_count: 2
  name: Solcast Get Historic Radiation And Weather Example
  slug: solcast-get-historic-radiation-and-weather-example
- key_count: 2
  name: Solcast Get Live Radiation And Weather Example
  slug: solcast-get-live-radiation-and-weather-example
- key_count: 2
  name: Solcast List Pv Power Sites Example
  slug: solcast-list-pv-power-sites-example
finops:
- has_sources: true
  method: derived
  name: Solcast Finops
  primary_unit: ''
  service_category: ''
  slug: solcast-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solcast.png
json_schemas:
- name: PV Power Estimated
  property_count: 7
  slug: solcast-pv-power
- name: PV Power Site
  property_count: 14
  slug: solcast-pv-power-site
- name: Radiation and Weather Estimated
  property_count: 25
  slug: solcast-radiation-and-weather
json_structures:
- name: Solcast Pv Power Site Structure
  property_count: 0
  slug: solcast-pv-power-site-structure
- name: Solcast Pv Power Structure
  property_count: 0
  slug: solcast-pv-power-structure
- name: Solcast Radiation And Weather Structure
  property_count: 0
  slug: solcast-radiation-and-weather-structure
jsonld:
- class_count: 0
  name: Solcast Context
  property_count: 56
  slug: solcast-context
layout: provider
modified: '2026-06-13'
name: Solcast
nav: Providers
network: true
overview: 'Solcast publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Aggregations API, Forecast Data API, Historic Data API, and 12 more. Tagged areas include Solar, Energy, Forecasting, Irradiance, and Weather.


  The Solcast catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Solcast''s developer surface includes changelog, authentication, developer portal, documentation, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Solcast Plans Pricing
  plan_count: 13
  slug: solcast-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 6
  name: Solcast Rate Limits
  slug: solcast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Solcast — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: solcast-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Solcast API Rules
  rule_count: 18
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 12
  slug: solcast-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 13.2
      score: 12.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.73
  coverage:
    artifact_dirs: 41
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.4
  facets:
    access_clarity: 38.3
    contract_governance: 45.5
    contract_quality: 68.6
    developer_ergonomics: 54.1
    discoverability: 66.1
    operational_transparency: 45.2
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 40.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/solcast/solcast-2026-06-20T194150.png
security:
- kind: authentication
  name: Solcast Authentication
  slug: solcast-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Solcast Domain Security
  slug: solcast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: solcast-create-get-list-pv-power-resources
  slug: solcast-create-get-list-pv-power-resources
- name: solcast-create-pv-power-site
  slug: solcast-create-pv-power-site
slug: solcast
tags:
- Solar
- Energy
- Forecasting
- Irradiance
- Weather
- Renewable Energy
- PV Power
website: https://solcast.com
---
