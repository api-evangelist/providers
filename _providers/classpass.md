---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'ClassPass''s named partner integration API for studios and their scheduling/booking software. Per ClassPass partner-marketing pages and integration-partner help centers (e.g. studio scheduling vendors '
  name: ClassPass Inventory API
  slug: classpass-inventory-api
- description: The client-side application shell served at developers.classpass.com (inspectable without authenticating) declares Redux state entities named cpToken, integratorSettings, specDoc, validationTests, and
  name: ClassPass Partner Certification & Token Portal
  slug: classpass-partner-certification-portal
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/classpass/well-known/classpass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/classpass-well-known.yml
- group: other
  href: https://artifacts.apis.io/classpass/hosts/classpass-hosts.yml
  title: ''
  type: Hosts
  url: hosts/classpass-hosts.yml
- group: build
  href: https://artifacts.apis.io/classpass/integrations/classpass-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/classpass-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/classpass/vendors/classpass-vendors.yml
  title: ''
  type: Vendors
  url: vendors/classpass-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/classpass
- group: company
  title: ''
  type: Blog
  url: https://classpass.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://classpass.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/classpass/security/classpass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/classpass-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://classpass.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/classpass
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.classpass.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.classpass.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.classpass.com/specInfo
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.classpass.com/hc/en-us/articles/360061293531-What-is-ClassPass-s-API-Access-Terms-of-Use
- group: build
  title: ''
  type: BookingIntegrations
  url: https://classpass.com/partners/classpass-booking-integrations
- group: commercial
  href: https://artifacts.apis.io/classpass/plans/classpass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/classpass-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://classpass.com/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://classpass.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://classpass.com/privacy
coverage:
  checked: '2026-12-08'
  detail: The ClassPass partner API documentation is behind an Auth0 login, preventing unauthenticated access to the OpenAPI spec.
  evidence:
  - status: 200
    url: https://developers.classpass.com/specInfo
  reason: auth-required
  state: gated
created: '2026-07-03'
description: ClassPass is a fitness and wellness marketplace that lets consumers book classes, gym visits, and spa/wellness experiences across a network of studios in a single app using a monthly credit subscription. On the supply side, ClassPass runs a partner integration platform - centered on a named "ClassPass Inventory API" - that lets studios and their scheduling/booking software (100+ platforms, including Mindbody, Vagaro, Zen Planner, and Eversports Manager) push live class schedules, availability, and pricing to ClassPass and receive bookings and cancellations back. The partner developer portal at developers.classpass.com requires an approved partner login (Auth0) to view the API specification document and run certification tests; ClassPass does not publish a public, unauthenticated API reference, OpenAPI file, or Postman collection. ClassPass is now part of Playlist, the group formed together with Mindbody and Booker.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/classpass.png
layout: provider
modified: '2026-10-06'
name: ClassPass
nav: Providers
network: true
overview: 'ClassPass is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Wellness, Class Booking, Marketplace, and Studio.


  ClassPass'' developer surface includes engineering blog, documentation, API reference, pricing, and 15 more developer resources.'
plans:
- name: ClassPass Plans Pricing
  plan_count: 2
  slug: classpass-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.99
  coverage:
    artifact_dirs: 12
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 19.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/classpass/classpass-2026-07-25T205520.png
security:
- kind: domain-security
  name: ClassPass Domain Security
  slug: classpass-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: classpass
tags:
- Fitness
- Wellness
- Class Booking
- Marketplace
- Studio
- Gyms
- Scheduling
- Partner API
website: https://classpass.com
---
