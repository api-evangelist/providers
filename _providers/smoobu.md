---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Smoobu Agentic Access
  operation_count: 19
  slug: smoobu-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: Properties / listings in the Smoobu account.
  name: Smoobu Apartments API
  slug: smoobu-apartments-api
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: Guest contact records.
  name: Smoobu Guests API
  slug: smoobu-guests-api
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: Reservation messages and unified inbox threads.
  name: Smoobu Messaging API
  slug: smoobu-messaging-api
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: Daily rates, prices, availability, and booking availability checks.
  name: Smoobu Rates and Availability API
  slug: smoobu-rates-and-availability-api
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: Bookings across all connected channels and their price elements.
  name: Smoobu Reservations API
  slug: smoobu-reservations-api
- baseURL: https://login.smoobu.com/api
  baseurl_source: declared
  description: The authenticated Smoobu account.
  name: Smoobu User API
  slug: smoobu-user-api
artifact_total: 28
collections:
- collection_type: open
  name: Smoobu Apartments API
  slug: open-smoobu-apartments-api
- collection_type: open
  name: Smoobu Apartments Guests API
  slug: open-smoobu-guests-api
- collection_type: open
  name: Smoobu Apartments Messaging API
  slug: open-smoobu-messaging-api
- collection_type: open
  name: Smoobu Apartments Rates and Availability API
  slug: open-smoobu-rates-and-availability-api
- collection_type: open
  name: Smoobu Apartments Reservations API
  slug: open-smoobu-reservations-api
- collection_type: open
  name: Smoobu Apartments User API
  slug: open-smoobu-user-api
- collection_type: open
  name: Smoobu API
  slug: open-smoobu
common:
- group: design
  href: https://artifacts.apis.io/smoobu/rules/smoobu-rules.yml
  title: ''
  type: Spectral
  url: rules/smoobu-rules.yml
- group: design
  href: https://artifacts.apis.io/smoobu/json-ld/smoobu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smoobu-context.jsonld
- group: design
  href: https://artifacts.apis.io/smoobu/vocabulary/smoobu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smoobu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/smoobu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smoobu/data-model/smoobu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smoobu-data-model.yml
- group: design
  href: https://artifacts.apis.io/smoobu/errors/smoobu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smoobu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smoobu/conformance/smoobu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smoobu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smoobu/llms/smoobu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smoobu-llms.txt
- group: agent
  href: https://artifacts.apis.io/smoobu/well-known/smoobu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smoobu-well-known.yml
- group: other
  href: https://artifacts.apis.io/smoobu/hosts/smoobu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smoobu-hosts.yml
- group: other
  href: https://artifacts.apis.io/smoobu/vendors/smoobu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smoobu-vendors.yml
- group: build
  href: https://artifacts.apis.io/smoobu/packages/smoobu-packages.yml
  title: ''
  type: SDKs
  url: packages/smoobu-packages.yml
- group: build
  href: https://artifacts.apis.io/smoobu/packages/smoobu-packages.yml
  title: ''
  type: Packages
  url: packages/smoobu-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smoobu.com/en/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.smoobu.com/hc/en-us/requests/new?ticket_form_id=34330246121362
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smoobu.com/en/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smoobu.com/en/pricing/
- group: start
  title: ''
  type: Login
  url: https://login.smoobu.com/de/user/switch-language?redirect=/de/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.smoobu.com/en/login?redirectUrl=%2F
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smoobu
- group: other
  href: https://artifacts.apis.io/smoobu/capabilities/smoobu-capability-edges.yml
  title: Smoobu Business Capability Map
  type: CapabilityMap
  url: capabilities/smoobu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smoobu/agentic-access/smoobu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smoobu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smoobu/security/smoobu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smoobu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smoobu/authentication/smoobu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smoobu-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smoobu
- group: company
  title: ''
  type: Website
  url: https://www.smoobu.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.smoobu.com/
- group: commercial
  href: https://artifacts.apis.io/smoobu/plans/smoobu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smoobu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smoobu/rate-limits/smoobu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smoobu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smoobu/finops/smoobu-finops.yml
  title: ''
  type: FinOps
  url: finops/smoobu-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.smoobu.com/blog/
created: '2026-07-03'
description: Smoobu is an all-in-one vacation rental channel manager and property management system for short-term rental hosts and property managers. It synchronizes availability, rates, and reservations across Airbnb, Booking.com, Vrbo, and other channels, and provides a booking website, unified guest inbox, automated messaging, guest online check-in, invoicing, and dynamic pricing. The Smoobu REST API (base https://login.smoobu.com/api) lets Professional subscribers and integration partners read and write apartments, reservations, rates and availability, guests, and guest messages, and receive webhook notifications when bookings change. Authentication is via an API key header (with HMAC-signed requests recommended and OAuth 2 available for partners).
finops:
- has_sources: true
  method: generated
  name: Smoobu Finops
  primary_unit: ''
  service_category: Vacation Rental Management Software
  slug: smoobu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smoobu.png
json_schemas:
- name: MessageInput
  property_count: 1
  slug: smoobu-message-input
- name: RatesInput
  property_count: 2
  slug: smoobu-rates-input
- name: ReservationInput
  property_count: 12
  slug: smoobu-reservation-input
jsonld:
- class_count: 3
  name: Smoobu Context
  property_count: 15
  slug: smoobu-context
layout: provider
modified: '2026-07-03'
name: Smoobu
nav: Providers
network: true
overview: 'Smoobu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Apartments API, Guests API, Messaging API, and 3 more. Tagged areas include Vacation Rentals, Channel Manager, Property Management, Short-Term Rental, and Reservations.


  The Smoobu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Smoobu''s developer surface includes support, pricing, authentication, documentation, engineering blog, and 26 more developer resources.'
plans:
- name: Smoobu Plans Pricing
  plan_count: 4
  slug: smoobu-plans-pricing
- name: Smoobu Pricing
  plan_count: 5
  slug: smoobu-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Smoobu Rate Limits
  slug: smoobu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Smoobu API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: smoobu-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.06
  coverage:
    artifact_dirs: 31
    catalog_earned: 61.2
    catalog_earned_first_party: 0.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 54.1
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smoobu/smoobu-2026-09-02T155950.png
security:
- kind: authentication
  name: Smoobu Authentication
  slug: smoobu-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Smoobu Domain Security
  slug: smoobu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: smoobu-create-and-view-reservation
  slug: smoobu-create-and-view-reservation
  url: https://artifacts.apis.io/smoobu/skills/smoobu-create-and-view-reservation.md
- name: smoobu-list-and-send-guest-message
  slug: smoobu-list-and-send-guest-message
  url: https://artifacts.apis.io/smoobu/skills/smoobu-list-and-send-guest-message.md
- name: smoobu-rates-and-availability
  slug: smoobu-rates-and-availability
  url: https://artifacts.apis.io/smoobu/skills/smoobu-rates-and-availability.md
slug: smoobu
tags:
- Vacation Rentals
- Channel Manager
- Property Management
- Short-Term Rental
- Reservations
- Hospitality
website: https://www.smoobu.com
---
