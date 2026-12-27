---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
- description: API for RankReactorAI as documented at https://www.rankreactor.ai/docs
  name: RankReactorAI API
  slug: rankreactorai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/rankreactor-ai/plans/rankreactor-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankreactor-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rankreactor-ai/well-known/rankreactor-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rankreactor-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rankreactor-ai/hosts/rankreactor-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankreactor-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rankreactor-ai/vendors/rankreactor-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rankreactor-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rankreactor.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rankreactor.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rankreactor.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.rankreactor.ai/login
- group: company
  title: ''
  type: Blog
  url: https://blog.rankreactor.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rankreactor.ai/docs
- group: auth
  href: https://artifacts.apis.io/rankreactor-ai/security/rankreactor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankreactor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rankreactor.ai/
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.rankreactor.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: RankReactorAI provides an AI‑powered SEO growth engine for businesses, automatically generating on‑brand content, videos and buyer‑intent pages to boost organic traffic and revenue. The platform reads live sites, creates SEO‑optimized articles, UGC videos, and buyer‑radar leads, offering free and paid plans with metrics refresh, content generation, and analytics to help companies scale without agencies or dev teams.
image: https://www.rankreactor.ai/og-image.jpg
layout: provider
modified: '2026-11-22'
name: RankReactorAI
nav: Providers
network: true
overview: 'RankReactorAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, B2B SaaS, and Growth Engine.


  RankReactorAI''s developer surface includes pricing, engineering blog, getting-started guide, and 9 more developer resources.'
plans:
- name: RankReactorAI Plans Pricing
  plan_count: 4
  slug: rankreactor-ai-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.81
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
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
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
security:
- kind: domain-security
  name: RankReactorAI Domain Security
  slug: rankreactor-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rankreactor-ai
tags:
- SEO
- Artificial Intelligence
- B2B SaaS
- Growth Engine
website: https://rankreactor.ai/
---
