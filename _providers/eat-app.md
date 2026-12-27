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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Eat App Agentic Access
  operation_count: 15
  slug: eat-app-agentic-access
  summary_line: 15 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.eatapp.co/partners/v2
  baseurl_source: declared
  description: Concierge bookable time-slot lookups over a date range.
  name: Eat App Concierge - Availability API
  slug: eat-app-concierge-availability-api
- baseURL: https://api.eatapp.co/partners/v2
  baseurl_source: declared
  description: Concierge guest search and profile retrieval.
  name: Eat App Concierge - Guests API
  slug: eat-app-concierge-guests-api
- baseURL: https://api.eatapp.co/partners/v2
  baseurl_source: declared
  description: Concierge bootstrap data - resources, groups, restaurants.
  name: Eat App Concierge - Reference API
  slug: eat-app-concierge-reference-api
- baseURL: https://api.eatapp.co/partners/v2
  baseurl_source: declared
  description: Concierge reservation create, list, get, and update/cancel.
  name: Eat App Concierge - Reservations API
  slug: eat-app-concierge-reservations-api
- baseURL: https://api.eatapp.co/partners/v2
  baseurl_source: declared
  description: Partner API real-time availability lookups.
  name: Eat App Partner - Availability API
  slug: eat-app-partner-availability-api
- baseURL: https://api.eatapp.co/partners/v2
  baseurl_source: declared
  description: Partner API reservation creation.
  name: Eat App Partner - Reservations API
  slug: eat-app-partner-reservations-api
- baseURL: https://api.eatapp.co/partners/v2
  baseurl_source: declared
  description: Honestly-modeled table and floor-plan operations. Not documented in the public Partner or Concierge references; confirm before use.
  name: Eat App Tables and Floor Plans (Modeled) API
  slug: eat-app-tables-and-floor-plans-modeled-api
artifact_total: 32
collections:
- collection_type: open
  name: Eat App Platform Concierge - Availability API
  slug: open-eat-app-concierge-availability-api
- collection_type: open
  name: Eat App Platform Concierge - Availability Concierge - Guests API
  slug: open-eat-app-concierge-guests-api
- collection_type: open
  name: Eat App Platform Concierge - Availability Concierge - Reference API
  slug: open-eat-app-concierge-reference-api
- collection_type: open
  name: Eat App Platform Concierge - Availability Concierge - Reservations API
  slug: open-eat-app-concierge-reservations-api
- collection_type: open
  name: Eat App Platform Concierge - Availability Partner - Availability API
  slug: open-eat-app-partner-availability-api
- collection_type: open
  name: Eat App Platform Concierge - Availability Partner - Reservations API
  slug: open-eat-app-partner-reservations-api
- collection_type: open
  name: Eat App Platform Concierge - Availability Tables and Floor Plans (Modeled) API
  slug: open-eat-app-tables-and-floor-plans-modeled-api
common:
- group: agent
  href: https://artifacts.apis.io/eat-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eat-app/rules/eat-app-rules.yml
  title: ''
  type: Spectral
  url: rules/eat-app-rules.yml
- group: design
  href: https://artifacts.apis.io/eat-app/json-ld/eat-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eat-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/eat-app/vocabulary/eat-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eat-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eat-app/data-model/eat-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eat-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/eat-app/conventions/eat-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eat-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/eat-app/conventions/eat-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eat-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/eat-app/errors/eat-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eat-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eat-app/conformance/eat-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eat-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eat-app/well-known/eat-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eat-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/eat-app/hosts/eat-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eat-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/eat-app/integrations/eat-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/eat-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eat-app/vendors/eat-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eat-app-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.eatapp.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://restaurant.eatapp.co/terms
- group: commercial
  href: https://restaurant.eatapp.co/privacy
  title: ''
  type: PrivacyPolicy
  url: https://restaurant.eatapp.co/privacy?utm_source=Homepage&utm_medium=footer&utm_campaign=eatapp.co&utm_content=Privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://restaurant.eatapp.co/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://restaurant.eatapp.co/knowledge/getting-started
- group: company
  title: ''
  type: BlogRSS
  url: https://restaurant.eatapp.co/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/eat-app/capabilities/eat-app-capability-edges.yml
  title: Eat App Business Capability Map
  type: CapabilityMap
  url: capabilities/eat-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eat-app/agentic-access/eat-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eat-app-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eat-app/security/eat-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eat-app-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eat-app/authentication/eat-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eat-app-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eat-app
- group: company
  title: ''
  type: Website
  url: https://eatapp.co
- group: docs
  title: ''
  type: Documentation
  url: https://restaurant.eatapp.co/knowledge/documentation
- group: start
  title: ''
  type: SignUp
  url: https://eatapp.co/integrations
- group: commercial
  href: https://artifacts.apis.io/eat-app/plans/eat-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eat-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eat-app/rate-limits/eat-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eat-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eat-app/finops/eat-app-finops.yml
  title: ''
  type: FinOps
  url: finops/eat-app-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://restaurant.eatapp.co/blog
created: '2026-07-05'
description: Eat App is a restaurant reservation and table management platform used by restaurants and restaurant groups to take bookings, manage floor plans and tables, build guest CRM profiles, and run front-of-house operations. Its developer surface is a partner/key-gated REST platform - a Partner API for booking channels to read availability and post reservations, and a Concierge API for restaurants, vendors, and groups to sync reservations, guests, availability, restaurants, and groups. Both use JSON:API-style responses, Bearer-token authentication, and an api.eat-sandbox.co sandbox mirroring api.eatapp.co production. Eat App also exposes a Restaurant MCP server for connecting AI assistants. API access is granted on request rather than fully self-serve.
finops:
- has_sources: true
  method: generated
  name: Eat App Finops
  primary_unit: ''
  service_category: Business Applications
  slug: eat-app-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eat-app.png
json_schemas:
- name: AvailabilityRangeInput
  property_count: 3
  slug: eat-app-availability-range-input
- name: AvailabilityResponse
  property_count: 1
  slug: eat-app-availability-response
- name: ConciergeReservationInput
  property_count: 7
  slug: eat-app-concierge-reservation-input
- name: GenericResponse
  property_count: 1
  slug: eat-app-generic-response
- name: GuestListResponse
  property_count: 1
  slug: eat-app-guest-list-response
- name: GuestResponse
  property_count: 1
  slug: eat-app-guest-response
- name: PartnerReservationInput
  property_count: 6
  slug: eat-app-partner-reservation-input
- name: ReservationListResponse
  property_count: 1
  slug: eat-app-reservation-list-response
- name: ReservationResponse
  property_count: 1
  slug: eat-app-reservation-response
jsonld:
- class_count: 12
  name: Eat App Context
  property_count: 19
  slug: eat-app-context
layout: provider
modified: '2026-10-06'
name: Eat App
nav: Providers
network: true
overview: 'Eat App publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Concierge - Availability API, Concierge - Guests API, Concierge - Reference API, and 4 more. Tagged areas include Restaurant, Reservations, Table Management, Hospitality, and Booking.


  The Eat App catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eat App''s developer surface includes pricing, getting-started guide, authentication, documentation, signup flow, engineering blog, and 25 more developer resources.'
plans:
- name: Eat App Plans Pricing
  plan_count: 5
  slug: eat-app-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Eat App Rate Limits
  slug: eat-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Eat App API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: eat-app-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.11
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 70.8
    developer_ergonomics: 44.8
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eat-app/eat-app-2026-07-25T212721.png
security:
- kind: authentication
  name: Eat App Authentication
  slug: eat-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Eat App Domain Security
  slug: eat-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: eat-app-concierge-reservations-create-and-retrieve
  slug: eat-app-concierge-reservations-create-and-retrieve
  url: https://artifacts.apis.io/eat-app/skills/eat-app-concierge-reservations-create-and-retrieve.md
slug: eat-app
tags:
- Restaurant
- Reservations
- Table Management
- Hospitality
- Booking
- Guest CRM
- Availability
- Reservation
- Software-as-a-Service
website: https://eatapp.co
---
