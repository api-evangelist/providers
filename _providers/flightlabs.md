---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FlightLabs Agentic Access
  operation_count: 19
  slug: flightlabs-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://app.goflightlabs.com
  baseurl_source: declared
  conformant_ops: 2
  description: Aircraft and aircraft type reference data endpoints
  name: FlightLabs Aircraft API
  slug: flightlabs-aircraft-api
- baseURL: https://app.goflightlabs.com
  baseurl_source: declared
  description: Airline reference data endpoints
  name: FlightLabs Airlines API
  slug: flightlabs-airlines-api
- baseURL: https://app.goflightlabs.com
  baseurl_source: declared
  description: Airport reference data endpoints
  name: FlightLabs Airports API
  slug: flightlabs-airports-api
- baseURL: https://app.goflightlabs.com
  baseurl_source: declared
  description: Real-time and historical flight data endpoints
  name: FlightLabs Flights API
  slug: flightlabs-flights-api
- baseURL: https://app.goflightlabs.com
  baseurl_source: declared
  conformant_ops: 1
  description: Countries and cities reference data endpoints
  name: FlightLabs Geography API
  slug: flightlabs-geography-api
- baseURL: https://app.goflightlabs.com
  baseurl_source: declared
  description: Flight pricing and fare data endpoints
  name: FlightLabs Pricing API
  slug: flightlabs-pricing-api
- baseURL: https://app.goflightlabs.com
  baseurl_source: declared
  description: Airline route data endpoints
  name: FlightLabs Routes API
  slug: flightlabs-routes-api
artifact_total: 30
collections:
- collection_type: open
  name: FlightLabs Aircraft API
  slug: open-flightlabs-aircraft-api
- collection_type: open
  name: FlightLabs Aircraft Airlines API
  slug: open-flightlabs-airlines-api
- collection_type: open
  name: FlightLabs Aircraft Airports API
  slug: open-flightlabs-airports-api
- collection_type: open
  name: FlightLabs Aircraft Flights API
  slug: open-flightlabs-flights-api
- collection_type: open
  name: FlightLabs Aircraft Geography API
  slug: open-flightlabs-geography-api
- collection_type: open
  name: FlightLabs Aircraft Pricing API
  slug: open-flightlabs-pricing-api
- collection_type: open
  name: FlightLabs Aircraft Routes API
  slug: open-flightlabs-routes-api
common:
- group: commercial
  href: https://artifacts.apis.io/flightlabs/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/flightlabs/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flightlabs/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/flightlabs/agentic-access/flightlabs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flightlabs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flightlabs/security/flightlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightlabs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flightlabs/authentication/flightlabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flightlabs-authentication.yml
created: '2026-06-13'
description: Aviation data REST API providing real-time and historical flight information, airline schedules, aircraft data, airport details, and global flight tracking with worldwide airline coverage. Operated by Zyla Labs, FlightLabs offers 16+ endpoints covering live flights, flight delays, future predictions, airline routes, and flight pricing.
examples:
- key_count: 2
  name: Airlines
  slug: airlines
- key_count: 2
  name: Airports
  slug: airports
- key_count: 2
  name: Real Time Flights
  slug: real-time-flights
- key_count: 2
  name: Routes
  slug: routes
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flightlabs.png
json_schemas:
- name: AirlineData
  property_count: 15
  slug: airline
- name: AirportData
  property_count: 17
  slug: airport
- name: FlightData
  property_count: 22
  slug: flight
jsonld:
- class_count: 39
  name: Flightlabs Context
  property_count: 5
  slug: flightlabs
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.goflightlabs.com over HTTP.
  name: FlightLabs MCP Server
  slug: flightlabs
modified: '2026-06-13'
name: FlightLabs
nav: Providers
network: true
overview: 'FlightLabs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Aircraft API, Airlines API, Airports API, and 4 more. Tagged areas include Aviation, Flights, Airlines, Airports, and Flight Tracking.


  The FlightLabs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlightLabs'' developer surface includes authentication and 5 more developer resources.'
plans:
- name: Plans
  plan_count: 7
  slug: plans
random_paper: 16
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FlightLabs — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: flightlabs-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 31.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.26
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 62.4
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 31.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/flightlabs/flightlabs-2026-06-20T181312.png
security:
- kind: authentication
  name: FlightLabs Authentication
  slug: flightlabs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: FlightLabs Domain Security
  slug: flightlabs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: flightlabs
tags:
- Aviation
- Flights
- Airlines
- Airports
- Flight Tracking
- Travel
- Real-Time Data
---
