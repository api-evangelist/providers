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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BookingKoala provides a platform for online bookings, hiring, campaigns and customer dashboards.
  name: BookingKoala API
  slug: bookingkoala-api
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://help.bookingkoala.com/
- group: commercial
  href: https://artifacts.apis.io/bookingkoala/plans/bookingkoala-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bookingkoala-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bookingkoala/hosts/bookingkoala-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bookingkoala-hosts.yml
- group: other
  href: https://artifacts.apis.io/bookingkoala/vendors/bookingkoala-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bookingkoala-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bookingkoala.com/terms-of-use/
- group: start
  title: ''
  type: Login
  url: https://www.bookingkoala.com/login/
- group: auth
  href: https://artifacts.apis.io/bookingkoala/security/bookingkoala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bookingkoala-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bookingkoala.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bookingkoala.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.bookingkoala.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.bookingkoala.com
- group: learn
  title: ''
  type: Learning
  url: https://learn.bookingkoala.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bookingkoala.com/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://start.bookingkoala.com
created: '2026-11-09'
description: BookingKoala provides a service business platform that helps businesses sell more online, hire providers, run campaigns, and manage bookings. The platform offers features like booking forms, hiring modules, campaign tools, and customer dashboards, enabling 24/7 operations and scaling from $10K to $250K revenue.
image: https://www.bookingkoala.com/wp-content/uploads/2022/11/bookingkoala-share.jpg
layout: provider
modified: '2026-11-09'
name: BookingKoala
nav: Providers
network: true
overview: 'BookingKoala is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Service Platform, Booking, Software-as-a-Service, Business, and Automation.


  BookingKoala''s developer surface includes documentation, pricing, engineering blog, getting-started guide, and 10 more developer resources.'
plans:
- name: BookingKoala Plans Pricing
  plan_count: 3
  slug: bookingkoala-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 20.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BookingKoala Domain Security
  slug: bookingkoala-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bookingkoala
tags:
- Service Platform
- Booking
- Software-as-a-Service
- Business
- Automation
website: https://www.bookingkoala.com
---
