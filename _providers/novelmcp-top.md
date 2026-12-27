---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/novelmcp-top/plans/novelmcp-top-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novelmcp-top-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/novelmcp-top/a2a/novelmcp-top-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/novelmcp-top-a2a.yml
- group: other
  href: https://artifacts.apis.io/novelmcp-top/hosts/novelmcp-top-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novelmcp-top-hosts.yml
- group: auth
  href: https://artifacts.apis.io/novelmcp-top/security/novelmcp-top-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novelmcp-top-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novelmcp.top/
- group: docs
  title: ''
  type: Documentation
  url: https://novelmcp.top/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://novelmcp.top/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://novelmcp.top/guide.html
- group: commercial
  title: ''
  type: Pricing
  url: https://novelmcp.top/pricing.html
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found; only an MCP event-stream endpoint is available.
  evidence:
  - status: 200
    url: https://novelmcp.top/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Novel Factory MCP（novelmcp.top）是面向中文网文的中文网文写作系统：36 个 MCP 工具一个聚合，Cherry Studio 复制 JSON 一键接入，BYOK 零密钥，从大纲到正文到 KD 导出全自动。全免费，区别于英文 The Novel Factory 与其他 novel-mcp 开源项目。
image: https://novelmcp.top/assets/images/og-index.png
layout: provider
modified: '2026-11-19'
name: Novel Factory MCP
nav: Providers
network: true
overview: 'Novel Factory MCP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Writing, Chinese, MCP, Tools, and Free.


  Novel Factory MCP''s developer surface includes documentation, API reference, getting-started guide, pricing, and 5 more developer resources.'
plans:
- name: Novel Factory MCP Plans Pricing
  plan_count: 1
  slug: novelmcp-top-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.4
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novel Factory MCP Domain Security
  slug: novelmcp-top-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: novelmcp-top
tags:
- Writing
- Chinese
- MCP
- Tools
- Free
website: https://novelmcp.top/
---
