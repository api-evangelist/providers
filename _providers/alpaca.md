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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.8
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 88
  human_in_the_loop: 0
  name: Alpaca Agentic Access
  operation_count: 297
  slug: alpaca-agentic-access
  summary_line: 297 operations · 88 acting
api_count: 9
apis:
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Accounts API from Alpaca — 14 operation(s) for accounts.
  name: Alpaca Accounts API
  phrasing_intents:
  - id: getAllAccounts
    intent: List my brokerage accounts
    question: Which brokerage accounts do I hold?
  - id: createAccount
    intent: Open a new brokerage account
    question: How do I open a new account for a new customer?
  - id: getAccount
    intent: Get a brokerage account
    question: What are the details of one of my accounts?
  - id: patchAccount
    intent: Update a brokerage account
    question: Can I change the contact details on an existing account?
  - id: deleteAccount
    intent: Request to close an account
    question: How do I close an account I no longer need?
  - id: post-v1-accounts-account_id-actions-close
    intent: Close an account by posting the close action
    question: What's the POST endpoint for closing an account?
  - id: getRecipientBanks
    intent: List bank relationships on an account
    question: Which bank accounts are linked to my brokerage account?
  - id: createRecipientBank
    intent: Add a bank to an account
    question: How do I add a bank account so I can withdraw money?
  phrasing_ops: 16
  slug: alpaca-accounts-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Assets API from Alpaca — 2 operation(s) for assets.
  name: Alpaca Assets API
  phrasing_intents:
  - id: getGlobalAssets
    intent: List global assets across exchanges
    question: Which stocks and ETFs are available globally, including international exchanges?
  - id: getGlobalAssetBySymbolOrId
    intent: Look up a global asset by symbol or ID
    question: How do I look up a stock or ETF by its symbol using the global assets endpoint?
  - id: getAssets
    intent: List US equities and crypto assets
    question: What US stocks and crypto assets are available to trade?
  - id: getAssetBySymbolOrId
    intent: Look up a US equity or crypto asset
    question: How do I fetch a single US stock or crypto asset by symbol?
  - id: get-asset-entry-requirements
    intent: Get entry requirements for assets
    question: What are the entry requirements for a set of stocks or crypto assets?
  - id: UsCorporates
    intent: List US corporate bonds
    question: Which US corporate bonds are available for trading?
  - id: UsTreasuries
    intent: List US Treasury bonds
    question: Which US Treasury bonds are available?
  - id: get-options-contracts
    intent: List options contracts (v1)
    question: What options contracts are available on the v1 options contracts endpoint?
  phrasing_ops: 13
  slug: alpaca-assets-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Calendar API from Alpaca — 2 operation(s) for calendar.
  name: Alpaca Calendar API
  phrasing_intents:
  - id: Calendar
    intent: Get the trading calendar for a market
    question: When does the US equity market close on a given day?
  - id: Clock
    intent: Check the current market clock
    question: Is the US market open right now?
  - id: LegacyCalendar
    intent: Get the US market calendar (legacy v1)
    question: What were the market holidays and trading hours in the US from 1970 to 2029?
  - id: LegacyClock
    intent: Get the legacy US market clock status
    question: What is the current market timestamp and when is the next open?
  - id: getV2Calendar
    intent: Get the US market calendar
    question: When are all US market days from 1970 to 2029?
  - id: getV3CalendarByMarket
    intent: Get a market's calendar
    question: What are the market holidays and trading days for a specific exchange?
  phrasing_ops: 6
  slug: alpaca-calendar-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Clock API from Alpaca — 2 operation(s) for clock.
  name: Alpaca Clock API
  phrasing_intents:
  - id: LegacyClock
    intent: Get the US market clock
    question: Is the US stock market open right now?
  - id: Clock
    intent: Get the clock for multiple markets
    question: What phase is the US market in right now?
  phrasing_ops: 2
  slug: alpaca-clock-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Corporate Actions API from Alpaca — 1 operation(s) for corporate actions.
  name: Alpaca Corporate Actions API
  phrasing_intents:
  - id: getCorporateAnnouncements
    intent: List deprecated corporate action announcements
    question: Which companies announced a spin-off or merger in the last quarter?
  - id: get-GET-v1-corporate_actions-announcements-id
    intent: Get a deprecated corporate action announcement
    question: What are the details of one deprecated announcement?
  - id: SubscribeToCorporateActionsEventsSSE
    intent: Stream corporate action events
    question: How do I get live corporate action updates as they happen?
  - id: CorporateActions
    intent: List corporate actions for stocks
    question: What dividends, splits and mergers happened to a stock this year?
  - id: get-v2-corporate_actions-announcements
    intent: List v2 corporate action announcements
    question: Which companies announced a stock split in the last 90 days?
  - id: get-v2-corporate_actions-announcements-id
    intent: Get a corporate action announcement (deprecated)
    question: What did a company announce about a stock split, dividend or merger?
  phrasing_ops: 6
  slug: alpaca-corporate-actions-api
- baseURL: https://data.alpaca.markets
  baseurl_source: declared
  description: The Crypto Pricing Data API API from Alpaca — 17 operation(s) for crypto pricing data api.
  name: Alpaca Crypto Pricing Data API
  phrasing_intents:
  - id: getTradesForMultipleCryptoSymbols
    intent: Get historical crypto trade data for several symbols
    question: Can I pull historical trade data for BTCUSD and ETHUSD in one request?
  - id: getLatestTradesForMultipleCryptoSymbols
    intent: Get the latest trade for several crypto symbols
    question: What was the most recent trade price for BTCUSD and ETHUSD?
  - id: getTradesForCryptoSymbol
    intent: Get historical crypto trade data
    question: Can I pull the full trade history for a crypto pair on a given day?
  - id: getLatestTradesForCryptoSymbol
    intent: Get the latest trade for a crypto symbol on an exchange
    question: What was the last trade price for a single crypto symbol on a specific exchange?
  - id: getBarsForMultipleCryptoSymbols
    intent: Get crypto bars for several symbols
    question: Can I get 1-hour bars for BTCUSD and ETHUSD in one request?
  - id: getLatestBarsForMultipleCryptoSymbols
    intent: Get latest crypto candlestick bars for several symbols
    question: What is the latest candlestick data for BTC and ETH on one exchange?
  - id: getBarsForCryptoSymbol
    intent: Get crypto bars for one symbol
    question: Can I get daily bars for BTCUSD?
  - id: getLatestBarsForCryptoSymbol
    intent: Get the latest crypto candlestick bar
    question: What was the most recent 1-minute bar for a crypto pair?
  phrasing_ops: 17
  slug: alpaca-crypto-pricing-data-api-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Documents API from Alpaca — 3 operation(s) for documents.
  name: Alpaca Documents API
  phrasing_intents:
  - id: getDocsForAccount
    intent: List account-generated documents
    question: What tax statements and trade confirmations has Alpaca generated for my account?
  - id: downloadDocFromAccount
    intent: Download an account-generated document
    question: How do I download a tax statement or trade confirmation from my account?
  - id: uploadDocToAccount
    intent: Upload owner documents to an account
    question: How do I upload a W-9 or other owner document to my account?
  - id: get-v1-accounts-account_id-documents-w8ben-document_id-download
    intent: Download a W-8 BEN form
    question: How do I download the W-8 BEN form I submitted for my account?
  - id: downloadDocumentById
    intent: Download any document by ID
    question: Can I download a document file directly by its ID?
  phrasing_ops: 5
  slug: alpaca-documents-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Events API from Alpaca — 4 operation(s) for events.
  name: Alpaca Events API
  phrasing_intents:
  - id: subscribeToAccountStatusSSE
    intent: Stream account status changes
    question: How do I get real-time alerts when an account is blocked or KYC results change?
  - id: subscribeToActivitiesSSE
    intent: Stream account activity events
    question: Can I get every trade, deposit and withdrawal as it happens?
  - id: subscribeToAdminActionSSE
    intent: Stream admin actions on accounts
    question: How do I get notified when an admin freezes an account?
  - id: subscribeToFundingStatusSSE
    intent: Stream funding status updates
    question: How do I know when a deposit or withdrawal is processed?
  - id: subscribeToJournalStatusV2SSE
    intent: Stream journal status updates
    question: How do I get notified when a journal entry is processed?
  - id: subscribeToSystemEventV2SSE
    intent: Stream system events
    question: How do I get notified of system-level events like maintenance?
  - id: subscribeToTradeV2SSE
    intent: Stream trade events
    question: How do I get real-time updates on filled trades and limit orders?
  - id: subscribeToJournalStatusSSE
    intent: Stream journal status updates (legacy)
    question: Is the legacy v1 journal status stream still available for existing partners?
  phrasing_ops: 13
  slug: alpaca-events-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Funding API from Alpaca — 7 operation(s) for funding.
  name: Alpaca Funding API
  phrasing_intents:
  - id: getRecipientBanks
    intent: List bank relationships on an account
    question: Which banks are set up as recipient banks on my account?
  - id: createRecipientBank
    intent: Add a bank as a recipient bank
    question: How do I add a bank account as a recipient bank for my account?
  - id: deleteRecipientBank
    intent: Remove a bank relationship from an account
    question: How do I remove a bank relationship from my account?
  - id: getTransfersForAccount
    intent: List transfers on an account
    question: What transfers have happened on my account recently?
  - id: createTransferForAccount
    intent: Request an outgoing wire transfer
    question: How do I withdraw money from my account with a wire transfer?
  - id: deleteTransfer
    intent: Close a transfer
    question: How do I cancel a wire transfer I requested?
  - id: createIncomingWire
    intent: Simulate an incoming wire
    question: How do I fund an account with a simulated incoming wire in sandbox?
  - id: getAccountACHRelationships
    intent: List ACH relationships on an account
    question: Which ACH relationships does my account have?
  phrasing_ops: 17
  slug: alpaca-funding-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Journals API from Alpaca — 4 operation(s) for journals.
  name: Alpaca Journals API
  phrasing_intents:
  - id: getAllJournals
    intent: List cash movement journals
    question: Which cash movement journals have been posted to my account?
  - id: createJournal
    intent: Move cash between accounts with a journal
    question: How do I move cash from one account to another?
  - id: get-v1-journals-journal_id
    intent: Get a single journal
    question: What are the details of one journal I submitted?
  - id: deleteJournalById
    intent: Cancel a pending journal
    question: Can I cancel a journal that hasn't been executed yet?
  - id: createBatchJournal
    intent: Move funds into several accounts at once
    question: Can I post dozens of transfers to different accounts in one journal request?
  - id: post-v1-journals-reverse_batch
    intent: Reverse a batch of journals
    question: How do I reverse a batch of journals that moved money to my account?
  phrasing_ops: 6
  slug: alpaca-journals-api
- baseURL: https://data.alpaca.markets
  baseurl_source: declared
  description: The Logo API from Alpaca — 1 operation(s) for logo.
  name: Alpaca Logo API
  phrasing_intents:
  - id: getLogoForSymbol
    intent: Get a company or crypto logo
    question: Can I get the logo for a stock or crypto symbol?
  phrasing_ops: 1
  slug: alpaca-logo-api
- baseURL: https://data.alpaca.markets
  baseurl_source: declared
  description: The News API from Alpaca — 1 operation(s) for news.
  name: Alpaca News API
  phrasing_intents:
  - id: News
    intent: Get news articles about stocks and crypto
    question: What are the latest news articles about a stock or crypto?
  phrasing_ops: 1
  slug: alpaca-news-api
- baseURL: https://data.alpaca.markets
  baseurl_source: declared
  description: The Screener API from Alpaca — 1 operation(s) for screener.
  name: Alpaca Screener API
  phrasing_intents:
  - id: Movers
    intent: Get the top gainers and losers
    question: Which stocks are up or down the most right now?
  - id: MostActives
    intent: Get the most active stocks by volume
    question: What stocks are trading most by volume right now?
  phrasing_ops: 2
  slug: alpaca-screener-api
- baseURL: https://data.alpaca.markets
  baseurl_source: declared
  description: The Stock Pricing Data API API from Alpaca — 16 operation(s) for stock pricing data api.
  name: Alpaca Stock Pricing Data API
  phrasing_intents:
  - id: getConditions
    intent: List trade or quote conditions for a tape
    question: What condition codes apply to trades on a particular tape?
  phrasing_ops: 1
  slug: alpaca-stock-pricing-data-api-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Watchlist API from Alpaca — 2 operation(s) for watchlist.
  name: Alpaca Watchlist API
  phrasing_intents:
  - id: getAllWatchlistsForAccount
    intent: List watchlists in an account
    question: Which watchlists do I have in my brokerage account?
  - id: createWatchlistForAccount
    intent: Create a watchlist
    question: How do I create a new watchlist of stocks to follow?
  - id: deleteWatchlistFromAccountById
    intent: Delete a watchlist
    question: How do I permanently delete a watchlist?
  - id: getWatchlistForAccountById
    intent: Get a watchlist by ID
    question: What symbols are in a particular watchlist?
  - id: post-v1-trading-accounts-account_id-watchlists-watchlist_id
    intent: Add a stock to a watchlist
    question: How do I add one stock to an existing watchlist?
  - id: replaceWatchlistForAccountById
    intent: Replace a watchlist's symbols
    question: How do I overwrite every stock in a watchlist?
  - id: delete-DELETE-v1-trading-accounts-account_id-watchlists-watchlist_id-symbol
    intent: Remove a stock from a watchlist
    question: How do I take one stock out of a watchlist?
  - id: getV1AccountsByAccountIdWatchlistsByWatchlistId
    intent: Get a watchlist by ID (legacy path)
    question: Is there an older path to fetch a watchlist by ID?
  phrasing_ops: 10
  slug: alpaca-watchlist-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The OAuth API from Alpaca — 3 operation(s) for oauth.
  name: Alpaca O Auth API
  phrasing_intents:
  - id: authorizeOAuthToken
    intent: Start an OAuth authorization flow
    question: How do I get an OAuth code for a brokerage account?
  - id: getOAuthClient
    intent: Get an OAuth client's details
    question: What redirect URI and scopes does an OAuth client expect?
  - id: issueOAuthToken
    intent: Exchange an OAuth code for a token
    question: How do I turn an OAuth code into an access token?
  phrasing_ops: 3
  slug: alpaca-oauth-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: Endpoints for initiating and tracking ACATS transfers. Use the ACATS endpoints to create transfers and query their current state, and the [Admin Action Events Stream](#operation/subscribeToAdminAction
  name: Alpaca ACATS API
  phrasing_intents:
  - id: listACATSTransfers
    intent: List all incoming and outgoing ACATS transfers
    question: Which brokerage transfers have been incoming or outgoing across all accounts?
  - id: listACATSTransfersByAccount
    intent: List ACATS transfers for an account
    question: What ACATS transfers have moved in or out of an account?
  - id: requestACATSTransfer
    intent: Initiate an incoming ACATS transfer
    question: How do I move securities or cash into my account from another broker?
  - id: getACATSTransfer
    intent: Get details of one ACATS transfer
    question: What is the current status of a specific ACATS transfer?
  - id: listACATSAssets
    intent: List securities in a partial transfer
    question: Which securities are included in a partial transfer?
  - id: listACATSContraBrokers
    intent: List valid contra brokers for ACATS
    question: Which broker account numbers can I use for an ACATS transfer?
  phrasing_ops: 6
  slug: alpaca-acats-api
- baseURL: https://paper-api.alpaca.markets
  baseurl_source: declared
  description: The Account Activities API from Alpaca — 2 operation(s) for account activities.
  name: Alpaca Account Activities API
  phrasing_intents:
  - id: getAccountActivities
    intent: List account activity
    question: What trades, fees and transfers has my account done?
  - id: getAccountActivitiesByActivityType
    intent: List one type of account activity
    question: What fees has my account been charged?
  phrasing_ops: 2
  slug: alpaca-account-activities-api
- baseURL: https://paper-api.alpaca.markets
  baseurl_source: declared
  description: The Account Configurations API from Alpaca — 1 operation(s) for account configurations.
  name: Alpaca Account Configurations API
  phrasing_intents:
  - id: getAccountConfig
    intent: Get account configuration settings
    question: What is my account's maximum margin multiplier?
  - id: patchAccountConfig
    intent: Change account configuration settings
    question: How do I turn off overnight trading for my account?
  phrasing_ops: 2
  slug: alpaca-account-configurations-api
- baseURL: https://broker-api.eu.alpaca.markets
  baseurl_source: declared
  description: The Agreements API from Alpaca — 1 operation(s) for agreements.
  name: Alpaca Agreements API
  phrasing_intents:
  - id: createAgreement
    intent: Record a signed agreement for a party
    question: How do I record a party-level agreement after the party was created?
  phrasing_ops: 1
  slug: alpaca-agreements-api
- baseURL: https://ext-api.giftcity.in.alpaca.markets
  baseurl_source: declared
  description: The Blocked Symbols API from Alpaca — 1 operation(s) for blocked symbols.
  name: Alpaca Blocked Symbols API
  phrasing_intents:
  - id: getBlockedSymbols
    intent: List symbols blocked for buying
    question: Which Indian symbols are blocked from buy orders on my GIFT City account?
  phrasing_ops: 1
  slug: alpaca-blocked-symbols-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Cash Interest API from Alpaca — 2 operation(s) for cash interest.
  name: Alpaca Cash Interest API
  phrasing_intents:
  - id: get-v1-list-apr-tiers
    intent: List cash interest APR tiers
    question: What APR tiers can I assign to an account?
  - id: get-v1-get-eod-cash-interest-report
    intent: Get end-of-day cash interest details
    question: How much interest did my account earn each day?
  phrasing_ops: 2
  slug: alpaca-cash-interest-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Country Info API from Alpaca — 1 operation(s) for country info.
  name: Alpaca Country Info API
  phrasing_intents:
  - id: queryCountryInfos
    intent: Get country information for brokerage
    question: Which countries does Alpaca support for brokerage?
  phrasing_ops: 1
  slug: alpaca-country-info-api
- baseURL: https://data.alpaca.markets
  baseurl_source: declared
  description: Endpoints for cryptocurrencies.
  name: Alpaca Crypto API
  phrasing_intents:
  - id: CryptoBars
    intent: Get historical crypto bars
    question: Can I pull 1-hour bars for BTC/USD from the US crypto feed?
  - id: CryptoLatestBars
    intent: Get the latest aggregated crypto candles
    question: What is the most recent minute bar for Bitcoin and Ethereum on the US market?
  - id: CryptoLatestOrderbooks
    intent: Get the latest crypto orderbooks
    question: What are the best bid and ask levels for BTC/USD right now?
  - id: CryptoLatestQuotes
    intent: Get the latest crypto quotes
    question: What is the current best bid and ask for ETH/USD?
  - id: CryptoLatestTrades
    intent: Get the latest crypto trades
    question: What was the most recent trade for BTC/USD?
  - id: CryptoQuotes
    intent: Get historical crypto quotes
    question: Can I pull historical crypto quotes for BTC/USD?
  - id: CryptoSnapshots
    intent: Get crypto snapshots
    question: Can I get the latest trade, quote and daily bar for BTC/USD in one call?
  - id: CryptoTrades
    intent: Get historical crypto trades
    question: Can I pull every trade for BTC/USD over a date range?
  phrasing_ops: 8
  slug: alpaca-crypto-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Crypto Funding API from Alpaca — 16 operation(s) for crypto funding.
  name: Alpaca Crypto Funding API
  phrasing_intents:
  - id: listCryptoFundingWallets
    intent: List crypto funding wallets
    question: Which crypto wallets exist for my account?
  - id: listCryptoFundingTransfers
    intent: List crypto funding transfers
    question: What withdrawals have gone out from my account?
  - id: createCryptoTransferForAccount
    intent: Withdraw crypto to a whitelisted address
    question: How do I send crypto from my account to a wallet?
  - id: getCryptoFundingTransfer
    intent: Get a crypto funding transfer
    question: Has a specific withdrawal gone through?
  - id: listWhitelistedAddress
    intent: List whitelisted withdrawal addresses
    question: Which wallet addresses am I allowed to send crypto to?
  - id: createWhitelistedAddress
    intent: Whitelist a withdrawal address
    question: How do I add a new wallet address to my whitelist?
  - id: deleteWhitelistedAddress
    intent: Remove a whitelisted withdrawal address
    question: How do I stop sending crypto to an address I no longer trust?
  - id: updateWhitelistedAddressTravelRuleInfo
    intent: Set travel rule info for a whitelisted wallet
    question: How do I report a beneficiary exchange when whitelisting an address?
  phrasing_ops: 19
  slug: alpaca-crypto-funding-api
- baseURL: https://data.alpaca.markets
  baseurl_source: declared
  description: Endpoints for fixed income data.
  name: Alpaca Fixed income API
  phrasing_intents:
  - id: FixedIncomeLatestPrices
    intent: Get latest prices for fixed income securities
    question: What is the most recent price for a U.S. Treasury or corporate bond?
  - id: FixedIncomeLatestQuotes
    intent: Get latest fixed income quotes
    question: What are the best bid and ask quotes for a bond right now?
  phrasing_ops: 2
  slug: alpaca-fixed-income-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The FPSL Program API from Alpaca — 3 operation(s) for fpsl program.
  name: Alpaca FPSL Program API
  phrasing_intents:
  - id: get-v1-fpsl-analytics-account-loans
    intent: Get FPSL interest and loan counts for an account
    question: How much FPSL interest has an account earned this month?
  - id: get-v1-list-fpsl-loans
    intent: List FPSL loans made on an account
    question: Which securities did an account borrow under the FPSL program?
  - id: get-v1-list-fpsl-tiers
    intent: List FPSL tiers available to accounts
    question: What FPSL tiers can I assign to an account?
  phrasing_ops: 3
  slug: alpaca-fpsl-program-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Funding Wallets API from Alpaca — 8 operation(s) for funding wallets.
  name: Alpaca Funding Wallets API
  phrasing_intents:
  - id: getFundingWallet
    intent: Get a brokerage funding wallet
    question: What is the funding wallet balance for my brokerage account?
  - id: createFundingWallet
    intent: Create a funding wallet
    question: How do I create a funding wallet for a brokerage account?
  - id: listFundingDetails
    intent: List funding details
    question: What bank details are on file for my funding wallet?
  - id: deleteFundingWalletRecipientBank
    intent: Remove a funding wallet bank account
    question: Can I remove the bank account from my funding wallet?
  - id: getFundingWalletRecipientBank
    intent: Get the funding wallet bank
    question: Which bank account is set up as the funding wallet recipient?
  - id: createFundingWalletRecipientBank
    intent: Add a funding wallet bank account
    question: How do I add a bank account to my funding wallet?
  - id: getFundingWalletTransfers
    intent: List funding wallet deposits and withdrawals
    question: What deposits and withdrawals have moved through my funding wallet?
  - id: getFundingWalletTransferByID
    intent: Get one funding wallet transfer
    question: Can I look up a single funding wallet transfer by ID?
  phrasing_ops: 11
  slug: alpaca-funding-wallets-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Instant Funding API from Alpaca — 7 operation(s) for instant funding.
  name: Alpaca Instant Funding API
  phrasing_intents:
  - id: get-v1-instant-funding-list
    intent: List instant funding transfers
    question: Which instant funding transfers have been requested?
  - id: post-v1-instant-funding
    intent: Request instant funding
    question: How do I get money into an account instantly?
  - id: delete-v1-instant-funding-single
    intent: Cancel an instant funding transfer
    question: Can I cancel an instant funding transfer before it settles?
  - id: get-v1-instant-funding-single
    intent: Get an instant funding transfer
    question: What is the status of a specific instant funding transfer?
  - id: get-v1-instant-funding-correspondent-limits
    intent: Get the instant funding limit
    question: What is the maximum amount the correspondent will fund?
  - id: get-v1-instant-funding-account-limits
    intent: Get instant funding limits per account
    question: What is the instant funding limit for each partner account?
  - id: get-v1-instant-funding-reports
    intent: Get instant funding reconciliation reports
    question: Where can I reconcile instant funding activity daily?
  - id: get-v1-instant-funding-settlements
    intent: List instant funding settlements
    question: Which instant funding settlements have been processed?
  phrasing_ops: 10
  slug: alpaca-instant-funding-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: Endpoints for discovering and tracking IPO (Initial Public Offering) lifecycle data. Use [`GET /v1/ipos`](#operation/listIPOOfferings) and [`GET /v1/ipos/{offering_reference}`](#operation/getIPOOfferi
  name: Alpaca IPO API
  phrasing_intents:
  - id: listIPOOfferings
    intent: List upcoming IPO offerings
    question: Which IPOs are opening for orders this week?
  - id: getIPOOffering
    intent: Get an IPO offering
    question: What are the details of a specific IPO offering?
  phrasing_ops: 2
  slug: alpaca-ipo-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The IRA API from Alpaca — 1 operation(s) for ira.
  name: Alpaca IRA API
  phrasing_intents:
  - id: listIRAExcessContributions
    intent: List overcontributed IRA accounts
    question: Which IRAs have been overcontributed?
  phrasing_ops: 1
  slug: alpaca-ira-api
- baseURL: https://broker-api.eu.alpaca.markets
  baseurl_source: declared
  description: The KYC API from Alpaca — 3 operation(s) for kyc.
  name: Alpaca KYC API
  phrasing_intents:
  - id: get-v1-accounts-account_id-cip
    intent: Get CIP information for an account
    question: What CIP information have I submitted for an account?
  - id: post-v1-accounts-account_id-cip
    intent: Submit CIP results from a KYC provider
    question: How do I submit the CIP results from my KYC provider for an account?
  - id: patch-v1-accounts-account_id-onfido-sdk
    intent: Record the outcome of an Onfido SDK flow
    question: How do I tell Alpaca whether the user finished the Onfido SDK identity check?
  - id: get-v1-accounts-account_id-onfido-sdk-tokens
    intent: Get an SDK token for the Onfido identity check
    question: How do I get an SDK token to start the Onfido identity check in my app?
  phrasing_ops: 4
  slug: alpaca-kyc-api
- baseURL: https://paper-api.alpaca.markets
  baseurl_source: declared
  description: Endpoints for locate requests and quotes.
  name: Alpaca Locates API
  phrasing_intents:
  - id: listLocates
    intent: List locate requests
    question: Which stock locates have I requested?
  - id: createLocates
    intent: Request a stock locate for a short sale
    question: How do I request a stock locate for a short sale?
  - id: getLocate
    intent: Get a locate request
    question: What is the status of a locate I requested?
  - id: listLocateQuotes
    intent: Get locate availability and pricing
    question: How much does it cost to locate a stock?
  phrasing_ops: 4
  slug: alpaca-locates-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Logos API from Alpaca — 1 operation(s) for logos.
  name: Alpaca Logos API
  phrasing_intents:
  - id: get-v1beta1-logos-symbol
    intent: Get a stock or crypto logo image
    question: Can I get a logo image for a stock or crypto ticker?
  phrasing_ops: 1
  slug: alpaca-logos-api
- baseURL: https://authx.eu.alpaca.markets/v1
  baseurl_source: declared
  description: OAuth2 endpoints
  name: Alpaca O Auth2 API
  phrasing_intents:
  - id: IssueTokens
    intent: Exchange credentials for an access token
    question: How do I get an access token for the Alpaca API?
  phrasing_ops: 1
  slug: alpaca-oauth2-api
- baseURL: https://data.alpaca.markets
  baseurl_source: declared
  description: Endpoints for option data.
  name: Alpaca Option API
  phrasing_intents:
  - id: optionBars
    intent: Get historical option bars
    question: Can I get OHLC bars for options contracts over a date range?
  - id: OptionMetaConditions
    intent: Look up option condition codes
    question: What do the condition codes like B or C mean on option trades?
  - id: OptionMetaExchanges
    intent: Look up option exchange codes
    question: Which exchange does each option exchange code belong to?
  - id: OptionLatestQuotes
    intent: Get the latest option quotes
    question: What is the current best bid and ask for an option contract?
  - id: OptionSnapshots
    intent: Get latest option snapshots
    question: Can I get the latest trade, quote and greeks for several option contracts at once?
  - id: OptionChain
    intent: Get the option chain for an underlying
    question: What calls and puts are available for a stock's option chain?
  - id: OptionTrades
    intent: Get historical option trades
    question: Can I pull historical trade data for options contracts?
  - id: OptionLatestTrades
    intent: Get the latest option trades
    question: What was the most recent trade price for an option contract?
  phrasing_ops: 8
  slug: alpaca-option-api
- baseURL: https://paper-api.alpaca.markets
  baseurl_source: declared
  description: The Orders API from Alpaca — 3 operation(s) for orders.
  name: Alpaca Orders API
  phrasing_intents:
  - id: deleteAllOrders
    intent: Cancel all open orders
    question: Can I cancel every open order on my account at once?
  - id: getAllOrders
    intent: List all open orders
    question: Which orders have I placed on my account?
  - id: postOrder
    intent: Place a new order
    question: How do I buy or sell a stock with a limit price?
  - id: deleteOrderByOrderID
    intent: Cancel one open order
    question: How do I cancel a single open order?
  - id: getOrderByOrderID
    intent: Get one order by ID
    question: What are the details of a specific order I placed?
  - id: patchOrderByOrderId
    intent: Replace an order's parameters
    question: Can I change the limit price of an order I already placed?
  - id: getOrderByClientOrderId
    intent: Find an order by client order ID
    question: Can I find an order using the client order ID I assigned?
  phrasing_ops: 7
  slug: alpaca-orders-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Portfolio History API from Alpaca — 2 operation(s) for portfolio history.
  name: Alpaca Portfolio History API
  phrasing_intents:
  - id: get-v1-trading-accounts-account_id-account-portfolio-history
    intent: Get a trading account's equity and P&L history
    question: How has my portfolio equity changed over the last month?
  - id: getAccountPortfolioHistory
    intent: Get account equity and P&L history
    question: How has my account equity and P&L changed over a period?
  phrasing_ops: 2
  slug: alpaca-portfolio-history-api
- baseURL: https://paper-api.alpaca.markets
  baseurl_source: declared
  description: The Positions API from Alpaca — 4 operation(s) for positions.
  name: Alpaca Positions API
  phrasing_intents:
  - id: deleteAllOpenPositions
    intent: Close all open positions
    question: How do I liquidate every long and short position in my account at once?
  - id: getAllOpenPositions
    intent: List open positions
    question: Which stocks and options does my account hold open right now?
  - id: deleteOpenPosition
    intent: Close part of a position
    question: Can I sell only some shares of a long position instead of closing it all?
  - id: getOpenPosition
    intent: Get one open position
    question: What is my current open position in a specific stock?
  - id: optionDoNotExercise
    intent: Do not exercise an option at expiry
    question: How do I stop an in-the-money option from being exercised automatically at expiry?
  - id: optionExercise
    intent: Exercise an option now
    question: How do I exercise an option contract immediately instead of waiting for expiry?
  phrasing_ops: 6
  slug: alpaca-positions-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Rebalancing API from Alpaca — 6 operation(s) for rebalancing.
  name: Alpaca Rebalancing API
  phrasing_intents:
  - id: get-v1-rebalancing-portfolios
    intent: List rebalancing portfolios
    question: Which rebalancing portfolios exist on my account?
  - id: post-v1-rebalancing-portfolios
    intent: Create a rebalancing portfolio
    question: How do I create a rebalancing portfolio with specific weights?
  - id: delete-v1-rebalancing-portfolios-portfolio_id
    intent: Inactivate a rebalancing portfolio
    question: How do I archive a rebalancing portfolio?
  - id: get-v1-rebalancing-portfolios-portfolio_id
    intent: Get a rebalancing portfolio
    question: What weights and conditions does a rebalancing portfolio have?
  - id: patch-v1-rebalancing-portfolios-portfolio_id
    intent: Update a rebalancing portfolio
    question: How do I change the weights of an existing rebalancing portfolio?
  - id: get-v1-rebalancing-runs
    intent: List rebalancing runs
    question: What rebalancing runs have been executed on my account?
  - id: post-v1-rebalancing-runs
    intent: Start a portfolio rebalance run
    question: How do I rebalance a portfolio automatically through my subscription?
  - id: delete-v1-rebalancing-runs-run_id
    intent: Cancel a rebalancing run
    question: How do I cancel a rebalancing run before it starts?
  phrasing_ops: 13
  slug: alpaca-rebalancing-api
- baseURL: https://broker-api.eu.alpaca.markets
  baseurl_source: declared
  description: The Reporting API from Alpaca — 3 operation(s) for reporting.
  name: Alpaca Reporting API
  phrasing_intents:
  - id: get-v1-reporting-eod-aggregate_positions
    intent: Get aggregate stock and crypto positions across accounts
    question: How do I get the aggregate common stock and crypto positions across all my partner accounts for a date?
  - id: get-v1-reporting-eod-positions
    intent: Get end-of-day positions for accounts
    question: When are end-of-day positions available for my accounts?
  - id: get-v1-get-eod-cash-interest-report
    intent: Get end-of-day cash interest details
    question: How do I see cash interest earned and fees charged for my accounts at the end of the day?
  phrasing_ops: 3
  slug: alpaca-reporting-api
- baseURL: https://data.alpaca.markets
  baseurl_source: declared
  description: Endpoints for stocks.
  name: Alpaca Stock API
  phrasing_intents:
  - id: StockAuctionSingle
    intent: Get auction prices for one stock
    question: What auction prices did a stock trade at on a given day?
  - id: StockBarSingle
    intent: Get historical bars for one stock
    question: Can I get OHLC bars for a single stock over a date range?
  - id: StockLatestBarSingle
    intent: Get the latest minute bar for one stock
    question: How do I get the most recent bar for a single stock, like AAPL?
  - id: StockQuoteSingle
    intent: Get historical quotes for one stock
    question: Can I get historical bid and ask quotes for a single stock?
  - id: StockLatestQuoteSingle
    intent: Get the latest quote for one stock
    question: What is the latest best bid and ask for a single stock?
  - id: StockSnapshotSingle
    intent: Get a snapshot for one stock
    question: Can I get the latest trade, quote, bar and daily data for one stock?
  - id: StockTradeSingle
    intent: Get historical trades for one stock
    question: Can I get historical trade data for a single stock?
  - id: StockLatestTradeSingle
    intent: Get the latest trade for one stock
    question: What was the most recent trade for a single stock?
  phrasing_ops: 18
  slug: alpaca-stock-api
- baseURL: https://broker-api.alpaca.markets
  baseurl_source: declared
  description: The Tokenization API from Alpaca — 11 operation(s) for tokenization.
  name: Alpaca Tokenization API
  phrasing_intents:
  - id: postTokenizationCallbackMint
    intent: Confirm a tokenized asset mint was completed
    question: How does the issuer confirm a tokenized asset mint went through on the blockchain?
  - id: postTokenizationRedeem
    intent: Redeem tokenized assets for underlying shares
    question: How does an issuer return tokenized asset tokens into real shares?
  - id: postTokenizationMintBroker
    intent: Mint a tokenized asset as an Authorized Participant
    question: How does an Authorized Participant request newly minted tokenized shares from an account?
  - id: getTokenizationRequestsBroker
    intent: List tokenization requests on an account
    question: What tokenization requests have been made on my account?
  - id: getTokenizationRequestByIDBroker
    intent: Get a tokenization request by ID
    question: How do I look up one tokenization request by its ID?
  - id: getTokenizationRequestByClientRequestIDBroker
    intent: Find a tokenization request by AP client request ID
    question: How can I find a tokenization request using the label I gave it?
  - id: getTokenizationRequestByIssuerRequestIDBroker
    intent: Look up a tokenization request by issuer request ID
    question: Can I look up a tokenization request by the issuer request ID I received?
  - id: postTokenizationMint
    intent: Mint tokenized assets on the Instant Tokenization Network
    question: Can I mint tokenized shares for a wallet address on the Instant Tokenization Network?
  phrasing_ops: 11
  slug: alpaca-tokenization-api
- baseURL: https://broker-api.eu.alpaca.markets
  baseurl_source: declared
  description: The Trading API from Alpaca — 12 operation(s) for trading.
  name: Alpaca Trading API
  phrasing_intents:
  - id: deleteAllOrdersForAccount
    intent: Cancel all open orders on an account
    question: How do I cancel every open order on an account at once?
  - id: getAllOrdersForAccount
    intent: List an account's orders
    question: What orders has my account placed?
  - id: createOrderForAccount
    intent: Place an order for an account
    question: How do I buy or sell a stock through Alpaca?
  - id: deleteOrderForAccount
    intent: Cancel one open order
    question: How do I cancel a single open order?
  - id: getOrderForAccount
    intent: Get an order by ID
    question: What is the status of a specific order?
  - id: replaceOrderForAccount
    intent: Replace an order with new parameters
    question: Can I change the limit price of an existing order?
  - id: getOrderByClientOrderIdForAccount
    intent: Look up an order by client order ID
    question: Can I find an order using the client order ID I assigned?
  - id: closeAllPositionsForAccount
    intent: Liquidate all open positions
    question: How do I close every position in an account at once?
  phrasing_ops: 18
  slug: alpaca-trading-api
- baseURL: https://paper-api.alpaca.markets
  baseurl_source: declared
  description: The Watchlists API from Alpaca — 4 operation(s) for watchlists.
  name: Alpaca Watchlists API
  phrasing_intents:
  - id: getWatchlists
    intent: List my watchlists
    question: Which watchlists do I have set up?
  - id: postWatchlist
    intent: Create a watchlist
    question: How do I create a new watchlist with some symbols in it?
  - id: deleteWatchlistById
    intent: Delete a watchlist
    question: How do I permanently delete a watchlist?
  - id: getWatchlistById
    intent: Get a watchlist by ID
    question: What symbols are in a watchlist when I know its ID?
  - id: addAssetToWatchlist
    intent: Add one symbol to a watchlist
    question: How do I add a single stock to an existing watchlist?
  - id: updateWatchlistById
    intent: Rename or replace a watchlist's symbols
    question: Can I rename a watchlist or replace its whole symbol list?
  - id: removeAssetFromWatchlist
    intent: Remove one symbol from a watchlist
    question: Can I take one stock out of a watchlist by its symbol?
  - id: deleteWatchlistByName
    intent: Delete a watchlist by its name
    question: Can I permanently delete a watchlist if I only know its name?
  phrasing_ops: 11
  slug: alpaca-watchlists-api
artifact_total: 171
asyncapis:
- description: AsyncAPI 2.6 description of Alpaca's public WebSocket streaming APIs. Covers real-time stock market data (IEX / SIP / delayed SIP / BOATS), real-time crypto market data (US and Global), real-time news
  name: Alpaca WebSocket Streaming APIs
  slug: alpaca-asyncapi
collections:
- collection_type: postman
  name: Broker Account Activities API
  slug: postman-alpaca-account-activities-api
- collection_type: postman
  name: Broker Account Activities Accounts API
  slug: postman-alpaca-accounts-api
- collection_type: postman
  name: Broker Account Activities Assets API
  slug: postman-alpaca-assets-api
- collection_type: postman
  name: Broker Account Activities Calendar API
  slug: postman-alpaca-calendar-api
- collection_type: postman
  name: Broker Account Activities Clock API
  slug: postman-alpaca-clock-api
- collection_type: postman
  name: Broker Account Activities Corporate Actions API
  slug: postman-alpaca-corporate-actions-api
- collection_type: postman
  name: Broker Account Activities Crypto Pricing Data API API
  slug: postman-alpaca-crypto-pricing-data-api-api
- collection_type: postman
  name: Broker Account Activities Documents API
  slug: postman-alpaca-documents-api
- collection_type: postman
  name: Broker Account Activities Events API
  slug: postman-alpaca-events-api
- collection_type: postman
  name: Broker Account Activities Funding API
  slug: postman-alpaca-funding-api
- collection_type: postman
  name: Broker Account Activities Journals API
  slug: postman-alpaca-journals-api
- collection_type: postman
  name: Broker Account Activities Logo API
  slug: postman-alpaca-logo-api
- collection_type: postman
  name: Broker Account Activities News API
  slug: postman-alpaca-news-api
- collection_type: postman
  name: Broker Account Activities OAuth API
  slug: postman-alpaca-oauth-api
- collection_type: postman
  name: Broker Account Activities Orders API
  slug: postman-alpaca-orders-api
- collection_type: postman
  name: Broker Account Activities Portfolio History API
  slug: postman-alpaca-portfolio-history-api
- collection_type: postman
  name: Broker Account Activities Positions API
  slug: postman-alpaca-positions-api
- collection_type: postman
  name: Broker Account Activities Screener API
  slug: postman-alpaca-screener-api
- collection_type: postman
  name: Broker Account Activities Stock Pricing Data API API
  slug: postman-alpaca-stock-pricing-data-api-api
- collection_type: postman
  name: Broker Account Activities Trading API
  slug: postman-alpaca-trading-api
- collection_type: postman
  name: Broker Account Activities Watchlist API
  slug: postman-alpaca-watchlist-api
- collection_type: postman
  name: Broker Account Activities Watchlists API
  slug: postman-alpaca-watchlists-api
- collection_type: open
  name: Broker Account Activities API
  slug: open-alpaca-account-activities-api
- collection_type: open
  name: Broker Account Activities Account Configurations API
  slug: open-alpaca-account-configurations-api
- collection_type: open
  name: Broker Account Activities Accounts API
  slug: open-alpaca-accounts-api
- collection_type: open
  name: Broker Account Activities Assets API
  slug: open-alpaca-assets-api
- collection_type: open
  name: Broker API
  slug: open-alpaca-broker-api
- collection_type: open
  name: Broker Account Activities Calendar API
  slug: open-alpaca-calendar-api
- collection_type: open
  name: Broker Account Activities Clock API
  slug: open-alpaca-clock-api
- collection_type: open
  name: Broker Account Activities Corporate Actions API
  slug: open-alpaca-corporate-actions-api
- collection_type: open
  name: Broker Account Activities Crypto Pricing Data API API
  slug: open-alpaca-crypto-pricing-data-api-api
- collection_type: open
  name: Market Data API
  slug: open-alpaca-data-api
- collection_type: open
  name: Broker Account Activities Documents API
  slug: open-alpaca-documents-api
- collection_type: open
  name: Broker Account Activities Events API
  slug: open-alpaca-events-api
- collection_type: open
  name: Broker Account Activities Funding API
  slug: open-alpaca-funding-api
- collection_type: open
  name: Broker Account Activities Journals API
  slug: open-alpaca-journals-api
- collection_type: open
  name: Broker Account Activities Logo API
  slug: open-alpaca-logo-api
- collection_type: open
  name: Broker Account Activities News API
  slug: open-alpaca-news-api
- collection_type: open
  name: Broker Account Activities OAuth API
  slug: open-alpaca-oauth-api
- collection_type: open
  name: Broker Account Activities Orders API
  slug: open-alpaca-orders-api
- collection_type: open
  name: Broker Account Activities Portfolio History API
  slug: open-alpaca-portfolio-history-api
- collection_type: open
  name: Broker Account Activities Positions API
  slug: open-alpaca-positions-api
- collection_type: open
  name: Broker Account Activities Screener API
  slug: open-alpaca-screener-api
- collection_type: open
  name: Broker Account Activities Stock Pricing Data API API
  slug: open-alpaca-stock-pricing-data-api-api
- collection_type: open
  name: Broker Account Activities Trading API
  slug: open-alpaca-trading-api
- collection_type: open
  name: Broker Account Activities Watchlist API
  slug: open-alpaca-watchlist-api
- collection_type: open
  name: Broker Account Activities Watchlists API
  slug: open-alpaca-watchlists-api
common:
- group: other
  href: https://artifacts.apis.io/alpaca/overlays/alpaca-trading-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alpaca-trading-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/alpaca/rules/alpaca-rules.yml
  title: ''
  type: Spectral
  url: rules/alpaca-rules.yml
- group: design
  href: https://artifacts.apis.io/alpaca/rules/alpaca-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/alpaca-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/alpaca/json-ld/alpaca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alpaca-context.jsonld
- group: design
  href: https://artifacts.apis.io/alpaca/vocabulary/alpaca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alpaca-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/alpaca/hosts/alpaca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alpaca-hosts.yml
- group: build
  href: https://artifacts.apis.io/alpaca/integrations/alpaca-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alpaca-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alpaca/vendors/alpaca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alpaca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alpaca/security/alpaca-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alpaca-trust-center.yml
- group: other
  href: https://artifacts.apis.io/alpaca/capabilities/alpaca-capability-edges.yml
  title: Alpaca Business Capability Map
  type: CapabilityMap
  url: capabilities/alpaca-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/alpaca/overlays/alpaca-oauth-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alpaca-oauth-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.alpaca.markets/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/alpaca/overview
- group: agent
  href: https://artifacts.apis.io/alpaca/agentic-access/alpaca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alpaca-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alpaca/security/alpaca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpaca-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/alpaca/authentication/alpaca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alpaca-authentication.yml
- group: build
  href: https://artifacts.apis.io/alpaca/packages/alpaca-packages.yml
  title: ''
  type: Packages
  url: packages/alpaca-packages.yml
- group: build
  href: https://artifacts.apis.io/alpaca/packages/alpaca-packages.yml
  title: ''
  type: SDKs
  url: packages/alpaca-packages.yml
- group: agent
  href: https://artifacts.apis.io/alpaca/well-known/alpaca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alpaca-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alpaca/mcp/alpaca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alpaca-mcp.yml
- group: build
  href: https://artifacts.apis.io/alpaca/mcp/alpaca-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/alpaca-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alpaca/llms/alpaca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alpaca-llms.txt
- group: agent
  href: https://artifacts.apis.io/alpaca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/alpaca/sandbox/alpaca-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alpaca-sandbox.yml
- group: design
  href: https://artifacts.apis.io/alpaca/conventions/alpaca-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alpaca-conventions.yml
- group: design
  href: https://artifacts.apis.io/alpaca/conventions/alpaca-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alpaca-conventions.yml
- group: operate
  href: https://artifacts.apis.io/alpaca/changelog/alpaca-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alpaca-changelog.yml
- group: build
  href: https://artifacts.apis.io/alpaca/cli/alpaca-cli.yml
  title: ''
  type: CLI
  url: cli/alpaca-cli.yml
- group: auth
  href: https://artifacts.apis.io/alpaca/scopes/alpaca-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alpaca-scopes.yml
- group: design
  href: https://artifacts.apis.io/alpaca/errors/alpaca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alpaca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alpaca/lifecycle/alpaca-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alpaca-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/alpaca/lifecycle/alpaca-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/alpaca-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alpaca/conformance/alpaca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alpaca-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://alpaca.markets/security
- group: auth
  href: https://artifacts.apis.io/alpaca/security/alpaca-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alpaca-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://alpaca.markets/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.alpaca.markets/
- group: design
  href: https://artifacts.apis.io/alpaca/data-model/alpaca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alpaca-data-model.yml
- group: build
  title: ''
  type: Postman
  url: https://github.com/alpacahq/alpaca-postman
- group: docs
  title: ''
  type: APIReference
  url: https://docs.alpaca.markets/us/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alpaca.markets/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://alpaca.markets/support
- group: start
  title: ''
  type: SignUp
  url: https://app.alpaca.markets/signup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alpacamarkets
- group: start
  title: ''
  type: Portal
  url: https://alpaca.markets/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alpaca.markets/
- group: commercial
  title: ''
  type: Pricing
  url: https://alpaca.markets/data
- group: build
  title: ''
  type: GitHub
  url: https://github.com/alpacahq
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alpaca.markets/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://files.alpaca.markets/disclosures/library/TermsAndConditions.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://s3.amazonaws.com/files.alpaca.markets/disclosures/PrivacyPolicy.pdf
- group: commercial
  href: https://artifacts.apis.io/alpaca/plans/alpaca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alpaca-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alpaca/rate-limits/alpaca-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alpaca-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alpaca/finops/alpaca-finops.yml
  title: ''
  type: FinOps
  url: finops/alpaca-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://alpaca.markets/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.alpaca.markets/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://alpaca.markets/blog/
- group: other
  title: ''
  type: RSSFeed
  url: https://alpaca.markets/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alpacahq
- group: operate
  title: ''
  type: Forum
  url: https://forum.alpaca.markets/
- group: company
  title: ''
  type: Newsroom
  url: https://alpaca.markets/newsroom
- group: operate
  title: ''
  type: ChangeLogPage
  url: https://docs.alpaca.markets/us/changelog
- group: docs
  title: ''
  type: SDKDocumentation
  url: https://docs.alpaca.markets/docs/sdks-and-tools
- group: start
  title: ''
  type: Login
  url: https://broker-app.alpaca.markets/login
- group: auth
  title: ''
  type: Disclosures
  url: https://alpaca.markets/disclosures
- group: company
  title: ''
  type: AboutUs
  url: https://alpaca.markets/about-us
- group: operate
  title: ''
  type: Contact
  url: https://alpaca.markets/contact
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AlpacaHQ
- group: commercial
  href: https://artifacts.apis.io/alpaca/terms/alpaca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alpaca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alpaca/privacy/alpaca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alpaca-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alpaca/compliance/alpaca-compliance.yml
  title: ''
  type: Attestations
  url: compliance/alpaca-compliance.yml
- group: other
  href: https://artifacts.apis.io/alpaca/eligibility/alpaca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alpaca-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/alpaca/data-license/alpaca-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alpaca-data-license.yml
created: '2026-05-08'
description: Alpaca is an API-first commission-free stock and crypto trading broker offering trading, market data, options, and broker-as-a-service APIs. Alpaca publishes its OpenAPI specifications publicly via the alpacahq/alpaca-docs GitHub repository, with separate specs for Trading, Broker, Market Data, and OAuth.
finops:
- has_sources: true
  method: derived
  name: Alpaca Finops
  primary_unit: subscription
  service_category: ''
  slug: alpaca-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alpaca.png
json_schemas:
- name: AccountCreationRequest
  property_count: 22
  slug: alpaca-account-creation-request
- name: AccountExtended
  property_count: 33
  slug: alpaca-account-extended
- name: Account
  property_count: 34
  slug: alpaca-account
- name: AccountStatusEvent
  property_count: 8
  slug: alpaca-account-status-event
- name: ACHRelationship
  property_count: 10
  slug: alpaca-achrelationship
- name: Announcement
  property_count: 15
  slug: alpaca-announcement
- name: Asset
  property_count: 14
  slug: alpaca-asset
- name: Assets
  property_count: 19
  slug: alpaca-assets
- name: AuthorizeOAuthTokenResponse
  property_count: 4
  slug: alpaca-authorize-oauth-token-response
- name: Bank
  property_count: 14
  slug: alpaca-bank
- name: BarsResponse
  property_count: 3
  slug: alpaca-bars-response
- name: BatchJournalRequest
  property_count: 4
  slug: alpaca-batch-journal-request
- name: BatchJournalResponse
  property_count: 7
  slug: alpaca-batch-journal-response
- name: Calendar
  property_count: 5
  slug: alpaca-calendar
- name: Clock
  property_count: 4
  slug: alpaca-clock
- name: corporate_action_event
  property_count: 0
  slug: alpaca-corporate-action-event
- name: corporate_actions_resp
  property_count: 2
  slug: alpaca-corporate-actions-resp
- name: CreateACHRelationshipRequest
  property_count: 6
  slug: alpaca-create-achrelationship-request
- name: CreateJournalRequest
  property_count: 12
  slug: alpaca-create-journal-request
- name: CreateOrderRequest
  property_count: 18
  slug: alpaca-create-order-request
- name: CreateTransferRequest
  property_count: 7
  slug: alpaca-create-transfer-request
- name: CreateWatchlistRequest
  property_count: 2
  slug: alpaca-create-watchlist-request
- name: Document
  property_count: 0
  slug: alpaca-document
- name: fixed_income_latest_prices_resp
  property_count: 1
  slug: alpaca-fixed-income-latest-prices-resp
- name: fixed_income_latest_quotes_resp
  property_count: 1
  slug: alpaca-fixed-income-latest-quotes-resp
- name: GetNewsResponse
  property_count: 2
  slug: alpaca-get-news-response
- name: IPOEvent
  property_count: 8
  slug: alpaca-ipoevent
- name: IssueOAuthTokenResponse
  property_count: 3
  slug: alpaca-issue-oauth-token-response
- name: Journal
  property_count: 6
  slug: alpaca-journal
- name: JournalStatusEvent
  property_count: 6
  slug: alpaca-journal-status-event
- name: MarketMovers
  property_count: 4
  slug: alpaca-market-movers-response
- name: most_actives_resp
  property_count: 2
  slug: alpaca-most-actives-resp
- name: movers_resp
  property_count: 4
  slug: alpaca-movers-resp
- name: MultiBarsResponse
  property_count: 2
  slug: alpaca-multi-bars-response
- name: MultiQuotesReponse
  property_count: 2
  slug: alpaca-multi-quotes-reponse
- name: MultiSnapshotResponse
  property_count: 0
  slug: alpaca-multi-snapshot-response
- name: MultiTradesResponse
  property_count: 2
  slug: alpaca-multi-trades-response
- name: OathClientResponse
  property_count: 9
  slug: alpaca-oath-client-response
- name: OAuthTokenRequest
  property_count: 5
  slug: alpaca-oauth-token-request
- name: OptionContract
  property_count: 20
  slug: alpaca-option-contract
- name: Order
  property_count: 37
  slug: alpaca-order
- name: Position
  property_count: 22
  slug: alpaca-position
- name: Snapshot
  property_count: 5
  slug: alpaca-snapshot
- name: stock_auctions_resp
  property_count: 3
  slug: alpaca-stock-auctions-resp
- name: token_request
  property_count: 5
  slug: alpaca-token-request
- name: token_response
  property_count: 4
  slug: alpaca-token-response
- name: TradeAccount
  property_count: 49
  slug: alpaca-trade-account
- name: TradeUpdateEvent
  property_count: 7
  slug: alpaca-trade-update-event
- name: TradeUpdateEvent
  property_count: 16
  slug: alpaca-trade-update-event-v2
- name: Transfer
  property_count: 15
  slug: alpaca-transfer
- name: TransferStatusEvent
  property_count: 6
  slug: alpaca-transfer-status-event
- name: Watchlist
  property_count: 6
  slug: alpaca-watchlist
jsonld:
- class_count: 120
  name: Alpaca Context
  property_count: 385
  slug: alpaca-context
layout: provider
mcp_servers:
- description: Remote MCP server at broker-api.alpaca.markets requiring OAuth; 69 tools listed.
  name: Alpaca MCP Server
  slug: alpaca-mcp-yml
modified: '2026-11-05'
name: Alpaca
nav: Providers
network: true
overview: 'Alpaca publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Accounts API, Assets API, Calendar API, and 42 more. Tagged areas include Fintech, Trading, Stocks, Cryptocurrency, and Brokerage.


  The Alpaca catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Alpaca''s developer surface includes authentication, sandbox, changelog, CLI, API reference, getting-started guide, support, and 66 more developer resources.'
plans:
- name: Alpaca Plans Pricing
  plan_count: 2
  slug: alpaca-plans-pricing
- name: Alpaca Price Estimates
  plan_count: 0
  slug: alpaca-price-estimates
random_paper: 10
rate_limits:
- limit_count: 12
  name: Alpaca Rate Limits
  slug: alpaca-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Alpaca — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: alpaca-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Alpaca API Rules
  rule_count: 65
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 17
  slug: alpaca-rules
scopes:
- name: Alpaca Scopes
  scope_count: 4
  slug: alpaca-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: exemplar
  composite: 78.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.23
      facet: regulatory
      mean: 20.6
      score: 48.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 73.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.34
  coverage:
    artifact_dirs: 49
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 73.8
    developer_ergonomics: 90.7
    discoverability: 81.7
    operational_transparency: 78.6
  previous_composite: 78.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 4.4
      total: 45
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 48.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/alpaca/alpaca-2026-06-20T171542.png
security:
- kind: authentication
  name: Alpaca Authentication
  slug: alpaca-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Alpaca Domain Security
  slug: alpaca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alpaca Vulnerability Disclosure
  slug: alpaca-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Alpaca Trust Center
  slug: alpaca-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 12
skills:
- name: alpaca-broker-account-onboarding
  slug: alpaca-broker-api-account-onboarding
- name: alpaca-broker-funding-transfers
  slug: alpaca-broker-api-funding-transfers
- name: alpaca-broker-integration
  slug: alpaca-broker-api-integration
- name: alpaca-broker-journals
  slug: alpaca-broker-api-journals
- name: alpaca-broker-market-data
  slug: alpaca-broker-api-market-data
- name: alpaca-broker-money-precision
  slug: alpaca-broker-api-money-precision
- name: alpaca-broker-rate-limits-resilience
  slug: alpaca-broker-api-rate-limits-resilience
- name: alpaca-broker-reconciliation-idempotency
  slug: alpaca-broker-api-reconciliation-idempotency
- name: alpaca-broker-sse-events
  slug: alpaca-broker-api-sse-events
- name: alpaca-broker-trading-orders
  slug: alpaca-broker-api-trading-orders
- name: alpaca-trading-backtest
  slug: alpaca-trading-api-backtest
- name: alpaca-trading-order-lifecycle
  slug: alpaca-trading-api-order-lifecycle
slug: alpaca
tags:
- Fintech
- Trading
- Stocks
- Cryptocurrency
- Brokerage
- Market Data
- Options
- Real-Time
- Investing
- Financial Services
website: https://www.alpaca.markets/
---
