---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
api_count: 13
apis:
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Account API from BingX — 13 operation(s) for account.
  name: BingX Account API
  phrasing_intents:
  - id: get-openApi-account-transfer-v1-subAccount-asset-transferHistory
    intent: Query sub-account asset transfer history
    question: How do I see the asset transfer history between my sub-accounts?
  - id: post-openApi-account-transfer-v1-subAccount-transferAsset
    intent: Transfer assets between sub-accounts
    question: How do I move funds from my main account to a sub-account?
  - id: post-openApi-account-transfer-v1-subAccount-transferAsset-supportCoins
    intent: List coins transferable between master and sub-accounts
    question: Which coins can a sub-account transfer to its master?
  - id: get-openApi-account-v1-allAccountBalance
    intent: Get an account's asset overview
    question: What is my total account balance across all assets?
  - id: get-openApi-account-v1-apiKey-query
    intent: Query an API key's details
    question: What permissions does my API key have?
  - id: post-openApi-account-v1-innerTransfer-authorizeSubAccount
    intent: Authorize a sub-account for internal transfers
    question: How do I allow a sub-account to receive internal transfers?
  - id: get-openApi-account-v1-uid
    intent: Get my account's UID
    question: What is my account's unique user ID?
  - id: post-openApi-api-asset-v1-transfer
    intent: Transfer assets between accounts
    question: How do I transfer assets between my own accounts?
  phrasing_ops: 13
  slug: bingx-account-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent API from BingX — 8 operation(s) for agent.
  name: BingX Agent API
  phrasing_intents:
  - id: get-openApi-agent-v1-account-inviteAccountList
    intent: List invited users
    question: Which users have I invited as an agent?
  - id: get-openApi-agent-v1-account-inviteRelationCheck
    intent: Check my agent invite relation
    question: Is my agent invite relation still valid?
  - id: get-openApi-agent-v1-account-superiorCheck
    intent: Verify my superior
    question: Is my superior account verified?
  - id: get-openApi-agent-v1-asset-depositDetailList
    intent: List invited users' deposit details
    question: What deposits have my invited users made?
  - id: get-openApi-agent-v1-asset-partnerData
    intent: Get partner information
    question: What partner information is on file for me?
  - id: get-openApi-agent-v1-commissionDataList-referralCode
    intent: Get my referral code data
    question: What are the details of the referral code I share?
  - id: get-openApi-agent-v1-reward-third-commissionDataList
    intent: Get API commission data
    question: How much API commission have I earned from non-invited users?
  - id: get-openApi-agent-v2-reward-commissionDataList
    intent: Get daily commission details
    question: How much commission did I earn each day?
  phrasing_ops: 8
  slug: bingx-agent-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Coin-M Futures API from BingX — 21 operation(s) for coin-m futures.
  name: BingX Coin-M Futures API
  phrasing_intents:
  - id: get-openApi-cswap-v1-market-contracts
    intent: Get coin-m futures contract info
    question: What are the details of the coin-margined futures contracts?
  - id: get-openApi-cswap-v1-market-depth
    intent: Get the order book depth
    question: What is the best bid and ask price for a coin-m futures contract?
  - id: get-openApi-cswap-v1-market-klines
    intent: Get K-line candlestick data
    question: Can I get 1-hour candles for a coin-m futures contract?
  - id: get-openApi-cswap-v1-market-openInterest
    intent: Get open interest for coin-m futures
    question: How much open interest does a coin-m futures contract have?
  - id: get-openApi-cswap-v1-market-premiumIndex
    intent: Get funding rate and index price
    question: What is the current funding rate and index price for a coin-m futures contract?
  - id: get-openApi-cswap-v1-market-ticker
    intent: Get 24-hour price change
    question: What is the 24-hour price change for a coin-m futures contract?
  - id: get-openApi-cswap-v1-trade-allFillOrders
    intent: Get all fill orders
    question: Which trades have been filled on my account?
  - id: delete-openApi-cswap-v1-trade-allOpenOrders
    intent: Cancel all open orders
    question: How do I cancel every open order at once?
  phrasing_ops: 23
  slug: bingx-coin-m-futures-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Copy Trading API from BingX — 11 operation(s) for copy trading.
  name: BingX Copy Trading API
  phrasing_intents:
  - id: get-openApi-copyTrading-v1-PFutures-profitDetail
    intent: Get copy trading profit details
    question: How much has a copy trading trader made on perpetual futures?
  - id: get-openApi-copyTrading-v1-PFutures-profitHistorySummarys
    intent: Get perpetual futures copy trading profit history
    question: What is the overall profit history of a perpetual futures copy trader?
  - id: post-openApi-copyTrading-v1-PFutures-setCommission
    intent: Set a perpetual futures copy trader's commission
    question: How do I change the commission rate a perpetual futures copy trader charges?
  - id: get-openApi-copyTrading-v1-PFutures-traderDetail
    intent: Get a perpetual futures copy trader's overview
    question: What is a perpetual futures copy trader's personal trading overview?
  - id: get-openApi-copyTrading-v1-PFutures-tradingPairs
    intent: List perpetual futures copy trading pairs
    question: Which perpetual futures pairs can I copy trade?
  - id: get-openApi-copyTrading-v1-spot-historyOrder
    intent: Query historical spot copy trading orders
    question: Can I see the historical orders of a spot copy trader?
  - id: get-openApi-copyTrading-v1-spot-profitDetail
    intent: Get spot copy trading profit details
    question: How much has a spot copy trader made?
  - id: get-openApi-copyTrading-v1-spot-profitHistorySummarys
    intent: Get spot copy trading profit history
    question: What is the overall profit history of a spot copy trader?
  phrasing_ops: 11
  slug: bingx-copy-trading-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  description: The Fund API from BingX — 1 operation(s) for fund.
  name: BingX Fund API
  phrasing_intents:
  - id: get-openApi-fund-v1-account-balance
    intent: Check my fund account balance
    question: What is the balance of my fund account?
  phrasing_ops: 1
  slug: bingx-fund-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  description: The Other API from BingX — 1 operation(s) for other.
  name: BingX Other API
  phrasing_intents:
  - id: get-openApi-v1-account-apiPermissions
    intent: Check my API key's permissions
    question: Which endpoints can my API key access?
  phrasing_ops: 1
  slug: bingx-other-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  description: The Perpetual Futures (USDT-M) API from BingX — 53 operation(s) for perpetual futures (usdt-m).
  name: BingX Perpetual Futures (USDT-M) API
  phrasing_intents:
  - id: get-openApi-swap-v1-maintMarginRatio
    intent: Get maintenance margin ratio
    question: What maintenance margin ratio does a perpetual futures contract require?
  - id: get-openApi-swap-v1-market-historicalTrades
    intent: Get historical swap trades
    question: What were the past trades on a perpetual futures contract?
  - id: get-openApi-swap-v1-market-markPriceKlines
    intent: Get mark price candlesticks
    question: What are the mark price candlesticks for a perpetual futures contract?
  - id: get-openApi-swap-v1-positionMargin-history
    intent: Get isolated margin change history
    question: What has my isolated margin balance changed to over time?
  - id: get-openApi-swap-v1-positionSide-dual
    intent: Check my position mode
    question: Am I in dual position mode?
  - id: post-openApi-swap-v1-positionSide-dual
    intent: Set my position mode
    question: How do I switch to dual position mode?
  - id: get-openApi-swap-v1-ticker-price
    intent: Get perpetual futures prices
    question: What is the current price of a perpetual futures contract?
  - id: post-openApi-swap-v1-trade-amend
    intent: Modify a swap order
    question: Can I modify an existing perpetual futures order?
  phrasing_ops: 60
  slug: bingx-perpetual-futures-usdt-m-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  description: The Social API from BingX — 1 operation(s) for social.
  name: BingX Social API
  phrasing_intents:
  - id: post-openApi-social-v1-swap-signal
    intent: Create a swap signal
    question: How do I create a social signal for a swap?
  phrasing_ops: 1
  slug: bingx-social-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  description: The Spot API from BingX — 28 operation(s) for spot.
  name: BingX Spot API
  phrasing_intents:
  - id: get-openApi-spot-v1-account-balance
    intent: Check spot account balances
    question: How much of each spot asset do I hold?
  - id: get-openApi-spot-v1-common-symbols
    intent: List spot trading symbols
    question: Which spot pairs can I trade?
  - id: get-openApi-spot-v1-market-depth
    intent: Get the spot order book
    question: What is the current spot order book for a pair?
  - id: post-openApi-spot-v1-oco-cancel
    intent: Cancel an OCO order list
    question: How do I cancel an OCO order list?
  - id: get-openApi-spot-v1-oco-historyOrderList
    intent: List OCO historical orders
    question: What OCO orders have I placed in the past?
  - id: get-openApi-spot-v1-oco-openOrderList
    intent: List open OCO orders
    question: Which OCO orders are still open?
  - id: post-openApi-spot-v1-oco-order
    intent: Place an OCO order
    question: How do I place an OCO order?
  - id: get-openApi-spot-v1-oco-orderList
    intent: Get an OCO order list
    question: What is the status of an OCO order list?
  phrasing_ops: 28
  slug: bingx-spot-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  description: The Sub-Account API from BingX — 8 operation(s) for sub-account.
  name: BingX Sub Account API
  phrasing_intents:
  - id: get-openApi-subAccount-v1-allAccountBalance
    intent: Batch query asset balances of all sub-accounts
    question: Can I get the total asset balance across every sub-account in one call?
  - id: post-openApi-subAccount-v1-apiKey-create
    intent: Create an API key for a sub-account
    question: How do I generate an API key for a sub-account?
  - id: post-openApi-subAccount-v1-apiKey-del
    intent: Delete a sub-account API key
    question: How do I revoke an API key from a sub-account?
  - id: post-openApi-subAccount-v1-apiKey-edit
    intent: Edit a sub-account API key
    question: Can I rotate or edit an existing API key on a sub-account?
  - id: get-openApi-subAccount-v1-assets
    intent: Query a sub-account's asset account
    question: What is the asset account balance of one sub-account?
  - id: post-openApi-subAccount-v1-create
    intent: Create a sub-account
    question: How do I create a new sub-account?
  - id: get-openApi-subAccount-v1-list
    intent: List sub-accounts
    question: Which sub-accounts exist under my master account?
  - id: post-openApi-subAccount-v1-updateStatus
    intent: Freeze or unfreeze a sub-account
    question: How do I freeze a sub-account?
  phrasing_ops: 8
  slug: bingx-sub-account-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  description: The User Data Stream API from BingX — 1 operation(s) for user data stream.
  name: BingX User Data Stream API
  phrasing_intents:
  - id: delete-openApi-user-auth-userDataStream
    intent: Close a user data stream listen key
    question: How do I stop receiving user data stream updates by closing the listen key?
  - id: put-openApi-user-auth-userDataStream
    intent: Extend a user data stream listen key
    question: How do I keep my user data stream listen key alive after it expires?
  - id: post-openApi-user-auth-userDataStream
    intent: Generate a user data stream listen key
    question: How do I get a listen key for the user data stream?
  phrasing_ops: 3
  slug: bingx-user-data-stream-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  description: The Wallet API from BingX — 11 operation(s) for wallet.
  name: BingX Wallet API
  phrasing_intents:
  - id: get-openApi-wallets-v1-capital-config-getall
    intent: Get deposit and withdrawal limits per currency
    question: What is the minimum and maximum deposit and withdrawal amount for each currency?
  - id: get-openApi-wallets-v1-capital-deposit-address
    intent: Get my main account deposit address
    question: What deposit address should I send funds to from my main account?
  - id: get-openApi-wallets-v1-capital-deposit-querySubAddress
    intent: Get a sub-account's deposit address
    question: What deposit address should I send funds to for one of my sub-accounts?
  - id: get-openApi-wallets-v1-capital-deposit-riskRecords
    intent: View deposit risk control records
    question: What risk control records exist for my deposits?
  - id: get-openApi-wallets-v1-capital-deposit-subHisrec
    intent: Get a sub-account's deposit history
    question: What has been deposited into one of my sub-accounts?
  - id: post-openApi-wallets-v1-capital-innerTransfer-apply
    intent: Transfer funds between my main account and sub-accounts
    question: How do I move funds from my main account into a sub-account?
  - id: get-openApi-wallets-v1-capital-innerTransfer-records
    intent: View my main account's internal transfer records
    question: What internal transfers have I made from my main account?
  - id: get-openApi-wallets-v1-capital-subAccount-deposit-address
    intent: Get a sub-account's deposit address
    question: How do I get the deposit address for a sub-account?
  phrasing_ops: 11
  slug: bingx-wallet-api
- baseURL: https://open-api.bingx.com
  baseurl_source: declared
  description: The Wealth API from BingX — 5 operation(s) for wealth.
  name: BingX Wealth API
  phrasing_intents:
  - id: post-openApi-wealth-v1-product-dual-currency-invest-asset-list
    intent: List dual-currency wealth products
    question: Which dual-currency wealth products can I invest in?
  - id: post-openApi-wealth-v1-product-dual-currency-order
    intent: Place a dual-currency wealth investment order
    question: How do I buy a dual-currency wealth product?
  - id: get-openApi-wealth-v1-product-dual-currency-order-records
    intent: List dual-currency wealth order history
    question: What dual-currency wealth orders have I placed?
  - id: get-openApi-wealth-v1-product-dual-currency-position
    intent: Query my dual-currency wealth position
    question: What dual-currency wealth position do I hold?
  - id: get-openApi-wealth-v1-product-dual-currency-pre-order
    intent: Get a dual-currency pre-order quote
    question: Can I see a quote before placing a dual-currency wealth order?
  phrasing_ops: 5
  slug: bingx-wealth-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/bingx/capabilities/bingx-capability-edges.yml
  title: BingX Business Capability Map
  type: CapabilityMap
  url: capabilities/bingx-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://bingx.com/en/price
- group: design
  href: https://artifacts.apis.io/bingx/rules/bingx-rules.yml
  title: ''
  type: Spectral
  url: rules/bingx-rules.yml
- group: design
  href: https://artifacts.apis.io/bingx/conformance/bingx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bingx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bingx/well-known/bingx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bingx-well-known.yml
- group: other
  href: https://artifacts.apis.io/bingx/hosts/bingx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bingx-hosts.yml
- group: other
  href: https://artifacts.apis.io/bingx/vendors/bingx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bingx-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bingx/security/bingx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bingx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bingx.com
- group: docs
  title: ''
  type: Documentation
  url: https://bingx-api.github.io/docs-v3/
- group: docs
  title: ''
  type: APIReference
  url: https://bingx-api.github.io/docs-v3/
- group: company
  title: ''
  type: Blog
  url: https://bingx.com/en/blog
- group: company
  title: ''
  type: Newsroom
  url: https://bingx.com/en/news
- group: start
  title: ''
  type: Login
  url: https://bingx.com/en/accounts/login
- group: start
  title: ''
  type: SignUp
  url: https://bingx.com/en/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bingx.com/en/support/articles/360034388413
- group: operate
  title: ''
  type: Support
  url: https://bingx.com/en/help
- group: other
  href: https://artifacts.apis.io/bingx/privacy/bingx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bingx-privacy-policy.yml
created: '2026-10-13'
description: BingX is a cryptocurrency exchange offering spot, perpetual futures (USDT-M and Coin-M), copy trading and wealth products. It exposes a public REST trading API at open-api.bingx.com and WebSocket market data streams, authenticated with an API key header and HMAC SHA256 request signatures.
image: https://static-app.bb-os.com/fe-common/assets/share_card.png?v=20240123
layout: provider
modified: '2026-10-13'
name: BingX
nav: Providers
network: true
overview: 'BingX is listed with 13 APIs on the [APIs.io](https://apis.io/) network, including Account API, Agent API, Coin-M Futures API, and 10 more. Tagged areas include Company, Cryptocurrency, Exchange, Trading, and Financial Services.


  The BingX catalog on APIs.io includes 1 Spectral governance ruleset.


  BingX''s developer surface includes pricing, documentation, API reference, engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: BingX API Rules
  rule_count: 10
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 0
  slug: bingx-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 20.6
      score: 11.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 15.9
    contract_quality: 14.4
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 21.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 14
      marker_coverage: 100.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bingx/bingx-2026-11-03T121739.png
security:
- kind: domain-security
  name: BingX Domain Security
  slug: bingx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bingx
tags:
- Company
- Cryptocurrency
- Exchange
- Trading
- Financial Services
website: https://bingx.com
---
