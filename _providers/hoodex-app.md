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
- description: Developer portal providing API documentation and reference for HoodEx services.
  name: HoodEx API
  slug: hoodex-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hoodex-app/plans/hoodex-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hoodex-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hoodex-app/llms/hoodex-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hoodex-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/hoodex-app/well-known/hoodex-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hoodex-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/hoodex-app/hosts/hoodex-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hoodex-app-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://hoodex.app/help
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hoodex.app/developers
- group: auth
  href: https://artifacts.apis.io/hoodex-app/security/hoodex-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoodex-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hoodex.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://hoodex.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://hoodex.app/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hoodex.app/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://hoodex.app/mcp
  - status: 200
    url: https://hoodex.app/
  reason: partner-login
  state: gated
created: '2026-11-11'
description: HoodEx provides AI‑powered neighborhood analysis, delivering deep insights into any address worldwide using satellite imagery, real‑world data, and machine learning. Users can explore the character of neighborhoods, score locations on nature, society, networks, and more, helping relocation consultants, real‑estate professionals, and individuals make informed decisions.
image: https://hoodex.app/og-preview.jpg
layout: provider
modified: '2026-11-11'
name: HoodEx
nav: Providers
network: true
overview: 'HoodEx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Neighborhood, Artificial Intelligence, Real Estate, Relocation, and Data.


  HoodEx''s developer surface includes support, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: HoodEx Plans Pricing
  plan_count: 3
  slug: hoodex-app-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 18.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.63
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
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
  previous_composite: 17.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hoodex-app/hoodex-app-2026-12-08T215012.png
security:
- kind: domain-security
  name: HoodEx Domain Security
  slug: hoodex-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hoodex-app
tags:
- Neighborhood
- Artificial Intelligence
- Real Estate
- Relocation
- Data
website: https://hoodex.app/
---
