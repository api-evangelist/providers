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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Upvest Agentic Access
  operation_count: 70
  slug: upvest-agentic-access
  summary_line: 70 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Transfer accounts between entities.
  name: Upvest Account Transfers API
  phrasing_intents:
  - id: createAccountTransfer
    intent: Transfer an account between entities
    question: How do I move an investment account from one entity to another?
  - id: listAccountTransfers
    intent: List account transfer operations
    question: What transfers have been made between investment accounts?
  phrasing_ops: 2
  slug: upvest-account-transfers-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Investment accounts that hold positions and track balances for users.
  name: Upvest Accounts API
  phrasing_intents:
  - id: listUserAccounts
    intent: List a user's investment accounts
    question: Which investment accounts belong to a given user?
  - id: listAccounts
    intent: List all investment accounts
    question: What investment accounts exist across the platform?
  - id: createAccount
    intent: Open an investment account
    question: How do I open a new investment account for a user?
  - id: retrieveAccount
    intent: Get an investment account
    question: What are the details of one investment account?
  - id: updateAccount
    intent: Update an investment account
    question: Can I change the type of an existing investment account?
  - id: closeAccount
    intent: Close an investment account
    question: How do I close an investment account?
  phrasing_ops: 6
  slug: upvest-accounts-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: OAuth 2.0 token management for API access using client credentials flow.
  name: Upvest Authentication API
  phrasing_intents:
  - id: createAccessToken
    intent: Get an access token for the investment API
    question: How do I get an access token to call the Upvest investment API?
  phrasing_ops: 1
  slug: upvest-authentication-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: View cash balance information for accounts.
  name: Upvest Cash Balances API
  phrasing_intents:
  - id: listCashBalances
    intent: List cash balances for an account
    question: What cash balances does an investment account hold?
  phrasing_ops: 1
  slug: upvest-cash-balances-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: View and manage corporate action events on held securities.
  name: Upvest Corporate Actions API
  phrasing_intents:
  - id: listCorporateActions
    intent: List corporate actions affecting securities
    question: What dividends, splits and mergers have affected my held securities?
  phrasing_ops: 1
  slug: upvest-corporate-actions-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Manage direct debit funding operations.
  name: Upvest Direct Debits API
  phrasing_intents:
  - id: createDirectDebit
    intent: Submit a direct debit to fund an account
    question: How do I transfer funds into an investment account with a direct debit?
  - id: listDirectDebits
    intent: List direct debit funding requests
    question: Which direct debit funding requests have been submitted?
  phrasing_ops: 2
  slug: upvest-direct-debits-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Track order execution details and fills.
  name: Upvest Executions API
  phrasing_intents:
  - id: listOrderExecutions
    intent: List executions of an order
    question: Which trades filled my order?
  phrasing_ops: 1
  slug: upvest-executions-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Configure fee structures and schedules.
  name: Upvest Fee Configurations API
  phrasing_intents:
  - id: listFeeConfigurations
    intent: List investment fee configuration templates
    question: What fee templates are available for investment accounts?
  phrasing_ops: 1
  slug: upvest-fee-configurations-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Track and manage fee charges on accounts.
  name: Upvest Fees API
  phrasing_intents:
  - id: listFees
    intent: List fees charged on an account
    question: What fees has an account been charged?
  phrasing_ops: 1
  slug: upvest-fees-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Access and download generated files such as reports and statements.
  name: Upvest Files API
  phrasing_intents:
  - id: retrieveFile
    intent: Download a generated report or statement file
    question: How do I download a generated report or statement file?
  phrasing_ops: 1
  slug: upvest-files-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Retrieve real-time and historical price data for instruments.
  name: Upvest Instrument Prices API
  phrasing_intents:
  - id: listInstrumentPrices
    intent: Get price history for an investment instrument
    question: What has the price of a stock or fund been over time?
  phrasing_ops: 1
  slug: upvest-instrument-prices-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Query available financial instruments and their metadata.
  name: Upvest Instruments API
  phrasing_intents:
  - id: listInstruments
    intent: List tradable financial instruments
    question: Which stocks, ETFs and other securities can I trade?
  - id: retrieveInstrument
    intent: Get details of one instrument
    question: What are the details of a specific stock or ETF?
  phrasing_ops: 2
  slug: upvest-instruments-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Manage full or partial account liquidations.
  name: Upvest Liquidations API
  phrasing_intents:
  - id: createLiquidation
    intent: Liquidate an account's holdings
    question: How do I sell all of an account's holdings?
  - id: listLiquidations
    intent: List an account's liquidations
    question: What liquidation operations have been run on an account?
  phrasing_ops: 2
  slug: upvest-liquidations-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Manage direct debit mandates for accounts.
  name: Upvest Mandates API
  phrasing_intents:
  - id: listMandates
    intent: List direct debit mandates
    question: Which direct debit mandates have I set up?
  - id: retrieveMandate
    intent: Get a direct debit mandate
    question: What are the details of one direct debit mandate?
  phrasing_ops: 2
  slug: upvest-mandates-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Cancel pending orders before execution.
  name: Upvest Order Cancellations API
  phrasing_intents:
  - id: cancelOrder
    intent: Cancel a pending investment order
    question: How do I cancel an investment order that hasn't executed yet?
  phrasing_ops: 1
  slug: upvest-order-cancellations-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Place, manage, and track buy and sell orders for instruments.
  name: Upvest Orders API
  phrasing_intents:
  - id: listOrders
    intent: List investment orders
    question: Which buy and sell orders have I placed?
  - id: createOrder
    intent: Place a buy or sell order
    question: How do I buy or sell a stock through Upvest?
  - id: retrieveOrder
    intent: Get an investment order
    question: What is the current status of one of my investment orders?
  phrasing_ops: 3
  slug: upvest-orders-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Define and update target allocations within portfolios.
  name: Upvest Portfolio Allocations API
  phrasing_intents:
  - id: listPortfolioAllocations
    intent: List a portfolio's target allocations
    question: What target allocations are set for a portfolio?
  - id: updatePortfolioAllocations
    intent: Replace a portfolio's target allocations
    question: How do I change a portfolio's target allocation set?
  phrasing_ops: 2
  slug: upvest-portfolio-allocations-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Place orders against portfolio allocations.
  name: Upvest Portfolio Orders API
  phrasing_intents:
  - id: createPortfolioOrder
    intent: Place an order against a portfolio allocation
    question: How do I invest a cash amount against a portfolio's target allocation?
  phrasing_ops: 1
  slug: upvest-portfolio-orders-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Create and manage portfolios with custom asset allocations.
  name: Upvest Portfolios API
  phrasing_intents:
  - id: listPortfolios
    intent: List investment portfolios
    question: Which investment portfolios exist in my account?
  - id: createPortfolio
    intent: Create an investment portfolio
    question: How do I build a portfolio with target allocations?
  - id: retrievePortfolio
    intent: Get an investment portfolio's allocations
    question: What are the current allocations of a portfolio?
  - id: updatePortfolio
    intent: Rename an investment portfolio
    question: Can I rename an existing portfolio?
  phrasing_ops: 4
  slug: upvest-portfolios-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Trigger and track portfolio rebalancing operations.
  name: Upvest Portfolios Rebalancing API
  phrasing_intents:
  - id: triggerPortfolioRebalancing
    intent: Rebalance a portfolio
    question: How do I rebalance a portfolio to its target allocations?
  - id: listRebalancingExecutions
    intent: List a portfolio's rebalancing executions
    question: What rebalancing executions have run on my portfolio?
  phrasing_ops: 2
  slug: upvest-portfolios-rebalancing-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: View current holdings and position details for accounts.
  name: Upvest Positions API
  phrasing_intents:
  - id: listPositions
    intent: List positions in an account
    question: What positions does an account hold right now?
  - id: retrievePosition
    intent: Get one position in an account
    question: How do I look up a single position within an account?
  phrasing_ops: 2
  slug: upvest-positions-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Manage reference bank accounts linked to investment accounts.
  name: Upvest Reference Accounts API
  phrasing_intents:
  - id: listReferenceAccounts
    intent: List linked reference bank accounts
    question: Which bank accounts are linked to an investment account?
  phrasing_ops: 1
  slug: upvest-reference-accounts-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Generate and retrieve user-facing investment reports and statements.
  name: Upvest Reports API
  phrasing_intents:
  - id: listReports
    intent: List user-facing investment reports and statements
    question: Which investment statements and reports have been generated for my users?
  phrasing_ops: 1
  slug: upvest-reports-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Calculate account-level investment returns.
  name: Upvest Returns API
  phrasing_intents:
  - id: listAccountReturns
    intent: List investment return calculations for an account
    question: How do I see the investment return calculations for an account?
  phrasing_ops: 1
  slug: upvest-returns-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Configure automated recurring investments into portfolios or instruments.
  name: Upvest Savings Plans API
  phrasing_intents:
  - id: listSavingsPlans
    intent: List automated savings plans
    question: Which recurring investment plans are set up on my account?
  - id: createSavingsPlan
    intent: Create an automated savings plan
    question: How do I set up a recurring investment into a portfolio?
  - id: retrieveSavingsPlan
    intent: Get a savings plan
    question: What amount and frequency does one savings plan use?
  - id: updateSavingsPlan
    intent: Update a savings plan
    question: Can I change the amount a savings plan invests?
  - id: deleteSavingsPlan
    intent: Cancel a savings plan
    question: How do I stop and remove an automated savings plan?
  phrasing_ops: 5
  slug: upvest-savings-plans-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Transfer securities between accounts or providers.
  name: Upvest Securities Transfers API
  phrasing_intents:
  - id: createSecuritiesTransfer
    intent: Transfer securities between accounts
    question: How do I move securities from one of my accounts to another?
  - id: listSecuritiesTransfers
    intent: List securities transfers
    question: What securities transfers have been made between my accounts?
  phrasing_ops: 2
  slug: upvest-securities-transfers-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Manage tax residency information for users.
  name: Upvest Tax Residencies API
  phrasing_intents:
  - id: listTaxResidencies
    intent: List a user's tax residencies
    question: Which countries does a user claim tax residency in?
  - id: createTaxResidency
    intent: Add a tax residency for a user
    question: How do I record a user's tax residency country?
  phrasing_ops: 2
  slug: upvest-tax-residencies-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: View transaction history for accounts.
  name: Upvest Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List an account's transaction history
    question: What has happened on an investment account, including trades, fees and dividends?
  phrasing_ops: 1
  slug: upvest-transactions-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Access treasury-level reporting for institutional oversight.
  name: Upvest Treasury Reports API
  phrasing_intents:
  - id: listTreasuryReports
    intent: List treasury reports
    question: What treasury reports are available for reconciliation?
  phrasing_ops: 1
  slug: upvest-treasury-reports-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Compliance and verification checks on users.
  name: Upvest User Checks API
  phrasing_intents:
  - id: listUserChecks
    intent: List a user's compliance checks
    question: Which KYC and verification checks have been run on a user?
  phrasing_ops: 1
  slug: upvest-user-checks-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Manage external identifiers associated with users.
  name: Upvest User Identifiers API
  phrasing_intents:
  - id: listUserIdentifiers
    intent: List a user's external identifiers
    question: Which external IDs are linked to a user?
  - id: createUserIdentifier
    intent: Add an external identifier to a user
    question: How do I link an external ID to a user?
  - id: retrieveUserIdentifier
    intent: Get one user identifier
    question: What type and value does a specific user identifier have?
  - id: updateUserIdentifier
    intent: Update a user identifier
    question: Can I change the value of an existing user identifier?
  phrasing_ops: 4
  slug: upvest-user-identifiers-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Manage end users including onboarding, identity verification, and profile management.
  name: Upvest Users API
  phrasing_intents:
  - id: listUsers
    intent: List onboarded investment users
    question: Which users have been onboarded to the investment platform?
  - id: createUser
    intent: Onboard a new investment user
    question: How do I onboard a new investor to the investment platform?
  - id: retrieveUser
    intent: Get an investment user's profile
    question: What are the details of a specific investor?
  - id: updateUser
    intent: Update an investment user's profile
    question: Can I change an investor's email or address?
  phrasing_ops: 4
  slug: upvest-users-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Retrieve account and position valuations.
  name: Upvest Valuations API
  phrasing_intents:
  - id: listValuations
    intent: List an account's valuation history
    question: How has my account's value changed over time?
  phrasing_ops: 1
  slug: upvest-valuations-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Register, update, and manage webhook subscriptions for event notifications.
  name: Upvest Webhook Subscriptions API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook endpoints am I subscribed to?
  - id: createWebhookSubscription
    intent: Subscribe a webhook endpoint
    question: How do I get event notifications sent to my own HTTPS endpoint?
  - id: retrieveWebhookSubscription
    intent: Get a webhook subscription
    question: What URL and events does a specific webhook subscription cover?
  - id: updateWebhookSubscription
    intent: Update a webhook subscription
    question: Can I change which events a webhook receives?
  - id: deleteWebhookSubscription
    intent: Remove a webhook subscription
    question: How do I stop event notifications going to an endpoint?
  phrasing_ops: 5
  slug: upvest-webhook-subscriptions-api
- baseURL: https://api.upvest.co
  baseurl_source: declared
  description: Process cash withdrawals from investment accounts.
  name: Upvest Withdrawals API
  phrasing_intents:
  - id: createWithdrawal
    intent: Withdraw cash from an investment account
    question: How do I move money out of an investment account to my bank?
  - id: listWithdrawals
    intent: List cash withdrawals
    question: Which cash withdrawals have been processed from my investment account?
  phrasing_ops: 2
  slug: upvest-withdrawals-api
artifact_total: 312
asyncapis:
- description: The Upvest Investment API uses an asynchronous, event-driven architecture where events represent state changes within the system. Webhook subscriptions allow your application to receive real-time noti
  name: Upvest Investment Events
  slug: upvest-investment-events-asyncapi
collections:
- collection_type: postman
  name: Upvest Investment Account Transfers API
  slug: postman-upvest-account-transfers-api
- collection_type: postman
  name: Upvest Investment Account Transfers Accounts API
  slug: postman-upvest-accounts-api
- collection_type: postman
  name: Upvest Investment Account Transfers Authentication API
  slug: postman-upvest-authentication-api
- collection_type: postman
  name: Upvest Investment Account Transfers Cash Balances API
  slug: postman-upvest-cash-balances-api
- collection_type: postman
  name: Upvest Investment Account Transfers Corporate Actions API
  slug: postman-upvest-corporate-actions-api
- collection_type: postman
  name: Upvest Investment Account Transfers Direct Debits API
  slug: postman-upvest-direct-debits-api
- collection_type: postman
  name: Upvest Investment Account Transfers Executions API
  slug: postman-upvest-executions-api
- collection_type: postman
  name: Upvest Investment Account Transfers Fee Configurations API
  slug: postman-upvest-fee-configurations-api
- collection_type: postman
  name: Upvest Investment Account Transfers Fees API
  slug: postman-upvest-fees-api
- collection_type: postman
  name: Upvest Investment Account Transfers Files API
  slug: postman-upvest-files-api
- collection_type: postman
  name: Upvest Investment Account Transfers Instrument Prices API
  slug: postman-upvest-instrument-prices-api
- collection_type: postman
  name: Upvest Investment Account Transfers Instruments API
  slug: postman-upvest-instruments-api
- collection_type: postman
  name: Upvest Investment Account Transfers Liquidations API
  slug: postman-upvest-liquidations-api
- collection_type: postman
  name: Upvest Investment Account Transfers Mandates API
  slug: postman-upvest-mandates-api
- collection_type: postman
  name: Upvest Investment Account Transfers Order Cancellations API
  slug: postman-upvest-order-cancellations-api
- collection_type: postman
  name: Upvest Investment Account Transfers Orders API
  slug: postman-upvest-orders-api
- collection_type: postman
  name: Upvest Investment Account Transfers Portfolio Allocations API
  slug: postman-upvest-portfolio-allocations-api
- collection_type: postman
  name: Upvest Investment Account Transfers Portfolio Orders API
  slug: postman-upvest-portfolio-orders-api
- collection_type: postman
  name: Upvest Investment Account Transfers Portfolios API
  slug: postman-upvest-portfolios-api
- collection_type: postman
  name: Upvest Investment Account Transfers Portfolios Rebalancing API
  slug: postman-upvest-portfolios-rebalancing-api
- collection_type: postman
  name: Upvest Investment Account Transfers Positions API
  slug: postman-upvest-positions-api
- collection_type: postman
  name: Upvest Investment Account Transfers Reference Accounts API
  slug: postman-upvest-reference-accounts-api
- collection_type: postman
  name: Upvest Investment Account Transfers Reports API
  slug: postman-upvest-reports-api
- collection_type: postman
  name: Upvest Investment Account Transfers Returns API
  slug: postman-upvest-returns-api
- collection_type: postman
  name: Upvest Investment Account Transfers Savings Plans API
  slug: postman-upvest-savings-plans-api
- collection_type: postman
  name: Upvest Investment Account Transfers Securities Transfers API
  slug: postman-upvest-securities-transfers-api
- collection_type: postman
  name: Upvest Investment Account Transfers Tax Residencies API
  slug: postman-upvest-tax-residencies-api
- collection_type: postman
  name: Upvest Investment Account Transfers Transactions API
  slug: postman-upvest-transactions-api
- collection_type: postman
  name: Upvest Investment Account Transfers Treasury Reports API
  slug: postman-upvest-treasury-reports-api
- collection_type: postman
  name: Upvest Investment Account Transfers User Checks API
  slug: postman-upvest-user-checks-api
- collection_type: postman
  name: Upvest Investment Account Transfers User Identifiers API
  slug: postman-upvest-user-identifiers-api
- collection_type: postman
  name: Upvest Investment Account Transfers Users API
  slug: postman-upvest-users-api
- collection_type: postman
  name: Upvest Investment Account Transfers Valuations API
  slug: postman-upvest-valuations-api
- collection_type: postman
  name: Upvest Investment Account Transfers Webhook Subscriptions API
  slug: postman-upvest-webhook-subscriptions-api
- collection_type: postman
  name: Upvest Investment Account Transfers Withdrawals API
  slug: postman-upvest-withdrawals-api
- collection_type: open
  name: Upvest Investment Account Transfers API
  slug: open-upvest-account-transfers-api
- collection_type: open
  name: Upvest Investment Account Transfers Accounts API
  slug: open-upvest-accounts-api
- collection_type: open
  name: Upvest Investment Account Transfers Authentication API
  slug: open-upvest-authentication-api
- collection_type: open
  name: Upvest Investment Account Transfers Cash Balances API
  slug: open-upvest-cash-balances-api
- collection_type: open
  name: Upvest Investment Account Transfers Corporate Actions API
  slug: open-upvest-corporate-actions-api
- collection_type: open
  name: Upvest Investment Account Transfers Direct Debits API
  slug: open-upvest-direct-debits-api
- collection_type: open
  name: Upvest Investment Account Transfers Executions API
  slug: open-upvest-executions-api
- collection_type: open
  name: Upvest Investment Account Transfers Fee Configurations API
  slug: open-upvest-fee-configurations-api
- collection_type: open
  name: Upvest Investment Account Transfers Fees API
  slug: open-upvest-fees-api
- collection_type: open
  name: Upvest Investment Account Transfers Files API
  slug: open-upvest-files-api
- collection_type: open
  name: Upvest Investment Account Transfers Instrument Prices API
  slug: open-upvest-instrument-prices-api
- collection_type: open
  name: Upvest Investment Account Transfers Instruments API
  slug: open-upvest-instruments-api
- collection_type: open
  name: Upvest Investment API
  slug: open-upvest-investment-api
- collection_type: open
  name: Upvest Investment Account Transfers Liquidations API
  slug: open-upvest-liquidations-api
- collection_type: open
  name: Upvest Investment Account Transfers Mandates API
  slug: open-upvest-mandates-api
- collection_type: open
  name: Upvest Investment Account Transfers Order Cancellations API
  slug: open-upvest-order-cancellations-api
- collection_type: open
  name: Upvest Investment Account Transfers Orders API
  slug: open-upvest-orders-api
- collection_type: open
  name: Upvest Investment Account Transfers Portfolio Allocations API
  slug: open-upvest-portfolio-allocations-api
- collection_type: open
  name: Upvest Investment Account Transfers Portfolio Orders API
  slug: open-upvest-portfolio-orders-api
- collection_type: open
  name: Upvest Investment Account Transfers Portfolios API
  slug: open-upvest-portfolios-api
- collection_type: open
  name: Upvest Investment Account Transfers Portfolios Rebalancing API
  slug: open-upvest-portfolios-rebalancing-api
- collection_type: open
  name: Upvest Investment Account Transfers Positions API
  slug: open-upvest-positions-api
- collection_type: open
  name: Upvest Investment Account Transfers Reference Accounts API
  slug: open-upvest-reference-accounts-api
- collection_type: open
  name: Upvest Investment Account Transfers Reports API
  slug: open-upvest-reports-api
- collection_type: open
  name: Upvest Investment Account Transfers Returns API
  slug: open-upvest-returns-api
- collection_type: open
  name: Upvest Investment Account Transfers Savings Plans API
  slug: open-upvest-savings-plans-api
- collection_type: open
  name: Upvest Investment Account Transfers Securities Transfers API
  slug: open-upvest-securities-transfers-api
- collection_type: open
  name: Upvest Investment Account Transfers Tax Residencies API
  slug: open-upvest-tax-residencies-api
- collection_type: open
  name: Upvest Investment Account Transfers Transactions API
  slug: open-upvest-transactions-api
- collection_type: open
  name: Upvest Investment Account Transfers Treasury Reports API
  slug: open-upvest-treasury-reports-api
- collection_type: open
  name: Upvest Investment Account Transfers User Checks API
  slug: open-upvest-user-checks-api
- collection_type: open
  name: Upvest Investment Account Transfers User Identifiers API
  slug: open-upvest-user-identifiers-api
- collection_type: open
  name: Upvest Investment Account Transfers Users API
  slug: open-upvest-users-api
- collection_type: open
  name: Upvest Investment Account Transfers Valuations API
  slug: open-upvest-valuations-api
- collection_type: open
  name: Upvest Investment Account Transfers Webhook Subscriptions API
  slug: open-upvest-webhook-subscriptions-api
- collection_type: open
  name: Upvest Investment Account Transfers Withdrawals API
  slug: open-upvest-withdrawals-api
common:
- group: commercial
  href: https://artifacts.apis.io/upvest/plans/upvest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upvest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/upvest/rate-limits/upvest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/upvest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/upvest/finops/upvest-finops.yml
  title: ''
  type: FinOps
  url: finops/upvest-finops.yml
- group: other
  href: https://artifacts.apis.io/upvest/capabilities/upvest-capability-edges.yml
  title: Upvest Business Capability Map
  type: CapabilityMap
  url: capabilities/upvest-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/upvestco/httpsignature-proxy/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/upvestco/httpsignature-proxy/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/upvestco/httpsignature-proxy/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/upvest/overview
- group: agent
  href: https://artifacts.apis.io/upvest/agentic-access/upvest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upvest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/upvest/security/upvest-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/upvest-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/upvest/security/upvest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upvest-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/upvest/authentication/upvest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upvest-authentication.yml
- group: auth
  href: https://artifacts.apis.io/upvest/scopes/upvest-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/upvest-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upvest
- group: company
  title: ''
  type: Website
  url: https://upvest.co/
- group: start
  title: ''
  type: Portal
  url: https://upvest.co/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.upvest.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.upvest.co/documentation/guides
- group: company
  title: ''
  type: Blog
  url: https://upvest.co/blog
- group: company
  title: Engineering Blog
  type: Blog
  url: https://engineering.upvest.co/
- group: start
  title: ''
  type: Signup
  url: https://upvest.co/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upvest.co/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upvestco
- group: build
  title: HTTP Signature Proxy CLI
  type: GitHubRepository
  url: https://github.com/upvestco/httpsignature-proxy
- group: build
  title: HTTP Signature Examples
  type: GitHubRepository
  url: https://github.com/upvestco/http-signature-examples
- group: build
  title: Documentation Assets
  type: GitHubRepository
  url: https://github.com/upvestco/documentation_assets
- group: design
  href: https://artifacts.apis.io/upvest/json-ld/upvest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/upvest-context.jsonld
- group: design
  href: https://artifacts.apis.io/upvest/rules/upvest-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/upvest-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/upvest/vocabulary/upvest-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/upvest-vocabulary.yaml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.upvest.co/llms.txt
- group: commercial
  href: https://artifacts.apis.io/upvest/terms/upvest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upvest-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upvest/privacy/upvest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upvest-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upvest/compliance/upvest-compliance.yml
  title: ''
  type: Attestations
  url: compliance/upvest-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/upvest/data-license/upvest-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upvest-data-license.yml
created: '2026-03-24'
description: Upvest is a Berlin-based API-first investment infrastructure provider that enables banks, brokers, and wealth managers to build and launch investment experiences through a single modular API. Founded in 2017, Upvest is a regulated securities institution in Europe and the UK, covering trading, custody, and back-office operations. The platform supports fractional investing, portfolios, savings plans, roundups, and direct debit, enabling clients like Bunq, DKB, N26, Revolut, and Raisin to offer investment products to their customers.
examples:
- key_count: 3
  name: Investment Api Account Create Example
  slug: investment-api-account-create-example
- key_count: 7
  name: Investment Api Account Example
  slug: investment-api-account-example
- key_count: 6
  name: Investment Api Account Return Example
  slug: investment-api-account-return-example
- key_count: 2
  name: Investment Api Account Transfer Create Example
  slug: investment-api-account-transfer-create-example
- key_count: 3
  name: Investment Api Account Transfer Example
  slug: investment-api-account-transfer-example
- key_count: 1
  name: Investment Api Account Update Example
  slug: investment-api-account-update-example
- key_count: 6
  name: Investment Api Address Example
  slug: investment-api-address-example
- key_count: 5
  name: Investment Api Cash Balance Example
  slug: investment-api-cash-balance-example
- key_count: 7
  name: Investment Api Corporate Action Example
  slug: investment-api-corporate-action-example
- key_count: 6
  name: Investment Api Direct Debit Create Example
  slug: investment-api-direct-debit-create-example
- key_count: 9
  name: Investment Api Direct Debit Example
  slug: investment-api-direct-debit-example
- key_count: 3
  name: Investment Api Exchange Example
  slug: investment-api-exchange-example
- key_count: 6
  name: Investment Api Execution Example
  slug: investment-api-execution-example
- key_count: 5
  name: Investment Api Fee Configuration Example
  slug: investment-api-fee-configuration-example
- key_count: 6
  name: Investment Api Fee Example
  slug: investment-api-fee-example
- key_count: 9
  name: Investment Api Instrument Example
  slug: investment-api-instrument-example
- key_count: 5
  name: Investment Api Instrument Price Example
  slug: investment-api-instrument-price-example
- key_count: 1
  name: Investment Api Liquidation Create Example
  slug: investment-api-liquidation-create-example
- key_count: 5
  name: Investment Api Liquidation Example
  slug: investment-api-liquidation-example
- key_count: 5
  name: Investment Api Mandate Example
  slug: investment-api-mandate-example
- key_count: 4
  name: Investment Api Order Cancellation Example
  slug: investment-api-order-cancellation-example
- key_count: 9
  name: Investment Api Order Create Example
  slug: investment-api-order-create-example
- key_count: 14
  name: Investment Api Order Example
  slug: investment-api-order-example
- key_count: 2
  name: Investment Api Portfolio Allocation Create Example
  slug: investment-api-portfolio-allocation-create-example
- key_count: 2
  name: Investment Api Portfolio Allocation Example
  slug: investment-api-portfolio-allocation-example
- key_count: 3
  name: Investment Api Portfolio Create Example
  slug: investment-api-portfolio-create-example
- key_count: 6
  name: Investment Api Portfolio Example
  slug: investment-api-portfolio-example
- key_count: 2
  name: Investment Api Portfolio Order Create Example
  slug: investment-api-portfolio-order-create-example
- key_count: 6
  name: Investment Api Portfolio Order Example
  slug: investment-api-portfolio-order-example
- key_count: 1
  name: Investment Api Portfolio Update Example
  slug: investment-api-portfolio-update-example
- key_count: 8
  name: Investment Api Position Example
  slug: investment-api-position-example
- key_count: 4
  name: Investment Api Rebalancing Execution Example
  slug: investment-api-rebalancing-execution-example
- key_count: 5
  name: Investment Api Reference Account Example
  slug: investment-api-reference-account-example
- key_count: 5
  name: Investment Api Report Example
  slug: investment-api-report-example
- key_count: 6
  name: Investment Api Savings Plan Create Example
  slug: investment-api-savings-plan-create-example
- key_count: 11
  name: Investment Api Savings Plan Example
  slug: investment-api-savings-plan-example
- key_count: 3
  name: Investment Api Savings Plan Update Example
  slug: investment-api-savings-plan-update-example
- key_count: 1
  name: Investment Api Securities Transfer Create Example
  slug: investment-api-securities-transfer-create-example
- key_count: 4
  name: Investment Api Securities Transfer Example
  slug: investment-api-securities-transfer-example
- key_count: 2
  name: Investment Api Tax Residency Create Example
  slug: investment-api-tax-residency-create-example
- key_count: 4
  name: Investment Api Tax Residency Example
  slug: investment-api-tax-residency-example
- key_count: 6
  name: Investment Api Transaction Example
  slug: investment-api-transaction-example
- key_count: 4
  name: Investment Api Treasury Report Example
  slug: investment-api-treasury-report-example
- key_count: 5
  name: Investment Api User Check Example
  slug: investment-api-user-check-example
- key_count: 6
  name: Investment Api User Create Example
  slug: investment-api-user-create-example
- key_count: 10
  name: Investment Api User Example
  slug: investment-api-user-example
- key_count: 2
  name: Investment Api User Identifier Create Example
  slug: investment-api-user-identifier-create-example
- key_count: 4
  name: Investment Api User Identifier Example
  slug: investment-api-user-identifier-example
- key_count: 1
  name: Investment Api User Identifier Update Example
  slug: investment-api-user-identifier-update-example
- key_count: 4
  name: Investment Api User Update Example
  slug: investment-api-user-update-example
- key_count: 5
  name: Investment Api Valuation Example
  slug: investment-api-valuation-example
- key_count: 2
  name: Investment Api Webhook Subscription Create Example
  slug: investment-api-webhook-subscription-create-example
- key_count: 5
  name: Investment Api Webhook Subscription Example
  slug: investment-api-webhook-subscription-example
- key_count: 3
  name: Investment Api Webhook Subscription Update Example
  slug: investment-api-webhook-subscription-update-example
- key_count: 3
  name: Investment Api Withdrawal Create Example
  slug: investment-api-withdrawal-create-example
- key_count: 6
  name: Investment Api Withdrawal Example
  slug: investment-api-withdrawal-example
- key_count: 9
  name: Upvest Order Example
  slug: upvest-order-example
- key_count: 1
  name: Upvest Webhook Event Example
  slug: upvest-webhook-event-example
features:
- description: Enable customers to invest in stocks and ETFs starting at 1 EUR with fractional share support.
  name: Fractional Investing
- description: Build customized portfolios of stocks, ETFs, and upcoming crypto assets with automated rebalancing.
  name: Portfolio Management
- description: Configure recurring automated investment plans with direct debit integration.
  name: Savings Plans
- description: Micro-investing through spending-based roundups that automatically invest spare change.
  name: Roundups
- description: Enable customers to open investment accounts in seconds through the API.
  name: Instant Account Creation
- description: Regulated custody services with digital reports and securities safeguarding.
  name: Custody Management
- description: Track and manage cash balances across multiple currencies with virtual bank accounts.
  name: Multi-Currency Cash Management
- description: Automated tax wrapper support including ISA, tax exemptions, and compliance reporting.
  name: Tax and Compliance
- description: Real-time asynchronous event notifications for orders, payments, accounts, and compliance events.
  name: Webhook Events
- description: Full-featured sandbox at sandbox.upvest.co for testing with simulated bank transactions.
  name: Sandbox Environment
finops:
- has_sources: false
  method: generated
  name: Upvest Finops
  primary_unit: request
  service_category: API
  slug: upvest-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upvest.png
integrations:
- description: Localhost proxy for handling HTTP request signing required by the Upvest Investment API.
  name: HTTP Signature Proxy
- description: Automated recurring payment integration for savings plans and top-ups.
  name: Direct Debit
- description: Event-driven integration pattern via Upvest webhook subscriptions for real-time processing.
  name: Webhook Integration
- description: Client credentials flow for API authentication and token management.
  name: OAuth 2.0
json_schemas:
- name: AccountCreate
  property_count: 3
  slug: investment-api-account-create
- name: AccountReturn
  property_count: 6
  slug: investment-api-account-return
- name: Account
  property_count: 7
  slug: investment-api-account
- name: AccountTransferCreate
  property_count: 2
  slug: investment-api-account-transfer-create
- name: AccountTransfer
  property_count: 3
  slug: investment-api-account-transfer
- name: AccountUpdate
  property_count: 1
  slug: investment-api-account-update
- name: Address
  property_count: 6
  slug: investment-api-address
- name: CashBalance
  property_count: 5
  slug: investment-api-cash-balance
- name: CorporateAction
  property_count: 7
  slug: investment-api-corporate-action
- name: DirectDebitCreate
  property_count: 6
  slug: investment-api-direct-debit-create
- name: DirectDebit
  property_count: 9
  slug: investment-api-direct-debit
- name: Exchange
  property_count: 3
  slug: investment-api-exchange
- name: Execution
  property_count: 6
  slug: investment-api-execution
- name: FeeConfiguration
  property_count: 5
  slug: investment-api-fee-configuration
- name: Fee
  property_count: 6
  slug: investment-api-fee
- name: InstrumentPrice
  property_count: 5
  slug: investment-api-instrument-price
- name: Instrument
  property_count: 9
  slug: investment-api-instrument
- name: LiquidationCreate
  property_count: 1
  slug: investment-api-liquidation-create
- name: Liquidation
  property_count: 5
  slug: investment-api-liquidation
- name: Mandate
  property_count: 5
  slug: investment-api-mandate
- name: OrderCancellation
  property_count: 4
  slug: investment-api-order-cancellation
- name: OrderCreate
  property_count: 9
  slug: investment-api-order-create
- name: Order
  property_count: 14
  slug: investment-api-order
- name: PortfolioAllocationCreate
  property_count: 2
  slug: investment-api-portfolio-allocation-create
- name: PortfolioAllocation
  property_count: 2
  slug: investment-api-portfolio-allocation
- name: PortfolioCreate
  property_count: 3
  slug: investment-api-portfolio-create
- name: PortfolioOrderCreate
  property_count: 2
  slug: investment-api-portfolio-order-create
- name: PortfolioOrder
  property_count: 6
  slug: investment-api-portfolio-order
- name: Portfolio
  property_count: 6
  slug: investment-api-portfolio
- name: PortfolioUpdate
  property_count: 1
  slug: investment-api-portfolio-update
- name: Position
  property_count: 8
  slug: investment-api-position
- name: RebalancingExecution
  property_count: 4
  slug: investment-api-rebalancing-execution
- name: ReferenceAccount
  property_count: 5
  slug: investment-api-reference-account
- name: Report
  property_count: 5
  slug: investment-api-report
- name: SavingsPlanCreate
  property_count: 6
  slug: investment-api-savings-plan-create
- name: SavingsPlan
  property_count: 11
  slug: investment-api-savings-plan
- name: SavingsPlanUpdate
  property_count: 3
  slug: investment-api-savings-plan-update
- name: SecuritiesTransferCreate
  property_count: 1
  slug: investment-api-securities-transfer-create
- name: SecuritiesTransfer
  property_count: 4
  slug: investment-api-securities-transfer
- name: TaxResidencyCreate
  property_count: 2
  slug: investment-api-tax-residency-create
- name: TaxResidency
  property_count: 4
  slug: investment-api-tax-residency
- name: Transaction
  property_count: 6
  slug: investment-api-transaction
- name: TreasuryReport
  property_count: 4
  slug: investment-api-treasury-report
- name: UserCheck
  property_count: 5
  slug: investment-api-user-check
- name: UserCreate
  property_count: 6
  slug: investment-api-user-create
- name: UserIdentifierCreate
  property_count: 2
  slug: investment-api-user-identifier-create
- name: UserIdentifier
  property_count: 4
  slug: investment-api-user-identifier
- name: UserIdentifierUpdate
  property_count: 1
  slug: investment-api-user-identifier-update
- name: User
  property_count: 10
  slug: investment-api-user
- name: UserUpdate
  property_count: 4
  slug: investment-api-user-update
- name: Valuation
  property_count: 5
  slug: investment-api-valuation
- name: WebhookSubscriptionCreate
  property_count: 2
  slug: investment-api-webhook-subscription-create
- name: WebhookSubscription
  property_count: 5
  slug: investment-api-webhook-subscription
- name: WebhookSubscriptionUpdate
  property_count: 3
  slug: investment-api-webhook-subscription-update
- name: WithdrawalCreate
  property_count: 3
  slug: investment-api-withdrawal-create
- name: Withdrawal
  property_count: 6
  slug: investment-api-withdrawal
- name: Upvest Order
  property_count: 9
  slug: upvest-order
- name: Upvest Webhook Event
  property_count: 1
  slug: upvest-webhook-event
json_structures:
- name: Investment Api Account Create Structure
  property_count: 3
  slug: investment-api-account-create-structure
- name: Investment Api Account Return Structure
  property_count: 6
  slug: investment-api-account-return-structure
- name: Investment Api Account Structure
  property_count: 7
  slug: investment-api-account-structure
- name: Investment Api Account Transfer Create Structure
  property_count: 2
  slug: investment-api-account-transfer-create-structure
- name: Investment Api Account Transfer Structure
  property_count: 3
  slug: investment-api-account-transfer-structure
- name: Investment Api Account Update Structure
  property_count: 1
  slug: investment-api-account-update-structure
- name: Investment Api Address Structure
  property_count: 6
  slug: investment-api-address-structure
- name: Investment Api Cash Balance Structure
  property_count: 5
  slug: investment-api-cash-balance-structure
- name: Investment Api Corporate Action Structure
  property_count: 7
  slug: investment-api-corporate-action-structure
- name: Investment Api Direct Debit Create Structure
  property_count: 6
  slug: investment-api-direct-debit-create-structure
- name: Investment Api Direct Debit Structure
  property_count: 9
  slug: investment-api-direct-debit-structure
- name: Investment Api Exchange Structure
  property_count: 3
  slug: investment-api-exchange-structure
- name: Investment Api Execution Structure
  property_count: 6
  slug: investment-api-execution-structure
- name: Investment Api Fee Configuration Structure
  property_count: 5
  slug: investment-api-fee-configuration-structure
- name: Investment Api Fee Structure
  property_count: 6
  slug: investment-api-fee-structure
- name: Investment Api Instrument Price Structure
  property_count: 5
  slug: investment-api-instrument-price-structure
- name: Investment Api Instrument Structure
  property_count: 9
  slug: investment-api-instrument-structure
- name: Investment Api Liquidation Create Structure
  property_count: 1
  slug: investment-api-liquidation-create-structure
- name: Investment Api Liquidation Structure
  property_count: 5
  slug: investment-api-liquidation-structure
- name: Investment Api Mandate Structure
  property_count: 5
  slug: investment-api-mandate-structure
- name: Investment Api Order Cancellation Structure
  property_count: 4
  slug: investment-api-order-cancellation-structure
- name: Investment Api Order Create Structure
  property_count: 9
  slug: investment-api-order-create-structure
- name: Investment Api Order Structure
  property_count: 14
  slug: investment-api-order-structure
- name: Investment Api Portfolio Allocation Create Structure
  property_count: 2
  slug: investment-api-portfolio-allocation-create-structure
- name: Investment Api Portfolio Allocation Structure
  property_count: 2
  slug: investment-api-portfolio-allocation-structure
- name: Investment Api Portfolio Create Structure
  property_count: 3
  slug: investment-api-portfolio-create-structure
- name: Investment Api Portfolio Order Create Structure
  property_count: 2
  slug: investment-api-portfolio-order-create-structure
- name: Investment Api Portfolio Order Structure
  property_count: 6
  slug: investment-api-portfolio-order-structure
- name: Investment Api Portfolio Structure
  property_count: 6
  slug: investment-api-portfolio-structure
- name: Investment Api Portfolio Update Structure
  property_count: 1
  slug: investment-api-portfolio-update-structure
- name: Investment Api Position Structure
  property_count: 8
  slug: investment-api-position-structure
- name: Investment Api Rebalancing Execution Structure
  property_count: 4
  slug: investment-api-rebalancing-execution-structure
- name: Investment Api Reference Account Structure
  property_count: 5
  slug: investment-api-reference-account-structure
- name: Investment Api Report Structure
  property_count: 5
  slug: investment-api-report-structure
- name: Investment Api Savings Plan Create Structure
  property_count: 6
  slug: investment-api-savings-plan-create-structure
- name: Investment Api Savings Plan Structure
  property_count: 11
  slug: investment-api-savings-plan-structure
- name: Investment Api Savings Plan Update Structure
  property_count: 3
  slug: investment-api-savings-plan-update-structure
- name: Investment Api Securities Transfer Create Structure
  property_count: 1
  slug: investment-api-securities-transfer-create-structure
- name: Investment Api Securities Transfer Structure
  property_count: 4
  slug: investment-api-securities-transfer-structure
- name: Investment Api Tax Residency Create Structure
  property_count: 2
  slug: investment-api-tax-residency-create-structure
- name: Investment Api Tax Residency Structure
  property_count: 4
  slug: investment-api-tax-residency-structure
- name: Investment Api Transaction Structure
  property_count: 6
  slug: investment-api-transaction-structure
- name: Investment Api Treasury Report Structure
  property_count: 4
  slug: investment-api-treasury-report-structure
- name: Investment Api User Check Structure
  property_count: 5
  slug: investment-api-user-check-structure
- name: Investment Api User Create Structure
  property_count: 6
  slug: investment-api-user-create-structure
- name: Investment Api User Identifier Create Structure
  property_count: 2
  slug: investment-api-user-identifier-create-structure
- name: Investment Api User Identifier Structure
  property_count: 4
  slug: investment-api-user-identifier-structure
- name: Investment Api User Identifier Update Structure
  property_count: 1
  slug: investment-api-user-identifier-update-structure
- name: Investment Api User Structure
  property_count: 10
  slug: investment-api-user-structure
- name: Investment Api User Update Structure
  property_count: 4
  slug: investment-api-user-update-structure
- name: Investment Api Valuation Structure
  property_count: 5
  slug: investment-api-valuation-structure
- name: Investment Api Webhook Subscription Create Structure
  property_count: 2
  slug: investment-api-webhook-subscription-create-structure
- name: Investment Api Webhook Subscription Structure
  property_count: 5
  slug: investment-api-webhook-subscription-structure
- name: Investment Api Webhook Subscription Update Structure
  property_count: 3
  slug: investment-api-webhook-subscription-update-structure
- name: Investment Api Withdrawal Create Structure
  property_count: 3
  slug: investment-api-withdrawal-create-structure
- name: Investment Api Withdrawal Structure
  property_count: 6
  slug: investment-api-withdrawal-structure
- name: Upvest Order Structure
  property_count: 9
  slug: upvest-order-structure
- name: Upvest Webhook Event Structure
  property_count: 1
  slug: upvest-webhook-event-structure
jsonld:
- class_count: 63
  name: Upvest Context
  property_count: 68
  slug: upvest-context
layout: provider
modified: '2026-05-19'
name: Upvest
nav: Providers
network: true
overview: 'Upvest publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Account Transfers API, Accounts API, Authentication API, and 32 more. Tagged areas include Banking Infrastructure, Fintech, Investment, Securities, and Fractional Investing.


  The Upvest catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Upvest''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, signup flow, and 28 more developer resources.'
plans:
- name: Upvest Plans Pricing
  plan_count: 3
  slug: upvest-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Upvest Rate Limits
  slug: upvest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Upvest — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: upvest-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Upvest — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: upvest-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Upvest API Rules
  rule_count: 45
  severity_counts:
    error: 17
    hint: 0
    info: 3
    warn: 25
  slug: upvest-spectral-rules
scopes:
- name: Upvest Scopes
  scope_count: 18
  slug: upvest-scopes
  summary_line: 18 scopes · clientCredentials
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 20.6
      score: 35.8
      weight: 0.15
    - against: base
      contribution: -2.73
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.12
  coverage:
    artifact_dirs: 32
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 27.3
    contract_quality: 79.4
    developer_ergonomics: 45.3
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  open_source:
    applies: true
    score: 25.0
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/upvest/upvest-2026-06-20T200511.png
security:
- kind: authentication
  name: Upvest Authentication
  slug: upvest-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Upvest Domain Security
  slug: upvest-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Upvest Trust Center
  slug: upvest-trust-center
  summary_line: ISO 27001, ISO 27017, PCI DSS, GDPR, FIPS 140
slug: upvest
tags:
- Banking Infrastructure
- Fintech
- Investment
- Securities
- Fractional Investing
- Custody
- Wealth Management
use_cases:
- description: Banks and fintechs embedding fractional stock and ETF trading into existing financial products.
  name: Embedded Brokerage
- description: Wealth managers building automated portfolio and savings plan products for retail clients.
  name: Digital Wealth Management
- description: Neobanks adding investment capabilities to checking and savings account offerings.
  name: Neobank Investment Features
- description: Third-party platforms building fully branded investment experiences using Upvest infrastructure.
  name: White-Label Investment Platform
- description: Platforms enabling micro-investing by rounding up purchases and investing the difference.
  name: Roundup Investing
website: https://upvest.co/
---
