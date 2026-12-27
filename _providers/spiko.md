---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Spiko Agentic Access
  operation_count: 107
  slug: spiko-agentic-access
  summary_line: 107 operations · 36 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Account transactions API from Spiko — 2 operation(s) for account transactions.
  name: Spiko Account transactions API
  phrasing_intents:
  - id: accountTransactions.getAccountTransactions
    intent: Get an account's unified transaction history
    question: How do I show an investor the full deposit, withdrawal and transfer history of an account?
  - id: getAccountTransactions
    intent: List an account's transactions
    question: Can I search an account's transaction history by keyword?
  phrasing_ops: 2
  slug: spiko-account-transactions-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Accounting positions API from Spiko — 5 operation(s) for accounting positions.
  name: Spiko Accounting positions API
  phrasing_intents:
  - id: accountingPositions.getAccountingPositionsHistory
    intent: Get an investor's daily accounting positions
    question: What were an investor's holdings, subscriptions and redemptions in a share class day by day?
  - id: accountingPositions.downloadAccountStatement
    intent: Download an investor account statement as PDF
    question: Can I download an investor account statement for a share class between two dates?
  - id: accountingPositions.getInvestorAccountingPositionsHistory
    intent: Get an investor's accounting positions midnight to midnight
    question: What positions does an investor hold as of midnight each day?
  - id: getAccountingPositionsAccountHistory
    intent: Get midnight-to-midnight accounting positions for an account
    question: What were the holdings and yields for an account each day?
  - id: getAccountingPositionsAccountStatement
    intent: Download an account statement for a share class
    question: Can I download an account statement for a share class?
  phrasing_ops: 5
  slug: spiko-accounting-positions-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Accounts API from Spiko — 7 operation(s) for accounts.
  name: Spiko Accounts API
  phrasing_intents:
  - id: accounts.createAccount
    intent: Create an account (v0)
    question: How do I create a new account for an investor?
  - id: accounts.getAccounts
    intent: List an investor's accounts (v0)
    question: Which accounts does an investor have for deposits and withdrawals?
  - id: accounts.addAccountLine
    intent: Add a share class to an account (v0)
    question: How do I let an investor subscribe to a share class in an account?
  - id: accounts.getAccount
    intent: Get an account (v0)
    question: Who owns a v0 account and what's its status?
  - id: accounts.getDepositInstructions
    intent: Get deposit instructions for an account (v0)
    question: What bank details do I send investors to deposit into a v0 account?
  - id: postAccounts
    intent: Create an account (legacy)
    question: How do I create an account through the legacy /accounts/ endpoint?
  - id: getAccounts
    intent: List an investor's accounts (legacy)
    question: Which accounts does an investor have in the legacy endpoint?
  - id: getAccountsByAccountId
    intent: Get an account (legacy)
    question: Who owns a specific account in the legacy endpoint?
  phrasing_ops: 9
  slug: spiko-accounts-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Bank accounts API from Spiko — 5 operation(s) for bank accounts.
  name: Spiko Bank accounts API
  phrasing_intents:
  - id: bankAccounts.addBankAccount
    intent: Add a bank account for an investor
    question: How do I add a new bank account to an investor's profile?
  - id: bankAccounts.getBankAccounts
    intent: List an investor's bank accounts
    question: Which bank accounts does an investor hold in a given currency?
  - id: bankAccounts.getBankAccount
    intent: Get a bank account
    question: What IBAN and BIC does a specific bank account have?
  - id: bankAccounts.archiveBankAccount
    intent: Archive a bank account
    question: Can I archive a bank account so it can't be used for new transactions?
  - id: bankAccounts.uploadBankAccountProofDocument
    intent: Resubmit proof for an invalidated bank account
    question: How do I fix a bank account that failed verification?
  - id: bankAccounts.getBankAccountById
    intent: Look up a bank account's currency, IBAN and BIC
    question: What currency, IBAN and BIC are registered for a bank account I have the UUID of?
  - id: getBankAccounts
    intent: List an investor's bank accounts
    question: Which bank accounts does an investor have?
  phrasing_ops: 7
  slug: spiko-bank-accounts-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Deposit orders API from Spiko — 8 operation(s) for deposit orders.
  name: Spiko Deposit orders API
  phrasing_intents:
  - id: depositOrders.createDepositOrder
    intent: Place a deposit order
    question: How do I place a deposit order for an investor?
  - id: depositOrders.getDepositOrders
    intent: List deposit orders made by an investor
    question: Which deposit orders has an investor placed?
  - id: depositOrders.getDepositOrder
    intent: Get a deposit order
    question: What is the status of a deposit order?
  - id: depositOrders.getAllDistributorDepositOrders
    intent: List all deposit orders
    question: Which deposit orders have been placed across the distributor?
  - id: depositOrders.cancelDepositOrder
    intent: Cancel a deposit order
    question: Can I cancel a deposit order before it is funded?
  - id: postDepositOrders
    intent: Create a deposit order and get wire instructions
    question: How do I send money to fund a deposit on a share class that doesn't have a per-investor IBAN?
  - id: getDepositOrders
    intent: List an investor's deposit orders by status
    question: Can I list only an investor's pending or cancelled deposit orders?
  - id: postDepositOrdersByDepositOrderIdCancel
    intent: Cancel a pending deposit order
    question: Can I cancel a deposit order that is still pending?
  phrasing_ops: 10
  slug: spiko-deposit-orders-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Distributor investor contracts API from Spiko — 4 operation(s) for distributor investor contracts.
  name: Spiko Distributor investor contracts API
  phrasing_intents:
  - id: distributorInvestorContracts.getDistributorInvestorContract
    intent: Get a distributor investor contract
    question: What share class and annual fee does a distributor investor contract have?
  - id: distributorInvestorContracts.getDistributorInvestorContractOfInvestorAndShareClass
    intent: Get a distributor contract for an investor
    question: Which distributor contract does a given investor have for a share class?
  - id: distributorInvestorContracts.createDistributorInvestorContract
    intent: Create a distributor investor contract
    question: How do I set up a distributor contract for an investor?
  - id: distributorInvestorContracts.updateDistributorInvestorContractFee
    intent: Change a distributor investor contract's fee
    question: How do I raise the annual fee on an existing distributor contract?
  - id: distributorInvestorContracts.getPaidFees
    intent: List fees paid on a distributor contract
    question: How much has a distributor investor contract paid in fees?
  phrasing_ops: 5
  slug: spiko-distributor-investor-contracts-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Distributors API from Spiko — 2 operation(s) for distributors.
  name: Spiko Distributors API
  phrasing_intents:
  - id: distributors.getDefaultDistributor
    intent: Get my distributor account
    question: Which distributor account do my client credentials belong to?
  - id: distributors.getAllAllowedShareClasses
    intent: List share classes I can use
    question: Which share classes can my distributor subscribe to?
  phrasing_ops: 2
  slug: spiko-distributors-api
- baseURL: https://public-api.spiko.io/v0
  baseurl_source: declared
  description: The Exchange Rates API from Spiko — 2 operation(s) for exchange rates.
  name: Spiko Exchange Rates API
  phrasing_intents:
  - id: GetExchangeRateByID
    intent: Get an exchange rate by ID
    question: Can I look up one exchange rate by its ID?
  - id: GetLatestExchangeRate
    intent: Get the latest exchange rate for a fund
    question: What is the most recent exchange rate for a fund in a given currency?
  phrasing_ops: 2
  slug: spiko-exchange-rates-api
- baseURL: https://public-api.spiko.io/v0
  baseurl_source: declared
  description: The Fund Assets API from Spiko — 1 operation(s) for fund assets.
  name: Spiko Fund Assets API
  phrasing_intents:
  - id: GetAllFundAssets
    intent: Get a fund's assets and valuation
    question: What assets does a fund hold on a given valuation day?
  phrasing_ops: 1
  slug: spiko-fund-assets-api
- baseURL: https://public-api.spiko.io/v0
  baseurl_source: declared
  conformant_ops: 2
  description: The Funds API from Spiko — 2 operation(s) for funds.
  name: Spiko Funds API
  phrasing_intents:
  - id: GetFund
    intent: Get one fund
    question: What is the current yield and portfolio of a fund?
  - id: GetAllFunds
    intent: List all funds
    question: Which funds does Spiko offer?
  phrasing_ops: 2
  slug: spiko-funds-api
- baseURL: https://public-api.spiko.io/v0
  baseurl_source: declared
  description: The Index Values API from Spiko — 2 operation(s) for index values.
  name: Spiko Index Values API
  phrasing_intents:
  - id: GetIndexValues
    intent: Get a share class's index values
    question: What were the index values for SPKCC on a given day?
  - id: GetSPKCCChartData
    intent: Get SPKCC index values with allocation
    question: Can I get SPKCC index values with allocation data?
  phrasing_ops: 2
  slug: spiko-index-values-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Investor Documents API from Spiko — 2 operation(s) for investor documents.
  name: Spiko Investor Documents API
  phrasing_intents:
  - id: investorDocuments.getInvestorDocuments
    intent: List an investor's documents
    question: What documents have been uploaded for a particular investor?
  - id: investorDocuments.uploadInvestorDocument
    intent: Upload an investor document
    question: How do I upload an official ID or proof of address for an investor?
  - id: investorDocuments.downloadInvestorDocument
    intent: Download an investor document
    question: How do I download a specific investor document?
  phrasing_ops: 3
  slug: spiko-investor-documents-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Investor tokens API from Spiko — 1 operation(s) for investor tokens.
  name: Spiko Investor tokens API
  phrasing_intents:
  - id: investorTokens.createInvestorToken
    intent: Mint a short-lived JWT for an investor
    question: How does a distributor give an investor a single-use JWT to place orders?
  phrasing_ops: 1
  slug: spiko-investor-tokens-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Investors API from Spiko — 5 operation(s) for investors.
  name: Spiko Investors API
  phrasing_intents:
  - id: investors.createInvestorV1
    intent: Create an investor with the v1 API
    question: How do I register a new investor with the v1 endpoint?
  - id: investors.createInvestor
    intent: Create an investor (deprecated v0)
    question: Can I still register investors with the deprecated v0 create endpoint?
  - id: investors.getAllInvestors
    intent: List investors (v0)
    question: Which investors are linked to my distributor?
  - id: investors.getInvestor
    intent: Get an investor (v0)
    question: What are the details of one investor linked to my distributor?
  - id: investors.updateInvestor
    intent: Update an investor (v0)
    question: Can I change an existing investor's address with the v0 update?
  - id: getInvestorsMe
    intent: Get my investor profile
    question: What info is stored for the investor I'm signed in as?
  - id: investors.getInvestors
    intent: List all investors' info
    question: Can I get info about every investor in the system?
  phrasing_ops: 7
  slug: spiko-investors-api
- baseURL: https://public-api.spiko.io/v0
  baseurl_source: declared
  description: The Net Asset Values API from Spiko — 3 operation(s) for net asset values.
  name: Spiko Net Asset Values API
  phrasing_intents:
  - id: GetNetAssetValue
    intent: Get a net asset value for a day
    question: What was the net asset value of a share class on a specific day?
  - id: GetNetAssetValues
    intent: Get a series of net asset values
    question: Can I get a fund's net asset values over a range of days?
  - id: GetLatestNetAssetValue
    intent: Get the most recent net asset value
    question: What is the latest net asset value for a share class?
  phrasing_ops: 3
  slug: spiko-net-asset-values-api
- baseURL: https://investor-api.spiko.io/v1
  baseurl_source: contract
  description: The Portfolio API from Spiko — 2 operation(s) for portfolio.
  name: Spiko Portfolio API
  phrasing_intents:
  - id: portfolio.getPortfolio
    intent: Get an investor's portfolio
    question: What holdings and balances does an investor hold across all accounts?
  - id: portfolio.getPortfolioTotals
    intent: Get an investor's portfolio totals
    question: What is the total portfolio value of an investor converted to one currency?
  phrasing_ops: 2
  slug: spiko-portfolio-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Portfolios API from Spiko — 1 operation(s) for portfolios.
  name: Spiko Portfolios API
  phrasing_intents:
  - id: portfolios.getPortfolio
    intent: Get an investor's portfolio
    question: What is the current value and allocation of an investor's portfolio?
  phrasing_ops: 1
  slug: spiko-portfolios-api
- baseURL: https://investor-api.spiko.io/v1
  baseurl_source: contract
  description: The Redemption Orders (deprecated) API from Spiko — 3 operation(s) for redemption orders (deprecated).
  name: Spiko Redemption Orders (deprecated) API
  phrasing_intents:
  - id: redemptionOrders.createRedemptionOrder
    intent: Place a redemption order
    question: How do I redeem shares from my account?
  - id: redemptionOrders.getRedemptionOrders
    intent: List redemption orders
    question: What redemption orders have I placed?
  - id: redemptionOrders.createInstantRedemptionOrder
    intent: Place an instant redemption order
    question: Can I redeem shares and get the money instantly?
  - id: redemptionOrders.getRedemptionOrder
    intent: Get a redemption order
    question: What is the status of one redemption order?
  phrasing_ops: 4
  slug: spiko-redemption-orders-deprecated-api
- baseURL: https://public-api.spiko.io/v0
  baseurl_source: declared
  conformant_ops: 0
  description: The Share Classes API from Spiko — 5 operation(s) for share classes.
  name: Spiko Share Classes API
  phrasing_intents:
  - id: GetAllShareClasses
    intent: List all share classes
    question: Which share classes does Spiko offer?
  - id: GetShareClass
    intent: Get one share class
    question: What are the details of a specific share class?
  - id: GetShareClassYield
    intent: Get a share class's yield
    question: What is the current yield of a share class?
  - id: GetShareClassTotals
    intent: Get a share class's totals
    question: What are the total units and NAV of a share class?
  - id: GetShareClassTotalsFromDay
    intent: Get share class totals from a day
    question: How have a share class's totals changed since a given day?
  phrasing_ops: 5
  slug: spiko-share-classes-api
- baseURL: https://investor-api.spiko.io/v1
  baseurl_source: contract
  description: The Subscription Orders (deprecated) API from Spiko — 3 operation(s) for subscription orders (deprecated).
  name: Spiko Subscription Orders (deprecated) API
  phrasing_intents:
  - id: subscriptionOrders.createSubscriptionOrder
    intent: Subscribe an investor by bank transfer
    question: How do I subscribe an investor's account by bank transfer?
  - id: subscriptionOrders.getSubscriptionOrders
    intent: List an investor's subscription orders
    question: Which subscription orders has an investor placed?
  - id: subscriptionOrders.createSubscriptionOrderByDirectDebit
    intent: Subscribe an investor by SEPA direct debit
    question: Can I collect an investor's subscription by SEPA direct debit?
  - id: subscriptionOrders.getSubscriptionOrder
    intent: Get a subscription order
    question: What are the details of one subscription order?
  phrasing_ops: 4
  slug: spiko-subscription-orders-deprecated-api
- baseURL: https://investor-api.spiko.io/v1
  baseurl_source: contract
  description: The Transfer Orders API from Spiko — 2 operation(s) for transfer orders.
  name: Spiko Transfer Orders API
  phrasing_intents:
  - id: transferOrders.createTransferOrder
    intent: Transfer shares between an investor's accounts
    question: How do I move shares from one of my accounts to another?
  - id: transferOrders.getTransferOrders
    intent: List an investor's transfer orders
    question: Which transfers has an investor requested between their own accounts?
  - id: transferOrders.getTransferOrder
    intent: Get a transfer order
    question: What is the status of a specific transfer order?
  phrasing_ops: 3
  slug: spiko-transfer-orders-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Users API from Spiko — 6 operation(s) for users.
  name: Spiko Users API
  phrasing_intents:
  - id: users.createInvestorInvitation
    intent: Invite a user to an investor account
    question: How do I add a new admin to my investor account?
  - id: users.getUsersOfInvestor
    intent: List users of an investor
    question: Who are the admins, managers and viewers of my investor account?
  - id: users.getPendingInvitationsOfInvestor
    intent: List pending invitations to an investor
    question: Which invitations to my investor account are still waiting to be accepted?
  - id: users.getInvitationOfInvestor
    intent: Get a pending invitation to an investor
    question: What is the status of a specific invitation to my investor account?
  - id: users.unlinkUser
    intent: Remove a user from an investor account
    question: How do I remove someone from my investor account?
  - id: users.deleteInvitation
    intent: Delete a pending invitation to an investor
    question: How do I cancel an invitation to my investor account that hasn't been accepted?
  - id: users.resendInvitation
    intent: Resend a pending invitation to an investor
    question: How do I send the invitation email again to someone who hasn't accepted?
  phrasing_ops: 7
  slug: spiko-users-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Wallets API from Spiko — 1 operation(s) for wallets.
  name: Spiko Wallets API
  phrasing_intents:
  - id: wallets.getWallet
    intent: Get a distributor wallet
    question: How do I look up a distributor wallet by ID?
  phrasing_ops: 1
  slug: spiko-wallets-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Webhook Configurations API from Spiko — 5 operation(s) for webhook configurations.
  name: Spiko Webhook Configurations API
  phrasing_intents:
  - id: webhookConfigurations.createWebhookConfiguration
    intent: Register a webhook endpoint
    question: How do I receive Spiko events at my own endpoint?
  - id: webhookConfigurations.listWebhookConfigurations
    intent: List webhook configurations
    question: Which webhook endpoints are registered for my distributor?
  - id: webhookConfigurations.updateWebhookConfiguration
    intent: Change a webhook's URL or topics
    question: Can I change the URL or topics of an existing webhook?
  - id: webhookConfigurations.disableWebhookConfiguration
    intent: Disable a webhook
    question: How do I stop events being delivered to a webhook?
  - id: webhookConfigurations.enableWebhookConfiguration
    intent: Re-enable a webhook
    question: Can I turn a disabled webhook back on?
  - id: webhookConfigurations.rotateWebhookSigningSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  phrasing_ops: 6
  slug: spiko-webhook-configurations-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Webhook Events API from Spiko — 1 operation(s) for webhook events.
  name: Spiko Webhook Events API
  phrasing_intents:
  - id: webhookEvents.listWebhookEvents
    intent: Poll distributor webhook events
    question: How do I fetch distributor webhook events after a given sequence number?
  phrasing_ops: 1
  slug: spiko-webhook-events-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Withdrawal orders API from Spiko — 7 operation(s) for withdrawal orders.
  name: Spiko Withdrawal orders API
  phrasing_intents:
  - id: withdrawalOrders.createWithdrawalOrder
    intent: Place a withdrawal order
    question: How do I withdraw a specific amount of money from an investor's account?
  - id: withdrawalOrders.getWithdrawalOrders
    intent: List an investor's withdrawal orders
    question: Which redemption orders have I placed on my fund shares?
  - id: withdrawalOrders.getWithdrawalOrder
    intent: Get one withdrawal order
    question: What is the status of a specific withdrawal order?
  - id: withdrawalOrders.getAllDistributorWithdrawalOrders
    intent: List all distributor withdrawal orders
    question: Which withdrawal orders have been placed by a distributor?
  - id: withdrawalOrders.cancelWithdrawalOrder
    intent: Cancel a pending withdrawal order
    question: How do I cancel a withdrawal order that hasn't executed yet?
  - id: postWithdrawalOrders
    intent: Place a withdrawal order (legacy)
    question: Can I create a withdrawal order through the older /withdrawal-orders path?
  - id: getWithdrawalOrders
    intent: List an investor's withdrawal orders (legacy)
    question: Can I get an investor's withdrawal orders through the older /withdrawal-orders path?
  - id: postWithdrawalOrdersByWithdrawalOrderIdCancel
    intent: Cancel a pending withdrawal order (legacy)
    question: Can I cancel a pending withdrawal order through the older /withdrawal-orders path?
  phrasing_ops: 9
  slug: spiko-withdrawal-orders-api
- baseURL: https://distributor-api.spiko.io
  baseurl_source: contract
  description: The Yields API from Spiko — 3 operation(s) for yields.
  name: Spiko Yields API
  phrasing_intents:
  - id: yields.getYieldHistory
    intent: List daily yields for an investor
    question: How much yield has an investor earned each day in a share class?
  - id: yields.getYield
    intent: Get one daily yield
    question: How do I look up a single daily yield by its id?
  - id: getYieldsHistory
    intent: List daily yields for an account
    question: What daily yields did an account earn in a share class?
  phrasing_ops: 3
  slug: spiko-yields-api
artifact_total: 65
asyncapis:
- description: ''
  name: Spiko Distributor Webhooks
  slug: spiko-distributor-webhooks
collections:
- collection_type: open
  name: Spiko Distributor Account transactions API
  slug: open-spiko-account-transactions-api
- collection_type: open
  name: Spiko Distributor Account transactions Accounting positions API
  slug: open-spiko-accounting-positions-api
- collection_type: open
  name: Spiko Distributor Account transactions Accounts API
  slug: open-spiko-accounts-api
- collection_type: open
  name: Spiko Distributor Account transactions Bank accounts API
  slug: open-spiko-bank-accounts-api
- collection_type: open
  name: Spiko Distributor Account transactions Deposit orders API
  slug: open-spiko-deposit-orders-api
- collection_type: open
  name: Spiko Distributor Account transactions Distributor investor contracts API
  slug: open-spiko-distributor-investor-contracts-api
- collection_type: open
  name: Spiko Distributor Account transactions Distributors API
  slug: open-spiko-distributors-api
- collection_type: open
  name: Spiko Distributor Account transactions Exchange Rates API
  slug: open-spiko-exchange-rates-api
- collection_type: open
  name: Spiko Distributor Account transactions Fund Assets API
  slug: open-spiko-fund-assets-api
- collection_type: open
  name: Spiko Distributor Account transactions Funds API
  slug: open-spiko-funds-api
- collection_type: open
  name: Spiko Distributor Account transactions Index Values API
  slug: open-spiko-index-values-api
- collection_type: open
  name: Spiko Distributor Account transactions Investor Documents API
  slug: open-spiko-investor-documents-api
- collection_type: open
  name: Spiko Distributor Account transactions Investor tokens API
  slug: open-spiko-investor-tokens-api
- collection_type: open
  name: Spiko Distributor Account transactions Investors API
  slug: open-spiko-investors-api
- collection_type: open
  name: Spiko Distributor Account transactions Net Asset Values API
  slug: open-spiko-net-asset-values-api
- collection_type: open
  name: Spiko Distributor Account transactions Portfolio API
  slug: open-spiko-portfolio-api
- collection_type: open
  name: Spiko Distributor Account transactions Portfolios API
  slug: open-spiko-portfolios-api
- collection_type: open
  name: Spiko Distributor Account transactions Redemption Orders (deprecated) API
  slug: open-spiko-redemption-orders-deprecated-api
- collection_type: open
  name: Spiko Distributor Account transactions Share Classes API
  slug: open-spiko-share-classes-api
- collection_type: open
  name: Spiko Distributor Account transactions Subscription Orders (deprecated) API
  slug: open-spiko-subscription-orders-deprecated-api
- collection_type: open
  name: Spiko Distributor Account transactions Transfer Orders API
  slug: open-spiko-transfer-orders-api
- collection_type: open
  name: Spiko Distributor Account transactions Users API
  slug: open-spiko-users-api
- collection_type: open
  name: Spiko Distributor Account transactions Wallets API
  slug: open-spiko-wallets-api
- collection_type: open
  name: Spiko Distributor Account transactions Webhook Configurations API
  slug: open-spiko-webhook-configurations-api
- collection_type: open
  name: Spiko Distributor Account transactions Webhook Events API
  slug: open-spiko-webhook-events-api
- collection_type: open
  name: Spiko Distributor Account transactions Withdrawal orders API
  slug: open-spiko-withdrawal-orders-api
- collection_type: open
  name: Spiko Distributor Account transactions Yields API
  slug: open-spiko-yields-api
common:
- group: commercial
  href: https://artifacts.apis.io/spiko/plans/spiko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spiko-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.spiko.io/blog
- group: other
  href: https://artifacts.apis.io/spiko/capabilities/spiko-capability-edges.yml
  title: Spiko Business Capability Map
  type: CapabilityMap
  url: capabilities/spiko-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://spiko.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.spiko.io/developers/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spiko.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.spiko.io/developers/distributor_api/reference/spiko-distributor-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spiko.io/developers/public_api/getting_started
- group: operate
  title: ''
  type: Support
  url: https://support.spiko.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://tech.spiko.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spiko-tech
- group: commercial
  title: ''
  type: Pricing
  url: https://spiko.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.spiko.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.spiko.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.spiko.io/hc/en-us/articles/45293573063057-Terms-of-Use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.spiko.io/hc/en-us/articles/45293614056593-Privacy-Policy
- group: auth
  title: ''
  type: Compliance
  url: https://support.spiko.io/hc/en-us/sections/45292991501073-Legal-and-regulatory-documentation
- group: auth
  href: https://artifacts.apis.io/spiko/authentication/spiko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spiko-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spiko/scopes/spiko-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spiko-scopes.yml
- group: other
  href: https://artifacts.apis.io/spiko/well-known/spiko-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/spiko-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/spiko/well-known/spiko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spiko-well-known.yml
- group: agent
  href: https://artifacts.apis.io/spiko/agentic-access/spiko-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spiko-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spiko/security/spiko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spiko-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/spiko/mcp/spiko-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/spiko-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spiko/llms/spiko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spiko-llms.txt
- group: design
  href: https://artifacts.apis.io/spiko/conventions/spiko-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spiko-conventions.yml
- group: design
  href: https://artifacts.apis.io/spiko/conventions/spiko-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spiko-conventions.yml
- group: design
  href: https://artifacts.apis.io/spiko/errors/spiko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spiko-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spiko/lifecycle/spiko-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spiko-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/spiko/lifecycle/spiko-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/spiko-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spiko/conformance/spiko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spiko-conformance.yml
- group: start
  href: https://artifacts.apis.io/spiko/sandbox/spiko-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spiko-sandbox.yml
- group: design
  href: https://artifacts.apis.io/spiko/data-model/spiko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spiko-data-model.yml
- group: design
  href: https://artifacts.apis.io/spiko/asyncapi/spiko-distributor-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spiko-distributor-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/spiko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/spiko/overlays/spiko-public-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spiko-public-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spiko/overlays/spiko-investor-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spiko-investor-overlay.yaml
- group: other
  href: https://artifacts.apis.io/spiko/overlays/spiko-distributor-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spiko-distributor-overlay.yaml
created: '2026-07-17'
description: 'Spiko is a European fintech and MiFID-authorized investment firm (ACPR license #19183) offering regulated daily treasury management through tokenized, UCITS-approved government money market funds and multi-currency cash accounts (EUR, USD, GBP, CHF). Businesses and individuals earn the risk-free rate on idle cash while keeping daily liquidity; client funds are custodied by CACEIS Bank and Spiko itself holds no client funds. Spiko exposes three developer APIs: an open Public API for fund, share-class, NAV, yield, and exchange-rate data; an Investor API for direct clients and partners to manage accounts and deposit/withdrawal/transfer orders; and a Distributor API for partners to onboard investors, manage accounts and orders, and receive webhook events.'
finops:
- has_sources: true
  method: derived
  name: Spiko Finops
  primary_unit: ''
  service_category: ''
  slug: spiko-finops
  template: true
image: https://cdn.prod.website-files.com/670cbf7bea9b168605318b30/674b4c0d4a61fe0fa0036e29_Logo_square_white%402x.png
layout: provider
modified: '2026-10-06'
name: Spiko
nav: Providers
network: true
overview: 'Spiko publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Account transactions API, Accounting positions API, Accounts API, and 24 more. Tagged areas include Company, Fintech, Money Market Funds, Treasury Management, and Tokenization.


  The Spiko catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Spiko''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Spiko Plans Pricing
  plan_count: 1
  slug: spiko-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Spiko API Rules
  rule_count: 58
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 6
  slug: spiko-rules
scopes:
- name: Spiko Scopes
  scope_count: 3
  slug: spiko-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 19.5
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.99
  coverage:
    artifact_dirs: 33
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 59.6
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 22.2
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: mifid-ii
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/spiko/spiko-2026-08-17T082026.png
security:
- kind: authentication
  name: Spiko Authentication
  slug: spiko-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Spiko Domain Security
  slug: spiko-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Fetch Spiko fund market data
  slug: spiko-fetch-fund-data
  url: https://artifacts.apis.io/spiko/skills/spiko-fetch-fund-data.md
- name: Deposit and check portfolio (Investor API)
  slug: spiko-investor-deposit-and-portfolio
  url: https://artifacts.apis.io/spiko/skills/spiko-investor-deposit-and-portfolio.md
- name: Onboard an investor and place a deposit (Distributor API)
  slug: spiko-onboard-investor-and-deposit
  url: https://artifacts.apis.io/spiko/skills/spiko-onboard-investor-and-deposit.md
slug: spiko
tags:
- Company
- Fintech
- Money Market Funds
- Treasury Management
- Tokenization
- Cash Management
- Payments
- Webhook
website: https://spiko.io
---
