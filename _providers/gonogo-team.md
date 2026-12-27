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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gonogo-team/plans/gonogo-team-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gonogo-team-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gonogo-team/llms/gonogo-team-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gonogo-team-llms.txt
- group: agent
  href: https://artifacts.apis.io/gonogo-team/well-known/gonogo-team-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gonogo-team-well-known.yml
- group: other
  href: https://artifacts.apis.io/gonogo-team/hosts/gonogo-team-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gonogo-team-hosts.yml
- group: other
  href: https://artifacts.apis.io/gonogo-team/vendors/gonogo-team-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gonogo-team-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://gonogo.team/support
- group: commercial
  title: ''
  type: Pricing
  url: https://gonogo.team/pricing
- group: start
  title: ''
  type: Login
  url: https://gonogo.team/login
- group: auth
  href: https://artifacts.apis.io/gonogo-team/security/gonogo-team-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gonogo-team-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gonogo.team/
- group: docs
  title: ''
  type: Documentation
  url: https://gonogo.team/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gonogo.team/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gonogo.team/terms
- group: company
  title: ''
  type: Blog
  url: https://gonogo.team/blog
coverage:
  checked: '2026-11-10'
  detail: No machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC contracts were found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.gonogo.team/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GoNoGo provides an AI‑powered startup validation platform that lets founders pitch their idea to a voice‑first AI consultant named Alex. In a 15‑minute conversation the AI pushes back, conducts web research, checks buyers and claims, and delivers a clear GO or NO‑GO verdict. The service is free, integrates market analysis, competitor insights, synthetic focus groups, and daily AI digests to help entrepreneurs quickly assess viability.
image: https://gonogo.team/og-image.png
layout: provider
modified: '2026-11-10'
name: GoNoGo
nav: Providers
network: true
overview: 'GoNoGo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Startups, Validation, Voice, and Free.


  GoNoGo''s developer surface includes support, pricing, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: GoNoGo Plans Pricing
  plan_count: 4
  slug: gonogo-team-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.46
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gonogo-team/gonogo-team-2026-12-08T212915.png
security:
- kind: domain-security
  name: GoNoGo Domain Security
  slug: gonogo-team-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gonogo-team
tags:
- Artificial Intelligence
- Startups
- Validation
- Voice
- Free
website: https://gonogo.team/
---
