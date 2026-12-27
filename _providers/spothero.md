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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SpotHero Agentic Access
  operation_count: 8
  slug: spothero-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- description: SpotNow is SpotHero's server and API built in Kotlin for real-time parking availability and instant booking functionality, exposed via the HeroLab platform.
  name: SpotHero SpotNow API
  slug: spotnow-api
- baseURL: https://api.spothero.com/v2
  baseurl_source: declared
  description: Check real-time parking availability
  name: SpotHero Availability API
  phrasing_intents:
  - id: get-facility-availability
    intent: Check real-time parking availability
    question: How many spots are still available at a facility for my time window?
  phrasing_ops: 1
  slug: spothero-availability-api
- baseURL: https://api.spothero.com/v2
  baseurl_source: declared
  description: Retrieve facility details, amenities, pricing, and directions
  name: SpotHero Facilities API
  phrasing_intents:
  - id: get-facility
    intent: Get a parking facility's details
    question: What are the operating hours and pricing of a specific parking facility?
  phrasing_ops: 1
  slug: spothero-facilities-api
- baseURL: https://api.spothero.com/v2
  baseurl_source: declared
  description: Retrieve pricing and rate information
  name: SpotHero Rates API
  phrasing_intents:
  - id: get-facility-rates
    intent: Get hourly, daily and monthly rates for a facility
    question: What hourly and daily rates does a parking facility charge?
  phrasing_ops: 1
  slug: spothero-rates-api
- baseURL: https://api.spothero.com/v2
  baseurl_source: declared
  description: Create, manage, and cancel parking reservations
  name: SpotHero Reservations API
  phrasing_intents:
  - id: list-reservations
    intent: List my partner parking reservations
    question: Which parking reservations have I made as a partner?
  - id: create-reservation
    intent: Reserve a parking spot at a facility
    question: How do I book a parking spot at a facility for a driver and vehicle?
  - id: get-reservation
    intent: Get a parking reservation
    question: What are the details of one of my reservations?
  - id: cancel-reservation
    intent: Cancel a parking reservation
    question: How do I cancel a parking reservation I made?
  phrasing_ops: 4
  slug: spothero-reservations-api
- baseURL: https://api.spothero.com/v2
  baseurl_source: declared
  description: Search for available parking locations and facilities
  name: SpotHero Search API
  phrasing_intents:
  - id: search-parking
    intent: Search parking near a location
    question: Where is parking available near a given address or coordinates?
  phrasing_ops: 1
  slug: spothero-search-api
artifact_total: 39
collections:
- collection_type: postman
  name: SpotHero Parking Availability API
  slug: postman-spothero-availability-api
- collection_type: postman
  name: SpotHero Parking Availability Facilities API
  slug: postman-spothero-facilities-api
- collection_type: postman
  name: SpotHero Parking Availability Rates API
  slug: postman-spothero-rates-api
- collection_type: postman
  name: SpotHero Parking Availability Reservations API
  slug: postman-spothero-reservations-api
- collection_type: postman
  name: SpotHero Parking Availability Search API
  slug: postman-spothero-search-api
- collection_type: open
  name: SpotHero Parking Availability API
  slug: open-spothero-availability-api
- collection_type: open
  name: SpotHero Parking Availability Facilities API
  slug: open-spothero-facilities-api
- collection_type: open
  name: SpotHero Parking API
  slug: open-spothero-parking
- collection_type: open
  name: SpotHero Parking Availability Rates API
  slug: open-spothero-rates-api
- collection_type: open
  name: SpotHero Parking Availability Reservations API
  slug: open-spothero-reservations-api
- collection_type: open
  name: SpotHero Parking Availability Search API
  slug: open-spothero-search-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spothero.com/terms-of-use
- group: design
  href: https://artifacts.apis.io/spothero/rules/spothero-rules.yml
  title: ''
  type: Spectral
  url: rules/spothero-rules.yml
- group: design
  href: https://artifacts.apis.io/spothero/rules/spothero-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/spothero-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/spothero/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spothero/data-model/spothero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spothero-data-model.yml
- group: design
  href: https://artifacts.apis.io/spothero/errors/spothero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spothero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spothero/conformance/spothero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spothero-conformance.yml
- group: other
  href: https://artifacts.apis.io/spothero/overlays/spothero-availability-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spothero-availability-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/spothero/mcp/spothero-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spothero-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spothero/well-known/spothero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spothero-well-known.yml
- group: other
  href: https://artifacts.apis.io/spothero/hosts/spothero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spothero-hosts.yml
- group: build
  href: https://artifacts.apis.io/spothero/integrations/spothero-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/spothero-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spothero/vendors/spothero-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spothero-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://spothero.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://api.spothero.com/v2/docs/api/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spothero
- group: commercial
  href: https://artifacts.apis.io/spothero/plans/spothero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spothero-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spothero/rate-limits/spothero-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spothero-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spothero/finops/spothero-finops.yml
  title: ''
  type: FinOps
  url: finops/spothero-finops.yml
- group: other
  title: Uber
  type: ParentCompany
  url: https://apis.io/providers/uber/
- group: other
  href: https://artifacts.apis.io/spothero/capabilities/spothero-capability-edges.yml
  title: SpotHero Business Capability Map
  type: CapabilityMap
  url: capabilities/spothero-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spothero/overview
- group: agent
  href: https://artifacts.apis.io/spothero/agentic-access/spothero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spothero-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spothero/security/spothero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spothero-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spothero/authentication/spothero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spothero-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spothero
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.spothero.com/v2/docs
- group: company
  title: ''
  type: Website
  url: https://spothero.com
- group: operate
  title: ''
  type: Contact
  url: mailto:partner.support@spothero.com
- group: docs
  href: https://artifacts.apis.io/spothero/json-schema/spothero-reservation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/spothero-reservation-schema.json
- group: docs
  href: https://artifacts.apis.io/spothero/json-schema/spothero-facility-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/spothero-facility-schema.json
- group: design
  href: https://artifacts.apis.io/spothero/json-structure/spothero-reservation-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/spothero-reservation-structure.json
- group: design
  href: https://artifacts.apis.io/spothero/json-structure/spothero-facility-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/spothero-facility-structure.json
- group: design
  href: https://artifacts.apis.io/spothero/json-ld/spothero-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spothero-context.jsonld
- group: design
  href: https://artifacts.apis.io/spothero/rules/spothero-rules.yml
  title: ''
  type: SpectralRules
  url: rules/spothero-rules.yml
- group: design
  href: https://artifacts.apis.io/spothero/vocabulary/spothero-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spothero-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.spothero.com/feed/
coverage:
  checked: '2026-12-12'
  detail: Provider docs are HTML pages without a downloadable OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://api.spothero.com/v2/docs/api/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-02-06'
description: SpotHero is the leading digital parking marketplace in North America, offering a flexible parking API and developer toolkit that connects vehicles, drivers, and mobility apps with the largest network of off-street parking facilities. The platform enables navigation apps, rideshare services, connected cars, and enterprise fleets to seamlessly book and manage parking reservations. SpotHero was acquired by Uber in 2026 to power parking reservation experiences within the Uber app.
examples:
- key_count: 3
  name: SpotHero Create Reservation Example
  slug: spothero-create-reservation-example
- key_count: 3
  name: SpotHero Search Parking Example
  slug: spothero-search-parking-example
finops:
- has_sources: false
  method: generated
  name: SpotHero Finops
  primary_unit: request
  service_category: API
  slug: spothero-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spothero.png
json_schemas:
- name: Availability
  property_count: 5
  slug: spothero-availability
- name: SpotHero Facility
  property_count: 15
  slug: spothero-facility
- name: RateList
  property_count: 2
  slug: spothero-rate-list
- name: ReservationList
  property_count: 4
  slug: spothero-reservation-list
- name: ReservationRequest
  property_count: 7
  slug: spothero-reservation-request
- name: SpotHero Reservation
  property_count: 15
  slug: spothero-reservation
- name: SearchResults
  property_count: 4
  slug: spothero-search-results
json_structures:
- name: SpotHero Facility Structure
  property_count: 0
  slug: spothero-facility-structure
- name: SpotHero Reservation Structure
  property_count: 0
  slug: spothero-reservation-structure
jsonld:
- class_count: 38
  name: Spothero Context
  property_count: 0
  slug: spothero-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.spothero.com over HTTP; 7 tools listed.
  name: SpotHero MCP Server
  slug: spothero
modified: '2026-05-19'
name: SpotHero
nav: Providers
network: true
overview: 'SpotHero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Availability API, Facilities API, Rates API, and 3 more. Tagged areas include Parking, Mobility, Transportation, Navigation, and Reservations.


  The SpotHero catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SpotHero''s developer surface includes getting-started guide, authentication, engineering blog, and 34 more developer resources.'
plans:
- name: SpotHero Plans Pricing
  plan_count: 3
  slug: spothero-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: SpotHero Rate Limits
  slug: spothero-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SpotHero — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spothero-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: SpotHero API Rules
  rule_count: 14
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 7
  slug: spothero-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.22
  coverage:
    artifact_dirs: 35
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 71.1
    developer_ergonomics: 26.2
    discoverability: 70.0
    operational_transparency: 11.9
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spothero/spothero-2026-06-20T194352.png
security:
- kind: authentication
  name: SpotHero Authentication
  slug: spothero-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SpotHero Domain Security
  slug: spothero-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: spothero-create-reservation
  slug: spothero-create-reservation
  url: https://artifacts.apis.io/spothero/skills/spothero-create-reservation.md
slug: spothero
tags:
- Parking
- Mobility
- Transportation
- Navigation
- Reservations
website: https://spothero.com
---
