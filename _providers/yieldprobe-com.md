---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: yieldprobe Agentic Access
  operation_count: 4
  slug: yieldprobe-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) exposing the same DeFi tools and prices, with payment via x402 in MCP _meta.
  name: yieldprobe MCP Server
  slug: yieldprobe-mcp
- baseURL: https://yieldprobe.com
  baseurl_source: declared
  description: The x402 API from yieldprobe, for x402.
  name: yieldprobe X402 API
  slug: yieldprobe-com-x402-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/yieldprobe-com/agentic-access/yieldprobe-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yieldprobe-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/yieldprobe-com/plans/yieldprobe-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yieldprobe-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/yieldprobe-com/rules/yieldprobe-com-rules.yml
  title: ''
  type: Spectral
  url: rules/yieldprobe-com-rules.yml
- group: design
  href: https://artifacts.apis.io/yieldprobe-com/vocabulary/yieldprobe-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yieldprobe-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/yieldprobe-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/yieldprobe-com/conventions/yieldprobe-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yieldprobe-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/yieldprobe-com/errors/yieldprobe-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yieldprobe-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yieldprobe-com/conformance/yieldprobe-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yieldprobe-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yieldprobe-com/llms/yieldprobe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yieldprobe-com-llms.txt
- group: other
  href: https://artifacts.apis.io/yieldprobe-com/a2a/yieldprobe-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/yieldprobe-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/yieldprobe-com/mcp/yieldprobe-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/yieldprobe-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/yieldprobe-com/mcp/yieldprobe-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/yieldprobe-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/yieldprobe-com/well-known/yieldprobe-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yieldprobe-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/yieldprobe-com/hosts/yieldprobe-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yieldprobe-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/yieldprobe-com/vendors/yieldprobe-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yieldprobe-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yieldprobe-com/security/yieldprobe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yieldprobe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yieldprobe.com/
- group: docs
  title: ''
  type: Documentation
  url: https://yieldprobe.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://yieldprobe.com/
created: '2026-12-24'
description: 'yieldprobe is a real-time DeFi intelligence API built for AI agents: DeFi yield comparison (spot APY, 30-day mean, volatility, TVL, impermanent-loss risk), APY movers over 1d/7d, a stablecoin peg and supply monitor, and token contract risk scoring (honeypot, taxes, mintable, proxy, owner powers). There is no account or API key: calls are paid per request in USDC on Base over x402 (HTTP 402), with a hashcash proof-of-work free tier, and every response is timestamped and EIP-712 signed. The same tools are offered over a remote MCP server and an A2A agent card.'
image: https://yieldprobe.com/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at yieldprobe.com over streamable HTTP; 5 tools listed.
  name: yieldprobe MCP Server
  slug: yieldprobe
modified: '2026-12-24'
name: yieldprobe
nav: Providers
network: true
overview: 'yieldprobe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including X402 API, and 1 more. Tagged areas include Company, DeFi, Cryptocurrency, Stablecoins, and x402.


  The yieldprobe catalog on APIs.io includes 1 Spectral governance ruleset.


  yieldprobe''s developer surface includes documentation, pricing, and 17 more developer resources.'
plans:
- name: yieldprobe Plans Pricing
  plan_count: 2
  slug: yieldprobe-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: yieldprobe Rate Limits
  slug: yieldprobe-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: yieldprobe API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: yieldprobe-com-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 31.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.01
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 51.9
    developer_ergonomics: 11.0
    discoverability: 85.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: yieldprobe Domain Security
  slug: yieldprobe-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: safe-stablecoin-yield
  slug: yieldprobe-com-safe-stablecoin-yield
  url: https://artifacts.apis.io/yieldprobe-com/skills/yieldprobe-com-safe-stablecoin-yield.md
slug: yieldprobe-com
tags:
- Company
- DeFi
- Cryptocurrency
- Stablecoins
- x402
- AI Agents
- MCP
- Blockchain
website: https://yieldprobe.com/
---
