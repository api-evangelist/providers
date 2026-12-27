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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/leotraining-app/plans/leotraining-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leotraining-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/leotraining-app/llms/leotraining-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leotraining-app-llms.txt
- group: other
  href: https://artifacts.apis.io/leotraining-app/hosts/leotraining-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leotraining-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/leotraining-app/vendors/leotraining-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leotraining-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leotraining.app/terms
- group: operate
  title: ''
  type: Support
  url: https://leotraining.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leotraining.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://leotraining.app/pricing
- group: start
  title: ''
  type: Login
  url: https://leotraining.app/auth/signin
- group: docs
  title: ''
  type: Documentation
  url: https://leotraining.app/docs
- group: auth
  href: https://artifacts.apis.io/leotraining-app/security/leotraining-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leotraining-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leotraining.app/
coverage:
  checked: '2026-11-15'
  detail: Documentation page is a JavaScript‑rendered SPA with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://leotraining.app/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Leo Training provides an AI-powered personal coach for running, trail, triathlon and cycling. The app reads your training data from platforms like Strava, Suunto, Polar, COROS, Garmin, Apple Health or Health Connect, builds personalized plans, adjusts them weekly, and offers real‑time pacing guidance. It also remembers your conversations to keep motivation high and supports both iOS and Android devices.
image: https://leotraining.app/og/leo-training.png
layout: provider
modified: '2026-11-15'
name: Leo Training
nav: Providers
network: true
overview: 'Leo Training is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Coaching, Running, Cycling, Triathlon, and Subscription.


  Leo Training''s developer surface includes support, pricing, documentation, and 9 more developer resources.'
plans:
- name: Leo Training Plans Pricing
  plan_count: 3
  slug: leotraining-app-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leotraining-app/leotraining-app-2026-12-08T224422.png
security:
- kind: domain-security
  name: Leo Training Domain Security
  slug: leotraining-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leotraining-app
tags:
- Coaching
- Running
- Cycling
- Triathlon
- Subscription
website: https://leotraining.app/
---
