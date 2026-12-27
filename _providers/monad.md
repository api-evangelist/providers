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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Monad Agentic Access
  operation_count: 1
  slug: monad-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Public Ethereum-compatible JSON-RPC endpoint for Monad mainnet (chain ID 143, native token MON). Hosted on QuickNode infrastructure with a 25 requests/sec default rate limit; alternative public endpoi
  name: Monad Mainnet JSON-RPC
  slug: mainnet-rpc
- description: Public JSON-RPC endpoint for the Monad public testnet, used for application development, integration testing, and validator software validation before deploying to mainnet.
  name: Monad Testnet JSON-RPC
  slug: testnet-rpc
- description: Full JSON-RPC method reference — standard Ethereum eth_*, net_*, web3_*, debug_*, and trace_* methods plus Monad-specific extensions and notes on method differences, rate limits, and error codes.
  name: Monad JSON-RPC API
  slug: json-rpc-api
- description: API for delegating MON to validators, querying validator stats, undelegating, and reading rewards. Backs delegation UI and external staking integrations.
  name: Monad Staking API
  slug: staking-api
- description: Protocol specification for programmable machine-to-machine payments on Monad, including account, channel, and settlement primitives.
  name: Monad Machine Payments Protocol
  slug: machine-payments-protocol
- description: Block explorer for Monad mainnet — transaction, block, contract, and token lookup with Solidity source verification.
  name: MonadVision Block Explorer
  slug: monadvision-explorer
- description: Etherscan-style Monadscan block explorer covering Monad mainnet, with transaction, address, contract, and token analytics.
  name: Monadscan Block Explorer
  slug: monadscan-explorer
- description: Socialscan instance for Monad, offering an alternative explorer view with social and on-chain identity overlays.
  name: Socialscan Monad Explorer
  slug: socialscan-explorer
- description: Monad-flavored Foundry toolkit (forge, cast, anvil) for compiling, deploying, scripting, and testing Solidity against Monad mainnet and testnet.
  name: Monad Foundry Toolkit
  slug: foundry-toolkit
- description: Registry of third-party RPC providers supporting Monad — QuickNode, Alchemy, Goldsky Edge, Ankr, MonadInfra — with rate-limit and method-availability differences documented.
  name: Monad RPC Providers
  slug: rpc-providers
- description: Indexing options for Monad data — GhostGraph (Graph-style subgraphs), QuickNode Streams, and Envio HyperIndex — for building data backends and analytics on top of Monad.
  name: Monad Indexers
  slug: indexers
- description: Token bridges and cross-chain messaging integrations for moving assets between Ethereum, other chains, and Monad.
  name: Monad Bridges
  slug: bridges
- baseURL: https://rpc.monad.xyz
  baseurl_source: declared
  description: The Monad JSON RPC API API from Monad — 1 operation(s) for monad json rpc api.
  name: Monad JSON RPC API
  slug: monad-monad-json-rpc-api-api
artifact_total: 23
collections:
- collection_type: open
  name: Monad JSON-RPC Monad JSON RPC API API
  slug: open-monad-monad-json-rpc-api-api
- collection_type: open
  name: Monad JSON-RPC API
  slug: open-monad
common:
- group: commercial
  href: https://artifacts.apis.io/monad/plans/monad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monad-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/monad/rate-limits/monad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monad-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/monad/finops/monad-finops.yml
  title: ''
  type: FinOps
  url: finops/monad-finops.yml
- group: agent
  href: https://artifacts.apis.io/monad/agentic-access/monad-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monad-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/monad/security/monad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.monad.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.monad.xyz
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.monad.xyz/developer-essentials/network-information
- group: docs
  title: ''
  type: APIReference
  url: https://docs.monad.xyz/reference/json-rpc/api
- group: other
  title: ''
  type: Playground
  url: https://docs.monad.xyz/reference/json-rpc/playground
- group: other
  title: ''
  type: App
  url: https://app.monad.xyz
- group: other
  title: ''
  type: Visualization
  url: https://gmonads.com
- group: other
  title: ''
  type: Explorer
  url: https://monadvision.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/monad-crypto
- group: company
  title: ''
  type: Blog
  url: https://www.monad.xyz/blog
- group: company
  title: ''
  type: Twitter
  url: https://x.com/monad
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/monad
- group: other
  title: ''
  type: Telegram
  url: https://t.me/monad_xyz
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monad.xyz/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.monad.xyz/terms
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.monad.xyz/llms.txt
created: '2026-05-23'
description: Monad is a high-performance EVM-compatible Layer 1 blockchain designed for parallel execution and pipelined consensus, targeting 10,000 TPS with 1-second block time and single-slot finality while remaining fully Ethereum bytecode-compatible. Mainnet (chain ID 143, native token MON) launched on November 24, 2025 alongside a long-running public testnet. Developer surfaces include public JSON-RPC endpoints (rpc.monad.xyz, testnet-rpc.monad.xyz), an Ethereum-compatible JSON-RPC plus Monad-specific extensions, MonadVision, Monadscan, and Socialscan explorers, native EVM tooling (Foundry, Hardhat, Remix), indexers (GhostGraph, QuickNode Streams, Envio HyperIndex), and a Staking API and Machine Payments Protocol.
finops:
- has_sources: false
  method: generated
  name: Monad Finops
  primary_unit: ''
  service_category: API
  slug: monad-finops
  template: true
graphqls:
- description: Indexing options for Monad data — GhostGraph (Graph-style subgraphs), QuickNode Streams, and Envio HyperIndex — for building data backends and analytics on top of Monad.
  name: Monad GraphQL API
  slug: monad-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/monad.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.monad.xyz over HTTP; 3 tools listed.
  name: Monad MCP Server
  slug: monad
modified: '2026-09-16'
name: Monad
nav: Providers
network: true
overview: 'Monad publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including JSON RPC API, and 12 more. Tagged areas include Blockchain, Layer 1, EVM, High Performance, and Parallel Execution.


  The Monad catalog on APIs.io includes 1 Spectral governance ruleset.


  Monad''s developer surface includes documentation, getting-started guide, API reference, GitHub presence, engineering blog, and 16 more developer resources.'
plans:
- name: Monad Plans Pricing
  plan_count: 1
  slug: monad-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Monad Rate Limits
  slug: monad-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Monad API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: monad-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.13
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 56.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/monad/monad-2026-06-20T185714.png
security:
- kind: domain-security
  name: Monad Domain Security
  slug: monad-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: monad
tags:
- Blockchain
- Layer 1
- EVM
- High Performance
- Parallel Execution
- JSON-RPC
- MonadBFT
- Monad
website: https://www.monad.xyz
---
