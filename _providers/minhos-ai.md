---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: minhOS Agentic Access
  operation_count: 7
  slug: minhos-ai-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://minhos.ai/api/v1
  baseurl_source: declared
  description: Holds. A hold freezes a price and gives a checkout link; it does not lock seats.
  name: minhOS Bookings API
  slug: minhos-ai-bookings-api
- baseURL: https://minhos.ai/api/v1
  baseurl_source: declared
  description: The client the request is scoped to, or any client on the network host.
  name: minhOS Brands API
  slug: minhos-ai-brands-api
- baseURL: https://minhos.ai/api/v1
  baseurl_source: declared
  description: The exact price for a number of guests on one departure. Calculates only; writes nothing.
  name: minhOS Quotes API
  slug: minhos-ai-quotes-api
- baseURL: https://minhos.ai/api/v1
  baseurl_source: declared
  description: Published trips and their dates. Search is a filter on the trip list; availability is the departures of one trip.
  name: minhOS Trips API
  slug: minhos-ai-trips-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/minhos-ai/agentic-access/minhos-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/minhos-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/minhos-ai/rules/minhos-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/minhos-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/minhos-ai/json-ld/minhos-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/minhos-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/minhos-ai/vocabulary/minhos-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/minhos-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/minhos-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/minhos-ai/data-model/minhos-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/minhos-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/minhos-ai/conventions/minhos-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/minhos-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/minhos-ai/conventions/minhos-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/minhos-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/minhos-ai/errors/minhos-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/minhos-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/minhos-ai/conformance/minhos-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minhos-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/minhos-ai/llms/minhos-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minhos-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/minhos-ai/a2a/minhos-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/minhos-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/minhos-ai/mcp/minhos-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/minhos-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/minhos-ai/well-known/minhos-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minhos-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/minhos-ai/hosts/minhos-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minhos-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/minhos-ai/vendors/minhos-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/minhos-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://minhos.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://minhos.ai/status
- group: auth
  title: ''
  type: Security
  url: https://minhos.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://minhos.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://minhos.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://minhos.ai/auth/login
- group: docs
  title: ''
  type: APIReference
  url: https://minhos.ai/developers
- group: auth
  href: https://artifacts.apis.io/minhos-ai/authentication/minhos-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minhos-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/minhos-ai/security/minhos-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minhos-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minhos.ai
- group: docs
  title: ''
  type: Documentation
  url: https://minhos.ai/developers/api
created: '2026-12-10'
description: minhOS provides AI‑ready travel experiences, enabling travelers and their AI assistants to discover, book, and manage trips directly on a business’s own site. By integrating AI‑driven recommendations, dynamic pricing, and seamless checkout, minhOS helps travel providers increase direct bookings, reduce reliance on third‑party platforms, and deliver personalized journeys. The platform offers APIs for listings, reservations, payments, and analytics, supporting modern web and mobile applications.
image: https://minhos.ai/og/home.png?v=2
json_schemas:
- name: Brand
  property_count: 12
  slug: minhos-ai-brand
- name: Departure
  property_count: 11
  slug: minhos-ai-departure
- name: Hold
  property_count: 12
  slug: minhos-ai-hold
- name: HoldStatus
  property_count: 13
  slug: minhos-ai-hold-status
- name: Trip
  property_count: 25
  slug: minhos-ai-trip
- name: TripSummary
  property_count: 13
  slug: minhos-ai-trip-summary
jsonld:
- class_count: 21
  name: Minhos Ai Context
  property_count: 76
  slug: minhos-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at minhos.ai.
  name: minhOS MCP Server
  slug: minhos-ai-mcp-yml
modified: '2026-12-10'
name: minhOS
nav: Providers
network: true
overview: 'minhOS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bookings API, Brands API, Quotes API, and 1 more. Tagged areas include Company, Artificial Intelligence, Travel, and Booking.


  The minhOS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  minhOS''s developer surface includes pricing, API reference, authentication, documentation, and 23 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: minhOS API Rules
  rule_count: 71
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 2
  slug: minhos-ai-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.69
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 29.7
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: minhOS Authentication
  slug: minhos-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: minhOS Domain Security
  slug: minhos-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: minhos-ai-booking-hold
  slug: minhos-ai-booking-hold
  url: https://artifacts.apis.io/minhos-ai/skills/minhos-ai-booking-hold.md
slug: minhos-ai
tags:
- Company
- Artificial Intelligence
- Travel
- Booking
website: https://minhos.ai
---
