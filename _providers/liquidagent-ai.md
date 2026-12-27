---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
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
    mcp_server: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Liquid Agent Agentic Access
  operation_count: 43
  slug: liquidagent-ai-agentic-access
  summary_line: 43 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.liquidagent.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Liquid Agent API from Liquid Agent — 15 operation(s) for liquid agent.
  name: Liquid Agent Liquid Agent API
  slug: liquidagent-ai-liquid-agent-api
- baseURL: https://api.liquidagent.ai
  baseurl_source: declared
  description: The Leads API from Liquid Agent — 6 operation(s) for leads.
  name: Liquid Agent Leads API
  slug: liquidagent-ai-leads-api
- baseURL: https://api.liquidagent.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Liquid Bridge API from Liquid Agent — 10 operation(s) for liquid bridge.
  name: Liquid Agent Liquid Bridge API
  slug: liquidagent-ai-liquid-bridge-api
- baseURL: https://api.liquidagent.ai
  baseurl_source: declared
  description: The Polymarket API from Liquid Agent — 8 operation(s) for polymarket.
  name: Liquid Agent Polymarket API
  slug: liquidagent-ai-polymarket-api
- baseURL: https://api.liquidagent.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Shops API from Liquid Agent — 2 operation(s) for shops.
  name: Liquid Agent Shops API
  slug: liquidagent-ai-shops-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/liquidagent-ai/capabilities/liquidagent-ai-capability-edges.yml
  title: Liquid Agent Business Capability Map
  type: CapabilityMap
  url: capabilities/liquidagent-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/liquidagent-ai/mcp/liquidagent-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/liquidagent-ai-hosted-mcp.yml
- group: operate
  href: https://artifacts.apis.io/liquidagent-ai/rate-limits/liquidagent-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liquidagent-ai-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/liquidagent-ai/overlays/liquidagent-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liquidagent-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/liquidagent-ai/skills/liquidagent-ai-liquid-agent-stocks.md
  title: ''
  type: AgentSkill
  url: skills/liquidagent-ai-liquid-agent-stocks.md
- group: agent
  href: https://artifacts.apis.io/liquidagent-ai/skills/liquidagent-ai-liquid-gas-sponsor.md
  title: ''
  type: AgentSkill
  url: skills/liquidagent-ai-liquid-gas-sponsor.md
- group: company
  title: ''
  type: Website
  url: https://liquidagent.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LiquidAgent
- group: build
  title: liquidagentx402 (open-source examples, OpenAPI, llms.txt and Agent Skills, MIT)
  type: SourceCode
  url: https://github.com/LiquidAgent/liquidagentx402
- group: company
  title: X @LiquidAgentAI (declared on the GitHub organization profile)
  type: Twitter
  url: https://x.com/LiquidAgentAI
- group: operate
  title: Self-measured status (uptime, schema validity, latency; JSON)
  type: StatusPage
  url: https://api.liquidagent.ai/v1/status
- group: commercial
  title: x402 resource catalog (machine-readable per-call prices)
  type: Pricing
  url: https://api.liquidagent.ai/.well-known/x402-resources
- group: commercial
  href: https://artifacts.apis.io/liquidagent-ai/plans/liquidagent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liquidagent-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/liquidagent-ai/a2a/liquidagent-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/liquidagent-ai-a2a.yml
- group: other
  title: A2A agent card (provider-hosted)
  type: AgentCard
  url: https://api.liquidagent.ai/.well-known/agent-card.json
- group: agent
  href: https://artifacts.apis.io/liquidagent-ai/well-known/liquidagent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liquidagent-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/liquidagent-ai/llms/liquidagent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquidagent-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/liquidagent-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/liquidagent-ai/packages/liquidagent-ai-packages.yml
  title: ''
  type: Packages
  url: packages/liquidagent-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/liquidagent-ai/security/liquidagent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquidagent-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/liquidagent-ai/regulatory/liquidagent-ai-regulatory-posture.yml
  title: ''
  type: X-RegulatoryPosture
  url: regulatory/liquidagent-ai-regulatory-posture.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/liquidagent/liquidagentx402
created: '2026-09-19'
description: 'Liquid Agent is an agent-native money layer on Base: a USDC account for people (yield, payments and stocks from one balance, through the app) and, for AI agents, a permissionless HTTP API at api.liquidagent.ai that mints a self-custodied ERC-4626 vault holding Coinbase''s tokenized NVDA, META, AAPL and GOOGL, buys in from $1, sets custom weights, rebalances and exits to USDC or in-kind any block. Reads are free and need no key; every write returns unsigned calldata the agent signs with its own wallet. Three paid surfaces settle per call in USDC over x402 v2: basket rebalancing signals ($0.04), a shareable portfolio page ($0.25) and an ERC-4337 / ERC-7677 gas sponsor (from $0.03) on Base, Polygon and Solana. The contract is a 17-operation OpenAPI 3.1.0 at api.liquidagent.ai/openapi.json, with an A2A agent card, llms.txt, agents.txt, an x402 resource catalog, an ERC-8004 on-chain identity and two provider-authored Agent Skills in the open-source examples repo.'
finops:
- has_sources: true
  method: derived
  name: Liquid Agent Finops
  primary_unit: ''
  service_category: ''
  slug: liquidagent-ai-finops
  template: true
image: https://liquidagent.ai/icon.png
layout: provider
modified: '2026-09-19'
name: Liquid Agent
nav: Providers
network: true
overview: 'Liquid Agent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Liquid Agent API, Leads API, Liquid Bridge API, and 2 more. Tagged areas include Tokenized Stocks, DeFi, Investing, Agentic Commerce, and x402.


  The Liquid Agent catalog on APIs.io includes 1 Spectral governance ruleset.


  Liquid Agent''s developer surface includes pricing and 21 more developer resources.'
plans:
- name: Liquid Agent Plans Pricing
  plan_count: 4
  slug: liquidagent-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Liquid Agent Rate Limits
  slug: liquidagent-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Liquid Agent API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 7
  slug: liquidagent-ai-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.31
  coverage:
    artifact_dirs: 34
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 68.2
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/liquidagent-ai/liquidagent-ai-2026-10-11T110548.png
security:
- kind: authentication
  name: Liquid Agent Authentication
  slug: liquidagent-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Liquid Agent Domain Security
  slug: liquidagent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: liquid-agent-stocks
  slug: liquidagent-ai-liquid-agent-stocks
  url: https://artifacts.apis.io/liquidagent-ai/skills/liquidagent-ai-liquid-agent-stocks.md
- name: liquid-gas-sponsor
  slug: liquidagent-ai-liquid-gas-sponsor
  url: https://artifacts.apis.io/liquidagent-ai/skills/liquidagent-ai-liquid-gas-sponsor.md
slug: liquidagent-ai
tags:
- Tokenized Stocks
- DeFi
- Investing
- Agentic Commerce
- x402
- Stablecoins
- Account Abstraction
- Gas Sponsorship
- Base
- Solana
- AI Agents
- Agent-Native
- A2A
- Portfolio Management
- Market Data
website: https://liquidagent.ai/
---
