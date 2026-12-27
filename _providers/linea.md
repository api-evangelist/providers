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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Linea Agentic Access
  operation_count: 6
  slug: linea-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Standard Ethereum JSON-RPC API plus Linea-specific extensions available at the public endpoint rpc.linea.build. Supports all eth_* methods (eth_blockNumber, eth_getBlockByNumber, eth_sendRawTransactio
  name: Linea JSON-RPC API
  slug: json-rpc-api
- description: Blockchain data APIs for Linea Mainnet backed by two explorer surfaces. The Lineascan (lineascan.build) explorer uses the Etherscan API V2 interface (chain ID 59144) with modules covering accounts (na
  name: Linea Explorer API (Lineascan / Blockscout)
  slug: explorer-api
- baseURL: https://rpc.linea.build
  baseurl_source: declared
  description: Token price history
  name: Linea Prices API
  slug: linea-prices-api
- baseURL: https://rpc.linea.build
  baseurl_source: declared
  description: ERC-20 token metadata and information
  name: Linea Tokens API
  slug: linea-tokens-api
- description: Public JSON-RPC endpoint for the Linea Sepolia testnet (chain ID 59141), used for application development, prover-changes testing, and bridge integration before deploying to mainnet.
  name: Linea Sepolia Testnet JSON-RPC
  slug: sepolia-rpc
- description: Official TypeScript SDK for interacting with Linea — message-service helpers, bridge claim flows, and L1/L2 utility methods used by app developers and bridge integrators.
  name: Linea SDK
  slug: linea-sdk
artifact_total: 41
collections:
- collection_type: open
  name: Linea Token Prices API
  slug: open-linea-prices-api
- collection_type: open
  name: Linea Token Prices Tokens API
  slug: open-linea-tokens-api
common:
- group: company
  title: ''
  type: Website
  url: https://linea.build
- group: agent
  href: https://artifacts.apis.io/linea/agentic-access/linea-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linea-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/linea/security/linea-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linea-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linea/security/linea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linea-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://linea.build
- group: docs
  title: ''
  type: Documentation
  url: https://docs.linea.build
- group: docs
  title: ''
  type: APIReference
  url: https://docs.linea.build/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.linea.build/get-started/build/quickstart/deploy
- group: other
  title: ''
  type: Explorer
  url: https://lineascan.build
- group: other
  title: ''
  type: Testnet
  url: https://sepolia.lineascan.build
- group: other
  title: ''
  type: Bridge
  url: https://bridge.linea.build
- group: commercial
  title: ''
  type: Pricing
  url: https://etherscan.io/apis?id=59144
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ConsenSys
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Consensys
- group: company
  title: ''
  type: XTwitter
  url: https://x.com/lineabuild
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/linea
- group: commercial
  href: https://artifacts.apis.io/linea/plans/linea-plans.yml
  title: ''
  type: Plans
  url: plans/linea-plans.yml
- group: operate
  href: https://artifacts.apis.io/linea/rate-limits/linea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linea-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/linea/finops/linea-finops.yml
  title: ''
  type: FinOps
  url: finops/linea-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.linea.build/api
- group: company
  title: ''
  type: Blog
  url: https://linea.build/blog
created: '2026-06-13'
description: 'Linea is ConsenSys'' ZK-EVM Layer 2 network built on Ethereum, offering low fees, fast finality, and full EVM compatibility. Developers access on-chain data through three complementary API surfaces: a public JSON-RPC endpoint (rpc.linea.build) supporting all standard Ethereum methods plus Linea-specific extensions (linea_estimateGas, linea_getProof), a REST Token API (token-api.linea.build) for ERC-20 token metadata and price history, and the Lineascan block explorer API (Etherscan V2-compatible) for transactions, blocks, addresses, token transfers, event logs, and contract verification across Linea Mainnet (chainId 59144) and Sepolia testnet (chainId 59141).'
examples:
- key_count: 3
  name: Get Token By Address
  slug: get-token-by-address
- key_count: 3
  name: Get Token Prices
  slug: get-token-prices
- key_count: 3
  name: Get Tokens
  slug: get-tokens
features:
- description: Full Ethereum JSON-RPC compatibility means existing Hardhat, Foundry, Truffle, ethers.js, viem, and web3.py tooling works unchanged on Linea.
  name: EVM-compatible JSON-RPC
- description: linea_estimateGas returns baseFeePerGas, priorityFeePerGas, and gasLimit including L1 finalization costs, enabling accurate fee budgeting on the ZK rollup.
  name: Linea-specific gas estimation
- description: Built-in account abstraction bundler methods (eth_sendUserOperation, eth_estimateUserOperationGas, Pimlico extensions) available on the public RPC.
  name: ERC-4337 bundler endpoint
- description: Dedicated REST service at token-api.linea.build for ERC-20 token listings, metadata, security scoring, and 24-hour price history without requiring an API key.
  name: Token REST API
- description: Lineascan implements the Etherscan API V2 interface, giving access to all standard explorer modules (accounts, transactions, contracts, tokens, logs, stats) via chain ID 59144.
  name: Etherscan-compatible explorer API
- description: Both Lineascan (Etherscan-style) and a Blockscout instance provide redundant explorer APIs with REST and GraphQL options.
  name: Dual explorer surfaces
finops:
- has_sources: true
  method: generated
  name: Linea Finops
  primary_unit: ''
  service_category: Blockchain
  slug: linea-finops
  template: false
graphqls:
- description: 'The Linea GraphQL API is provided by the Blockscout-based block explorer at `explorer.linea.build`. It exposes blockchain data for Linea Mainnet (chain ID 59144) through a GraphQL interface, enabling '
  name: Linea GraphQL API
  slug: linea-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linea.png
integrations:
- description: Managed Linea RPC nodes with private endpoints and higher rate limits via MetaMask developer services.
  name: Infura
- description: Alchemy provides Linea RPC nodes with enhanced APIs, webhooks, and developer tooling.
  name: Alchemy
- description: Subgraphs can index Linea events for custom GraphQL queries over protocol data.
  name: The Graph
- description: Linea on-chain data is queryable via Dune for SQL-based analytics and dashboards.
  name: Dune Analytics
- description: Standard EVM development frameworks connect to Linea RPC without modification.
  name: Hardhat and Foundry
- description: Price oracles deployed on Linea provide on-chain price feeds for DeFi protocols.
  name: Chainlink and Pyth
json_schemas:
- name: PriceResponse
  property_count: 2
  slug: price-response
- name: TokenPage
  property_count: 2
  slug: token-page
- name: TokenResponse
  property_count: 10
  slug: token-response
jsonld:
- class_count: 5
  name: Linea Context
  property_count: 18
  slug: linea-context
layout: provider
modified: '2026-09-16'
name: Linea
nav: Providers
network: true
overview: 'Linea publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Prices API, Tokens API, and 4 more. Tagged areas include Blockchain, Ethereum, Layer 2, zkEVM, and Web3.


  The Linea catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Linea''s developer surface includes developer portal, documentation, API reference, getting-started guide, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Linea Plans
  plan_count: 8
  slug: linea-plans
random_paper: 1
rate_limits:
- limit_count: 10
  name: Linea Rate Limits
  slug: linea-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Linea — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: linea-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 40.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.12
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 63.3
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/linea/linea-2026-06-20T184539.png
security:
- kind: domain-security
  name: Linea Domain Security
  slug: linea-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Linea Vulnerability Disclosure
  slug: linea-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: linea
tags:
- Blockchain
- Ethereum
- Layer 2
- zkEVM
- Web3
- DeFi
- Smart Contracts
- JSON-RPC
- Tokens
- ConsenSys
use_cases:
- description: Query token balances, prices, and swap activity to power DEX front-ends, yield dashboards, and portfolio trackers on Linea.
  name: DeFi application development
- description: Deploy EVM contracts using standard tooling and verify source code via the Lineascan API for public transparency.
  name: Smart contract deployment and verification
- description: Track address activity, internal transactions, and ERC-20 transfers in real time for wallets, compliance, and analytics.
  name: Transaction monitoring
- description: Use linea_estimateGas to accurately budget L1+L2 costs before submitting transactions, avoiding under-gas failures.
  name: Gas cost optimization
- description: Pull token holder lists, supply data, price history, and security scores to build on-chain analytics and due-diligence tools.
  name: Token analytics
- description: Track deposit and withdrawal transactions across the Linea canonical bridge to Ethereum mainnet.
  name: Cross-chain bridge monitoring
website: https://linea.build
---
