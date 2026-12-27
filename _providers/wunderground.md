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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Weather Underground Agentic Access
  operation_count: 8
  slug: wunderground-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.weather.com
  baseurl_source: declared
  description: Weather forecasts based on PWS location
  name: Weather Underground Forecast API
  phrasing_intents:
  - id: get5DayForecast
    intent: Get a 5-day daily forecast
    question: What will the weather be like over the next five days at a location?
  phrasing_ops: 1
  slug: wunderground-forecast-api
- baseURL: https://api.weather.com
  baseurl_source: declared
  description: Historical PWS observations and daily summaries
  name: Weather Underground Historical API
  phrasing_intents:
  - id: getHourlyObservations7Day
    intent: Get hourly observations for a PWS over 7 days
    question: How do I pull hourly weather readings from my personal weather station for the last week?
  - id: getDailySummary7Day
    intent: Get daily summaries for a PWS over 7 days
    question: What were the daily high, low and average readings for my PWS last week?
  - id: getHistoryAllForDate
    intent: Get all raw observations for one PWS date
    question: How do I see every raw reading my personal weather station sent for one day?
  - id: getHistoryDaily
    intent: Get daily summaries for a PWS date range
    question: How do I get daily summary records for a PWS over a date range?
  phrasing_ops: 4
  slug: wunderground-historical-api
- baseURL: https://api.weather.com
  baseurl_source: declared
  description: PWS station location lookup
  name: Weather Underground Location API
  phrasing_intents:
  - id: getNearbyPWSLocations
    intent: Find nearby personal weather stations
    question: Which active personal weather stations are nearest to my location?
  phrasing_ops: 1
  slug: wunderground-location-api
- baseURL: https://api.weather.com
  baseurl_source: declared
  description: Current and real-time PWS observations
  name: Weather Underground Observations API
  phrasing_intents:
  - id: getCurrentObservations
    intent: Get current conditions for a PWS station
    question: What is the current temperature and wind at my weather station?
  - id: getAllObservations1Day
    intent: List all observations for a PWS station today
    question: Can I see every rapid-fire reading my weather station took today?
  phrasing_ops: 2
  slug: wunderground-observations-api
artifact_total: 27
collections:
- collection_type: open
  name: Weather Underground PWS Forecast API
  slug: open-wunderground-forecast-api
- collection_type: open
  name: Weather Underground PWS Forecast Historical API
  slug: open-wunderground-historical-api
- collection_type: open
  name: Weather Underground PWS Forecast Location API
  slug: open-wunderground-location-api
- collection_type: open
  name: Weather Underground PWS Forecast Observations API
  slug: open-wunderground-observations-api
common:
- group: design
  href: https://artifacts.apis.io/wunderground/rules/wunderground-rules.yml
  title: ''
  type: Spectral
  url: rules/wunderground-rules.yml
- group: design
  href: https://artifacts.apis.io/wunderground/rules/wunderground-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wunderground-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wunderground/json-ld/wunderground-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wunderground-context.jsonld
- group: design
  href: https://artifacts.apis.io/wunderground/vocabulary/wunderground-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wunderground-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wunderground/data-model/wunderground-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wunderground-data-model.yml
- group: auth
  href: https://artifacts.apis.io/wunderground/security/wunderground-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wunderground-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/wunderground/errors/wunderground-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wunderground-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wunderground/conformance/wunderground-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wunderground-conformance.yml
- group: other
  href: https://artifacts.apis.io/wunderground/overlays/wunderground-forecast-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wunderground-forecast-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/wunderground/well-known/wunderground-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wunderground-security.txt
- group: auth
  href: https://artifacts.apis.io/wunderground/well-known/wunderground-sandbox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wunderground-sandbox-security.txt
- group: auth
  href: https://artifacts.apis.io/wunderground/well-known/wunderground-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wunderground-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/wunderground/well-known/wunderground-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wunderground-well-known.yml
- group: other
  href: https://artifacts.apis.io/wunderground/hosts/wunderground-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wunderground-hosts.yml
- group: other
  href: https://artifacts.apis.io/wunderground/vendors/wunderground-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wunderground-vendors.yml
- group: build
  href: https://artifacts.apis.io/wunderground/packages/wunderground-packages.yml
  title: ''
  type: SDKs
  url: packages/wunderground-packages.yml
- group: build
  href: https://artifacts.apis.io/wunderground/packages/wunderground-packages.yml
  title: ''
  type: Packages
  url: packages/wunderground-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wunderground.com/privacy-settings
- group: start
  title: ''
  type: Login
  url: https://www.wunderground.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.wunderground.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://wx-next-dev.vercel.weather.com/docs/getting-started
- group: other
  href: https://artifacts.apis.io/wunderground/capabilities/wunderground-capability-edges.yml
  title: Weather Underground Business Capability Map
  type: CapabilityMap
  url: capabilities/wunderground-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wunderground/agentic-access/wunderground-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wunderground-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wunderground/security/wunderground-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wunderground-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wunderground/security/wunderground-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wunderground-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wunderground/authentication/wunderground-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wunderground-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.wunderground.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.wunderground.com/member/api-keys
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/topics/wunderground-api
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wunderground-llc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wunderground.com/member/api-keys
- group: operate
  title: ''
  type: StatusPage
  url: https://uptime.com/wunderground.com
- group: other
  title: ''
  type: X
  url: https://x.com/wunderground
- group: commercial
  href: https://artifacts.apis.io/wunderground/plans/wunderground-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wunderground-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wunderground/rate-limits/wunderground-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wunderground-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wunderground/finops/wunderground-finops.yml
  title: ''
  type: FinOps
  url: finops/wunderground-finops.yml
created: '2026-06-13'
description: Weather Underground operates a personal weather station network of 250,000+ stations worldwide, providing hyperlocal weather data via a REST API. The PWS API (hosted at api.weather.com) offers authenticated access to current conditions, historical observations, 5-day forecasts, and location lookup for registered station contributors. API keys are free for PWS owners who upload data to the network.
examples:
- key_count: 17
  name: 5 Day Forecast
  slug: 5-day-forecast
- key_count: 1
  name: Current Observations
  slug: current-observations
- key_count: 1
  name: Daily Summary
  slug: daily-summary
finops:
- has_sources: false
  method: generated
  name: Weather Underground Finops
  primary_unit: ''
  service_category: ''
  slug: wunderground-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wunderground.png
json_schemas:
- name: PWS Observation
  property_count: 20
  slug: observation
- name: CurrentObservationsResponse
  property_count: 1
  slug: wunderground-current-observations-response
- name: DailySummaryResponse
  property_count: 1
  slug: wunderground-daily-summary-response
- name: ForecastResponse
  property_count: 17
  slug: wunderground-forecast-response
- name: LocationNearResponse
  property_count: 1
  slug: wunderground-location-near-response
- name: ObservationsListResponse
  property_count: 1
  slug: wunderground-observations-list-response
jsonld:
- class_count: 0
  name: Wunderground Context
  property_count: 66
  slug: wunderground-context
layout: provider
modified: '2026-06-13'
name: Weather Underground
nav: Providers
network: true
overview: 'Weather Underground publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Forecast API, Historical API, Location API, and 1 more. Tagged areas include Weather, Personal Weather Stations, Hyperlocal, Observations, and Forecast.


  The Weather Underground catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Weather Underground''s developer surface includes getting-started guide, authentication, documentation, pricing, and 32 more developer resources.'
plans:
- name: Weather Underground Plans Pricing
  plan_count: 1
  slug: wunderground-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Weather Underground Rate Limits
  slug: wunderground-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Weather Underground — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: wunderground-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Weather Underground API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: wunderground-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 48.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.54
  coverage:
    artifact_dirs: 33
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 48.8
    discoverability: 76.8
    operational_transparency: 38.1
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/wunderground/wunderground-2026-06-20T201644.png
security:
- kind: authentication
  name: Weather Underground Authentication
  slug: wunderground-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Weather Underground Domain Security
  slug: wunderground-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Weather Underground Vulnerability Disclosure
  slug: wunderground-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wunderground
tags:
- Weather
- Personal Weather Stations
- Hyperlocal
- Observations
- Forecast
- Historical Data
- REST API
website: https://www.wunderground.com
---
