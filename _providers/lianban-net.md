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
  band: human-only
  dimensions:
    agent_card: flavored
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A股每日涨停连板复盘公开数据 via MCP (JSON-RPC over streamable-http). Provides daily review, LHB, stock history, trade dates, etc.
  name: Lianban Net MCP API
  slug: lianban-net-mcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lianban-net/llms/lianban-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lianban-net-llms.txt
- group: other
  href: https://artifacts.apis.io/lianban-net/a2a/lianban-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lianban-net-a2a.yml
- group: other
  href: https://artifacts.apis.io/lianban-net/hosts/lianban-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lianban-net-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lianban-net/security/lianban-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lianban-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lianban.net/
- group: company
  title: ''
  type: About
  url: https://lianban.net/about.html
- group: commercial
  title: ''
  type: Pricing
  url: https://lianban.net/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://lianban.net/login.html?src=nav
coverage:
  checked: '2026-11-15'
  detail: The provider offers MCP data but does not publish any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://lianban.net/.well-known/agent-card.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: 连板网是一家专注于A股复盘与选股的互联网平台，提供连板天梯、交割单研究、欧奈尔式RS评级等工具，帮助投资者实时跟踪涨停行情、分析主线趋势，并提供AI对话选股、训练营等增值服务。平台每日更新交易数据，覆盖超过五千只股票，支持多周期回测，致力于为用户提供全面、可验证的复盘数据和决策支持。
image: https://lianban.net/og/brand.png
layout: provider
modified: '2026-11-15'
name: 连板网
nav: Providers
network: true
overview: '连板网 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Stock Market, Data Analytics, Artificial Intelligence, and Investment.


  连板网''s developer surface includes pricing, signup flow, and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lianban-net/lianban-net-2026-12-08T224723.png
security:
- kind: domain-security
  name: 连板网 Domain Security
  slug: lianban-net-domain-security
  summary_line: TLSv1.3
slug: lianban-net
tags:
- Finance
- Stock Market
- Data Analytics
- Artificial Intelligence
- Investment
website: https://lianban.net/
---
