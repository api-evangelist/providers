---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: partial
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
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Blockscout Agentic Access
  operation_count: 57
  slug: blockscout-agentic-access
  summary_line: 57 operations · 1 acting
api_count: 1
apis:
- description: Recommended REST API on each Blockscout instance. Endpoints cover blocks, transactions, addresses, tokens, smart-contract verification, and more. Path varies by chain (eth, optimism, base, etc.). Free
  name: Blockscout REST API v2
  slug: rest-api-v2
- description: GraphQL API exposing blocks, transactions, addresses, and tokens.
  name: Blockscout GraphQL API
  slug: graphql-api
- description: Drop-in Etherscan-style RPC API (action / module query parameters) for easy migration.
  name: Blockscout Etherscan-Compatible API
  slug: etherscan-compatible-api
- description: Hosted multi-chain Blockscout API with unified routes, plans, and credit-based metering. Replaces the older MyAccount API; old keys do not work on PRO routes.
  name: Blockscout PRO API
  slug: pro-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Addresses API from Blockscout — 15 operation(s) for addresses.
  name: Blockscout Addresses API
  phrasing_intents:
  - id: get_addresses
    intent: List native coin holders
    question: Which addresses hold the native coin on this chain?
  - id: get_address
    intent: Get address info
    question: What is the basic information for an address?
  - id: get_address_counters
    intent: Get address counters
    question: What are the transaction and token counters for an address?
  - id: get_address_txs
    intent: List an address's transactions
    question: What transactions has an address sent or received?
  - id: get_address_token_transfers
    intent: List an address's token transfers
    question: Which token transfers involve an address?
  - id: get_address_internal_txs
    intent: List an address's internal transactions
    question: What internal transactions did an address participate in?
  - id: get_address_logs
    intent: List an address's contract logs
    question: Which contract events has an address triggered?
  - id: get_address_blocks_validated
    intent: List blocks an address validated
    question: Which blocks has an address been a validator for?
  phrasing_ops: 15
  slug: blockscout-addresses-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Blocks API from Blockscout — 4 operation(s) for blocks.
  name: Blockscout Blocks API
  phrasing_intents:
  - id: get_blocks
    intent: List blocks
    question: How do I get blocks from a blockchain explorer's API?
  - id: get_block
    intent: Get a block
    question: What is the timestamp and difficulty of a block?
  - id: get_block_txs
    intent: List a block's transactions
    question: Which transactions were included in a block?
  - id: get_block_withdrawals
    intent: List a block's withdrawals
    question: Which withdrawals were processed in a block?
  phrasing_ops: 4
  slug: blockscout-blocks-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  description: The CelestiaService API from Blockscout — 3 operation(s) for celestiaservice.
  name: Blockscout CelestiaService API
  phrasing_intents:
  - id: CelestiaService_GetBlob
    intent: Get a Celestia blob
    question: Can I fetch a Celestia blob by its commitment?
  - id: CelestiaService_GetL2BatchMetadata
    intent: Get L2 batch metadata
    question: Can I read the L2 batch metadata for a namespace at a height?
  - id: Health_Check
    intent: Check service health
    question: Is the Celestia service up?
  phrasing_ops: 3
  slug: blockscout-celestiaservice-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  description: The Config API from Blockscout — 1 operation(s) for config.
  name: Blockscout Config API
  phrasing_intents:
  - id: get_json_rpc_url
    intent: Get the JSON-RPC URL
    question: What JSON-RPC endpoint does BlockScout use?
  phrasing_ops: 1
  slug: blockscout-config-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Internal Transactions API from Blockscout — 1 operation(s) for internal transactions.
  name: Blockscout Internal Transactions API
  phrasing_intents:
  - id: get_internal_transactions
    intent: List internal transactions
    question: What internal transactions happened on a contract?
  phrasing_ops: 1
  slug: blockscout-internal-transactions-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Main Page API from Blockscout — 3 operation(s) for main page.
  name: Blockscout Main Page API
  phrasing_intents:
  - id: get_main_page_txs
    intent: List transactions on the main page
    question: What transactions are shown on the main page?
  - id: get_main_page_tokens
    intent: List blocks on the main page
    question: Which blocks are shown on the main page?
  - id: get_indexing_status
    intent: Check indexing status
    question: Is indexing up to date?
  phrasing_ops: 3
  slug: blockscout-main-page-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Proxy API from Blockscout — 1 operation(s) for proxy.
  name: Blockscout Proxy API
  phrasing_intents:
  - id: get_account_abstraction_status
    intent: Check account abstraction indexing status
    question: Is account abstraction indexing on for this network?
  phrasing_ops: 1
  slug: blockscout-proxy-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  description: The Search API from Blockscout — 2 operation(s) for search.
  name: Blockscout Search API
  phrasing_intents:
  - id: search
    intent: Search the blockchain explorer
    question: How do I look up a transaction hash on the explorer?
  - id: searchRedirect
    intent: Check a search term's redirect
    question: Does searching for a term go straight to a result?
  phrasing_ops: 2
  slug: blockscout-search-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Smart Contracts API from Blockscout — 3 operation(s) for smart contracts.
  name: Blockscout Smart Contracts API
  phrasing_intents:
  - id: get_smart_contracts
    intent: Search verified smart contracts
    question: Can I search verified smart contracts by name or address?
  - id: get_smart_contracts_counters
    intent: Get verified smart contract totals
    question: How many verified smart contracts are there?
  - id: get_smart_contract
    intent: Get a verified smart contract
    question: Can I look up a verified contract by its address?
  phrasing_ops: 3
  slug: blockscout-smart-contracts-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: The Stats API from Blockscout — 3 operation(s) for stats.
  name: Blockscout Stats API
  phrasing_intents:
  - id: get_stats
    intent: Get network transaction and block stats
    question: How many transactions and blocks has the network processed?
  - id: get_txs_chart
    intent: Get a transactions chart over time
    question: Can I see a chart of transactions over time?
  - id: get_market_chart
    intent: Get a market chart over time
    question: Can I see a chart of market data over time?
  phrasing_ops: 3
  slug: blockscout-stats-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Token Transfers API from Blockscout — 1 operation(s) for token transfers.
  name: Blockscout Token Transfers API
  phrasing_intents:
  - id: get_token_transfers
    intent: List token transfers
    question: Which ERC-20 token transfers happened on a blockchain?
  phrasing_ops: 1
  slug: blockscout-token-transfers-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  description: The Tokens API from Blockscout — 11 operation(s) for tokens.
  name: Blockscout Tokens API
  phrasing_intents:
  - id: get_tokens_list
    intent: List ERC-20 and ERC-721 tokens
    question: Which ERC-20 tokens are tracked on this chain?
  - id: get_token
    intent: Get token details
    question: What is the name, symbol and decimals of a token?
  - id: get_token_token_transfers
    intent: List a token's transfers
    question: Who has sent and received a token over time?
  - id: get_token_holders
    intent: List a token's holders
    question: Who holds a token, and how much?
  - id: get_token_counters
    intent: Get token holder and transaction counts
    question: How many holders and transactions does a token have?
  - id: get_nft_instances
    intent: List NFT instances of a token
    question: Which NFT instances exist for a token contract?
  - id: get_nft_instance
    intent: Get an NFT instance
    question: What is the metadata of a specific NFT?
  - id: get_nft_instance_transfers
    intent: List transfers of an NFT instance
    question: Who has owned a specific NFT over time?
  phrasing_ops: 11
  slug: blockscout-tokens-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Transactions API from Blockscout — 8 operation(s) for transactions.
  name: Blockscout Transactions API
  phrasing_intents:
  - id: get_txs
    intent: List transactions
    question: How do I list all transactions on a chain?
  - id: get_tx
    intent: Get a transaction
    question: How do I look up one transaction by its hash?
  - id: get_transaction_token_transfers
    intent: List token transfers in a transaction
    question: Which tokens were transferred in a transaction?
  - id: get_transaction_internal_txs
    intent: List internal transactions in a transaction
    question: What internal transactions happened inside a transaction?
  - id: get_transaction_logs
    intent: List logs emitted by a transaction
    question: Which events did a transaction emit?
  - id: get_transaction_raw_trace
    intent: Get the raw trace of a transaction
    question: Can I see the raw execution trace of a transaction?
  - id: get_transaction_state_changes
    intent: List state changes a transaction caused
    question: Which contract state did a transaction change?
  - id: get_transaction_summary
    intent: Get a human-readable summary of a transaction
    question: Can I get a plain-language summary of a transaction?
  phrasing_ops: 8
  slug: blockscout-transactions-api
- baseURL: https://eth.blockscout.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Withdrawals API from Blockscout — 1 operation(s) for withdrawals.
  name: Blockscout Withdrawals API
  phrasing_intents:
  - id: get_withdrawals
    intent: List withdrawals
    question: What withdrawals have I made?
  phrasing_ops: 1
  slug: blockscout-withdrawals-api
artifact_total: 42
collections:
- collection_type: open
  name: BlockScout Addresses API
  slug: open-blockscout-addresses-api
- collection_type: open
  name: BlockScout Addresses Blocks API
  slug: open-blockscout-blocks-api
- collection_type: open
  name: BlockScout Addresses CelestiaService API
  slug: open-blockscout-celestiaservice-api
- collection_type: open
  name: BlockScout Addresses Config API
  slug: open-blockscout-config-api
- collection_type: open
  name: BlockScout Addresses Internal Transactions API
  slug: open-blockscout-internal-transactions-api
- collection_type: open
  name: BlockScout Addresses Main Page API
  slug: open-blockscout-main-page-api
- collection_type: open
  name: BlockScout Addresses Proxy API
  slug: open-blockscout-proxy-api
- collection_type: open
  name: BlockScout Addresses Search API
  slug: open-blockscout-search-api
- collection_type: open
  name: BlockScout Addresses Smart Contracts API
  slug: open-blockscout-smart-contracts-api
- collection_type: open
  name: BlockScout Addresses Stats API
  slug: open-blockscout-stats-api
- collection_type: open
  name: BlockScout Addresses Token Transfers API
  slug: open-blockscout-token-transfers-api
- collection_type: open
  name: BlockScout Addresses Tokens API
  slug: open-blockscout-tokens-api
- collection_type: open
  name: BlockScout Addresses Transactions API
  slug: open-blockscout-transactions-api
- collection_type: open
  name: BlockScout Addresses Withdrawals API
  slug: open-blockscout-withdrawals-api
- collection_type: open
  name: BlockScout API
  slug: open-blockscout
common:
- group: other
  href: https://artifacts.apis.io/blockscout/capabilities/blockscout-capability-edges.yml
  title: Blockscout Business Capability Map
  type: CapabilityMap
  url: capabilities/blockscout-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.blockscout.com/
- group: agent
  href: https://artifacts.apis.io/blockscout/agentic-access/blockscout-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blockscout-agentic-access.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://mcp.blockscout.com/mcp
- group: agent
  href: https://artifacts.apis.io/blockscout/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/blockscout/finops/blockscout-x402.yml
  title: ''
  type: x402
  url: finops/blockscout-x402.yml
- group: auth
  href: https://artifacts.apis.io/blockscout/security/blockscout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockscout-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blockscout
- group: start
  title: ''
  type: Portal
  url: https://www.blockscout.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blockscout.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.blockscout.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/blockscout
- group: commercial
  href: https://artifacts.apis.io/blockscout/plans/blockscout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blockscout-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blockscout/rate-limits/blockscout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blockscout-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blockscout/finops/blockscout-finops.yml
  title: ''
  type: FinOps
  url: finops/blockscout-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://dev.blockscout.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.blog.blockscout.com/rss/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blockscout/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blockscout/mcp-server
created: '2026-05-08'
description: Blockscout is an open-source EVM blockchain explorer covering 1,000+ L1, L2, and L3 EVM chains. Each Blockscout instance exposes a REST v1 API (legacy), REST v2 API (recommended), GraphQL API, and an Etherscan-compatible API. The hosted Blockscout PRO API at dev.blockscout.com provides multi-chain access with unified routes, plans, and credit-based metering.
finops:
- has_sources: true
  method: generated
  name: Blockscout Finops
  primary_unit: ''
  service_category: Crypto Explorer
  slug: blockscout-finops
  template: false
- has_sources: false
  method: probed
  name: Blockscout X402
  primary_unit: ''
  service_category: ''
  slug: blockscout-x402
  template: false
graphqls:
- description: GraphQL API exposing blocks, transactions, addresses, and tokens.
  name: Blockscout GraphQL API
  slug: blockscout-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blockscout.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-08'
name: Blockscout
nav: Providers
network: true
overview: 'Blockscout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Addresses API, Blocks API, CelestiaService API, and 15 more. Tagged areas include Blockscout, Web3, Explorer, Open Source, and EVM.


  The Blockscout catalog on APIs.io includes 1 Spectral governance ruleset.


  Blockscout''s developer surface includes developer portal, documentation, GitHub presence, engineering blog, and 15 more developer resources.'
plans:
- name: Blockscout Plans Pricing
  plan_count: 4
  slug: blockscout-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Blockscout Rate Limits
  slug: blockscout-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Blockscout API Rules
  rule_count: 46
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 8
  slug: blockscout-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.55
  coverage:
    artifact_dirs: 21
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.6
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blockscout/blockscout-2026-06-20T173404.png
security:
- kind: domain-security
  name: Blockscout Domain Security
  slug: blockscout-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: blockscout
tags:
- Blockscout
- Web3
- Explorer
- Open Source
- EVM
- Multi-Chain
- GraphQL
- REST
- Etherscan-Compatible
- MCP
- Agent Skills
- x402
- Agent-Native
website: https://www.blockscout.com/
---
