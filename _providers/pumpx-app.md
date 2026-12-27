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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PumpX does not expose a public API; no developer program is available.
  name: PumpX API
  slug: pumpx-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pumpx-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/pumpx-app/hosts/pumpx-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pumpx-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pumpx-app/vendors/pumpx-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pumpx-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pumpx-app/security/pumpx-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pumpx-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pumpx.app/
- group: company
  title: ''
  type: Blog
  url: https://pumpx.app/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pumpx.app/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pumpx.app/terms-and-conditions/
- group: operate
  title: ''
  type: Contact
  url: https://pumpx.app/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://pumpx.app/
coverage:
  checked: '2026-11-22'
  detail: PumpX provides no public API or developer program, only a consumer mobile app.
  evidence:
  - status: 200
    url: https://pumpx.app/
  - status: 200
    url: https://pumpx.app/terms-and-conditions/
  reason: no-developer-program
  state: none
created: '2026-11-22'
description: PumpX is an AI‑powered strength coaching and gamified workout tracking app that helps lifters log sets, earn experience points, and receive daily personalized insights. The platform offers real‑time analytics, plateau detection, and program‑generated workouts, all wrapped in a social competition layer where users level up a virtual Pumposaur. Featured in Men’s Health and ranked in the App Store Fitness Top 50, PumpX aims to make strength training smarter and more engaging for both beginners and seasoned athletes.
image: https://pumpx.app/wp-content/uploads/2022/12/cropped-pumpx-app-logo.png
layout: provider
modified: '2026-11-22'
name: PumpX
nav: Providers
network: true
overview: 'PumpX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Strength Training, AI Coaching, Workout Tracker, and Health App.


  PumpX''s developer surface includes engineering blog, pricing, and 8 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PumpX Domain Security
  slug: pumpx-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pumpx-app
tags:
- Fitness
- Strength Training
- AI Coaching
- Workout Tracker
- Health App
website: https://pumpx.app/
---
