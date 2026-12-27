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
  trial: false
  try_now: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SushiSwap Agentic Access
  operation_count: 11
  slug: sushiswap-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.sushi.com/price/v1
  baseurl_source: declared
  description: Liquidity pool deposit operations
  name: SushiSwap Deposit API
  slug: sushiswap-deposit-api
- baseURL: https://api.sushi.com/price/v1
  baseurl_source: declared
  description: All liquidity provider endpoints
  name: SushiSwap Liquidity Providers API
  slug: sushiswap-liquidity-providers-api
- baseURL: https://api.sushi.com/price/v1
  baseurl_source: declared
  description: Pool information and liquidity data endpoints
  name: SushiSwap Pool API
  slug: sushiswap-pool-api
- baseURL: https://api.sushi.com/price/v1
  baseurl_source: declared
  description: All price endpoints
  name: SushiSwap Price API
  slug: sushiswap-price-api
- baseURL: https://api.sushi.com/price/v1
  baseurl_source: declared
  description: Quote generation and signing
  name: SushiSwap Quote API
  slug: sushiswap-quote-api
- baseURL: https://api.sushi.com/price/v1
  baseurl_source: declared
  description: All swap endpoints
  name: SushiSwap Swap API
  slug: sushiswap-swap-api
- baseURL: https://api.sushi.com/price/v1
  baseurl_source: declared
  description: All token endpoints
  name: SushiSwap Token API
  slug: sushiswap-token-api
artifact_total: 38
collections:
- collection_type: open
  name: Blade Deposit API
  slug: open-sushiswap-deposit-api
- collection_type: open
  name: Blade Deposit liquidity-providers API
  slug: open-sushiswap-liquidity-providers-api
- collection_type: open
  name: Blade Deposit Pool API
  slug: open-sushiswap-pool-api
- collection_type: open
  name: Blade Deposit price API
  slug: open-sushiswap-price-api
- collection_type: open
  name: Blade Deposit Quote API
  slug: open-sushiswap-quote-api
- collection_type: open
  name: Blade Deposit swap API
  slug: open-sushiswap-swap-api
- collection_type: open
  name: Blade Deposit token API
  slug: open-sushiswap-token-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.sushi.com/
- group: agent
  href: https://artifacts.apis.io/sushiswap/agentic-access/sushiswap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sushiswap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sushiswap/security/sushiswap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sushiswap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sushiswap/authentication/sushiswap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sushiswap-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://sushi.com/portal
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sushi.com
- group: docs
  title: ''
  type: OpenAPI
  url: https://docs.sushi.com/blade-v2-openapi.json
- group: commercial
  title: ''
  type: Plans
  url: https://sushi.com/portal/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sushiswap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sushi.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sushi.com/terms
- group: company
  title: ''
  type: Blog
  url: https://www.sushi.com/blog
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/NVPXN4e
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sushiswap
created: '2026-06-13'
description: SushiSwap is a multi-chain decentralized exchange (DEX) protocol offering REST APIs for accessing liquidity pools, token prices, swap quotes, trading routes, and exchange analytics across 30+ blockchain networks. The Sushi API suite enables developers to integrate token pricing, generate swap quotes, and execute on-chain transactions programmatically via a unified base URL with per-chain routing.
graphqls:
- description: SushiSwap exposes its on-chain data through The Graph Protocol subgraphs. The primary subgraph covers the SushiSwap V2 AMM (Automated Market Maker), providing queryable access to factory statistics, t
  name: SushiSwap GraphQL API
  slug: sushiswap-graphql
image: https://sushi.com/favicon.ico
json_schemas:
- name: DepositRequest
  property_count: 9
  slug: depositrequest
- name: DepositResponse
  property_count: 11
  slug: depositresponse
- name: EIP2098Signature
  property_count: 3
  slug: eip2098signature
- name: ErrorResponse
  property_count: 4
  slug: errorresponse
- name: OffChainAsset
  property_count: 4
  slug: offchainasset
- name: OffChainPool
  property_count: 7
  slug: offchainpool
- name: OffChainPoolData
  property_count: 3
  slug: offchainpooldata
- name: OffChainPoolResponse
  property_count: 2
  slug: offchainpoolresponse
- name: OnChainAsset
  property_count: 6
  slug: onchainasset
- name: OnChainPool
  property_count: 6
  slug: onchainpool
- name: OnChainPoolData
  property_count: 2
  slug: onchainpooldata
- name: OnChainPoolResponse
  property_count: 2
  slug: onchainpoolresponse
- name: Pair
  property_count: 2
  slug: pair
- name: QuoteResponse
  property_count: 12
  slug: quoteresponse
- name: QuoteSignResponse
  property_count: 15
  slug: quotesignresponse
- name: SignRequest
  property_count: 7
  slug: signrequest
- name: SignResponse
  property_count: 10
  slug: signresponse
jsonld:
- class_count: 0
  name: Api Context
  property_count: 0
  slug: api
- class_count: 25
  name: context Context
  property_count: 0
  slug: context
layout: provider
modified: '2026-06-13'
name: SushiSwap
nav: Providers
network: true
overview: 'SushiSwap publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Deposit API, Liquidity Providers API, Pool API, and 4 more. Tagged areas include DeFi, Decentralized Exchange, Cryptocurrency, Web3, and Blockchain.


  The SushiSwap catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  SushiSwap''s developer surface includes authentication, developer portal, documentation, engineering blog, and 10 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SushiSwap — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sushiswap-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 20.6
      score: 13.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.31
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 64.7
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 57.1
      derived: 0
      marker_coverage: 100.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sushiswap/sushiswap-2026-06-20T194745.png
security:
- kind: authentication
  name: SushiSwap Authentication
  slug: sushiswap-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SushiSwap Domain Security
  slug: sushiswap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sushiswap
tags:
- DeFi
- Decentralized Exchange
- Cryptocurrency
- Web3
- Blockchain
- Multi-Chain
- Liquidity
- Swap
- Token Pricing
website: https://www.sushi.com/
---
