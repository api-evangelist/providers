---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The Accounts API from Copper.co — 1 operation(s) for accounts.
  name: Copper.co Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: Get deprecated accounts (deprecated)
    question: Is the old accounts endpoint still supported?
  phrasing_ops: 1
  slug: copper-co-accounts-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The address-book API from Copper.co — 2 operation(s) for address-book.
  name: Copper.co Address Book API
  phrasing_intents:
  - id: getCryptoAddresses
    intent: List crypto addresses in the address book
    question: Which crypto addresses are in our address book?
  - id: postCryptoAddresses
    intent: Add a crypto address to the address book
    question: How do I add a new crypto address to the address book?
  - id: deleteCryptoAddressesByCryptoAddressId
    intent: Deactivate a crypto address
    question: How do I deactivate a crypto address?
  - id: getCryptoAddressesByCryptoAddressId
    intent: Get a crypto address
    question: What are the details of one crypto address?
  phrasing_ops: 4
  slug: copper-co-address-book-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The blockchain API from Copper.co — 1 operation(s) for blockchain.
  name: Copper.co Blockchain API
  phrasing_intents:
  - id: postBlockchainValidateAddress
    intent: Validate a blockchain address
    question: Is a given wallet address valid for a currency?
  phrasing_ops: 1
  slug: copper-co-blockchain-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The clearloop API from Copper.co — 9 operation(s) for clearloop.
  name: Copper.co Clearloop API
  phrasing_intents:
  - id: getClearloopActions
    intent: List ClearLoop actions
    question: What ClearLoop actions have been taken on my portfolio?
  - id: getClearloopActionsByActionId
    intent: Get a ClearLoop action
    question: What happened in a specific ClearLoop action?
  - id: getClearloopBalances
    intent: Get ClearLoop balances
    question: How much is available in my ClearLoop balances?
  - id: getClearloopExchanges
    intent: List ClearLoop exchanges
    question: Which exchanges support ClearLoop?
  - id: getClearloopExchangesByExchangeId
    intent: Get a ClearLoop exchange
    question: What are the details of one ClearLoop exchange?
  - id: getClearloopPortfolios
    intent: List ClearLoop portfolios
    question: What portfolios exist in ClearLoop?
  - id: getClearloopPortfoliosByPortfolioId
    intent: Get a ClearLoop portfolio
    question: What are the details of one ClearLoop portfolio?
  - id: getClearloopSettlements
    intent: List ClearLoop settlements
    question: Which ClearLoop settlements have been processed?
  phrasing_ops: 9
  slug: copper-co-clearloop-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  conformant_ops: 0
  description: The currencies API from Copper.co — 3 operation(s) for currencies.
  name: Copper.co Currencies API
  phrasing_intents:
  - id: getCurrencies
    intent: List supported currencies
    question: Which currencies does Copper support?
  - id: getCurrenciesByCurrency}{mainCurrency
    intent: Get a currency pair
    question: What is the exchange rate between two currencies?
  - id: getCurrenciesByCurrency}{mainCurrencyTradingFees
    intent: Estimate trading fees for a currency pair
    question: How much will trading fees cost for a given amount in a currency pair?
  phrasing_ops: 3
  slug: copper-co-currencies-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The deposit-targets API from Copper.co — 2 operation(s) for deposit-targets.
  name: Copper.co Deposit Targets API
  phrasing_intents:
  - id: getDepositTargets
    intent: List deposit targets
    question: Which deposit targets does my portfolio hold?
  - id: postDepositTargets
    intent: Create a deposit target
    question: How do I add a new deposit target for a portfolio?
  - id: patchDepositTargetsByDepositTargetId
    intent: Activate a currency on a deposit target
    question: How do I activate a currency on an existing deposit target?
  phrasing_ops: 3
  slug: copper-co-deposit-targets-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The Exchange API from Copper.co — 1 operation(s) for exchange.
  name: Copper.co Exchange API
  phrasing_intents:
  - id: postExchange
    intent: Execute an exchange action
    question: How do I execute an exchange action on Hyperliquid?
  phrasing_ops: 1
  slug: copper-co-exchange-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The files API from Copper.co — 1 operation(s) for files.
  name: Copper.co Files API
  phrasing_intents:
  - id: getFilesByFileId
    intent: Download a file
    question: How do I download a file by its ID?
  phrasing_ops: 1
  slug: copper-co-files-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The lending API from Copper.co — 34 operation(s) for lending.
  name: Copper.co Lending API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdLoans
    intent: List an organization's loans
    question: Which loans does an organization have outstanding?
  - id: patchOrganizationsByOrganizationIdLoans
    intent: Dry-run a loan's LTV or collateral needed
    question: Is it possible to see what a loan would be worth in LTV before committing?
  - id: postOrganizationsByOrganizationIdLoans
    intent: Create a loan
    question: How do I lend money to a counterparty?
  - id: patchOrganizationsByOrganizationIdLoansByAcceptExtensionLoanId
    intent: Accept a borrower's loan term extension
    question: Can a borrower ask to extend a loan's maturity, and how does the lender accept it?
  - id: patchOrganizationsByOrganizationIdLoansByAcceptInterestLoanId
    intent: Accept a borrower's interest payment request
    question: How does a borrower ask the lender to accept their interest payment?
  - id: patchOrganizationsByOrganizationIdLoansByAcceptLoanId
    intent: Accept a loan offer
    question: How does a borrower accept a loan offer?
  - id: patchOrganizationsByOrganizationIdLoansByAcceptRebalanceLoanId
    intent: Accept a borrower's loan rebalance request
    question: Can a borrower ask to rebalance a loan, and how does the lender accept it?
  - id: patchOrganizationsByOrganizationIdLoansByAcceptRepaymentLoanId
    intent: Accept a borrower's loan repayment
    question: Can a borrower repay a loan early, and how does the lender accept it?
  phrasing_ops: 36
  slug: copper-co-lending-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The network API from Copper.co — 1 operation(s) for network.
  name: Copper.co Network API
  phrasing_intents:
  - id: getOrganizationsByOrganizationIdCounterparties
    intent: List counterparties on my network
    question: Who are the counterparties on my Copper Network?
  phrasing_ops: 1
  slug: copper-co-network-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The orders API from Copper.co — 8 operation(s) for orders.
  name: Copper.co Orders API
  phrasing_intents:
  - id: postDryRunOrders
    intent: Preview an order without placing it
    question: Can I preview a buy or sell order before placing it?
  - id: getOrders
    intent: List orders
    question: Which orders have I placed?
  - id: postOrders
    intent: Place a single order
    question: How do I place a buy or sell order?
  - id: postOrders
    intent: Bulk create orders
    question: How do I create many orders in one request?
  - id: patchOrdersByAcceptOtcOrderId
    intent: Accept a counterparty settlement order
    question: How do I accept a counterparty's settlement order?
  - id: patchOrdersByCancelOrderId
    intent: Cancel an order
    question: How do I cancel an order I placed?
  - id: patchOrdersByCoSignOrderId
    intent: Co-sign an order
    question: How do I co-sign an order?
  - id: getOrdersByOrderId
    intent: Get an order
    question: What is the status of one order?
  phrasing_ops: 10
  slug: copper-co-orders-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The organizations API from Copper.co — 3 operation(s) for organizations.
  name: Copper.co Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations
    question: Which organizations exist in Copper?
  - id: getOrganizationsByOrganizationIdActivities
    intent: List an organization's activities
    question: What activities have happened in an organization?
  - id: getOrganizationsByOrganizationIdMembers
    intent: List members of an organization
    question: Who are the members of an organization?
  phrasing_ops: 3
  slug: copper-co-organizations-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The portfolios API from Copper.co — 2 operation(s) for portfolios.
  name: Copper.co Portfolios API
  phrasing_intents:
  - id: getPortfolios
    intent: List portfolios
    question: Which portfolios exist in my organization?
  - id: postPortfolios
    intent: Create a portfolio
    question: How do I create a new portfolio for an organization?
  - id: deletePortfoliosByPortfolioId
    intent: Archive a portfolio
    question: How do I archive a portfolio?
  - id: getPortfoliosByPortfolioId
    intent: Get a portfolio
    question: What are the details of one portfolio?
  phrasing_ops: 4
  slug: copper-co-portfolios-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The reports API from Copper.co — 6 operation(s) for reports.
  name: Copper.co Reports API
  phrasing_intents:
  - id: postReportsLending
    intent: Create a lending report
    question: How do I generate a report of lending activity for one organization?
  - id: postReportsOrdersNet
    intent: Create an orders net report
    question: How do I get a net report of terminated orders?
  - id: postReportsStakeOrders
    intent: Create a stake orders report
    question: How do I report on stake orders that were terminated?
  - id: postReportsStakeRewards
    intent: Create a stake rewards report
    question: How do I report on staking rewards earned?
  - id: postReportsWalletsNetAssetValues
    intent: Create a net asset value report
    question: How do I get a net asset value statement for a date range?
  - id: postReportsWalletsWalletsSnapshots
    intent: Create a balance snapshot report
    question: How do I get a snapshot of wallet balances over time?
  phrasing_ops: 6
  slug: copper-co-reports-api
- baseURL: http://0.0.0.0:3010
  baseurl_source: contract
  description: The Sign Async API from Copper.co — 2 operation(s) for sign async.
  name: Copper.co Sign Async API
  phrasing_intents:
  - id: postSignAsync
    intent: Sign a transaction asynchronously
    question: How do I sign a transaction request without waiting for the signature?
  - id: getSignAsyncByTransactionRequestId
    intent: Check an async sign request
    question: Has my async transaction request been signed yet?
  phrasing_ops: 2
  slug: copper-co-sign-async-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The stake API from Copper.co — 3 operation(s) for stake.
  name: Copper.co Stake API
  phrasing_intents:
  - id: getStakingActiveStakes
    intent: List staked positions that are active
    question: Which positions am I currently staking in?
  - id: getStakingOutstandingStakes
    intent: List staked positions that are outstanding
    question: What staking positions are still outstanding?
  - id: getStakingPendingStakes
    intent: List staked positions waiting to start
    question: Which staking positions are still pending?
  phrasing_ops: 3
  slug: copper-co-stake-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The trades API from Copper.co — 19 operation(s) for trades.
  name: Copper.co Trades API
  phrasing_intents:
  - id: getTrades
    intent: List trades
    question: Which trades has my organization done?
  - id: postTrades
    intent: Initiate a new trade
    question: How do I start a new trade with a counterparty?
  - id: patchTradesByAcceptClosureTradeId
    intent: Accept a pending trade closure
    question: How do I accept a trade closure my counterparty initiated?
  - id: patchTradesByAcceptDefaultTradeId
    intent: Accept a pending trade default
    question: How do I accept a trade default my counterparty flagged?
  - id: patchTradesByAcceptTradeId
    intent: Accept a trade
    question: How do I accept a trade offer from a counterparty?
  - id: patchTradesByCancelClosureTradeId
    intent: Cancel a pending trade closure
    question: How do I stop a trade closure before it is accepted?
  - id: patchTradesByCancelCollateralTopUpTradeId
    intent: Cancel a pending collateral top-up request
    question: How do I withdraw a collateral top-up request before the counterparty reviews it?
  - id: patchTradesByCancelCollateralTradeId
    intent: Cancel a pending collateral release request
    question: How do I stop a collateral release request before it is reviewed?
  phrasing_ops: 20
  slug: copper-co-trades-api
- baseURL: https://api.copper.co/platform
  baseurl_source: declared
  description: The wallets API from Copper.co — 2 operation(s) for wallets.
  name: Copper.co Wallets API
  phrasing_intents:
  - id: getWallets
    intent: List wallets with balances
    question: Which wallets in my portfolio have a balance?
  - id: postWallets
    intent: Create a wallet
    question: How do I open a new wallet in a portfolio?
  - id: getWalletsByWalletId
    intent: Get a wallet's details
    question: What are the details of one wallet?
  phrasing_ops: 3
  slug: copper-co-wallets-api
artifact_total: 45
asyncapis:
- description: ''
  name: Copper Co Webhooks
  slug: copper-co-webhooks
collections:
- collection_type: open
  name: Copper Platform Deprecated Accounts API
  slug: open-copper-co-accounts-api
- collection_type: open
  name: Copper Platform Address Book API
  slug: open-copper-co-address-book-api
- collection_type: open
  name: Copper Platform Blockchain API
  slug: open-copper-co-blockchain-api
- collection_type: open
  name: Copper Platform Clearloop API
  slug: open-copper-co-clearloop-api
- collection_type: open
  name: Copper Platform Currencies API
  slug: open-copper-co-currencies-api
- collection_type: open
  name: Copper Platform Deposit Targets API
  slug: open-copper-co-deposit-targets-api
- collection_type: open
  name: Copper Platform Exchange API
  slug: open-copper-co-exchange-api
- collection_type: open
  name: Copper Platform Files API
  slug: open-copper-co-files-api
- collection_type: open
  name: Copper Co Lending API
  slug: open-copper-co-lending-api
- collection_type: open
  name: Copper Platform Network API
  slug: open-copper-co-network-api
- collection_type: open
  name: Copper Platform Orders API
  slug: open-copper-co-orders-api
- collection_type: open
  name: Copper Platform Organizations API
  slug: open-copper-co-organizations-api
- collection_type: open
  name: Copper Platform Portfolios API
  slug: open-copper-co-portfolios-api
- collection_type: open
  name: Copper Platform Reports API
  slug: open-copper-co-reports-api
- collection_type: open
  name: Copper Unlimited Online Sign Async API
  slug: open-copper-co-sign-async-api
- collection_type: open
  name: Copper Platform Stake API
  slug: open-copper-co-stake-api
- collection_type: open
  name: Copper Platform Trades API
  slug: open-copper-co-trades-api
- collection_type: open
  name: Copper Platform Wallets API
  slug: open-copper-co-wallets-api
common:
- group: other
  href: https://artifacts.apis.io/copper-co/capabilities/copper-co-capability-edges.yml
  title: Copper.co Business Capability Map
  type: CapabilityMap
  url: capabilities/copper-co-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/copper-co/overlays/copper-co-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/copper-co-platform-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://copper.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.copper.co/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.copper.co/guides/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.copper.co/api-reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.copper.co/api-reference/getting-started
- group: auth
  href: https://artifacts.apis.io/copper-co/authentication/copper-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/copper-co-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://help.copper.co
- group: company
  title: ''
  type: Blog
  url: https://copper.co/en/insights/company-news
- group: commercial
  title: ''
  type: Pricing
  url: https://copper.co/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://copper.co/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://copper.co/en/privacy
- group: build
  title: ''
  type: Postman
  url: https://developer.copper.co/api-reference/try-it-out#postman-collection
- group: operate
  href: https://artifacts.apis.io/copper-co/changelog/copper-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/copper-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/copper-co/lifecycle/copper-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/copper-co-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://copper.co/en/status
- group: operate
  href: https://artifacts.apis.io/copper-co/lifecycle/copper-co-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/copper-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/copper-co/conventions/copper-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/copper-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/copper-co/conventions/copper-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/copper-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/copper-co/errors/copper-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/copper-co-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/copper-co/rate-limits/copper-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/copper-co-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/copper-co/sandbox/copper-co-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/copper-co-sandbox.yml
- group: design
  href: https://artifacts.apis.io/copper-co/asyncapi/copper-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/copper-co-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/copper-co/mcp/copper-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/copper-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/copper-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/copper-co/a2a/copper-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/copper-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/copper-co/llms/copper-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/copper-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/copper-co/well-known/copper-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/copper-co-well-known.yml
- group: design
  href: https://artifacts.apis.io/copper-co/conformance/copper-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/copper-co-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://copper.co/en/security
- group: auth
  href: https://artifacts.apis.io/copper-co/security/copper-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/copper-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/copper-co/security/copper-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copper-co-domain-security.yml
- group: build
  href: https://artifacts.apis.io/copper-co/packages/copper-co-packages.yml
  title: ''
  type: Packages
  url: packages/copper-co-packages.yml
- group: commercial
  href: https://artifacts.apis.io/copper-co/terms/copper-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/copper-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/copper-co/privacy/copper-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/copper-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/copper-co/eligibility/copper-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/copper-co-eligibility.yml
created: '2026-08-04'
description: Copper is an institutional digital asset infrastructure provider headquartered in Zug, Switzerland, offering custody, prime services and collateral management to hedge funds, trading firms, exchanges, ETP providers, foundations and miners. Its Copper Platform API is a REST API over portfolios (called "accounts" in the UI), wallets, orders, transfers, withdrawals, staking, agency and bilateral lending, and ClearLoop — Copper's off-exchange settlement and collateral network that lets clients trade on connected exchanges while assets remain in custody. The API authenticates with an API key plus a per-request HMAC-SHA256 signature, publishes OpenAPI 3.1 specifications and a Postman collection, and offers a webhook system for real-time order, deposit, withdrawal, ClearLoop and address-book events.
image: https://cdn.sanity.io/images/ih0ldmk7/production/7362d67a23ba5de367175e92536225788ede190c-2400x1181.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at developer.copper.co over HTTP; 3 tools listed.
  name: Copper.co MCP Server
  slug: copper-developer-portal
modified: '2026-08-04'
name: Copper.co
nav: Providers
network: true
overview: 'Copper.co publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounts API, Address Book API, Blockchain API, and 15 more. Tagged areas include Company, Digital Asset Custody, Cryptocurrency, Financial Services, and Institutional Finance.


  The Copper.co catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Copper.co''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, pricing, and 30 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 4
  name: Copper.co Rate Limits
  slug: copper-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Copper.co API Rules
  rule_count: 46
  severity_counts:
    error: 29
    hint: 0
    info: 3
    warn: 14
  slug: copper-co-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 20.6
      score: 23.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.06
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 54.9
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/copper-co/copper-co-2026-08-07T163810.png
security:
- kind: authentication
  name: Copper.co Authentication
  slug: copper-co-authentication
  summary_line: apiKey/httpSignature · 2 schemes
- kind: domain-security
  name: Copper.co Domain Security
  slug: copper-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Copper.co Vulnerability Disclosure
  slug: copper-co-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Copper.co Trust Center
  slug: copper-co-trust-center
  summary_line: SOC 2, ISO 27001, NIST Cybersecurity Framework
skill_count: 1
skills:
- name: Copperco
  slug: copper-co-copperco
  url: https://artifacts.apis.io/copper-co/skills/copper-co-copperco.md
slug: copper-co
tags:
- Company
- Digital Asset Custody
- Cryptocurrency
- Financial Services
- Institutional Finance
- Prime Brokerage
- Collateral Management
- Lending
- Settlement
- Staking
- Blockchain
- Treasury Management
- A2A
website: https://copper.co/
---
