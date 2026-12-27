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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: TransCAPI Agentic Access
  operation_count: 28
  slug: transcapi-agentic-access
  summary_line: 28 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.transcapi.com
  baseurl_source: declared
  description: The Airports API from TransCAPI — 2 operation(s) for airports.
  name: TransCAPI Airports API
  phrasing_intents:
  - id: getV1AirportsJson
    intent: List airports with scheduled flights
    question: Which airports in Great Britain have scheduled flights?
  - id: getV1Airports{iata}Json
    intent: Get an airport and its public transport
    question: What rail, bus and tram stops serve a given airport?
  phrasing_ops: 2
  slug: transcapi-airports-api
- baseURL: https://api.transcapi.com
  baseurl_source: declared
  description: The Alerts API from TransCAPI — 3 operation(s) for alerts.
  name: TransCAPI Alerts API
  phrasing_intents:
  - id: getV1AlertsJson
    intent: List my push alerts
    question: Which push alerts have I set up?
  - id: postV1AlertsJson
    intent: Create a push alert
    question: How do I get a webhook when a bus is approaching a stop?
  - id: deleteV1Alerts{alertId}Json
    intent: Delete a push alert
    question: How do I stop a push alert?
  - id: getV1Alerts{alertId}Json
    intent: Get a push alert and its deliveries
    question: Has my push alert been delivered recently?
  - id: postV1AlertsByAlertIdTestJson
    intent: Test a push alert
    question: Can I test my webhook URL before saving an alert?
  phrasing_ops: 5
  slug: transcapi-alerts-api
- baseURL: https://api.transcapi.com
  baseurl_source: declared
  description: The Bus API from TransCAPI — 9 operation(s) for bus.
  name: TransCAPI Bus API
  phrasing_intents:
  - id: getV1BusActivityJson
    intent: Track bus activity by line or vehicle
    question: How far has a particular bus line travelled over the last week?
  - id: getV1BusReliabilityJson
    intent: Get bus punctuality by route or line
    question: What share of a route's calls are on time?
  - id: getV1BusRoutesJson
    intent: Find bus routes by line, operator or stop
    question: Which bus routes serve a given stop?
  - id: getV1BusRoutes{routeId}Json
    intent: Get a bus route's stops and timetable
    question: What stops does a bus route call at on a given day?
  - id: getV1BusServices{tripId}Json
    intent: Track one scheduled bus journey
    question: Where is a specific bus journey now?
  - id: getV1BusStopReliability{atcocode}Json
    intent: Get punctuality at a bus stop
    question: How punctual are buses at a particular stop?
  - id: getV1BusStopTimetables{atcocode}Json
    intent: Get departures and arrivals for a bus stop
    question: What buses are due at a stop right now?
  - id: getV1BusStopsJson
    intent: Find bus stops near a location
    question: Which bus stops are near a given latitude and longitude?
  phrasing_ops: 9
  slug: transcapi-bus-api
- baseURL: https://api.transcapi.com
  baseurl_source: declared
  description: The Disruptions API from TransCAPI — 1 operation(s) for disruptions.
  name: TransCAPI Disruptions API
  phrasing_intents:
  - id: getV1DisruptionsJson
    intent: List planned works and incidents
    question: Are there planned engineering works on National Rail lines today?
  phrasing_ops: 1
  slug: transcapi-disruptions-api
- baseURL: https://api.transcapi.com
  baseurl_source: declared
  description: The Journey API from TransCAPI — 3 operation(s) for journey.
  name: TransCAPI Journey API
  phrasing_intents:
  - id: getV1JourneyJson
    intent: Plan a journey between two points
    question: How do I plan a bus, train or walk journey between two coordinates?
  - id: getV1JourneyReachableJson
    intent: Find the area reachable by public transport
    question: What area can I reach by bus, train or tram from a point within a set time?
  - id: postV1JourneyTravelTimesJson
    intent: Get travel times to many destinations
    question: How long does it take to get from one point to up to 500 destinations by public transport?
  phrasing_ops: 3
  slug: transcapi-journey-api
- baseURL: https://api.transcapi.com
  baseurl_source: declared
  description: The Places API from TransCAPI — 1 operation(s) for places.
  name: TransCAPI Places API
  phrasing_intents:
  - id: getV1PlacesJson
    intent: Search stops, settlements and streets
    question: How do I find a bus stop by name?
  phrasing_ops: 1
  slug: transcapi-places-api
- baseURL: https://api.transcapi.com
  baseurl_source: declared
  description: The Rail API from TransCAPI — 7 operation(s) for rail.
  name: TransCAPI Rail API
  phrasing_intents:
  - id: getV1RailFaresJson
    intent: Get rail fares between two stations
    question: What is the cheapest off-peak return fare from London to Edinburgh?
  - id: getV1RailRailcardsJson
    intent: List railcards available for fares
    question: Which railcards can I use to get cheaper fares?
  - id: getV1RailRoutesJson
    intent: Find rail routes by operator
    question: Which train operating company runs services from Manchester to Liverpool?
  - id: getV1RailRoutes{routeId}Json
    intent: Get a rail operator's services for a day
    question: What trains does Northern run on a given day?
  - id: getV1RailServices{tripId}Json
    intent: Get a train's stops and times
    question: Where does a specific train stop and when?
  - id: getV1RailStationTimetables{crsCode}Json
    intent: Get departures and arrivals for a station
    question: What trains are leaving or arriving at Leeds right now?
  - id: getV1RailStationsJson
    intent: Find rail stations near a location
    question: Which rail stations are near a given latitude and longitude?
  phrasing_ops: 7
  slug: transcapi-rail-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/transcapi/capabilities/transcapi-capability-edges.yml
  title: TransCAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/transcapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/transcapi/agentic-access/transcapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transcapi-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/transcapi/rate-limits/transcapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transcapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transcapi/plans/transcapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transcapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/transcapi/rules/transcapi-rules.yml
  title: ''
  type: Spectral
  url: rules/transcapi-rules.yml
- group: design
  href: https://artifacts.apis.io/transcapi/vocabulary/transcapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transcapi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/transcapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/transcapi/changelog/transcapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/transcapi-changelog.yml
- group: design
  href: https://artifacts.apis.io/transcapi/conventions/transcapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/transcapi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/transcapi/authentication/transcapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transcapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/transcapi/errors/transcapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transcapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transcapi/conformance/transcapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transcapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transcapi/llms/transcapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcapi-llms.txt
- group: other
  href: https://artifacts.apis.io/transcapi/hosts/transcapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcapi-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.transcapi.com/docs/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.transcapi.com`
- group: auth
  href: https://artifacts.apis.io/transcapi/security/transcapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.transcapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.transcapi.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.transcapi.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.transcapi.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.transcapi.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.transcapi.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tcdataconsultants
- group: commercial
  title: ''
  type: Pricing
  url: https://www.transcapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.transcapi.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transcapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transcapi.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.transcapi.com/static/transcapi.postman_collection.json
- group: commercial
  href: https://artifacts.apis.io/transcapi/terms/transcapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transcapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transcapi/privacy/transcapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transcapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transcapi/eligibility/transcapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transcapi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/transcapi/data-license/transcapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transcapi-data-license.yml
created: '2026-10-30'
description: TransCAPI provides a public transport API covering the United Kingdom and Ireland, with extensions to the Netherlands and Belgium. It offers live bus and train timetables, journey planning, rail fare data, disruption alerts, bus punctuality metrics, reachability maps, and webhook notifications. The service includes a free tier of 100 requests per day and paid plans for higher volume.
finops:
- has_sources: true
  method: derived
  name: TransCAPI Finops
  primary_unit: ''
  service_category: ''
  slug: transcapi-finops
  template: true
image: https://www.transcapi.com/static/img/favicon.ico
layout: provider
modified: '2026-10-30'
name: TransCAPI
nav: Providers
network: true
overview: 'TransCAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Airports API, Alerts API, Bus API, and 4 more. Tagged areas include Company, Transport, United Kingdom, and Ireland.


  The TransCAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  TransCAPI''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 26 more developer resources.'
plans:
- name: TransCAPI Plans Pricing
  plan_count: 4
  slug: transcapi-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 8
  name: TransCAPI Rate Limits
  slug: transcapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: TransCAPI API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: transcapi-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.74
  coverage:
    artifact_dirs: 39
    catalog_earned: 61.8
    catalog_earned_first_party: 24.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 49.3
    developer_ergonomics: 62.1
    discoverability: 64.3
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/transcapi/transcapi-2026-11-03T145020.png
security:
- kind: authentication
  name: TransCAPI Authentication
  slug: transcapi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TransCAPI Domain Security
  slug: transcapi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: transcapi
tags:
- Company
- Transport
- United Kingdom
- Ireland
website: https://www.transcapi.com/
---
