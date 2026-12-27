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
    event_surface_described: verified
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
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Bookit N Go Agentic Access
  operation_count: 37
  slug: bookit-n-go-agentic-access
  summary_line: 37 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://developers.bookitngo.com
  baseurl_source: declared
  description: Supplier-neutral, consent-bound agent actions and receipts
  name: Bookit N Go Agent API
  slug: bookit-n-go-agent-api
- baseURL: https://developers.bookitngo.com
  baseurl_source: declared
  description: Sandbox flight search, validation, fare, and booking operations
  name: Bookit N Go Flights API
  slug: bookit-n-go-flights-api
- baseURL: https://developers.bookitngo.com
  baseurl_source: declared
  description: Sandbox hotel search, validation, and booking operations
  name: Bookit N Go Hotels API
  slug: bookit-n-go-hotels-api
- baseURL: https://developers.bookitngo.com
  baseurl_source: declared
  description: App-scoped traveler profiles, preferences, constraints, and consent
  name: Bookit N Go Travelers API
  slug: bookit-n-go-travelers-api
- baseURL: https://developers.bookitngo.com
  baseurl_source: declared
  description: Sandbox trip grouping and hotel servicing workflows
  name: Bookit N Go Trips API
  slug: bookit-n-go-trips-api
- baseURL: https://developers.bookitngo.com
  baseurl_source: declared
  description: App-scoped webhook endpoint configuration and delivery history
  name: Bookit N Go Webhooks API
  slug: bookit-n-go-webhooks-api
artifact_total: 34
asyncapis:
- description: ''
  name: Bookit N Go Webhooks
  slug: bookit-n-go-webhooks
common:
- group: other
  href: https://artifacts.apis.io/bookit-n-go/capabilities/bookit-n-go-capability-edges.yml
  title: Bookit N Go Business Capability Map
  type: CapabilityMap
  url: capabilities/bookit-n-go-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bookit-n-go/agentic-access/bookit-n-go-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bookit-n-go-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bookit-n-go/rules/bookit-n-go-rules.yml
  title: ''
  type: Spectral
  url: rules/bookit-n-go-rules.yml
- group: design
  href: https://artifacts.apis.io/bookit-n-go/json-ld/bookit-n-go-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bookit-n-go-context.jsonld
- group: design
  href: https://artifacts.apis.io/bookit-n-go/vocabulary/bookit-n-go-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bookit-n-go-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bookit-n-go/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bookit-n-go/asyncapi/bookit-n-go-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bookit-n-go-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bookit-n-go/data-model/bookit-n-go-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bookit-n-go-data-model.yml
- group: design
  href: https://artifacts.apis.io/bookit-n-go/conventions/bookit-n-go-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bookit-n-go-conventions.yml
- group: design
  href: https://artifacts.apis.io/bookit-n-go/conventions/bookit-n-go-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bookit-n-go-conventions.yml
- group: design
  href: https://artifacts.apis.io/bookit-n-go/errors/bookit-n-go-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bookit-n-go-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bookit-n-go/conformance/bookit-n-go-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bookit-n-go-conformance.yml
- group: other
  href: https://artifacts.apis.io/bookit-n-go/overlays/bookit-n-go-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bookit-n-go-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bookit-n-go/llms/bookit-n-go-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bookit-n-go-llms.txt
- group: other
  href: https://artifacts.apis.io/bookit-n-go/hosts/bookit-n-go-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bookit-n-go-hosts.yml
- group: other
  href: https://artifacts.apis.io/bookit-n-go/vendors/bookit-n-go-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bookit-n-go-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bookitngo.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/bookit-n-go/authentication/bookit-n-go-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bookit-n-go-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bookit-n-go/security/bookit-n-go-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bookit-n-go-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bookitngo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bookitngo.com/about
- group: start
  title: ''
  type: DeveloperPortal
  url: https://start.bookitngo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bookitngo.com/blog
created: '2026-10-02'
description: Bookit N Go is an AI‑powered travel technology SaaS platform that provides white‑labeled solutions for OTAs, corporate travel managers, TMCs, distributors and startups. Their suite includes the Zoe AI engine for conversational booking, the Nevo corporate travel platform, Trava consumer portal, and Nexel B2B partner platform, enabling rapid launch of branded travel services with full data control and AI‑driven personalization.
image: https://framerusercontent.com/assets/Y4bHVpvh3wTsSQ15KjZon2JhwE8.png
json_schemas:
- name: ActionReceiptResponse
  property_count: 1
  slug: bookit-n-go-action-receipt-response
- name: ActionResponse
  property_count: 1
  slug: bookit-n-go-action-response
- name: AgentActionInput
  property_count: 0
  slug: bookit-n-go-agent-action-input
- name: AgentActionResponse
  property_count: 1
  slug: bookit-n-go-agent-action-response
- name: AgentExecuteInput
  property_count: 1
  slug: bookit-n-go-agent-execute-input
- name: CancellationInput
  property_count: 3
  slug: bookit-n-go-cancellation-input
- name: CancellationPreviewResponse
  property_count: 1
  slug: bookit-n-go-cancellation-preview-response
- name: FlightBookingInput
  property_count: 4
  slug: bookit-n-go-flight-booking-input
- name: FlightSearch
  property_count: 10
  slug: bookit-n-go-flight-search
- name: HotelBookingInput
  property_count: 5
  slug: bookit-n-go-hotel-booking-input
- name: HotelSearch
  property_count: 9
  slug: bookit-n-go-hotel-search
- name: PreferenceInput
  property_count: 9
  slug: bookit-n-go-preference-input
- name: RecommendationReceiptResponse
  property_count: 1
  slug: bookit-n-go-recommendation-receipt-response
- name: RecommendationResponse
  property_count: 1
  slug: bookit-n-go-recommendation-response
- name: TripInput
  property_count: 1
  slug: bookit-n-go-trip-input
- name: TripItemInput
  property_count: 2
  slug: bookit-n-go-trip-item-input
- name: TripListResponse
  property_count: 1
  slug: bookit-n-go-trip-list-response
- name: WebhookInput
  property_count: 2
  slug: bookit-n-go-webhook-input
jsonld:
- class_count: 59
  name: Bookit N Go Context
  property_count: 105
  slug: bookit-n-go-context
layout: provider
modified: '2026-10-02'
name: Bookit N Go
nav: Providers
network: true
overview: 'Bookit N Go publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agent API, Flights API, Hotels API, and 3 more. Tagged areas include Travel, Software-as-a-Service, Artificial Intelligence, White Label, and B2B.


  The Bookit N Go catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bookit N Go''s developer surface includes API reference, authentication, documentation, engineering blog, and 19 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Bookit N Go API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: bookit-n-go-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.68
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bookit-n-go/bookit-n-go-2026-11-03T122219.png
security:
- kind: authentication
  name: Bookit N Go Authentication
  slug: bookit-n-go-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bookit N Go Domain Security
  slug: bookit-n-go-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: bookit-n-go-book-trip
  slug: bookit-n-go-book-trip
  url: https://artifacts.apis.io/bookit-n-go/skills/bookit-n-go-book-trip.md
- name: bookit-n-go-create-traveler-profile
  slug: bookit-n-go-create-traveler-profile
  url: https://artifacts.apis.io/bookit-n-go/skills/bookit-n-go-create-traveler-profile.md
- name: bookit-n-go-flights-booking
  slug: bookit-n-go-flights-booking
  url: https://artifacts.apis.io/bookit-n-go/skills/bookit-n-go-flights-booking.md
- name: bookit-n-go-hotel-booking
  slug: bookit-n-go-hotel-booking
  url: https://artifacts.apis.io/bookit-n-go/skills/bookit-n-go-hotel-booking.md
slug: bookit-n-go
tags:
- Travel
- Software-as-a-Service
- Artificial Intelligence
- White Label
- B2B
website: https://www.bookitngo.com/
---
