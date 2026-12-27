---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: WellnessLiving Agentic Access
  operation_count: 55
  slug: wellnessliving-agentic-access
  summary_line: 55 operations · 16 acting
api_count: 1
apis:
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Appointments API from WellnessLiving — 4 operation(s) for appointments.
  name: WellnessLiving Appointments API
  slug: wellnessliving-appointments-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Authentication API from WellnessLiving — 4 operation(s) for authentication.
  name: WellnessLiving Authentication API
  slug: wellnessliving-authentication-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Booking API from WellnessLiving — 4 operation(s) for booking.
  name: WellnessLiving Booking API
  slug: wellnessliving-booking-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Business API from WellnessLiving — 4 operation(s) for business.
  name: WellnessLiving Business API
  slug: wellnessliving-business-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Catalog API from WellnessLiving — 4 operation(s) for catalog.
  name: WellnessLiving Catalog API
  slug: wellnessliving-catalog-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Classes API from WellnessLiving — 4 operation(s) for classes.
  name: WellnessLiving Classes API
  slug: wellnessliving-classes-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Clients API from WellnessLiving — 4 operation(s) for clients.
  name: WellnessLiving Clients API
  slug: wellnessliving-clients-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Locations API from WellnessLiving — 4 operation(s) for locations.
  name: WellnessLiving Locations API
  slug: wellnessliving-locations-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Payments API from WellnessLiving — 4 operation(s) for payments.
  name: WellnessLiving Payments API
  slug: wellnessliving-payments-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Promotions API from WellnessLiving — 4 operation(s) for promotions.
  name: WellnessLiving Promotions API
  slug: wellnessliving-promotions-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Reports API from WellnessLiving — 3 operation(s) for reports.
  name: WellnessLiving Reports API
  slug: wellnessliving-reports-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Reviews API from WellnessLiving — 3 operation(s) for reviews.
  name: WellnessLiving Reviews API
  slug: wellnessliving-reviews-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Rewards API from WellnessLiving — 4 operation(s) for rewards.
  name: WellnessLiving Rewards API
  slug: wellnessliving-rewards-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The Staff API from WellnessLiving — 4 operation(s) for staff.
  name: WellnessLiving Staff API
  slug: wellnessliving-staff-api
- baseURL: https://us.wellnessliving.com
  baseurl_source: declared
  description: The WebSocket API from WellnessLiving — 1 operation(s) for websocket.
  name: WellnessLiving WebSocket API
  slug: wellnessliving-websocket-api
artifact_total: 38
asyncapis:
- description: WellnessLiving's own web and mobile clients (Achieve, Elevate, the backend console) receive live updates - report-generation progress, visit/attendance status changes, and messenger chat messages - ov
  name: WellnessLiving Real-Time Notifications (WebSocket)
  slug: wellnessliving-asyncapi
collections:
- collection_type: open
  name: WellnessLiving Appointments API
  slug: open-wellnessliving-appointments-api
- collection_type: open
  name: WellnessLiving Appointments Authentication API
  slug: open-wellnessliving-authentication-api
- collection_type: open
  name: WellnessLiving Appointments Booking API
  slug: open-wellnessliving-booking-api
- collection_type: open
  name: WellnessLiving Appointments Business API
  slug: open-wellnessliving-business-api
- collection_type: open
  name: WellnessLiving Appointments Catalog API
  slug: open-wellnessliving-catalog-api
- collection_type: open
  name: WellnessLiving Appointments Classes API
  slug: open-wellnessliving-classes-api
- collection_type: open
  name: WellnessLiving Appointments Clients API
  slug: open-wellnessliving-clients-api
- collection_type: open
  name: WellnessLiving Appointments Locations API
  slug: open-wellnessliving-locations-api
- collection_type: open
  name: WellnessLiving Appointments Payments API
  slug: open-wellnessliving-payments-api
- collection_type: open
  name: WellnessLiving Appointments Promotions API
  slug: open-wellnessliving-promotions-api
- collection_type: open
  name: WellnessLiving Appointments Reports API
  slug: open-wellnessliving-reports-api
- collection_type: open
  name: WellnessLiving Appointments Rewards API
  slug: open-wellnessliving-rewards-api
- collection_type: open
  name: WellnessLiving Appointments Staff API
  slug: open-wellnessliving-staff-api
- collection_type: open
  name: WellnessLiving Appointments WebSocket API
  slug: open-wellnessliving-websocket-api
- collection_type: open
  name: WellnessLiving API
  slug: open-wellnessliving
common:
- group: other
  href: https://artifacts.apis.io/wellnessliving/capabilities/wellnessliving-capability-edges.yml
  title: WellnessLiving Business Capability Map
  type: CapabilityMap
  url: capabilities/wellnessliving-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wellnessliving/agentic-access/wellnessliving-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wellnessliving-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wellnessliving/security/wellnessliving-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellnessliving-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wellnessliving/authentication/wellnessliving-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wellnessliving-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wellnessliving
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wellnesslivingsoftware
- group: company
  title: ''
  type: Website
  url: https://www.wellnessliving.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wellnessliving.com/developer-portal/getting-started/introduction/
- group: commercial
  href: https://artifacts.apis.io/wellnessliving/plans/wellnessliving-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wellnessliving-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wellnessliving/rate-limits/wellnessliving-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wellnessliving-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wellnessliving/finops/wellnessliving-finops.yml
  title: ''
  type: FinOps
  url: finops/wellnessliving-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.wellnessliving.com/blog/feed/
created: '2026-07-03'
description: 'WellnessLiving is all-in-one business-management software for fitness studios, gyms, spas, salons, and wellness businesses - scheduling, point of sale, memberships/passes, marketing, and client engagement in one platform, serving over 10 million users worldwide. WellnessLiving publishes a real, extensive RESTful API (324+ JSON-over-HTTPS endpoints across 45+ resource areas as of the 2026-06-20 build) that powers its own Achieve client app and Elevate staff app - documented in an official public OpenAPI specification (github.com/wellnessliving/openapi) and public PHP/JavaScript SDKs (wl-sdk, wl-sdk-js) - but the API itself is partner-gated: access requires contacting a WellnessLiving Account Executive or Support, completing an API Access Questionnaire, and signing an NDA and API Agreement before the Integrations Team issues application credentials for staging and production. Core resources cover clients/members, classes and schedules, one-on-one appointments, the shared booking/checkout
  wizard, memberships and passes (Purchase Options), staff, locations, business configuration, retail sales/catalog, payments (the Thoth payment microservice), authentication, rewards/loyalty, reviews, reporting, and a channel-based real-time WebSocket notification layer.'
finops:
- has_sources: true
  method: generated
  name: WellnessLiving Finops
  primary_unit: ''
  service_category: Business Applications and SaaS
  slug: wellnessliving-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wellnessliving.png
layout: provider
modified: '2026-07-03'
name: WellnessLiving
nav: Providers
network: true
overview: 'WellnessLiving publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Appointments API, Authentication API, Booking API, and 12 more. Tagged areas include Fitness, Wellness, Spa, Business Management, and Scheduling.


  The WellnessLiving catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  WellnessLiving''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: WellnessLiving Plans Pricing
  plan_count: 4
  slug: wellnessliving-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: WellnessLiving Rate Limits
  slug: wellnessliving-rate-limits
rules:
- authorship: generated
  effective_rule_count: 29
  extends:
  - spectral:asyncapi
  name: WellnessLiving — asyncapi rules
  rule_count: 2
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 1
  slug: wellnessliving-asyncapi-spectral-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 32.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.78
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 57.6
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/wellnessliving/wellnessliving-2026-08-17T082912.png
security:
- kind: authentication
  name: WellnessLiving Authentication
  slug: wellnessliving-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WellnessLiving Domain Security
  slug: wellnessliving-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wellnessliving
tags:
- Fitness
- Wellness
- Spa
- Business Management
- Scheduling
- Membership
- Point-of-Sale
- Real-Time
website: https://www.wellnessliving.com/
---
