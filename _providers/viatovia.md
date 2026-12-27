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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ViaToVia Agentic Access
  operation_count: 13
  slug: viatovia-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 2
apis:
- baseURL: https://api.viatovia.com/api/v1
  baseurl_source: declared
  description: Search, book and cancel airport transfers.
  name: ViaToVia Booking API
  slug: viatovia-booking-api-api
- baseURL: https://api.viatovia.com/api/v1
  baseurl_source: declared
  description: Read, staff and cancel the bookings ViaToVia dispatched to your fleet.
  name: ViaToVia Bookings API
  slug: viatovia-bookings-api
- baseURL: https://api.viatovia.com/api/v1
  baseurl_source: declared
  description: The values your Fleet Webhook Endpoint has to answer with.
  name: ViaToVia Reference data API
  slug: viatovia-reference-data-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/viatovia/capabilities/viatovia-capability-edges.yml
  title: ViaToVia Business Capability Map
  type: CapabilityMap
  url: capabilities/viatovia-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/viatovia/agentic-access/viatovia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/viatovia-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/viatovia/rules/viatovia-rules.yml
  title: ''
  type: Spectral
  url: rules/viatovia-rules.yml
- group: design
  href: https://artifacts.apis.io/viatovia/json-ld/viatovia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/viatovia-context.jsonld
- group: design
  href: https://artifacts.apis.io/viatovia/vocabulary/viatovia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viatovia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/viatovia/data-model/viatovia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viatovia-data-model.yml
- group: operate
  href: https://artifacts.apis.io/viatovia/changelog/viatovia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/viatovia-changelog.yml
- group: auth
  href: https://artifacts.apis.io/viatovia/authentication/viatovia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viatovia-authentication.yml
- group: design
  href: https://artifacts.apis.io/viatovia/errors/viatovia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/viatovia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/viatovia/conformance/viatovia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viatovia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viatovia/llms/viatovia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viatovia-llms.txt
- group: other
  href: https://artifacts.apis.io/viatovia/hosts/viatovia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viatovia-hosts.yml
- group: other
  href: https://artifacts.apis.io/viatovia/vendors/viatovia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viatovia-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viatovia.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://viatovia.com/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viatovia.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://viatovia.com/dashboard/login
- group: company
  title: ''
  type: Blog
  url: https://viatovia.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://viatovia.com/developers/fleet-getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://viatovia.com/developers/changelog
- group: auth
  href: https://artifacts.apis.io/viatovia/security/viatovia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viatovia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viatovia.com
- group: docs
  title: ''
  type: Documentation
  url: https://viatovia.com/developers
created: '2026-12-04'
description: ViaToVia is a global online marketplace that connects travelers with professional local transfer providers. It offers a reliable airport taxi, shuttle, and private transfer service, allowing users to compare and book suitable vehicles online. ViaToVia operates worldwide, providing transparent pricing, 24/7 customer support, and a seamless booking experience through its web platform.
image: https://viatovia.com/assets/images/meta-image.png
json_schemas:
- name: AssignDriverRequest
  property_count: 3
  slug: viatovia-assign-driver-request
- name: BookingResource
  property_count: 15
  slug: viatovia-booking-resource
- name: CancellationReasonsResource
  property_count: 4
  slug: viatovia-cancellation-reasons-resource
- name: CreateBookingRequest
  property_count: 7
  slug: viatovia-create-booking-request
- name: CreateBookingResource
  property_count: 2
  slug: viatovia-create-booking-resource
- name: FleetBookingResource
  property_count: 14
  slug: viatovia-fleet-booking-resource
- name: FleetCancelBookingRequest
  property_count: 2
  slug: viatovia-fleet-cancel-booking-request
- name: SearchRequest
  property_count: 5
  slug: viatovia-search-request
- name: SearchResource
  property_count: 4
  slug: viatovia-search-resource
jsonld:
- class_count: 14
  name: Viatovia Context
  property_count: 46
  slug: viatovia-context
layout: provider
modified: '2026-12-04'
name: ViaToVia
nav: Providers
network: true
overview: 'ViaToVia publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Booking API, Bookings API, and Reference data API. Tagged areas include Company, Transportation, Marketplace, Travel, and Booking.


  The ViaToVia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ViaToVia''s developer surface includes changelog, authentication, support, engineering blog, getting-started guide, API reference, documentation, and 16 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ViaToVia API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: viatovia-rules
score:
  band: developing
  composite: 45.7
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
    base: 45.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.69
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 76.8
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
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
security:
- kind: authentication
  name: ViaToVia Authentication
  slug: viatovia-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ViaToVia Domain Security
  slug: viatovia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: viatovia-manage-booking
  slug: viatovia-manage-booking
  url: https://artifacts.apis.io/viatovia/skills/viatovia-manage-booking.md
slug: viatovia
tags:
- Company
- Transportation
- Marketplace
- Travel
- Booking
website: https://viatovia.com
---
