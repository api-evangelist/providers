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
    agent_skills: false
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
    idempotency: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Launch27 Agentic Access
  operation_count: 21
  slug: launch27-agentic-access
  summary_line: 21 operations · 5 acting
api_count: 1
apis:
- baseURL: https://{tenant}.launch27.com/v1
  baseurl_source: declared
  description: Account/tenant settings and configuration.
  name: Launch27 Account API
  slug: launch27-account-api
- baseURL: https://{tenant}.launch27.com/v1
  baseurl_source: declared
  description: Login and JWT bearer token issuance.
  name: Launch27 Authentication API
  slug: launch27-authentication-api
- baseURL: https://{tenant}.launch27.com/v1
  baseurl_source: declared
  description: Supporting data for building and pricing a booking form.
  name: Launch27 Booking Helpers API
  slug: launch27-booking-helpers-api
- baseURL: https://{tenant}.launch27.com/v1
  baseurl_source: declared
  description: Authenticated customer-portal booking CRUD.
  name: Launch27 Customer Bookings API
  slug: launch27-customer-bookings-api
- baseURL: https://{tenant}.launch27.com/v1
  baseurl_source: declared
  description: Booking creation for non-logged-in customers.
  name: Launch27 Guest Booking API
  slug: launch27-guest-booking-api
- baseURL: https://{tenant}.launch27.com/v1
  baseurl_source: declared
  description: Booking, reschedule, cancellation, and location policies.
  name: Launch27 Policy API
  slug: launch27-policy-api
artifact_total: 22
asyncapis:
- description: 'AsyncAPI 2.6 description of the one WebSocket surface Launch27 documents: an account-scoped notification channel reached via a `pubsub_url` returned by the authenticated `GET /settings` call (see the '
  name: Launch27 Account Notification Channel (WebSocket, minimally documented)
  slug: launch27-asyncapi
collections:
- collection_type: open
  name: Launch27 Account API
  slug: open-launch27-account-api
- collection_type: open
  name: Launch27 Account Authentication API
  slug: open-launch27-authentication-api
- collection_type: open
  name: Launch27 Account Booking Helpers API
  slug: open-launch27-booking-helpers-api
- collection_type: open
  name: Launch27 Account Customer Bookings API
  slug: open-launch27-customer-bookings-api
- collection_type: open
  name: Launch27 Account Guest Booking API
  slug: open-launch27-guest-booking-api
- collection_type: open
  name: Launch27 Account Policy API
  slug: open-launch27-policy-api
- collection_type: open
  name: Launch27 API
  slug: open-launch27
common:
- group: agent
  href: https://artifacts.apis.io/launch27/agentic-access/launch27-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/launch27-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/launch27/security/launch27-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/launch27-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/launch27/security/launch27-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launch27-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/launch27/authentication/launch27-authentication.yml
  title: ''
  type: Authentication
  url: authentication/launch27-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/launch-27
- group: company
  title: ''
  type: Website
  url: https://www.launch27.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.launch27.com
- group: docs
  title: ''
  type: APIReference
  url: https://bitbucket.org/awoo23/api-2.0/wiki/Home
- group: commercial
  href: https://artifacts.apis.io/launch27/plans/launch27-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launch27-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/launch27/rate-limits/launch27-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/launch27-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/launch27/finops/launch27-finops.yml
  title: ''
  type: FinOps
  url: finops/launch27-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://launch27.com/feed/
created: '2026-07-04'
description: Launch27 is a booking and scheduling platform for cleaning service businesses (maid services), offering online booking, customer/employee/team management, recurring scheduling, payments, and marketing tools. Launch27 was acquired by Fullsteam Operations in 2019 and continues to operate today as an actively sold, independently branded product; Vonigo (a broader field service management platform for home service businesses) is a sister brand under the same Fullsteam Operations portfolio, acquired separately in 2022 - Launch27 is not a Vonigo product line, though the two are frequently compared as Fullsteam-owned competitors in the same space. Launch27 publishes a real, actively used REST API (currently v2.1, with a deprecated v2.0) documented in a public Bitbucket wiki linked from the Launch27 marketing site footer, rather than in first-party developer docs at docs.launch27.com. The API is multi-tenant, meaning every client account gets its own subdomain (e.g. https://acme.launch27.com),
  and covers booking creation/management for non-logged-in and logged-in customers, booking-form helper data (services, spots, frequencies, custom fields, price estimation), booking policies, and account settings.
finops:
- has_sources: true
  method: generated
  name: Launch27 Finops
  primary_unit: ''
  service_category: Field Service Management Software
  slug: launch27-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/launch27.png
layout: provider
modified: '2026-07-04'
name: Launch27
nav: Providers
network: true
overview: 'Launch27 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Authentication API, Booking Helpers API, and 3 more. Tagged areas include Field Service Management, Home Services, Cleaning Services, Booking, and Scheduling.


  The Launch27 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Launch27''s developer surface includes authentication, documentation, API reference, engineering blog, and 8 more developer resources.'
plans:
- name: Launch27 Plans Pricing
  plan_count: 4
  slug: launch27-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Launch27 Rate Limits
  slug: launch27-rate-limits
rules:
- authorship: generated
  effective_rule_count: 29
  extends:
  - spectral:asyncapi
  name: Launch27 — asyncapi rules
  rule_count: 2
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 1
  slug: launch27-asyncapi-spectral-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.9
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 55.0
    developer_ergonomics: 15.1
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/launch27/launch27-2026-07-25T224614.png
security:
- kind: authentication
  name: Launch27 Authentication
  slug: launch27-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Launch27 Domain Security
  slug: launch27-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Launch27 Vulnerability Disclosure
  slug: launch27-vulnerability-disclosure
  summary_line: no policy recorded
slug: launch27
tags:
- Field Service Management
- Home Services
- Cleaning Services
- Booking
- Scheduling
- Fullsteam
- Vonigo
- Real-Time
website: https://www.launch27.com
---
