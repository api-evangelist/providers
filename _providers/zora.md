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
  band: agent-aware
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Zora Agentic Access
  operation_count: 28
  slug: zora-agentic-access
  summary_line: 28 operations · 3 acting
api_count: 1
apis:
- description: GraphQL API for querying NFT metadata, on-chain sales, mint events, collection attributes, and market statistics across Ethereum mainnet and supported L2 networks. Provides aggregateAttributes, aggreg
  name: Zora NFT GraphQL API
  slug: nft-api
- description: TypeScript SDK providing a Creator Client for deploying and managing Zora ERC-1155 and ERC-721 contracts and a Collector Client for minting tokens (both on-chain and gasless premint flows). Supports g
  name: Zora Protocol SDK
  slug: protocol-sdk
- description: JSON-RPC access to the Zora Network L2 chain (Chain ID 7777777), an OP Stack rollup on Ethereum. Compatible with standard Ethereum JSON-RPC tooling (viem, ethers.js, web3.js). A public RPC endpoint is
  name: Zora Network RPC API
  slug: network-rpc
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The Coin API from Zora — 1 operation(s) for coin.
  name: Zora Coin API
  slug: zora-coin-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The CoinComments API from Zora — 1 operation(s) for coincomments.
  name: Zora CoinComments API
  slug: zora-coincomments-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The CoinHolders API from Zora — 1 operation(s) for coinholders.
  name: Zora CoinHolders API
  slug: zora-coinholders-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The CoinPriceHistory API from Zora — 1 operation(s) for coinpricehistory.
  name: Zora CoinPriceHistory API
  slug: zora-coinpricehistory-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The Coins API from Zora — 1 operation(s) for coins.
  name: Zora Coins API
  slug: zora-coins-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  conformant_ops: 1
  description: The CoinsList API from Zora — 1 operation(s) for coinslist.
  name: Zora CoinsList API
  slug: zora-coinslist-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The CoinSwaps API from Zora — 1 operation(s) for coinswaps.
  name: Zora CoinSwaps API
  slug: zora-coinswaps-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  conformant_ops: 1
  description: The ContentCoinPoolConfig API from Zora — 1 operation(s) for contentcoinpoolconfig.
  name: Zora ContentCoinPoolConfig API
  slug: zora-contentcoinpoolconfig-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The Create API from Zora — 1 operation(s) for create.
  name: Zora Create API
  slug: zora-create-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The CreateUploadJWT API from Zora — 1 operation(s) for createuploadjwt.
  name: Zora CreateUploadJWT API
  slug: zora-createuploadjwt-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  conformant_ops: 1
  description: The CreatorCoinPoolConfig API from Zora — 1 operation(s) for creatorcoinpoolconfig.
  name: Zora CreatorCoinPoolConfig API
  slug: zora-creatorcoinpoolconfig-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The CreatorLivestreamComments API from Zora — 1 operation(s) for creatorlivestreamcomments.
  name: Zora CreatorLivestreamComments API
  slug: zora-creatorlivestreamcomments-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The Explore API from Zora — 1 operation(s) for explore.
  name: Zora Explore API
  slug: zora-explore-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  conformant_ops: 1
  description: The FeaturedCreators API from Zora — 1 operation(s) for featuredcreators.
  name: Zora FeaturedCreators API
  slug: zora-featuredcreators-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  conformant_ops: 1
  description: The LatestLiveStreams API from Zora — 1 operation(s) for latestlivestreams.
  name: Zora LatestLiveStreams API
  slug: zora-latestlivestreams-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The Profile API from Zora — 1 operation(s) for profile.
  name: Zora Profile API
  slug: zora-profile-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The ProfileBalances API from Zora — 1 operation(s) for profilebalances.
  name: Zora ProfileBalances API
  slug: zora-profilebalances-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The ProfileBySocialHandle API from Zora — 1 operation(s) for profilebysocialhandle.
  name: Zora ProfileBySocialHandle API
  slug: zora-profilebysocialhandle-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The ProfileCoins API from Zora — 1 operation(s) for profilecoins.
  name: Zora ProfileCoins API
  slug: zora-profilecoins-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The ProfileSocial API from Zora — 1 operation(s) for profilesocial.
  name: Zora ProfileSocial API
  slug: zora-profilesocial-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The Quote API from Zora — 1 operation(s) for quote.
  name: Zora Quote API
  slug: zora-quote-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The TokenInfo API from Zora — 1 operation(s) for tokeninfo.
  name: Zora TokenInfo API
  slug: zora-tokeninfo-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  conformant_ops: 1
  description: The TopLiveStreams API from Zora — 1 operation(s) for toplivestreams.
  name: Zora TopLiveStreams API
  slug: zora-toplivestreams-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  conformant_ops: 1
  description: The TraderLeaderboard API from Zora — 1 operation(s) for traderleaderboard.
  name: Zora TraderLeaderboard API
  slug: zora-traderleaderboard-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The TrendCoin API from Zora — 1 operation(s) for trendcoin.
  name: Zora TrendCoin API
  slug: zora-trendcoin-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The TrendsByName API from Zora — 1 operation(s) for trendsbyname.
  name: Zora TrendsByName API
  slug: zora-trendsbyname-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The WalletTradeActivity API from Zora — 1 operation(s) for wallettradeactivity.
  name: Zora WalletTradeActivity API
  slug: zora-wallettradeactivity-api
- baseURL: https://api.zora.co/graphql
  baseurl_source: declared
  description: The API Key API from Zora — 1 operation(s) for api key.
  name: Zora API Key API
  slug: zora-api-key-api
artifact_total: 75
collections:
- collection_type: open
  name: Zora SDK ApiKey API
  slug: open-zora-apikey-api
- collection_type: open
  name: Zora SDK ApiKey Coin API
  slug: open-zora-coin-api
- collection_type: open
  name: Zora SDK ApiKey CoinComments API
  slug: open-zora-coincomments-api
- collection_type: open
  name: Zora SDK ApiKey CoinHolders API
  slug: open-zora-coinholders-api
- collection_type: open
  name: Zora SDK ApiKey CoinPriceHistory API
  slug: open-zora-coinpricehistory-api
- collection_type: open
  name: Zora SDK ApiKey Coins API
  slug: open-zora-coins-api
- collection_type: open
  name: Zora SDK ApiKey CoinsList API
  slug: open-zora-coinslist-api
- collection_type: open
  name: Zora SDK ApiKey CoinSwaps API
  slug: open-zora-coinswaps-api
- collection_type: open
  name: Zora SDK ApiKey ContentCoinPoolConfig API
  slug: open-zora-contentcoinpoolconfig-api
- collection_type: open
  name: Zora SDK ApiKey Create API
  slug: open-zora-create-api
- collection_type: open
  name: Zora SDK ApiKey CreateUploadJWT API
  slug: open-zora-createuploadjwt-api
- collection_type: open
  name: Zora SDK ApiKey CreatorCoinPoolConfig API
  slug: open-zora-creatorcoinpoolconfig-api
- collection_type: open
  name: Zora SDK ApiKey CreatorLivestreamComments API
  slug: open-zora-creatorlivestreamcomments-api
- collection_type: open
  name: Zora SDK ApiKey Explore API
  slug: open-zora-explore-api
- collection_type: open
  name: Zora SDK ApiKey FeaturedCreators API
  slug: open-zora-featuredcreators-api
- collection_type: open
  name: Zora SDK ApiKey LatestLiveStreams API
  slug: open-zora-latestlivestreams-api
- collection_type: open
  name: Zora SDK ApiKey Profile API
  slug: open-zora-profile-api
- collection_type: open
  name: Zora SDK ApiKey ProfileBalances API
  slug: open-zora-profilebalances-api
- collection_type: open
  name: Zora SDK ApiKey ProfileBySocialHandle API
  slug: open-zora-profilebysocialhandle-api
- collection_type: open
  name: Zora SDK ApiKey ProfileCoins API
  slug: open-zora-profilecoins-api
- collection_type: open
  name: Zora SDK ApiKey ProfileSocial API
  slug: open-zora-profilesocial-api
- collection_type: open
  name: Zora SDK ApiKey Quote API
  slug: open-zora-quote-api
- collection_type: open
  name: Zora SDK ApiKey TokenInfo API
  slug: open-zora-tokeninfo-api
- collection_type: open
  name: Zora SDK ApiKey TopLiveStreams API
  slug: open-zora-toplivestreams-api
- collection_type: open
  name: Zora SDK ApiKey TraderLeaderboard API
  slug: open-zora-traderleaderboard-api
- collection_type: open
  name: Zora SDK ApiKey TrendCoin API
  slug: open-zora-trendcoin-api
- collection_type: open
  name: Zora SDK ApiKey TrendsByName API
  slug: open-zora-trendsbyname-api
- collection_type: open
  name: Zora SDK ApiKey WalletTradeActivity API
  slug: open-zora-wallettradeactivity-api
common:
- group: agent
  href: https://artifacts.apis.io/zora/agentic-access/zora-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zora-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zora/security/zora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zora-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zora/authentication/zora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zora-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://zora.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zora.co
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ourzora
- group: other
  title: ''
  type: X
  url: https://x.com/zoradevs
- group: commercial
  href: https://artifacts.apis.io/zora/plans/zora-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zora-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zora/rate-limits/zora-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zora-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zora/finops/zora-finops.yml
  title: ''
  type: FinOps
  url: finops/zora-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://zora.co/blog
created: '2026-06-13'
description: Zora is an NFT protocol and marketplace that enables creators to mint, sell, and manage digital collectibles across Ethereum mainnet and Layer 2 networks including the Zora Network (an OP Stack L2), Base, and Optimism. The platform exposes a GraphQL NFT API for querying collections, token metadata, mint events, on-chain sales, and creator royalty data; a Coins SDK REST API for exploring and trading Zora Coins (creator monetization tokens); and a Protocol SDK for contract-level interactions covering ERC-721 and ERC-1155 minting workflows. API keys are available via Zora Developer Settings to unlock higher rate limits beyond the public unauthenticated threshold.
examples:
- key_count: 5
  name: Zora Coins Api Examples
  slug: zora-coins-api-examples
finops:
- has_sources: false
  method: generated
  name: Zora Finops
  primary_unit: request (API) / transaction (on-chain)
  service_category: API
  slug: zora-finops
  template: true
graphqls:
- description: The Zora NFT GraphQL API provides a unified interface for querying NFT metadata, on-chain events, sales history, market data, and collection statistics across Ethereum mainnet and supported L2 network
  name: Zora GraphQL API
  slug: zora-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zora.png
json_schemas:
- name: zoraSDK_coin query
  property_count: 1
  slug: zora-coin
- name: zoraSDK_coinHolders query
  property_count: 1
  slug: zora-coinholders
- name: zoraSDK_coinPriceHistory query
  property_count: 1
  slug: zora-coinpricehistory
- name: zoraSDK_coins query
  property_count: 1
  slug: zora-coins
- name: zoraSDK_explore query
  property_count: 1
  slug: zora-explore
- name: zoraSDK_profile query
  property_count: 1
  slug: zora-profile
jsonld:
- class_count: 9
  name: Zora Context
  property_count: 35
  slug: zora-context
layout: provider
modified: '2026-06-13'
name: Zora
nav: Providers
network: true
overview: 'Zora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Coin API, CoinComments API, CoinHolders API, and 28 more. Tagged areas include NFT, Web3, Blockchain, Ethereum, and Layer 2.


  The Zora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zora''s developer surface includes authentication, documentation, GitHub presence, engineering blog, and 7 more developer resources.'
plans:
- name: Zora Plans Pricing
  plan_count: 3
  slug: zora-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Zora Rate Limits
  slug: zora-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zora — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: zora-jsonschema-spectral-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 60.1
    developer_ergonomics: 17.4
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 26.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zora/zora-2026-06-20T201958.png
security:
- kind: authentication
  name: Zora Authentication
  slug: zora-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zora Domain Security
  slug: zora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zora
tags:
- NFT
- Web3
- Blockchain
- Ethereum
- Layer 2
- Creator Economy
- Marketplace
- Zora Network
- Base
- Optimism
website: https://zora.co
---
