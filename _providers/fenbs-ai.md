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
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: fenbs docs — kanban boards, tasks, roles and AI assistants
  name: fenbs API
  slug: fenbs-api
- description: 'fenbs API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: fenbs API
  slug: fenbs-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/fenbs-ai/plans/fenbs-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fenbs-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fenbs-ai/rules/fenbs-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fenbs-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fenbs-ai/vocabulary/fenbs-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fenbs-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fenbs-ai/conformance/fenbs-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fenbs-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fenbs-ai/llms/fenbs-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fenbs-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/fenbs-ai/well-known/fenbs-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fenbs-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fenbs-ai/hosts/fenbs-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fenbs-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fenbs-ai/vendors/fenbs-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fenbs-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fenbs.ai/terms-and-conditions
- group: start
  title: ''
  type: Login
  url: https://fenbs.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fenbs.ai/for/developers
- group: auth
  href: https://artifacts.apis.io/fenbs-ai/security/fenbs-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fenbs-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fenbs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://fenbs.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://fenbs.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://fenbs.ai/blog
coverage:
  checked: '2026-11-07'
  detail: Documentation pages are JavaScript-rendered single-page apps, no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://fenbs.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: Switch AI models and keep your work. fenbs holds your tasks, decisions and where you left off. Free for up to 5 people and 50 open tasks. fenbs is the second brain for your AI work, providing a collaborative kanban board and AI assistant integration.
image: https://fenbs.ai/og.png
layout: provider
modified: '2026-11-07'
name: fenbs
nav: Providers
network: true
overview: 'fenbs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Project Management, Kanban, and Productivity.


  The fenbs catalog on APIs.io includes 1 Spectral governance ruleset.


  fenbs'' developer surface includes documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: fenbs Plans Pricing
  plan_count: 5
  slug: fenbs-ai-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: fenbs API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: fenbs-ai-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    base: 26.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.7
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: fenbs Domain Security
  slug: fenbs-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fenbs-ai
tags:
- Artificial Intelligence
- Collaboration
- Project Management
- Kanban
- Productivity
website: https://fenbs.ai/
---
