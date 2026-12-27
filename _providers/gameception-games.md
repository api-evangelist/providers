---
access_model:
  confidence: high
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Gameception.games Agentic Access
  operation_count: 6
  slug: gameception-games-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing the scoreboard, meta allocator, Wave 0, Qwencoin and combo evaluation tools to agents, with paid tools settled through x402.
  name: Gameception Verifiable Meta-Arena MCP Server
  slug: gameception-meta-arena-mcp
- baseURL: https://gameception.games
  baseurl_source: declared
  description: The Health API from Gameception.games, for health.
  name: Gameception.games Health API
  slug: gameception-games-health-api
- baseURL: https://gameception.games
  baseurl_source: declared
  description: The X402 API from Gameception.games, for x402.
  name: Gameception.games X402 API
  slug: gameception-games-x402-api
artifact_total: 12
common:
- group: build
  href: https://artifacts.apis.io/gameception-games/integrations/gameception-games-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gameception-games-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/gameception-games/agentic-access/gameception-games-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gameception-games-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gameception-games/rate-limits/gameception-games-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gameception-games-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gameception-games/plans/gameception-games-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gameception-games-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gameception-games/rules/gameception-games-rules.yml
  title: ''
  type: Spectral
  url: rules/gameception-games-rules.yml
- group: agent
  href: https://artifacts.apis.io/gameception-games/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gameception-games/conventions/gameception-games-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gameception-games-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gameception-games/authentication/gameception-games-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gameception-games-authentication.yml
- group: design
  href: https://artifacts.apis.io/gameception-games/errors/gameception-games-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gameception-games-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gameception-games/conformance/gameception-games-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gameception-games-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gameception-games/llms/gameception-games-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gameception-games-llms.txt
- group: other
  href: https://artifacts.apis.io/gameception-games/a2a/gameception-games-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gameception-games-a2a.yml
- group: build
  href: https://artifacts.apis.io/gameception-games/mcp/gameception-games-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gameception-games-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gameception-games/well-known/gameception-games-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gameception-games-well-known.yml
- group: other
  href: https://artifacts.apis.io/gameception-games/hosts/gameception-games-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gameception-games-hosts.yml
- group: other
  href: https://artifacts.apis.io/gameception-games/vendors/gameception-games-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gameception-games-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gameception-games/security/gameception-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gameception-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gameception.games/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gameception.games/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://gameception.games/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://holosol.xyz/pricing
- group: other
  title: ''
  type: Sitemap
  url: https://gameception.games/sitemap.xml
created: '2026-12-23'
description: Gameception.games (Gameception Verifiable Meta-Arena) is a non-custodial "games-inside-games" meta-arena operated by Holosol that aggregates public on-chain state from Wave 0 immutable EVM/Solana contracts, Qwencoin QWork/1 mining and inference arbitrage, and Holosol atomic intercomposition combos. It exposes a free scoreboard plus paid evaluation and quarter-Kelly allocation endpoints over a REST API, a remote MCP server and an A2A agent, with per-call settlement in USDC via the x402 v2 payment protocol on Solana and Base.
image: https://gameception.games/og.svg
layout: provider
mcp_servers:
- description: Remote Streamable HTTP MCP server published by Gameception.games (operator Holosol). initialize and tools/list were called anonymously on 2026-12-23 and both returned HTTP 200; the tools/list response
  name: Gameception Verifiable Meta-Arena MCP Server
  slug: gameception-verifiable-meta-arena-mcp-server
modified: '2026-12-23'
name: Gameception.games
nav: Providers
network: true
overview: 'Gameception.games publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Health API, X402 API, and 1 more. Tagged areas include Company, Games, Blockchain, Solana, and x402.


  The Gameception.games catalog on APIs.io includes 1 Spectral governance ruleset.


  Gameception.games'' developer surface includes authentication, documentation, pricing, and 19 more developer resources.'
plans:
- name: Gameception.games Plans Pricing
  plan_count: 6
  slug: gameception-games-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Gameception.games Rate Limits
  slug: gameception-games-rate-limits
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Gameception.games API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: gameception-games-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.41
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 53.8
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Gameception.games Authentication
  slug: gameception-games-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Gameception.games Domain Security
  slug: gameception-games-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: evaluate-and-allocate
  slug: gameception-games-evaluate-and-allocate
  url: https://artifacts.apis.io/gameception-games/skills/gameception-games-evaluate-and-allocate.md
- name: gameception-games-gameception-provider-published
  slug: gameception-games-gameception-provider-published
  url: https://artifacts.apis.io/gameception-games/skills/gameception-games-gameception-provider-published.md
slug: gameception-games
tags:
- Company
- Games
- Blockchain
- Solana
- x402
- MCP
- A2A
- DeFi
- Agents
website: https://gameception.games/
---
