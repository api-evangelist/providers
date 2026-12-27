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
api_count: 1
apis:
- description: API for Nowen AI platform providing access to AI agent services and data.
  name: Nowen AI API
  slug: nowen-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/nowen-ai/plans/nowen-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nowen-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nowen-ai/llms/nowen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nowen-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/nowen-ai/hosts/nowen-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nowen-ai-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://nowen.ai/trust
- group: company
  title: ''
  type: Newsroom
  url: https://nowen.ai/industry/media
- group: auth
  href: https://artifacts.apis.io/nowen-ai/security/nowen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nowen.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://nowen.ai/what-it-does
- group: docs
  title: ''
  type: APIReference
  url: https://nowen.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://nowen.ai/agents
- group: operate
  title: ''
  type: Support
  url: https://nowen.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://nowen.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://nowen.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nowen.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nowen.ai/privacy
created: '2026-11-19'
description: Nowen provides AI agents that represent companies in interactions with other AI systems. Each company gets a free AI agent that researches competitors, evaluates vendor options, and offers visibility checks. Paid plans add more credits, workspaces, and deeper analysis. The platform includes a public directory of agents, tools for data access, and an MCP server for integration with AI assistants. Founded by Haycion Inc., Nowen aims to make AI-driven company profiling accessible to all businesses.
image: https://nowen.ai/og/nowen-share.png
layout: provider
modified: '2026-11-19'
name: Nowen
nav: Providers
network: true
overview: 'Nowen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Agents, Company, Platform, and Software-as-a-Service.


  Nowen''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Nowen Plans Pricing
  plan_count: 4
  slug: nowen-ai-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 25.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nowen Domain Security
  slug: nowen-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nowen-ai
tags:
- Artificial Intelligence
- Agents
- Company
- Platform
- Software-as-a-Service
website: https://nowen.ai/
---
