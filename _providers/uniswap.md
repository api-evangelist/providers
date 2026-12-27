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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Uniswap Agentic Access
  operation_count: 24
  slug: uniswap-agentic-access
  summary_line: 24 operations · 16 acting
api_count: 2
apis:
- description: The Uniswap Subgraph API provides GraphQL endpoints for querying on-chain data across Uniswap protocol versions v1, v2, v3, and v4. Powered by The Graph Protocol decentralized network, it supports que
  name: Uniswap Subgraph API
  slug: uniswap-subgraph-api
- description: UniswapX is a gasless, auction-based ERC20 swap settlement protocol that routes orders through a competitive filler network. Swappers sign off-chain orders which are filled by fillers who compete to p
  name: UniswapX API
  slug: uniswap-x-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The Approval API from Uniswap — 1 operation(s) for approval.
  name: Uniswap Approval API
  slug: uniswap-approval-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The LimitOrderQuote API from Uniswap — 1 operation(s) for limitorderquote.
  name: Uniswap LimitOrderQuote API
  slug: uniswap-limitorderquote-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The Liquidity API from Uniswap — 7 operation(s) for liquidity.
  name: Uniswap Liquidity API
  slug: uniswap-liquidity-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The Order API from Uniswap — 2 operation(s) for order.
  name: Uniswap Order API
  slug: uniswap-order-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The Plan API from Uniswap — 2 operation(s) for plan.
  name: Uniswap Plan API
  slug: uniswap-plan-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The Quote API from Uniswap — 1 operation(s) for quote.
  name: Uniswap Quote API
  slug: uniswap-quote-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The Send API from Uniswap — 1 operation(s) for send.
  name: Uniswap Send API
  slug: uniswap-send-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The Swap API from Uniswap — 4 operation(s) for swap.
  name: Uniswap Swap API
  slug: uniswap-swap-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The SwappableTokens API from Uniswap — 1 operation(s) for swappabletokens.
  name: Uniswap SwappableTokens API
  slug: uniswap-swappabletokens-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The Wallet API from Uniswap — 1 operation(s) for wallet.
  name: Uniswap Wallet API
  slug: uniswap-wallet-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The WalletCheckDelegation API from Uniswap — 1 operation(s) for walletcheckdelegation.
  name: Uniswap WalletCheckDelegation API
  slug: uniswap-walletcheckdelegation-api
- baseURL: https://trade-api.gateway.uniswap.org/v1
  baseurl_source: spec
  description: The WalletEncode7702 API from Uniswap — 1 operation(s) for walletencode7702.
  name: Uniswap WalletEncode7702 API
  slug: uniswap-walletencode7702-api
artifact_total: 108
collections:
- collection_type: postman
  name: Token Trading Approval API
  slug: postman-uniswap-approval-api
- collection_type: postman
  name: Token Trading Approval LimitOrderQuote API
  slug: postman-uniswap-limitorderquote-api
- collection_type: postman
  name: Token Trading Approval Liquidity API
  slug: postman-uniswap-liquidity-api
- collection_type: postman
  name: Token Trading Approval Order API
  slug: postman-uniswap-order-api
- collection_type: postman
  name: Token Trading Approval Plan API
  slug: postman-uniswap-plan-api
- collection_type: postman
  name: Token Trading Approval Quote API
  slug: postman-uniswap-quote-api
- collection_type: postman
  name: Token Trading Approval Send API
  slug: postman-uniswap-send-api
- collection_type: postman
  name: Token Trading Approval Swap API
  slug: postman-uniswap-swap-api
- collection_type: postman
  name: Token Trading Approval SwappableTokens API
  slug: postman-uniswap-swappabletokens-api
- collection_type: postman
  name: Token Trading Approval Wallet API
  slug: postman-uniswap-wallet-api
- collection_type: postman
  name: Token Trading Approval WalletCheckDelegation API
  slug: postman-uniswap-walletcheckdelegation-api
- collection_type: postman
  name: Token Trading Approval WalletEncode7702 API
  slug: postman-uniswap-walletencode7702-api
- collection_type: open
  name: Token Trading Approval API
  slug: open-uniswap-approval-api
- collection_type: open
  name: Token Trading Approval LimitOrderQuote API
  slug: open-uniswap-limitorderquote-api
- collection_type: open
  name: Token Trading Approval Liquidity API
  slug: open-uniswap-liquidity-api
- collection_type: open
  name: Token Trading Approval Order API
  slug: open-uniswap-order-api
- collection_type: open
  name: Token Trading Approval Plan API
  slug: open-uniswap-plan-api
- collection_type: open
  name: Token Trading Approval Quote API
  slug: open-uniswap-quote-api
- collection_type: open
  name: Token Trading Approval Send API
  slug: open-uniswap-send-api
- collection_type: open
  name: Token Trading Approval Swap API
  slug: open-uniswap-swap-api
- collection_type: open
  name: Token Trading Approval SwappableTokens API
  slug: open-uniswap-swappabletokens-api
- collection_type: open
  name: Token Trading
  slug: open-uniswap-trading
- collection_type: open
  name: Token Trading Approval Wallet API
  slug: open-uniswap-wallet-api
- collection_type: open
  name: Token Trading Approval WalletCheckDelegation API
  slug: open-uniswap-walletcheckdelegation-api
- collection_type: open
  name: Token Trading Approval WalletEncode7702 API
  slug: open-uniswap-walletencode7702-api
common:
- group: commercial
  href: https://artifacts.apis.io/uniswap/plans/uniswap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uniswap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uniswap/rate-limits/uniswap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uniswap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uniswap/finops/uniswap-finops.yml
  title: ''
  type: FinOps
  url: finops/uniswap-finops.yml
- group: company
  title: ''
  type: Website
  url: https://uniswap.org
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/uniswap/overview
- group: agent
  href: https://artifacts.apis.io/uniswap/agentic-access/uniswap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uniswap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uniswap/security/uniswap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniswap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uniswap/authentication/uniswap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uniswap-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uniswaporg
- group: start
  title: Uniswap Developer Portal
  type: Portal
  url: https://developers.uniswap.org/
- group: docs
  title: Uniswap Documentation
  type: Documentation
  url: https://docs.uniswap.org/
- group: start
  title: Uniswap API Dashboard
  type: Login
  url: https://developers.uniswap.org/dashboard
- group: build
  title: Uniswap GitHub Organization
  type: GitHubOrganization
  url: https://github.com/Uniswap
- group: company
  title: Uniswap Blog
  type: Blog
  url: https://blog.uniswap.org/
- group: operate
  title: Uniswap Discord
  type: Discord
  url: https://discord.gg/FCfyBSbCU5
- group: other
  title: Uniswap Twitter/X
  type: X
  url: https://twitter.com/uniswap
- group: build
  title: Uniswap Core TypeScript SDK
  type: SDKs
  url: https://www.npmjs.com/package/@uniswap/sdk-core
- group: build
  title: Uniswap v3 TypeScript SDK
  type: SDKs
  url: https://www.npmjs.com/package/@uniswap/v3-sdk
- group: build
  title: Uniswap v4 TypeScript SDK
  type: SDKs
  url: https://developers.uniswap.org/docs/sdks/v4/overview
- group: design
  title: Uniswap Spectral Rules
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/uniswap/refs/heads/main/rules/uniswap-spectral-rules.yml
- group: design
  title: Uniswap Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/uniswap/refs/heads/main/vocabulary/uniswap-vocabulary.yaml
- group: design
  title: Uniswap JSON-LD Context
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/uniswap/refs/heads/main/json-ld/uniswap-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.uniswap.org/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/uniswap/uniswap-ai
created: '2024-12-16'
description: Uniswap is the world's leading decentralized exchange (DEX) protocol, enabling permissionless token swaps on Ethereum and 25+ EVM-compatible blockchains through automated market making (AMM). The Uniswap Labs Trading API provides REST endpoints for quotes, swap execution, gasless UniswapX orders, liquidity provider (LP) position management, and wallet operations. Developers can build trading bots, portfolio managers, DeFi aggregators, and embedded swap UIs on top of the protocol.
examples:
- key_count: 2
  name: Uniswap Create Gasless Order Example
  slug: uniswap-create-gasless-order-example
- key_count: 2
  name: Uniswap Create Lp Position Example
  slug: uniswap-create-lp-position-example
- key_count: 2
  name: Uniswap Create Swap Transaction Example
  slug: uniswap-create-swap-transaction-example
- key_count: 2
  name: Uniswap Get Swap Quote Example
  slug: uniswap-get-swap-quote-example
features:
- description: Swap any ERC-20 token on 25+ EVM chains with optimal routing across Uniswap v2, v3, and v4 liquidity pools.
  name: Token Swaps
- description: Sign off-chain intent-based orders that are filled by competing fillers without requiring the swapper to pay gas fees directly.
  name: Gasless UniswapX Orders
- description: Create, increase, decrease, and manage concentrated liquidity positions on Uniswap v3 and v4 with fee tier and tick range control.
  name: Liquidity Provider Management
- description: Bridge tokens across EVM networks using the unified quote and swap APIs with automatic routing to the best bridge provider.
  name: Cross-Chain Bridging
- description: Submit limit orders that execute automatically when market conditions meet the specified price target.
  name: Limit Orders
- description: Native support for EIP-7702 delegated accounts, ERC-4337 account abstraction, and EIP-5792 wallet capabilities.
  name: Smart Wallet Support
- description: Create multi-step execution plans for complex DeFi workflows with step proofs for verification and tracking.
  name: Execution Plans
- description: Query historical and real-time on-chain data for pools, positions, swaps, and ticks via GraphQL subgraph endpoints.
  name: On-Chain Data via Subgraphs
finops:
- has_sources: true
  method: generated
  name: Uniswap Finops
  primary_unit: ''
  service_category: DeFi / On-Chain Data
  slug: uniswap-finops
  template: false
graphqls:
- description: The Uniswap Subgraph API provides GraphQL endpoints for querying on-chain data across Uniswap protocol versions v1, v2, v3, and v4. Powered by The Graph Protocol decentralized network, it supports que
  name: Uniswap GraphQL API
  slug: uniswap-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uniswap.png
integrations:
- description: Uniswap subgraphs are indexed and served by The Graph Protocol's decentralized network.
  name: The Graph Protocol
- description: Primary deployment network for Uniswap v2, v3, and v4 smart contracts.
  name: Ethereum
- description: Uniswap v3 deployed on Polygon PoS and zkEVM networks.
  name: Polygon
- description: Uniswap v3 deployed on Arbitrum One for low-cost swaps.
  name: Arbitrum
- description: Uniswap v3 deployed on Optimism for low-cost swaps.
  name: Optimism
- description: Uniswap v3 and v4 deployed on Base (Coinbase's L2 network).
  name: Base
- description: Third-party filler bots compete to fill UniswapX gasless orders for best execution.
  name: UniswapX Fillers
json_schemas:
- name: ClaimFeesRequest
  property_count: 6
  slug: uniswap-claim-fees-request
- name: CreatePositionRequest
  property_count: 16
  slug: uniswap-create-position-request
- name: CreateSendRequest
  property_count: 6
  slug: uniswap-create-send-request
- name: CreateSendResponse
  property_count: 4
  slug: uniswap-create-send-response
- name: CreateSwapRequest
  property_count: 9
  slug: uniswap-create-swap-request
- name: CreateSwapResponse
  property_count: 3
  slug: uniswap-create-swap-response
- name: DecreasePositionRequest
  property_count: 12
  slug: uniswap-decrease-position-request
- name: Encode4337Request
  property_count: 6
  slug: uniswap-encode4337-request
- name: Encode4337Response
  property_count: 5
  slug: uniswap-encode4337-response
- name: GetOrdersResponse
  property_count: 3
  slug: uniswap-get-orders-response
- name: GetSwappableTokensResponse
  property_count: 2
  slug: uniswap-get-swappable-tokens-response
- name: GetSwapsResponse
  property_count: 2
  slug: uniswap-get-swaps-response
- name: IncreasePositionRequest
  property_count: 13
  slug: uniswap-increase-position-request
- name: LimitOrderQuoteRequest
  property_count: 9
  slug: uniswap-limit-order-quote-request
- name: LimitOrderQuoteResponse
  property_count: 4
  slug: uniswap-limit-order-quote-response
- name: OrderRequest
  property_count: 3
  slug: uniswap-order-request
- name: OrderResponse
  property_count: 3
  slug: uniswap-order-response
- name: PoolInfoResponse
  property_count: 4
  slug: uniswap-pool-info-response
- name: Protocols
  property_count: 0
  slug: uniswap-protocols
- name: QuoteRequest
  property_count: 18
  slug: uniswap-quote-request
- name: QuoteResponse
  property_count: 7
  slug: uniswap-quote-response
- name: SwapStatus
  property_count: 0
  slug: uniswap-swap-status
- name: Urgency
  property_count: 0
  slug: uniswap-urgency
- name: UserOperation
  property_count: 16
  slug: uniswap-user-operation
json_structures:
- name: Uniswap Create Send Request Structure
  property_count: 0
  slug: uniswap-create-send-request-structure
- name: Uniswap Create Swap Request Structure
  property_count: 0
  slug: uniswap-create-swap-request-structure
- name: Uniswap Create Swap Response Structure
  property_count: 0
  slug: uniswap-create-swap-response-structure
- name: Uniswap Get Swaps Response Structure
  property_count: 0
  slug: uniswap-get-swaps-response-structure
- name: Uniswap Limit Order Quote Request Structure
  property_count: 0
  slug: uniswap-limit-order-quote-request-structure
- name: Uniswap Limit Order Quote Response Structure
  property_count: 0
  slug: uniswap-limit-order-quote-response-structure
- name: Uniswap Order Request Structure
  property_count: 0
  slug: uniswap-order-request-structure
- name: Uniswap Order Response Structure
  property_count: 0
  slug: uniswap-order-response-structure
- name: Uniswap Quote Request Structure
  property_count: 0
  slug: uniswap-quote-request-structure
- name: Uniswap Quote Response Structure
  property_count: 0
  slug: uniswap-quote-response-structure
- name: Uniswap User Operation Structure
  property_count: 0
  slug: uniswap-user-operation-structure
jsonld:
- class_count: 0
  name: Uniswap Context
  property_count: 25
  slug: uniswap-context
layout: provider
modified: '2026-09-16'
name: Uniswap
nav: Providers
network: true
overview: 'Uniswap publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Approval API, LimitOrderQuote API, Liquidity API, and 11 more. Tagged areas include Blockchain, Cryptocurrency, DeFi, Decentralized Exchange, and Liquidity.


  The Uniswap catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Uniswap''s developer surface includes authentication, developer portal, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Uniswap Plans Pricing
  plan_count: 3
  slug: uniswap-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Uniswap Rate Limits
  slug: uniswap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Uniswap — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: uniswap-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Uniswap API Rules
  rule_count: 43
  severity_counts:
    error: 14
    hint: 0
    info: 5
    warn: 24
  slug: uniswap-spectral-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 20.6
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.34
  coverage:
    artifact_dirs: 26
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 71.0
    developer_ergonomics: 60.9
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uniswap/uniswap-2026-06-20T200036.png
security:
- kind: authentication
  name: Uniswap Authentication
  slug: uniswap-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Uniswap Domain Security
  slug: uniswap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: uniswap
tags:
- Blockchain
- Cryptocurrency
- DeFi
- Decentralized Exchange
- Liquidity
- Swap
- Ethereum
use_cases:
- description: Embed token swap functionality in wallets, DApps, and portfolio managers using the Trading API's quote and swap endpoints.
  name: Token Swap Integration
- description: Build a DEX aggregator that routes through Uniswap's liquidity alongside other protocols for best execution.
  name: DeFi Aggregator
- description: Automate LP position management — create, rebalance, and close positions based on market conditions using LP management endpoints.
  name: Liquidity Mining Bot
- description: Power analytics dashboards with historical pool, swap, and liquidity data from the Subgraph GraphQL API.
  name: On-Chain Analytics
- description: Build a bridge interface that quotes and executes cross-chain token transfers using the swap/bridge endpoints.
  name: Cross-Chain Bridge UI
website: https://uniswap.org
---
