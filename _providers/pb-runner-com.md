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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PB-Runner provides an AI‑powered running coach service. The public documentation is at the Getting Started guide.
  name: PB-Runner API
  slug: pb-runner-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pb-runner-com/plans/pb-runner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pb-runner-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pb-runner-com/llms/pb-runner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pb-runner-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pb-runner-com/well-known/pb-runner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pb-runner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pb-runner-com/hosts/pb-runner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pb-runner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pb-runner-com/vendors/pb-runner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pb-runner-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pb-runner.com/terms
- group: operate
  title: ''
  type: Support
  url: https://pb-runner.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pb-runner.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pb-runner.com/plans
- group: start
  title: ''
  type: Login
  url: https://pb-runner.com/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://pb-runner.com/guide
- group: auth
  href: https://artifacts.apis.io/pb-runner-com/security/pb-runner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pb-runner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pb-runner.com/
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://pb-runner.com/guide
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: PB-Runner is an AI-powered running coach app that integrates with ChatGPT, Claude, Apple Watch, and Garmin devices. It provides personalized training plans, audio and haptic cues, and analytics dashboards. Users can connect their health data from Apple Health or Garmin, and optionally link AI models to generate custom coaching. The service offers a free tier with basic features and subscription plans for advanced guided sessions. PB-Runner is developed by Bunker 47 LTD, registered in England and Wales.
image: https://pb-runner.com/og.png
layout: provider
modified: '2026-11-20'
name: PB-Runner
nav: Providers
network: true
overview: 'PB-Runner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Running, Artificial Intelligence, Health, Fitness, and Coaching.


  PB-Runner''s developer surface includes support, pricing, getting-started guide, and 10 more developer resources.'
plans:
- name: PB-Runner Plans Pricing
  plan_count: 6
  slug: pb-runner-com-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.08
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
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PB-Runner Domain Security
  slug: pb-runner-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pb-runner-com
tags:
- Running
- Artificial Intelligence
- Health
- Fitness
- Coaching
website: https://pb-runner.com/
---
