---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Covalent Agentic Access
  operation_count: 96
  slug: covalent-agentic-access
  summary_line: 96 operations · 10 acting
api_count: 5
apis:
- description: WebSocket channels for Hyperliquid markets including l2Book (wire-equal to the public feed), l2BookDiff (GoldRush-exclusive differential updates), and l4Book (order-level GoldRush-exclusive channel) p
  name: GoldRush Hyperliquid WebSocket API
  slug: goldrush-hyperliquid-websocket-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Manage ABI definitions used for log and function decoding.
  name: Covalent ABI API
  slug: covalent-abi-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: x402-priced data endpoints.
  name: Covalent Data API
  slug: covalent-data-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Manage destination connections (ClickHouse, Kafka, S3/GCS/R2, Postgres, SQS, Webhook).
  name: Covalent Destinations API
  slug: covalent-destinations-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: List and search x402 endpoints exposed by GoldRush.
  name: Covalent Discovery API
  slug: covalent-discovery-api
- baseURL: https://hypercore.goldrushdata.com
  baseurl_source: contract
  description: Dispatching POST endpoint for Hyperliquid info types.
  name: Covalent Info API
  slug: covalent-info-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: NFTs held by an address and collection ownership checks.
  name: Covalent NFT API
  slug: covalent-nft-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Create, list, update, and delete data pipelines.
  name: Covalent Pipelines API
  slug: covalent-pipelines-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Transaction lookups by address, block, and time bucket.
  name: Covalent Transactions API
  slug: covalent-transactions-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: Manage SQL transforms applied to decoded events before delivery.
  name: Covalent Transforms API
  slug: covalent-transforms-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The check-ownership-in-nft-collection API from Covalent — 1 operation(s) for check-ownership-in-nft-collection.
  name: Covalent Check Ownership In Nft Collection API
  slug: covalent-check-ownership-in-nft-collection-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The check-ownership-in-nft-collection-token API from Covalent — 1 operation(s) for check-ownership-in-nft-collection-token.
  name: Covalent Check Ownership In Nft Collection Token API
  slug: covalent-check-ownership-in-nft-collection-token-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-a-block API from Covalent — 1 operation(s) for get-a-block.
  name: Covalent Get A Block API
  slug: covalent-get-a-block-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-a-transaction API from Covalent — 1 operation(s) for get-a-transaction.
  name: Covalent Get A Transaction API
  slug: covalent-get-a-transaction-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-address-activity API from Covalent — 1 operation(s) for get-address-activity.
  name: Covalent Get Address Activity API
  slug: covalent-get-address-activity-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-all-chain-statuses API from Covalent — 1 operation(s) for get-all-chain-statuses.
  name: Covalent Get All Chain Statuses API
  slug: covalent-get-all-chain-statuses-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-all-chains API from Covalent — 1 operation(s) for get-all-chains.
  name: Covalent Get All Chains API
  slug: covalent-get-all-chains-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-all-transactions-in-a-block API from Covalent — 2 operation(s) for get-all-transactions-in-a-block.
  name: Covalent Get All Transactions In A Block API
  slug: covalent-get-all-transactions-in-a-block-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-all-transactions-in-a-block-by-page API from Covalent — 1 operation(s) for get-all-transactions-in-a-block-by-page.
  name: Covalent Get All Transactions In A Block By Page API
  slug: covalent-get-all-transactions-in-a-block-by-page-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-allchains-balances API from Covalent — 1 operation(s) for get-allchains-balances.
  name: Covalent Get Allchains Balances API
  slug: covalent-get-allchains-balances-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-allchains-transactions API from Covalent — 1 operation(s) for get-allchains-transactions.
  name: Covalent Get Allchains Transactions API
  slug: covalent-get-allchains-transactions-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-bitcoin-balance-for-address API from Covalent — 1 operation(s) for get-bitcoin-balance-for-address.
  name: Covalent Get Bitcoin Balance For Address API
  slug: covalent-get-bitcoin-balance-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-bitcoin-balances-for-hd-address API from Covalent — 1 operation(s) for get-bitcoin-balances-for-hd-address.
  name: Covalent Get Bitcoin Balances For Hd Address API
  slug: covalent-get-bitcoin-balances-for-hd-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-block-heights API from Covalent — 1 operation(s) for get-block-heights.
  name: Covalent Get Block Heights API
  slug: covalent-get-block-heights-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-earliest-transactions-for-address-v3 API from Covalent — 1 operation(s) for get-earliest-transactions-for-address-v3.
  name: Covalent Get Earliest Transactions For Address V3 API
  slug: covalent-get-earliest-transactions-for-address-v3-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-erc20-token-transfers-for-address API from Covalent — 1 operation(s) for get-erc20-token-transfers-for-address.
  name: Covalent Get Erc20 Token Transfers For Address API
  slug: covalent-get-erc20-token-transfers-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-gas-prices API from Covalent — 1 operation(s) for get-gas-prices.
  name: Covalent Get Gas Prices API
  slug: covalent-get-gas-prices-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-historical-bitcoin-balance-for-address API from Covalent — 1 operation(s) for get-historical-bitcoin-balance-for-address.
  name: Covalent Get Historical Bitcoin Balance For Address API
  slug: covalent-get-historical-bitcoin-balance-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-historical-portfolio-value-over-time API from Covalent — 1 operation(s) for get-historical-portfolio-value-over-time.
  name: Covalent Get Historical Portfolio Value Over Time API
  slug: covalent-get-historical-portfolio-value-over-time-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-historical-token-balances-for-address API from Covalent — 1 operation(s) for get-historical-token-balances-for-address.
  name: Covalent Get Historical Token Balances For Address API
  slug: covalent-get-historical-token-balances-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-historical-token-prices API from Covalent — 1 operation(s) for get-historical-token-prices.
  name: Covalent Get Historical Token Prices API
  slug: covalent-get-historical-token-prices-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-log-events-by-contract-address API from Covalent — 1 operation(s) for get-log-events-by-contract-address.
  name: Covalent Get Log Events By Contract Address API
  slug: covalent-get-log-events-by-contract-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-log-events-by-topic-hash API from Covalent — 1 operation(s) for get-log-events-by-topic-hash.
  name: Covalent Get Log Events By Topic Hash API
  slug: covalent-get-log-events-by-topic-hash-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-logs API from Covalent — 1 operation(s) for get-logs.
  name: Covalent Get Logs API
  slug: covalent-get-logs-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-native-token-balance API from Covalent — 1 operation(s) for get-native-token-balance.
  name: Covalent Get Native Token Balance API
  slug: covalent-get-native-token-balance-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-nfts-for-address API from Covalent — 1 operation(s) for get-nfts-for-address.
  name: Covalent Get Nfts For Address API
  slug: covalent-get-nfts-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-paginated-transactions-for-address-v3 API from Covalent — 1 operation(s) for get-paginated-transactions-for-address-v3.
  name: Covalent Get Paginated Transactions For Address V3 API
  slug: covalent-get-paginated-transactions-for-address-v3-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-pool-spot-prices API from Covalent — 1 operation(s) for get-pool-spot-prices.
  name: Covalent Get Pool Spot Prices API
  slug: covalent-get-pool-spot-prices-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-recent-transactions-for-address-v3 API from Covalent — 1 operation(s) for get-recent-transactions-for-address-v3.
  name: Covalent Get Recent Transactions For Address V3 API
  slug: covalent-get-recent-transactions-for-address-v3-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-resolved-address-for-registered-address API from Covalent — 1 operation(s) for get-resolved-address-for-registered-address.
  name: Covalent Get Resolved Address For Registered Address API
  slug: covalent-get-resolved-address-for-registered-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-time-bucket-transactions-for-address-v3 API from Covalent — 1 operation(s) for get-time-bucket-transactions-for-address-v3.
  name: Covalent Get Time Bucket Transactions For Address V3 API
  slug: covalent-get-time-bucket-transactions-for-address-v3-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-token-approvals-for-address API from Covalent — 1 operation(s) for get-token-approvals-for-address.
  name: Covalent Get Token Approvals For Address API
  slug: covalent-get-token-approvals-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-token-balances-for-address API from Covalent — 1 operation(s) for get-token-balances-for-address.
  name: Covalent Get Token Balances For Address API
  slug: covalent-get-token-balances-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-token-holders-as-of-any-block-height-v2 API from Covalent — 1 operation(s) for get-token-holders-as-of-any-block-height-v2.
  name: Covalent Get Token Holders As Of Any Block Height V2 API
  slug: covalent-get-token-holders-as-of-any-block-height-v2-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-transaction-summary-for-address API from Covalent — 1 operation(s) for get-transaction-summary-for-address.
  name: Covalent Get Transaction Summary For Address API
  slug: covalent-get-transaction-summary-for-address-api
- baseURL: https://api.covalenthq.com
  baseurl_source: declared
  description: The get-transactions-for-bitcoin-address API from Covalent — 1 operation(s) for get-transactions-for-bitcoin-address.
  name: Covalent Get Transactions For Bitcoin Address API
  slug: covalent-get-transactions-for-bitcoin-address-api
- baseURL: https://streaming.goldrush.dev
  baseurl_source: declared
  description: Single GraphQL endpoint serving queries and subscriptions.
  name: Covalent Graph QL API
  slug: covalent-graph-ql-api
artifact_total: 103
asyncapis:
- description: Real-time blockchain data from GoldRush (Covalent) delivered over a single WebSocket endpoint that speaks the GraphQL over WebSocket protocol (`graphql-transport-ws`, the protocol implemented by the `
  name: GoldRush Streaming API
  slug: covalent-asyncapi
collections:
- collection_type: postman
  name: GoldRush Foundational ABI API
  slug: postman-covalent-abi-api
- collection_type: postman
  name: GoldRush Foundational ABI Balances API
  slug: postman-covalent-balances-api
- collection_type: postman
  name: GoldRush Foundational ABI Base API
  slug: postman-covalent-base-api
- collection_type: postman
  name: GoldRush Foundational ABI Bitcoin API
  slug: postman-covalent-bitcoin-api
- collection_type: postman
  name: GoldRush Foundational ABI Cross-Chain API
  slug: postman-covalent-cross-chain-api
- collection_type: postman
  name: GoldRush Foundational ABI Data API
  slug: postman-covalent-data-api
- collection_type: postman
  name: GoldRush Foundational ABI Destinations API
  slug: postman-covalent-destinations-api
- collection_type: postman
  name: GoldRush Foundational ABI Discovery API
  slug: postman-covalent-discovery-api
- collection_type: postman
  name: GoldRush Foundational ABI GraphQL API
  slug: postman-covalent-graphql-api
- collection_type: postman
  name: GoldRush Foundational ABI Info API
  slug: postman-covalent-info-api
- collection_type: postman
  name: GoldRush Foundational ABI NFT API
  slug: postman-covalent-nft-api
- collection_type: postman
  name: GoldRush Foundational ABI Pipelines API
  slug: postman-covalent-pipelines-api
- collection_type: postman
  name: GoldRush Foundational ABI Pricing API
  slug: postman-covalent-pricing-api
- collection_type: postman
  name: GoldRush Foundational ABI Queries API
  slug: postman-covalent-queries-api
- collection_type: postman
  name: GoldRush Foundational ABI Security API
  slug: postman-covalent-security-api
- collection_type: postman
  name: GoldRush Foundational ABI Transactions API
  slug: postman-covalent-transactions-api
- collection_type: postman
  name: GoldRush Foundational ABI Transforms API
  slug: postman-covalent-transforms-api
- collection_type: open
  name: GoldRush Foundational ABI API
  slug: open-covalent-abi-api
- collection_type: open
  name: GoldRush Foundational ABI Balances API
  slug: open-covalent-balances-api
- collection_type: open
  name: GoldRush Foundational ABI Base API
  slug: open-covalent-base-api
- collection_type: open
  name: GoldRush Foundational ABI Bitcoin API
  slug: open-covalent-bitcoin-api
- collection_type: open
  name: GoldRush Foundational ABI Cross-Chain API
  slug: open-covalent-cross-chain-api
- collection_type: open
  name: GoldRush Foundational ABI Data API
  slug: open-covalent-data-api
- collection_type: open
  name: GoldRush Foundational ABI Destinations API
  slug: open-covalent-destinations-api
- collection_type: open
  name: GoldRush Foundational ABI Discovery API
  slug: open-covalent-discovery-api
- collection_type: open
  name: GoldRush Foundational API
  slug: open-covalent-foundational-api
- collection_type: open
  name: GoldRush Foundational ABI GraphQL API
  slug: open-covalent-graphql-api
- collection_type: open
  name: GoldRush Hyperliquid Info API
  slug: open-covalent-hyperliquid-info-api
- collection_type: open
  name: GoldRush Foundational ABI Info API
  slug: open-covalent-info-api
- collection_type: open
  name: GoldRush Foundational ABI NFT API
  slug: open-covalent-nft-api
- collection_type: open
  name: GoldRush Pipeline API
  slug: open-covalent-pipeline-api
- collection_type: open
  name: GoldRush Foundational ABI Pipelines API
  slug: open-covalent-pipelines-api
- collection_type: open
  name: GoldRush Foundational ABI Pricing API
  slug: open-covalent-pricing-api
- collection_type: open
  name: GoldRush Foundational ABI Queries API
  slug: open-covalent-queries-api
- collection_type: open
  name: GoldRush Foundational ABI Security API
  slug: open-covalent-security-api
- collection_type: open
  name: GoldRush Streaming API
  slug: open-covalent-streaming-api
- collection_type: open
  name: GoldRush Foundational ABI Transactions API
  slug: open-covalent-transactions-api
- collection_type: open
  name: GoldRush Foundational ABI Transforms API
  slug: open-covalent-transforms-api
- collection_type: open
  name: GoldRush x402 API
  slug: open-covalent-x402-api
common:
- group: other
  href: https://artifacts.apis.io/covalent/capabilities/covalent-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/covalent-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/covalent/overview
- group: agent
  href: https://artifacts.apis.io/covalent/agentic-access/covalent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/covalent-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/covalent/security/covalent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covalent-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/covalent/authentication/covalent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/covalent-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/covalent-hq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Covalent_HQ
- group: build
  title: ''
  type: GitHub
  url: https://github.com/covalenthq
- group: company
  title: ''
  type: Website
  url: https://www.covalenthq.com
- group: company
  title: ''
  type: Website
  url: https://goldrush.dev
- group: start
  title: ''
  type: Portal
  url: https://goldrush.dev/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://goldrush.dev/docs/api-reference/foundational-api/
- group: docs
  title: ''
  type: Documentation
  url: https://goldrush.dev/docs/api-reference/streaming-api/
- group: docs
  title: ''
  type: Documentation
  url: https://goldrush.dev/docs/api-reference/pipeline-api/
- group: docs
  title: ''
  type: Documentation
  url: https://goldrush.dev/docs/api-reference/hyperliquid/
- group: operate
  title: ''
  type: ChangeLog
  url: https://goldrush.dev/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://goldrush.dev/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goldrush.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://goldrush.dev/pricing/
- group: start
  title: ''
  type: Login
  url: https://goldrush.dev/platform/
- group: operate
  title: ''
  type: Support
  url: https://goldrush.dev/support/
- group: docs
  title: ''
  type: Documentation
  url: https://goldrush.dev/chains/
- group: docs
  title: ''
  type: Documentation
  url: https://goldrush.dev/guides/
- group: other
  title: ''
  type: CaseStudies
  url: https://goldrush.dev/case-studies/
- group: docs
  title: ''
  type: Documentation
  url: https://goldrush.dev/agents/
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@covalenthq/client-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/covalenthq/covalent-api-sdk-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/covalenthq/goldrush-mcp-server
- group: build
  title: ''
  type: SDKs
  url: https://github.com/covalenthq/goldrush-agent-skills
- group: build
  title: ''
  type: CLI
  url: https://www.npmjs.com/package/@covalenthq/goldrush-cli
- group: build
  title: ''
  type: SDKs
  url: https://github.com/covalenthq/goldrush-kit
- group: build
  title: ''
  type: SDKs
  url: https://github.com/covalenthq/ai-agent-sdk
- group: build
  title: ''
  type: Tools
  url: https://github.com/covalenthq/goldrush-enhanced-spam-lists
- group: build
  title: ''
  type: Tools
  url: https://github.com/covalenthq/refiner
- group: build
  title: ''
  type: Tools
  url: https://github.com/covalenthq/bsp-agent
- group: build
  title: ''
  type: Tools
  url: https://github.com/covalenthq/bsp-geth
- group: auth
  title: ''
  type: Authentication
  url: https://goldrush.dev/docs/api-reference/foundational-api/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://goldrush.dev/docs/api-reference/foundational-api/rate-limits
- group: commercial
  href: https://artifacts.apis.io/covalent/plans/covalent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/covalent-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/covalent/rate-limits/covalent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/covalent-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/covalent/finops/covalent-finops.yml
  title: ''
  type: FinOps
  url: finops/covalent-finops.yml
- group: commercial
  title: ''
  type: Plans
  url: https://goldrush.dev/pricing/
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: docs
  title: ''
  type: Documentation
  url: ''
- group: design
  href: https://artifacts.apis.io/covalent/vocabulary/covalent-vocabulary.json
  title: ''
  type: Vocabulary
  url: vocabulary/covalent-vocabulary.json
- group: auth
  title: ''
  type: Compliance
  url: ''
description: Covalent provides multi-chain blockchain data infrastructure, published as the GoldRush APIs. Its API covers token balances, transactions, transfers, ABIs, NFTs, DeFi positions and cross-chain queries across supported networks, including Bitcoin and Hyperliquid.
examples:
- key_count: 2
  name: Covalent Balances Example
  slug: covalent-balances-example
- key_count: 2
  name: Covalent Cross Chain Activity Example
  slug: covalent-cross-chain-activity-example
- key_count: 2
  name: Covalent Hyperliquid Info Example
  slug: covalent-hyperliquid-info-example
finops:
- has_sources: true
  method: derived
  name: Covalent Finops
  primary_unit: subscription
  service_category: ''
  slug: covalent-finops
  template: false
graphqls:
- description: Real-time blockchain events via GraphQL over WebSockets with sub-second latency. Includes one-shot queries (OHLCV pairs and tokens, token search, top trader wallets, wallet PnL by token) and live subs
  name: Covalent GraphQL API
  slug: covalent-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/covalent.png
json_schemas:
- name: GoldRush Balance
  property_count: 0
  slug: covalent-balance
- name: GoldRush Transaction
  property_count: 0
  slug: covalent-transaction
jsonld:
- class_count: 0
  name: Covalent Context
  property_count: 9
  slug: covalent-context
layout: provider
modified: '2026-09-15'
name: Covalent
nav: Providers
network: true
overview: 'Covalent publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including ABI API, Data API, Destinations API, and 44 more. Tagged areas include Blockchain, Web3, Multi-Chain, Data Infrastructure, and Cryptocurrency.


  The Covalent catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Covalent''s developer surface includes authentication, GitHub presence, developer portal, documentation, changelog, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Covalent Plans Pricing
  plan_count: 5
  slug: covalent-plans-pricing
- name: Covalent Price Estimates
  plan_count: 0
  slug: covalent-price-estimates
random_paper: 2
rate_limits:
- limit_count: 4
  name: Covalent Rate Limits
  slug: covalent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Covalent — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: covalent-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Covalent — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: covalent-jsonschema-spectral-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.61
  coverage:
    artifact_dirs: 26
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 27.3
    contract_quality: 66.9
    developer_ergonomics: 63.1
    discoverability: 78.6
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 91.4
      derived: 0
      marker_coverage: 0.0
      total: 58
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/covalent/covalent-2026-06-20T175115.png
security:
- kind: authentication
  name: Covalent Authentication
  slug: covalent-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Covalent Domain Security
  slug: covalent-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: covalent
tags:
- Blockchain
- Web3
- Multi-Chain
- Data Infrastructure
- Cryptocurrency
- DeFi
- NFT
- Hyperliquid
- Gold Rush
- AI Agents
- Real-Time
- Ethereum
website: https://www.covalenthq.com
---
