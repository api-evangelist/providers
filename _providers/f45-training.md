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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/f45-training/llms/f45-training-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/f45-training-llms.txt
- group: other
  href: https://artifacts.apis.io/f45-training/hosts/f45-training-hosts.yml
  title: ''
  type: Hosts
  url: hosts/f45-training-hosts.yml
- group: other
  href: https://artifacts.apis.io/f45-training/vendors/f45-training-vendors.yml
  title: ''
  type: Vendors
  url: vendors/f45-training-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://f45training.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://f45training.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://f45training.com/blog/
- group: auth
  href: https://artifacts.apis.io/f45-training/security/f45-training-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/f45-training-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://f45training.com/
coverage:
  checked: '2026-12-01'
  detail: The provider's website returns a JavaScript shell with no machine‑readable documentation.
  evidence:
  - status: 200
    url: https://f45training.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: F45 Training is a global fitness community specializing in innovative, high‑intensity group workouts that are fast, fun, and results‑driven. It offers a variety of workout styles—including cardio, resistance, hybrid, recovery, HYROX, PEAK500, Lionheart, and the F45 Challenge—delivered in studios worldwide. Members benefit from a vast content library of thousands of unique training movements, a supportive group environment, and flexible class schedules, all aimed at helping individuals achieve their health and fitness goals.
image: https://cdn.f45training.com/web-v2/uploads/2026/04/01053033/Untitled-design-2026-04-02T110204.155.jpg
layout: provider
modified: '2026-12-01'
name: F45 Training
nav: Providers
network: true
overview: 'F45 Training is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Group Workouts, Health, Wellness, and Global.


  F45 Training''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 8.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: F45 Training Domain Security
  slug: f45-training-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: f45-training
tags:
- Fitness
- Group Workouts
- Health
- Wellness
- Global
website: https://f45training.com/
---
