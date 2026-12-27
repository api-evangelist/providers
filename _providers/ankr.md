---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Ankr Agentic Access
  operation_count: 26
  slug: ankr-agentic-access
  summary_line: 26 operations · 20 acting
api_count: 4
apis:
- description: AnkrScan is Ankr's multi-chain block explorer covering EVM and non-EVM networks. It is a hosted UI consuming Ankr's Node API and Advanced API and does not currently publish a public REST surface.
  name: AnkrScan Block Explorer
  slug: ankr-block-explorer
- baseURL: https://rpc.ankr.com
  baseurl_source: declared
  description: Liquid staking pool statistics (TVL, APR, holders, supply).
  name: ankr Metrics API
  phrasing_intents:
  - id: getStakingMetrics
    intent: Get staking metrics for all liquid staking tokens
    question: What is the staking yield across all Ankr liquid staking tokens?
  - id: getStakingMetricsByToken
    intent: Get staking metrics for one liquid staking token
    question: What is the staking yield for ankrETH?
  phrasing_ops: 2
  slug: ankr-metrics-api
- baseURL: https://rpc.ankr.com
  baseurl_source: declared
  description: NFT methods — ownership, metadata, holders, and transfer history.
  name: ankr NFT API
  phrasing_intents:
  - id: ankrGetNFTsByOwner
    intent: List NFTs owned by a wallet
    question: Which NFTs does a particular wallet hold across all chains?
  - id: ankrGetNFTMetadata
    intent: Get metadata for one NFT
    question: What is the name and image of a specific NFT?
  - id: ankrGetNFTHolders
    intent: List holders of an NFT contract
    question: Who holds a given NFT contract?
  - id: ankrGetNftTransfers
    intent: List NFT transfers
    question: Who has bought or sold a particular NFT over time?
  phrasing_ops: 4
  slug: ankr-nft-api
- baseURL: https://rpc.ankr.com
  baseurl_source: declared
  description: Query methods — blockchain statistics, blocks, logs, transactions, interactions.
  name: ankr Query API
  phrasing_intents:
  - id: ankrGetBlockchainStats
    intent: Get aggregate blockchain statistics
    question: What are the aggregate stats across all supported blockchains?
  - id: ankrGetBlocks
    intent: Get full block information for a range
    question: Can I fetch the full block data for a range of block heights?
  - id: ankrGetLogs
    intent: Get event logs from a block range
    question: Where can I read the event logs from a set of blocks?
  - id: ankrGetTransactionsByHash
    intent: Get a transaction by hash
    question: How do I look up a transaction when I have its hash?
  - id: ankrGetTransactionsByAddress
    intent: Get a wallet's transaction history
    question: What transactions has a particular wallet address made?
  - id: ankrGetInteractions
    intent: See which chains a wallet has interacted with
    question: Which chains has a given wallet address interacted with?
  phrasing_ops: 6
  slug: ankr-query-api
- baseURL: https://rpc.ankr.com
  baseurl_source: declared
  description: Trustless exchange ratio between native and liquid staking tokens.
  name: ankr Ratio API
  phrasing_intents:
  - id: getTrustlessRatio
    intent: Get the trustless exchange ratio
    question: What is the trustless exchange ratio between ETH and ankrETH?
  phrasing_ops: 1
  slug: ankr-ratio-api
- baseURL: https://rpc.ankr.com
  baseurl_source: declared
  description: Time-based and event-triggered automation tasks.
  name: ankr Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List automation tasks
    question: Which time-based or event-triggered tasks have I set up?
  - id: createTask
    intent: Schedule a contract call
    question: How do I have a contract function run automatically on a schedule?
  - id: getTask
    intent: Get an automation task
    question: What trigger and function does a specific task use?
  - id: deleteTask
    intent: Cancel and delete an automation task
    question: How do I stop a scheduled task before it runs?
  phrasing_ops: 4
  slug: ankr-tasks-api
- baseURL: https://rpc.ankr.com
  baseurl_source: declared
  description: Token methods — balances, prices, holders, currencies, and transfers.
  name: ankr Token API
  phrasing_intents:
  - id: ankrGetAccountBalance
    intent: Get native and ERC-20 balances for a wallet
    question: How much native and ERC-20 token balance does a wallet have across chains?
  - id: ankrGetCurrencies
    intent: List currencies supported by a blockchain
    question: Which currencies does a given blockchain support?
  - id: ankrGetTokenPrice
    intent: Get the current USD price of a token
    question: What is the current USD price of a native or ERC-20 token?
  - id: ankrGetTokenPriceHistory
    intent: Get a token's price history over a time window
    question: How has a token's price changed over the last month?
  - id: ankrGetTokenHolders
    intent: List the holders of an ERC-20 token
    question: Who holds a given ERC-20 token contract?
  - id: ankrGetTokenHoldersCount
    intent: Count the holders of an ERC-20 token
    question: How many holders does an ERC-20 token have?
  - id: ankrGetTokenTransfers
    intent: Get ERC-20 transfer history for an address or token
    question: What ERC-20 transfers has a wallet made?
  phrasing_ops: 7
  slug: ankr-token-api
- baseURL: https://rpc.ankr.com
  baseurl_source: declared
  description: Validator metadata, unbond times, reward release windows.
  name: ankr Validators API
  phrasing_intents:
  - id: getValidators
    intent: List Ankr-operated validators on a chain
    question: Which validators does Ankr operate on Ethereum?
  phrasing_ops: 1
  slug: ankr-validators-api
arazzos:
- description: Read full blocks for a range, then pull event logs from the same range.
  name: Ankr Block And Log Inspection
  slug: ankr-block-log-inspection-workflow
- description: Read a chain's aggregate stats, then its supported currency catalog.
  name: Ankr Chain Overview
  slug: ankr-chain-overview-workflow
- description: Pull a collection's holders and then its transfer history.
  name: Ankr NFT Collection Audit
  slug: ankr-nft-collection-audit-workflow
- description: List the NFTs owned by a wallet, then enrich one with full metadata.
  name: Ankr Wallet NFT Inventory
  slug: ankr-nft-inventory-workflow
- description: Count an ERC-20 token's holders, then list them and read its price.
  name: Ankr Token Holder Distribution
  slug: ankr-token-holder-distribution-workflow
- description: Read a token's current price, then its historical price series.
  name: Ankr Token Price And History
  slug: ankr-token-price-and-history-workflow
- description: Pull a wallet's transactions, then decode the most recent one in full.
  name: Ankr Transaction Deep Dive
  slug: ankr-transaction-deep-dive-workflow
- description: Discover the chains a wallet uses, then pull its transaction history.
  name: Ankr Wallet Cross-Chain Activity
  slug: ankr-wallet-cross-chain-activity-workflow
- description: Read a wallet's token balances and then its recent ERC-20 transfer history.
  name: Ankr Wallet Portfolio Snapshot
  slug: ankr-wallet-portfolio-workflow
artifact_total: 81
asyncapis:
- description: 'AsyncAPI description of Ankr''s WebSocket JSON-RPC surface for blockchain subscriptions. Ankr exposes a single multichain WSS endpoint at `wss://rpc.ankr.com/{chain_slug}/{apiKey}` for every chain its '
  name: Ankr RPC Service — WebSocket Subscriptions
  slug: ankr-asyncapi
- description: ''
  name: Review
  slug: review
collections:
- collection_type: postman
  name: Ankr Advanced API
  slug: postman-ankr-advanced-api
- collection_type: postman
  name: Ankr Contract Automation API
  slug: postman-ankr-automation-api
- collection_type: postman
  name: Ankr RPC Service (Node API)
  slug: postman-ankr-rpc-service
- collection_type: postman
  name: Ankr Liquid Staking API
  slug: postman-ankr-staking-api
- collection_type: open
  name: Ankr Advanced API
  slug: open-ankr-advanced-api
- collection_type: open
  name: Ankr Contract Automation API
  slug: open-ankr-automation-api
- collection_type: open
  name: Ankr Advanced EVM API
  slug: open-ankr-evm-api
- collection_type: open
  name: Ankr Advanced EVM Metrics API
  slug: open-ankr-metrics-api
- collection_type: open
  name: Ankr Advanced EVM NFT API
  slug: open-ankr-nft-api
- collection_type: open
  name: Ankr Advanced EVM Query API
  slug: open-ankr-query-api
- collection_type: open
  name: Ankr Advanced EVM Ratio API
  slug: open-ankr-ratio-api
- collection_type: open
  name: Ankr RPC Service (Node API)
  slug: open-ankr-rpc-service
- collection_type: open
  name: Ankr Liquid Staking API
  slug: open-ankr-staking-api
- collection_type: open
  name: Ankr Advanced EVM Tasks API
  slug: open-ankr-tasks-api
- collection_type: open
  name: Ankr Advanced EVM Token API
  slug: open-ankr-token-api
- collection_type: open
  name: Ankr Advanced EVM Validators API
  slug: open-ankr-validators-api
common:
- group: operate
  href: https://artifacts.apis.io/ankr/changelog/ankr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ankr-changelog.yml
- group: design
  href: https://artifacts.apis.io/ankr/rules/ankr-rules.yml
  title: ''
  type: Spectral
  url: rules/ankr-rules.yml
- group: design
  href: https://artifacts.apis.io/ankr/rules/ankr-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ankr-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ankr/rules/ankr-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ankr-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/ankr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ankr/data-model/ankr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ankr-data-model.yml
- group: design
  href: https://artifacts.apis.io/ankr/errors/ankr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ankr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ankr/conformance/ankr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ankr-conformance.yml
- group: other
  href: https://artifacts.apis.io/ankr/overlays/ankr-metrics-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ankr-metrics-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ankr/llms/ankr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ankr-llms.txt
- group: agent
  href: https://artifacts.apis.io/ankr/mcp/ankr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ankr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ankr/well-known/ankr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ankr-well-known.yml
- group: other
  href: https://artifacts.apis.io/ankr/hosts/ankr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ankr-hosts.yml
- group: build
  href: https://artifacts.apis.io/ankr/integrations/ankr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ankr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ankr/vendors/ankr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ankr-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ankr.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ankr.com/docs/Changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ankr.com/docs/rpc-service/getting-started/basics-premium/
- group: company
  title: ''
  type: Website
  url: https://www.ankr.com/
- group: agent
  href: https://artifacts.apis.io/ankr/agentic-access/ankr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ankr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ankr/security/ankr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ankr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ankr/authentication/ankr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ankr-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ankr/overview
- group: design
  href: https://artifacts.apis.io/ankr/arazzo/ankr-block-log-inspection-workflow.yml
  title: Ankr Block And Log Inspection
  type: Arazzo
  url: arazzo/ankr-block-log-inspection-workflow.yml
- group: design
  href: https://artifacts.apis.io/ankr/arazzo/ankr-chain-overview-workflow.yml
  title: Ankr Chain Overview
  type: Arazzo
  url: arazzo/ankr-chain-overview-workflow.yml
- group: design
  href: https://artifacts.apis.io/ankr/arazzo/ankr-nft-collection-audit-workflow.yml
  title: Ankr NFT Collection Audit
  type: Arazzo
  url: arazzo/ankr-nft-collection-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/ankr/arazzo/ankr-nft-inventory-workflow.yml
  title: Ankr Wallet NFT Inventory
  type: Arazzo
  url: arazzo/ankr-nft-inventory-workflow.yml
- group: design
  href: https://artifacts.apis.io/ankr/arazzo/ankr-token-holder-distribution-workflow.yml
  title: Ankr Token Holder Distribution
  type: Arazzo
  url: arazzo/ankr-token-holder-distribution-workflow.yml
- group: design
  href: https://artifacts.apis.io/ankr/arazzo/ankr-token-price-and-history-workflow.yml
  title: Ankr Token Price And History
  type: Arazzo
  url: arazzo/ankr-token-price-and-history-workflow.yml
- group: design
  href: https://artifacts.apis.io/ankr/arazzo/ankr-transaction-deep-dive-workflow.yml
  title: Ankr Transaction Deep Dive
  type: Arazzo
  url: arazzo/ankr-transaction-deep-dive-workflow.yml
- group: design
  href: https://artifacts.apis.io/ankr/arazzo/ankr-wallet-cross-chain-activity-workflow.yml
  title: Ankr Wallet Cross-Chain Activity
  type: Arazzo
  url: arazzo/ankr-wallet-cross-chain-activity-workflow.yml
- group: design
  href: https://artifacts.apis.io/ankr/arazzo/ankr-wallet-portfolio-workflow.yml
  title: Ankr Wallet Portfolio Snapshot
  type: Arazzo
  url: arazzo/ankr-wallet-portfolio-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.ankr.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.ankr.com/docs/
- group: start
  title: ''
  type: Signup
  url: https://www.ankr.com/rpc/
- group: other
  title: ''
  type: Dashboard
  url: https://www.ankr.com/rpc/projects/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ankr.com/rpc/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.ankr.com/blog/
- group: other
  title: ''
  type: Company
  url: https://www.ankr.com/about/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ankr
- group: operate
  title: ''
  type: Forums
  url: https://discord.com/invite/ankrnetwork
- group: operate
  title: ''
  type: Forums
  url: https://t.me/ankrnetwork
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ankr-network
- group: build
  title: ankr.js (TypeScript SDK)
  type: SDKs
  url: https://github.com/Ankr-network/ankr.js
- group: build
  title: ankr-python-sdk
  type: SDKs
  url: https://github.com/Ankr-network/ankr-python-sdk
- group: build
  title: ankr-sdk-nodejs
  type: SDKs
  url: https://github.com/Ankr-network/ankr-sdk-nodejs
- group: build
  title: Ankr Mirage Unity SDK
  type: SDKs
  url: https://github.com/Ankr-network/game-unity-sdk
- group: build
  title: Ankr Mirage Unreal SDK
  type: SDKs
  url: https://github.com/Ankr-network/game-unreal-sdk
- group: build
  title: Ankr Mirage Unreal Aptos SDK
  type: SDKs
  url: https://github.com/Ankr-network/game-unreal-aptos-sdk
- group: build
  title: Ankr Compound SDK
  type: SDKs
  url: https://github.com/Ankr-network/ankr-compound-sdk
- group: build
  title: AnkrScan Go SDK
  type: SDKs
  url: https://github.com/Ankr-network/ankrscan-sdk
- group: build
  title: Ankr CLI
  type: CLI
  url: https://github.com/Ankr-network/ankr-cli
- group: build
  title: Ankr Docs source
  type: SourceCode
  url: https://github.com/Ankr-network/ankr-docs
- group: build
  title: Ankr Erigon fork
  type: SourceCode
  url: https://github.com/Ankr-network/erigon
- group: other
  title: AnkrScan
  type: BlockExplorer
  url: https://ankrscan.io
- group: docs
  title: API Reference
  type: Documentation
  url: https://api-docs.ankr.com/reference/
- group: docs
  title: API Reference llms.txt
  type: Documentation
  url: https://api-docs.ankr.com/llms.txt
- group: operate
  title: ''
  type: Status
  url: https://status.ankr.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ankr.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ankr.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/ankr/plans/ankr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ankr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ankr/rate-limits/ankr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ankr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ankr/finops/ankr-finops.yml
  title: ''
  type: FinOps
  url: finops/ankr-finops.yml
- group: design
  href: https://artifacts.apis.io/ankr/vocabulary/ankr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ankr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ankr/rules/ankr-rules.yml
  title: ''
  type: SpectralRules
  url: rules/ankr-rules.yml
- group: commercial
  href: https://artifacts.apis.io/ankr/terms/ankr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ankr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ankr/eligibility/ankr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ankr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ankr/ai-preferences/ankr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ankr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ankr/data-license/ankr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ankr-data-license.yml
coverage:
  checked: '2026-12-06'
  detail: Documentation llms.txt endpoint returns 401 Unauthorized, indicating API access is gated behind authentication.
  evidence:
  - status: 401
    url: https://api-docs.ankr.com/llms.txt
  reason: auth-required
  state: gated
created: '2026-05-25'
description: Ankr is a Web3 infrastructure provider whose multichain RPC, Advanced API, liquid staking, contract automation, and Rollup-as-a-Service products serve developers, exchanges, and enterprises across 80+ blockchains. The Node API exposes JSON-RPC and WebSocket endpoints at rpc.ankr.com/{chain}; the Advanced API (AAPI) layers an indexed query surface across 19 EVM mainnets for NFT, token, and historical-data reads. Ankr also operates liquid staking pools (ankrETH, ankrBNB, ankrPOL, ankrAVAX, ankrFTM, ankrDOT, ankrFLOW), a contract automation service on BNB Smart Chain, and an enterprise Rollup-as-a-Service practice that supports OP Stack, Polygon CDK, and Arbitrum Orbit variants. Infrastructure runs as a global DePIN of bare-metal nodes in 30+ regions serving roughly 8 billion daily RPC requests.
examples:
- key_count: 3
  name: Ankr Eth Rpc Call Example
  slug: ankr-eth-rpc-call-example
- key_count: 2
  name: Ankr Get Account Balance Example
  slug: ankr-get-account-balance-example
- key_count: 2
  name: Ankr Get Nfts By Owner Example
  slug: ankr-get-nfts-by-owner-example
features:
- 80+ blockchain networks behind a single multichain RPC surface (rpc.ankr.com/{chain})
- Average response time of 56ms with claimed 99.99% uptime across a 30+ region DePIN
- 8 billion daily RPC requests served as of May 2026
- Public Plan free with anonymous IP-scoped throttling — production should use Premium
- Premium Plan multiplies Node API throughput x50 and Advanced API x30
- WebSocket (WSS) endpoints, archive access, IP whitelisting, and multi-project statistics
- Advanced API — indexed JSON-RPC over 19 EVM mainnets exposing NFT, Token, and Query methods
- ankr_getAccountBalance returns native + ERC-20 balances across multiple chains in one call
- ankr_getNFTsByOwner / ankr_getNFTMetadata / ankr_getNFTHolders / ankr_getNftTransfers
- ankr_getTokenPrice and ankr_getTokenPriceHistory for on-chain pricing without third-party
- ankr_getLogs and ankr_getTransactionsByAddress for indexer-grade history reads
- Liquid staking on 7+ chains via ankrETH, ankrBNB, ankrPOL, ankrAVAX, ankrFTM, ankrDOT, ankrFLOW
- Liquid Staking RESTful metrics API (https://api.staking.ankr.com/v1.0/metrics)
- Trustless ratio oracles and PancakeSwap price oracle for ankr* tokens
- Smart Contract Automation on BNB Smart Chain with CRON + event triggers
- Rollup-as-a-Service (RaaS) — OP Stack, Polygon CDK, Arbitrum Orbit and custom appchains
- Bitcoin Secured Infrastructure for chains anchoring security to Bitcoin
- Enterprise DVN infrastructure on LayerZero for cross-chain messaging
- Recent RPC launches — HyperEVM, Unichain, AB Chain, Kite (AI Payment Blockchain)
- Powers AI / blockchain integrations including ChainGPT AI Hub V2 (March 2026)
- SDKs — ankr.js (TypeScript), ankr-python-sdk, Mirage Unity SDK, Mirage Unreal SDK
- AnkrScan multi-chain block explorer at ankrscan.io
- Open-source Erigon and BSC-Erigon forks operated for archive workloads
finops:
- has_sources: true
  method: derived
  name: Ankr Finops
  primary_unit: 1,000 requests (700,000 api credits)
  service_category: ''
  slug: ankr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ankr.png
json_schemas:
- name: Ankr Account Balance
  property_count: 2
  slug: ankr-account-balance
- name: Ankr NFT Asset
  property_count: 10
  slug: ankr-nft-asset
- name: Ankr Liquid Staking Metrics
  property_count: 6
  slug: ankr-staking-metrics
json_structures:
- name: Ankr Account Balance Structure
  property_count: 0
  slug: ankr-account-balance-structure
jsonld:
- class_count: 25
  name: Ankr Context
  property_count: 5
  slug: ankr-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ankr.com over HTTP.
  name: Ankr MCP Server
  slug: ankr
modified: '2026-09-16'
name: Ankr
nav: Providers
network: true
overview: 'Ankr publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Metrics API, NFT API, Query API, and 5 more. Tagged areas include Web3, EVM, NFT, Real-Time, and Ethereum.


  The Ankr catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Ankr''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, signup flow, pricing, and 62 more developer resources.'
plans:
- name: Ankr Plans Pricing
  plan_count: 12
  slug: ankr-plans-pricing
- name: Ankr Price Estimates
  plan_count: 0
  slug: ankr-price-estimates
random_paper: 28
rate_limits:
- limit_count: 5
  name: Ankr Rate Limits
  slug: ankr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Ankr — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: ankr-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ankr — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ankr-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Ankr API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 1
    info: 0
    warn: 3
  slug: ankr-rules
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.56
  coverage:
    artifact_dirs: 44
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 45.5
    contract_quality: 73.6
    developer_ergonomics: 81.9
    discoverability: 81.7
    operational_transparency: 26.2
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ankr/ankr-2026-06-20T172009.png
security:
- kind: authentication
  name: Ankr Authentication
  slug: ankr-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Ankr Domain Security
  slug: ankr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: automation
  slug: ankr-automation
  url: https://artifacts.apis.io/ankr/skills/ankr-automation.md
- name: ankr-fetch-address-activity
  slug: ankr-fetch-address-activity
  url: https://artifacts.apis.io/ankr/skills/ankr-fetch-address-activity.md
- name: ankr-get-token-price-and-history
  slug: ankr-get-token-price-and-history
  url: https://artifacts.apis.io/ankr/skills/ankr-get-token-price-and-history.md
- name: ankr-manage-tasks
  slug: ankr-manage-tasks
  url: https://artifacts.apis.io/ankr/skills/ankr-manage-tasks.md
slug: ankr
tags:
- Web3
- EVM
- NFT
- Real-Time
- Ethereum
website: https://www.ankr.com/
---
