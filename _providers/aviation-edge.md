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
  - sandbox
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Aviation Edge Agentic Access
  operation_count: 17
  slug: aviation-edge-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- baseURL: https://aviation-edge.com/v2/public
  baseurl_source: declared
  description: Static reference data
  name: Aviation Edge Reference API
  phrasing_intents:
  - id: getRoutes
    intent: List airline operating routes
    question: Which airlines fly a given route?
  - id: getAirports
    intent: Look up an airport
    question: What are the coordinates and timezone of an airport?
  - id: getAirlines
    intent: Look up an airline
    question: What is an airline's hub and fleet size?
  - id: getAircraft
    intent: Look up an aircraft
    question: What is the registration and model of an aircraft?
  - id: getAircraftTypes
    intent: Look up an aircraft type
    question: What model name does an IATA aircraft type code refer to?
  - id: getCities
    intent: Look up a city
    question: What are the coordinates and timezone of a city?
  - id: getCountries
    intent: Look up a country
    question: What currency and capital does a country have?
  - id: getTaxes
    intent: Look up an aviation tax code
    question: What does a given aviation tax code stand for?
  phrasing_ops: 11
  slug: aviation-edge-reference-api
- baseURL: https://aviation-edge.com/v2/public
  baseurl_source: declared
  description: Satellite tracking data
  name: Aviation Edge Satellites API
  phrasing_intents:
  - id: getSatelliteDetails
    intent: Track satellites and space objects
    question: Where is a satellite right now, and what are its orbital elements?
  phrasing_ops: 1
  slug: aviation-edge-satellites-api
- baseURL: https://aviation-edge.com/v2/public
  baseurl_source: declared
  description: Airport schedules and flight timetables
  name: Aviation Edge Schedules API
  phrasing_intents:
  - id: getTimetable
    intent: Get an airport's real-time timetable
    question: What is the real-time departure or arrival schedule for an airport?
  - id: getFutureFlights
    intent: Get an airport's future schedule
    question: What flights are scheduled to depart or arrive at an airport next month?
  phrasing_ops: 2
  slug: aviation-edge-schedules-api
- baseURL: https://aviation-edge.com/v2/public
  baseurl_source: declared
  description: Airport and FIR NOTAM data
  name: Aviation Edge NOTA Ms API
  phrasing_intents:
  - id: getNotams
    intent: Get NOTAMs for an airport or FIR
    question: What NOTAMs are in effect for a particular airport?
  phrasing_ops: 1
  slug: aviation-edge-notams-api
- baseURL: https://aviation-edge.com/v2/public
  baseurl_source: declared
  description: Real-time and historical flight tracking
  name: Aviation Edge Realtime API
  phrasing_intents:
  - id: getRealTimeFlights
    intent: Track live flights worldwide
    question: Where is a particular flight right now?
  - id: getHistoricalFlights
    intent: Get an airport's past flight schedule
    question: What flights departed or arrived at an airport yesterday?
  phrasing_ops: 2
  slug: aviation-edge-realtime-api
artifact_total: 22
collections:
- collection_type: open
  name: Aviation Edge Real-Time API
  slug: open-aviation-edge-real-time-api
- collection_type: open
  name: Aviation Edge Real-Time Reference API
  slug: open-aviation-edge-reference-api
- collection_type: open
  name: Aviation Edge Real-Time Satellites API
  slug: open-aviation-edge-satellites-api
- collection_type: open
  name: Aviation Edge Real-Time Schedules API
  slug: open-aviation-edge-schedules-api
- collection_type: open
  name: Aviation Edge API
  slug: open-aviation-edge
common:
- group: other
  href: https://artifacts.apis.io/aviation-edge/capabilities/aviation-edge-capability-edges.yml
  title: Aviation Edge Business Capability Map
  type: CapabilityMap
  url: capabilities/aviation-edge-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/aviation-edge/overlays/aviation-edge-real-time-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aviation-edge-real-time-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aviation-edge/overlays/aviation-edge-notams-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aviation-edge-notams-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://aviation-edge.com/
- group: agent
  href: https://artifacts.apis.io/aviation-edge/agentic-access/aviation-edge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aviation-edge-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aviation-edge/security/aviation-edge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aviation-edge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aviation-edge/authentication/aviation-edge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aviation-edge-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aviation-edge.com/developers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AviationEdgeAPI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aviation-edge/
- group: company
  title: ''
  type: Blog
  url: https://aviation-edge.com/blog/
- group: build
  href: https://artifacts.apis.io/aviation-edge/packages/aviation-edge-packages.yml
  title: ''
  type: Packages
  url: packages/aviation-edge-packages.yml
- group: build
  href: https://artifacts.apis.io/aviation-edge/packages/aviation-edge-packages.yml
  title: ''
  type: SDKs
  url: packages/aviation-edge-packages.yml
- group: agent
  href: https://artifacts.apis.io/aviation-edge/mcp/aviation-edge-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/aviation-edge-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aviation-edge/llms/aviation-edge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aviation-edge-llms.txt
- group: design
  href: https://artifacts.apis.io/aviation-edge/conformance/aviation-edge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aviation-edge-conformance.yml
- group: design
  href: https://artifacts.apis.io/aviation-edge/errors/aviation-edge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aviation-edge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aviation-edge/lifecycle/aviation-edge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aviation-edge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aviation-edge/conventions/aviation-edge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aviation-edge-conventions.yml
- group: design
  href: https://artifacts.apis.io/aviation-edge/data-model/aviation-edge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aviation-edge-data-model.yml
- group: start
  href: https://artifacts.apis.io/aviation-edge/sandbox/aviation-edge-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aviation-edge-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/aviation-edge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/aviation-edge/plans/aviation-edge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aviation-edge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aviation-edge/rate-limits/aviation-edge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aviation-edge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aviation-edge/finops/aviation-edge-finops.yml
  title: ''
  type: FinOps
  url: finops/aviation-edge-finops.yml
- group: docs
  title: ''
  type: Documentation
  url: https://aviation-edge.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://aviation-edge.com/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://aviation-edge.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://aviation-edge.com/premium-api/
- group: start
  title: ''
  type: SignUp
  url: https://aviation-edge.com/premium-api/
- group: start
  title: ''
  type: Login
  url: https://aviation-edge.com/subscribe/login.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aviation-edge.com/api-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aviation-edge.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://aviation-edge.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://aviation-edge.com/frequently-asked-questions/
- group: start
  title: ''
  type: Console
  url: https://aviation-edge.com/get.php
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://aviation-edge.com/service-level-agreement/
- group: company
  title: ''
  type: BlogRSS
  url: https://aviation-edge.com/feed/
- group: commercial
  href: https://artifacts.apis.io/aviation-edge/terms/aviation-edge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aviation-edge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aviation-edge/privacy/aviation-edge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aviation-edge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aviation-edge/eligibility/aviation-edge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aviation-edge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aviation-edge/ai-preferences/aviation-edge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aviation-edge-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aviation-edge/data-license/aviation-edge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aviation-edge-data-license.yml
created: '2025-02-06'
description: Aviation Edge is a leading provider of aviation data and technology solutions for the global aviation industry. The company offers comprehensive and accurate data sets that cover everything from flight schedules and airline information to airport details and aircraft data.
finops:
- has_sources: true
  method: derived
  name: Aviation Edge Finops
  primary_unit: calls
  service_category: ''
  slug: aviation-edge-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aviation-edge.png
layout: provider
modified: '2026-09-04'
name: Aviation Edge
nav: Providers
network: true
overview: 'Aviation Edge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Reference API, Satellites API, Schedules API, and 2 more. Tagged areas include Airlines, Airports, Aviation, Flight Data, and Real-Time.


  The Aviation Edge catalog on APIs.io includes 1 Spectral governance ruleset.


  Aviation Edge''s developer surface includes authentication, developer portal, engineering blog, sandbox, documentation, API reference, getting-started guide, and 36 more developer resources.'
plans:
- name: Aviation Edge Plans Pricing
  plan_count: 4
  slug: aviation-edge-plans-pricing
- name: Aviation Edge Price Estimates
  plan_count: 0
  slug: aviation-edge-price-estimates
random_paper: 29
rate_limits:
- limit_count: 4
  name: Aviation Edge Rate Limits
  slug: aviation-edge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Aviation Edge API Rules
  rule_count: 69
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 3
  slug: aviation-edge-rules
score:
  band: strong
  composite: 63.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 62.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.66
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 67.5
    developer_ergonomics: 71.5
    discoverability: 80.4
    operational_transparency: 38.1
  previous_composite: 63.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aviation-edge/aviation-edge-2026-06-20T172729.png
security:
- kind: authentication
  name: Aviation Edge Authentication
  slug: aviation-edge-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Aviation Edge Domain Security
  slug: aviation-edge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: aviation-edge-airport-schedules
  slug: aviation-edge-airport-schedules
  url: https://artifacts.apis.io/aviation-edge/skills/aviation-edge-airport-schedules.md
- name: aviation-edge-notam-monitoring
  slug: aviation-edge-notam-monitoring
  url: https://artifacts.apis.io/aviation-edge/skills/aviation-edge-notam-monitoring.md
- name: aviation-edge-reference-lookup
  slug: aviation-edge-reference-lookup
  url: https://artifacts.apis.io/aviation-edge/skills/aviation-edge-reference-lookup.md
- name: aviation-edge-track-live-flights
  slug: aviation-edge-track-live-flights
  url: https://artifacts.apis.io/aviation-edge/skills/aviation-edge-track-live-flights.md
slug: aviation-edge
tags:
- Airlines
- Airports
- Aviation
- Flight Data
- Real-Time
website: https://aviation-edge.com/
---
