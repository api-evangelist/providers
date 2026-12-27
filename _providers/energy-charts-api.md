---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Energy Charts API Agentic Access
  operation_count: 37
  slug: energy-charts-api-agentic-access
  summary_line: 37 operations
api_count: 1
apis:
- baseURL: https://api.energy-charts.info
  baseurl_source: declared
  description: Import/export values
  name: Energy Charts API Import Export API
  phrasing_intents:
  - id: cross_border_electricity_trading_cbet_get
    intent: Get cross-border electricity trading
    question: How much electricity does a country import or export across borders?
  - id: cross_border_physical_flows_cbpf_get
    intent: Get cross-border physical flows
    question: What are the actual physical flows of electricity across borders?
  phrasing_ops: 2
  slug: energy-charts-api-import-export-api
- baseURL: https://api.energy-charts.info
  baseurl_source: declared
  description: Query power values
  name: Energy Charts API Power API
  phrasing_intents:
  - id: public_power_public_power_get
    intent: Get a country's public net electricity production
    question: How much net electricity did a country produce each day?
  - id: public_power_forecast_public_power_forecast_get
    intent: Get a country's electricity production forecast
    question: What does the grid forecast for solar and wind output?
  - id: total_power_total_power_get
    intent: Get a country's total net electricity production
    question: How much total electricity is a country producing including industrial self supply?
  - id: installed_power_installed_power_get
    intent: Get a country's installed power capacity
    question: What is the installed wind and solar capacity in a country?
  - id: frequency_frequency_get
    intent: Get grid frequency in Freiburg
    question: What is the current frequency of the continental European grid?
  phrasing_ops: 5
  slug: energy-charts-api-power-api
- baseURL: https://api.energy-charts.info
  baseurl_source: declared
  description: Query price values
  name: Energy Charts API Prices API
  phrasing_intents:
  - id: day_ahead_price_price_get
    intent: Get day-ahead electricity prices
    question: What is the day-ahead electricity price for a bidding zone?
  phrasing_ops: 1
  slug: energy-charts-api-prices-api
- baseURL: https://api.energy-charts.info
  baseurl_source: declared
  description: Renewable shares
  name: Energy Charts API Ren Share API
  phrasing_intents:
  - id: traffic_signal_signal_get
    intent: Get the renewable traffic light signal
    question: Is the renewable share of load currently high enough for a green light?
  - id: renewable_share_forecast_ren_share_forecast_get
    intent: Get the renewable share forecast
    question: What is the forecast for renewable share of load today?
  - id: ren_share_daily_avg_ren_share_daily_avg_get
    intent: Get the average renewable share over a year
    question: What was the average renewable share of load over the last year?
  - id: solar_share_solar_share_get
    intent: Get the solar share of load
    question: What is the solar share of load right now?
  - id: solar_share_daily_avg_solar_share_daily_avg_get
    intent: Get the average daily solar share over a year
    question: What was the average daily solar share over the last year?
  - id: wind_onshore_share_wind_onshore_share_get
    intent: Get the onshore wind share of load
    question: What is the onshore wind share of load right now?
  - id: wind_onshore_share_daily_avg_wind_onshore_share_daily_avg_get
    intent: Get the average daily onshore wind share over a year
    question: What was the average daily onshore wind share over the last year?
  - id: wind_offshore_share_wind_offshore_share_get
    intent: Get the offshore wind share of load
    question: What is the offshore wind share of load right now?
  phrasing_ops: 9
  slug: energy-charts-api-ren-share-api
- baseURL: https://api.energy-charts.info
  baseurl_source: declared
  description: The Energy Charts API API from Energy Charts API — 1 operation(s) for energy charts api.
  name: Energy Charts API Energy Charts API
  phrasing_intents:
  - id: v2_catalog_v2_get
    intent: List the v2 API endpoint catalog
    question: What endpoints does the v2 API expose?
  phrasing_ops: 1
  slug: energy-charts-api-energy-charts-api-api
- baseURL: https://api.energy-charts.info
  baseurl_source: declared
  description: Import/export values in the uniform, machine-readable v2 envelope
  name: Energy Charts API import_export v2 API
  phrasing_intents:
  - id: handler_v2_cbet_get
    intent: Get scheduled cross-border electricity trades
    question: How much electricity does a country trade with its neighbors on a scheduled commercial basis?
  - id: handler_v2_cbpf_get
    intent: Get actual cross-border electricity flows
    question: What are the real-time physical flows of electricity across borders?
  phrasing_ops: 2
  slug: energy-charts-api-import-export-v2-api
- baseURL: https://api.energy-charts.info
  baseurl_source: declared
  description: Power values in the uniform, machine-readable v2 envelope
  name: Energy Charts API power v2 API
  phrasing_intents:
  - id: handler_v2_public_power_get
    intent: Get public net electricity production per type
    question: How much net electricity did Germany produce from wind and solar yesterday?
  - id: handler_v2_public_power_forecast_get
    intent: Get public electricity production or load forecasts
    question: What does the forecast say about net electricity production in France today?
  - id: handler_v2_total_power_get
    intent: Get total net electricity production including self supply
    question: How much total net electricity did Germany produce including industrial self supply?
  - id: handler_v2_installed_power_get
    intent: Get installed power per production type
    question: How much wind and solar capacity is installed in Spain?
  - id: handler_v2_frequency_get
    intent: Get grid frequency in Freiburg, Germany
    question: What was the grid frequency in Freiburg on a given day?
  phrasing_ops: 5
  slug: energy-charts-api-power-v2-api
- baseURL: https://api.energy-charts.info
  baseurl_source: declared
  description: Price values in the uniform, machine-readable v2 envelope
  name: Energy Charts API prices v2 API
  phrasing_intents:
  - id: handler_v2_price_get
    intent: Get day-ahead electricity prices for a zone
    question: What is the day-ahead electricity price for a bidding zone in EUR/MWh?
  - id: handler_v2_price_current_get
    intent: Get the current day-ahead price
    question: What is the day-ahead electricity price for the interval that includes now?
  - id: handler_v2_price_next_day_get
    intent: Get day-ahead prices for tomorrow
    question: What are the day-ahead electricity prices for the next day?
  phrasing_ops: 3
  slug: energy-charts-api-prices-v2-api
- baseURL: https://api.energy-charts.info
  baseurl_source: declared
  description: Renewable shares in the uniform, machine-readable v2 envelope
  name: Energy Charts API ren_share v2 API
  phrasing_intents:
  - id: handler_v2_signal_get
    intent: Get the renewable traffic light signal
    question: Is the grid congested or renewable share low right now?
  - id: handler_v2_ren_share_forecast_get
    intent: Get the renewable share forecast
    question: What will the renewable share of electricity load be over the next few days?
  - id: handler_v2_ren_share_daily_avg_get
    intent: Get the average daily renewable share
    question: What has the average daily renewable share been over the last year?
  - id: handler_v2_solar_share_get
    intent: Get the solar share forecast
    question: How much of the electricity load is being met by solar right now?
  - id: handler_v2_solar_share_daily_avg_get
    intent: Get the average daily solar share
    question: What has the average daily solar share been over the last year?
  - id: handler_v2_wind_onshore_share_get
    intent: Get the onshore wind share forecast
    question: How much of the electricity load is being met by onshore wind right now?
  - id: handler_v2_wind_onshore_share_daily_avg_get
    intent: Get the average daily onshore wind share
    question: What has the average daily onshore wind share been over the last year?
  - id: handler_v2_wind_offshore_share_get
    intent: Get offshore wind's share of load
    question: What share of today's electricity load comes from offshore wind in Germany?
  phrasing_ops: 9
  slug: energy-charts-api-ren-share-v2-api
artifact_total: 20
collections:
- collection_type: open
  name: Energy-Charts import_export API
  slug: open-energy-charts-api-import-export-api
- collection_type: open
  name: Energy-Charts import_export power API
  slug: open-energy-charts-api-power-api
- collection_type: open
  name: Energy-Charts import_export prices API
  slug: open-energy-charts-api-prices-api
- collection_type: open
  name: Energy-Charts import_export ren_share API
  slug: open-energy-charts-api-ren-share-api
- collection_type: open
  name: Energy-Charts API
  slug: open-energy-charts-api
common:
- group: other
  href: https://artifacts.apis.io/energy-charts-api/capabilities/energy-charts-api-capability-edges.yml
  title: Energy Charts API Business Capability Map
  type: CapabilityMap
  url: capabilities/energy-charts-api-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/energy-charts-api/plans/energy-charts-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/energy-charts-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/energy-charts-api/rate-limits/energy-charts-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/energy-charts-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/energy-charts-api/finops/energy-charts-api-finops.yml
  title: ''
  type: FinOps
  url: finops/energy-charts-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/energy-charts-api/agentic-access/energy-charts-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/energy-charts-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/energy-charts-api/security/energy-charts-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energy-charts-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.energy-charts.info/
- group: other
  title: ''
  type: Provider
  url: https://www.ise.fraunhofer.de/
created: '2025-05-02'
description: The Energy-Charts API, provided by Fraunhofer ISE, delivers European energy data including electricity production by source, day-ahead spot market prices, cross-border electricity trading and physical flows, grid frequency, installed capacity, and renewable energy share forecasts. It covers more than 40 European countries and bidding zones, supports ISO 8601, daily, and UNIX timestamp formats, and is largely licensed under CC BY 4.0.
finops:
- has_sources: false
  method: generated
  name: Energy Charts API Finops
  primary_unit: request
  service_category: API
  slug: energy-charts-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/energy-charts-api.png
layout: provider
modified: '2026-05-19'
name: Energy Charts API
nav: Providers
network: true
overview: 'Energy Charts API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Import Export API, Power API, Prices API, and 6 more. Tagged areas include Energy, Electricity, Renewables, Grid, and Europe.


  The Energy Charts API catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Energy Charts API Plans Pricing
  plan_count: 3
  slug: energy-charts-api-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Energy Charts API Rate Limits
  slug: energy-charts-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Energy Charts API API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 6
  slug: energy-charts-api-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 13.2
      score: 2.3
      weight: 0.15
    base: 27.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.41
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.1
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 25.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/energy-charts-api/energy-charts-api-2026-06-20T180710.png
security:
- kind: domain-security
  name: Energy Charts API Domain Security
  slug: energy-charts-api-domain-security
  summary_line: DMARC
slug: energy-charts-api
tags:
- Energy
- Electricity
- Renewables
- Grid
- Europe
- Power
- Pricing
- Forecast
website: https://www.energy-charts.info/
---
