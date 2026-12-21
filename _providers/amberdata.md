---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Amberdata Agentic Access
  operation_count: 240
  slug: amberdata-agentic-access
  summary_line: 240 operations
api_count: 10
apis:
- baseURL: wss://ws.web3api.io
  baseurl_source: declared
  description: Low-latency real-time WebSocket streaming over a JSON-RPC 2.0 subscribe interface for spot trades and prices, DEX data, and on-chain events, authenticated with the x-api-key header.
  name: Amberdata WebSocket Streaming API
  slug: websocket-streaming
- baseURL: https://api.amberdata.com
  baseurl_source: contract
  description: Decentralized finance (DEX and lending) data.
  name: Amberdata DeFi API
  slug: amberdata-defi-api
- baseURL: https://api.amberdata.com/markets/derivatives
  baseurl_source: declared
  description: Futures and perpetuals market data and derivatives analytics (funding rates, open interest, liquidations, basis).
  name: Amberdata Futures API
  slug: amberdata-futures-api
- baseURL: https://api.amberdata.com
  baseurl_source: contract
  description: On-chain blockchain data (blocks, transactions, addresses, tokens).
  name: Amberdata On-Chain API
  slug: amberdata-on-chain-api
- baseURL: https://api.amberdata.com/markets/derivatives
  baseurl_source: declared
  description: Options market data and volatility analytics (implied volatility, Greeks, surfaces, term structures).
  name: Amberdata Options API
  slug: amberdata-options-api
- baseURL: https://api.amberdata.com/markets
  baseurl_source: contract
  description: Spot market analytics across supported exchanges (order-book depth, trade analytics).
  name: Amberdata Spot API
  slug: amberdata-spot-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Addresses API from Amberdata — 10 operation(s) for addresses.
  name: Amberdata Addresses API
  slug: amberdata-addresses-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Blocks API from Amberdata — 1 operation(s) for blocks.
  name: Amberdata Blocks API
  slug: amberdata-blocks-api
- baseURL: https://api.amberdata.com/arc
  baseurl_source: declared
  description: The Classifications API from Amberdata — 1 operation(s) for classifications.
  name: Amberdata Classifications API
  slug: amberdata-classifications-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Contracts API from Amberdata — 1 operation(s) for contracts.
  name: Amberdata Contracts API
  slug: amberdata-contracts-api
- baseURL: https://api.amberdata.com/markets/spot/analytics
  baseurl_source: declared
  description: The Depth API from Amberdata — 7 operation(s) for depth.
  name: Amberdata Depth API
  slug: amberdata-depth-api
- baseURL: https://api.amberdata.com/defi
  baseurl_source: declared
  description: The Lending API from Amberdata — 10 operation(s) for lending.
  name: Amberdata Lending API
  slug: amberdata-lending-api
- baseURL: https://api.amberdata.com/market/defi
  baseurl_source: declared
  description: The Liquidity API from Amberdata — 1 operation(s) for liquidity.
  name: Amberdata Liquidity API
  slug: amberdata-liquidity-api
- baseURL: https://api.amberdata.com/market/defi
  baseurl_source: declared
  description: The Ohlcv API from Amberdata — 2 operation(s) for ohlcv.
  name: Amberdata Ohlcv API
  slug: amberdata-ohlcv-api
- baseURL: https://api.amberdata.com/markets
  baseurl_source: declared
  description: The Prices API from Amberdata — 4 operation(s) for prices.
  name: Amberdata Prices API
  slug: amberdata-prices-api
- baseURL: https://api.amberdata.com/arc
  baseurl_source: declared
  description: The Search API from Amberdata — 1 operation(s) for search.
  name: Amberdata Search API
  slug: amberdata-search-api
- baseURL: https://api.amberdata.com/defi
  baseurl_source: declared
  description: The Stablecoins API from Amberdata — 1 operation(s) for stablecoins.
  name: Amberdata Stablecoins API
  slug: amberdata-stablecoins-api
- baseURL: https://api.amberdata.com/market/metrics
  baseurl_source: declared
  description: The Supply API from Amberdata — 2 operation(s) for supply.
  name: Amberdata Supply API
  slug: amberdata-supply-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Tokens API from Amberdata — 6 operation(s) for tokens.
  name: Amberdata Tokens API
  slug: amberdata-tokens-api
- baseURL: https://api.amberdata.com/markets/spot/analytics
  baseurl_source: declared
  description: The Trade API from Amberdata — 6 operation(s) for trade.
  name: Amberdata Trade API
  slug: amberdata-trade-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Transactions API from Amberdata — 1 operation(s) for transactions.
  name: Amberdata Transactions API
  slug: amberdata-transactions-api
- baseURL: https://api.amberdata.com/arc
  baseurl_source: declared
  description: The Updates API from Amberdata — 1 operation(s) for updates.
  name: Amberdata Updates API
  slug: amberdata-updates-api
- baseURL: https://api.amberdata.com/markets/spot/analytics
  baseurl_source: declared
  description: The Volumes API from Amberdata — 2 operation(s) for volumes.
  name: Amberdata Volumes API
  slug: amberdata-volumes-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Analytics API from Amberdata, for analytics.
  name: Amberdata Analytics API
  slug: amberdata-analytics-api
- baseURL: https://api.amberdata.com/defi
  baseurl_source: declared
  description: The DEX API from Amberdata, for dex.
  name: Amberdata DEX API
  slug: amberdata-dex-api
- baseURL: https://api.amberdata.com/arc
  baseurl_source: declared
  description: The Exchanges API from Amberdata, for exchanges.
  name: Amberdata Exchanges API
  slug: amberdata-exchanges-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Market Cap API from Amberdata, for market cap.
  name: Amberdata Market Cap API
  slug: amberdata-market-cap-api
- baseURL: https://api.amberdata.com/blockchains
  baseurl_source: declared
  description: The Metrics API from Amberdata, for metrics.
  name: Amberdata Metrics API
  slug: amberdata-metrics-api
artifact_total: 64
asyncapis:
- description: AsyncAPI 2.6 description of Amberdata's **real-time WebSocket streaming** surface. Unlike the Groq reference (which exposes no WebSocket), Amberdata DOES publish a documented public WebSocket API. Cli
  name: Amberdata WebSocket Streaming API
  slug: amberdata-asyncapi
collections:
- collection_type: postman
  name: Asset Reference & Classification API
  slug: postman-amberdata-arc
- collection_type: postman
  name: blockchain-api
  slug: postman-amberdata-blockchain
- collection_type: postman
  name: Amberdata DeFi API
  slug: postman-amberdata-defi-api
- collection_type: postman
  name: Defi Market API
  slug: postman-amberdata-defi-market
- collection_type: postman
  name: Defi API
  slug: postman-amberdata-defi
- collection_type: postman
  name: derivatives-api
  slug: postman-amberdata-derivatives
- collection_type: postman
  name: Amberdata DeFi Futures API
  slug: postman-amberdata-futures-api
- collection_type: postman
  name: market-api
  slug: postman-amberdata-market
- collection_type: postman
  name: Market Metrics
  slug: postman-amberdata-metrics
- collection_type: postman
  name: Amberdata DeFi On-Chain API
  slug: postman-amberdata-on-chain-api
- collection_type: postman
  name: Amberdata DeFi Options API
  slug: postman-amberdata-options-api
- collection_type: postman
  name: Pricing
  slug: postman-amberdata-price
- collection_type: postman
  name: Amberdata DeFi Spot API
  slug: postman-amberdata-spot-api
- collection_type: postman
  name: spot-analytics
  slug: postman-amberdata-spot
- collection_type: open
  name: Amberdata DeFi API
  slug: open-amberdata-defi-api
- collection_type: open
  name: Amberdata DeFi Futures API
  slug: open-amberdata-futures-api
- collection_type: open
  name: Amberdata DeFi On-Chain API
  slug: open-amberdata-on-chain-api
- collection_type: open
  name: Amberdata DeFi Options API
  slug: open-amberdata-options-api
- collection_type: open
  name: Amberdata DeFi Spot API
  slug: open-amberdata-spot-api
- collection_type: open
  name: Amberdata API
  slug: open-amberdata
common:
- group: agent
  href: https://artifacts.apis.io/amberdata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amberdata/rules/amberdata-rules.yml
  title: ''
  type: Spectral
  url: rules/amberdata-rules.yml
- group: design
  href: https://artifacts.apis.io/amberdata/rules/amberdata-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amberdata-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amberdata/json-ld/amberdata-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amberdata-context.jsonld
- group: design
  href: https://artifacts.apis.io/amberdata/vocabulary/amberdata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amberdata-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/amberdata/a2a/amberdata-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/amberdata-a2a.yml
- group: other
  href: https://artifacts.apis.io/amberdata/hosts/amberdata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amberdata-hosts.yml
- group: other
  href: https://artifacts.apis.io/amberdata/vendors/amberdata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amberdata-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kaiko.com/news
- group: start
  title: ''
  type: Login
  url: https://app.kaiko.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.amberdata.com/markets/spot/trades/eth_usd
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amberdata/overview
- group: agent
  href: https://artifacts.apis.io/amberdata/agentic-access/amberdata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amberdata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amberdata/security/amberdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amberdata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amberdata/authentication/amberdata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amberdata-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.amberdata.io/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amberdata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amberdata
- group: company
  title: ''
  type: Website
  url: https://www.kaiko.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.amberdata.io
- group: commercial
  href: https://artifacts.apis.io/amberdata/plans/amberdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amberdata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amberdata/rate-limits/amberdata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amberdata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amberdata/finops/amberdata-finops.yml
  title: ''
  type: FinOps
  url: finops/amberdata-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.amberdata.io/data-dictionary/api-specs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.amberdata.io/real-time/websocket-getting-started
- group: operate
  title: ''
  type: Support
  url: mailto:support@amberdata.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amberdata.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amberdata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amberdata.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.amberdata.io
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.amberdata.io/changelog/api-changes
- group: operate
  href: https://artifacts.apis.io/amberdata/changelog/amberdata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amberdata-changelog.yml
- group: build
  href: https://artifacts.apis.io/amberdata/collections/amberdata.postman_collection.json
  title: ''
  type: Postman
  url: collections/amberdata.postman_collection.json
- group: agent
  href: https://artifacts.apis.io/amberdata/llms/amberdata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amberdata-llms.txt
- group: agent
  href: https://artifacts.apis.io/amberdata/well-known/amberdata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amberdata-well-known.yml
- group: agent
  href: https://artifacts.apis.io/amberdata/mcp/amberdata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amberdata-mcp.yml
- group: design
  href: https://artifacts.apis.io/amberdata/conformance/amberdata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amberdata-conformance.yml
- group: design
  href: https://artifacts.apis.io/amberdata/errors/amberdata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amberdata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amberdata/lifecycle/amberdata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amberdata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amberdata/conventions/amberdata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amberdata-conventions.yml
- group: design
  href: https://artifacts.apis.io/amberdata/data-model/amberdata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amberdata-data-model.yml
created: '2026-06-21'
description: Amberdata delivers institutional-grade digital asset and blockchain data through its REST API at https://api.amberdata.com. Coverage spans spot market data (prices, OHLCV, tickers, trades, order books), derivatives across futures and options (funding rates, open interest, liquidations, implied volatility, Greeks), DeFi (DEX trades and lending), and on-chain blockchain data (blocks, transactions, addresses, tokens, transfers), plus low-latency WebSocket streaming.
finops:
- has_sources: true
  method: generated
  name: Amberdata Finops
  primary_unit: ''
  service_category: Analytics and Data
  slug: amberdata-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amberdata.png
json_schemas:
- name: ApiResponse
  property_count: 4
  slug: amberdata-api-response
jsonld:
- class_count: 1
  name: Amberdata Context
  property_count: 4
  slug: amberdata-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.amberdata.io over HTTP; 3 tools listed.
  name: Amberdata MCP Server
  slug: amberdata-docs
modified: '2026-07-22'
name: Amberdata
nav: Providers
network: true
overview: 'Amberdata publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including WebSocket Streaming API, DeFi API, Futures API, and 25 more. Tagged areas include Cryptocurrency, Blockchain, Market Data, Digital Assets, and Derivatives.


  The Amberdata catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Amberdata''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, support, pricing, and 34 more developer resources.'
plans:
- name: Amberdata Plans Pricing
  plan_count: 2
  slug: amberdata-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Amberdata Rate Limits
  slug: amberdata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Amberdata — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: amberdata-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amberdata API Rules
  rule_count: 59
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 16
  slug: amberdata-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    base: 48.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.98
  coverage:
    artifact_dirs: 41
    catalog_earned: 61.2
    catalog_earned_first_party: 0.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 60.9
    discoverability: 81.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 27
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/amberdata/amberdata-2026-07-22T202146.png
security:
- kind: authentication
  name: Amberdata Authentication
  slug: amberdata-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amberdata Domain Security
  slug: amberdata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: get-asset-prices-and-vwap
  slug: amberdata-asset-prices-vwap
- name: profile-an-on-chain-address
  slug: amberdata-onchain-address-portfolio
- name: analyze-options-volatility
  slug: amberdata-options-volatility-surface
- name: get-a-spot-market-snapshot
  slug: amberdata-spot-market-snapshot
slug: amberdata
tags:
- Cryptocurrency
- Blockchain
- Market Data
- Digital Assets
- Derivatives
- DeFi
- Onchain
- Real-Time
website: https://www.kaiko.com
---
