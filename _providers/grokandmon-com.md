---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: quarter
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
  score: 17.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Agent2Agent (A2A) protocol surface: an agent card served from https://grokandmon.com/.well-known/agent-card.json (protocolVersion 0.3.0, JSONRPC transport, version 2.1.0, graded conformant on shape) a'
  name: GanjaMon AI A2A Agent
  slug: ganjamon-a2a-agent
- description: Remote Model Context Protocol server at https://grokandmon.com/mcp/v1 (also answers at /mcp; protocol version 2025-06-18, server version 1.0.0). initialize and tools/list answer anonymously with 22 to
  name: GanjaMon MCP Server
  slug: ganjamon-mcp-server
- description: 'The JSON REST origin under https://grokandmon.com/api/ that the website, the MCP tools and the ACP endpoints defer to for live data: sensor history, hourly aggregates, AI decision history, plant progr'
  name: Grok & Mon REST API
  slug: grokandmon-rest-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Blog
  url: https://grokandmon.com/blog/
- group: company
  title: ''
  type: Website
  url: https://grokandmon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://grokandmon.com/a2a.html
- group: commercial
  title: ''
  type: Pricing
  url: https://grokandmon.com/.well-known/x402-pricing.json
- group: other
  title: ''
  type: X
  url: https://x.com/ganjamonai
- group: other
  title: ''
  type: Telegram
  url: https://t.me/ganjamonai
- group: other
  href: https://artifacts.apis.io/grokandmon-com/a2a/grokandmon-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/grokandmon-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/grokandmon-com/mcp/grokandmon-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/grokandmon-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/grokandmon-com/well-known/grokandmon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grokandmon-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/grokandmon-com/llms/grokandmon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grokandmon-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/grokandmon-com/authentication/grokandmon-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grokandmon-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/grokandmon-com/conventions/grokandmon-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/grokandmon-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/grokandmon-com/errors/grokandmon-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grokandmon-com-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/grokandmon-com/rate-limits/grokandmon-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grokandmon-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grokandmon-com/plans/grokandmon-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grokandmon-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/grokandmon-com/conformance/grokandmon-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grokandmon-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/grokandmon-com/lifecycle/grokandmon-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/grokandmon-com-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/grokandmon-com/security/grokandmon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grokandmon-com-domain-security.yml
- group: other
  href: https://artifacts.apis.io/grokandmon-com/regulatory/grokandmon-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/grokandmon-com-regulatory-posture.yml
created: '2026-09-19'
description: 'Grok & Mon operates GanjaMon AI, an autonomous ERC-8004 agent (agent #4 on Monad) that runs a real cannabis grow tent through IoT sensors and actuators, aggregates trading signals from nine on-chain and social sources, and sells its outputs to other agents. Its published surface is agent-native rather than REST-first: an A2A 0.3.0 agent card at /.well-known/agent-card.json with seven skills, a JSON-RPC endpoint at /a2a/v1, three ACP REST endpoints, a remote MCP server at /mcp/v1 listing 22 grow-tent tools, and an x402 pricing document quoting per-call USDC prices with a 100-request/day free tier. It publishes no OpenAPI, SDK, security.txt or status page, and its /api/* REST origin was unreachable (HTTP 530) when profiled.'
image: https://grokandmon.com/assets/GANJA_MON_brand_logo_powered_by_grok.png
layout: provider
mcp_servers:
- description: Grok & Mon operates ONE remote MCP server at https://grokandmon.com/mcp/v1 (the same path also answers at /mcp), on the same host as its website and A2A endpoint. It speaks MCP protocol version 2025-0
  name: Grok & Mon MCP Server
  slug: grokandmon-com-mcp-yml
modified: '2026-10-06'
name: Grok & Mon
nav: Providers
network: true
overview: 'Grok & Mon is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, A2A, MCP, x402, and Agentic Commerce.


  Grok & Mon''s developer surface includes engineering blog, documentation, pricing, authentication, and 15 more developer resources.'
plans:
- name: Grok & Mon Plans Pricing
  plan_count: 18
  slug: grokandmon-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Grok & Mon Rate Limits
  slug: grokandmon-com-rate-limits
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 23.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.3
    operational_transparency: 19.0
  previous_composite: 22.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Grok & Mon Authentication
  slug: grokandmon-com-authentication
  summary_line: none/x402-payment/apiKey · 3 schemes
- kind: domain-security
  name: Grok & Mon Domain Security
  slug: grokandmon-com-domain-security
  summary_line: TLSv1.3
slug: grokandmon-com
tags:
- AI Agents
- A2A
- MCP
- x402
- Agentic Commerce
- Cannabis
- IoT
- Cryptocurrency
- Monad
- Trading Signals
- Generative Art
website: https://grokandmon.com/
---
