---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: LP Gobbler Agentic Access
  operation_count: 28
  slug: lping-fun-agentic-access
  summary_line: 28 operations · 9 acting
api_count: 3
apis:
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The Build Tx API from LP Gobbler, for build tx.
  name: LP Gobbler Build Tx API
  slug: lping-fun-build-tx-api
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The COMPOSING.md API from LP Gobbler, for composing.md.
  name: LP Gobbler COMPOSING.md API
  slug: lping-fun-composing-md-api
- baseURL: https://lping.fun
  baseurl_source: declared
  description: The game API from LP Gobbler, for game.
  name: LP Gobbler Game API
  slug: lping-fun-game-api
- baseURL: https://lping.fun
  baseurl_source: declared
  description: The games API from LP Gobbler, for games.
  name: LP Gobbler Games API
  slug: lping-fun-games-api
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The Holosol Claim API from LP Gobbler, for holosol claim.
  name: LP Gobbler Holosol Claim API
  slug: lping-fun-holosol-claim-api
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The Llms Full.txt API from LP Gobbler, for llms full.txt.
  name: LP Gobbler Llms Full.txt API
  slug: lping-fun-llms-full-txt-api
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The Mcp API from LP Gobbler, for mcp.
  name: LP Gobbler MCP API
  slug: lping-fun-mcp-api
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The OG SPEC.md API from LP Gobbler, for og spec.md.
  name: LP Gobbler OG SPEC.md API
  slug: lping-fun-og-spec-md-api
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The Quote API from LP Gobbler, for quote.
  name: LP Gobbler Quote API
  slug: lping-fun-quote-api
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The Record Lock API from LP Gobbler, for record lock.
  name: LP Gobbler Record Lock API
  slug: lping-fun-record-lock-api
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The Rpc API from LP Gobbler, for rpc.
  name: LP Gobbler Rpc API
  slug: lping-fun-rpc-api
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The State API from LP Gobbler, for state.
  name: LP Gobbler State API
  slug: lping-fun-state-api
- baseURL: https://wallet.lping.fun
  baseurl_source: declared
  description: The Swig Lping Wallet Mv3.zip API from LP Gobbler, for swig lping wallet mv3.zip.
  name: LP Gobbler Swig Lping Wallet Mv3.zip API
  slug: lping-fun-swig-lping-wallet-mv3-zip-api
- baseURL: https://lping.fun
  baseurl_source: declared
  description: The telemetry API from LP Gobbler, for telemetry.
  name: LP Gobbler Telemetry API
  slug: lping-fun-telemetry-api
- baseURL: https://wallet.lping.fun
  baseurl_source: declared
  description: The .well Known API from LP Gobbler, for .well known.
  name: LP Gobbler .well Known API
  slug: lping-fun-well-known-api
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The Health API from LP Gobbler, for health.
  name: LP Gobbler Health API
  slug: lping-fun-health-api
- baseURL: https://arena.lping.fun
  baseurl_source: declared
  description: The Llms.txt API from LP Gobbler, for llms.txt.
  name: LP Gobbler Llms.txt API
  slug: lping-fun-llms-txt-api
artifact_total: 29
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://lping.fun/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://arena.lping.fun/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://jup.lping.fun/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://vault.lping.fun/mcp
- group: agent
  href: https://artifacts.apis.io/lping-fun/agentic-access/lping-fun-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lping-fun-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lping-fun/rate-limits/lping-fun-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lping-fun-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lping-fun/plans/lping-fun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lping-fun-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lping-fun/rules/lping-fun-rules.yml
  title: ''
  type: Spectral
  url: rules/lping-fun-rules.yml
- group: design
  href: https://artifacts.apis.io/lping-fun/vocabulary/lping-fun-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lping-fun-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lping-fun/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lping-fun/conventions/lping-fun-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lping-fun-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lping-fun/authentication/lping-fun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lping-fun-authentication.yml
- group: design
  href: https://artifacts.apis.io/lping-fun/errors/lping-fun-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lping-fun-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lping-fun/conformance/lping-fun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lping-fun-conformance.yml
- group: other
  href: https://artifacts.apis.io/lping-fun/overlays/lping-fun-swap-and-lock-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lping-fun-swap-and-lock-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lping-fun/llms/lping-fun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lping-fun-llms.txt
- group: other
  href: https://artifacts.apis.io/lping-fun/a2a/lping-fun-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lping-fun-a2a.yml
- group: build
  href: https://artifacts.apis.io/lping-fun/mcp/lping-fun-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/lping-fun-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lping-fun/well-known/lping-fun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lping-fun-well-known.yml
- group: other
  href: https://artifacts.apis.io/lping-fun/hosts/lping-fun-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lping-fun-hosts.yml
- group: other
  href: https://artifacts.apis.io/lping-fun/vendors/lping-fun-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lping-fun-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lping-fun/security/lping-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lping-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lping.fun/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lping.fun/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://lping.fun/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://lping.fun/.well-known/x402.json
created: '2026-12-23'
description: 'LP Gobbler (lping.fun) is a Solana liquidity-provider tooling project: a public Worker API and remote MCP server for verifiable fee-APR vs impermanent-loss LP games, migration analysis into its 0.01% protocol-rake Orca Whirlpool configs, Meteora DLMM range planning and fractional-Kelly allocation, with paid calls settled over x402 v2 (USDC). Sibling deployments on arena, jup and vault subdomains expose a swap-and-lock API that builds unsigned, non-custodial lp-zap transactions, and wallet.lping.fun is a Swig-based non-custodial savings wallet PWA and browser extension. The privacy policy names the operator as Dunn Creative Services / Holosol.'
image: https://lping.fun/og.svg?v=ves3dkn
layout: provider
mcp_servers:
- description: ''
  name: LP Gobbler MCP Server
  slug: mcp
- description: ''
  name: LP Gobbler MCP Server
  slug: mcp-2
- description: ''
  name: LP Gobbler MCP Server
  slug: mcp-3
- description: ''
  name: LP Gobbler MCP Server
  slug: mcp-4
modified: '2026-12-23'
name: LP Gobbler
nav: Providers
network: true
overview: 'LP Gobbler publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Build Tx API, COMPOSING.md API, Game API, and 14 more. Tagged areas include Company, Solana, DeFi, Liquidity Provision, and MCP.


  The LP Gobbler catalog on APIs.io includes 1 Spectral governance ruleset.


  LP Gobbler''s developer surface includes authentication, documentation, pricing, and 23 more developer resources.'
plans:
- name: LP Gobbler Plans Pricing
  plan_count: 5
  slug: lping-fun-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: LP Gobbler Rate Limits
  slug: lping-fun-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: LP Gobbler API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: lping-fun-rules
score:
  band: thin
  composite: 39.0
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
    base: 39.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.98
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 20.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 50.8
    developer_ergonomics: 22.7
    discoverability: 90.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.2
      total: 17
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
  name: LP Gobbler Authentication
  slug: lping-fun-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LP Gobbler Domain Security
  slug: lping-fun-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: plan-lp-migration
  slug: lping-fun-plan-lp-migration
  url: https://artifacts.apis.io/lping-fun/skills/lping-fun-plan-lp-migration.md
- name: rank-lp-pools
  slug: lping-fun-rank-lp-pools
  url: https://artifacts.apis.io/lping-fun/skills/lping-fun-rank-lp-pools.md
slug: lping-fun
tags:
- Company
- Solana
- DeFi
- Liquidity Provision
- MCP
- x402
- Cryptocurrency
- Blockchain
- Agents
website: https://lping.fun/
---
