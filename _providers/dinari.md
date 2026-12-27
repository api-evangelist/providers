---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Dinari Agentic Access
  operation_count: 61
  slug: dinari-agentic-access
  summary_line: 61 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api-enterprise.sbt.dinari.com/api/v2
  baseurl_source: declared
  description: '**`Accounts` represent the financial accounts of an `Entity`.** `Orders`, dividends, and other transactions are associated with an `Account`.'
  name: Dinari Accounts API
  phrasing_intents:
  - id: getEntityAccounts
    intent: List accounts for an entity
    question: Which accounts belong to my organization or a customer of mine?
  - id: createEntityAccounts
    intent: Create an account for an entity
    question: How do I open a new account for my organization or a customer?
  - id: getAccount
    intent: Get an account
    question: What are the details of a specific account?
  - id: createAccountDeactivation
    intent: Deactivate an account
    question: How do I stop a customer from trading in an account?
  - id: getAccountPortfolio
    intent: Get an account's portfolio
    question: What stocks and ETFs does an account hold?
  - id: getAccountCash
    intent: Get an account's cash balances
    question: How much cash and stablecoin does an account hold?
  - id: getAccountInterestPayments
    intent: Get interest payments to an account
    question: How much interest has an account earned on its stablecoin balance?
  - id: getAccountDividendPayments
    intent: Get dividend payments to an account
    question: Which stocks paid dividends into an account?
  phrasing_ops: 13
  slug: dinari-accounts-api
- baseURL: https://api-enterprise.sbt.dinari.com/api/v2
  baseurl_source: declared
  description: '**Corporate actions are events that affect the ownership of a `Stock`.** Corporate actions include dividends and stock splits.'
  name: Dinari Corporate Actions API
  phrasing_intents:
  - id: getStockSplits
    intent: List stock splits across all tradable stocks
    question: What stock splits have been announced across all tradable stocks?
  - id: getStockSplitsById
    intent: List stock splits for one stock
    question: How has a particular stock split over time?
  - id: getStockDividendsByStockId
    intent: List dividend announcements for a stock
    question: Which stocks have announced dividends?
  phrasing_ops: 3
  slug: dinari-corporate-actions-api
- baseURL: https://api-enterprise.sbt.dinari.com/api/v2
  baseurl_source: declared
  description: '**`Entities` represent a business or organization that uses the API, and their customers.** Dinari Partners are represented as an organization `Entity` in the API, with their own accounts. Individual '
  name: Dinari Entities API
  phrasing_intents:
  - id: getEntities
    intent: List the customers your organization manages
    question: Which customers does my organization manage?
  - id: createEntities
    intent: Create a customer entity
    question: How do I add a new customer to my organization?
  - id: getCurrentEntity
    intent: Get the current authenticated entity
    question: Which entity am I currently authenticated as?
  - id: getEntityById
    intent: Get a customer entity by ID
    question: How do I fetch one customer entity by its ID?
  - id: updateEntityById
    intent: Update a customer entity
    question: Can I change the reference ID of a managed customer?
  phrasing_ops: 5
  slug: dinari-entities-api
- baseURL: https://api-enterprise.sbt.dinari.com/api/v2
  baseurl_source: declared
  description: '**KYC (Know Your Customer) is a process of verifying the identity of customer `Entities`.** KYC is required for all customer `Entities` that transact on Dinari''s platform. Dinari provides a managed KY'
  name: Dinari KYC API
  phrasing_intents:
  - id: getEntityKyc
    intent: Get an entity's KYC data
    question: What KYC data has been collected for my entity?
  - id: createEntityKyc
    intent: Submit KYC data for an entity
    question: Can I submit KYC data for an entity myself?
  - id: getEntityKycDocument
    intent: Get KYC documents for a check
    question: What documents were uploaded for a KYC check?
  - id: createEntityKycDocument
    intent: Upload a KYC document
    question: How do I upload an ID or bank statement for KYC?
  - id: createManagedEntityKycEmbed
    intent: Get a KYC URL for an end customer
    question: How can I send my end customer to a KYC flow?
  phrasing_ops: 5
  slug: dinari-kyc-api
- baseURL: https://api-enterprise.sbt.dinari.com/api/v2
  baseurl_source: declared
  description: '**Managed `Orders` represent the buying and selling of assets using a Dinari-managed `Wallet`.** Similar to Proxied `Orders`, placing a managed `Order` creates an `OrderRequest` which is then submitte'
  name: Dinari Managed Orders API
  phrasing_intents:
  - id: createMarketBuyManagedOrderRequest
    intent: Place a market buy for an account
    question: How do I buy a stock at the current market price for an account?
  - id: createMarketSellManagedOrderRequest
    intent: Place a market sell for an account
    question: How do I sell shares at the current market price for an account?
  - id: createLimitBuyManagedOrderRequest
    intent: Place a limit buy for an account
    question: How do I buy shares at a specific price for an account?
  - id: createLimitSellManagedOrderRequest
    intent: Place a limit sell for an account
    question: How do I sell shares at a specific price for an account?
  phrasing_ops: 4
  slug: dinari-managed-orders-api
- baseURL: https://api-enterprise.sbt.dinari.com/api/v2
  baseurl_source: declared
  description: '**Dinari provides basic market data for `Stocks` and `Alloys` that are available to transact on.** This data is provided on a best-effort basis and we recommend using a dedicated provider for more int'
  name: Dinari Market Data API
  phrasing_intents:
  - id: getAlloys
    intent: List available dShares alloys
    question: Which dShares alloys are available to offer?
  - id: getAlloyCurrentPrice
    intent: Get the current price of an alloy
    question: What is the current price of a dShares alloy?
  - id: getAlloyPriceChart
    intent: Get an alloy's historical price chart
    question: How has a dShares alloy's price changed over time?
  - id: getStocks
    intent: List available stocks
    question: Which stocks can I offer to customers?
  - id: getStockCurrentPrice
    intent: Get the current price of a stock
    question: What is the current price of a stock?
  - id: getStockCurrentQuotesRouteV1
    intent: Get a stock's quote
    question: What is the latest quote for a stock, including volume and market cap?
  - id: getStockPriceChart
    intent: Get a stock's historical price chart
    question: How has a stock's price changed over time?
  - id: getStockNewsByStockId
    intent: Get news articles about a stock
    question: What news is coming out about a stock?
  phrasing_ops: 9
  slug: dinari-market-data-api
- baseURL: https://api-enterprise.sbt.dinari.com/api/v2
  baseurl_source: declared
  description: '**`Order Requests` represent requests for Dinari to create `Orders` on behalf of an `Account`.** `Order Requests` are created when placing **proxied orders** or **managed orders**. See their respectiv'
  name: Dinari Order Requests API
  phrasing_intents:
  - id: getListOrderRequests
    intent: List order requests
    question: What order requests have been placed on my account?
  - id: getOrderRequestById
    intent: Get an order request
    question: What is the status of one order request?
  - id: createEIP155OrderRequestPermit
    intent: Prepare a permit for an EVM order request
    question: How do I get a permit to place an order on the EVM network?
  - id: createEIP155OrderRequestPermitTransaction
    intent: Submit an EVM order request with a permit signature
    question: How do I submit an EVM order request once I have the permit signature?
  - id: createEip155PermitTransaction
    intent: Prepare an EVM permit transaction
    question: Can I prepare a transaction for an EVM permit without submitting the order?
  phrasing_ops: 5
  slug: dinari-order-requests-api
- baseURL: https://api-enterprise.sbt.dinari.com/api/v2
  baseurl_source: declared
  description: '**`Orders` represent the buying and selling of assets under an `Account`.** For `Accounts` using self-custodied `Wallets`, `Orders` are created and fulfilled by making calls to Dinari''s smart contract'
  name: Dinari Orders API
  phrasing_intents:
  - id: getEntityOrders
    intent: List an entity's orders
    question: Which dShares orders has my entity placed?
  - id: getOrders
    intent: List an account's orders
    question: What orders has a particular account placed?
  - id: getOrderById
    intent: Get an order by ID
    question: What is the status of one specific order?
  - id: createOrderCancellation
    intent: Cancel an order
    question: Can I cancel a single order that hasn't filled yet?
  - id: createBatchOrderCancellation
    intent: Cancel several orders at once
    question: Can I cancel many orders in one request?
  - id: getAccountAllOrderFulfillments
    intent: List all order fulfillments for an account
    question: Which dShares orders has my account fulfilled?
  - id: getAccountOrderFulfillments
    intent: List fulfillments for one order
    question: What did a specific order actually deliver?
  - id: getAccountOrderFulfillmentById
    intent: Get one order fulfillment
    question: How do I see the details of a single order fulfillment?
  phrasing_ops: 8
  slug: dinari-orders-api
- baseURL: https://api-enterprise.sbt.dinari.com/api/v2
  baseurl_source: declared
  description: '**`Wallets` represent the blockchain wallet that holds the assets of an `Account`.** An `Account` may be connected to a single `Wallet`. Individual `Entities` can connect their self-custodied `Wallets'
  name: Dinari Wallets API
  phrasing_intents:
  - id: getWallet
    intent: Get an account's wallet
    question: What wallet is connected to my account?
  - id: getAccountWalletConnectionNonce
    intent: Get a wallet connection nonce
    question: How do I connect a wallet to my account?
  - id: createAccountWalletConnection
    intent: Connect an external wallet to an account
    question: Can I connect an external wallet to my account?
  - id: createAccountWalletInternalConnection
    intent: Connect an internal wallet to an account
    question: Can I link an internal wallet to my account?
  phrasing_ops: 4
  slug: dinari-wallets-api
- baseURL: https://api-enterprise.sbt.dinari.com/api/v2
  baseurl_source: declared
  description: '**`Withdrawals` represent the transfer of stablecoins from an `Account` connected to a managed `Wallet` to another `Account` that is owned by the `Entity`.** Since the `Account` is backed by a managed'
  name: Dinari Withdrawals API
  phrasing_intents:
  - id: getAccountWithdrawalRequests
    intent: List withdrawal requests on an account
    question: What withdrawal requests have been made on my account?
  - id: createAccountWithdrawalRequests
    intent: Withdraw payment tokens to another account
    question: How do I send USD+ payment tokens from a managed account to another account?
  - id: getAccountWithdrawalRequest
    intent: Get one withdrawal request
    question: What are the details of a specific withdrawal request?
  - id: getAccountWithdrawals
    intent: List withdrawals from an account
    question: Which withdrawals have gone through on my account?
  - id: getAccountWithdrawal
    intent: Get a withdrawal from an account
    question: How do I look up one withdrawal on my account by its ID?
  phrasing_ops: 5
  slug: dinari-withdrawals-api
arazzos:
- description: Fetch a wallet-connection nonce, connect the wallet, fund the account via the sandbox faucet, and read the portfolio.
  name: Connect a wallet and fund an account
  slug: dinari-connect-wallet-and-fund
- description: Create an entity, run KYC, open an account, find a stock, and place a managed market buy.
  name: Onboard a customer and place a dShare order
  slug: dinari-onboard-and-trade
artifact_total: 44
asyncapis:
- description: Real-time market data and order updates over WebSocket. Clients authenticate with their API key + secret, then subscribe to market data (Level 2 order book, DFN quotes) and/or order data for their cus
  name: Dinari Streaming (WebSocket) API
  slug: dinari-streaming-asyncapi
collections:
- collection_type: postman
  name: Dinari Enterprise Accounts API
  slug: postman-dinari-accounts-api
- collection_type: postman
  name: Dinari Enterprise Accounts Corporate Actions API
  slug: postman-dinari-corporate-actions-api
- collection_type: postman
  name: Dinari Enterprise Accounts Entities API
  slug: postman-dinari-entities-api
- collection_type: postman
  name: Dinari Enterprise Accounts KYC API
  slug: postman-dinari-kyc-api
- collection_type: postman
  name: Dinari Enterprise Accounts Managed Orders API
  slug: postman-dinari-managed-orders-api
- collection_type: postman
  name: Dinari Enterprise Accounts Market Data API
  slug: postman-dinari-market-data-api
- collection_type: postman
  name: Dinari Enterprise Accounts Order Requests API
  slug: postman-dinari-order-requests-api
- collection_type: postman
  name: Dinari Enterprise Accounts Orders API
  slug: postman-dinari-orders-api
- collection_type: postman
  name: Dinari Enterprise Accounts Wallets API
  slug: postman-dinari-wallets-api
- collection_type: postman
  name: Dinari Enterprise Accounts Withdrawals API
  slug: postman-dinari-withdrawals-api
- collection_type: open
  name: Dinari Enterprise Accounts API
  slug: open-dinari-accounts-api
- collection_type: open
  name: Dinari Enterprise Accounts Corporate Actions API
  slug: open-dinari-corporate-actions-api
- collection_type: open
  name: Dinari Enterprise Accounts Entities API
  slug: open-dinari-entities-api
- collection_type: open
  name: Dinari Enterprise Accounts KYC API
  slug: open-dinari-kyc-api
- collection_type: open
  name: Dinari Enterprise Accounts Managed Orders API
  slug: open-dinari-managed-orders-api
- collection_type: open
  name: Dinari Enterprise Accounts Market Data API
  slug: open-dinari-market-data-api
- collection_type: open
  name: Dinari Enterprise Accounts Order Requests API
  slug: open-dinari-order-requests-api
- collection_type: open
  name: Dinari Enterprise Accounts Orders API
  slug: open-dinari-orders-api
- collection_type: open
  name: Dinari Enterprise Accounts Wallets API
  slug: open-dinari-wallets-api
- collection_type: open
  name: Dinari Enterprise Accounts Withdrawals API
  slug: open-dinari-withdrawals-api
common:
- group: commercial
  href: https://artifacts.apis.io/dinari/plans/dinari-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dinari-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dinari/capabilities/dinari-capability-edges.yml
  title: Dinari Business Capability Map
  type: CapabilityMap
  url: capabilities/dinari-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dinari/overview
- group: company
  title: ''
  type: Website
  url: https://dinari.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partners.dinari.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dinari.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dinari.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dinari.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://dinari.com/blog
- group: operate
  title: ''
  type: Support
  url: https://dinari.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dinaricrypto
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.dinari.com/docs/fees
- group: start
  title: ''
  type: SignUp
  url: https://partners.dinari.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dinari.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dinari.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dinari.com
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.dinari.com/docs/deprecations
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.dinari.com/changelog
- group: operate
  href: https://artifacts.apis.io/dinari/changelog/dinari-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dinari-changelog.yml
- group: build
  href: https://artifacts.apis.io/dinari/packages/dinari-packages.yml
  title: ''
  type: Packages
  url: packages/dinari-packages.yml
- group: build
  href: https://artifacts.apis.io/dinari/packages/dinari-packages.yml
  title: ''
  type: SDKs
  url: packages/dinari-packages.yml
- group: agent
  href: https://artifacts.apis.io/dinari/mcp/dinari-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/dinari-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dinari/llms/dinari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dinari-llms.txt
- group: other
  href: https://artifacts.apis.io/dinari/overlays/dinari-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dinari-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/dinari/conformance/dinari-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dinari-conformance.yml
- group: design
  href: https://artifacts.apis.io/dinari/errors/dinari-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dinari-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dinari/lifecycle/dinari-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dinari-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dinari/conventions/dinari-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dinari-conventions.yml
- group: design
  href: https://artifacts.apis.io/dinari/data-model/dinari-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dinari-data-model.yml
- group: start
  href: https://artifacts.apis.io/dinari/sandbox/dinari-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dinari-sandbox.yml
- group: docs
  href: https://artifacts.apis.io/dinari/asyncapi/dinari-streaming-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/dinari-streaming-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/dinari/authentication/dinari-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dinari-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dinari/security/dinari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dinari-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dinari/security/dinari-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dinari-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.dinari.com/docs/security
- group: agent
  href: https://artifacts.apis.io/dinari/agentic-access/dinari-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dinari-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/dinari/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dinari/arazzo/dinari-onboard-and-trade.yml
  title: Onboard a customer and place a dShare order
  type: Arazzo
  url: arazzo/dinari-onboard-and-trade.yml
- group: design
  href: https://artifacts.apis.io/dinari/arazzo/dinari-connect-wallet-and-fund.yml
  title: Connect a wallet and fund an account
  type: Arazzo
  url: arazzo/dinari-connect-wallet-and-fund.yml
- group: other
  href: https://artifacts.apis.io/dinari/privacy/dinari-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dinari-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/dinari/deprecation/dinari-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/dinari-deprecation-policy.yml
created: '2026-07-17'
description: Dinari provides tokenized US stocks and ETFs (dShares) backed 1:1 by real securities, giving businesses an API to offer global customers regulated access to over a hundred equities and index tokens across 85+ jurisdictions. The Dinari Enterprise API covers entity onboarding and KYC/KYB, brokerage account management, market data (prices, quotes, splits, dividends, news), managed and on-chain (EIP-155 permit) order requests, order fulfillment, blockchain wallet connection, token transfers, withdrawals, and a USD+ stablecoin for dividend payments. dShares settle on-chain across Arbitrum One, HyperEVM, and Avalanche C-Chain. Surfaced as a portfolio company of 500 Global and Version One Ventures and enriched into the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: Dinari Finops
  primary_unit: api access
  service_category: ''
  slug: dinari-finops
  template: false
image: https://cdn.prod.website-files.com/656fd13bce08f2dc3bc50573/6a2b7f71ca32dba392e2c452_dinari-og-2026.jpg
layout: provider
modified: '2026-07-18'
name: Dinari
nav: Providers
network: true
overview: 'Dinari publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, Corporate Actions API, Entities API, and 7 more. Tagged areas include Company, Tokenized Securities, Stocks, ETFs, and Brokerage.


  The Dinari catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dinari''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Dinari Plans Pricing
  plan_count: 5
  slug: dinari-plans-pricing
- name: Dinari Price Estimates
  plan_count: 0
  slug: dinari-price-estimates
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Dinari API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 6
  slug: dinari-rules
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.93
      facet: regulatory
      mean: 20.6
      score: 33.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.89
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 65.7
    developer_ergonomics: 72.7
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 63.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dinari/dinari-2026-07-25T212044.png
security:
- kind: authentication
  name: Dinari Authentication
  slug: dinari-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Dinari Domain Security
  slug: dinari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dinari Vulnerability Disclosure
  slug: dinari-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: Connect a wallet and fund a Dinari account
  slug: dinari-connect-wallet-and-fund
  url: https://artifacts.apis.io/dinari/skills/dinari-connect-wallet-and-fund.md
- name: Onboard a Dinari entity (KYC) and open an account
  slug: dinari-onboard-entity
  url: https://artifacts.apis.io/dinari/skills/dinari-onboard-entity.md
- name: Place a managed dShare order
  slug: dinari-place-managed-order
  url: https://artifacts.apis.io/dinari/skills/dinari-place-managed-order.md
slug: dinari
tags:
- Company
- Tokenized Securities
- Stocks
- ETFs
- Brokerage
- Market Data
- Blockchain
- Stablecoins
- Fintech
- KYC
- Order
- Wallets
- Real-Time
- Financial Services
website: https://dinari.com
---
