---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RentalCal Agentic Access
  operation_count: 6
  slug: rentalcal-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.rentalcal.com
  baseurl_source: declared
  description: The Public API from RentalCal — 6 operation(s) for public.
  name: RentalCal Public API
  slug: rentalcal-com-public-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/rentalcal-com/capabilities/rentalcal-com-capability-edges.yml
  title: RentalCal Business Capability Map
  type: CapabilityMap
  url: capabilities/rentalcal-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rentalcal-com/agentic-access/rentalcal-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rentalcal-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rentalcal-com/plans/rentalcal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rentalcal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rentalcal-com/rules/rentalcal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rentalcal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rentalcal-com/json-ld/rentalcal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rentalcal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rentalcal-com/vocabulary/rentalcal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rentalcal-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rentalcal-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rentalcal-com/data-model/rentalcal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rentalcal-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/rentalcal-com/errors/rentalcal-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rentalcal-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rentalcal-com/conformance/rentalcal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rentalcal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rentalcal-com/llms/rentalcal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentalcal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rentalcal-com/hosts/rentalcal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rentalcal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rentalcal-com/vendors/rentalcal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rentalcal-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rentalcal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rentalcal.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rentalcal.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://www.rentalcal.com/developers
- group: auth
  href: https://artifacts.apis.io/rentalcal-com/security/rentalcal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentalcal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rentalcal.com/
created: '2026-11-23'
description: RentalCal provides a vacation rental booking platform that lets property owners create a booking website in minutes or embed a booking widget on their existing site. It syncs calendars from Airbnb, Vrbo, and Booking.com automatically, handling reservations, payments, and guest lists. The service offers a hosted booking page for free for one property and customizable solutions for multiple listings.
image: https://www.rentalcal.com/og-default.png
json_schemas:
- name: Availability
  property_count: 8
  slug: rentalcal-com-availability
- name: BookingRequestInput
  property_count: 15
  slug: rentalcal-com-booking-request-input
- name: BookingRequest
  property_count: 11
  slug: rentalcal-com-booking-request
- name: BookingStatus
  property_count: 12
  slug: rentalcal-com-booking-status
- name: Property
  property_count: 29
  slug: rentalcal-com-property
- name: Quote
  property_count: 11
  slug: rentalcal-com-quote
jsonld:
- class_count: 8
  name: Rentalcal Com Context
  property_count: 66
  slug: rentalcal-com-context
layout: provider
modified: '2026-11-23'
name: RentalCal
nav: Providers
network: true
overview: 'RentalCal publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Vacation Rentals, Booking Platform, Calendar Sync, Payments, and Property Management.


  The RentalCal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RentalCal''s developer surface includes pricing, API reference, and 17 more developer resources.'
plans:
- name: RentalCal Plans Pricing
  plan_count: 3
  slug: rentalcal-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: RentalCal API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: rentalcal-com-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.78
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.1
    developer_ergonomics: 8.7
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: RentalCal Domain Security
  slug: rentalcal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: rentalcal-com-book-stay
  slug: rentalcal-com-book-stay
  url: https://artifacts.apis.io/rentalcal-com/skills/rentalcal-com-book-stay.md
slug: rentalcal-com
tags:
- Vacation Rentals
- Booking Platform
- Calendar Sync
- Payments
- Property Management
website: https://rentalcal.com/
---
