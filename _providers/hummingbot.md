---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Hummingbot API is a FastAPI backend service (default port 8000) that orchestrates multiple trading bots and exposes REST routers for accounts and exchange credentials, trading (orders, positions, '
  name: Hummingbot API
  slug: hummingbot-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Ethereum and EVM-based chain endpoints
  name: Hummingbot /chain/ethereum API
  slug: hummingbot-chain-ethereum-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Solana and SVM-based chain endpoints
  name: Hummingbot /chain/solana API
  slug: hummingbot-chain-solana-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: System configuration endpoints
  name: Hummingbot /config API
  slug: hummingbot-config-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: 0x connector endpoints
  name: Hummingbot /connector/0x API
  slug: hummingbot-connector-0x-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Jupiter connector endpoints
  name: Hummingbot /connector/jupiter API
  slug: hummingbot-connector-jupiter-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Meteora connector endpoints
  name: Hummingbot /connector/meteora API
  slug: hummingbot-connector-meteora-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Orca connector endpoints
  name: Hummingbot /connector/orca API
  slug: hummingbot-connector-orca-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: PancakeSwap EVM connector endpoints
  name: Hummingbot /connector/pancakeswap API
  slug: hummingbot-connector-pancakeswap-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: PancakeSwap Solana connector endpoints
  name: Hummingbot /connector/pancakeswap-sol API
  slug: hummingbot-connector-pancakeswap-sol-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Raydium connector endpoints
  name: Hummingbot /connector/raydium API
  slug: hummingbot-connector-raydium-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Uniswap connector endpoints
  name: Hummingbot /connector/uniswap API
  slug: hummingbot-connector-uniswap-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Pool management endpoints
  name: Hummingbot /pools API
  slug: hummingbot-pools-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Token management endpoints
  name: Hummingbot /tokens API
  slug: hummingbot-tokens-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Unified cross-chain CLMM (Concentrated Liquidity) endpoints
  name: Hummingbot /trading/clmm API
  slug: hummingbot-trading-clmm-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Unified cross-chain swap endpoints
  name: Hummingbot /trading/swap API
  slug: hummingbot-trading-swap-api
- baseURL: http://localhost:15888
  baseurl_source: declared
  description: Wallet management endpoints
  name: Hummingbot /wallet API
  slug: hummingbot-wallet-api
artifact_total: 39
collections:
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /chain/ethereum API
  slug: open-hummingbot-chain-ethereum-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /chain/solana API
  slug: open-hummingbot-chain-solana-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /config API
  slug: open-hummingbot-config-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /connector/0x API
  slug: open-hummingbot-connector-0x-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /connector/jupiter API
  slug: open-hummingbot-connector-jupiter-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /connector/meteora API
  slug: open-hummingbot-connector-meteora-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /connector/orca API
  slug: open-hummingbot-connector-orca-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /connector/pancakeswap API
  slug: open-hummingbot-connector-pancakeswap-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /connector/pancakeswap-sol API
  slug: open-hummingbot-connector-pancakeswap-sol-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /connector/raydium API
  slug: open-hummingbot-connector-raydium-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /connector/uniswap API
  slug: open-hummingbot-connector-uniswap-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /pools API
  slug: open-hummingbot-pools-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /tokens API
  slug: open-hummingbot-tokens-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /trading/clmm API
  slug: open-hummingbot-trading-clmm-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /trading/swap API
  slug: open-hummingbot-trading-swap-api
- collection_type: open
  name: Hummingbot Gateway /chain/ethereum /chain/ethereum /wallet API
  slug: open-hummingbot-wallet-api
common:
- group: other
  href: https://artifacts.apis.io/hummingbot/capabilities/hummingbot-capability-edges.yml
  title: Hummingbot Business Capability Map
  type: CapabilityMap
  url: capabilities/hummingbot-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hummingbot/overlays/hummingbot-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hummingbot-gateway-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/hummingbot/security/hummingbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hummingbot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hummingbot.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hummingbot.org/
- group: docs
  title: ''
  type: Documentation
  url: https://hummingbot.org/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://hummingbot.org/hummingbot-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://hummingbot.org/installation/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hummingbot
- group: company
  title: ''
  type: Blog
  url: https://hummingbot.org/blog/
- group: operate
  title: ''
  type: Support
  url: https://hummingbot.org/community/
- group: commercial
  title: ''
  type: License
  url: https://github.com/hummingbot/hummingbot/blob/master/LICENSE
- group: operate
  title: ''
  type: ChangeLog
  url: https://hummingbot.org/release-notes/
- group: operate
  href: https://artifacts.apis.io/hummingbot/changelog/hummingbot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hummingbot-changelog.yml
- group: build
  href: https://artifacts.apis.io/hummingbot/packages/hummingbot-packages.yml
  title: ''
  type: Packages
  url: packages/hummingbot-packages.yml
- group: build
  href: https://artifacts.apis.io/hummingbot/packages/hummingbot-packages.yml
  title: ''
  type: SDKs
  url: packages/hummingbot-packages.yml
- group: agent
  href: https://artifacts.apis.io/hummingbot/mcp/hummingbot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hummingbot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hummingbot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hummingbot/llms/hummingbot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hummingbot-llms.txt
- group: auth
  href: https://artifacts.apis.io/hummingbot/authentication/hummingbot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hummingbot-authentication.yml
- group: design
  href: https://artifacts.apis.io/hummingbot/conventions/hummingbot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hummingbot-conventions.yml
- group: operate
  href: https://artifacts.apis.io/hummingbot/rate-limits/hummingbot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hummingbot-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hummingbot/errors/hummingbot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hummingbot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hummingbot/lifecycle/hummingbot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hummingbot-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/hummingbot/cli/hummingbot-cli.yml
  title: ''
  type: CLI
  url: cli/hummingbot-cli.yml
- group: design
  href: https://artifacts.apis.io/hummingbot/conformance/hummingbot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hummingbot-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/hummingbot/terms/hummingbot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hummingbot-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/hummingbot/data-license/hummingbot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hummingbot-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hummingbot/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hummingbot/condor
created: '2026-07-17'
description: 'Hummingbot is an open source Python framework, maintained by the Hummingbot Foundation, that lets traders build and run automated, high-frequency crypto trading strategies across both centralized (CEX) and decentralized (DEX) venues. The project ships several developer-facing components: the Hummingbot client (a CLI trading bot), Gateway (a TypeScript middleware that standardizes DEX/blockchain endpoints behind one REST API on port 15888, documented with a published OpenAPI spec), the Hummingbot API (a FastAPI REST server on port 8000 that orchestrates multiple bots, accounts, portfolios, and market data), an async Python API client, an official Model Context Protocol (MCP) server, and a set of open Agent Skills for AI trading agents. With 300+ exchange connectors and Apache-2.0 licensing, Hummingbot reports having facilitated tens of billions of dollars in trade volume across 100K+ deployed instances.'
image: https://github.com/hummingbot.png
layout: provider
mcp_servers:
- description: Hummingbot maintains an official Model Context Protocol (MCP) server that lets MCP clients (Claude, Gemini CLI, Claude Code) drive Hummingbot for automated crypto trading across exchanges. It is a std
  name: Hummingbot MCP Server
  slug: hummingbot-mcp
modified: '2026-07-19'
name: Hummingbot
nav: Providers
network: true
overview: 'Hummingbot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including /chain/ethereum API, /chain/solana API, /config API, and 14 more. Tagged areas include Company, Cryptocurrency, Trading, Blockchain, and DeFi.


  The Hummingbot catalog on APIs.io includes 1 Spectral governance ruleset.


  Hummingbot''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 23 more developer resources.'
random_paper: 2
rate_limits:
- limit_count: 1
  name: Hummingbot Rate Limits
  slug: hummingbot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Hummingbot API Rules
  rule_count: 42
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 7
  slug: hummingbot-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.86
      facet: regulatory
      mean: 20.6
      score: 14.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.51
  coverage:
    artifact_dirs: 27
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 41.6
    developer_ergonomics: 79.1
    discoverability: 64.3
    operational_transparency: 38.1
  previous_composite: 39.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hummingbot/hummingbot-2026-07-25T221727.png
security:
- kind: authentication
  name: Hummingbot Authentication
  slug: hummingbot-authentication
  summary_line: http-basic/passphrase/mtls-optional · 3 schemes
- kind: domain-security
  name: Hummingbot Domain Security
  slug: hummingbot-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Swap tokens on a DEX via Gateway
  slug: hummingbot-swap-on-dex
  url: https://artifacts.apis.io/hummingbot/skills/hummingbot-swap-on-dex.md
slug: hummingbot
tags:
- Company
- Cryptocurrency
- Trading
- Blockchain
- DeFi
- Decentralized Exchange
- Open Source
- Market Making
- Algorithmic Trading
- Bots
website: https://hummingbot.io/
---
