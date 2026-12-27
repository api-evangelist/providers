---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Standard Ethereum JSON-RPC 2.0 interface to the Bitfinity EVM mainnet (Chain ID 355110). Supports the standard eth_*, net_*, and web3_* method namespaces for reading chain state, submitting transactio
  name: Bitfinity EVM JSON-RPC
  slug: bitfinity-evm-json-rpc
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.blog.bitfinity.network/rss/
- group: company
  title: ''
  type: Website
  url: https://bitfinity.network
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bitfinity.network/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitfinity.network/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bitfinity.network/getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.bitfinity.network/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitfinity-network
- group: operate
  title: ''
  type: Support
  url: https://discord.bitfinity.network/
- group: start
  title: ''
  type: SignUp
  url: https://wallet.bitfinity.network/
- group: build
  href: https://artifacts.apis.io/infinityswap/packages/infinityswap-packages.yml
  title: ''
  type: Packages
  url: packages/infinityswap-packages.yml
- group: build
  href: https://artifacts.apis.io/infinityswap/packages/infinityswap-packages.yml
  title: ''
  type: SDKs
  url: packages/infinityswap-packages.yml
- group: start
  href: https://artifacts.apis.io/infinityswap/sandbox/infinityswap-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/infinityswap-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/infinityswap/authentication/infinityswap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infinityswap-authentication.yml
- group: design
  href: https://artifacts.apis.io/infinityswap/conventions/infinityswap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infinityswap-conventions.yml
- group: design
  href: https://artifacts.apis.io/infinityswap/conformance/infinityswap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infinityswap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infinityswap/llms/infinityswap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinityswap-llms.txt
- group: auth
  href: https://artifacts.apis.io/infinityswap/security/infinityswap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinityswap-domain-security.yml
created: '2026-07-17'
description: InfinitySwap is now Bitfinity Network, a next-generation Ethereum Virtual Machine (EVM) that serves as a Layer 2 for Bitcoin and Bitcoin on-chain assets, built on the Internet Computer (ICP). Bitfinity delivers high-throughput (1000+ TPS) EVM execution with full Ethereum tooling compatibility (MetaMask, Remix, Hardhat) exposed through a standard Ethereum JSON-RPC endpoint, letting developers deploy Solidity smart contracts and bridge BTC, ckBTC, and other assets. The project also maintains the Bitfinity Wallet, the Bitfusion bridging SDK, canister SDKs for the Internet Computer, and the InfinitySwap decentralized exchange heritage. Backed by Polychain, it targets DeFi builders who want Bitcoin-secured, EVM-compatible infrastructure.
image: https://avatars.githubusercontent.com/u/83953010?v=4
layout: provider
modified: '2026-10-06'
name: InfinitySwap
nav: Providers
network: true
overview: 'InfinitySwap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Blockchain, Ethereum, and EVM.


  InfinitySwap''s developer surface includes documentation, getting-started guide, engineering blog, support, signup flow, sandbox, authentication, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.21
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 17.2
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infinityswap/infinityswap-2026-07-25T222407.png
security:
- kind: authentication
  name: InfinitySwap Authentication
  slug: infinityswap-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: InfinitySwap Domain Security
  slug: infinityswap-domain-security
  summary_line: TLSv1.3 · HSTS
slug: infinityswap
tags:
- Company
- DeFi
- Blockchain
- Ethereum
- EVM
- Bitcoin
- Layer 2
- Internet Computer
- Smart Contracts
- JSON-RPC
- Web3
- Cryptocurrency
website: https://bitfinity.network
---
