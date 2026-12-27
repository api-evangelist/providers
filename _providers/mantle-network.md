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
  - '{''url'': ''https://explorer.mantle.xyz/'', ''status'': 302, ''note'': ''declared website redirects to https://mantlescan.xyz/ — a different registrable domain (mantle.xyz -> mantlescan.xyz), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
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
    event_surface_described: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Standard Ethereum JSON-RPC endpoint for Mantle mainnet (chain ID 5000). Used by wallets, dApps, indexers, and tooling to read chain state and submit transactions on the Mantle L2.
  name: Mantle JSON-RPC (Mainnet)
  slug: json-rpc-mainnet
- description: WebSocket endpoint for real-time JSON-RPC subscriptions on Mantle mainnet - new blocks, new pending transactions, and log subscriptions.
  name: Mantle WebSocket (Mainnet)
  slug: websocket-mainnet
- description: Standard Ethereum JSON-RPC endpoint for the Mantle Sepolia testnet, used for development, contract deployment dry runs, and integration testing.
  name: Mantle JSON-RPC (Sepolia Testnet)
  slug: json-rpc-sepolia
- description: Blockscout-based REST API behind explorer.mantle.xyz - blocks, transactions, addresses, tokens, smart-contract verification, and event log endpoints. Used by analytics dashboards and portfolio tools.
  name: Mantle Explorer API
  slug: explorer-api
- description: Canonical L1 <-> L2 bridge for ETH, MNT, ERC-20, and ERC-721 assets between Ethereum mainnet and Mantle. dApps integrate via the published Standard Bridge contracts and the Mantle SDK.
  name: Mantle Bridge
  slug: bridge
- description: TypeScript SDK for bridging MNT, ETH, ERC-20, and ERC-721 tokens between Ethereum L1 and Mantle L2. Mirrors the Optimism SDK shape and wraps the Standard Bridge contracts.
  name: Mantle SDK
  slug: mantle-sdk
- description: Mantle LSP issues mETH, a liquid staking token backed by ETH staked to Ethereum validators. Smart contracts on Ethereum L1 expose stake, unstake, and accounting functions; dApps and aggregators integr
  name: Mantle Liquid Staking Protocol (mETH)
  slug: meth-protocol
- description: Mantle's node software, forked from Optimism's OP Stack and modified to use EigenDA for data availability and a token-gas MNT model. Source for op-node, op-batcher, op-proposer, and op-geth equivalent
  name: Mantle OP Stack Fork
  slug: op-stack
artifact_total: 14
asyncapis:
- description: AsyncAPI description of the Mantle Network WebSocket JSON-RPC interface. Mantle is an EVM-compatible Ethereum Layer 2 built on a modified OP Stack with EigenDA for data availability. Its WebSocket end
  name: Mantle Network WebSocket JSON-RPC
  slug: mantle-network-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/mantle-network/plans/mantle-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mantle-network-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mantle-network/rate-limits/mantle-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mantle-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mantle-network/finops/mantle-network-finops.yml
  title: ''
  type: FinOps
  url: finops/mantle-network-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mantle-lsp/contracts/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/mantle-lsp/contracts/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/mantle-network/security/mantle-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mantle-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mantle.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mantle.xyz/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/mantlenetworkio
- group: other
  title: ''
  type: Explorer
  url: https://explorer.mantle.xyz/
- group: other
  title: ''
  type: Bridge
  url: https://app.mantle.xyz/bridge
- group: other
  title: ''
  type: X
  url: https://x.com/Mantle_Official
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/0xMantle
- group: company
  title: ''
  type: Blog
  url: https://www.mantle.xyz/blog/rss.xml
created: '2026-05-23'
description: Mantle is a high-performance, EVM-compatible Ethereum Layer 2 network with a modular architecture that combines an optimistic rollup execution layer with EigenDA for data availability. The ecosystem also includes Mantle Liquid Staking Protocol (mETH) and Mantle Restaked ETH. Developer surface is built on standard Ethereum JSON-RPC endpoints (mainnet and Mantle Sepolia testnet), WebSocket subscriptions, the Mantle Explorer (Blockscout-based REST API), a canonical L1 <-> L2 bridge, and standard EVM SDKs (viem, ethers, Hardhat, Foundry, Thirdweb).
finops:
- has_sources: false
  method: generated
  name: Mantle Network Finops
  primary_unit: ''
  service_category: API
  slug: mantle-network-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mantle-network.png
layout: provider
modified: '2026-05-29'
name: Mantle Network
nav: Providers
network: true
overview: 'Mantle Network is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Mantle WebSocket (Mainnet), and 7 more. Tagged areas include Layer 2, Ethereum, Rollup, EigenDA, and Liquid Staking.


  The Mantle Network catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mantle Network''s developer surface includes documentation, GitHub presence, engineering blog, and 11 more developer resources.'
plans:
- name: Mantle Network Plans Pricing
  plan_count: 1
  slug: mantle-network-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Mantle Network Rate Limits
  slug: mantle-network-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Mantle Network — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: mantle-network-asyncapi-spectral-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: base
      contribution: -2.4
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 24.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 11.4
    contract_quality: 40.6
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 9.5
  open_source:
    applies: true
    score: 0.0
  previous_composite: 19.8
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mantle-network/mantle-network-2026-06-20T184930.png
security:
- kind: domain-security
  name: Mantle Network Domain Security
  slug: mantle-network-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mantle-network
tags:
- Layer 2
- Ethereum
- Rollup
- EigenDA
- Liquid Staking
- JSON-RPC
- Cryptocurrency
- Web3
- Real-Time
website: https://www.mantle.xyz/
---
