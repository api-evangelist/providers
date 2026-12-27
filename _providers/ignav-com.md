---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ignav-com Agentic Access
  operation_count: 7
  slug: ignav-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://ignav.com
  baseurl_source: declared
  description: The Airports API from ignav-com — 1 operation(s) for airports.
  name: ignav-com Airports API
  phrasing_intents:
  - id: search_airports_api_airports_get
    intent: Search airports by name
    question: Which airports serve a given city or airport code?
  phrasing_ops: 1
  slug: ignav-com-airports-api
- baseURL: https://ignav.com
  baseurl_source: declared
  description: The Fares API from ignav-com — 5 operation(s) for fares.
  name: ignav-com Fares API
  phrasing_intents:
  - id: search_fares_api_fares_search_post
    intent: Search multi-leg flights
    question: Can I search one-way and return legs together?
  - id: search_one_way_api_fares_one_way_post
    intent: Search one-way flights
    question: What is the cheapest one-way flight from London to Paris?
  - id: search_round_trip_api_fares_round_trip_post
    intent: Search round-trip flights
    question: Can I find the cheapest round-trip between two cities?
  - id: get_booking_links_api_fares_booking_links_post
    intent: Get booking links for an itinerary
    question: Can I get a direct booking link for a specific flight?
  - id: search_cheapest_dates_api_fares_cheapest_dates_post
    intent: Find the cheapest dates for a stay
    question: Which dates offer the lowest fare for a stay of a given length?
  phrasing_ops: 5
  slug: ignav-com-fares-api
- baseURL: https://ignav.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from ignav-com — 1 operation(s) for health.
  name: ignav-com Health API
  phrasing_intents:
  - id: health_api_health_get
    intent: Check API availability and release
    question: Is the Ignav API up and running?
  phrasing_ops: 1
  slug: ignav-com-health-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/ignav-com/capabilities/ignav-com-capability-edges.yml
  title: ignav-com Business Capability Map
  type: CapabilityMap
  url: capabilities/ignav-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ignav-com/agentic-access/ignav-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ignav-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ignav-com/plans/ignav-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ignav-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ignav-com/rules/ignav-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ignav-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ignav-com/json-ld/ignav-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ignav-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ignav-com/vocabulary/ignav-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ignav-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ignav-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ignav-com/data-model/ignav-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ignav-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ignav-com/authentication/ignav-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ignav-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ignav-com/lifecycle/ignav-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ignav-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ignav-com/errors/ignav-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ignav-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ignav-com/conformance/ignav-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ignav-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ignav-com/llms/ignav-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ignav-com-llms.txt
- group: build
  href: https://artifacts.apis.io/ignav-com/mcp/ignav-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ignav-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ignav-com/mcp/ignav-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ignav-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ignav-com/well-known/ignav-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ignav-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ignav-com/hosts/ignav-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ignav-com-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://ignav.com/playground
- group: start
  title: ''
  type: SignUp
  url: https://ignav.com/signup
- group: docs
  title: ''
  type: APIReference
  url: https://ignav.com/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/ignav-com/security/ignav-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ignav-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ignav.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ignav.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://ignav.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ignav.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ignav.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:gus@ignav.com
- group: start
  title: ''
  type: GettingStarted
  url: https://ignav.com/docs/quickstart
- group: commercial
  href: https://artifacts.apis.io/ignav-com/terms/ignav-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ignav-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ignav-com/privacy/ignav-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ignav-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ignav-com/eligibility/ignav-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ignav-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ignav-com/data-license/ignav-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ignav-com-data-license.yml
created: '2026-10-30'
description: Ignav provides a self‑serve API delivering real‑time flight price data and direct booking links. Developers can search one‑way, round‑trip, multi‑city, and open‑jaw fares, retrieve cheapest‑date options, and obtain affiliate booking URLs. The service offers a free tier with 1,000 requests and usage‑based pricing thereafter, with no monthly minimums or hard rate limits. Documentation includes quickstart guides, API reference, and example code.
finops:
- has_sources: true
  method: derived
  name: ignav-com Finops
  primary_unit: ''
  service_category: ''
  slug: ignav-com-finops
  template: true
image: https://ignav.com/og-image.png
json_schemas:
- name: AirportModel
  property_count: 4
  slug: ignav-com-airport-model
- name: BookingLinksRequest
  property_count: 14
  slug: ignav-com-booking-links-request
- name: CheapestDatesRequest
  property_count: 16
  slug: ignav-com-cheapest-dates-request
- name: FareSearchRequest
  property_count: 13
  slug: ignav-com-fare-search-request
- name: FareSearchResponseModel
  property_count: 6
  slug: ignav-com-fare-search-response-model
- name: HealthResponseModel
  property_count: 2
  slug: ignav-com-health-response-model
- name: OneWayRequest
  property_count: 17
  slug: ignav-com-one-way-request
- name: RoundTripRequest
  property_count: 19
  slug: ignav-com-round-trip-request
jsonld:
- class_count: 30
  name: Ignav Com Context
  property_count: 80
  slug: ignav-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at ignav.com requiring OAuth.
  name: ignav-com MCP Server
  slug: ignav-com-mcp-yml
modified: '2026-10-30'
name: ignav-com
nav: Providers
network: true
overview: 'ignav-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Airports API, Fares API, and Health API. Tagged areas include Company, Flights, Travel, Pricing, and Data.


  The ignav-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ignav-com''s developer surface includes authentication, sandbox, signup flow, API reference, documentation, pricing, support, and 25 more developer resources.'
plans:
- name: ignav-com Plans Pricing
  plan_count: 1
  slug: ignav-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: ignav-com Rate Limits
  slug: ignav-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: ignav-com API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 3
    warn: 1
  slug: ignav-com-rules
score:
  band: developing
  composite: 52.0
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
    base: 51.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.97
  coverage:
    artifact_dirs: 42
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/ignav-com/ignav-com-2026-11-03T133640.png
security:
- kind: authentication
  name: ignav-com Authentication
  slug: ignav-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ignav-com Domain Security
  slug: ignav-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: search-airports
  slug: ignav-com-search_airports
  url: https://artifacts.apis.io/ignav-com/skills/ignav-com-search_airports.md
- name: search-fares
  slug: ignav-com-search_fares
  url: https://artifacts.apis.io/ignav-com/skills/ignav-com-search_fares.md
slug: ignav-com
tags:
- Company
- Flights
- Travel
- Pricing
- Data
website: https://ignav.com/
---
