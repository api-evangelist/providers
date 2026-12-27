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
api_count: 10
apis:
- description: JSON-RPC endpoint for zkSync Era mainnet (chain ID 324). Implements standard eth_* methods plus zks_* extensions for L1 batch info, fee estimation, bridge contracts, paymaster params, token addresses,
  name: zkSync Era Mainnet JSON-RPC
  slug: era-mainnet-rpc
- description: JSON-RPC endpoint for the zkSync Era Sepolia testnet (chain ID 300) used for development, contract deployment, and integration testing.
  name: zkSync Era Sepolia JSON-RPC
  slug: era-sepolia-rpc
- description: WebSocket variant of the zkSync Era JSON-RPC endpoint for real-time eth_* subscriptions (newHeads, logs, pendingTransactions) and zks_* subscriptions.
  name: zkSync Era WebSocket
  slug: era-websocket
- description: TypeScript SDK built on top of ethers.js that adds zkSync-specific providers, signers, paymaster helpers, account-abstraction utilities, deposit and withdrawal flows, and contract factories.
  name: zksync-ethers SDK
  slug: zksync-ethers
- description: Official Go SDK for zkSync Era with support for transactions, EIP-712 typed data, paymasters, deposits, and withdrawals.
  name: zksync2-go SDK
  slug: zksync-go
- description: Suite of Hardhat plugins for zkSync development — compile, deploy, verify, run local nodes, upgrade contracts, and integrate with the zkVM toolchain.
  name: hardhat-zksync
  slug: hardhat-zksync
- description: Fork of Foundry (forge / cast / anvil) with first-class zkSync support for compiling, testing, scripting, and deploying contracts to zkSync Era and ZK-Stack chains.
  name: foundry-zksync
  slug: foundry-zksync
- description: Canonical cross-chain bridge between Ethereum L1 and zkSync Era for ETH and ERC-20 tokens. The Portal also exposes bridging across ZK Chains in the Elastic Network.
  name: zkSync Era Bridge
  slug: bridge
- description: Open-source framework (zksync-era + era-contracts) for deploying customizable ZK Chains that share liquidity and security through the Elastic Network shared bridge.
  name: ZK Stack
  slug: zk-stack
- description: Official Blockscout-based block explorer for zkSync Era with REST API exposing blocks, batches, transactions, addresses, contracts, and token data.
  name: zkSync Era Block Explorer API
  slug: explorer-api
artifact_total: 16
asyncapis:
- description: AsyncAPI description for the zkSync Era WebSocket JSON-RPC PubSub endpoint. zkSync Era is fully compatible with Geth's pubsub API, except for the `syncing` subscription. Clients open a WebSocket conne
  name: zkSync Era WebSocket JSON-RPC PubSub API
  slug: zksync-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/zksync/plans/zksync-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zksync-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zksync/rate-limits/zksync-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zksync-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zksync/finops/zksync-finops.yml
  title: ''
  type: FinOps
  url: finops/zksync-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/zksync-sdk/zksync-ethers/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/zksync-sdk/zksync-ethers/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/zksync-sdk/zksync-ethers/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/zksync-sdk/zksync-ethers/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/zksync-sdk/zksync-ethers/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/zksync-sdk/zksync-ethers/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/zksync/security/zksync-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zksync-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zksync.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zksync.io
- group: docs
  title: ''
  type: SDKDocs
  url: https://sdk.zksync.io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/matter-labs
- group: build
  title: ''
  type: GitHubSDK
  url: https://github.com/zksync-sdk
- group: start
  title: ''
  type: Portal
  url: https://portal.zksync.io
- group: other
  title: ''
  type: Explorer
  url: https://explorer.zksync.io
- group: operate
  title: ''
  type: Status
  url: https://uptime.com/s/zksync
- group: company
  title: ''
  type: Twitter
  url: https://x.com/zksync
- group: company
  title: ''
  type: TwitterDevs
  url: https://x.com/zksyncDevs
- group: operate
  title: ''
  type: Discord
  url: https://join.zksync.dev
- group: company
  title: ''
  type: Blog
  url: https://zksync.mirror.xyz
created: '2026-05-23'
description: zkSync is a family of Ethereum Layer 2 scaling networks from Matter Labs built on zero-knowledge proofs. zkSync Era is the production zkEVM rollup; the ZK Stack is the open-source framework used to deploy ZK Chains that interoperate in the Elastic Network. Developers integrate via standard JSON-RPC (with zkSync-specific extensions for paymasters, account abstraction, and L1<->L2 messaging), the zksync-ethers / zksync2-* SDKs, hardhat-zksync and foundry-zksync toolchains, the canonical Bridge, and Blockscout-based block explorers.
finops:
- has_sources: false
  method: generated
  name: zkSync Finops
  primary_unit: ''
  service_category: API
  slug: zksync-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zksync.png
layout: provider
modified: '2026-05-29'
name: zkSync
nav: Providers
network: true
overview: 'zkSync is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Era WebSocket, and 9 more. Tagged areas include Layer 2, Ethereum, zkEVM, ZK-Rollup, and Account Abstraction.


  The zkSync catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  zkSync''s developer surface includes documentation, GitHub presence, developer portal, status page, engineering blog, and 17 more developer resources.'
plans:
- name: zkSync Plans Pricing
  plan_count: 1
  slug: zksync-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: zkSync Rate Limits
  slug: zksync-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: zkSync — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: zksync-asyncapi-spectral-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: base
      contribution: 7.05
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 29.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 40.6
    developer_ergonomics: 23.3
    discoverability: 78.6
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 100.0
  previous_composite: 35.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zksync/zksync-2026-06-20T201926.png
security:
- kind: domain-security
  name: zkSync Domain Security
  slug: zksync-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zksync
tags:
- Layer 2
- Ethereum
- zkEVM
- ZK-Rollup
- Account Abstraction
- Paymaster
- ZK Stack
- Bridge
- Real-Time
website: https://zksync.io
---
