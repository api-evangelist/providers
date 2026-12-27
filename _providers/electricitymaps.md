---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Electricity Maps Agentic Access
  operation_count: 21
  slug: electricitymaps-agentic-access
  summary_line: 21 operations
api_count: 1
apis:
- baseURL: https://api.electricitymap.org/v3
  baseurl_source: declared
  description: The Carbon Intensity API from Electricity Maps — 3 operation(s) for carbon intensity.
  name: Electricity Maps Carbon Intensity API
  phrasing_intents:
  - id: getCarbonIntensityLatest
    intent: Get the latest carbon intensity for a zone
    question: What is the current carbon intensity of electricity in a given zone?
  - id: getCarbonIntensityHistory
    intent: Get the last 24 hours of carbon intensity
    question: What has the carbon intensity been over the last day in a zone?
  - id: getCarbonIntensityForecast
    intent: Get the carbon intensity forecast
    question: What is the forecasted carbon intensity for the next day or two?
  - id: getCarbonIntensity
    intent: Get carbon intensity for a zone and time horizon
    question: How clean is the electricity in a zone right now, today or in the future?
  - id: getFossilOnlyCarbonIntensity
    intent: Get fossil-only carbon intensity
    question: What's the fossil-only carbon intensity for a zone today?
  phrasing_ops: 5
  slug: electricitymaps-carbon-intensity-api
- baseURL: https://api.electricitymap.org/v3
  baseurl_source: declared
  description: The Forecast API from Electricity Maps — 2 operation(s) for forecast.
  name: Electricity Maps Forecast API
  phrasing_intents:
  - id: getCarbonIntensityForecast
    intent: Forecast a zone's carbon intensity
    question: What carbon intensity is forecast for a region's electricity over the next day?
  - id: getPowerBreakdownForecast
    intent: Forecast a zone's power mix
    question: Which power sources are forecast to supply a region's electricity?
  phrasing_ops: 2
  slug: electricitymaps-forecast-api
- baseURL: https://api.electricitymap.org/v3
  baseurl_source: declared
  description: The Health API from Electricity Maps — 1 operation(s) for health.
  name: Electricity Maps Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the API's operational status
    question: Is the Electricity Maps API up and running right now?
  phrasing_ops: 1
  slug: electricitymaps-health-api
- baseURL: https://api.electricitymap.org/v3
  baseurl_source: declared
  description: The Power Breakdown API from Electricity Maps — 3 operation(s) for power breakdown.
  name: Electricity Maps Power Breakdown API
  phrasing_intents:
  - id: getPowerBreakdownLatest
    intent: Get the latest power production breakdown
    question: What is the latest mix of electricity generation in a zone right now?
  - id: getPowerBreakdownHistory
    intent: Get the last 24 hours of power breakdown
    question: How has a zone's generation mix changed over the last day?
  - id: getPowerBreakdownForecast
    intent: Get a forecast of future power breakdown
    question: What will the generation mix look like in a zone over the next 24 to 72 hours?
  phrasing_ops: 3
  slug: electricitymaps-power-breakdown-api
- baseURL: https://api.electricitymap.org/v3
  baseurl_source: declared
  description: The Power Consumption API from Electricity Maps — 1 operation(s) for power consumption.
  name: Electricity Maps Power Consumption API
  phrasing_intents:
  - id: getPowerConsumptionBreakdownLatest
    intent: Get a zone's latest power consumption breakdown
    question: How much electricity is a country consuming right now, and how is it generated?
  phrasing_ops: 1
  slug: electricitymaps-power-consumption-api
- baseURL: https://api.electricitymap.org/v3
  baseurl_source: declared
  description: The Power Production API from Electricity Maps — 1 operation(s) for power production.
  name: Electricity Maps Power Production API
  phrasing_intents:
  - id: getPowerProductionBreakdownLatest
    intent: Get the latest power production mix
    question: What is the latest power generation mix for a zone?
  phrasing_ops: 1
  slug: electricitymaps-power-production-api
- baseURL: https://api.electricitymap.org/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The Zones API from Electricity Maps — 1 operation(s) for zones.
  name: Electricity Maps Zones API
  phrasing_intents:
  - id: getZones
    intent: List electricity zones
    question: Which zones can I get carbon intensity data for?
  phrasing_ops: 1
  slug: electricitymaps-zones-api
- baseURL: https://api.electricitymap.org
  baseurl_source: contract
  description: Power production and consumption breakdown by source.
  name: Electricity Maps Electricity Mix API
  phrasing_intents:
  - id: getElectricityMix
    intent: Get the electricity mix by zone
    question: What share of electricity in a region comes from wind, solar and fossil fuels?
  phrasing_ops: 1
  slug: electricitymaps-electricitymix-api
- baseURL: https://api.electricitymap.org
  baseurl_source: contract
  description: Total load, net load, and electricity flows between zones.
  name: Electricity Maps Grid Metrics API
  phrasing_intents:
  - id: getTotalLoad
    intent: Get a grid's total electricity load
    question: What is the total electricity load on a grid right now?
  - id: getNetLoad
    intent: Get a grid's net electricity load
    question: What is the net load on a grid after accounting for exports?
  - id: getElectricityFlows
    intent: Get electricity flows between zones
    question: Which zones are importing or exporting electricity right now?
  phrasing_ops: 3
  slug: electricitymaps-gridmetrics-api
- baseURL: https://api.electricitymap.org
  baseurl_source: contract
  description: Day-ahead electricity pricing.
  name: Electricity Maps Pricing API
  phrasing_intents:
  - id: getDayAheadPrice
    intent: Get day-ahead electricity prices
    question: What is the day-ahead electricity price for a zone?
  phrasing_ops: 1
  slug: electricitymaps-pricing-api
- baseURL: https://api.electricitymap.org
  baseurl_source: contract
  description: Renewable and carbon-free percentage signals.
  name: Electricity Maps Renewables API
  phrasing_intents:
  - id: getRenewablePercentage
    intent: Get the renewable share of electricity
    question: What share of a grid's electricity is from renewables right now?
  - id: getCarbonFreePercentage
    intent: Get the carbon-free share of electricity
    question: What share of a grid's electricity is carbon-free?
  phrasing_ops: 2
  slug: electricitymaps-renewables-api
artifact_total: 32
collections:
- collection_type: open
  name: Electricity Maps API
  slug: open-electricity-maps
- collection_type: open
  name: Electricity Maps Carbon Intensity API
  slug: open-electricitymaps-carbon-intensity-api
- collection_type: open
  name: Electricity Maps CarbonIntensity API
  slug: open-electricitymaps-carbonintensity-api
- collection_type: open
  name: Electricity Maps CarbonIntensity ElectricityMix API
  slug: open-electricitymaps-electricitymix-api
- collection_type: open
  name: Electricity Maps Carbon Intensity Forecast API
  slug: open-electricitymaps-forecast-api
- collection_type: open
  name: Electricity Maps CarbonIntensity GridMetrics API
  slug: open-electricitymaps-gridmetrics-api
- collection_type: open
  name: Electricity Maps Carbon Intensity Health API
  slug: open-electricitymaps-health-api
- collection_type: open
  name: Electricity Maps Carbon Intensity Power Breakdown API
  slug: open-electricitymaps-power-breakdown-api
- collection_type: open
  name: Electricity Maps Carbon Intensity Power Consumption API
  slug: open-electricitymaps-power-consumption-api
- collection_type: open
  name: Electricity Maps Carbon Intensity Power Production API
  slug: open-electricitymaps-power-production-api
- collection_type: open
  name: Electricity Maps CarbonIntensity Pricing API
  slug: open-electricitymaps-pricing-api
- collection_type: open
  name: Electricity Maps CarbonIntensity Renewables API
  slug: open-electricitymaps-renewables-api
- collection_type: open
  name: Electricity Maps Carbon Intensity Zones API
  slug: open-electricitymaps-zones-api
- collection_type: open
  name: Electricity Maps API
  slug: open-electricitymaps
common:
- group: other
  href: https://artifacts.apis.io/electricitymaps/capabilities/electricitymaps-capability-edges.yml
  title: Electricity Maps Business Capability Map
  type: CapabilityMap
  url: capabilities/electricitymaps-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/electricitymaps/agentic-access/electricitymaps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/electricitymaps-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/electricitymaps/security/electricitymaps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electricitymaps-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/electricitymaps/authentication/electricitymaps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/electricitymaps-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/electricitymaps
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/electricitymaps
- group: company
  title: ''
  type: Website
  url: https://www.electricitymaps.com
- group: docs
  title: ''
  type: Documentation
  url: https://portal.electricitymaps.com/docs/api
- group: commercial
  href: https://artifacts.apis.io/electricitymaps/plans/electricitymaps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/electricitymaps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/electricitymaps/rate-limits/electricitymaps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/electricitymaps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/electricitymaps/finops/electricitymaps-finops.yml
  title: ''
  type: FinOps
  url: finops/electricitymaps-finops.yml
- group: other
  title: Electricity Maps Live App
  type: Application
  url: https://app.electricitymaps.com
- group: commercial
  title: Electricity Maps API Pricing
  type: Pricing
  url: https://www.electricitymaps.com/api-pricing
- group: company
  title: Electricity Maps Blog
  type: Blog
  url: https://www.electricitymaps.com/blog
- group: build
  title: Electricity Maps GitHub
  type: GitHub
  url: https://github.com/electricitymaps
created: '2026-06-21'
description: Electricity Maps provides electricity grid data - carbon intensity and power production/consumption breakdown - for 200+ zones worldwide, in real time, as historical series, and as 24-72 hour forecasts. The REST API serves the same data behind the live electricity map at app.electricitymap.org, authenticated with an auth-token header.
finops:
- has_sources: true
  method: generated
  name: Electricity Maps Finops
  primary_unit: ''
  service_category: Analytics
  slug: electricitymaps-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/electricitymaps.png
layout: provider
modified: '2026-08-08'
name: Electricity Maps
nav: Providers
network: true
overview: 'Electricity Maps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Carbon Intensity API, Forecast API, Health API, and 8 more. Tagged areas include Energy, Carbon Intensity, Electricity, Grid, and Sustainability.


  The Electricity Maps catalog on APIs.io includes 1 Spectral governance ruleset.


  Electricity Maps'' developer surface includes authentication, documentation, pricing, engineering blog, GitHub presence, and 10 more developer resources.'
plans:
- name: Electricity Maps Plans Pricing
  plan_count: 4
  slug: electricitymaps-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 6
  name: Electricity Maps Rate Limits
  slug: electricitymaps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Electricity Maps API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: electricitymaps-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 32.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 53.2
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/electricitymaps/electricitymaps-2026-07-25T213108.png
security:
- kind: authentication
  name: Electricity Maps Authentication
  slug: electricitymaps-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Electricity Maps Domain Security
  slug: electricitymaps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: electricitymaps
tags:
- Energy
- Carbon Intensity
- Electricity
- Grid
- Sustainability
- Climate
website: https://www.electricitymaps.com
---
