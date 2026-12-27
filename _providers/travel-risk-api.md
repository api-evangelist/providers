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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Travel Risk API Agentic Access
  operation_count: 61
  slug: travel-risk-api-agentic-access
  summary_line: 61 operations · 14 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Hosted remote MCP server (OAuth sign-in, 15 tools) over the travel risk data.
  name: Travel Risk API MCP Server
  slug: mcp
- baseURL: https://api.travelriskapi.com
  baseurl_source: declared
  description: The Adb API from Travel Risk API — 13 operation(s) for adb.
  name: Travel Risk API Adb API
  phrasing_intents:
  - id: adb_airports_iata_adb_airports_iata__code__get
    intent: Look up an airport by IATA code
    question: What is the name and location of an airport with a given IATA code?
  - id: adb_airports_icao_adb_airports_icao__code__get
    intent: Look up an airport by ICAO code
    question: What are the details of an airport identified by its ICAO code?
  - id: adb_airports_search_location_adb_airports_search_location_get
    intent: Find airports near a location
    question: Which airports are near a given latitude and longitude?
  - id: adb_airports_search_ip_adb_airports_search_ip_get
    intent: Find the airport an IP address is near
    question: Which airport is closest to a given IP address?
  - id: adb_aircrafts_reg_adb_aircrafts_Reg__reg__get
    intent: Look up an aircraft by registration
    question: What are the details of an aircraft registered with a given registration number?
  - id: adb_aircrafts_reg_adb_aircrafts_reg__reg__get
    intent: Look up an aircraft by registration (alternate path)
    question: Is there another path to find an aircraft by registration number?
  - id: adb_aircrafts_icao24_adb_aircrafts_icao24__hex__get
    intent: Look up an aircraft by ICAO 24-bit address
    question: What aircraft is broadcasting a given ICAO 24-bit address?
  - id: adb_airports_weather_adb_airports_iata__code__weather_get
    intent: Get current weather at an airport
    question: What is the current weather at an airport with a given IATA code?
  phrasing_ops: 13
  slug: travel-risk-api-adb-api
- baseURL: https://api.travelriskapi.com
  baseurl_source: declared
  description: Self-serve API key registration.
  name: Travel Risk API Auth API
  phrasing_intents:
  - id: register_api_key_api_v1_register_post
    intent: Register a free API key
    question: How do I get a free API key for travel risk data?
  - id: recover_key_api_v1_recover_key_post
    intent: Email my registered API key
    question: How do I get my API key emailed to me again?
  phrasing_ops: 2
  slug: travel-risk-api-auth-api
- baseURL: https://api.travelriskapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: Stripe checkout + webhook receiver.
  name: Travel Risk API Billing API
  phrasing_intents:
  - id: list_plans_api_v1_billing_plans_get
    intent: List available plans and credit packs
    question: What plans and credit packs are available to buy?
  - id: create_checkout_api_v1_billing_checkout_post
    intent: Start a checkout to subscribe to a tier
    question: How do I subscribe my key to the starter, pro or enterprise plan?
  - id: buy_credits_api_v1_billing_credits_post
    intent: Start a checkout to buy prepaid credits
    question: How do I buy prepaid credits through Stripe?
  - id: billing_portal_api_v1_billing_portal_post
    intent: Open the customer billing portal
    question: How do I cancel my subscription or switch plans through the portal?
  phrasing_ops: 4
  slug: travel-risk-api-billing-api
- baseURL: https://api.travelriskapi.com
  baseurl_source: declared
  description: The Ext API from Travel Risk API — 24 operation(s) for ext.
  name: Travel Risk API Ext API
  phrasing_intents:
  - id: airport_status_ext_v1_airport__iata__status_get
    intent: Get an airport's status
    question: Is the airport I'm flying into delayed or closed?
  - id: airport_security_ext_v1_airport__iata__security_get
    intent: Get an airport's security wait times
    question: How long are security lines at a given airport?
  - id: airport_immigration_ext_v1_airport__iata__immigration_get
    intent: Get an airport's immigration wait times
    question: How long do I have to wait at immigration at a specific airport?
  - id: airport_weather_ext_v1_airport__iata__weather_get
    intent: Get an airport's weather
    question: What is the weather like at an airport?
  - id: airport_summary_ext_v1_airport__iata__summary_get
    intent: Get a summary of an airport
    question: What is a quick summary of an airport's status?
  - id: border_ext_v1_border__port__get
    intent: Get a border crossing wait time
    question: How long is the wait at a specific border crossing?
  - id: aircraft_by_reg_ext_v1_aircraft__reg__get
    intent: Look up an aircraft by registration
    question: What does a plane registration number tell me about the aircraft?
  - id: geoip_lookup_ext_v1_geoip__ip__get
    intent: Geolocate an IP address
    question: Which country and city is an IP address located in?
  phrasing_ops: 26
  slug: travel-risk-api-ext-api
- baseURL: https://api.travelriskapi.com
  baseurl_source: declared
  description: Country advisories, alerts, and risk scores. All endpoints require X-API-Key.
  name: Travel Risk API Public Data API
  phrasing_intents:
  - id: list_country_codes_api_v1_countries_codes_get
    intent: List all supported country codes
    question: Which ISO 3166-1 alpha-3 country codes does the risk API cover?
  - id: get_countries_api_v1_countries_get
    intent: List countries with advisory levels
    question: What is the current government advisory level for each country?
  - id: get_country_api_v1_countries__iso_code__get
    intent: Get a country's advisory level
    question: What is the current government advisory level for a specific country?
  - id: get_alerts_api_v1_alerts_get
    intent: List active travel alerts
    question: What active travel alerts are currently in effect?
  - id: get_alert_api_v1_alerts__alert_id__get
    intent: Get an alert by ID
    question: What are the details of a specific travel alert?
  - id: get_risk_score_api_v1_risk_score__iso_code__get
    intent: Get a country's composite risk score
    question: What is the composite risk score for a country?
  - id: assess_trip_api_v1_trips_assess_post
    intent: Assess a trip's risk and flight status
    question: What is the risk of a trip and are flights departing within 48 hours affected?
  - id: watch_trip_api_v1_trips_post
    intent: Watch a trip for re-assessment
    question: How do I get travel risk updates pushed to my Slack when a trip changes?
  phrasing_ops: 14
  slug: travel-risk-api-public-data-api
- baseURL: https://api.travelriskapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: Health and service metadata. No auth.
  name: Travel Risk API System API
  phrasing_intents:
  - id: health_check_api_v1_health_get
    intent: Check the service health
    question: Is the travel risk service up and responding?
  phrasing_ops: 1
  slug: travel-risk-api-system-api
- baseURL: https://api.travelriskapi.com
  baseurl_source: declared
  description: Per-key usage metering and quota status.
  name: Travel Risk API Usage API
  phrasing_intents:
  - id: get_usage_api_v1_usage_get
    intent: See daily or monthly API usage
    question: How many requests has my API key made each day?
  phrasing_ops: 1
  slug: travel-risk-api-usage-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/travel-risk-api/capabilities/travel-risk-api-capability-edges.yml
  title: Travel Risk API Business Capability Map
  type: CapabilityMap
  url: capabilities/travel-risk-api-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/travel-risk-api/agentic-access/travel-risk-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/travel-risk-api-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/travel-risk-api/rate-limits/travel-risk-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/travel-risk-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/travel-risk-api/plans/travel-risk-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/travel-risk-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/travel-risk-api/rules/travel-risk-api-rules.yml
  title: ''
  type: Spectral
  url: rules/travel-risk-api-rules.yml
- group: design
  href: https://artifacts.apis.io/travel-risk-api/json-ld/travel-risk-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/travel-risk-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/travel-risk-api/vocabulary/travel-risk-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/travel-risk-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/travel-risk-api/data-model/travel-risk-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/travel-risk-api-data-model.yml
- group: operate
  href: https://artifacts.apis.io/travel-risk-api/changelog/travel-risk-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/travel-risk-api-changelog.yml
- group: design
  href: https://artifacts.apis.io/travel-risk-api/conventions/travel-risk-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/travel-risk-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/travel-risk-api/lifecycle/travel-risk-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/travel-risk-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/travel-risk-api/errors/travel-risk-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/travel-risk-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/travel-risk-api/conformance/travel-risk-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/travel-risk-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/travel-risk-api/llms/travel-risk-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/travel-risk-api-llms.txt
- group: build
  href: https://artifacts.apis.io/travel-risk-api/mcp/travel-risk-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/travel-risk-api-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/travel-risk-api/mcp/travel-risk-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/travel-risk-api-mcp.yml
- group: agent
  href: https://artifacts.apis.io/travel-risk-api/well-known/travel-risk-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/travel-risk-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/travel-risk-api/hosts/travel-risk-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/travel-risk-api-hosts.yml
- group: auth
  href: https://artifacts.apis.io/travel-risk-api/authentication/travel-risk-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/travel-risk-api-authentication.yml
- group: auth
  href: https://artifacts.apis.io/travel-risk-api/security/travel-risk-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travel-risk-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://travelriskapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://travelriskapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://travelriskapi.com/docs/risk
- group: company
  title: ''
  type: Blog
  url: https://travelriskapi.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://travelriskapi.com/changelog
- group: start
  title: ''
  type: Login
  url: https://travelriskapi.com/dashboard/login
- group: commercial
  title: ''
  type: Pricing
  url: https://travelriskapi.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travelriskapi.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://travelriskapi.com/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://travelriskapi.com/terms
- group: other
  title: ''
  type: APICatalog
  url: https://travelriskapi.com/.well-known/api-catalog
- group: docs
  title: ''
  type: InteractiveDocs
  url: https://api.travelriskapi.com/docs
- group: commercial
  href: https://artifacts.apis.io/travel-risk-api/terms/travel-risk-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/travel-risk-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/travel-risk-api/privacy/travel-risk-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/travel-risk-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/travel-risk-api/eligibility/travel-risk-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/travel-risk-api-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/travel-risk-api/data-license/travel-risk-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/travel-risk-api-data-license.yml
created: '2026-10-09'
description: 'Travel Risk API by Travel Code is a REST API for real-time travel safety data: government travel advisories, natural disaster alerts, armed-conflict events and composite country risk scores for 229 countries and territories, plus a companion Aviation API covering airport status, security, immigration, weather and flight data. One API key opens both; a free plan needs no card, and a hosted MCP server exposes 15 tools.'
finops:
- has_sources: true
  method: derived
  name: Travel Risk API Finops
  primary_unit: subscription
  service_category: ''
  slug: travel-risk-api-finops
  template: false
image: https://travelriskapi.com/og/home.png?lang=en
json_schemas:
- name: RecoverRequest
  property_count: 1
  slug: travel-risk-api-recover-request
- name: RegisterRequest
  property_count: 2
  slug: travel-risk-api-register-request
- name: TripRequest
  property_count: 3
  slug: travel-risk-api-trip-request
jsonld:
- class_count: 6
  name: Travel Risk Api Context
  property_count: 20
  slug: travel-risk-api-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.travelriskapi.com requiring OAuth; 15 tools listed.
  name: Travel Risk API MCP Server
  slug: travel-risk-api-mcp-server
modified: '2026-10-09'
name: Travel Risk API
nav: Providers
network: true
overview: 'Travel Risk API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Adb API, Auth API, Billing API, and 5 more. Tagged areas include Travel, Travel Risk, Travel Advisories, Aviation, and Airports.


  The Travel Risk API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Travel Risk API''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Travel Risk API Plans Pricing
  plan_count: 4
  slug: travel-risk-api-plans-pricing
- name: Travel Risk API Price Estimates
  plan_count: 0
  slug: travel-risk-api-price-estimates
random_paper: 19
rate_limits:
- limit_count: 10
  name: Travel Risk API Rate Limits
  slug: travel-risk-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Travel Risk API API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 1
  slug: travel-risk-api-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.9
  coverage:
    artifact_dirs: 37
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 30.2
    discoverability: 91.7
    operational_transparency: 57.1
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/travel-risk-api/travel-risk-api-2026-10-11T131138.png
security:
- kind: authentication
  name: Travel Risk API Authentication
  slug: travel-risk-api-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Travel Risk API Domain Security
  slug: travel-risk-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: travel-risk-api
tags:
- Travel
- Travel Risk
- Travel Advisories
- Aviation
- Airports
- Risk Scoring
- Safety
- Disaster Alerts
website: https://travelriskapi.com/
---
