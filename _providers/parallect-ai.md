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
- description: API reference for Parallect AI platform
  name: Parallect API
  slug: parallect-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/parallect-ai/plans/parallect-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parallect-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/parallect-ai/llms/parallect-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parallect-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/parallect-ai/well-known/parallect-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parallect-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/parallect-ai/hosts/parallect-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parallect-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/parallect-ai/vendors/parallect-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parallect-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parallect
- group: auth
  href: https://artifacts.apis.io/parallect-ai/security/parallect-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallect-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parallect.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://parallect.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://parallect.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://parallect.ai/docs/api/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://parallect.ai/docs/getting-started/your-first-research
- group: operate
  title: ''
  type: Support
  url: https://parallect.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://parallect.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://parallect.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://parallect.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parallect.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parallect.ai/privacy
created: '2026-11-20'
description: Parallect is an AI research orchestration platform that queries multiple large language model providers, cross‑references their answers, and delivers a single, cited report. It emphasizes transparency, open pricing, and user‑controlled data, offering pay‑per‑job pricing, privacy guarantees, and tools for developers and enterprises to obtain reliable, multi‑model insights.
image: https://parallect.ai/site-og
layout: provider
modified: '2026-11-20'
name: Parallect
nav: Providers
network: true
overview: 'Parallect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Research, Orchestration, Transparency, and Pricing.


  Parallect''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 11 more developer resources.'
plans:
- name: Parallect Plans Pricing
  plan_count: 3
  slug: parallect-ai-plans-pricing
random_paper: 39
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 28.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.08
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.1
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
  name: Parallect Domain Security
  slug: parallect-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: parallect-ai
tags:
- Artificial Intelligence
- Research
- Orchestration
- Transparency
- Pricing
website: https://parallect.ai/
---
