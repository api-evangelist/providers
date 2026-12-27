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
  band_gated_from: agent-native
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: NogPets Agentic Access
  operation_count: 55
  slug: nogpets-com-agentic-access
  summary_line: 55 operations · 32 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.nogpets.com
  baseurl_source: declared
  description: The person's profile, pets and addresses.
  name: NogPets Account API
  slug: nogpets-com-account-api
- baseURL: https://api.nogpets.com
  baseurl_source: declared
  description: Open times, booking, moving, cancelling and paying.
  name: NogPets Booking API
  slug: nogpets-com-booking-api
- baseURL: https://api.nogpets.com
  baseurl_source: declared
  description: 'For pet businesses anywhere in the world: register and manage a grooming, walking or sitting business on NogPets through an assistant, in its own country, currency and time zone. Scope business:write;'
  name: NogPets Business API
  slug: nogpets-com-business-api
- baseURL: https://api.nogpets.com
  baseurl_source: declared
  description: Pet businesses in and around Stellenbosch. Public.
  name: NogPets Directory API
  slug: nogpets-com-directory-api
- baseURL: https://api.nogpets.com
  baseurl_source: declared
  description: 'For approved pet businesses: run the business from an assistant. The day plan, bookings, clients, prices, hours, time off, areas and money, for the business''s owners and managers (staff see their own '
  name: NogPets Run API
  slug: nogpets-com-run-api
- baseURL: https://api.nogpets.com
  baseurl_source: declared
  description: What we do, where, and for how much. Public.
  name: NogPets Services API
  slug: nogpets-com-services-api
- baseURL: https://api.nogpets.com
  baseurl_source: declared
  description: Pet food, toys, beds and accessories. Only while the shop is open (else `SHOP_OFF`).
  name: NogPets Shop API
  slug: nogpets-com-shop-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/nogpets-com/capabilities/nogpets-com-capability-edges.yml
  title: NogPets Business Capability Map
  type: CapabilityMap
  url: capabilities/nogpets-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nogpets-com/agentic-access/nogpets-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nogpets-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nogpets-com/rules/nogpets-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nogpets-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nogpets-com/json-ld/nogpets-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nogpets-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nogpets-com/vocabulary/nogpets-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nogpets-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nogpets-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nogpets-com/data-model/nogpets-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nogpets-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nogpets-com/errors/nogpets-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nogpets-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nogpets-com/conformance/nogpets-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nogpets-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nogpets-com/llms/nogpets-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nogpets-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nogpets-com/well-known/nogpets-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nogpets-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nogpets-com/hosts/nogpets-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nogpets-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nogpets.com/terms
- group: operate
  title: ''
  type: Support
  url: https://nogpets.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nogpets.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://nogpets.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nogpets.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://nogpets.com/developers/
- group: auth
  href: https://artifacts.apis.io/nogpets-com/scopes/nogpets-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nogpets-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/nogpets-com/authentication/nogpets-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nogpets-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nogpets-com/security/nogpets-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nogpets-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nogpets.com/
created: '2026-11-19'
description: NogPets is a South African pet care service that lets owners book grooming, walks, and pet sitting via WhatsApp or an AI assistant like ChatGPT or Claude. Operated by Peak Software (Pty) Ltd, it offers a marketplace for pet businesses and integrates with AI assistants through an open API. The platform handles bookings, payments via Payfast, and provides a developer portal with OpenAPI specs.
image: https://nogpets.com/og.jpg
json_schemas:
- name: BizOverview
  property_count: 10
  slug: nogpets-com-biz-overview
- name: BizVisitRequest
  property_count: 13
  slug: nogpets-com-biz-visit-request
- name: BookRequest
  property_count: 12
  slug: nogpets-com-book-request
- name: BusinessApplication
  property_count: 22
  slug: nogpets-com-business-application
- name: BusinessDetails
  property_count: 20
  slug: nogpets-com-business-details
- name: Times
  property_count: 13
  slug: nogpets-com-times
jsonld:
- class_count: 103
  name: Nogpets Com Context
  property_count: 276
  slug: nogpets-com-context
layout: provider
modified: '2026-11-19'
name: NogPets
nav: Providers
network: true
overview: 'NogPets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Booking API, Business API, and 4 more. Tagged areas include Grooming, Dog Walks, Pet Sitting, Pet Services, and WhatsApp Booking.


  The NogPets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NogPets'' developer surface includes support, documentation, API reference, authentication, and 18 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: NogPets API Rules
  rule_count: 74
  severity_counts:
    error: 62
    hint: 0
    info: 6
    warn: 6
  slug: nogpets-com-rules
scopes:
- name: NogPets Scopes
  scope_count: 8
  slug: nogpets-com-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.98
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NogPets Authentication
  slug: nogpets-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: NogPets Domain Security
  slug: nogpets-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: booking
  slug: nogpets-com-booking
  url: https://artifacts.apis.io/nogpets-com/skills/nogpets-com-booking.md
slug: nogpets-com
tags:
- Grooming
- Dog Walks
- Pet Sitting
- Pet Services
- WhatsApp Booking
- South Africa
website: https://nogpets.com/
---
