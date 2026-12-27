---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 2
  name: LetsFG Agentic Access
  operation_count: 36
  slug: letsfg-co-agentic-access
  summary_line: 36 operations · 26 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://letsfg.co/developers/api/v1
  baseurl_source: declared
  description: Public developer onboarding and account operations. Register first, connect a Revolut card via /agents/connect-payment, then search and book. Top up (/agents/top-up) only to buy searches past the free
  name: LetsFG Agents API
  slug: letsfg-co-agents-api
- baseURL: https://letsfg.co/developers/api/v1
  baseurl_source: declared
  description: 'Public developer flight search and booking. Requests require an API key. Search is look-to-book priced: 200 searches are free after every flight booking, then sold in blocks of 500 for $5.00 ($0.01/se'
  name: LetsFG Flights API
  slug: letsfg-co-flights-api
- baseURL: https://letsfg.co/developers/api/v1
  baseurl_source: declared
  description: Real, bookable hotel inventory at every rate type, refundable and non-refundable. Every hotel endpoint needs a connected Revolut payment method (402 without one) and accepts a Developer API key or a P
  name: LetsFG Hotels API
  slug: letsfg-co-hotels-api
- baseURL: https://letsfg.co/developers/api/v1
  baseurl_source: declared
  description: Sandbox endpoints — same schema as production, realistic fake data, zero credits charged. Use for integration testing. Add `sandbox/` between `v1/` and the endpoint name.
  name: LetsFG Sandbox API
  slug: letsfg-co-sandbox-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/letsfg-co/capabilities/letsfg-co-capability-edges.yml
  title: LetsFG Business Capability Map
  type: CapabilityMap
  url: capabilities/letsfg-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/letsfg-co/agentic-access/letsfg-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/letsfg-co-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/letsfg-co/plans/letsfg-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/letsfg-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/letsfg-co/rules/letsfg-co-rules.yml
  title: ''
  type: Spectral
  url: rules/letsfg-co-rules.yml
- group: design
  href: https://artifacts.apis.io/letsfg-co/json-ld/letsfg-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/letsfg-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/letsfg-co/vocabulary/letsfg-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/letsfg-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/letsfg-co/data-model/letsfg-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/letsfg-co-data-model.yml
- group: build
  href: https://artifacts.apis.io/letsfg-co/cli/letsfg-co-cli.yml
  title: ''
  type: CLI
  url: cli/letsfg-co-cli.yml
- group: design
  href: https://artifacts.apis.io/letsfg-co/conventions/letsfg-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/letsfg-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/letsfg-co/conventions/letsfg-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/letsfg-co-conventions.yml
- group: start
  href: https://artifacts.apis.io/letsfg-co/sandbox/letsfg-co-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/letsfg-co-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/letsfg-co/authentication/letsfg-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/letsfg-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/letsfg-co/errors/letsfg-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/letsfg-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/letsfg-co/conformance/letsfg-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/letsfg-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/letsfg-co/llms/letsfg-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/letsfg-co-llms.txt
- group: other
  href: https://artifacts.apis.io/letsfg-co/a2a/letsfg-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/letsfg-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/letsfg-co/well-known/letsfg-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/letsfg-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/letsfg-co/hosts/letsfg-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/letsfg-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/letsfg-co/vendors/letsfg-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/letsfg-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://letsfg.co/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://letsfg.co/en/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://letsfg.co/en/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://letsfg.co/developers/api/docs#/agents/post_agents_setup_payment
- group: docs
  title: ''
  type: Documentation
  url: https://docs.letsfg.co/
- group: docs
  title: ''
  type: APIReference
  url: https://letsfg.co/developers/api/docs
- group: auth
  href: https://artifacts.apis.io/letsfg-co/security/letsfg-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/letsfg-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://letsfg.co/
created: '2026-11-15'
description: LetsFG provides an AI‑agent native travel booking platform that compares airlines, hotels and booking sites—including Google Flights and Skyscanner—to present clear pricing with no hidden fees. Users can search, plan and book trips through a conversational interface, leveraging AI to find the best options and streamline the reservation process.
json_schemas:
- name: AgentProfileResponse
  property_count: 9
  slug: letsfg-co-agent-profile-response
- name: BookingStatus
  property_count: 19
  slug: letsfg-co-booking-status
- name: DiscoverRequest
  property_count: 12
  slug: letsfg-co-discover-request
- name: FlightSearchRequest
  property_count: 23
  slug: letsfg-co-flight-search-request
- name: HotelBookRequest
  property_count: 26
  slug: letsfg-co-hotel-book-request
- name: HotelSearchResponse
  property_count: 9
  slug: letsfg-co-hotel-search-response
jsonld:
- class_count: 34
  name: Letsfg Co Context
  property_count: 185
  slug: letsfg-co-context
layout: provider
modified: '2026-11-15'
name: LetsFG
nav: Providers
network: true
overview: 'LetsFG publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agents API, Flights API, Hotels API, and 1 more. Tagged areas include Travel, Artificial Intelligence, Booking, Flights, and Hotels.


  The LetsFG catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LetsFG''s developer surface includes CLI, sandbox, authentication, getting-started guide, documentation, API reference, and 21 more developer resources.'
plans:
- name: LetsFG Plans Pricing
  plan_count: 2
  slug: letsfg-co-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: LetsFG API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 6
  slug: letsfg-co-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.58
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 70.3
    developer_ergonomics: 65.1
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/letsfg-co/letsfg-co-2026-12-08T224518.png
security:
- kind: authentication
  name: LetsFG Authentication
  slug: letsfg-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LetsFG Domain Security
  slug: letsfg-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: letsfg-co
tags:
- Travel
- Artificial Intelligence
- Booking
- Flights
- Hotels
website: https://letsfg.co/
---
