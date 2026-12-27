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
    event_surface_described: documented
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
  score: 15.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/motiblog-ai/plans/motiblog-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motiblog-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/motiblog-ai/llms/motiblog-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motiblog-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/motiblog-ai/well-known/motiblog-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/motiblog-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/motiblog-ai/hosts/motiblog-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/motiblog-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/motiblog-ai/vendors/motiblog-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/motiblog-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://motiblog.ai/integrations/webhook
- group: start
  title: ''
  type: Login
  url: https://motiblog.ai/login
- group: auth
  href: https://artifacts.apis.io/motiblog-ai/security/motiblog-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motiblog-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motiblog.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://motiblog.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://motiblog.ai/use-cases/developers
- group: operate
  title: ''
  type: Support
  url: https://motiblog.ai/support
- group: company
  title: ''
  type: Blog
  url: https://motiblog.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motiblog.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motiblog.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://motiblog.ai/pricing
coverage:
  checked: '2026-11-18'
  detail: API reference page returns a JavaScript-rendered shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://api.motiblog.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MotiBlog provides an AI‑driven SEO automation platform that creates, optimizes, and publishes blog content for websites. Agents can configure projects, generate keyword plans, write articles, and publish them, while the system continuously monitors search console results to refine strategy. The service supports integrations with popular site builders and offers free and paid plans for agents and agencies.
image: https://motiblog.ai/og.png
layout: provider
modified: '2026-11-18'
name: MotiBlog
nav: Providers
network: true
overview: 'MotiBlog is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Automation, Content, and Marketing.


  MotiBlog''s developer surface includes getting-started guide, support, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: MotiBlog Plans Pricing
  plan_count: 3
  slug: motiblog-ai-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 24.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.23
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
  provenance:
    mcp: derived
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
  name: MotiBlog Domain Security
  slug: motiblog-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: motiblog-ai
tags:
- Artificial Intelligence
- SEO
- Automation
- Content
- Marketing
website: https://motiblog.ai/
---
