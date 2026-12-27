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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Infoplaza Agentic Access
  operation_count: 37
  slug: infoplaza-agentic-access
  summary_line: 37 operations
api_count: 1
apis:
- baseURL: https://api.infoplaza.com
  baseurl_source: declared
  description: The Geo API from Infoplaza — 2 operation(s) for geo.
  name: Infoplaza Geo API
  phrasing_intents:
  - id: getV1GeoNearby
    intent: Find the nearest place to a coordinate
    question: What is the nearest city or town to a given latitude and longitude?
  - id: getV1GeoSearch
    intent: Search places by free text
    question: How do I find cities or towns matching a place name?
  phrasing_ops: 2
  slug: infoplaza-geo-api
- baseURL: https://api.infoplaza.com
  baseurl_source: declared
  description: The Marine API from Infoplaza — 7 operation(s) for marine.
  name: Infoplaza Marine API
  phrasing_intents:
  - id: getV1MarineShippingPoint
    intent: Get a weather forecast for a shipping point
    question: What wind and wave forecast does a vessel get while it is docked?
  - id: getV1MarineShippingRoute
    intent: Get a weather forecast along a shipping route
    question: How do I get a weather forecast that moves with a vessel along a route?
  - id: getV1MarineEnsembleModels
    intent: List marine ensemble weather models
    question: Which ensemble weather models are available for a given marine location?
  - id: getV1MarineTimeseriesModels
    intent: List marine timeseries weather models
    question: Which marine timeseries weather models cover a given location?
  - id: getV1MarineTimeseriesPoint
    intent: Get a timeseries forecast for a marine point
    question: What does a marine timeseries forecast look like for a single location?
  - id: getV1MarineTimeseriesRoute
    intent: Get a time-synchronized forecast along a route
    question: How do I get a weather forecast that syncs with a vessel's estimated arrival time at each waypoint?
  - id: getV1MarineEnsemblePoint
    intent: Get an ensemble forecast for a marine point
    question: Can I get an ensemble forecast with min, max and mean for a single marine location?
  phrasing_ops: 7
  slug: infoplaza-marine-api
- baseURL: https://api.infoplaza.com
  baseurl_source: declared
  description: The Observations API from Infoplaza — 5 operation(s) for observations.
  name: Infoplaza Observations API
  phrasing_intents:
  - id: getV1ObservationsSources
    intent: List observation sources and groups
    question: Which weather and marine observation sources can I request data from?
  - id: getV1ObservationsArea
    intent: Get observations within a geographic area
    question: How do I get the latest weather observations over a country?
  - id: getV1ObservationsPoint
    intent: Get observations near a point
    question: What is the most recent observation at a given latitude and longitude?
  - id: getV1ObservationsStation
    intent: Get observations from one station
    question: How do I get the latest observation from a specific station?
  - id: getV1ObservationsStations
    intent: List stations of a source or group
    question: Which stations does a weather source cover?
  phrasing_ops: 5
  slug: infoplaza-observations-api
- baseURL: https://api.infoplaza.com
  baseurl_source: declared
  description: The Port API from Infoplaza — 2 operation(s) for port.
  name: Infoplaza Port API
  phrasing_intents:
  - id: getV1PortList
    intent: List seaports by size
    question: Which large seaports are in the NGA World Port Index?
  - id: getV1PortInfo
    intent: Get full details for one port
    question: What is the maximum vessel length and depth at a specific port?
  phrasing_ops: 2
  slug: infoplaza-port-api
- baseURL: https://api.infoplaza.com
  baseurl_source: declared
  description: The Storms API from Infoplaza — 1 operation(s) for storms.
  name: Infoplaza Storms API
  phrasing_intents:
  - id: getV1Storms
    intent: Track active tropical storms globally
    question: Where are the hurricanes, typhoons and cyclones right now?
  phrasing_ops: 1
  slug: infoplaza-storms-api
- baseURL: https://api.infoplaza.com
  baseurl_source: declared
  description: The Traffic API from Infoplaza — 2 operation(s) for traffic.
  name: Infoplaza Traffic API
  phrasing_intents:
  - id: getV1TrafficOverview
    intent: Get a real-time traffic snapshot
    question: How congested are Dutch roads right now?
  - id: getV1TrafficGeo
    intent: Get traffic events as GeoJSON
    question: Can I get road closures and congestion as GeoJSON for a map?
  phrasing_ops: 2
  slug: infoplaza-traffic-api
- baseURL: https://api.infoplaza.com
  baseurl_source: declared
  description: The Transit API from Infoplaza — 4 operation(s) for transit.
  name: Infoplaza Transit API
  phrasing_intents:
  - id: getV1TransitPlannerSearch
    intent: Search transit planner locations
    question: How do I find transit stops or lines near a place?
  - id: getV1TransitImplanner
    intent: Stream real-time transit trip options
    question: Can the trip planner keep re-planning a journey and stream every result as it comes?
  - id: getV1TransitStopNearby
    intent: List transit stops near a location
    question: What transit stops are within walking distance of a GPS coordinate?
  - id: getV1TransitStopDepartures
    intent: List departures from a stopplace
    question: Which public transport trips leave a stopplace in the next hour?
  phrasing_ops: 4
  slug: infoplaza-transit-api
- baseURL: https://api.infoplaza.com
  baseurl_source: declared
  description: The Weather API from Infoplaza — 14 operation(s) for weather.
  name: Infoplaza Weather API
  phrasing_intents:
  - id: getV1WeatherForecast
    intent: Get a weather forecast for a location
    question: What will the weather be like at a given latitude and longitude over the next week?
  - id: getV1WeatherRadar
    intent: Get radar precipitation nowcasts
    question: How intense is the rainfall at a location right now, and how far out does the radar cover?
  - id: getV1WeatherClimate
    intent: Get long-term climate averages for a location
    question: What are the average temperatures and precipitation for a location over the last ten years?
  - id: getV1WeatherWarnings
    intent: Get weather warnings for a location
    question: Are there any active weather warnings for a given latitude and longitude?
  - id: getV1WeatherTextNl
    intent: Get Dutch weather texts for the Netherlands
    question: Can I read the meteorologist-written weather text for the Netherlands?
  - id: getV1WeatherEnsembleModels
    intent: List available ensemble weather models
    question: Which ensemble weather models are available for a location?
  - id: getV1WeatherMapsModels
    intent: List available maps weather models
    question: Which maps weather models are available for a location?
  - id: getV1WeatherTimeseriesModels
    intent: List available timeseries weather models
    question: Which timeseries weather models are available for a location?
  phrasing_ops: 14
  slug: infoplaza-weather-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/infoplaza/capabilities/infoplaza-capability-edges.yml
  title: Infoplaza Business Capability Map
  type: CapabilityMap
  url: capabilities/infoplaza-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/infoplaza/vocabulary/infoplaza-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infoplaza-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/infoplaza/conventions/infoplaza-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infoplaza-conventions.yml
- group: design
  href: https://artifacts.apis.io/infoplaza/lifecycle/infoplaza-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infoplaza-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/infoplaza/mcp/infoplaza-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/infoplaza-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/infoplaza/mcp/infoplaza-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/infoplaza-mcp.yml
- group: agent
  href: https://artifacts.apis.io/infoplaza/agentic-access/infoplaza-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infoplaza-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/infoplaza/rate-limits/infoplaza-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infoplaza-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/infoplaza/plans/infoplaza-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infoplaza-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/infoplaza/rules/infoplaza-rules.yml
  title: ''
  type: Spectral
  url: rules/infoplaza-rules.yml
- group: agent
  href: https://artifacts.apis.io/infoplaza/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/infoplaza/authentication/infoplaza-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infoplaza-authentication.yml
- group: design
  href: https://artifacts.apis.io/infoplaza/errors/infoplaza-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infoplaza-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infoplaza/conformance/infoplaza-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infoplaza-conformance.yml
- group: other
  href: https://artifacts.apis.io/infoplaza/grpc/PlanService.proto
  title: ''
  type: Protobuf
  url: grpc/PlanService.proto
- group: other
  href: https://artifacts.apis.io/infoplaza/grpc/PlanResult.proto
  title: ''
  type: Protobuf
  url: grpc/PlanResult.proto
- group: other
  href: https://artifacts.apis.io/infoplaza/grpc/PlanRequest.proto
  title: ''
  type: Protobuf
  url: grpc/PlanRequest.proto
- group: other
  href: https://artifacts.apis.io/infoplaza/overlays/infoplaza-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infoplaza-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infoplaza/hosts/infoplaza-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infoplaza-hosts.yml
- group: other
  href: https://artifacts.apis.io/infoplaza/vendors/infoplaza-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infoplaza-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.infoplaza.com/en/branch/media
- group: company
  title: ''
  type: Blog
  url: https://www.infoplaza.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infoplaza
- group: auth
  href: https://artifacts.apis.io/infoplaza/security/infoplaza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infoplaza-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.infoplaza.com/contact
- group: company
  title: ''
  type: Website
  url: https://www.infoplaza.com/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.infoplaza.com
- group: docs
  title: ''
  type: Documentation
  url: https://platform.infoplaza.com/docs/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.infoplaza.com/docs/get-started/authentication
- group: docs
  title: ''
  type: APIReference
  url: https://platform.infoplaza.com/reference/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://platform.infoplaza.com/pricing
- group: operate
  title: ''
  type: Contact
  url: https://platform.infoplaza.com/contact
- group: company
  title: ''
  type: About
  url: https://www.infoplaza.com/en/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.infoplaza.com/en/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/infoplaza
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infoplaza.com/en/disclaimer-and-privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infoplaza.com/hubfs/General%20Terms%20and%20Conditions%20IPG-EN%20V20251104.pdf
- group: commercial
  href: https://artifacts.apis.io/infoplaza/terms/infoplaza-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infoplaza-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infoplaza/privacy/infoplaza-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infoplaza-privacy-policy.yml
created: '2026-10-28'
description: Infoplaza is a Dutch weather and mobility information company, founded in 2009, that provides meteorological services around the clock to businesses in offshore, shipping, energy, construction, rail, road-ice, outdoor-event and media sectors, and runs consumer brands including Weeronline, Verkeerplaza and I'm Planner. Its Infoplaza Dataplatform (in beta) exposes geo, weather, marine and mobility APIs with unified API-key authentication, documented weather and marine models, a Free tier and paid plans, plus OpenAPI, Postman and MCP server integrations.
finops:
- has_sources: true
  method: derived
  name: Infoplaza Finops
  primary_unit: ''
  service_category: ''
  slug: infoplaza-finops
  template: true
image: https://www.infoplaza.com/hs-fs/hubfs/AdobeStock_393855636.jpeg?width=1280&name=AdobeStock_393855636.jpeg
layout: provider
mcp_servers:
- description: Hosted remote MCP server documented by Infoplaza. The docs state it exposes every Platform API as a tool and that calls use the same api_key, rate limits and credits as direct REST calls.
  name: Infoplaza Dataplatform MCP Server
  slug: infoplaza-dataplatform-mcp-server
modified: '2026-10-28'
name: Infoplaza
nav: Providers
network: true
overview: 'Infoplaza publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Geo API, Marine API, Observations API, and 5 more. Tagged areas include Company, Weather, Mobility, Forecasting, and Event Planning.


  The Infoplaza catalog on APIs.io includes 1 Spectral governance ruleset.


  Infoplaza''s developer surface includes authentication, engineering blog, support, documentation, getting-started guide, API reference, pricing, and 32 more developer resources.'
plans:
- name: Infoplaza Plans Pricing
  plan_count: 4
  slug: infoplaza-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: Infoplaza Rate Limits
  slug: infoplaza-rate-limits
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Infoplaza API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: infoplaza-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 50.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.37
  coverage:
    artifact_dirs: 34
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 50.0
    developer_ergonomics: 62.2
    discoverability: 70.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/infoplaza/infoplaza-2026-11-03T133803.png
security:
- kind: authentication
  name: Infoplaza Authentication
  slug: infoplaza-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Infoplaza Domain Security
  slug: infoplaza-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: place-weather-forecast
  slug: infoplaza-place-weather-forecast
  url: https://artifacts.apis.io/infoplaza/skills/infoplaza-place-weather-forecast.md
- name: port-information
  slug: infoplaza-port-information
  url: https://artifacts.apis.io/infoplaza/skills/infoplaza-port-information.md
- name: shipping-point-forecast
  slug: infoplaza-shipping-point-forecast
  url: https://artifacts.apis.io/infoplaza/skills/infoplaza-shipping-point-forecast.md
- name: shipping-route-forecast
  slug: infoplaza-shipping-route-forecast
  url: https://artifacts.apis.io/infoplaza/skills/infoplaza-shipping-route-forecast.md
- name: station-observations
  slug: infoplaza-station-observations
  url: https://artifacts.apis.io/infoplaza/skills/infoplaza-station-observations.md
- name: transit-departures-near-me
  slug: infoplaza-transit-departures-near-me
  url: https://artifacts.apis.io/infoplaza/skills/infoplaza-transit-departures-near-me.md
slug: infoplaza
tags:
- Company
- Weather
- Mobility
- Forecasting
- Event Planning
- Data Analytics
- Weather Data
- Marine
- Meteorology
- Geospatial
website: https://www.infoplaza.com/en
---
