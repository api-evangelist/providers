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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Threshold Rentals Agentic Access
  operation_count: 13
  slug: threshold-rentals-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- baseURL: https://threshold.rentals/api
  baseurl_source: declared
  description: Request, follow, message about and cancel bookings
  name: Threshold Rentals Bookings API
  slug: threshold-rentals-bookings-api
- baseURL: https://threshold.rentals/api
  baseurl_source: declared
  description: Binding prices for specific dates
  name: Threshold Rentals Quotes API
  slug: threshold-rentals-quotes-api
- baseURL: https://threshold.rentals/api
  baseurl_source: declared
  description: Find stays and read listings
  name: Threshold Rentals Search API
  slug: threshold-rentals-search-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/threshold-rentals/capabilities/threshold-rentals-capability-edges.yml
  title: Threshold Rentals Business Capability Map
  type: CapabilityMap
  url: capabilities/threshold-rentals-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/threshold-rentals/agentic-access/threshold-rentals-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/threshold-rentals-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/threshold-rentals/plans/threshold-rentals-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/threshold-rentals-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/threshold-rentals/rules/threshold-rentals-rules.yml
  title: ''
  type: Spectral
  url: rules/threshold-rentals-rules.yml
- group: design
  href: https://artifacts.apis.io/threshold-rentals/json-ld/threshold-rentals-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/threshold-rentals-context.jsonld
- group: design
  href: https://artifacts.apis.io/threshold-rentals/vocabulary/threshold-rentals-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/threshold-rentals-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/threshold-rentals/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/threshold-rentals/data-model/threshold-rentals-data-model.yml
  title: ''
  type: DataModel
  url: data-model/threshold-rentals-data-model.yml
- group: design
  href: https://artifacts.apis.io/threshold-rentals/conventions/threshold-rentals-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/threshold-rentals-conventions.yml
- group: design
  href: https://artifacts.apis.io/threshold-rentals/conventions/threshold-rentals-conventions.yml
  title: ''
  type: Conventions
  url: conventions/threshold-rentals-conventions.yml
- group: design
  href: https://artifacts.apis.io/threshold-rentals/errors/threshold-rentals-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/threshold-rentals-problem-types.yml
- group: design
  href: https://artifacts.apis.io/threshold-rentals/conformance/threshold-rentals-conformance.yml
  title: ''
  type: Conformance
  url: conformance/threshold-rentals-conformance.yml
- group: agent
  href: https://artifacts.apis.io/threshold-rentals/llms/threshold-rentals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/threshold-rentals-llms.txt
- group: agent
  href: https://artifacts.apis.io/threshold-rentals/well-known/threshold-rentals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/threshold-rentals-well-known.yml
- group: other
  href: https://artifacts.apis.io/threshold-rentals/hosts/threshold-rentals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/threshold-rentals-hosts.yml
- group: other
  href: https://artifacts.apis.io/threshold-rentals/vendors/threshold-rentals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/threshold-rentals-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://threshold.rentals/terms
- group: operate
  title: ''
  type: Support
  url: https://threshold.rentals/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://threshold.rentals/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://threshold.rentals/plans
- group: docs
  title: ''
  type: APIReference
  url: https://threshold.rentals/guides
- group: auth
  href: https://artifacts.apis.io/threshold-rentals/authentication/threshold-rentals-authentication.yml
  title: ''
  type: Authentication
  url: authentication/threshold-rentals-authentication.yml
- group: auth
  href: https://artifacts.apis.io/threshold-rentals/security/threshold-rentals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threshold-rentals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://threshold.rentals/
created: '2026-11-26'
description: Threshold Rentals enables independent vacation rental hosts to connect directly with guests through AI assistants, eliminating marketplace fees. Their platform offers tools for pricing, demand forecasting, and guest communication, allowing hosts to maintain control over their listings, rules, and revenue while providing a seamless booking experience for travelers.
image: https://threshold.rentals/opengraph-image
json_schemas:
- name: Availability
  property_count: 4
  slug: threshold-rentals-availability
- name: BookingRequestResult
  property_count: 4
  slug: threshold-rentals-booking-request-result
- name: BookingRequest
  property_count: 4
  slug: threshold-rentals-booking-request
- name: Booking
  property_count: 18
  slug: threshold-rentals-booking
- name: CancellationPreview
  property_count: 8
  slug: threshold-rentals-cancellation-preview
- name: Quote
  property_count: 23
  slug: threshold-rentals-quote
jsonld:
- class_count: 17
  name: Threshold Rentals Context
  property_count: 93
  slug: threshold-rentals-context
layout: provider
modified: '2026-11-26'
name: Threshold Rentals
nav: Providers
network: true
overview: 'Threshold Rentals publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Bookings API, Quotes API, and Search API. Tagged areas include Vacation Rentals, AI Assistant, Direct Booking, Host Tools, and Independent Hosts.


  The Threshold Rentals catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Threshold Rentals'' developer surface includes support, pricing, API reference, authentication, and 20 more developer resources.'
plans:
- name: Threshold Rentals Plans Pricing
  plan_count: 3
  slug: threshold-rentals-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Threshold Rentals API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 2
  slug: threshold-rentals-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.11
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Threshold Rentals Authentication
  slug: threshold-rentals-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Threshold Rentals Domain Security
  slug: threshold-rentals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: threshold-rentals-quote
  slug: threshold-rentals-quote
  url: https://artifacts.apis.io/threshold-rentals/skills/threshold-rentals-quote.md
- name: threshold-rentals-request-and-message
  slug: threshold-rentals-request-and-message
  url: https://artifacts.apis.io/threshold-rentals/skills/threshold-rentals-request-and-message.md
slug: threshold-rentals
tags:
- Vacation Rentals
- AI Assistant
- Direct Booking
- Host Tools
- Independent Hosts
website: https://threshold.rentals/
---
