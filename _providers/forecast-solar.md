---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Forecast.Solar Agentic Access
  operation_count: 56
  slug: forecast-solar-agentic-access
  summary_line: 56 operations
api_count: 1
apis:
- baseURL: https://api.forecast.solar
  baseurl_source: declared
  description: Chart widget (registered users)
  name: Forecast.Solar Chart API
  phrasing_intents:
  - id: chartsGet
    intent: List charts for a forecast key
    question: Which solar production charts exist under my forecast API key?
  - id: chart1Get
    intent: Build a chart for one solar plane
    question: How do I get a solar production forecast for one panel facing a given azimuth and tilt?
  - id: chart2Get
    intent: Build a chart token for two solar planes
    question: Can I combine forecasts for two solar arrays on the same roof into one chart?
  - id: chart3Get
    intent: Build a chart for three solar planes
    question: Can I forecast production for three solar arrays on different sides of a roof?
  - id: getChartInitJs
    intent: Get the chart initialization script
    question: Where do I get the script that loads solar forecast charts?
  - id: getChartByDay{token}Js
    intent: Get a forecast chart script for a day in advance
    question: How do I show tomorrow's solar forecast chart?
  - id: getChartHistory{token}Js
    intent: Get today's historic average solar chart
    question: What did solar production look like on this day over the past years?
  - id: getChartHistoryByDay{token}Js
    intent: Get a historic average solar chart for a day in advance
    question: Can I see the historic average for a future day?
  phrasing_ops: 10
  slug: forecast-solar-chart-api
- baseURL: https://api.forecast.solar
  baseurl_source: declared
  description: Solar production for clear sky condition (registered users)
  name: Forecast.Solar Clear sky API
  slug: forecast-solar-clear-sky-api
- baseURL: https://api.forecast.solar
  baseurl_source: declared
  description: Solar production forecast
  name: Forecast.Solar Forecast API
  phrasing_intents:
  - id: getByApikeyEstimateByLatByLonByDec1ByAz1ByKwp1
    intent: Get daily solar energy estimate for one panel
    question: How much energy will one solar panel produce per day at a location?
  - id: getByApikeyEstimateByLatByLonByDec1ByAz1ByKwp1ByDec2ByAz2ByKwp2
    intent: Get daily solar energy estimate for two panels
    question: How much energy will two panels produce per day?
  - id: getByApikeyEstimateByLatByLonByDec1ByAz1ByKwp1ByDec2ByAz2ByKwp2ByDec3ByAz3ByKwp3
    intent: Get daily solar energy estimate for three panels
    question: How much energy will three panels produce daily?
  - id: getByApikeyEstimateWattsByLatByLonByDec1ByAz1ByKwp1
    intent: Get solar power in watts for one panel
    question: What is a single panel's power output in watts at a location right now?
  - id: getByApikeyEstimateWattsByLatByLonByDec1ByAz1ByKwp1ByDec2ByAz2ByKwp2
    intent: Get solar power in watts for two panels
    question: What is the combined power output in watts of two panels at a location?
  - id: getByApikeyEstimateWattsByLatByLonByDec1ByAz1ByKwp1ByDec2ByAz2ByKwp2ByDec3ByAz3ByKwp3
    intent: Estimate power in watts for a three-plane array
    question: How many watts will my solar array with three differently angled planes produce through the day?
  - id: getByApikeyEstimateWatthoursByLatByLonByDec1ByAz1ByKwp1
    intent: Get solar energy in watt-hours for one panel
    question: How many watt-hours will one panel produce in a day?
  - id: getByApikeyEstimateWatthoursByLatByLonByDec1ByAz1ByKwp1ByDec2ByAz2ByKwp2
    intent: Get solar energy in watt-hours for two panels
    question: How many watt-hours will two panels produce in a day?
  phrasing_ops: 12
  slug: forecast-solar-forecast-api
- baseURL: https://api.forecast.solar
  baseurl_source: declared
  description: Historic average solar production (registered users)
  name: Forecast.Solar History API
  phrasing_intents:
  - id: getByApikeyHistoryByLatByLonByDec1ByAz1ByKwp1
    intent: Get historical solar production for one plane
    question: How much solar energy did a single panel produce historically at a location?
  - id: getByApikeyHistoryByLatByLonByDec1ByAz1ByKwp1ByDec2ByAz2ByKwp2
    intent: Get historical solar production for two planes
    question: What did two solar panels produce historically at a location?
  - id: getByApikeyHistoryByLatByLonByDec1ByAz1ByKwp1ByDec2ByAz2ByKwp2ByDec3ByAz3ByKwp3
    intent: Get historical solar production for three planes
    question: How much energy did three solar panels produce historically at a location?
  - id: getByApikeyHistoryWattsByLatByLonByDec1ByAz1ByKwp1
    intent: Get historical average watts for one solar plane
    question: What was the average power output of a single solar panel over time?
  - id: getByApikeyHistoryWattsByLatByLonByDec1ByAz1ByKwp1ByDec2ByAz2ByKwp2
    intent: Get historical average watts for two solar planes
    question: What was the average power output of two solar panels over time?
  - id: getByApikeyHistoryWattsByLatByLonByDec1ByAz1ByKwp1ByDec2ByAz2ByKwp2ByDec3ByAz3ByKwp3
    intent: Get historical average watts for three solar planes
    question: What was the average power output of three solar panels over time?
  - id: getByApikeyHistoryWatthoursByLatByLonByDec1ByAz1ByKwp1
    intent: Get historical total watt hours for one solar plane
    question: How many watt hours did a single solar panel produce historically?
  - id: getByApikeyHistoryWatthoursByLatByLonByDec1ByAz1ByKwp1ByDec2ByAz2ByKwp2
    intent: Get historical total watt hours for two solar planes
    question: How many watt hours did two solar panels produce historically?
  phrasing_ops: 12
  slug: forecast-solar-history-api
- baseURL: https://api.forecast.solar
  baseurl_source: declared
  description: Miscellaneous functions
  name: Forecast.Solar Misc API
  phrasing_intents:
  - id: getHelp
    intent: Open the Forecast.Solar API documentation
    question: Where is the Forecast.Solar API documentation hosted?
  - id: getByApikeyInfo
    intent: Get information about my API key
    question: What is my current API key's usage limit?
  - id: getSwaggerYaml
    intent: Download the API documentation as YAML
    question: Can I download the Forecast.Solar API documentation as a YAML file?
  phrasing_ops: 3
  slug: forecast-solar-misc-api
- baseURL: https://api.forecast.solar
  baseurl_source: declared
  description: Functions for Professional account holders
  name: Forecast.Solar Professional API
  phrasing_intents:
  - id: getChart{token}Js
    intent: Load a solar production chart script
    question: How do I render a solar production estimate chart on my site?
  phrasing_ops: 1
  slug: forecast-solar-professional-api
- baseURL: https://api.forecast.solar
  baseurl_source: declared
  description: Public functions
  name: Forecast.Solar Public API
  phrasing_intents:
  - id: getCheckByLatByLon
    intent: Check a solar location
    question: Is a solar location valid for forecasting?
  - id: getEstimateByLatByLonByDecByAzByKwp
    intent: Forecast solar production for a panel
    question: How many kilowatt-hours will my solar panels produce per day?
  - id: getEstimateWattsByLatByLonByDecByAzByKwp
    intent: Forecast solar watts per day
    question: What is the peak daily watt output of my solar array?
  - id: getEstimateWatthoursByLatByLonByDecByAzByKwp
    intent: Estimate solar watt-hours over time for a panel
    question: What will my solar panels generate in watt-hours over the forecast period?
  - id: getEstimateWatthoursDayByLatByLonByDecByAzByKwp
    intent: Sum daily solar watt-hours
    question: What is the total kilowatt-hours my solar array produces per day?
  phrasing_ops: 5
  slug: forecast-solar-public-api
- baseURL: https://api.forecast.solar
  baseurl_source: declared
  description: Weather forecast (registered users)
  name: Forecast.Solar Weather API
  phrasing_intents:
  - id: weatherGet
    intent: Get a weather forecast for a location
    question: What is the weather forecast for a given latitude and longitude?
  phrasing_ops: 1
  slug: forecast-solar-weather-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/forecast-solar/capabilities/forecast-solar-capability-edges.yml
  title: Forecast.Solar Business Capability Map
  type: CapabilityMap
  url: capabilities/forecast-solar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/forecast-solar/agentic-access/forecast-solar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forecast-solar-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/forecast-solar/rules/forecast-solar-rules.yml
  title: ''
  type: Spectral
  url: rules/forecast-solar-rules.yml
- group: design
  href: https://artifacts.apis.io/forecast-solar/vocabulary/forecast-solar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forecast-solar-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/forecast-solar/data-model/forecast-solar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forecast-solar-data-model.yml
- group: design
  href: https://artifacts.apis.io/forecast-solar/errors/forecast-solar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/forecast-solar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/forecast-solar/conformance/forecast-solar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forecast-solar-conformance.yml
- group: other
  href: https://artifacts.apis.io/forecast-solar/hosts/forecast-solar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forecast-solar-hosts.yml
- group: build
  href: https://artifacts.apis.io/forecast-solar/packages/forecast-solar-packages.yml
  title: ''
  type: SDKs
  url: packages/forecast-solar-packages.yml
- group: build
  href: https://artifacts.apis.io/forecast-solar/packages/forecast-solar-packages.yml
  title: ''
  type: Packages
  url: packages/forecast-solar-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.forecast.solar/
- group: auth
  href: https://artifacts.apis.io/forecast-solar/security/forecast-solar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forecast-solar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forecast.solar/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.forecast.solar/
- group: docs
  title: ''
  type: APIReference
  url: https://api.forecast.solar/swagger.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.forecast.solar/doku.php?id=start
- group: operate
  title: ''
  type: Support
  url: https://support.knutkohl.consulting/
created: '2026-10-28'
description: Forecast.Solar provides a RESTful API delivering solar production forecasts and weather data for photovoltaic installations worldwide. Leveraging PVGIS irradiation data and multiple weather services, the service offers hourly to 15‑minute resolution forecasts, historic averages, and clear‑sky estimates. It supports professional accounts with advanced features such as time‑window calculations and chart generation, enabling developers and energy managers to integrate solar forecasting into applications and automation workflows.
image: https://forecast.solar/images/og_image.jpg
layout: provider
modified: '2026-10-28'
name: Forecast.Solar
nav: Providers
network: true
overview: 'Forecast.Solar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Chart API, Clear sky API, Forecast API, and 5 more. Tagged areas include Company, Solar, Forecast, and Renewable Energy.


  The Forecast.Solar catalog on APIs.io includes 1 Spectral governance ruleset.


  Forecast.Solar''s developer surface includes documentation, API reference, getting-started guide, support, and 13 more developer resources.'
plans:
- name: Forecast.Solar Plans Pricing
  plan_count: 6
  slug: forecast-solar-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Forecast.Solar Rate Limits
  slug: forecast-solar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Forecast.Solar API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: forecast-solar-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.2
      score: 5.8
      weight: 0.15
    base: 35.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.62
  coverage:
    artifact_dirs: 30
    catalog_earned: 57.8
    catalog_earned_first_party: 20.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 40.2
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 33.3
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/forecast-solar/forecast-solar-2026-11-03T132235.png
security:
- kind: authentication
  name: Forecast.Solar Authentication
  slug: forecast-solar-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Forecast.Solar Domain Security
  slug: forecast-solar-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: weather-forecast
  slug: forecast-solar-weather-forecast
  url: https://artifacts.apis.io/forecast-solar/skills/forecast-solar-weather-forecast.md
slug: forecast-solar
tags:
- Company
- Solar
- Forecast
- Renewable Energy
website: https://forecast.solar/
---
