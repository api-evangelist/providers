---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Gym Plus provides a workout tracking and AI coaching API.
  name: Gym Plus API
  slug: gym-plus-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gym-plus/llms/gym-plus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gym-plus-llms.txt
- group: agent
  href: https://artifacts.apis.io/gym-plus/well-known/gym-plus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gym-plus-well-known.yml
- group: other
  href: https://artifacts.apis.io/gym-plus/hosts/gym-plus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gym-plus-hosts.yml
- group: other
  href: https://artifacts.apis.io/gym-plus/vendors/gym-plus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gym-plus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gym.plus/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gym.plus/privacy
- group: start
  title: ''
  type: Login
  url: https://gym.plus/auth/login
- group: company
  title: ''
  type: Blog
  url: https://gym.plus/blog
- group: auth
  href: https://artifacts.apis.io/gym-plus/security/gym-plus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gym-plus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gym.plus/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://gym.plus/api/mcp
  - status: 200
    url: https://gym.plus/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: Gym Plus provides an AI‑powered workout tracker that lets users create personalized workout plans, log sets, reps and weight, and view progress over time. The service runs in a web browser with no download required and is aimed at beginners, regular gym‑goers, and lifters focused on strength or hypertrophy who want structured plans and fast logging.
image: https://gym.plus/og/default.png
layout: provider
modified: '2026-11-10'
name: Gym Plus
nav: Providers
network: true
overview: 'Gym Plus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Workout Tracker, Browser‑Based App, and Strength Training.


  Gym Plus'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gym-plus/gym-plus-2026-12-08T213642.png
security:
- kind: domain-security
  name: Gym Plus Domain Security
  slug: gym-plus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gym-plus
tags:
- Workout Tracker
- Browser‑Based App
- Strength Training
website: https://gym.plus/
---
