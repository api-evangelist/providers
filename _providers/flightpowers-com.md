---
access_model:
  confidence: medium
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: flightpowers-com Agentic Access
  operation_count: 8
  slug: flightpowers-com-agentic-access
  summary_line: 8 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.flightpowers.com
  baseurl_source: spec
  description: Key verification.
  name: flightpowers-com Account API
  phrasing_intents:
  - id: verifyKey
    intent: Test that an API key works
    question: Is my RapidAPI key valid for the FlightPowers account API?
  phrasing_ops: 1
  slug: flightpowers-com-account-api
- baseURL: https://api.flightpowers.com
  baseurl_source: spec
  description: The Flights API from flightpowers-com — 2 operation(s) for flights.
  name: flightpowers-com Flights API
  phrasing_intents:
  - id: v1_flights_oneway_v1_flights_oneway_post
    intent: Search one-way flights
    question: What one-way flights are available between two cities?
  - id: v1_flights_roundtrip_v1_flights_roundtrip_post
    intent: Search round-trip flights
    question: What round-trip flights are available for a holiday?
  phrasing_ops: 2
  slug: flightpowers-com-flights-api
- baseURL: https://api.flightpowers.com
  baseurl_source: spec
  description: The Hotels API from flightpowers-com — 4 operation(s) for hotels.
  name: flightpowers-com Hotels API
  phrasing_intents:
  - id: v1_hotels_search_v1_hotels_search_post
    intent: Search hotels
    question: What hotels are available for my dates in a city?
  - id: v1_hotels_by_name_v1_hotels_by_name_post
    intent: Find a hotel by name
    question: Can I look up a single hotel by its name?
  - id: v1_hotels_rooms_v1_hotels_rooms_post
    intent: List rooms at a hotel
    question: What room types and prices does a hotel offer?
  - id: v1_hotels_resolve_v1_hotels_resolve_post
    intent: Resolve a hotel's details
    question: How do I get a hotel's details when I already have its name or ID?
  phrasing_ops: 4
  slug: flightpowers-com-hotels-api
- description: The Verify API from flightpowers-com — 1 operation(s) for verify.
  name: flightpowers-com Verify API
  phrasing_intents:
  - id: verify_v1_verify_get
    intent: Test that my API key works
    question: How do I check that my RapidAPI key is valid before I start sending real requests?
  phrasing_ops: 1
  slug: flightpowers-com-verify-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/flightpowers-com/capabilities/flightpowers-com-capability-edges.yml
  title: flightpowers-com Business Capability Map
  type: CapabilityMap
  url: capabilities/flightpowers-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flightpowers-com/mcp/flightpowers-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/flightpowers-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flightpowers-com/agentic-access/flightpowers-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flightpowers-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flightpowers-com/plans/flightpowers-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flightpowers-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flightpowers-com/rules/flightpowers-com-rules.yml
  title: ''
  type: Spectral
  url: rules/flightpowers-com-rules.yml
- group: design
  href: https://artifacts.apis.io/flightpowers-com/json-ld/flightpowers-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flightpowers-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/flightpowers-com/vocabulary/flightpowers-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flightpowers-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flightpowers-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flightpowers-com/data-model/flightpowers-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flightpowers-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/flightpowers-com/authentication/flightpowers-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flightpowers-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/flightpowers-com/errors/flightpowers-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flightpowers-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flightpowers-com/conformance/flightpowers-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flightpowers-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flightpowers-com/llms/flightpowers-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flightpowers-com-llms.txt
- group: other
  href: https://artifacts.apis.io/flightpowers-com/hosts/flightpowers-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flightpowers-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flightpowers-com/vendors/flightpowers-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flightpowers-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://flightpowers.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://flightpowers.com/changelog
- group: auth
  href: https://artifacts.apis.io/flightpowers-com/security/flightpowers-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightpowers-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flightpowers.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flightpowers.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://flightpowers.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://flightpowers.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://flightpowers.com/contact
- group: company
  title: ''
  type: Blog
  url: https://flightpowers.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mtnrabi
- group: commercial
  title: ''
  type: Pricing
  url: https://flightpowers.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flightpowers.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flightpowers.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/mtnrabi/workspace/flightpowers
- group: commercial
  href: https://artifacts.apis.io/flightpowers-com/terms/flightpowers-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flightpowers-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flightpowers-com/privacy/flightpowers-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flightpowers-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flightpowers-com/eligibility/flightpowers-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flightpowers-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flightpowers-com/ai-preferences/flightpowers-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flightpowers-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flightpowers-com/data-license/flightpowers-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flightpowers-com-data-license.yml
created: '2026-10-30'
description: FlightPowers provides live travel data APIs for flights and hotels, offering developers endpoint‑by‑endpoint documentation, pricing tiers, and integration guides. Founded by software engineer Matan Rabi, the service scrapes live Google Flights and Booking.com data to deliver up‑to‑date pricing, with free tier limits and paid plans for higher volume.
finops:
- has_sources: true
  method: derived
  name: flightpowers-com Finops
  primary_unit: subscription
  service_category: ''
  slug: flightpowers-com-finops
  template: false
image: https://flightpowers.com/og/RmxpZ2h0UG93ZXJzOiB0cmF2ZWwgZGF0YSBBUEksIGxpdmUgZmxpZ2h0IGFuZCBob3RlbCBwcmljZXM.png
json_schemas:
- name: HotelByNameRequest
  property_count: 9
  slug: flightpowers-com-hotel-by-name-request
- name: HotelSearchRequest
  property_count: 10
  slug: flightpowers-com-hotel-search-request
- name: OnewayFlight
  property_count: 16
  slug: flightpowers-com-oneway-flight
- name: OnewayRequest
  property_count: 19
  slug: flightpowers-com-oneway-request
- name: RoundtripItinerary
  property_count: 22
  slug: flightpowers-com-roundtrip-itinerary
- name: RoundtripRequest
  property_count: 28
  slug: flightpowers-com-roundtrip-request
jsonld:
- class_count: 17
  name: Flightpowers Com Context
  property_count: 101
  slug: flightpowers-com-context
layout: provider
modified: '2026-10-30'
name: flightpowers-com
nav: Providers
network: true
overview: 'flightpowers-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Flights API, Hotels API, and 1 more. Tagged areas include Company, Travel, Data, Flights, and Hotels.


  The flightpowers-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  flightpowers-com''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 27 more developer resources.'
plans:
- name: flightpowers-com Plans Pricing
  plan_count: 15
  slug: flightpowers-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: flightpowers-com API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: flightpowers-com-rules
score:
  band: strong
  composite: 55.2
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
    base: 55.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.23
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 65.1
    developer_ergonomics: 55.1
    discoverability: 66.7
    operational_transparency: 33.3
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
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
screenshot: https://apis.io/screenshots/flightpowers-com/flightpowers-com-2026-11-03T132146.png
security:
- kind: authentication
  name: flightpowers-com Authentication
  slug: flightpowers-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: flightpowers-com Domain Security
  slug: flightpowers-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: verify-key
  slug: flightpowers-com-verify-key
  url: https://artifacts.apis.io/flightpowers-com/skills/flightpowers-com-verify-key.md
slug: flightpowers-com
tags:
- Company
- Travel
- Data
- Flights
- Hotels
website: https://flightpowers.com/
---
