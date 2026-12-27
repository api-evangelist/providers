---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Booksy Public API is a partner-facing REST API for managing Booksy businesses and their booking data. It is organized around resource-oriented URLs, returns JSON, uses standard HTTP verbs and stat
  name: Booksy Public API
  slug: booksy-public-api
artifact_total: 9
asyncapis:
- description: ''
  name: Booksy Appointment Webhooks
  slug: booksy-appointment-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://booksy.com/en-us/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.booksy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.booksy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.booksy.com/v01.html
- group: company
  title: ''
  type: Blog
  url: https://blog.booksy.com/us/
- group: operate
  title: ''
  type: Support
  url: https://help.booksy.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://biz.booksy.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://biz.booksy.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://booksy.com/en-us/p/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://booksy.com/en-us/p/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.booksy.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.booksy.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://biz.booksy.com/whats-new
- group: auth
  href: https://artifacts.apis.io/booksy/authentication/booksy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/booksy-authentication.yml
- group: design
  href: https://artifacts.apis.io/booksy/conventions/booksy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/booksy-conventions.yml
- group: design
  href: https://artifacts.apis.io/booksy/errors/booksy-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/booksy-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/booksy/rate-limits/booksy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/booksy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/booksy/plans/booksy-plans.yml
  title: ''
  type: Plans
  url: plans/booksy-plans.yml
- group: design
  href: https://artifacts.apis.io/booksy/lifecycle/booksy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/booksy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/booksy/changelog/booksy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/booksy-changelog.yml
- group: design
  href: https://artifacts.apis.io/booksy/asyncapi/booksy-appointment-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/booksy-appointment-webhooks.yml
- group: design
  href: https://artifacts.apis.io/booksy/data-model/booksy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/booksy-data-model.yml
- group: start
  href: https://artifacts.apis.io/booksy/sandbox/booksy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/booksy-sandbox.yml
- group: design
  href: https://artifacts.apis.io/booksy/conformance/booksy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/booksy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/booksy/security/booksy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/booksy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/booksy/llms/booksy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/booksy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/booksy/terms/booksy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/booksy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/booksy/privacy/booksy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/booksy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/booksy/compliance/booksy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/booksy-compliance.yml
- group: other
  href: https://artifacts.apis.io/booksy/eligibility/booksy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/booksy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/booksy/ai-preferences/booksy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/booksy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/booksy/data-license/booksy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/booksy-data-license.yml
created: '2026-07-31'
description: Booksy is a beauty, wellness and health services platform that pairs a consumer appointment marketplace (booksy.com) with Booksy Biz, a subscription business-management application for salons, barbershops, spas, nail studios, tattoo artists, massage therapists and other independent service providers. The platform covers online booking, calendar and staff scheduling, client records, inventory, no-show protection, digital loyalty cards, marketing tools such as Boost, reviews, and integrated card payments including a Booksy Card Reader and Tap to Pay. Booksy also operates the Booksy Public API, a partner-facing REST API documented at docs.booksy.com that exposes businesses, business categories and amenities, business and staff schedules, resources (staff and appliances), services, service variants, service categories, service and staff photos, consent forms, customers, appointments and appointment status transitions, appointment consents, reviews and review statistics, plus an
  appointment webhook. The API is versioned through an Accept header, authenticates with partner-issued RSA key pairs exchanged for short-lived JWT access tokens, and is served per country from https://<country_code>.booksy.com/public-api/<country_code>/.
finops:
- has_sources: true
  method: derived
  name: Booksy Finops
  primary_unit: transaction
  service_category: ''
  slug: booksy-finops
  template: false
image: https://cdn.prod.website-files.com/65ce807a7f0051db5b622a45/65dc8ce6b51696ab4e375751_Logo.svg
layout: provider
modified: '2026-07-31'
name: Booksy
nav: Providers
network: true
overview: 'Booksy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Beauty, Wellness, Booking, Appointments, and Scheduling.


  The Booksy catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Booksy''s developer surface includes documentation, API reference, engineering blog, support, pricing, signup flow, changelog, and 25 more developer resources.'
plans:
- name: Booksy Plans
  plan_count: 10
  slug: booksy-plans
- name: Booksy Price Estimates
  plan_count: 0
  slug: booksy-price-estimates
random_paper: 23
rate_limits:
- limit_count: 2
  name: Booksy Rate Limits
  slug: booksy-rate-limits
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    base: 51.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.57
  coverage:
    artifact_dirs: 27
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 38.4
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 51.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/booksy/booksy-2026-08-07T162726.png
security:
- kind: authentication
  name: Booksy Authentication
  slug: booksy-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Booksy Domain Security
  slug: booksy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Booksy Trust Center
  slug: booksy-trust-center
  summary_line: trust center published
slug: booksy
tags:
- Beauty
- Wellness
- Booking
- Appointments
- Scheduling
- Marketplace
- Salon
- Barbershops
- Spas
- Payments
- Small Business
- Webhook
website: https://booksy.com/en-us/
---
