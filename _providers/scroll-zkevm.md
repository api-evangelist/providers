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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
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
  score: 20.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Scroll Agentic Access
  operation_count: 1
  slug: scroll-zkevm-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Standard Ethereum JSON-RPC interface for Scroll mainnet (chain ID 534352). Used by wallets, dApps, indexers, and tools to read chain state and submit transactions. Compatible with eth_*, net_*, web3_*
  name: Scroll JSON-RPC (Mainnet)
  slug: json-rpc-mainnet
- description: Standard Ethereum JSON-RPC endpoint for Scroll Sepolia testnet (chain ID 534351), used for development, integration testing, and contract deployment dry runs before mainnet.
  name: Scroll JSON-RPC (Sepolia Testnet)
  slug: json-rpc-sepolia
- description: Etherscan-compatible REST API for Scroll mainnet served by Scrollscan - block, transaction, account, token, contract verification, gas, and event log endpoints. Used by analytics dashboards, portfolio
  name: Scrollscan API
  slug: scrollscan-api
- description: Etherscan-compatible REST API for the Scroll Sepolia testnet explorer, mirroring the mainnet Scrollscan API surface for development use.
  name: Scrollscan API (Sepolia)
  slug: scrollscan-sepolia-api
- description: Web explorer for Scroll rollup batches and proof status - shows L1 batch commit, finalization, and proof submission for each L2 batch. Useful for bridge operators and users tracking L2 to L1 message f
  name: Scroll Rollup Scanner
  slug: rollup-explorer
- description: Canonical L1 <-> L2 bridge for ETH, ERC-20, and arbitrary messages between Ethereum mainnet and Scroll. Backed by the L1 and L2 Scroll Messenger and Gateway contracts; dApps integrate via the publishe
  name: Scroll Native Bridge
  slug: bridge
- description: Solidity contracts that implement the Scroll rollup - L1 / L2 messengers, gateways, ScrollChain commit/finalize logic, and the proving system verifiers. Reference implementation used to integrate with
  name: Scroll Contracts
  slug: contracts
- description: Scroll's fork of go-ethereum that runs the Scroll zkEVM execution layer and serves the JSON-RPC API. Used by node operators and infrastructure providers running Scroll nodes.
  name: Scroll go-ethereum (l2geth)
  slug: go-ethereum
- baseURL: https://rpc.scroll.io
  baseurl_source: declared
  description: Ethereum JSON-RPC over HTTP POST
  name: Scroll JSON-RPC API
  slug: scroll-zkevm-json-rpc-api
artifact_total: 17
collections:
- collection_type: open
  name: Scroll JSON-RPC API
  slug: open-scroll-zkevm-json-rpc-api
- collection_type: open
  name: Scroll JSON-RPC
  slug: open-scroll-zkevm
common:
- group: commercial
  href: https://artifacts.apis.io/scroll-zkevm/plans/scroll-zkevm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scroll-zkevm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scroll-zkevm/rate-limits/scroll-zkevm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scroll-zkevm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scroll-zkevm/finops/scroll-zkevm-finops.yml
  title: ''
  type: FinOps
  url: finops/scroll-zkevm-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/scroll-tech/scroll-contracts/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/scroll-tech/scroll-contracts/releases
- group: agent
  href: https://artifacts.apis.io/scroll-zkevm/agentic-access/scroll-zkevm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scroll-zkevm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scroll-zkevm/security/scroll-zkevm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scroll-zkevm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scroll.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scroll.io/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/scroll-tech
- group: other
  title: ''
  type: Explorer
  url: https://scrollscan.com/
- group: company
  title: ''
  type: Blog
  url: https://scroll.io/blog
- group: other
  title: ''
  type: X
  url: https://x.com/Scroll_ZKP
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/scroll
created: '2026-05-23'
description: Scroll is a native zkEVM Layer 2 for Ethereum, built by Scroll Foundation, that uses zero-knowledge proofs to scale Ethereum while preserving bytecode equivalence with the EVM. Developer surface is dominated by standard Ethereum JSON-RPC endpoints on mainnet and Sepolia testnet, the Scrollscan block explorer (with an Etherscan-compatible REST API), a canonical L1<>L2 bridge with messenger contracts, and a rollup explorer that surfaces batch and proof status. dApp builders use Scroll as a drop-in EVM target with Hardhat, Foundry, viem, ethers, and other standard EVM tooling.
finops:
- has_sources: false
  method: generated
  name: Scroll Finops
  primary_unit: ''
  service_category: API
  slug: scroll-zkevm-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scroll-zkevm.png
layout: provider
modified: '2026-05-23'
name: Scroll
nav: Providers
network: true
overview: 'Scroll publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including JSON-RPC API, and 8 more. Tagged areas include zkEVM, Layer 2, Ethereum, Rollup, and Zero Knowledge.


  The Scroll catalog on APIs.io includes 1 Spectral governance ruleset.


  Scroll''s developer surface includes documentation, GitHub presence, engineering blog, and 11 more developer resources.'
plans:
- name: Scroll Plans Pricing
  plan_count: 1
  slug: scroll-zkevm-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Scroll Rate Limits
  slug: scroll-zkevm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Scroll API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: scroll-zkevm-rules
score:
  band: emerging
  composite: 26.3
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
    base: 28.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.31
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 26.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
screenshot: https://apis.io/screenshots/scroll-zkevm/scroll-zkevm-2026-06-20T193608.png
security:
- kind: domain-security
  name: Scroll Domain Security
  slug: scroll-zkevm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scroll-zkevm
tags:
- zkEVM
- Layer 2
- Ethereum
- Rollup
- Zero Knowledge
- JSON-RPC
- Cryptocurrency
- Web3
website: https://scroll.io/
---
