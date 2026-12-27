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
- description: API for Moveat platform providing client check‑ins, diet plans and coaching tools.
  name: Moveat API
  slug: moveat-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://wemoveat.app/en/blog/pricing-your-coaching-offer-know-what-your-time-and-expertise-are-worth
- group: agent
  href: https://artifacts.apis.io/wemoveat-app/llms/wemoveat-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wemoveat-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/wemoveat-app/well-known/wemoveat-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wemoveat-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/wemoveat-app/hosts/wemoveat-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wemoveat-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/wemoveat-app/vendors/wemoveat-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wemoveat-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://wemoveat.app/en/login
- group: auth
  href: https://artifacts.apis.io/wemoveat-app/security/wemoveat-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wemoveat-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wemoveat.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wemoveat.app/en/
- group: docs
  title: ''
  type: Documentation
  url: https://wemoveat.app/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://wemoveat.app/en/
- group: company
  title: ''
  type: Blog
  url: https://wemoveat.app/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wemoveat.app/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wemoveat.app/en/privacy
coverage:
  checked: '2026-11-28'
  detail: API reference page https://wemoveat.app/en/api returns 404 and no machine‑readable spec is available.
  evidence:
  - status: 404
    url: https://wemoveat.app/en/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Moveat provides client check‑ins and diet plan management tools for fitness coaches and nutritionists. The platform centralises weight, measurements, photos and diet plans, replacing WhatsApp and spreadsheets. Coaches can invite clients via email, track progress, and generate meal plans with automatic macro calculations. Free for up to two clients with optional paid plans for larger practices. The service integrates with ChatGPT and offers a web‑based interface without requiring app installations.
image: https://wemoveat.app/en/opengraph-image?7149f4db2e0cf52d
layout: provider
modified: '2026-11-28'
name: Moveat
nav: Providers
network: true
overview: 'Moveat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Coaching, Health Tech, Software-as-a-Service, and Nutrition.


  Moveat''s developer surface includes pricing, documentation, getting-started guide, engineering blog, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 12.1
      score: 14.0
      weight: 0.15
    base: 20.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.48
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moveat Domain Security
  slug: wemoveat-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wemoveat-app
tags:
- Fitness
- Coaching
- Health Tech
- Software-as-a-Service
- Nutrition
website: https://wemoveat.app/
---
