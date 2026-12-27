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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: MapQuest Agentic Access
  operation_count: 11
  slug: mapquest-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- description: The MapQuest Geocoding API converts addresses into geographic coordinates and vice versa, supporting both single and batch geocoding requests.
  name: MapQuest Geocoding API
  slug: mapquest-geocoding-api
- description: The MapQuest Static Map API returns a map image based on specified parameters including center, zoom, size, and map type.
  name: MapQuest Static Map API
  slug: mapquest-static-map-api
- description: The MapQuest Traffic API returns traffic incidents for a specified bounding box in JSON or XML formats, including road construction and collisions.
  name: MapQuest Traffic API
  slug: mapquest-traffic-api
- description: The MapQuest Search API supports radius, rectangle, polygon, and corridor searches against MapQuest hosted data tables, returning matching points of interest with attributes.
  name: MapQuest Search API
  slug: mapquest-search-api
- description: The MapQuest Place Search API returns places matching a search query, with support for category, location, and bounding-box filtering.
  name: MapQuest Place Search API
  slug: mapquest-place-search-api
- description: The MapQuest Search Ahead API delivers prediction-based search suggestions as users type, supporting addresses, places, categories, and admin areas.
  name: MapQuest Search Ahead API
  slug: mapquest-search-ahead-api
- description: The MapQuest Geolocation API returns the approximate location of a device based on cell tower and Wi-Fi access point information.
  name: MapQuest Geolocation API
  slug: mapquest-geolocation-api
- description: The MapQuest Icons API serves customizable map marker icons for use with MapQuest static and interactive maps.
  name: MapQuest Icons API
  slug: mapquest-icons-api
- description: The MapQuest Data Manager API allows developers to upload, manage, and query custom hosted data tables for use with MapQuest search and mapping services.
  name: MapQuest Data Manager API
  slug: mapquest-data-manager-api
- baseURL: https://www.mapquestapi.com/directions/v2
  baseurl_source: declared
  description: The Directions API from MapQuest — 8 operation(s) for directions.
  name: MapQuest Directions API
  phrasing_intents:
  - id: getRoute
    intent: Get a route between locations (GET)
    question: How do I get a route between two locations with the v2 GET route endpoint?
  - id: postRoute
    intent: Calculate a route between locations (POST)
    question: Can I calculate a route between locations with a POST request?
  - id: getOptimizedRoute
    intent: Get an optimized route (GET)
    question: How do I get an optimized route between locations with the v2 GET optimized route endpoint?
  - id: postOptimizedRoute
    intent: Calculate an optimized route (POST)
    question: Can I calculate an optimized route between locations with a POST request?
  - id: postRouteMatrix
    intent: Calculate a route matrix (POST)
    question: Can I calculate a matrix of routes between several origins and destinations with a POST request?
  - id: createRouteMatrixJob
    intent: Submit an asynchronous route matrix job
    question: Can I submit a route matrix calculation as an asynchronous job?
  - id: getRouteMatrixJob
    intent: Check a route matrix job
    question: How do I check the status of a route matrix job?
  - id: getRouteMatrixJobResults
    intent: Get a route matrix job's results
    question: How do I download the results of a finished route matrix job?
  phrasing_ops: 11
  slug: mapquest-directions-api
artifact_total: 18
collections:
- collection_type: open
  name: MapQuest Directions API
  slug: open-mapquest-directions-api
- collection_type: open
  name: MapQuest Directions API
  slug: open-mapquest
common:
- group: other
  href: https://artifacts.apis.io/mapquest/capabilities/mapquest-capability-edges.yml
  title: MapQuest Business Capability Map
  type: CapabilityMap
  url: capabilities/mapquest-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mapquest/plans/mapquest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mapquest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mapquest/rate-limits/mapquest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mapquest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mapquest/finops/mapquest-finops.yml
  title: ''
  type: FinOps
  url: finops/mapquest-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.mapquest.com/
- group: agent
  href: https://artifacts.apis.io/mapquest/agentic-access/mapquest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mapquest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mapquest/security/mapquest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapquest-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MapQuest
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mapquest
- group: start
  title: ''
  type: Portal
  url: https://developer.mapquest.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mapquest.com/documentation/
- group: start
  title: ''
  type: Signup
  url: https://developer.mapquest.com/plan_purchase/steps/business_edition/business_edition_free/register
- group: start
  title: ''
  type: Login
  url: https://developer.mapquest.com/user/login
- group: operate
  title: ''
  type: Support
  url: https://developer.mapquest.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hello.mapquest.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hello.mapquest.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://developer.mapquest.com/blog/archive/
- group: commercial
  href: https://artifacts.apis.io/mapquest/terms/mapquest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mapquest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mapquest/eligibility/mapquest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mapquest-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mapquest/ai-preferences/mapquest-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mapquest-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mapquest/data-license/mapquest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mapquest-data-license.yml
created: '2025-01-07'
description: MapQuest provides mapping, geocoding, routing, and traffic data APIs for developers to build location-aware applications. The developer portal offers free API keys and documentation for directions, static maps, geocoding, and traffic incident services.
finops:
- has_sources: false
  method: generated
  name: MapQuest Finops
  primary_unit: request
  service_category: API
  slug: mapquest-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mapquest.png
layout: provider
modified: '2026-05-19'
name: MapQuest
nav: Providers
network: true
overview: 'MapQuest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Directions API, and 9 more. Tagged areas include Geocoding, Mapping, Maps, Navigation, and Routing.


  The MapQuest catalog on APIs.io includes 1 Spectral governance ruleset.


  MapQuest''s developer surface includes developer portal, getting-started guide, signup flow, support, engineering blog, and 16 more developer resources.'
plans:
- name: MapQuest Plans Pricing
  plan_count: 3
  slug: mapquest-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: MapQuest Rate Limits
  slug: mapquest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: MapQuest API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: mapquest-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.32
  coverage:
    artifact_dirs: 21
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 44.0
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mapquest/mapquest-2026-06-20T184933.png
security:
- kind: domain-security
  name: MapQuest Domain Security
  slug: mapquest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mapquest
tags:
- Geocoding
- Mapping
- Maps
- Navigation
- Routing
- Traffic
website: https://www.mapquest.com/
---
