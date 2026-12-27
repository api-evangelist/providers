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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tattle describes an open, REST-based API and an API-first design ("Modern REST APIs with comprehensive documentation for custom integrations") enabling two-way data synchronization with restaurant POS
  name: Tattle Open API
  slug: rest-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/tattle/security/tattle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tattle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://get.tattleapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://get.tattleapp.com/integrations/
- group: start
  title: ''
  type: Login
  url: https://gettattle.com/dashboard
- group: commercial
  title: ''
  type: Pricing
  url: https://get.tattleapp.com/pricing/
- group: build
  title: ''
  type: Integrations
  url: https://get.tattleapp.com/integrations/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/gettattle
- group: operate
  title: ''
  type: Support
  url: https://get.tattleapp.com/resources/faq/
- group: company
  title: ''
  type: Blog
  url: https://get.tattleapp.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gettattle
- group: other
  title: ''
  type: X
  url: https://x.com/gettattle
- group: commercial
  href: https://artifacts.apis.io/tattle/plans/tattle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tattle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tattle/rate-limits/tattle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tattle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tattle/finops/tattle-finops.yml
  title: ''
  type: FinOps
  url: finops/tattle-finops.yml
created: '2026-06-02'
description: Tattle is an AI-powered Customer Experience Improvement (CXI) platform built for hospitality, supporting 220+ restaurant and hospitality brands across 11,000+ locations globally — including Chili's, MOD Pizza, Hooters, Freddy's, Mellow Mushroom, and The Halal Guys. It collects real-time guest feedback at the point of transaction across ordering channels, then turns it into actionable insights with smart analytics, an AI Coach that delivers each general manager monthly action plans tied to their own guest feedback and SOPs, guest-recovery tools, cross-platform review management, and item-level menu performance tracking. Pricing is per location per month, starting at $59/location. Tattle markets an open, REST-based, API-first design and integrates with 34+ restaurant technology platforms across POS, online ordering, loyalty/CRM, and kiosk categories — such as Olo, Toast, PAR Brink, Square, Punchh, Paytronix, Revel, Thanx, and Checkmate. Public, self-service API reference documentation
  is not published; the open API and custom integrations are coordinated through Tattle's integrations team (customersuccess@gettattle.com).
finops:
- has_sources: true
  method: generated
  name: Tattle Finops
  primary_unit: ''
  service_category: Customer Experience / Guest Feedback (SaaS)
  slug: tattle-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tattle.png
layout: provider
modified: '2026-06-03'
name: Tattle
nav: Providers
network: true
overview: 'Tattle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Guest Feedback, Customer Experience, Review Management, and Analytics.


  Tattle''s developer surface includes documentation, pricing, GitHub presence, support, engineering blog, and 9 more developer resources.'
plans:
- name: Tattle Plans Pricing
  plan_count: 6
  slug: tattle-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Tattle Rate Limits
  slug: tattle-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 15.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tattle/tattle-2026-06-20T194928.png
security:
- kind: domain-security
  name: Tattle Domain Security
  slug: tattle-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tattle
tags:
- Restaurant
- Guest Feedback
- Customer Experience
- Review Management
- Analytics
- Integration
website: https://get.tattleapp.com/
---
