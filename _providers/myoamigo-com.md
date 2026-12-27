---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for MyoAmigo fitness platform, documented at the guides page.
  name: MyoAmigo API
  slug: myoamigo-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/myoamigo-com/plans/myoamigo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myoamigo-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/myoamigo-com/llms/myoamigo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myoamigo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/myoamigo-com/well-known/myoamigo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myoamigo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/myoamigo-com/hosts/myoamigo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myoamigo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myoamigo-com/vendors/myoamigo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myoamigo-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.myoamigo.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.myoamigo.com/guides
- group: auth
  href: https://artifacts.apis.io/myoamigo-com/security/myoamigo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myoamigo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.myoamigo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.myoamigo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.myoamigo.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.myoamigo.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myoamigo.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myoamigo.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://myoamigo.com/mcp
  - status: 401
    url: https://api.myoamigo.com/mcp
  - status: 401
    url: https://api.myoamigo.com/v1/graphql
  - status: 200
    url: https://myoamigo.com/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: MyoAmigo is an AI‑powered workout tracking platform that logs lifts from your phone, smartwatch or web app, offering offline functionality, personalized coaching, and integration with voice assistants. Users can view training history, receive AI‑generated workout plans, and track progress across devices without ads or trackers. The service includes features like exercise libraries, AI coach, and support for multiple languages.
image: https://www.myoamigo.com/og.png
layout: provider
modified: '2026-11-18'
name: MyoAmigo
nav: Providers
network: true
overview: 'MyoAmigo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Artificial Intelligence, Workouts, Tracking, and Health.


  MyoAmigo''s developer surface includes documentation, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: MyoAmigo Plans Pricing
  plan_count: 4
  slug: myoamigo-com-plans-pricing
random_paper: 30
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
    artifact_dirs: 10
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
  name: MyoAmigo Domain Security
  slug: myoamigo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myoamigo-com
tags:
- Fitness
- Artificial Intelligence
- Workouts
- Tracking
- Health
website: https://www.myoamigo.com/
---
