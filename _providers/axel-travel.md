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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Axel Travel Agentic Access
  operation_count: 8
  slug: axel-travel-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.helloaxel.com/v1
  baseurl_source: declared
  description: The account API from Axel Travel, for account.
  name: Axel Travel Account API
  slug: axel-travel-account-api
- baseURL: https://api.helloaxel.com/v1
  baseurl_source: declared
  description: The flights API from Axel Travel, for flights.
  name: Axel Travel Flights API
  slug: axel-travel-flights-api
- baseURL: https://api.helloaxel.com/v1
  baseurl_source: declared
  description: The hotels API from Axel Travel, for hotels.
  name: Axel Travel Hotels API
  slug: axel-travel-hotels-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/axel-travel/capabilities/axel-travel-capability-edges.yml
  title: Axel Travel Business Capability Map
  type: CapabilityMap
  url: capabilities/axel-travel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/axel-travel/agentic-access/axel-travel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/axel-travel-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/axel-travel/plans/axel-travel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/axel-travel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/axel-travel/rules/axel-travel-rules.yml
  title: ''
  type: Spectral
  url: rules/axel-travel-rules.yml
- group: design
  href: https://artifacts.apis.io/axel-travel/json-ld/axel-travel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/axel-travel-context.jsonld
- group: design
  href: https://artifacts.apis.io/axel-travel/vocabulary/axel-travel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/axel-travel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/axel-travel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/axel-travel/data-model/axel-travel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/axel-travel-data-model.yml
- group: design
  href: https://artifacts.apis.io/axel-travel/errors/axel-travel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/axel-travel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/axel-travel/conformance/axel-travel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axel-travel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/axel-travel/llms/axel-travel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axel-travel-llms.txt
- group: auth
  href: https://artifacts.apis.io/axel-travel/well-known/axel-travel-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/axel-travel-help-security.txt
- group: agent
  href: https://artifacts.apis.io/axel-travel/well-known/axel-travel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axel-travel-well-known.yml
- group: other
  href: https://artifacts.apis.io/axel-travel/hosts/axel-travel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axel-travel-hosts.yml
- group: other
  href: https://artifacts.apis.io/axel-travel/vendors/axel-travel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axel-travel-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helloaxel.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.helloaxel.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helloaxel.com/privacy
- group: start
  title: ''
  type: Login
  url: https://helloaxel.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://helloaxel.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.helloaxel.com/en/collections/12931213-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.helloaxel.com/
- group: docs
  title: ''
  type: APIReference
  url: https://helloaxel.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/axel-travel/authentication/axel-travel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/axel-travel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/axel-travel/security/axel-travel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axel-travel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helloaxel.com/
created: '2026-12-10'
description: Axel is an AI‑powered travel assistant that helps users find and book flights, hotels, and complete trips at the best possible prices. The platform offers a web interface where travelers can search live flight prices, compare hotel rates, receive price‑drop alerts, and manage itineraries without needing an API key or sign‑in. Axel’s AI can browse the web for up‑to‑date travel data, provide personalized recommendations, and automatically rebook or refund when airlines change schedules, aiming to simplify the travel planning experience for both consumers and businesses.
image: https://helloaxel.com/assets/misc/opengraph-thumbnail.webp
json_schemas:
- name: AgentFlightQuoteRequest
  property_count: 9
  slug: axel-travel-agent-flight-quote-request
- name: AgentHotelClaimResponse
  property_count: 4
  slug: axel-travel-agent-hotel-claim-response
- name: AgentMeResponse
  property_count: 5
  slug: axel-travel-agent-me-response
- name: AgentOfferResponse
  property_count: 17
  slug: axel-travel-agent-offer-response
- name: AgentTripSummary
  property_count: 9
  slug: axel-travel-agent-trip-summary
- name: SavedFaresResponse
  property_count: 11
  slug: axel-travel-saved-fares-response
jsonld:
- class_count: 25
  name: Axel Travel Context
  property_count: 121
  slug: axel-travel-context
layout: provider
modified: '2026-12-10'
name: Axel Travel
nav: Providers
network: true
overview: 'Axel Travel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Flights API, and Hotels API. Tagged areas include Travel, Artificial Intelligence, Booking, Flights, and Hotels.


  The Axel Travel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Axel Travel''s developer surface includes support, engineering blog, getting-started guide, documentation, API reference, authentication, and 20 more developer resources.'
plans:
- name: Axel Travel Plans Pricing
  plan_count: 1
  slug: axel-travel-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Axel Travel API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: axel-travel-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Axel Travel Authentication
  slug: axel-travel-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Axel Travel Domain Security
  slug: axel-travel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: axel-travel-flights-booking
  slug: axel-travel-flights-booking
  url: https://artifacts.apis.io/axel-travel/skills/axel-travel-flights-booking.md
slug: axel-travel
tags:
- Travel
- Artificial Intelligence
- Booking
- Flights
- Hotels
website: https://helloaxel.com/
---
