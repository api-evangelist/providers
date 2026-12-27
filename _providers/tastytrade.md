---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: tastytrade Agentic Access
  operation_count: 96
  slug: tastytrade-agentic-access
  summary_line: 96 operations · 20 acting
api_count: 16
apis:
- description: Real-time market data streaming via DXLink, a WebSocket-based protocol backed by dxFeed. Clients fetch a quote token from the tastytrade REST API and use it to authenticate with the DXLink WebSocket e
  name: tastytrade DXLink Market Data Streaming API
  slug: tastytrade-dxlink-market-data-streaming-api
- description: WebSocket-based account streaming that delivers real-time notifications for order fills, position changes, account balance updates, and margin requirement changes. Clients authenticate using a tastytr
  name: tastytrade Account Streamer API
  slug: tastytrade-account-streamer-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Operations about accounts
  name: tastytrade Accounts API
  slug: tastytrade-accounts-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Operations about api-quote-tokens
  name: tastytrade API Quote Tokens API
  slug: tastytrade-api-quote-tokens-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: The Available Dates API from tastytrade — 1 operation(s) for available dates.
  name: tastytrade Available Dates API
  slug: tastytrade-available-dates-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: The Backtests API from tastytrade — 4 operation(s) for backtests.
  name: tastytrade Backtests API
  slug: tastytrade-backtests-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Operations about balance-snapshots
  name: tastytrade Balance Snapshots API
  slug: tastytrade-balance-snapshots-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Allows an API client to retreive information about complex orders on a per account basis.
  name: tastytrade Complex Orders API
  slug: tastytrade-complex-orders-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Operations about customers
  name: tastytrade Customers API
  slug: tastytrade-customers-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Operations about futures-option-chains
  name: tastytrade Futures Option Chains API
  slug: tastytrade-futures-option-chains-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Operations about instruments
  name: tastytrade Instruments API
  slug: tastytrade-instruments-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: allows a client to fetch margin-requirements for positions and orders
  name: tastytrade Margin Requirements API
  slug: tastytrade-margin-requirements-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  conformant_ops: 1
  description: Operations about margin-requirements-public-configurations
  name: tastytrade Margin Requirements Public Configuration API
  slug: tastytrade-margin-requirements-public-configuration-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: The market-data-controller API from tastytrade — 1 operation(s) for market-data-controller.
  name: tastytrade Market Data Controller API
  slug: tastytrade-market-data-controller-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: The Market Metrics API from tastytrade — 3 operation(s) for market metrics.
  name: tastytrade Market Metrics API
  slug: tastytrade-market-metrics-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  conformant_ops: 3
  description: Operations about market-times
  name: tastytrade Market Time API
  slug: tastytrade-market-time-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: The net-liq-controller API from tastytrade — 1 operation(s) for net-liq-controller.
  name: tastytrade Net Liq Controller API
  slug: tastytrade-net-liq-controller-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Operations about option-chains
  name: tastytrade Option Chains API
  slug: tastytrade-option-chains-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Allows an API client to view, filter, create, cancel and replace orders.
  name: tastytrade Orders API
  slug: tastytrade-orders-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Allows an API client to fetch pairs watchlists.
  name: tastytrade Pairs Watchlists API
  slug: tastytrade-pairs-watchlists-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Operations about positions
  name: tastytrade Positions API
  slug: tastytrade-positions-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Allows an API client to fetch tastyworks watchlists.
  name: tastytrade Public Watchlists API
  slug: tastytrade-public-watchlists-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Operations about quote-alerts
  name: tastytrade Quote Alerts API
  slug: tastytrade-quote-alerts-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: The Simulate Trade API from tastytrade — 1 operation(s) for simulate trade.
  name: tastytrade Simulate Trade API
  slug: tastytrade-simulate-trade-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Operations about spans
  name: tastytrade Span API
  slug: tastytrade-span-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: The Symbols API from tastytrade — 1 operation(s) for symbols.
  name: tastytrade Symbols API
  slug: tastytrade-symbols-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Allows an API client to request information about the basic trade status of an account. \ This includes information about the strategies an account can trade.
  name: tastytrade Trading Status API
  slug: tastytrade-trading-status-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Operations about transactions
  name: tastytrade Transactions API
  slug: tastytrade-transactions-api
- baseURL: https://api.tastyworks.com
  baseurl_source: declared
  description: Allows an API client to fetch a user's watchlists.
  name: tastytrade User Watchlists API
  slug: tastytrade-user-watchlists-api
artifact_total: 168
collections:
- collection_type: open
  name: Account Status accounts API
  slug: open-tastytrade-accounts-api
- collection_type: open
  name: Account Status accounts api-quote-tokens API
  slug: open-tastytrade-api-quote-tokens-api
- collection_type: open
  name: Account Status accounts Available Dates API
  slug: open-tastytrade-available-dates-api
- collection_type: open
  name: Account Status accounts Backtests API
  slug: open-tastytrade-backtests-api
- collection_type: open
  name: Account Status accounts balance-snapshots API
  slug: open-tastytrade-balance-snapshots-api
- collection_type: open
  name: Account Status accounts complex-orders API
  slug: open-tastytrade-complex-orders-api
- collection_type: open
  name: Account Status accounts customers API
  slug: open-tastytrade-customers-api
- collection_type: open
  name: Account Status accounts futures-option-chains API
  slug: open-tastytrade-futures-option-chains-api
- collection_type: open
  name: Account Status accounts instruments API
  slug: open-tastytrade-instruments-api
- collection_type: open
  name: Account Status accounts margin-requirements API
  slug: open-tastytrade-margin-requirements-api
- collection_type: open
  name: Account Status accounts margin-requirements-public-configuration API
  slug: open-tastytrade-margin-requirements-public-configuration-api
- collection_type: open
  name: Account Status accounts market-data-controller API
  slug: open-tastytrade-market-data-controller-api
- collection_type: open
  name: Account Status accounts Market Metrics API
  slug: open-tastytrade-market-metrics-api
- collection_type: open
  name: Account Status accounts market-time API
  slug: open-tastytrade-market-time-api
- collection_type: open
  name: Account Status accounts net-liq-controller API
  slug: open-tastytrade-net-liq-controller-api
- collection_type: open
  name: Account Status accounts option-chains API
  slug: open-tastytrade-option-chains-api
- collection_type: open
  name: Account Status accounts orders API
  slug: open-tastytrade-orders-api
- collection_type: open
  name: Account Status accounts pairs-watchlists API
  slug: open-tastytrade-pairs-watchlists-api
- collection_type: open
  name: Account Status accounts positions API
  slug: open-tastytrade-positions-api
- collection_type: open
  name: Account Status accounts public-watchlists API
  slug: open-tastytrade-public-watchlists-api
- collection_type: open
  name: Account Status accounts quote-alerts API
  slug: open-tastytrade-quote-alerts-api
- collection_type: open
  name: Account Status accounts Simulate Trade API
  slug: open-tastytrade-simulate-trade-api
- collection_type: open
  name: Account Status accounts span API
  slug: open-tastytrade-span-api
- collection_type: open
  name: Account Status accounts Symbols API
  slug: open-tastytrade-symbols-api
- collection_type: open
  name: Account Status accounts trading-status API
  slug: open-tastytrade-trading-status-api
- collection_type: open
  name: Account Status accounts transactions API
  slug: open-tastytrade-transactions-api
- collection_type: open
  name: Account Status accounts user-watchlists API
  slug: open-tastytrade-user-watchlists-api
common:
- group: other
  href: https://artifacts.apis.io/tastytrade/capabilities/tastytrade-capability-edges.yml
  title: tastytrade Business Capability Map
  type: CapabilityMap
  url: capabilities/tastytrade-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://tastytrade.com/newsroom/
- group: agent
  href: https://artifacts.apis.io/tastytrade/agentic-access/tastytrade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tastytrade-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tastytrade/security/tastytrade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tastytrade-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.tastytrade.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tastytrade.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.tastytrade.com/oauth/
- group: start
  title: ''
  type: Sandbox
  url: https://developer.tastytrade.com/sandbox/
- group: operate
  title: ''
  type: FAQ
  url: https://developer.tastytrade.com/faq/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.tastytrade.com/release-notes/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tastytrade/
- group: build
  title: ''
  type: JavaScriptSDK
  url: https://github.com/tastytrade/tastytrade-api-js
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/tastytradeapi/tastytrade-api/documentation/p5jnvzh/tastytrade-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://assets.tastyworks.com/production/documents/USA/open_api_terms_and_conditions.pdf
- group: operate
  title: ''
  type: ContactEmail
  url: mailto:api.support@tastytrade.com
- group: company
  title: ''
  type: Website
  url: https://tastytrade.com/
- group: commercial
  href: https://artifacts.apis.io/tastytrade/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/tastytrade/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tastytrade/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: commercial
  href: https://artifacts.apis.io/tastytrade/terms/tastytrade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tastytrade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tastytrade/eligibility/tastytrade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tastytrade-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tastytrade/ai-preferences/tastytrade-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tastytrade-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tastytrade/data-license/tastytrade-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tastytrade-data-license.yml
created: '2026-06-13'
description: tastytrade is an options-focused brokerage offering a public Open API that provides full read and write access to real-time account data, positions, balances, transaction history, market data, option chains, and order execution across equities, options, futures, and crypto. The API uses REST over HTTPS with JSON payloads for synchronous operations and WebSocket connections (DXLink for market data, dedicated account streamer for real-time account updates). OAuth 2.0 and session-token authentication are both supported, with a safe sandbox environment for development and testing.
examples:
- key_count: 6
  name: Account Status Getaccountsaccountnumbertradingstatus
  slug: account-status-getAccountsAccountNumberTradingStatus
- key_count: 6
  name: Accounts And Customers Getapiquotetokens
  slug: accounts-and-customers-getApiQuoteTokens
- key_count: 6
  name: Accounts And Customers Getcustomerscustomerid
  slug: accounts-and-customers-getCustomersCustomerId
- key_count: 6
  name: Accounts And Customers Getcustomerscustomeridaccounts
  slug: accounts-and-customers-getCustomersCustomerIdAccounts
- key_count: 6
  name: Backtesting Getbacktests
  slug: backtesting-GetBacktests
- key_count: 6
  name: Backtesting Getbacktestslogs
  slug: backtesting-GetBacktestsLogs
- key_count: 6
  name: Backtesting Getusersbacktests
  slug: backtesting-GetUsersBacktests
- key_count: 6
  name: Balances And Positions Getaccountsaccountnumberbalancesnapshots
  slug: balances-and-positions-getAccountsAccountNumberBalanceSnapshots
- key_count: 6
  name: Balances And Positions Getaccountsaccountnumberbalances
  slug: balances-and-positions-getAccountsAccountNumberBalances
- key_count: 6
  name: Balances And Positions Getaccountsaccountnumberbalancescurrency
  slug: balances-and-positions-getAccountsAccountNumberBalancesCurrency
- key_count: 6
  name: Instruments Getfuturesoptionchainssymbol
  slug: instruments-getFuturesOptionChainsSymbol
- key_count: 6
  name: Instruments Getfuturesoptionchainssymbolnested
  slug: instruments-getFuturesOptionChainsSymbolNested
- key_count: 6
  name: Instruments Getinstrumentscryptocurrencies
  slug: instruments-getInstrumentsCryptocurrencies
- key_count: 6
  name: Margin Requirements Createmarginaccountsaccountnumberdryrun
  slug: margin-requirements-createMarginAccountsAccountNumberDryRun
- key_count: 6
  name: Margin Requirements Getmarginaccountsaccountnumberrequirements
  slug: margin-requirements-getMarginAccountsAccountNumberRequirements
- key_count: 6
  name: Market Data Getmarketdatabytype
  slug: market-data-getMarketDataByType
- key_count: 6
  name: Market Metrics Getmarketmetricsdividendssymbol
  slug: market-metrics-getMarketMetricsDividendsSymbol
- key_count: 6
  name: Market Metrics Getmarketmetricsearningssymbol
  slug: market-metrics-getMarketMetricsEarningsSymbol
- key_count: 6
  name: Market Metrics Getmarketmetricsindex
  slug: market-metrics-getMarketMetricsIndex
- key_count: 6
  name: Market Sessions Getmarkettimeequitiessessionscurrent
  slug: market-sessions-getMarketTimeEquitiesSessionsCurrent
- key_count: 6
  name: Market Sessions Getmarkettimesessions
  slug: market-sessions-getMarketTimeSessions
- key_count: 6
  name: Market Sessions Getmarkettimesessionscurrent
  slug: market-sessions-getMarketTimeSessionsCurrent
- key_count: 6
  name: Net Liquidating Value History Getnetliqhistory
  slug: net-liquidating-value-history-getNetLiqHistory
- key_count: 6
  name: Orders Getaccountsaccountnumbercomplexorders
  slug: orders-getAccountsAccountNumberComplexOrders
- key_count: 6
  name: Orders Getaccountsaccountnumbercomplexorderslive
  slug: orders-getAccountsAccountNumberComplexOrdersLive
- key_count: 6
  name: Orders Postaccountsaccountnumbercomplexordersdryrun
  slug: orders-postAccountsAccountNumberComplexOrdersDryRun
- key_count: 6
  name: Quote Alerts Deletequotealertsalertexternalid
  slug: quote-alerts-deleteQuoteAlertsAlertExternalId
- key_count: 6
  name: Quote Alerts Getquotealerts
  slug: quote-alerts-getQuoteAlerts
- key_count: 6
  name: Risk Parameters Getaccountsaccountnumbermarginrequirementsunderlyingsymbolef
  slug: risk-parameters-getAccountsAccountNumberMarginRequirementsUnderlyingSymbolEf
- key_count: 6
  name: Risk Parameters Getaccountsaccountnumberpositionlimit
  slug: risk-parameters-getAccountsAccountNumberPositionLimit
- key_count: 6
  name: Risk Parameters Getmarginrequirementspublicconfiguration
  slug: risk-parameters-getMarginRequirementsPublicConfiguration
- key_count: 6
  name: Symbol Search Searchsymbols
  slug: symbol-search-searchSymbols
- key_count: 6
  name: Transactions Getaccountsaccountnumbertransactions
  slug: transactions-getAccountsAccountNumberTransactions
- key_count: 6
  name: Transactions Getaccountsaccountnumbertransactionsid
  slug: transactions-getAccountsAccountNumberTransactionsId
- key_count: 6
  name: Transactions Getaccountsaccountnumbertransactionstotalfees
  slug: transactions-getAccountsAccountNumberTransactionsTotalFees
- key_count: 6
  name: Watchlists Getpublicwatchlists
  slug: watchlists-getPublicWatchlists
- key_count: 6
  name: Watchlists Getpublicwatchlistswatchlistname
  slug: watchlists-getPublicWatchlistsWatchlistName
- key_count: 6
  name: Watchlists Getwatchlists
  slug: watchlists-getWatchlists
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tastytrade.png
json_schemas:
- name: TradingStatus
  property_count: 43
  slug: account-status-TradingStatus
- name: Account
  property_count: 27
  slug: accounts-and-customers-Account
- name: AccountAuthorityDecorator
  property_count: 2
  slug: accounts-and-customers-AccountAuthorityDecorator
- name: Customer
  property_count: 55
  slug: accounts-and-customers-Customer
- name: QuoteStreamerTokenAuthResult
  property_count: 6
  slug: accounts-and-customers-QuoteStreamerTokenAuthResult
- name: AvailableSymbolDates
  property_count: 3
  slug: backtesting-AvailableSymbolDates
- name: BacktestGet
  property_count: 14
  slug: backtesting-BacktestGet
- name: BacktestPost
  property_count: 6
  slug: backtesting-BacktestPost
- name: EntryConditions
  property_count: 6
  slug: backtesting-EntryConditions
- name: ExitConditions
  property_count: 5
  slug: backtesting-ExitConditions
- name: Leg
  property_count: 11
  slug: backtesting-Leg
- name: Snapshot
  property_count: 3
  slug: backtesting-Snapshot
- name: Trial
  property_count: 3
  slug: backtesting-Trial
- name: AccountBalance
  property_count: 71
  slug: balances-and-positions-AccountBalance
- name: AccountBalanceSnapshot
  property_count: 58
  slug: balances-and-positions-AccountBalanceSnapshot
- name: CurrentPosition
  property_count: 33
  slug: balances-and-positions-CurrentPosition
- name: CompactOptionChainSerializer
  property_count: 9
  slug: instruments-CompactOptionChainSerializer
- name: Cryptocurrency
  property_count: 9
  slug: instruments-Cryptocurrency
- name: Equity
  property_count: 26
  slug: instruments-Equity
- name: EquityOption
  property_count: 22
  slug: instruments-EquityOption
- name: Future
  property_count: 33
  slug: instruments-Future
- name: FutureOption
  property_count: 31
  slug: instruments-FutureOption
- name: FutureOptionProduct
  property_count: 13
  slug: instruments-FutureOptionProduct
- name: FutureProduct
  property_count: 26
  slug: instruments-FutureProduct
- name: FuturesNestedOptionChainSerializer
  property_count: 2
  slug: instruments-FuturesNestedOptionChainSerializer
- name: NestedOptionChainSerializer
  property_count: 7
  slug: instruments-NestedOptionChainSerializer
- name: QuantityDecimalPrecision
  property_count: 4
  slug: instruments-QuantityDecimalPrecision
- name: SearchableInstrumentDeserializer
  property_count: 10
  slug: instruments-SearchableInstrumentDeserializer
- name: Warrant
  property_count: 7
  slug: instruments-Warrant
- name: Instrument
  property_count: 6
  slug: market-data-Instrument
- name: InstrumentKey
  property_count: 2
  slug: market-data-InstrumentKey
- name: MarketData
  property_count: 40
  slug: market-data-MarketData
- name: DividendInfo
  property_count: 2
  slug: market-metrics-DividendInfo
- name: EarningsInfo
  property_count: 2
  slug: market-metrics-EarningsInfo
- name: MarketMetricInfo
  property_count: 9
  slug: market-metrics-MarketMetricInfo
- name: CurrentSession
  property_count: 8
  slug: market-sessions-CurrentSession
- name: CurrentSessionDeserializer
  property_count: 8
  slug: market-sessions-CurrentSessionDeserializer
- name: MarketCalendarDeserializer
  property_count: 2
  slug: market-sessions-MarketCalendarDeserializer
- name: NextSession
  property_count: 6
  slug: market-sessions-NextSession
- name: PreviousSession
  property_count: 6
  slug: market-sessions-PreviousSession
- name: SimpleSessionDeserializer
  property_count: 5
  slug: market-sessions-SimpleSessionDeserializer
- name: NetLiqOhlc
  property_count: 13
  slug: net-liquidating-value-history-NetLiqOhlc
- name: ComplexOrder
  property_count: 10
  slug: orders-ComplexOrder
- name: Order
  property_count: 41
  slug: orders-Order
- name: PlacedOrderResponse
  property_count: 8
  slug: orders-PlacedOrderResponse
- name: patchAccountsAccountNumberComplexOrdersId
  property_count: 2
  slug: orders-patchAccountsAccountNumberComplexOrdersId
- name: patchAccountsAccountNumberOrdersId
  property_count: 14
  slug: orders-patchAccountsAccountNumberOrdersId
- name: postAccountsAccountNumberComplexOrders
  property_count: 7
  slug: orders-postAccountsAccountNumberComplexOrders
- name: postAccountsAccountNumberComplexOrdersDryRun
  property_count: 7
  slug: orders-postAccountsAccountNumberComplexOrdersDryRun
- name: postAccountsAccountNumberComplexOrdersIdDryRun
  property_count: 2
  slug: orders-postAccountsAccountNumberComplexOrdersIdDryRun
- name: postAccountsAccountNumberOrders
  property_count: 16
  slug: orders-postAccountsAccountNumberOrders
- name: postAccountsAccountNumberOrdersDryRun
  property_count: 16
  slug: orders-postAccountsAccountNumberOrdersDryRun
- name: postAccountsAccountNumberOrdersIdDryRun
  property_count: 14
  slug: orders-postAccountsAccountNumberOrdersIdDryRun
- name: putAccountsAccountNumberOrdersId
  property_count: 14
  slug: orders-putAccountsAccountNumberOrdersId
- name: QuoteAlertDeserializer
  property_count: 16
  slug: quote-alerts-QuoteAlertDeserializer
- name: postQuoteAlerts
  property_count: 8
  slug: quote-alerts-postQuoteAlerts
- name: MarginRequirement
  property_count: 10
  slug: risk-parameters-MarginRequirement
- name: MarginRequirementsGlobalConfiguration
  property_count: 1
  slug: risk-parameters-MarginRequirementsGlobalConfiguration
- name: PositionLimit
  property_count: 11
  slug: risk-parameters-PositionLimit
- name: Row
  property_count: 4
  slug: risk-parameters-Row
- name: SymbolData
  property_count: 7
  slug: symbol-search-SymbolData
- name: Transaction
  property_count: 49
  slug: transactions-Transaction
- name: PairsWatchlist
  property_count: 3
  slug: watchlists-PairsWatchlist
- name: Watchlist
  property_count: 5
  slug: watchlists-Watchlist
- name: postWatchlists
  property_count: 4
  slug: watchlists-postWatchlists
- name: putWatchlistsWatchlistName
  property_count: 4
  slug: watchlists-putWatchlistsWatchlistName
jsonld:
- class_count: 0
  name: Tastytrade Api Context
  property_count: 0
  slug: tastytrade-api
- class_count: 0
  name: Tastytrade Context
  property_count: 562
  slug: tastytrade-context
layout: provider
modified: '2026-10-06'
name: tastytrade
nav: Providers
network: true
overview: 'tastytrade publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Accounts API, API Quote Tokens API, Available Dates API, and 26 more. Tagged areas include Finance, Brokerage, Trading, Options, and Futures.


  The tastytrade catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  tastytrade''s developer surface includes engineering blog, developer portal, documentation, authentication, sandbox, FAQ, changelog, and 16 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 13
rate_limits:
- limit_count: 4
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: tastytrade — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tastytrade-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.02
      facet: regulatory
      mean: 20.6
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.76
  coverage:
    artifact_dirs: 27
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 23.5
    contract_quality: 54.2
    developer_ergonomics: 55.8
    discoverability: 78.6
    operational_transparency: 26.2
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 11.1
      total: 27
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tastytrade/tastytrade-2026-06-20T194927.png
security:
- kind: domain-security
  name: tastytrade Domain Security
  slug: tastytrade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tastytrade
tags:
- Finance
- Brokerage
- Trading
- Options
- Futures
- Stocks
- Cryptocurrency
- Market Data
- WebSocket
- Investing
- Financial Services
website: https://tastytrade.com/
---
