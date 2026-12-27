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
    agent_skills: verified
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.4
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: Public Ethereum-compatible JSON-RPC endpoint for Berachain mainnet (chain ID 80094). Supports the standard eth_* method set used by web3 clients, wallets, and indexers.
  name: Berachain Mainnet JSON-RPC
  slug: mainnet-rpc
- description: Public JSON-RPC endpoint for the Bepolia testnet (chain ID 80069), used for application development and integration testing before deploying to mainnet.
  name: Berachain Bepolia Testnet JSON-RPC
  slug: bepolia-rpc
- description: Modular consensus layer for Ethereum-based chains used by Berachain to drive validator operations and block production with single-slot finality derived from CometBFT.
  name: BeaconKit Consensus
  slug: beaconkit
- description: Primary Berachain execution client based on Reth, providing Ethereum-equivalent EVM execution and JSON-RPC for node operators.
  name: Bera-Reth Execution Client
  slug: bera-reth
- description: Berachain execution client based on Go-Ethereum, offered as a Geth-compatible alternative to Bera-Reth for node operators.
  name: Bera-Geth Execution Client
  slug: bera-geth
- description: Berachain's economic coordination layer — Reward Vaults, BGT, and validator boost contracts that turn block emissions into application liquidity rather than passive staking yield.
  name: Proof of Liquidity Protocol
  slug: proof-of-liquidity
- description: Etherscan-style block explorer for Berachain mainnet — view transactions, blocks, contracts, tokens, and verify Solidity source.
  name: Berascan Block Explorer
  slug: berascan-explorer
- description: Berascan instance for the Bepolia testnet, supporting transaction lookup and contract verification for testnet deployments.
  name: Berascan Bepolia Testnet Explorer
  slug: berascan-testnet-explorer
- description: Curated registry of RPC providers, oracles, indexers, wallets, dev IDEs, and SDK packages supported on Berachain.
  name: Berachain Developer Tools
  slug: developer-tools
- description: Registry of core protocol contract addresses on mainnet and Bepolia — Reward Vaults, BGT, HONEY, BERA wrapper, multicall, deterministic deployers, and staking-pool addresses.
  name: Berachain Deployed Contracts
  slug: deployed-contracts
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/berachain/plans/berachain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/berachain-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/berachain/rate-limits/berachain-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/berachain-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/berachain/finops/berachain-finops.yml
  title: ''
  type: FinOps
  url: finops/berachain-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/berachain/beacon-kit/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/berachain/beacon-kit/releases
- group: auth
  href: https://artifacts.apis.io/berachain/security/berachain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/berachain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.berachain.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.berachain.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.berachain.com/build/getting-started/common-resources
- group: docs
  title: ''
  type: APIReference
  url: https://docs.berachain.com/build/getting-started/common-resources
- group: other
  title: ''
  type: Hub
  url: https://hub.berachain.com
- group: other
  title: ''
  type: TestnetHub
  url: https://bepolia.hub.berachain.com
- group: other
  title: ''
  type: Explorer
  url: https://berascan.com
- group: other
  title: ''
  type: TestnetExplorer
  url: https://testnet.berascan.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/berachain
- group: company
  title: ''
  type: Blog
  url: https://blog.berachain.com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/berachain
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/berachain
- group: other
  title: ''
  type: Telegram
  url: https://t.me/berachain
- group: operate
  title: ''
  type: Forums
  url: https://forum.berachain.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.berachain.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.berachain.com/terms
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.berachain.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/berachain/skills
created: '2026-05-23'
description: Berachain is a high-performance EVM-identical Layer 1 blockchain built on BeaconKit consensus with a novel Proof-of-Liquidity (PoL) economic model that routes block rewards into productive liquidity via Reward Vaults. Mainnet launched in early 2025 (chain ID 80094) with a Bepolia testnet (chain ID 80069). Developer surfaces include public JSON-RPC at rpc.berachain.com, BeaconKit consensus client, EVM execution via Bera-Reth and Bera-Geth, Berascan block explorer, indexers (Goldsky, Envio), and dApps such as BEX (DEX) and Bend / Honey.
finops:
- has_sources: false
  method: generated
  name: Berachain Finops
  primary_unit: ''
  service_category: API
  slug: berachain-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/berachain.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.berachain.com over HTTP; 3 tools listed.
  name: Berachain MCP Server
  slug: berachain
modified: '2026-05-23'
name: Berachain
nav: Providers
network: true
overview: 'Berachain is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Layer 1, EVM, Proof of Liquidity, and DeFi.


  Berachain''s developer surface includes documentation, getting-started guide, API reference, GitHub presence, engineering blog, and 19 more developer resources.'
plans:
- name: Berachain Plans Pricing
  plan_count: 1
  slug: berachain-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Berachain Rate Limits
  slug: berachain-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 21.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 40.0
    discoverability: 80.0
    operational_transparency: 23.8
  previous_composite: 20.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/berachain/berachain-2026-06-20T173147.png
security:
- kind: domain-security
  name: Berachain Domain Security
  slug: berachain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: berachain
tags:
- Blockchain
- Layer 1
- EVM
- Proof of Liquidity
- DeFi
- JSON-RPC
- Beacon Kit
website: https://www.berachain.com
---
