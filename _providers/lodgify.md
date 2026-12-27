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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Lodgify Agentic Access
  operation_count: 23
  slug: lodgify-agentic-access
  summary_line: 23 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Availability calendars for properties and room types.
  name: Lodgify Availability API
  slug: lodgify-availability-api
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Booking and reservation lifecycle management.
  name: Lodgify Bookings API
  slug: lodgify-bookings-api
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Guest conversation threads and messages.
  name: Lodgify Messaging API
  slug: lodgify-messaging-api
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Vacation rental properties and their room types.
  name: Lodgify Properties API
  slug: lodgify-properties-api
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Daily rates, rate settings, and priced stay quotes.
  name: Lodgify Rates & Quotes API
  slug: lodgify-rates-quotes-api
- baseURL: https://api.lodgify.com/v2
  baseurl_source: declared
  description: Event subscriptions for real-time notifications.
  name: Lodgify Webhooks API
  slug: lodgify-webhooks-api
artifact_total: 43
asyncapis:
- description: ''
  name: Lodgify Webhooks
  slug: lodgify-webhooks
collections:
- collection_type: open
  name: Lodgify Public Availability API
  slug: open-lodgify-availability-api
- collection_type: open
  name: Lodgify Public Availability Bookings API
  slug: open-lodgify-bookings-api
- collection_type: open
  name: Lodgify Public Availability Messaging API
  slug: open-lodgify-messaging-api
- collection_type: open
  name: Lodgify Public Availability Properties API
  slug: open-lodgify-properties-api
- collection_type: open
  name: Lodgify Public Availability Rates & Quotes API
  slug: open-lodgify-rates-quotes-api
- collection_type: open
  name: Lodgify Public Availability Webhooks API
  slug: open-lodgify-webhooks-api
- collection_type: open
  name: Lodgify Public API
  slug: open-lodgify
common:
- group: agent
  href: https://artifacts.apis.io/lodgify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lodgify/asyncapi/lodgify-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lodgify-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lodgify/conventions/lodgify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lodgify-conventions.yml
- group: design
  href: https://artifacts.apis.io/lodgify/rules/lodgify-rules.yml
  title: ''
  type: Spectral
  url: rules/lodgify-rules.yml
- group: design
  href: https://artifacts.apis.io/lodgify/json-ld/lodgify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lodgify-context.jsonld
- group: design
  href: https://artifacts.apis.io/lodgify/vocabulary/lodgify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lodgify-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lodgify/data-model/lodgify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lodgify-data-model.yml
- group: design
  href: https://artifacts.apis.io/lodgify/errors/lodgify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lodgify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lodgify/conformance/lodgify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lodgify-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lodgify/llms/lodgify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lodgify-llms.txt
- group: agent
  href: https://artifacts.apis.io/lodgify/well-known/lodgify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lodgify-well-known.yml
- group: other
  href: https://artifacts.apis.io/lodgify/hosts/lodgify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lodgify-hosts.yml
- group: build
  href: https://artifacts.apis.io/lodgify/integrations/lodgify-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lodgify-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lodgify/vendors/lodgify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lodgify-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lodgify.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.lodgify.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lodgify.com/
- group: auth
  title: ''
  type: Security
  url: https://www.lodgify.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lodgify.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lodgify.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.lodgify.com/press/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lodgify.com/docs/getting-started-1
- group: other
  href: https://artifacts.apis.io/lodgify/capabilities/lodgify-capability-edges.yml
  title: Lodgify Business Capability Map
  type: CapabilityMap
  url: capabilities/lodgify-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lodgify/agentic-access/lodgify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lodgify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lodgify/security/lodgify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lodgify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lodgify/authentication/lodgify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lodgify-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lodgify
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lodgify
- group: company
  title: ''
  type: Website
  url: https://www.lodgify.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lodgify.com
- group: commercial
  href: https://artifacts.apis.io/lodgify/plans/lodgify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lodgify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lodgify/rate-limits/lodgify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lodgify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lodgify/finops/lodgify-finops.yml
  title: ''
  type: FinOps
  url: finops/lodgify-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lodgify.com/blog/feed/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lodgify/px-qa-voice
coverage:
  checked: '2026-12-09'
  detail: Lodgify provides API documentation in markdown pages with embedded OpenAPI snippets but no separate spec file.
  evidence:
  - status: 200
    url: https://docs.lodgify.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-25'
description: Lodgify is all-in-one vacation rental software for property owners and managers, providing a website builder, booking engine, channel manager, and property management system. The Lodgify Public API (v1 and v2) exposes a REST interface at https://api.lodgify.com for managing properties, availability, rates and quotes, bookings and reservations, guest messaging, and webhook subscriptions, authenticated with an X-ApiKey header.
finops:
- has_sources: true
  method: generated
  name: Lodgify Finops
  primary_unit: ''
  service_category: Vacation Rental Software
  slug: lodgify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lodgify.png
json_schemas:
- name: AvailabilityPeriod
  property_count: 6
  slug: lodgify-availability-period
- name: BookingCreate
  property_count: 6
  slug: lodgify-booking-create
- name: BookingList
  property_count: 2
  slug: lodgify-booking-list
- name: Booking
  property_count: 9
  slug: lodgify-booking
- name: DailyRate
  property_count: 6
  slug: lodgify-daily-rate
- name: KeyCodes
  property_count: 1
  slug: lodgify-key-codes
- name: PaymentLinkCreate
  property_count: 3
  slug: lodgify-payment-link-create
- name: PaymentLink
  property_count: 3
  slug: lodgify-payment-link
- name: PropertyList
  property_count: 2
  slug: lodgify-property-list
- name: Property
  property_count: 10
  slug: lodgify-property
- name: Quote
  property_count: 6
  slug: lodgify-quote
- name: RateSettings
  property_count: 4
  slug: lodgify-rate-settings
- name: RateUpdate
  property_count: 2
  slug: lodgify-rate-update
- name: Room
  property_count: 5
  slug: lodgify-room
- name: Thread
  property_count: 5
  slug: lodgify-thread
- name: Webhook
  property_count: 3
  slug: lodgify-webhook
- name: WebhookSubscribe
  property_count: 2
  slug: lodgify-webhook-subscribe
- name: WebhookUnsubscribe
  property_count: 1
  slug: lodgify-webhook-unsubscribe
jsonld:
- class_count: 20
  name: Lodgify Context
  property_count: 56
  slug: lodgify-context
layout: provider
modified: '2026-06-25'
name: Lodgify
nav: Providers
network: true
overview: 'Lodgify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Availability API, Bookings API, Messaging API, and 3 more. Tagged areas include Vacation Rentals, Property Management, Booking, Channel Manager, and Travel.


  The Lodgify catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lodgify''s developer surface includes support, pricing, getting-started guide, authentication, documentation, engineering blog, and 29 more developer resources.'
plans:
- name: Lodgify Plans Pricing
  plan_count: 4
  slug: lodgify-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Lodgify Rate Limits
  slug: lodgify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Lodgify API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: lodgify-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.42
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 49.4
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 51.4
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lodgify/lodgify-2026-07-25T225448.png
security:
- kind: authentication
  name: Lodgify Authentication
  slug: lodgify-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Lodgify Domain Security
  slug: lodgify-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: lodgify-bookings-crud
  slug: lodgify-bookings-crud
  url: https://artifacts.apis.io/lodgify/skills/lodgify-bookings-crud.md
- name: lodgify-rates-and-quotes
  slug: lodgify-rates-and-quotes
  url: https://artifacts.apis.io/lodgify/skills/lodgify-rates-and-quotes.md
- name: lodgify-webhooks-subscribe-list-unsubscribe
  slug: lodgify-webhooks-subscribe-list-unsubscribe
  url: https://artifacts.apis.io/lodgify/skills/lodgify-webhooks-subscribe-list-unsubscribe.md
slug: lodgify
tags:
- Vacation Rentals
- Property Management
- Booking
- Channel Manager
- Travel
website: https://www.lodgify.com
---
