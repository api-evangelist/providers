---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 16.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/taskwind-ai/plans/taskwind-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/taskwind-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/taskwind-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/taskwind-ai/authentication/taskwind-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taskwind-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/taskwind-ai/llms/taskwind-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taskwind-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/taskwind-ai/well-known/taskwind-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taskwind-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/taskwind-ai/hosts/taskwind-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taskwind-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/taskwind-ai/vendors/taskwind-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taskwind-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taskwind.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taskwind.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://dashboard.taskwind.ai/login
- group: company
  title: ''
  type: Blog
  url: https://taskwind.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://taskwind.ai/hermes-mcp
- group: auth
  href: https://artifacts.apis.io/taskwind-ai/security/taskwind-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskwind-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taskwind.ai
- group: docs
  title: ''
  type: Documentation
  url: https://taskwind.ai/docs
coverage:
  checked: '2026-12-08'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://taskwind.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-08'
description: Taskwind provides a hosted social media MCP server and REST API that connects AI assistants like Claude, ChatGPT, and Grok to major platforms such as Instagram, LinkedIn, X, Threads, TikTok, YouTube, Facebook, and Telegram. Users can publish, schedule, and manage posts, comments, and direct messages through plain‑language requests. The service offers read‑only and read‑write modes, tiered pricing for creators and agencies, and a free 7‑day trial. Documentation, pricing, and support are available online.
image: https://taskwind.ai/og.png
layout: provider
modified: '2026-12-08'
name: Taskwind
nav: Providers
network: true
overview: 'Taskwind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, MCP Server, and REST API.


  Taskwind''s developer surface includes authentication, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
plans:
- name: Taskwind Plans Pricing
  plan_count: 2
  slug: taskwind-ai-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 21.7
  provenance:
    mcp: derived
    skills: unknown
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
- kind: authentication
  name: Taskwind Authentication
  slug: taskwind-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Taskwind Domain Security
  slug: taskwind-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: taskwind-ai
tags:
- Social Media
- MCP Server
- REST API
website: https://taskwind.ai
---
