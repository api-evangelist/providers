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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 97
  human_in_the_loop: 2
  name: FIS Global Agentic Access
  operation_count: 241
  slug: fis-agentic-access
  summary_line: 241 operations · 97 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: FIS (Fidelity National Information Services) provides core banking platforms including the Systematics suite. APIs bridge mainframe-based account processing, transaction management, and loan servicing
  name: FIS Core Banking API
  slug: fis-core-banking-api
- description: FIS wealth management APIs enable integration with portfolio management, account aggregation, trading, and advisory systems for wealth management platforms and financial advisors.
  name: FIS Wealth Management API
  slug: fis-wealth-management-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: Account information and balance inquiries
  name: FIS Global Accounts API
  phrasing_intents:
  - id: getAccountBalance
    intent: Get an account's current and available balance
    question: What is the current and available balance of a bank account?
  phrasing_ops: 1
  slug: fis-accounts-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: ACH (Automated Clearing House) payment operations
  name: FIS Global ACH API
  phrasing_intents:
  - id: createAchTransfer
    intent: Send an ACH debit or credit
    question: How do I send a direct debit from a business account to a vendor?
  - id: createAchBatch
    intent: Submit a batch of ACH transactions
    question: How do I pay many vendors in one batch?
  phrasing_ops: 2
  slug: fis-ach-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: Initiate and manage payment transactions
  name: FIS Global Payments API
  phrasing_intents:
  - id: initiatePayment
    intent: Send a payment over ACH, wire or RTP
    question: How do I send a wire transfer from my business account?
  - id: getPayment
    intent: Check a payment's status
    question: Has my payment gone through yet?
  - id: cancelPayment
    intent: Cancel a pending payment
    question: Can I cancel a payment that hasn't been submitted yet?
  phrasing_ops: 3
  slug: fis-payments-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: Transaction history and status
  name: FIS Global Transactions API
  phrasing_intents:
  - id: getAccountTransactions
    intent: Get an account's transaction history
    question: What transactions have posted to an account over a date range?
  phrasing_ops: 1
  slug: fis-transactions-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: Domestic and international wire transfer operations
  name: FIS Global Wire Transfers API
  phrasing_intents:
  - id: initiateWireTransfer
    intent: Send a wire transfer
    question: How do I send a domestic Fedwire wire from my account?
  phrasing_ops: 1
  slug: fis-wire-transfers-api
- description: FIS Code Connect is the developer marketplace exposing FIS APIs across payments, banking, capital markets, and wealth management products. Access to most APIs requires a partner agreement and authenti
  name: FIS Code Connect API Marketplace
  slug: code-connect
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Account API from FIS Global — 1 operation(s) for account.
  name: FIS Global Account API
  phrasing_intents:
  - id: accounts
    intent: List a business's chart of accounts
    question: What accounts are in a business's chart of accounts?
  - id: push-accounts
    intent: Add an account to a business's chart of accounts
    question: How do I add a new account to a business's chart of accounts?
  phrasing_ops: 2
  slug: fis-account-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The AccountControllerV2 API from FIS Global — 3 operation(s) for accountcontrollerv2.
  name: FIS Global Account Controller V2 API
  phrasing_intents:
  - id: accounts
    intent: List chart of accounts
    question: What accounts are in my chart of accounts?
  - id: push-accounts
    intent: Create an account
    question: How do I add a new account to my chart of accounts?
  - id: push-batchAccounts
    intent: Create accounts in a batch
    question: How do I bulk import a list of accounts?
  - id: update-batchAccounts
    intent: Update accounts in a batch
    question: Can I update many accounts in one request?
  - id: update-accounts
    intent: Update an account
    question: How do I change an existing account?
  phrasing_ops: 5
  slug: fis-accountcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The AccountingTransaction API from FIS Global — 1 operation(s) for accountingtransaction.
  name: FIS Global Accounting Transaction API
  phrasing_intents:
  - id: accountingTransactions
    intent: Summarize a business's accounting transactions
    question: How do I get a summary of a business's accounting transactions from a service provider?
  phrasing_ops: 1
  slug: fis-accountingtransaction-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The AccountingTransactionControllerV2 API from FIS Global — 1 operation(s) for accountingtransactioncontrollerv2.
  name: FIS Global Accounting Transaction Controller V2 API
  phrasing_intents:
  - id: accountingTransactions
    intent: List accounting transactions
    question: How do I pull accounting transactions from a connected accounting system?
  phrasing_ops: 1
  slug: fis-accountingtransactioncontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Aging API from FIS Global — 2 operation(s) for aging.
  name: FIS Global Aging API
  phrasing_intents:
  - id: apAging
    intent: Get accounts payable aging reports
    question: How do I see how much a vendor is owed on accounts payable?
  - id: arAging
    intent: Get accounts receivable aging reports
    question: How do I see which customers owe money on accounts receivable?
  phrasing_ops: 2
  slug: fis-aging-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The AgingControllerV2 API from FIS Global — 2 operation(s) for agingcontrollerv2.
  name: FIS Global Aging Controller V2 API
  phrasing_intents:
  - id: apAging
    intent: List aged payables
    question: How do I see how much I owe aged by supplier?
  - id: arAging
    intent: List aged receivables
    question: How do I see how much customers owe aged by invoice?
  phrasing_ops: 2
  slug: fis-agingcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Attachment API from FIS Global — 1 operation(s) for attachment.
  name: FIS Global Attachment API
  phrasing_intents:
  - id: attachments
    intent: List invoice and bill attachments
    question: Where are the invoices and bills attached for a business?
  - id: pushAttachment
    intent: Attach an invoice or bill file
    question: How do I upload an invoice or bill attachment for a business?
  phrasing_ops: 2
  slug: fis-attachment-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The AttachmentControllerV2 API from FIS Global — 1 operation(s) for attachmentcontrollerv2.
  name: FIS Global Attachment Controller V2 API
  phrasing_intents:
  - id: attachments
    intent: List accounting attachments
    question: Which attachments have been pushed to my accounting connection?
  - id: pushAttachment
    intent: Push a file as an accounting attachment
    question: How do I attach a file to an invoice in QuickBooks?
  phrasing_ops: 2
  slug: fis-attachmentcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Bank API from FIS Global — 4 operation(s) for bank.
  name: FIS Global Bank API
  phrasing_intents:
  - id: bankTransfers
    intent: Get a business's bank transfers
    question: How do I pull a business's bank transfers from its accounting service?
  - id: push-bankTransfer
    intent: Push an individual bank transfer
    question: How do I send a single bank transfer to a business?
  - id: bankAccounts
    intent: Get a business's bank accounts
    question: Which bank accounts does a business have?
  - id: bankTransactions
    intent: Get a business's bank transactions
    question: How do I pull a business's bank transactions from its bank?
  - id: push-bankTransaction
    intent: Post an individual bank transaction
    question: How do I post one bank transaction to my accounting service?
  - id: bankReconciliation
    intent: Get bank reconciliation metrics
    question: How accurate are the bank transactions against the books?
  phrasing_ops: 6
  slug: fis-bank-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The BankControllerV2 API from FIS Global — 9 operation(s) for bankcontrollerv2.
  name: FIS Global Bank Controller V2 API
  phrasing_intents:
  - id: bankTransfers
    intent: List bank transfers for a connection
    question: What bank transfers have been posted to a connection?
  - id: push-bankTransfer
    intent: Create a bank transfer
    question: How do I post a bank transfer to a connection?
  - id: bankAccounts
    intent: List bank accounts from Plaid
    question: Which bank accounts are linked to a Plaid connection?
  - id: accounting-BankAccounts
    intent: List accounting bank accounts
    question: What bank accounts exist in my accounting system?
  - id: push-accountingBankAccounts
    intent: Create an accounting bank account
    question: How do I add a new bank account to my accounting system?
  - id: bankTransactions
    intent: List bank transactions from Plaid
    question: Which transactions have been pulled from Plaid for a connection?
  - id: accounting-bankTransactions
    intent: List accounting bank transactions
    question: What transactions have been posted to my accounting system?
  - id: push-bankTransaction
    intent: Create an accounting bank transaction
    question: How do I post a bank transaction to my accounting system?
  phrasing_ops: 13
  slug: fis-bankcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Bill API from FIS Global — 4 operation(s) for bill.
  name: FIS Global Bill API
  phrasing_intents:
  - id: getBills
    intent: List a business's bills
    question: What bills have been issued to a business?
  - id: push-bills
    intent: Create a bill for a business
    question: How do I create a bill for a business?
  - id: put-bills
    intent: Update a bill or a business
    question: Can I update an existing bill?
  - id: billsPayments
    intent: List a business's bill payments
    question: Which payments have been made against a business's bills?
  - id: push-bills-payments
    intent: Record a business bill payment
    question: How do I push a bill payment into my accounting data?
  - id: bill-creditNotes
    intent: List a business's vendor credit notes
    question: What vendor credit notes have been issued to a business?
  - id: push-bill-creditNotes
    intent: Post a vendor credit note
    question: How do I post a vendor credit note for a business?
  phrasing_ops: 7
  slug: fis-bill-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The BillControllerV2 API from FIS Global — 7 operation(s) for billcontrollerv2.
  name: FIS Global Bill Controller V2 API
  phrasing_intents:
  - id: getBills
    intent: List bills across accounting connections
    question: Which bills have I recorded across my accounting connections?
  - id: push-bills
    intent: Create a bill in an accounting connection
    question: How do I record a new bill in QuickBooks or Xero?
  - id: put-bills
    intent: Update a bill in an accounting connection
    question: Can I edit a bill I already pushed to QuickBooks?
  - id: delete-bills
    intent: Delete a bill from an accounting connection
    question: How do I remove a bill from QuickBooks?
  - id: billsPayments
    intent: List bill payments across accounting connections
    question: Which payments have been made against my bills?
  - id: push-bills-payments
    intent: Record a bill payment in an accounting connection
    question: How do I record a payment made against a bill?
  - id: put-bills-payments
    intent: Update a bill payment in an accounting connection
    question: Can I correct a payment I already recorded against a bill?
  - id: delete-bill-payments
    intent: Delete a bill payment from an accounting connection
    question: How do I reverse a payment made against a bill?
  phrasing_ops: 13
  slug: fis-billcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Budget API from FIS Global — 1 operation(s) for budget.
  name: FIS Global Budget API
  phrasing_intents:
  - id: budget
    intent: List budget data for a connection
    question: How do I pull budget data from QuickBooks, Xero or MYOB?
  phrasing_ops: 1
  slug: fis-budget-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Businesses API from FIS Global — 8 operation(s) for businesses.
  name: FIS Global Businesses API
  phrasing_intents:
  - id: getBusinesses
    intent: List businesses
    question: Which businesses are connected to my team?
  - id: createBusinesses
    intent: Create a new business
    question: How do I add a new business?
  - id: updateBusinesses
    intent: Rename or update a business
    question: How do I rename a business?
  - id: deleteBusinessByName
    intent: Delete a business by name
    question: How do I delete a business?
  - id: businessInfo
    intent: Get info about a business
    question: What info is available for a business?
  - id: getV2Businesses
    intent: List businesses (v2)
    question: Which businesses exist in the v2 API?
  - id: postV2Businesses
    intent: Create a business (v2)
    question: How do I create a business with the v2 API?
  - id: putV2BusinessesByUuid
    intent: Update a business (v2)
    question: How do I rename a business by UUID?
  phrasing_ops: 12
  slug: fis-businesses-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The BusinessValuation API from FIS Global — 1 operation(s) for businessvaluation.
  name: FIS Global Business Valuation API
  phrasing_intents:
  - id: businessValuations
    intent: Get a business valuation
    question: How do I get the latest valuation for a business?
  phrasing_ops: 1
  slug: fis-businessvaluation-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The BusinessValuationControllerV2 API from FIS Global — 1 operation(s) for businessvaluationcontrollerv2.
  name: FIS Global Business Valuation Controller V2 API
  phrasing_intents:
  - id: businessValuations
    intent: List business valuations for a connection
    question: How do I get business valuations for a QuickBooks or Xero connection?
  phrasing_ops: 1
  slug: fis-businessvaluationcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Connection API from FIS Global — 2 operation(s) for connection.
  name: FIS Global Connection API
  phrasing_intents:
  - id: connections
    intent: List accounting connections
    question: Which accounting connections does my team have set up?
  - id: disableConnection
    intent: Disconnect an accounting connection
    question: How do I disconnect an accounting connection?
  phrasing_ops: 2
  slug: fis-connection-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The ConnectionControllerV2 API from FIS Global — 2 operation(s) for connectioncontrollerv2.
  name: FIS Global Connection Controller V2 API
  phrasing_intents:
  - id: connections
    intent: List accounting connections
    question: Which accounting software connections are set up for my business?
  - id: disableConnection
    intent: Disconnect a connection
    question: How do I disconnect a connection from a bookkeeping app?
  phrasing_ops: 2
  slug: fis-connectioncontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The ContactControllerV2 API from FIS Global — 1 operation(s) for contactcontrollerv2.
  name: FIS Global Contact Controller V2 API
  phrasing_intents:
  - id: contacts
    intent: List accounting contacts
    question: How do I pull the contacts from a connected accounting system?
  phrasing_ops: 1
  slug: fis-contactcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Credit API from FIS Global — 2 operation(s) for credit.
  name: FIS Global Credit API
  phrasing_intents:
  - id: creditScores
    intent: Get a business's credit scores
    question: What is the one-year default probability and three credit scores for a business?
  - id: creditRatings
    intent: Get a business's credit ratings
    question: What are the big 4 US credit ratings and the Railz rating for a business?
  phrasing_ops: 2
  slug: fis-credit-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The CreditControllerV2 API from FIS Global — 2 operation(s) for creditcontrollerv2.
  name: FIS Global Credit Controller V2 API
  phrasing_intents:
  - id: creditScores
    intent: Get credit scores for a connection
    question: What credit score does Railz give a customer?
  - id: creditRatings
    intent: Get credit ratings for a connection
    question: What credit rating does Railz give a customer?
  phrasing_ops: 2
  slug: fis-creditcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Customer API from FIS Global — 2 operation(s) for customer.
  name: FIS Global Customer API
  phrasing_intents:
  - id: customers
    intent: List customers for a business
    question: Which customers are in my business's accounting data?
  - id: push-customers
    intent: Create a customer
    question: How do I add a new customer to my accounting data?
  - id: put-customer
    intent: Update a customer
    question: How do I update an existing customer record?
  phrasing_ops: 3
  slug: fis-customer-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The CustomerControllerV2 API from FIS Global — 4 operation(s) for customercontrollerv2.
  name: FIS Global Customer Controller V2 API
  phrasing_intents:
  - id: customers
    intent: List customers in a connection
    question: Which customers exist in my QuickBooks connection?
  - id: push-customers
    intent: Create customers in a connection
    question: How do I push new customers into QuickBooks from my app?
  - id: post-batchCustomer
    intent: Create customers in a batch
    question: Can I create many customers in a single request?
  - id: update-batchCustomer
    intent: Update customers in a batch
    question: Can I update many customers in one request?
  - id: put-customer
    intent: Update a customer
    question: How do I update one customer's details?
  - id: customers-bankAccounts
    intent: List customer bank accounts
    question: Which bank accounts are linked to customers?
  - id: push-customers-bankAccounts
    intent: Create a customer bank account
    question: How do I add a bank account to a customer?
  phrasing_ops: 7
  slug: fis-customercontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Data API from FIS Global — 3 operation(s) for data.
  name: FIS Global Data API
  phrasing_intents:
  - id: pushStatus
    intent: Check push communication status
    question: Has my push communication record been processed?
  - id: syncStatus
    intent: Check sync status of a business connection
    question: Is data syncing for a business connection, and what's the status?
  - id: dataSync
    intent: Start a data sync for a business connection
    question: How do I kick off a data sync for a business connection?
  phrasing_ops: 3
  slug: fis-data-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The DataControllerV2 API from FIS Global — 6 operation(s) for datacontrollerv2.
  name: FIS Global Data Controller V2 API
  phrasing_intents:
  - id: pushStatus
    intent: Check the status of a data push
    question: Has my data push to QuickBooks finished?
  - id: deleteStatus
    intent: Check the status of a data delete
    question: Has my data delete request been processed?
  - id: syncStatus
    intent: List data sync requests
    question: Which data syncs have failed for my connection?
  - id: syncInfo
    intent: Get the latest data sync information
    question: What was the most recent data sync for my connection?
  - id: dataSync
    intent: Queue a data sync
    question: How do I sync my data with QuickBooks?
  - id: pushOptions
    intent: List data push options for a data type
    question: Which data types can I push to QuickBooks?
  phrasing_ops: 6
  slug: fis-datacontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Deposit API from FIS Global — 1 operation(s) for deposit.
  name: FIS Global Deposit API
  phrasing_intents:
  - id: deposits
    intent: List a business's latest deposits
    question: What deposits has my business received recently?
  - id: push-deposit
    intent: Post a deposit transaction
    question: How do I post a new deposit for a business?
  phrasing_ops: 2
  slug: fis-deposit-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The DepositControllerV2 API from FIS Global — 1 operation(s) for depositcontrollerv2.
  name: FIS Global Deposit Controller V2 API
  phrasing_intents:
  - id: deposits
    intent: List bank deposits in accounting
    question: How do I pull bank deposits into QuickBooks or Xero?
  - id: push-deposit
    intent: Create a deposit in accounting
    question: How do I post a deposit into QuickBooks from a bank feed?
  phrasing_ops: 2
  slug: fis-depositcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Dispute API from FIS Global — 1 operation(s) for dispute.
  name: FIS Global Dispute API
  phrasing_intents:
  - id: dispute
    intent: List chargeback disputes
    question: Which chargeback disputes has my business received?
  phrasing_ops: 1
  slug: fis-dispute-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The DisputeControllerV2 API from FIS Global — 1 operation(s) for disputecontrollerv2.
  name: FIS Global Dispute Controller V2 API
  phrasing_intents:
  - id: dispute
    intent: List chargeback disputes
    question: Which chargeback disputes are open on my Square account?
  phrasing_ops: 1
  slug: fis-disputecontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Estimate API from FIS Global — 1 operation(s) for estimate.
  name: FIS Global Estimate API
  phrasing_intents:
  - id: estimates
    intent: Get the latest estimates for a business
    question: What is the latest estimate for a business?
  - id: push-estimates
    intent: Post an individual estimate for a business
    question: How do I post an estimate for a business?
  phrasing_ops: 2
  slug: fis-estimate-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The EstimateControllerV2 API from FIS Global — 1 operation(s) for estimatecontrollerv2.
  name: FIS Global Estimate Controller V2 API
  phrasing_intents:
  - id: estimates
    intent: List accounting estimates
    question: How do I pull estimates from a customer's accounting system?
  - id: push-estimates
    intent: Create an estimate
    question: How do I send an estimate to a customer's accounting system?
  phrasing_ops: 2
  slug: fis-estimatecontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The ExpenseControllerV2 API from FIS Global — 1 operation(s) for expensecontrollerv2.
  name: FIS Global Expense Controller V2 API
  phrasing_intents:
  - id: Expense
    intent: List expenses from a connection
    question: How do I pull the expenses recorded in a customer's accounting connection?
  - id: push-expense
    intent: Record an expense in a connection
    question: How do I record a new expense into a customer's accounting connection?
  phrasing_ops: 2
  slug: fis-expensecontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The File API from FIS Global — 1 operation(s) for file.
  name: FIS Global File API
  phrasing_intents:
  - id: uploadFile
    intent: Upload accounting documents
    question: How do I upload scanned invoices or bank statements for accounting?
  phrasing_ops: 1
  slug: fis-file-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The FinancialBenchmarking API from FIS Global — 1 operation(s) for financialbenchmarking.
  name: FIS Global Financial Benchmarking API
  phrasing_intents:
  - id: benchmarking
    intent: Get financial benchmarks for a cohort
    question: How do I see financial benchmarks for my industry code and region?
  phrasing_ops: 1
  slug: fis-financialbenchmarking-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The FinancialBenchmarkingControllerV2 API from FIS Global — 1 operation(s) for financialbenchmarkingcontrollerv2.
  name: FIS Global Financial Benchmarking Controller V2 API
  phrasing_intents:
  - id: financialBenchmarking
    intent: Get industry financial benchmarks
    question: How do I see financial benchmarks for my industry?
  phrasing_ops: 1
  slug: fis-financialbenchmarkingcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The FinancialForecast API from FIS Global — 1 operation(s) for financialforecast.
  name: FIS Global Financial Forecast API
  phrasing_intents:
  - id: financialForecasts
    intent: Get a business's 36-month financial forecast
    question: Can I pull a business's projected P&L over the next three years?
  phrasing_ops: 1
  slug: fis-financialforecast-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The FinancialForecastControllerV2 API from FIS Global — 1 operation(s) for financialforecastcontrollerv2.
  name: FIS Global Financial Forecast Controller V2 API
  phrasing_intents:
  - id: financialForecasts
    intent: Forecast financial statements
    question: Can I get a cash flow forecast for a date range?
  phrasing_ops: 1
  slug: fis-financialforecastcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The FinancialFraudRisk API from FIS Global — 1 operation(s) for financialfraudrisk.
  name: FIS Global Financial Fraud Risk API
  phrasing_intents:
  - id: financialFraudMetrics
    intent: Get financial fraud risk metrics
    question: How likely is a business to be a financial fraud target according to Benford's law?
  phrasing_ops: 1
  slug: fis-financialfraudrisk-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The FinancialFraudRiskControllerV2 API from FIS Global — 1 operation(s) for financialfraudriskcontrollerv2.
  name: FIS Global Financial Fraud Risk Controller V2 API
  phrasing_intents:
  - id: financialFraudMetrics
    intent: Get fraud risk metrics for a connection
    question: What fraud risk metrics are available for my QuickBooks connection?
  phrasing_ops: 1
  slug: fis-financialfraudriskcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The FinancialRatio API from FIS Global — 1 operation(s) for financialratio.
  name: FIS Global Financial Ratio API
  phrasing_intents:
  - id: financialRatios
    intent: Get financial ratios for a business
    question: What is a company's debt-to-equity ratio over a given period?
  phrasing_ops: 1
  slug: fis-financialratio-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The FinancialRatioControllerV2 API from FIS Global — 1 operation(s) for financialratiocontrollerv2.
  name: FIS Global Financial Ratio Controller V2 API
  phrasing_intents:
  - id: financialRatios
    intent: List financial ratios for a connection
    question: What are the current and historical financial ratios for a QuickBooks or Xero connection?
  phrasing_ops: 1
  slug: fis-financialratiocontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The FinancialStatement API from FIS Global — 3 operation(s) for financialstatement.
  name: FIS Global Financial Statement API
  phrasing_intents:
  - id: balanceSheets
    intent: Get a business's balance sheets
    question: Can I pull a company's balance sheets for a given period?
  - id: cashflowStatements
    intent: Get a business's cashflow statements
    question: Where do I get a company's cashflow statements?
  - id: incomeStatements
    intent: Get a business's income statements
    question: What does a company's income statement look like?
  phrasing_ops: 3
  slug: fis-financialstatement-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The FinancialStatementControllerV2 API from FIS Global — 6 operation(s) for financialstatementcontrollerv2.
  name: FIS Global Financial Statement Controller V2 API
  phrasing_intents:
  - id: balanceSheets
    intent: List balance sheets for a connection
    question: How do I pull the balance sheet for a QuickBooks connection?
  - id: cashflowStatements
    intent: List cashflow statements for a connection
    question: Can I get the cashflow statement for a QuickBooks Desktop connection?
  - id: incomeStatements
    intent: List income statements for a connection
    question: How do I pull the income statement for a Xero connection?
  - id: incomeStatementsReport
    intent: Report an income statement for a date range
    question: Can I generate an income statement report for a specific quarter?
  - id: balanceSheetsReport
    intent: Report a balance sheet for a date range
    question: Can I generate a balance sheet report for a specific month?
  - id: cashflowStatementsReport
    intent: Report a cashflow statement for a date range
    question: Can I generate a cashflow statement report for a specific quarter?
  phrasing_ops: 6
  slug: fis-financialstatementcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Inventory API from FIS Global — 2 operation(s) for inventory.
  name: FIS Global Inventory API
  phrasing_intents:
  - id: inventory
    intent: Get a business's latest inventory items
    question: What is the latest inventory for a business's service?
  - id: push-inventory
    intent: Add an inventory item for a business
    question: How do I add an item to a business's inventory?
  - id: put-inventory
    intent: Update an inventory item
    question: How do I update an existing inventory item?
  phrasing_ops: 3
  slug: fis-inventory-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The InventoryControllerV2 API from FIS Global — 2 operation(s) for inventorycontrollerv2.
  name: FIS Global Inventory Controller V2 API
  phrasing_intents:
  - id: inventory
    intent: List inventory items
    question: What inventory items exist in my accounting system?
  - id: push-inventory
    intent: Create an inventory item
    question: How do I add a new inventory item to my accounting system?
  - id: put-inventory
    intent: Update an inventory item
    question: How do I change an existing inventory item?
  phrasing_ops: 3
  slug: fis-inventorycontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Invoice API from FIS Global — 3 operation(s) for invoice.
  name: FIS Global Invoice API
  phrasing_intents:
  - id: invoices
    intent: List a business's invoices
    question: What invoices has a business received?
  - id: push-invoices
    intent: Create an invoice for a business
    question: How do I create an invoice for a business?
  - id: invoice-creditNotes
    intent: List a business's credit notes
    question: What credit notes has a business issued?
  - id: push-invoices-creditNotes
    intent: Create an invoice credit note
    question: How do I issue a credit note for a customer?
  - id: invoicesPayments
    intent: List a business's invoice payments
    question: What payments has a business received on its invoices?
  - id: push-invoices-payments
    intent: Record an invoice payment
    question: How do I record a payment against an invoice?
  phrasing_ops: 6
  slug: fis-invoice-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The InvoiceControllerV2 API from FIS Global — 5 operation(s) for invoicecontrollerv2.
  name: FIS Global Invoice Controller V2 API
  phrasing_intents:
  - id: invoices
    intent: List invoices across accounting connections
    question: How do I pull invoices from QuickBooks, Xero or Sage Intacct?
  - id: push-invoices
    intent: Create an invoice
    question: How do I push a new invoice into a customer's accounting system?
  - id: update-invoices
    intent: Update an existing invoice
    question: How do I change an invoice that's already in the accounting system?
  - id: delete-invoices
    intent: Delete an invoice
    question: How do I delete an invoice from an accounting connection?
  - id: invoice-creditNotes
    intent: List invoice credit notes
    question: How do I see credit notes issued against invoices?
  - id: push-invoices-creditNotes
    intent: Create an invoice credit note
    question: How do I issue a credit note against an invoice?
  - id: invoicesPayments
    intent: List payments made against invoices
    question: How do I see payments customers have made against invoices?
  - id: push-invoices-payments
    intent: Record a payment against an invoice
    question: How do I record a customer payment against an invoice?
  phrasing_ops: 10
  slug: fis-invoicecontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Journal API from FIS Global — 2 operation(s) for journal.
  name: FIS Global Journal API
  phrasing_intents:
  - id: journalEntries
    intent: List a business's journal entries
    question: What journal entries have been posted for a business?
  - id: push-journalEntries
    intent: Post a journal entry
    question: How do I post a new journal entry for a business?
  - id: put-journalEntries
    intent: Update a journal entry
    question: How do I correct an existing journal entry?
  phrasing_ops: 3
  slug: fis-journal-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The JournalControllerV2 API from FIS Global — 5 operation(s) for journalcontrollerv2.
  name: FIS Global Journal Controller V2 API
  phrasing_intents:
  - id: journalEntries
    intent: List journal entries
    question: What journal entries were posted to a connection in a date range?
  - id: push-journalEntries
    intent: Post a journal entry to a customer's books
    question: How do I push a journal entry into QuickBooks or Xero?
  - id: push-batchJournalEntries
    intent: Create journal entries in bulk
    question: How do I post many journal entries to a connection at once?
  - id: update-batchJournalEntries
    intent: Update journal entries in bulk
    question: Can I update several journal entries in one request?
  - id: put-journalEntries
    intent: Update a journal entry
    question: How do I correct a single journal entry?
  - id: journals
    intent: List journals
    question: Which journals exist in a Sage Intacct connection?
  - id: push-journals
    intent: Create a journal
    question: How do I create a new journal in Sage Intacct?
  - id: update-journals
    intent: Update a journal
    question: How do I edit an existing journal?
  phrasing_ops: 8
  slug: fis-journalcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Order API from FIS Global — 1 operation(s) for order.
  name: FIS Global Order API
  phrasing_intents:
  - id: order
    intent: List commerce orders
    question: How do I list orders for a commerce service?
  phrasing_ops: 1
  slug: fis-order-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The OrderControllerV2 API from FIS Global — 1 operation(s) for ordercontrollerv2.
  name: FIS Global Order Controller V2 API
  phrasing_intents:
  - id: order
    intent: List commerce orders
    question: Which orders were placed on my Shopify store last month?
  phrasing_ops: 1
  slug: fis-ordercontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The PaymentMethodControllerV2 API from FIS Global — 1 operation(s) for paymentmethodcontrollerv2.
  name: FIS Global Payment Method Controller V2 API
  phrasing_intents:
  - id: paymentMethod
    intent: List payment methods for a connection
    question: Which payment methods are set up for my accounting connection?
  phrasing_ops: 1
  slug: fis-paymentmethodcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The PayrollTransaction API from FIS Global — 1 operation(s) for payrolltransaction.
  name: FIS Global Payroll Transaction API
  phrasing_intents:
  - id: payrollTransactions
    intent: List payroll transactions
    question: How do I pull payroll transactions from a QuickBooks Desktop connection?
  phrasing_ops: 1
  slug: fis-payrolltransaction-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The PortfolioMetrics API from FIS Global — 1 operation(s) for portfoliometrics.
  name: FIS Global Portfolio Metrics API
  phrasing_intents:
  - id: getPortfolioMetrics
    intent: Get portfolio metrics
    question: What is the portfolio's performance over a given period?
  phrasing_ops: 1
  slug: fis-portfoliometrics-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The PortfolioMetricsControllerV2 API from FIS Global — 1 operation(s) for portfoliometricscontrollerv2.
  name: FIS Global Portfolio Metrics Controller V2 API
  phrasing_intents:
  - id: getPortfolioMetrics
    intent: Get portfolio metrics for a frequency
    question: What are the portfolio metrics for a given report frequency?
  phrasing_ops: 1
  slug: fis-portfoliometricscontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The ProbabilityOfDefault API from FIS Global — 1 operation(s) for probabilityofdefault.
  name: FIS Global Probability Of Default API
  phrasing_intents:
  - id: probabilityOfDefaults
    intent: Get a business's probability of default
    question: What is the probability of default for a business?
  phrasing_ops: 1
  slug: fis-probabilityofdefault-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The ProbabilityOfDefaultControllerV2 API from FIS Global — 1 operation(s) for probabilityofdefaultcontrollerv2.
  name: FIS Global Probability Of Default Controller V2 API
  phrasing_intents:
  - id: probabilityOfDefaults
    intent: Get probability of default for a connection
    question: What is the probability of default for my bank connection?
  phrasing_ops: 1
  slug: fis-probabilityofdefaultcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Product API from FIS Global — 1 operation(s) for product.
  name: FIS Global Product API
  phrasing_intents:
  - id: product
    intent: List products in a merchant store
    question: What products are available in my merchant store?
  phrasing_ops: 1
  slug: fis-product-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The ProductControllerV2 API from FIS Global — 1 operation(s) for productcontrollerv2.
  name: FIS Global Product Controller V2 API
  phrasing_intents:
  - id: product
    intent: List commerce products
    question: Which products are available in my connected commerce store?
  phrasing_ops: 1
  slug: fis-productcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The PurchaseOrderControllerV2 API from FIS Global — 1 operation(s) for purchaseordercontrollerv2.
  name: FIS Global Purchase Order Controller V2 API
  phrasing_intents:
  - id: purchaseOrder
    intent: List purchase orders
    question: Which purchase orders did my vendors send last month?
  - id: push-purchaseOrders
    intent: Create a purchase order
    question: How do I push a new purchase order into QuickBooks?
  phrasing_ops: 2
  slug: fis-purchaseordercontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Refunds API from FIS Global — 2 operation(s) for refunds.
  name: FIS Global Refunds API
  phrasing_intents:
  - id: refund
    intent: List refunds for a business
    question: Which refunds have been issued for a business?
  - id: push-refund
    intent: Post a refund for a business
    question: How do I post a refund for a business?
  - id: getV2AccountingRefunds
    intent: List accounting platform refunds
    question: Which refunds exist in QuickBooks, Xero or NetSuite?
  - id: postV2AccountingRefunds
    intent: Create an accounting platform refund
    question: How do I create a refund in QuickBooks or Xero?
  phrasing_ops: 4
  slug: fis-refunds-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Reports API from FIS Global — 10 operation(s) for reports.
  name: FIS Global Reports API
  phrasing_intents:
  - id: reportInvoices
    intent: Get a formatted invoices report
    question: Can I pull a formatted report of invoices for a service provider?
  - id: reportBills
    intent: Get a formatted bills report
    question: Can I get a formatted report of bills for a service provider?
  - id: reportRevenue
    intent: Get a formatted revenue report
    question: Can I get a formatted revenue report for a service provider?
  - id: reportExpenses
    intent: Get a formatted expenses report
    question: Can I get a formatted expenses report for a service provider?
  - id: reportCashflowStatements
    intent: Get a formatted cash flow report
    question: Can I get a formatted cash flow statement report for a service provider?
  - id: reportIncomeStatements
    intent: Get a formatted income statement report
    question: Can I get a formatted income statement report for a service provider?
  - id: reportBalanceSheets
    intent: Get a formatted balance sheet report
    question: Can I get a formatted balance sheet report for a service provider?
  - id: reportFinancialRatios
    intent: Get a business's financial ratios
    question: Can I pull financial ratios for a business for a period?
  phrasing_ops: 10
  slug: fis-reports-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Sandbox API from FIS Global — 2 operation(s) for sandbox.
  name: FIS Global Sandbox API
  slug: fis-sandbox-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The TaxBenchmarking API from FIS Global — 1 operation(s) for taxbenchmarking.
  name: FIS Global Tax Benchmarking API
  phrasing_intents:
  - id: taxbenchmarking
    intent: Get tax benchmarks for an industry
    question: What is the average tax rate for my industry across the cohort?
  phrasing_ops: 1
  slug: fis-taxbenchmarking-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The TaxBenchmarkingControllerV2 API from FIS Global — 1 operation(s) for taxbenchmarkingcontrollerv2.
  name: FIS Global Tax Benchmarking Controller V2 API
  phrasing_intents:
  - id: taxbenchmarking
    intent: List tax benchmarks for an industry
    question: What is the average tax burden for my industry?
  phrasing_ops: 1
  slug: fis-taxbenchmarkingcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The TaxRateControllerV2 API from FIS Global — 2 operation(s) for taxratecontrollerv2.
  name: FIS Global Tax Rate Controller V2 API
  phrasing_intents:
  - id: taxRates
    intent: List tax rates for a connection
    question: What tax rates are set up for my accounting connection?
  - id: push-taxRates
    intent: Create a tax rate
    question: How do I add a new tax rate to my accounting system?
  - id: taxAuthority
    intent: List tax authorities
    question: Which tax authorities are available for a connection?
  phrasing_ops: 3
  slug: fis-taxratecontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The TrackingCategory API from FIS Global — 1 operation(s) for trackingcategory.
  name: FIS Global Tracking Category API
  phrasing_intents:
  - id: trackingCategories
    intent: List tracking categories
    question: What tracking categories are set up for a business?
  - id: push-trackingCategories
    intent: Add a tracking category
    question: How do I add a new tracking category to a business?
  phrasing_ops: 2
  slug: fis-trackingcategory-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The TrackingCategoryControllerV2 API from FIS Global — 1 operation(s) for trackingcategorycontrollerv2.
  name: FIS Global Tracking Category Controller V2 API
  phrasing_intents:
  - id: trackingCategories
    intent: List tracking categories for a connection
    question: Which tracking categories are set up in my QuickBooks account?
  - id: push-trackingCategories
    intent: Create a tracking category for a connection
    question: How do I add a new tracking category to my accounting system?
  phrasing_ops: 2
  slug: fis-trackingcategorycontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Transaction API from FIS Global — 1 operation(s) for transaction.
  name: FIS Global Transaction API
  phrasing_intents:
  - id: transactions
    intent: List commerce transactions
    question: What payment transactions has my business had?
  phrasing_ops: 1
  slug: fis-transaction-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The TransactionControllerV2 API from FIS Global — 1 operation(s) for transactioncontrollerv2.
  name: FIS Global Transaction Controller V2 API
  phrasing_intents:
  - id: transactions
    intent: List commerce transactions
    question: What transactions have been processed for a payment connection?
  phrasing_ops: 1
  slug: fis-transactioncontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The TrialBalance API from FIS Global — 1 operation(s) for trialbalance.
  name: FIS Global Trial Balance API
  phrasing_intents:
  - id: trialBalance
    intent: Get a trial balance report
    question: How do I pull a trial balance for a business?
  phrasing_ops: 1
  slug: fis-trialbalance-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The TrialBalanceControllerV2 API from FIS Global — 1 operation(s) for trialbalancecontrollerv2.
  name: FIS Global Trial Balance Controller V2 API
  phrasing_intents:
  - id: trialBalance
    intent: List trial balances for a connection
    question: How do I pull the trial balance for a QuickBooks connection?
  phrasing_ops: 1
  slug: fis-trialbalancecontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Vendor API from FIS Global — 2 operation(s) for vendor.
  name: FIS Global Vendor API
  phrasing_intents:
  - id: vendors
    intent: List suppliers for a business
    question: Which suppliers does a business have?
  - id: push-vendors
    intent: Create a supplier
    question: How do I add a new supplier to a business?
  - id: put-vendor
    intent: Update a supplier
    question: How do I update an existing supplier?
  phrasing_ops: 3
  slug: fis-vendor-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The VendorControllerV2 API from FIS Global — 5 operation(s) for vendorcontrollerv2.
  name: FIS Global Vendor Controller V2 API
  phrasing_intents:
  - id: vendors
    intent: List vendors in an accounting connection
    question: Which vendors are set up in my QuickBooks connection?
  - id: push-vendors
    intent: Create a vendor in an accounting connection
    question: How do I add a new vendor to my accounting connection?
  - id: push-batchVendors
    intent: Create vendors in a batch
    question: How do I bulk add vendors to my accounting connection?
  - id: update-batchVendors
    intent: Update vendors in a batch
    question: Can I update several vendors in one request?
  - id: put-vendor
    intent: Update a vendor
    question: How do I change a vendor's details in my accounting connection?
  - id: vendors-bankAccounts
    intent: List vendor bank accounts
    question: Which bank accounts are linked to vendors in my connection?
  - id: push-vendors-bankAccounts
    intent: Create a vendor bank account
    question: How do I link a bank account to a vendor?
  - id: put-vendors-bankAccounts
    intent: Update a vendor bank account
    question: How do I change a vendor's bank account details?
  phrasing_ops: 8
  slug: fis-vendorcontrollerv2-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Visualizations API from FIS Global — 16 operation(s) for visualizations.
  name: FIS Global Visualizations API
  phrasing_intents:
  - id: reportInvoices
    intent: List a customer's invoices
    question: How do I pull a customer's invoices from their accounting connection?
  - id: reportBills
    intent: List a customer's bills
    question: How do I get a customer's bills from their accounting connection?
  - id: reportRevenue
    intent: List a customer's revenue
    question: How do I pull a customer's revenue from their accounting connection?
  - id: reportExpenses
    intent: List a customer's expenses
    question: How do I pull a customer's expenses from their accounting connection?
  - id: reportCashflowStatements
    intent: List a customer's cash flow statements
    question: How do I pull a customer's cash flow statements from their accounting connection?
  - id: reportIncomeStatements
    intent: List a customer's income statements
    question: How do I pull a customer's income statements from their accounting connection?
  - id: reportBalanceSheets
    intent: List a customer's balance sheets
    question: How do I pull a customer's balance sheets from their accounting connection?
  - id: reportFinancialRatios
    intent: List financial ratios for a customer
    question: What are the current and quick ratios for a customer's books?
  phrasing_ops: 16
  slug: fis-visualizations-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Purchase Order API from FIS Global — 1 operation(s) for purchase order.
  name: FIS Global Purchase Order API
  phrasing_intents:
  - id: purchaseOrder
    intent: Get a business's latest purchase order
    question: What is the latest purchase order for a business?
  - id: push-purchaseOrders
    intent: Post a purchase order for a business
    question: How do I post a new purchase order for a business?
  phrasing_ops: 2
  slug: fis-purchase-order-api
- baseURL: https://api.fisglobal.com
  baseurl_source: declared
  description: The Tax Rate API from FIS Global — 1 operation(s) for tax rate.
  name: FIS Global Tax Rate API
  phrasing_intents:
  - id: taxRates
    intent: Get the latest tax rates for a business
    question: What is the current tax rate for a business's service?
  phrasing_ops: 1
  slug: fis-tax-rate-api
artifact_total: 228
asyncapis:
- description: ''
  name: Fis Webhooks
  slug: fis-webhooks
collections:
- collection_type: open
  name: FIS Payments Accounts API
  slug: open-fis-accounts-api
- collection_type: open
  name: FIS Payments Accounts ACH API
  slug: open-fis-ach-api
- collection_type: open
  name: FIS Accounts Payments API
  slug: open-fis-payments-api
- collection_type: open
  name: FIS Payments API
  slug: open-fis-payments
- collection_type: open
  name: FIS Payments Accounts Transactions API
  slug: open-fis-transactions-api
- collection_type: open
  name: FIS Payments Accounts Wire Transfers API
  slug: open-fis-wire-transfers-api
common:
- group: auth
  href: https://artifacts.apis.io/fis/scopes/fis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fis-scopes.yml
- group: design
  href: https://artifacts.apis.io/fis/rules/fis-rules.yml
  title: ''
  type: Spectral
  url: rules/fis-rules.yml
- group: design
  href: https://artifacts.apis.io/fis/rules/fis-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/fis-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/fis/json-ld/fis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fis-context.jsonld
- group: design
  href: https://artifacts.apis.io/fis/vocabulary/fis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fis-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/fis/lifecycle/fis-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fis-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/fis/hosts/fis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fis-hosts.yml
- group: other
  href: https://artifacts.apis.io/fis/vendors/fis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fis-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/fis/finops/fis-finops.yml
  title: ''
  type: FinOps
  url: finops/fis-finops.yml
- group: other
  href: https://artifacts.apis.io/fis/capabilities/fis-capability-edges.yml
  title: FIS Global Business Capability Map
  type: CapabilityMap
  url: capabilities/fis-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fis/overlays/fis-accounting-data-as-a-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fis-accounting-data-as-a-service-overlay.yaml
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.fisglobal.com/
- group: agent
  href: https://artifacts.apis.io/fis/agentic-access/fis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fis/security/fis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fis-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fis/authentication/fis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fis-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FISGlobal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fis
- group: company
  title: ''
  type: Website
  url: https://www.fisglobal.com/
- group: agent
  href: https://artifacts.apis.io/fis/well-known/fis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fis-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fis/well-known/fis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fis-security.txt
- group: auth
  href: https://artifacts.apis.io/fis/security/fis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fis-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fisglobal.com/en/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/fis/security/fis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fis-trust-center.yml
- group: build
  href: https://artifacts.apis.io/fis/packages/fis-packages.yml
  title: ''
  type: Packages
  url: packages/fis-packages.yml
- group: build
  href: https://artifacts.apis.io/fis/packages/fis-packages.yml
  title: ''
  type: SDKs
  url: packages/fis-packages.yml
- group: design
  href: https://artifacts.apis.io/fis/components/fis-components.yml
  title: ''
  type: Components
  url: components/fis-components.yml
- group: start
  href: https://artifacts.apis.io/fis/sandbox/fis-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fis-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fis/lifecycle/fis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fis-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.railz.ai
- group: operate
  href: https://artifacts.apis.io/fis/changelog/fis-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fis-changelog.yml
- group: operate
  href: https://artifacts.apis.io/fis/rate-limits/fis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fis/plans/fis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fis-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fis/errors/fis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fis/conventions/fis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fis-conventions.yml
- group: design
  href: https://artifacts.apis.io/fis/data-model/fis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fis-data-model.yml
- group: design
  href: https://artifacts.apis.io/fis/conformance/fis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fis-conformance.yml
- group: design
  href: https://artifacts.apis.io/fis/asyncapi/fis-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fis-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fis/mcp/fis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fis/llms/fis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fis-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://codeconnect.fisglobal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.railz.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.railz.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://codeconnect.fisglobal.com/app/guides/gettingstarted
- group: start
  title: ''
  type: SignUp
  url: https://codeconnect.fisglobal.com/app/userregister
- group: operate
  title: ''
  type: Support
  url: https://codeconnect.fisglobal.com/app/guides/faqs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fisglobal.com/products/accounting-data-as-a-service
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fisglobal.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fisglobal.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.fisglobal.com/insights
- group: commercial
  href: https://artifacts.apis.io/fis/terms/fis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fis-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/fis/data-license/fis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fis-data-license.yml
created: '2026-04-28'
description: FIS (Fidelity National Information Services) is a global leader in financial technology providing APIs for core banking, payments, wealth management, and capital markets through the CodeConnect API marketplace. APIs connect financial institutions, fintechs, and enterprises to FIS banking and payment infrastructure.
finops:
- has_sources: true
  method: derived
  name: FIS Global Finops
  primary_unit: ''
  service_category: ''
  slug: fis-finops
  template: true
image: https://codeconnect.fisglobal.com/assets/FIS_codeConnect_logo_white.svg
json_schemas:
- name: AccountBalance
  property_count: 5
  slug: fis-account-balance
- name: AccountingTransactionsResponseDto
  property_count: 4
  slug: fis-accounting-transactions-response-dto
- name: AccountingTransactionsResponseV2Dto
  property_count: 3
  slug: fis-accounting-transactions-response-v2-dto
- name: AchBatchRequest
  property_count: 6
  slug: fis-ach-batch-request
- name: AchBatch
  property_count: 6
  slug: fis-ach-batch
- name: AchTransferRequest
  property_count: 8
  slug: fis-ach-transfer-request
- name: AchTransfer
  property_count: 12
  slug: fis-ach-transfer
- name: ApAgingResponseDto
  property_count: 3
  slug: fis-ap-aging-response-dto
- name: ApAgingResponseV2Dto
  property_count: 2
  slug: fis-ap-aging-response-v2-dto
- name: ArAgingResponseDto
  property_count: 3
  slug: fis-ar-aging-response-dto
- name: ArAgingResponseV2Dto
  property_count: 2
  slug: fis-ar-aging-response-v2-dto
- name: BankReconciliationResponseDto
  property_count: 3
  slug: fis-bank-reconciliation-response-dto
- name: BatchPushBankTransactionResponseV2Dto
  property_count: 5
  slug: fis-batch-push-bank-transaction-response-v2-dto
- name: BatchPushChartOfAccountV2Dto
  property_count: 2
  slug: fis-batch-push-chart-of-account-v2-dto
- name: BatchPushChartOfAccountV2ResponseDto
  property_count: 5
  slug: fis-batch-push-chart-of-account-v2-response-dto
- name: BatchPushCustomerResponseV2Dto
  property_count: 5
  slug: fis-batch-push-customer-response-v2-dto
- name: BatchUpdateBankTransactionResponseV2Dto
  property_count: 5
  slug: fis-batch-update-bank-transaction-response-v2-dto
- name: BatchUpdateChartOfAccountV2Dto
  property_count: 2
  slug: fis-batch-update-chart-of-account-v2-dto
- name: BatchUpdateChartOfAccountV2ResponseDto
  property_count: 5
  slug: fis-batch-update-chart-of-account-v2-response-dto
- name: BatchUpdateCustomerResponseDto
  property_count: 5
  slug: fis-batch-update-customer-response-dto
- name: BusinessValuationResponseDto
  property_count: 2
  slug: fis-business-valuation-response-dto
- name: BusinessValuationResponseV2Dto
  property_count: 2
  slug: fis-business-valuation-response-v2-dto
- name: CashflowStatementsResponseDto
  property_count: 3
  slug: fis-cashflow-statements-response-dto
- name: ConnectionsResponseDto
  property_count: 2
  slug: fis-connections-response-dto
- name: ConnectionsResponseDtoV2
  property_count: 2
  slug: fis-connections-response-dto-v2
- name: CreditRatingsResponseDto
  property_count: 2
  slug: fis-credit-ratings-response-dto
- name: CreditRatingsResponseV2Dto
  property_count: 2
  slug: fis-credit-ratings-response-v2-dto
- name: CreditScoresResponseDto
  property_count: 2
  slug: fis-credit-scores-response-dto
- name: CreditScoresResponseV2Dto
  property_count: 2
  slug: fis-credit-scores-response-v2-dto
- name: DataStatusResponseDto
  property_count: 2
  slug: fis-data-status-response-dto
- name: DataStatusResponseV2Dto
  property_count: 3
  slug: fis-data-status-response-v2-dto
- name: DataSyncDto
  property_count: 4
  slug: fis-data-sync-dto
- name: DataSyncResponseDto
  property_count: 5
  slug: fis-data-sync-response-dto
- name: DataSyncResponseV2Dto
  property_count: 7
  slug: fis-data-sync-response-v2-dto
- name: DataSyncV2Dto
  property_count: 4
  slug: fis-data-sync-v2-dto
- name: DeleteStatusResponseV2Dto
  property_count: 2
  slug: fis-delete-status-response-v2-dto
- name: DisableConnectionDto
  property_count: 1
  slug: fis-disable-connection-dto
- name: DisconnectResponseDto
  property_count: 6
  slug: fis-disconnect-response-dto
- name: FinancialBenchmarkingsResponseDto
  property_count: 2
  slug: fis-financial-benchmarkings-response-dto
- name: FinancialForecastResponseV1Dto
  property_count: 2
  slug: fis-financial-forecast-response-v1-dto
- name: FinancialForecastResponseV2Dto
  property_count: 2
  slug: fis-financial-forecast-response-v2-dto
- name: FinancialFraudRiskResponseDto
  property_count: 2
  slug: fis-financial-fraud-risk-response-dto
- name: FinancialFraudRiskResponseV2Dto
  property_count: 2
  slug: fis-financial-fraud-risk-response-v2-dto
- name: FinancialRatiosResponseDto
  property_count: 3
  slug: fis-financial-ratios-response-dto
- name: FinancialRatiosResponseV2Dto
  property_count: 3
  slug: fis-financial-ratios-response-v2-dto
- name: GetAttachmentResponseV1Dto
  property_count: 2
  slug: fis-get-attachment-response-v1-dto
- name: GetAttachmentV2ResponseDto
  property_count: 3
  slug: fis-get-attachment-v2-response-dto
- name: GetBankAccountResponseDto
  property_count: 4
  slug: fis-get-bank-account-response-dto
- name: GetBankTransactionsResponseDto
  property_count: 3
  slug: fis-get-bank-transactions-response-dto
- name: GetBankTransfersResponseDto
  property_count: 4
  slug: fis-get-bank-transfers-response-dto
- name: GetBillCreditNoteResponseDto
  property_count: 4
  slug: fis-get-bill-credit-note-response-dto
- name: GetBillPaymentResponseDto
  property_count: 4
  slug: fis-get-bill-payment-response-dto
- name: GetBudgetResponseV2Dto
  property_count: 3
  slug: fis-get-budget-response-v2-dto
- name: GetChartOfAccountsResponseV1Dto
  property_count: 4
  slug: fis-get-chart-of-accounts-response-v1-dto
- name: GetContactResponseDto
  property_count: 3
  slug: fis-get-contact-response-dto
- name: GetCustomerBankAccountResponseV2Dto
  property_count: 3
  slug: fis-get-customer-bank-account-response-v2-dto
- name: GetCustomerResponseDto
  property_count: 4
  slug: fis-get-customer-response-dto
- name: GetDepositResponseDto
  property_count: 4
  slug: fis-get-deposit-response-dto
- name: GetDepositResponseV2Dto
  property_count: 3
  slug: fis-get-deposit-response-v2-dto
- name: GetDisputeResponseDto
  property_count: 4
  slug: fis-get-dispute-response-dto
- name: GetDisputeResponseV2Dto
  property_count: 4
  slug: fis-get-dispute-response-v2-dto
- name: GetEstimateResponseDto
  property_count: 4
  slug: fis-get-estimate-response-dto
- name: GetEstimateResponseV2Dto
  property_count: 3
  slug: fis-get-estimate-response-v2-dto
- name: GetExpenseResponseV2Dto
  property_count: 3
  slug: fis-get-expense-response-v2-dto
- name: IncomeStatementsResponseDto
  property_count: 3
  slug: fis-income-statements-response-dto
- name: PaymentRequest
  property_count: 8
  slug: fis-payment-request
- name: FIS Payment
  property_count: 15
  slug: fis-payment
- name: PostBillPaymentRequestResponseV2Dto
  property_count: 7
  slug: fis-post-bill-payment-request-response-v2-dto
- name: PostBusinessesResponseDto
  property_count: 6
  slug: fis-post-businesses-response-dto
- name: PostBusinessesResponseDtoV2
  property_count: 6
  slug: fis-post-businesses-response-dto-v2
- name: PushAttachmentResponseV1Dto
  property_count: 6
  slug: fis-push-attachment-response-v1-dto
- name: PushAttachmentV1Dto
  property_count: 3
  slug: fis-push-attachment-v1-dto
- name: PushAttachmentV2Dto
  property_count: 3
  slug: fis-push-attachment-v2-dto
- name: PushAttachmentV2ResponseDto
  property_count: 7
  slug: fis-push-attachment-v2-response-dto
- name: PushBankAccountResponseV2Dto
  property_count: 7
  slug: fis-push-bank-account-response-v2-dto
- name: PushBankTransactionResponseDto
  property_count: 3
  slug: fis-push-bank-transaction-response-dto
- name: PushBankTransactionResponseV2Dto
  property_count: 7
  slug: fis-push-bank-transaction-response-v2-dto
- name: PushBankTransfersResponseDto
  property_count: 6
  slug: fis-push-bank-transfers-response-dto
- name: PushBankTransfersResponseV2Dto
  property_count: 7
  slug: fis-push-bank-transfers-response-v2-dto
- name: PushBillCreditNoteResponseDto
  property_count: 6
  slug: fis-push-bill-credit-note-response-dto
- name: PushBillCreditNoteResponseV2Dto
  property_count: 7
  slug: fis-push-bill-credit-note-response-v2-dto
- name: PushBillPaymentResponseDto
  property_count: 6
  slug: fis-push-bill-payment-response-dto
- name: PushBillPaymentResponseV2Dto
  property_count: 7
  slug: fis-push-bill-payment-response-v2-dto
- name: PushBillResponseDto
  property_count: 6
  slug: fis-push-bill-response-dto
- name: PushBillResponseV2Dto
  property_count: 7
  slug: fis-push-bill-response-v2-dto
- name: PushChartOfAccountV1Dto
  property_count: 2
  slug: fis-push-chart-of-account-v1-dto
- name: PushChartOfAccountV1ResponseDto
  property_count: 6
  slug: fis-push-chart-of-account-v1-response-dto
- name: PushChartOfAccountV2ResponseDto
  property_count: 7
  slug: fis-push-chart-of-account-v2-response-dto
- name: PushCustomerBankAccountResponseDto
  property_count: 7
  slug: fis-push-customer-bank-account-response-dto
- name: PushCustomerV1Dto
  property_count: 2
  slug: fis-push-customer-v1-dto
- name: PushCustomerV1ResponseDto
  property_count: 6
  slug: fis-push-customer-v1-response-dto
- name: PushCustomerV2ResponseDto
  property_count: 7
  slug: fis-push-customer-v2-response-dto
- name: PushDepositV1Dto
  property_count: 2
  slug: fis-push-deposit-v1-dto
- name: PushDepositV1ResponseDto
  property_count: 6
  slug: fis-push-deposit-v1-response-dto
- name: PushDepositV2Dto
  property_count: 2
  slug: fis-push-deposit-v2-dto
- name: PushDepositV2ResponseDto
  property_count: 7
  slug: fis-push-deposit-v2-response-dto
- name: PushEstimateV1Dto
  property_count: 2
  slug: fis-push-estimate-v1-dto
- name: PushEstimateV1ResponseDto
  property_count: 6
  slug: fis-push-estimate-v1-response-dto
- name: PushEstimateV2Dto
  property_count: 2
  slug: fis-push-estimate-v2-dto
- name: PushEstimateV2ResponseDto
  property_count: 7
  slug: fis-push-estimate-v2-response-dto
- name: PushExpenseDto
  property_count: 2
  slug: fis-push-expense-dto
- name: PushExpenseeResponseDto
  property_count: 7
  slug: fis-push-expensee-response-dto
- name: PushFileUploadDto
  property_count: 2
  slug: fis-push-file-upload-dto
- name: PushFileUploadResponseDto
  property_count: 6
  slug: fis-push-file-upload-response-dto
- name: PushStatusResponseDto
  property_count: 3
  slug: fis-push-status-response-dto
- name: PushStatusResponseV2Dto
  property_count: 3
  slug: fis-push-status-response-v2-dto
- name: PushUpdateCustomerV1Dto
  property_count: 2
  slug: fis-push-update-customer-v1-dto
- name: PutBusinessesResponseDto
  property_count: 7
  slug: fis-put-businesses-response-dto
- name: PutBusinessesResponseDtoV2
  property_count: 7
  slug: fis-put-businesses-response-dto-v2
- name: PutCustomerV1ResponseDto
  property_count: 6
  slug: fis-put-customer-v1-response-dto
- name: PutCustomerV2ResponseDto
  property_count: 7
  slug: fis-put-customer-v2-response-dto
- name: SyncInfoResponseV2Dto
  property_count: 2
  slug: fis-sync-info-response-v2-dto
- name: TransactionList
  property_count: 3
  slug: fis-transaction-list
- name: UpdateBankTransactionResponseDto
  property_count: 7
  slug: fis-update-bank-transaction-response-dto
- name: UpdateBillPaymentResponseV2Dto
  property_count: 7
  slug: fis-update-bill-payment-response-v2-dto
- name: UpdateBillsResponseV1Dto
  property_count: 6
  slug: fis-update-bills-response-v1-dto
- name: UpdateBillsResponseV2Dto
  property_count: 7
  slug: fis-update-bills-response-v2-dto
- name: UpdateChartOfAccountV2ResponseDto
  property_count: 7
  slug: fis-update-chart-of-account-v2-response-dto
- name: WireTransferRequest
  property_count: 7
  slug: fis-wire-transfer-request
- name: WireTransfer
  property_count: 12
  slug: fis-wire-transfer
jsonld:
- class_count: 12
  name: Fis Context
  property_count: 10
  slug: fis-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.railz.ai over HTTP requiring OAuth.
  name: FIS Global MCP Server
  slug: fis-accounting-data-as-a-service-docs
modified: '2026-09-10'
name: FIS Global
nav: Providers
network: true
overview: 'FIS Global publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 85 APIs, including Accounts API, ACH API, Payments API, and 82 more. Tagged areas include Banking, Core Banking, Financial Services, Payments, and Fintech.


  The FIS Global catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  FIS Global''s developer surface includes authentication, sandbox, changelog, documentation, API reference, getting-started guide, signup flow, and 45 more developer resources.'
plans:
- name: FIS Global Plans Pricing
  plan_count: 2
  slug: fis-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: FIS Global Rate Limits
  slug: fis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FIS Global — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fis-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: FIS Global API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 5
  slug: fis-rules
scopes:
- name: FIS Global Scopes
  scope_count: 3
  slug: fis-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 20.4
      score: 37.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.28
  coverage:
    artifact_dirs: 43
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 81.9
    developer_ergonomics: 45.9
    discoverability: 66.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 93.9
      derived: 0
      marker_coverage: 93.9
      total: 82
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 37.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fis/fis-2026-06-20T181251.png
security:
- kind: authentication
  name: FIS Global Authentication
  slug: fis-authentication
  summary_line: http/basic · 2 schemes
- kind: domain-security
  name: FIS Global Domain Security
  slug: fis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FIS Global Vulnerability Disclosure
  slug: fis-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
- kind: trust-center
  name: FIS Global Trust Center
  slug: fis-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: fis-onboard-a-business-connection
  slug: fis-onboard-a-business-connection
  url: https://artifacts.apis.io/fis/skills/fis-onboard-a-business-connection.md
- name: fis-push-a-record-into-the-ledger
  slug: fis-push-a-record-into-the-ledger
  url: https://artifacts.apis.io/fis/skills/fis-push-a-record-into-the-ledger.md
- name: fis-read-a-customers-financials
  slug: fis-read-a-customers-financials
  url: https://artifacts.apis.io/fis/skills/fis-read-a-customers-financials.md
slug: fis
tags:
- Banking
- Core Banking
- Financial Services
- Payments
- Fintech
website: https://www.fisglobal.com/
---
