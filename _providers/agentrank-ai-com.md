---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for AgentRank providing search, lookup, and ranking of MCP servers and tools. Documentation at https://agentrank-ai.com/docs/api.
  name: AgentRank API
  slug: agentrank-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/agentrank-ai-com/rate-limits/agentrank-ai-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentrank-ai-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentrank-ai-com/plans/agentrank-ai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentrank-ai-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agentrank-ai-com/changelog/agentrank-ai-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentrank-ai-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentrank-ai-com/conventions/agentrank-ai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentrank-ai-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/agentrank-ai-com/llms/agentrank-ai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentrank-ai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentrank-ai-com/mcp/agentrank-ai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentrank-ai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentrank-ai-com/well-known/agentrank-ai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentrank-ai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentrank-ai-com/hosts/agentrank-ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentrank-ai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentrank-ai-com/vendors/agentrank-ai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentrank-ai-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://agentrank-ai.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://agentrank-ai.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://agentrank-ai.com/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://agentrank-ai.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://agentrank-ai.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://agentrank-ai.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/agentrank-ai-com/security/agentrank-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentrank-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentrank-ai.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentrank-ai.com/.well-known/skills/index.json
coverage:
  checked: '2026-11-01'
  detail: API documentation is served as HTML with no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://agentrank-ai.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AgentRank provides a leaderboard and ranking of MCP (Machine-Callable-Protocol) servers, tools, and agents. It aggregates popularity signals, usage metrics, and community contributions to help developers discover and integrate top AI agents and tools. The platform offers daily updates, detailed tool profiles, pricing information, and a blog covering ecosystem trends and news.
image: https://agentrank-ai.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at agentrank-ai.com.
  name: AgentRank MCP Server
  slug: agentrank-ai-com-mcp-yml
modified: '2026-11-01'
name: AgentRank
nav: Providers
network: true
overview: 'AgentRank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Rankings, Tools, Marketplace, and Analytics.


  AgentRank''s developer surface includes changelog, pricing, documentation, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: AgentRank Plans Pricing
  plan_count: 4
  slug: agentrank-ai-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: AgentRank Rate Limits
  slug: agentrank-ai-com-rate-limits
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 23.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 68.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentrank-ai-com/agentrank-ai-com-2026-12-08T091809.png
security:
- kind: domain-security
  name: AgentRank Domain Security
  slug: agentrank-ai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentrank-ai-com
tags:
- Artificial Intelligence
- Rankings
- Tools
- Marketplace
- Analytics
website: https://agentrank-ai.com/
---
