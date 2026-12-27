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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: QuickBooks Agentic Access
  operation_count: 187
  slug: quickbooks-agentic-access
  summary_line: 187 operations · 58 acting
api_count: 2
apis:
- description: GraphQL API for QuickBooks Online served from a single endpoint, https://api.intuit.com/graphql, covering the premium Projects, Custom Fields, Sales Tax and Sales Order APIs and payroll compensation u
  name: QuickBooks Online GraphQL API
  slug: graphql
- description: SOAP contract for the QuickBooks Web Connector, the Windows application that lets a web service exchange qbXML with QuickBooks Desktop. The integrating developer's web service implements the methods d
  name: QuickBooks Web Connector (QBWC) SOAP Service
  slug: web-connector
- description: 'GraphQL API for QuickBooks Online Payroll data exposed through QuickBooks Workforce: company information, employees, compensation, payslips, benefits, deductions and pensions, served from the single e'
  name: QuickBooks Workforce Payroll API
  slug: payroll
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: Accounts are what businesses use to track transactions. Accounts can track money coming in (income or revenue) and going out (expenses). They can also track the value of things (assets), like vehicles
  name: QuickBooks Account API
  phrasing_intents:
  - id: createAccount
    intent: Create or fully update an account
    question: How do I add a new bank or expense account to my QuickBooks Online chart of accounts?
  - id: query
    intent: Query QuickBooks entities
    question: Can I run a SELECT query against QuickBooks entities?
  - id: readAccount
    intent: Get an account
    question: How do I look up an account by ID?
  phrasing_ops: 3
  slug: quickbooks-account-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the account list detail report from the QuickBooks Online Report Service.
  name: QuickBooks Account List Detail API
  phrasing_intents:
  - id: queryAccountListDetail
    intent: List accounts with detail
    question: What accounts exist in my QuickBooks company?
  phrasing_ops: 1
  slug: quickbooks-accountlistdetail-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the AP Aging Detail report from the QuickBooks Online Report Service.
  name: QuickBooks AP Aging Detail API
  phrasing_intents:
  - id: queryAPAgingDetail
    intent: Get a report of payables aging detail
    question: Which vendors owe us money and how much?
  phrasing_ops: 1
  slug: quickbooks-apagingdetail-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the AP Aging summary report from the QuickBooks Online Report Service.
  name: QuickBooks AP Aging Summary API
  phrasing_intents:
  - id: queryAPAgingSummary
    intent: Get an aging summary of payables
    question: How much do I owe vendors right now?
  phrasing_ops: 1
  slug: quickbooks-apagingsummary-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the AR Aging Detail report from the QuickBooks Online Report Service.
  name: QuickBooks AR Aging Detail API
  phrasing_intents:
  - id: queryARAgingDetail
    intent: Get an aged receivables detail report
    question: Can I see which customer invoices are past due and how much?
  phrasing_ops: 1
  slug: quickbooks-aragingdetail-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the AR Aging Summary report from the QuickBooks Online Report Service.
  name: QuickBooks AR Aging Summary API
  phrasing_intents:
  - id: queryARAgingSummary
    intent: Get an aged receivables report
    question: How much does each customer owe me, aged by days?
  phrasing_ops: 1
  slug: quickbooks-aragingsummary-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: This page covers the Attachable, Upload, and Download resources used for attachment management. Attachments are supplemental information linked to a transaction or Item object. They can be files, note
  name: QuickBooks Attachable API
  phrasing_intents:
  - id: query
    intent: Run a query against a company's data
    question: How do I run a SELECT query against a QuickBooks Online company?
  - id: createAttachable
    intent: Create, update or delete a note attachable
    question: How do I attach a note to an invoice or other QuickBooks object?
  - id: downloadAttachable
    intent: Download an attachment
    question: How do I download a file that was attached to a transaction?
  - id: readAttachable
    intent: Read a note attachment
    question: What text does an existing note attachment contain?
  - id: uploadAttachable
    intent: Upload a file attachment
    question: How do I upload a file and link it to a transaction?
  phrasing_ops: 5
  slug: quickbooks-attachable-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to query the Balance Sheet report from the QuickBooks Online Report Service.
  name: QuickBooks Balance Sheet API
  phrasing_intents:
  - id: queryBalanceSheet
    intent: Run a balance sheet report
    question: What is my company's balance sheet for a date range?
  phrasing_ops: 1
  slug: quickbooks-balancesheet-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: 'The batch operation enables an application to perform multiple operations in a single request. For example, in a single batch request an application can create a customer, update an invoice, and read '
  name: QuickBooks Batch API
  phrasing_intents:
  - id: defaultBatch
    intent: Run a batch of QuickBooks requests
    question: How do I send several QuickBooks requests in one call?
  phrasing_ops: 1
  slug: quickbooks-batch-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A Bill object is an AP transaction representing a request-for-payment from a third party for goods/services rendered, received, or both.
  name: QuickBooks Bill API
  phrasing_intents:
  - id: query
    intent: Query any entity with a SELECT statement
    question: How do I run a SELECT query against a QuickBooks Online company?
  - id: createBill
    intent: Create or update a vendor bill
    question: How do I record an invoice from a supplier in QuickBooks?
  - id: readBill
    intent: Read a bill
    question: What are the details of a bill I already created?
  phrasing_ops: 3
  slug: quickbooks-bill-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A BillPayment object represents the payment transaction for a bill that the business owner receives from a vendor for goods or services purchased from the vendor. QuickBooks Online supports bill payme
  name: QuickBooks Bill Payment API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I pull bill payments from QuickBooks with a SELECT statement?
  - id: createBillPayment
    intent: Create a bill payment
    question: How do I pay a supplier's bill in QuickBooks Online?
  - id: readBillPayment
    intent: Get a bill payment
    question: What amounts and dates are on a bill payment?
  phrasing_ops: 3
  slug: quickbooks-billpayment-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The Budget endpoint allows you to retrieve the current state of budgets already set up in the user's company file. A budget allows for an amount to be assigned on a monthly, quarterly, or annual basis
  name: QuickBooks Budget API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks entities?
  - id: createBudget
    intent: Create, update or delete a QuickBooks budget
    question: How do I remove a budget from my QuickBooks company using its Id and SyncToken?
  - id: readBudget
    intent: Read a budget
    question: How do I see the details of one budget?
  phrasing_ops: 3
  slug: quickbooks-budget-api
- baseURL: https://api.intuit.com
  baseurl_source: declared
  description: The card entity lets you create and store credit and debit card objects. Apps can store and use credit cards as a payment method for payment processing via the charges entity. Keep in mind, the card e
  name: QuickBooks Cards API
  phrasing_intents:
  - id: createCards
    intent: Store a new card for a customer
    question: How do I save a new credit card for a customer?
  - id: readCards
    intent: List a customer's stored cards
    question: Which credit and debit cards have I stored for a customer?
  - id: createCardFromToken
    intent: Create a card from a stored token
    question: Can I turn a stored token into a card object?
  - id: deleteCards
    intent: Delete a stored card
    question: How do I remove a card from a customer?
  - id: getDetailsAboutCard
    intent: Get a stored card's details
    question: What details are stored for a particular card?
  phrasing_ops: 5
  slug: quickbooks-cards-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The change data capture (cdc) operation returns a list of objects that have changed since a specified time. This operation is for an app that periodically polls data services in order to refresh its l
  name: QuickBooks Change Data Capture API
  phrasing_intents:
  - id: defaultChangeDataCapture
    intent: List entities changed since a date
    question: Which records in my QuickBooks company changed since a given date?
  phrasing_ops: 1
  slug: quickbooks-changedatacapture-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A change order represents a modification to the scope of work on an existing project estimate. It captures additions or deletions to the original contracted work, and rolls up into the project's total
  name: QuickBooks Change Order API
  phrasing_intents:
  - id: createChangeOrder
    intent: Create a change order for a project
    question: How do I add a change order to a project's parent estimate in QuickBooks?
  - id: readChangeOrder
    intent: Get a change order
    question: How do I view a change order I created?
  phrasing_ops: 2
  slug: quickbooks-changeorder-api
- baseURL: https://api.intuit.com
  baseurl_source: declared
  description: 'The charge entity lets you process, authorize, and capture payments for transactions (i.e. invoices and sales receipts) using credit cards and debit cards. Note: This entity can only be used for US-ba'
  name: QuickBooks Charges API
  phrasing_intents:
  - id: createCharges
    intent: Charge a customer's card
    question: How do I charge a customer's card through QuickBooks Payments?
  - id: readCharges
    intent: Get a refund on a charge
    question: What was refunded on a charge and how much?
  - id: getDetailsAboutCharge
    intent: Get a charge
    question: Was a charge captured or still pending?
  - id: updateCharges
    intent: Refund a charge
    question: How do I refund a customer's charge?
  - id: captureCharge
    intent: Capture a pending charge
    question: How do I capture a charge that's pending authorization?
  - id: voidCharges
    intent: Void a pending charge
    question: How do I cancel a charge that hasn't settled yet?
  phrasing_ops: 6
  slug: quickbooks-charges-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: Class objects provide a way to track different segments of the business so they're not tied to a particular client or project. For example, you can define classes to break down the income and expenses
  name: QuickBooks Class API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks classes?
  - id: createClass
    intent: Create or update a class
    question: How do I create a class for tracking?
  - id: readClass
    intent: Get a class
    question: What are the details of a class?
  phrasing_ops: 3
  slug: quickbooks-class-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: Applicable only for those companies that enable multicurrency, a companycurrency object defines a currency that is active in the QuickBooks Online company. One or more companycurrency objects are acti
  name: QuickBooks Company Currency API
  phrasing_intents:
  - id: query
    intent: Run a query across company data
    question: How do I pull the company's base and default currencies from QuickBooks?
  - id: createCompanyCurrency
    intent: Set or update the company currency
    question: How do I change the base currency of my company?
  - id: readCompanyCurrency
    intent: Get the company currency settings
    question: What base and default currencies does the company use?
  phrasing_ops: 3
  slug: quickbooks-companycurrency-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The CompanyInfo object contains basic company information. In QuickBooks, company info and preferences are displayed in the same place under preferences, so it may be confusing to figure out from user
  name: QuickBooks Company Info API
  phrasing_intents:
  - id: query
    intent: Run a SELECT query against company data
    question: How do I pull the company's legal address and fiscal year start month from QuickBooks?
  - id: readCompanyInfo
    intent: Get the company's profile details
    question: What is the company's name, address and fiscal year start month?
  - id: updateCompanyInfo
    intent: Update the company's profile
    question: How do I change the company's name or address?
  phrasing_ops: 3
  slug: quickbooks-companyinfo-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: Represents a financial transaction to record a Credit Card balance payment in QuickBooks Online. It provides an easy way for users to move money from a Bank account to a Credit Card account. It is ess
  name: QuickBooks Credit Card Payment API
  phrasing_intents:
  - id: query
    intent: Run a query over credit card payments
    question: Can I run a SELECT query against credit card payments in QuickBooks Online?
  - id: createCreditCardPayment
    intent: Update or delete a credit card payment
    question: How do I update an existing credit card payment record in a QuickBooks Online company?
  - id: readCreditCardPayment
    intent: Get a credit card payment
    question: Can I look up one credit card payment by its ID?
  phrasing_ops: 3
  slug: quickbooks-creditcardpayment-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The CreditMemo object is a financial transaction representing a refund or credit of payment or part of a payment for goods or services that have been sold.
  name: QuickBooks Credit Memo API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I find credit memos issued to a customer?
  - id: createCreditMemo
    intent: Create, update or delete a credit memo
    question: How do I issue a new credit memo to a customer?
  - id: pdfCreditMemo
    intent: Download a credit memo as PDF
    question: Can I get a credit memo as a PDF to send to a customer?
  - id: readCreditMemo
    intent: Read a credit memo
    question: What are the details of a credit memo I issued?
  - id: sendCreditMemo
    intent: Email a credit memo to a customer
    question: How do I email a credit memo to a customer from QuickBooks?
  phrasing_ops: 5
  slug: quickbooks-creditmemo-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: 'A customer is a consumer of the service or product that your business offers. An individual customer can have an underlying nested structure, with a parent customer (the top-level object) having zero '
  name: QuickBooks Customer API
  phrasing_intents:
  - id: query
    intent: Query QuickBooks entities with a SELECT statement
    question: How do I find customers whose balance is over a certain amount?
  - id: createCustomer
    intent: Create or fully update a customer
    question: How do I add a new customer to QuickBooks Online?
  - id: readCustomer
    intent: Get a customer's details
    question: How do I look up one customer's details by ID?
  phrasing_ops: 3
  slug: quickbooks-customer-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Customer Balance report from the QuickBooks Online Report Service.
  name: QuickBooks Customer Balance API
  phrasing_intents:
  - id: queryCustomerBalance
    intent: Get customer balances as a report
    question: How much does each customer owe me right now?
  phrasing_ops: 1
  slug: quickbooks-customerbalance-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Customer Balance Detail report from the QuickBooks Online Report Service.
  name: QuickBooks Customer Balance Detail API
  phrasing_intents:
  - id: queryCustomerBalanceDetail
    intent: Get a customer balance detail report
    question: How much does each customer owe me, aged by due date?
  phrasing_ops: 1
  slug: quickbooks-customerbalancedetail-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Customer Income report from the QuickBooks Online Report Service.
  name: QuickBooks Customer Income API
  phrasing_intents:
  - id: queryCustomerIncome
    intent: Report customer income
    question: How much has each customer paid me this quarter?
  phrasing_ops: 1
  slug: quickbooks-customerincome-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: Customer types allow categorizing customers in ways that are meaningful to the business. For example, one could set up customer types so that they indicate which industry a customer represents, a cust
  name: QuickBooks Customer Type API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks Online query
    question: How do I run a SELECT query against QuickBooks Online?
  - id: readCustomerType
    intent: Get a custom customer type
    question: What are the details of a custom customer type?
  phrasing_ops: 2
  slug: quickbooks-customertype-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The Department resource provides a way to track transactions based on physical locations such as stores, sales regions, or countries. As you create sales and expense transactions, consistently designa
  name: QuickBooks Department API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks entities?
  - id: createDepartment
    intent: Create or fully update a department
    question: How do I create a new department?
  - id: readDepartment
    intent: Get a department
    question: How do I look up one department by ID?
  phrasing_ops: 3
  slug: quickbooks-department-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A deposit object is a transaction that records one or more deposits of the following types:A customer payment, originally held in the Undeposited Funds account, into the Asset Account specified by the
  name: QuickBooks Deposit API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks entities?
  - id: createDeposit
    intent: Record a deposit
    question: How do I record a deposit into a bank account?
  - id: readDeposit
    intent: Get a deposit
    question: How do I see the details of a deposit I recorded?
  phrasing_ops: 3
  slug: quickbooks-deposit-api
- baseURL: https://api.intuit.com
  baseurl_source: declared
  description: 'The eCheck entity lets you create and store eCheck objects. Apps can store and use bank accounts as a payment method for payment processing via the charges entity. Note: This entity can only be used f'
  name: QuickBooks E Checks API
  phrasing_intents:
  - id: createEChecks
    intent: Debit a bank account with an eCheck
    question: How do I take a customer's bank account and debit it as an eCheck?
  - id: readEChecks
    intent: Get refunded eCheck details
    question: What happened to a refund on an eCheck?
  - id: getECheckDetails
    intent: Get an eCheck transaction
    question: How do I see the details of an eCheck?
  - id: voidEChecks
    intent: Refund an eCheck
    question: How do I refund an eCheck?
  phrasing_ops: 4
  slug: quickbooks-echecks-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: An Employee object represents a person working for the company. If you are looking to create a Contractor via API, refer how to create a Vendor object, with Vendor1099 field set to true.The DisplayNam
  name: QuickBooks Employee API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: Can I run a SELECT query against employees and other entities in one call?
  - id: createEmployee
    intent: Create or fully update an employee
    question: How do I add a new employee to QuickBooks?
  - id: readEmployee
    intent: Get an employee record
    question: What details are stored for a single employee?
  phrasing_ops: 3
  slug: quickbooks-employee-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The Entitlements resource retrieves the features available to a company, identified by the company's realmID. The features available are determined by the type of company established during QuickBooks
  name: QuickBooks Entitlements API
  phrasing_intents:
  - id: readEntitlements
    intent: Read a company's entitlements
    question: Which features and products is my company entitled to?
  phrasing_ops: 1
  slug: quickbooks-entitlements-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The Estimate represents a proposal for a financial transaction from a business to a customer for goods or services proposed to be sold, including proposed pricing.
  name: QuickBooks Estimate API
  phrasing_intents:
  - id: query
    intent: Run a query across QuickBooks entities
    question: How do I pull estimates and customers together in one query?
  - id: createEstimate
    intent: Create, update or delete an estimate
    question: Can I draft a new estimate for a customer in QuickBooks before invoicing them?
  - id: pdfEstimate
    intent: Get an estimate as a PDF
    question: Can I download an estimate as a PDF?
  - id: readEstimate
    intent: Read an estimate
    question: What items and totals are on a specific estimate?
  - id: sendEstimate
    intent: Send an estimate to a customer
    question: How do I email an estimate to a customer?
  phrasing_ops: 5
  slug: quickbooks-estimate-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: 'The information below provides a reference on how to access the General Ledger Detail report from the QuickBooks Report Service. For each specified account, the report shows all the transactions that '
  name: QuickBooks General Ledger API
  phrasing_intents:
  - id: queryGeneralLedger
    intent: Get a general ledger report
    question: How do I pull the general ledger for a date range?
  phrasing_ops: 1
  slug: quickbooks-generalledger-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: InventoryAdjustment provides a way for customers to change the quantity of inventory items for various reasons, such as damage, stock write-off, shrinkage, or expiration. The change in quantity automa
  name: QuickBooks Inventory Adjustment API
  phrasing_intents:
  - id: createInventoryAdjustment
    intent: Create, update or delete an inventory adjustment
    question: How do I record a stock count change as a new inventory adjustment in QuickBooks?
  - id: readInventoryAdjustment
    intent: View an inventory adjustment
    question: What was the reason and amount of a specific inventory adjustment?
  phrasing_ops: 2
  slug: quickbooks-inventoryadjustment-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Inventory Valuation Detail report from the QuickBooks Online Report Service.
  name: QuickBooks Inventory Valuation Detail API
  phrasing_intents:
  - id: queryInventoryValuationDetail
    intent: Get inventory valuation by item
    question: How much is each item in my inventory worth?
  phrasing_ops: 1
  slug: quickbooks-inventoryvaluationdetail-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Inventory Valuation summary report from the QuickBooks Online Report Service.
  name: QuickBooks Inventory Valuation Summary API
  phrasing_intents:
  - id: queryInventoryValuationSummary
    intent: Get inventory valuation by item
    question: How much is my inventory worth by item?
  phrasing_ops: 1
  slug: quickbooks-inventoryvaluationsummary-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: An Invoice represents a sales form where the customer pays for a product or service later.
  name: QuickBooks Invoice API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks entities?
  - id: createInvoice
    intent: Create, delete or void an invoice
    question: How do I create an invoice for a customer?
  - id: pdfInvoice
    intent: Download an invoice as PDF
    question: How do I get an invoice as a PDF?
  - id: readInvoice
    intent: Get an invoice's details
    question: What are the line items and totals on an invoice?
  - id: sendInvoice
    intent: Email an invoice to a customer
    question: How do I email an invoice to a customer?
  phrasing_ops: 5
  slug: quickbooks-invoice-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: An item is a thing that your company buys, sells, or re-sells, such as products and services. An item is shown as a line on an invoice or other sales form. The Item.Type attribute, which specifies how
  name: QuickBooks Item API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks items?
  - id: createItem
    intent: Create or update an item
    question: How do I add a new item to QuickBooks?
  - id: readItem
    intent: Get an item
    question: How do I look up one item by ID?
  phrasing_ops: 3
  slug: quickbooks-item-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the journal report from the QuickBooks Online Report Service. This report presents a summary of the journal code ledgers.
  name: QuickBooks Journal Report API
  phrasing_intents:
  - id: queryJournalReport
    intent: Run a journal report
    question: Can I get a journal report for a date range?
  phrasing_ops: 1
  slug: quickbooks-journalreport-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: 'A Payment object records a payment in QuickBooks. The payment can be applied for a particular customer against multiple Invoices and Credit Memos. It can also be created without any Invoice or Credit '
  name: QuickBooks Payment API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks entities?
  - id: createPayment
    intent: Record a payment
    question: How do I record a payment from a customer?
  - id: pdfPayment
    intent: Get a payment as a PDF
    question: Can I download a payment as a PDF?
  - id: readPayment
    intent: Get a payment
    question: What are the details of a payment I recorded?
  - id: sendPayment
    intent: Email a payment to a recipient
    question: How do I email a payment to a customer?
  phrasing_ops: 5
  slug: quickbooks-payment-api
- baseURL: https://api.intuit.com
  baseurl_source: declared
  description: Payments receipts are created for each invoice once the payment is received.
  name: QuickBooks Payment Receipt API
  phrasing_intents:
  - id: readPaymentReceipt
    intent: Get a payment receipt
    question: Can I download the receipt for a payment by its client transaction ID?
  phrasing_ops: 1
  slug: quickbooks-paymentreceipt-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The Preferences resource represents a set of company preferences that control application behavior in QuickBooks Online. They are mostly exposed as read-only through the Preferences endpoint with only
  name: QuickBooks Preferences API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks Online query
    question: How do I run a SELECT query against QuickBooks Online?
  - id: readPreferences
    intent: Get a company's preferences
    question: What preferences are set for my company?
  - id: updatePreferences
    intent: Save company preferences for a QuickBooks Online company
    question: How do I change the default sales form or address format for a company?
  phrasing_ops: 3
  slug: quickbooks-preferences-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Profit and Loss Summary report from the QuickBooks Online Report Service.
  name: QuickBooks Profit And Loss API
  phrasing_intents:
  - id: queryProfitAndLoss
    intent: Run a profit and loss report
    question: How do I see my profit and loss for a date range?
  phrasing_ops: 1
  slug: quickbooks-profitandloss-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Profit and Loss Detail report from the QuickBooks Online Report Service.
  name: QuickBooks Profit And Loss Detail API
  phrasing_intents:
  - id: queryProfitAndLossDetail
    intent: Get a profit and loss detail report
    question: How do I see a profit and loss detail report for one customer?
  phrasing_ops: 1
  slug: quickbooks-profitandlossdetail-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A Purchase object represents an expense, such as a purchase made from a vendor. Of note, You must specify an AccountRef for all purchases. The TotalAmtattribute must add up to sum of Line.Amount attri
  name: QuickBooks Purchase API
  phrasing_intents:
  - id: query
    intent: Query purchases and other entities
    question: How do I find purchases made to a specific account?
  - id: createPurchase
    intent: Record a purchase into QuickBooks
    question: How do I record a purchase I made with a vendor?
  - id: readPurchase
    intent: Get a purchase
    question: How do I look up one purchase by ID?
  phrasing_ops: 3
  slug: quickbooks-purchase-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: 'A RecurringTransaction object refers to scheduling the creation of transactions, setting up reminders, and creating transaction templates for later use. This feature is available in QuickBooks Online '
  name: QuickBooks Recurring Transaction API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query on a QuickBooks entity?
  - id: createRecurringTransaction
    intent: Create a recurring transaction
    question: How do I set up a recurring deposit or invoice?
  - id: readRecurringTransaction
    intent: Read a recurring transaction
    question: How do I see the details of one recurring transaction?
  phrasing_ops: 3
  slug: quickbooks-recurringtransaction-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A RefundReceipt object represents a refund to the customer for a product or service that was provided.
  name: QuickBooks Refund Receipt API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks entities?
  - id: createRefundReceipt
    intent: Record a refund receipt
    question: How do I record a refund to a customer?
  - id: pdfRefundReceipt
    intent: Get a refund receipt as a PDF
    question: How do I download a refund receipt as a PDF?
  - id: readRefundReceipt
    intent: Read a refund receipt
    question: What lines and totals are on a refund receipt?
  - id: sendRefundReceipt
    intent: Email a refund receipt to a customer
    question: How do I email a customer the receipt for a refund I issued?
  phrasing_ops: 5
  slug: quickbooks-refundreceipt-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A Reimburse Charge is a billable Expense. This happens when you mark your Expense/Bill lines as Billable to some customer to be invoiced later.
  name: QuickBooks Reimburse Charge API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks Online query
    question: How do I run a SELECT query against QuickBooks Online?
  - id: readReimburseCharge
    intent: Get a reimburse charge
    question: How do I look up one reimburse charge by its ID?
  phrasing_ops: 2
  slug: quickbooks-reimbursecharge-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the sales by class summary report from the QuickBooks Online Report Service.
  name: QuickBooks Sales By Class Summary API
  phrasing_intents:
  - id: querySalesByClassSummary
    intent: Summarize sales by class
    question: How much has each class sold in a period?
  phrasing_ops: 1
  slug: quickbooks-salesbyclasssummary-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Sales by Customer report from the QuickBooks Online Report Service.
  name: QuickBooks Sales By Customer API
  phrasing_intents:
  - id: querySalesByCustomer
    intent: Report sales by customer
    question: How much has each customer sold to me?
  phrasing_ops: 1
  slug: quickbooks-salesbycustomer-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Sales by Department report from the QuickBooks Online Report Service.
  name: QuickBooks Sales By Department API
  phrasing_intents:
  - id: querySalesByDepartment
    intent: Report sales by department
    question: How much has each department sold this quarter?
  phrasing_ops: 1
  slug: quickbooks-salesbydepartment-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Sales by Product report from the QuickBooks Online Report Service.
  name: QuickBooks Sales By Product API
  phrasing_intents:
  - id: querySalesByProduct
    intent: Show sales by product
    question: How much has each item sold in a company?
  phrasing_ops: 1
  slug: quickbooks-salesbyproduct-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A SalesReceipt object represents the sales receipt that is given to a customer. A sales receipt is similar to an invoice. However, for a sales receipt, payment is received as part of the sale of goods
  name: QuickBooks Sales Receipt API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I pull all sales receipts from a QuickBooks company?
  - id: createSalesReceipt
    intent: Record a sales receipt
    question: How do I record a sale as a sales receipt?
  - id: pdfSalesReceipt
    intent: Get a sales receipt as a PDF
    question: Can I download a sales receipt as a PDF?
  - id: readSalesReceipt
    intent: Get a sales receipt
    question: How do I look up the details of one sales receipt?
  - id: sendSalesReceipt
    intent: Email a sales receipt
    question: How do I email a customer their sales receipt?
  phrasing_ops: 5
  slug: quickbooks-salesreceipt-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A TaxAgency object is associated with a tax rate and identifies the agency to which that tax rate applies, that is, the entity that collects those taxes. QuickBooks companies based in the US will only
  name: QuickBooks Tax Agency API
  phrasing_intents:
  - id: query
    intent: Run a query against a company's data
    question: How do I pull every customer and invoice from a company's QuickBooks Online data?
  - id: createTaxAgency
    intent: Create a tax agency
    question: How do I register a new tax agency in a company?
  - id: readTaxAgency
    intent: Get a tax agency's details
    question: What details are stored for a tax agency?
  phrasing_ops: 3
  slug: quickbooks-taxagency-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: Tax classification segregates different items into different classifications and the tax classification is one of the key parameters to determine appropriate tax on transactions involving items. Tax c
  name: QuickBooks Tax Classification API
  phrasing_intents:
  - id: readTaxClassification
    intent: Get a tax classification
    question: How do I look up one tax classification by ID?
  - id: readTaxclassificationByParentID
    intent: List tax classifications under a parent
    question: Which tax classifications sit under a parent classification?
  - id: readAllTaxclassifications
    intent: List tax classifications
    question: What tax classifications exist in my QuickBooks Online company?
  phrasing_ops: 3
  slug: quickbooks-taxclassification-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A TaxCode object is used to track the taxable or non-taxable status of products, services, and customers. You can assign a sales tax code to each of your products, services, and customers based on the
  name: QuickBooks Tax Code API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks entities?
  - id: readTaxCode
    intent: Get a tax code
    question: How do I look up a tax code by ID?
  phrasing_ops: 2
  slug: quickbooks-taxcode-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: Tax Payment/Refund made against filed taxReturn. Applicable for AU, CA and UK locales only.
  name: QuickBooks Tax Payment API
  phrasing_intents:
  - id: query
    intent: Run a query against the company data
    question: How do I run a SELECT query against a company's data?
  - id: readTaxPayment
    intent: Get a tax payment or refund
    question: What was the amount of a tax payment made against a filed return?
  phrasing_ops: 2
  slug: quickbooks-taxpayment-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: 'The TaxService resource allows you to perform the following actions: Create a new TaxCode object and specify a list of existing tax rates to be associated to that tax code. To retrieve a list of exist'
  name: QuickBooks Tax Service API
  phrasing_intents:
  - id: createTaxService
    intent: Create a tax code for tax service
    question: How do I add a new tax code for tax service?
  phrasing_ops: 1
  slug: quickbooks-taxservice-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: Applicable for non-US locale companies only. The information below provides a reference on how to access the Tax Summary report from the QuickBooks Online Report Service.
  name: QuickBooks Tax Summary API
  phrasing_intents:
  - id: queryTaxSummary
    intent: Get a tax summary report
    question: Can I get a tax summary report for a specific tax agency?
  phrasing_ops: 1
  slug: quickbooks-taxsummary-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A Term object represents the terms under which a sale is made, typically expressed in the form of days due after the goods are received. Optionally, a discount of the total amount may be applied if pa
  name: QuickBooks Term API
  phrasing_intents:
  - id: query
    intent: Query terms with a SELECT statement
    question: How do I find payment terms defined in QuickBooks Online?
  - id: createTerm
    intent: Create or fully update a payment term
    question: How do I set up a Net 30 payment term in QuickBooks Online?
  - id: readTerm
    intent: Get a payment term
    question: What are the details of a specific payment term?
  phrasing_ops: 3
  slug: quickbooks-term-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The TimeActivity object represents a record of time worked by a vendor or employee.
  name: QuickBooks Time Activity API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks entities?
  - id: createTimeActivity
    intent: Create, update or delete a time activity
    question: How do I log hours worked by an employee for a customer in QuickBooks?
  - id: readTimeActivity
    intent: Get a time activity
    question: How do I look up one time activity?
  phrasing_ops: 3
  slug: quickbooks-timeactivity-api
- baseURL: https://api.intuit.com
  baseurl_source: declared
  description: 'The token entity lets you create opaque containers to mask cardholder''s credit card or bank account info. Your app can use the token to make API calls and process payments without reading or exposing '
  name: QuickBooks Tokens API
  phrasing_intents:
  - id: createTokens
    intent: Create a payment token
    question: How do I tokenize a customer's bank account or card for payments?
  phrasing_ops: 1
  slug: quickbooks-tokens-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Transaction List report from the QuickBooks Online Report Service.
  name: QuickBooks Transaction List API
  phrasing_intents:
  - id: queryTransactionList
    intent: List transactions for a date range
    question: How do I list all transactions in a company's ledger for a date range?
  phrasing_ops: 1
  slug: quickbooks-transactionlist-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Transaction List By Customer report from the QuickBooks Online Report Service.
  name: QuickBooks Transaction List By Customer API
  phrasing_intents:
  - id: queryTransactionListByCustomer
    intent: List a customer's transactions
    question: How do I see all transactions for one customer?
  phrasing_ops: 1
  slug: quickbooks-transactionlistbycustomer-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Transaction List By Vendor report from the QuickBooks Online Report Service.
  name: QuickBooks Transaction List By Vendor API
  phrasing_intents:
  - id: queryTransactionListByVendor
    intent: List transactions by vendor
    question: Which transactions have I paid to a particular vendor?
  phrasing_ops: 1
  slug: quickbooks-transactionlistbyvendor-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Transaction List With Splits report from the QuickBooks Online Report Service.
  name: QuickBooks Transaction List With Splits API
  phrasing_intents:
  - id: queryTransactionListWithSplits
    intent: List transactions with splits
    question: How do I see every transaction and its split lines for a date range?
  phrasing_ops: 1
  slug: quickbooks-transactionlistwithsplits-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A Transfer represents a transaction where funds are moved between two accounts from the company's QuickBooks chart of accounts.
  name: QuickBooks Transfer API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks entities?
  - id: createTransfer
    intent: Create or delete a transfer
    question: How do I transfer balances between accounts in QuickBooks Online?
  - id: readTransfer
    intent: Get a transfer
    question: How do I look up a transfer I created?
  phrasing_ops: 3
  slug: quickbooks-transfer-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Trial Balance report from the QuickBooks Online Report Service. For France-based companies, use TrialBalanceFR as the endpoint.
  name: QuickBooks Trial Balance API
  phrasing_intents:
  - id: queryTrialBalance
    intent: Get a trial balance report
    question: How do I pull a trial balance for a date range?
  phrasing_ops: 1
  slug: quickbooks-trialbalance-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The Vendor object represents the seller from whom your company purchases any service or product.
  name: QuickBooks Vendor API
  phrasing_intents:
  - id: query
    intent: Query vendors and other entities
    question: How do I find vendors by name or email in QuickBooks Online?
  - id: createVendor
    intent: Create or fully update a vendor
    question: How do I add a new vendor to QuickBooks Online?
  - id: readVendor
    intent: Get a vendor's details
    question: How do I look up one vendor's details?
  phrasing_ops: 3
  slug: quickbooks-vendor-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Vendor Balance report from the QuickBooks Online Report Service.
  name: QuickBooks Vendor Balance API
  phrasing_intents:
  - id: queryVendorBalance
    intent: Get vendor balances
    question: How much does each vendor owe me?
  phrasing_ops: 1
  slug: quickbooks-vendorbalance-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Vendor Balance Detail report from the QuickBooks Online Report Service.
  name: QuickBooks Vendor Balance Detail API
  phrasing_intents:
  - id: queryVendorBalanceDetail
    intent: Get a vendor balance detail report
    question: Which vendors owe my company money, and when are their balances due?
  phrasing_ops: 1
  slug: quickbooks-vendorbalancedetail-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The VendorCredit object is an accounts payable transaction that represents a refund or credit of payment for goods or services. It is a credit that a vendor owes you for various reasons such as overpa
  name: QuickBooks Vendor Credit API
  phrasing_intents:
  - id: query
    intent: Run a SELECT query on vendor credits
    question: Which vendor credits have I issued?
  - id: createVendorCredit
    intent: Issue a vendor credit
    question: How do I credit my supplier for goods I returned?
  - id: readVendorCredit
    intent: Get a vendor credit
    question: What's the amount and status of one vendor credit?
  phrasing_ops: 3
  slug: quickbooks-vendorcredit-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the Expenses by Vendor report from the QuickBooks Online Report Service.
  name: QuickBooks Vendor Expenses API
  phrasing_intents:
  - id: queryVendorExpenses
    intent: Run a vendor expenses report
    question: How much have we spent with each vendor in QuickBooks over a given period?
  phrasing_ops: 1
  slug: quickbooks-vendorexpenses-api
- baseURL: https://api.intuit.com
  baseurl_source: declared
  description: 'The bankAccount entity lets you create and update bank account objects. Apps can store and use bank accounts as a payment method for payment processing via the charges entity. Note: This entity can on'
  name: QuickBooks Bank Accounts API
  phrasing_intents:
  - id: createBankAccounts
    intent: Add a bank account
    question: How do I add a new bank account for a customer?
  - id: getListOfBankAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts are on file for a customer?
  - id: createBankAccountFromToken
    intent: Create a bank account from a token
    question: Can I create a bank account from a stored token instead of entering the details?
  - id: deleteBankAccounts
    intent: Delete a bank account
    question: How do I remove a bank account from a customer?
  - id: readBankAccounts
    intent: Get a bank account's details
    question: What are the details of one of a customer's bank accounts?
  phrasing_ops: 5
  slug: quickbooks-bank-accounts-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The information below provides a reference on how to access the cash flow report from the QuickBooks Online Report Service.
  name: QuickBooks Cash Flow API
  phrasing_intents:
  - id: queryCashFlow
    intent: Run a cash flow report
    question: How much cash is coming in and going out across my customers and vendors?
  phrasing_ops: 1
  slug: quickbooks-cash-flow-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: Applicable only for those companies that enable multicurrency, the exchangerate resource provides the ability to query and set exchange rates available to the QuickBooks Online company. This entity wo
  name: QuickBooks Exchange Rate API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I run a SELECT query against QuickBooks entities?
  - id: queryExchangerate
    intent: Look up a currency exchange rate
    question: What was the exchange rate for a given currency on a specific date in my QuickBooks company?
  - id: updateExchangerate
    intent: Set an exchange rate
    question: How do I set the exchange rate from one currency to another for a past date?
  phrasing_ops: 3
  slug: quickbooks-exchange-rate-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: JournalEntry is a transaction in which:There are at least one pair of lines, a debit and a credit, called distribution lines. Each distribution line has an account from the Chart of Accounts. Query th
  name: QuickBooks Journal Entry API
  phrasing_intents:
  - id: query
    intent: Run a QuickBooks query
    question: How do I pull journal entries from QuickBooks using a SELECT statement?
  - id: createJournalEntry
    intent: Record a journal entry
    question: How do I record a journal entry in QuickBooks Online?
  - id: readJournalEntry
    intent: Get a journal entry
    question: What accounts and amounts are in a specific journal entry?
  phrasing_ops: 3
  slug: quickbooks-journal-entry-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The PaymentMethod resource provides the method of payment for received goods. Delete is achieved by setting the Active attribute to false in an object update request; thus, making it inactive. In this
  name: QuickBooks Payment Method API
  phrasing_intents:
  - id: query
    intent: Query payment methods
    question: How do I find the payment methods on file for a customer?
  - id: createPaymentMethod
    intent: Add or update a payment method
    question: How do I add a new payment method for a customer?
  - id: readPaymentMethod
    intent: Get a payment method
    question: How do I look up one payment method by ID?
  phrasing_ops: 3
  slug: quickbooks-payment-method-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: The PurchaseOrder object is a non-posting transaction representing a request to purchase goods or services from a third party.
  name: QuickBooks Purchase Order API
  phrasing_intents:
  - id: query
    intent: Run a query over purchase orders
    question: Can I find purchase orders created after a certain date?
  - id: createPurchaseOrder
    intent: Create, update or delete a purchase order
    question: How do I create a new purchase order for a vendor in QuickBooks?
  - id: pdfPurchaseOrder
    intent: Download a purchase order as a PDF
    question: Can I get a printable PDF of a purchase order?
  - id: readPurchaseOrder
    intent: Get a purchase order
    question: What items and amounts are on a purchase order?
  - id: sendPurchaseOrder
    intent: Email a purchase order to a vendor
    question: How do I email a purchase order to my vendor?
  phrasing_ops: 5
  slug: quickbooks-purchase-order-api
- baseURL: https://quickbooks.api.intuit.com
  baseurl_source: declared
  description: A TaxRate object represents rate applied to calculate tax liability. Use the TaxService entity to create a taxrate. See Global tax model for more information about using TaxRate objects and the tax mo
  name: QuickBooks Tax Rate API
  phrasing_intents:
  - id: query
    intent: Run a query over company data
    question: How do I run a SELECT query against my QuickBooks company?
  - id: readTaxRate
    intent: Get a tax rate
    question: How do I look up one tax rate by ID?
  phrasing_ops: 2
  slug: quickbooks-tax-rate-api
artifact_total: 172
asyncapis:
- description: AsyncAPI 2.6 description of the QuickBooks Online (QBO) Data Services webhook surface. QuickBooks Online delivers asynchronous notifications of data-change events on the configured Intuit App by issui
  name: QuickBooks Online Webhooks
  slug: quickbooks-online-webhooks-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/quickbooks/overlays/quickbooks-account-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/quickbooks-account-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/quickbooks/capabilities/quickbooks-capability-edges.yml
  title: QuickBooks Business Capability Map
  type: CapabilityMap
  url: capabilities/quickbooks-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/quickbooks/rate-limits/quickbooks-payments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quickbooks-payments-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/quickbooks/well-known/quickbooks-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quickbooks-status-security.txt
- group: agent
  href: https://artifacts.apis.io/quickbooks/agentic-access/quickbooks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quickbooks-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/quickbooks/rate-limits/quickbooks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quickbooks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quickbooks/plans/quickbooks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quickbooks-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quickbooks/rules/quickbooks-rules.yml
  title: ''
  type: Spectral
  url: rules/quickbooks-rules.yml
- group: design
  href: https://artifacts.apis.io/quickbooks/rules/quickbooks-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/quickbooks-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/quickbooks/json-ld/quickbooks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quickbooks-context.jsonld
- group: design
  href: https://artifacts.apis.io/quickbooks/vocabulary/quickbooks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quickbooks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/quickbooks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quickbooks/asyncapi/quickbooks-online-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/quickbooks-online-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/quickbooks/data-model/quickbooks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quickbooks-data-model.yml
- group: operate
  href: https://artifacts.apis.io/quickbooks/changelog/quickbooks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quickbooks-changelog.yml
- group: design
  href: https://artifacts.apis.io/quickbooks/conventions/quickbooks-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/quickbooks-conventions.yml
- group: design
  href: https://artifacts.apis.io/quickbooks/conventions/quickbooks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quickbooks-conventions.yml
- group: start
  href: https://artifacts.apis.io/quickbooks/sandbox/quickbooks-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/quickbooks-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.intuit.com/app/developer/qbo/docs/learn/explore-the-quickbooks-online-api/minor-versions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.developer.intuit.com/
- group: design
  href: https://artifacts.apis.io/quickbooks/lifecycle/quickbooks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quickbooks-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/quickbooks/errors/quickbooks-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/quickbooks-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/quickbooks/errors/quickbooks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quickbooks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quickbooks/conformance/quickbooks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quickbooks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quickbooks/llms/quickbooks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quickbooks-llms.txt
- group: build
  href: https://artifacts.apis.io/quickbooks/mcp/quickbooks-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/quickbooks-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/quickbooks/well-known/quickbooks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quickbooks-well-known.yml
- group: other
  href: https://artifacts.apis.io/quickbooks/hosts/quickbooks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quickbooks-hosts.yml
- group: build
  href: https://artifacts.apis.io/quickbooks/integrations/quickbooks-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/quickbooks-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/quickbooks/vendors/quickbooks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quickbooks-vendors.yml
- group: build
  href: https://artifacts.apis.io/quickbooks/packages/quickbooks-packages.yml
  title: ''
  type: SDKs
  url: packages/quickbooks-packages.yml
- group: build
  href: https://artifacts.apis.io/quickbooks/packages/quickbooks-packages.yml
  title: ''
  type: Packages
  url: packages/quickbooks-packages.yml
- group: auth
  href: https://artifacts.apis.io/quickbooks/authentication/quickbooks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quickbooks-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quickbooks/scopes/quickbooks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/quickbooks-scopes.yml
- group: auth
  href: https://artifacts.apis.io/quickbooks/security/quickbooks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quickbooks-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/quickbooks
- group: company
  title: ''
  type: Website
  url: https://quickbooks.intuit.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.intuit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.intuit.com/app/developer/qbo/docs/develop
- group: docs
  title: ''
  type: APIReference
  url: https://developer.intuit.com/app/developer/qbo/docs/api/accounting/most-commonly-used/account
- group: start
  title: ''
  type: SignUp
  url: https://developer.intuit.com/app/developer/homepage
- group: commercial
  title: ''
  type: Pricing
  url: https://quickbooks.intuit.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.intuit.com/app/developer/qbo/docs/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intuit
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/intuit/quickbooks-online-mcp-server
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/intuit-developer/intuit-developer-quickbooks-online-accounting-api/overview
- group: operate
  title: ''
  type: Support
  url: https://help.developer.intuit.com/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.intuit.com/app/developer/qbo/docs/legal-agreements/intuit-terms-of-service-for-intuit-developer-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intuit.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/intuitdev
- group: operate
  title: Release notes (docs)
  type: ChangeLog
  url: https://developer.intuit.com/app/developer/qbo/docs/release-notes
- group: commercial
  href: https://artifacts.apis.io/quickbooks/terms/quickbooks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quickbooks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quickbooks/privacy/quickbooks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quickbooks-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/quickbooks/deprecation/quickbooks-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/quickbooks-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/quickbooks/eligibility/quickbooks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quickbooks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quickbooks/ai-preferences/quickbooks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quickbooks-ai-preferences.yml
created: '2026-05-11'
description: QuickBooks is Intuit's accounting software platform for small businesses, self-employed, and accountants, available as QuickBooks Online (cloud) and QuickBooks Desktop. The QuickBooks Online Accounting REST API provides programmatic access to a company's financial data, allowing developers to read, create, update, and delete accounting objects including invoices, customers, payments, bills, vendors, items, and tax data using OAuth 2.0 and JSON over HTTPS.
finops:
- has_sources: true
  method: derived
  name: QuickBooks Finops
  primary_unit: ''
  service_category: ''
  slug: quickbooks-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quickbooks.png
json_schemas:
- name: accountrequest
  property_count: 5
  slug: quickbooks-accountrequest
- name: accountresponse
  property_count: 17
  slug: quickbooks-accountresponse
- name: agedpayablestoplevel
  property_count: 3
  slug: quickbooks-agedpayablestoplevel
- name: profitandlossreporttoplevel
  property_count: 3
  slug: quickbooks-agedreceivablestoplevel
- name: attachablerequest
  property_count: 3
  slug: quickbooks-attachablerequest
- name: attachableresponse
  property_count: 17
  slug: quickbooks-attachableresponse
- name: profitandlossreporttoplevel
  property_count: 3
  slug: quickbooks-balancesheetreporttoplevel
- name: bankaccount
  property_count: 14
  slug: quickbooks-bankaccount
- name: bankaccountrequest
  property_count: 9
  slug: quickbooks-bankaccountrequest
- name: batchrequest
  property_count: 1
  slug: quickbooks-batchrequest
- name: billpaymentrequest
  property_count: 7
  slug: quickbooks-billpaymentrequest
- name: billpaymentresponse
  property_count: 17
  slug: quickbooks-billpaymentresponse
- name: billrequest
  property_count: 3
  slug: quickbooks-billrequest
- name: billresponse
  property_count: 22
  slug: quickbooks-billresponse
- name: budgetrequest
  property_count: 7
  slug: quickbooks-budgetrequest
- name: budgetresponse
  property_count: 11
  slug: quickbooks-budgetresponse
- name: card
  property_count: 17
  slug: quickbooks-card
- name: categoryrequest
  property_count: 4
  slug: quickbooks-categoryrequest
- name: categoryupdaterequest
  property_count: 10
  slug: quickbooks-categoryupdaterequest
- name: changeorderrequest
  property_count: 12
  slug: quickbooks-changeorderrequest
- name: changeorderresponse
  property_count: 22
  slug: quickbooks-changeorderresponse
- name: chargerequest
  property_count: 8
  slug: quickbooks-chargerequest
- name: chargeresponse
  property_count: 16
  slug: quickbooks-chargeresponse
- name: classrequest
  property_count: 2
  slug: quickbooks-classrequest
- name: classresponse
  property_count: 8
  slug: quickbooks-classresponse
- name: companycurrencyrequest
  property_count: 1
  slug: quickbooks-companycurrencyrequest
- name: companycurrencyresponse
  property_count: 7
  slug: quickbooks-companycurrencyresponse
- name: companyinforesponse
  property_count: 17
  slug: quickbooks-companyinforesponse
- name: creditcardpayment
  property_count: 5
  slug: quickbooks-creditcardpaymentrequest
- name: creditcardpaymentresponse
  property_count: 12
  slug: quickbooks-creditcardpaymentresponse
- name: creditmemoresponse
  property_count: 32
  slug: quickbooks-creditmemoresponse
- name: customerresponse
  property_count: 42
  slug: quickbooks-customerresponse
- name: companytyperesponse
  property_count: 5
  slug: quickbooks-customertyperesponse
- name: deleterequest
  property_count: 2
  slug: quickbooks-deleterequest
- name: departmentrequest
  property_count: 2
  slug: quickbooks-departmentrequest
- name: departmentresponse
  property_count: 8
  slug: quickbooks-departmentresponse
- name: depositrequest
  property_count: 4
  slug: quickbooks-depositrequest
- name: depositresponse
  property_count: 17
  slug: quickbooks-depositresponse
- name: echeckresponse
  property_count: 12
  slug: quickbooks-echeckresponse
- name: employeerequest
  property_count: 3
  slug: quickbooks-employeerequest
- name: employeeresponse
  property_count: 26
  slug: quickbooks-employeeresponse
- name: entitlementsresponse
  property_count: 13
  slug: quickbooks-entitlementsresponse
- name: estimateresponse
  property_count: 38
  slug: quickbooks-estimateresponse
- name: inventoryadjustmentcreaterequest
  property_count: 5
  slug: quickbooks-inventoryadjustmentcreaterequest
- name: inventoryadjustmentdeleterequest
  property_count: 2
  slug: quickbooks-inventoryadjustmentdeleterequest
- name: inventoryadjustmentrequest
  property_count: 5
  slug: quickbooks-inventoryadjustmentrequest
- name: inventoryadjustmentresponse
  property_count: 8
  slug: quickbooks-inventoryadjustmentresponse
- name: invoiceresponse
  property_count: 51
  slug: quickbooks-invoiceresponse
- name: itemrequest
  property_count: 8
  slug: quickbooks-itemrequest
- name: itemresponse
  property_count: 32
  slug: quickbooks-itemresponse
- name: paymentrequest
  property_count: 4
  slug: quickbooks-paymentrequest
- name: paymentresponse
  property_count: 18
  slug: quickbooks-paymentresponse
- name: preferencesresponse
  property_count: 13
  slug: quickbooks-preferencesresponse
- name: profitandlossdetailquery
  property_count: 16
  slug: quickbooks-profitandlossdetailquery
- name: profitandlossreporttoplevel
  property_count: 3
  slug: quickbooks-profitandlossreporttoplevel
- name: purchaserequest
  property_count: 4
  slug: quickbooks-purchaserequest
- name: purchaseresponse
  property_count: 25
  slug: quickbooks-purchaseresponse
- name: recurringtransactionresponse
  property_count: 1
  slug: quickbooks-recurringtransactionrequest
- name: recurringtransactionresponse
  property_count: 6
  slug: quickbooks-recurringtransactionresponse
- name: refundreceiptresponse
  property_count: 35
  slug: quickbooks-refundreceiptresponse
- name: reimbursechargeresponse
  property_count: 12
  slug: quickbooks-reimbursechargeresponse
- name: reporttoplevel
  property_count: 3
  slug: quickbooks-reporttoplevel
- name: salesreceiptresponse
  property_count: 40
  slug: quickbooks-salesreceiptresponse
- name: taxagencyrequest
  property_count: 1
  slug: quickbooks-taxagencyrequest
- name: taxagencyresponse
  property_count: 9
  slug: quickbooks-taxagencyresponse
- name: taxclassification
  property_count: 6
  slug: quickbooks-taxclassification
- name: taxcoderesponse
  property_count: 12
  slug: quickbooks-taxcoderesponse
- name: 'taxpaymentresponse '
  property_count: 8
  slug: quickbooks-taxpaymentresponse
- name: taxservicerequest
  property_count: 2
  slug: quickbooks-taxservicerequest
- name: taxserviceresponse
  property_count: 3
  slug: quickbooks-taxserviceresponse
- name: termresponse
  property_count: 12
  slug: quickbooks-termresponse
- name: voidrequest
  property_count: 3
  slug: quickbooks-voidrequest
jsonld:
- class_count: 120
  name: Quickbooks Context
  property_count: 370
  slug: quickbooks-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-11-12'
name: QuickBooks
nav: Providers
network: true
overview: 'QuickBooks publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 83 APIs, including Account API, Account List Detail API, AP Aging Detail API, and 80 more. Tagged areas include Accounting, Bookkeeping, Small Business, Finance, and Invoicing.


  The QuickBooks catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  QuickBooks'' developer surface includes changelog, sandbox, authentication, documentation, API reference, signup flow, pricing, and 49 more developer resources.'
plans:
- name: QuickBooks Plans Pricing
  plan_count: 4
  slug: quickbooks-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: QuickBooks Payments Rate Limits
  slug: quickbooks-payments-rate-limits
- limit_count: 12
  name: QuickBooks Rate Limits
  slug: quickbooks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends:
  - spectral:asyncapi
  name: QuickBooks — asyncapi rules
  rule_count: 3
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 1
  slug: quickbooks-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: QuickBooks API Rules
  rule_count: 74
  severity_counts:
    error: 61
    hint: 0
    info: 3
    warn: 10
  slug: quickbooks-rules
scopes:
- name: QuickBooks Scopes
  scope_count: 19
  slug: quickbooks-scopes
  summary_line: 19 scopes · authorizationCode
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.54
      facet: regulatory
      mean: 18.8
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.57
  coverage:
    artifact_dirs: 47
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 36.2
    developer_ergonomics: 70.3
    discoverability: 63.3
    operational_transparency: 90.5
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 82
      marker_coverage: 100.0
      total: 82
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quickbooks/quickbooks-2026-06-20T192434.png
security:
- kind: authentication
  name: QuickBooks Authentication
  slug: quickbooks-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: QuickBooks Domain Security
  slug: quickbooks-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: quickbooks-invoice-to-cash
  slug: quickbooks-invoice-to-cash
  url: https://artifacts.apis.io/quickbooks/skills/quickbooks-invoice-to-cash.md
- name: quickbooks-payments-charge-and-refund
  slug: quickbooks-payments-charge-and-refund
  url: https://artifacts.apis.io/quickbooks/skills/quickbooks-payments-charge-and-refund.md
- name: quickbooks-record-and-pay-bill
  slug: quickbooks-record-and-pay-bill
  url: https://artifacts.apis.io/quickbooks/skills/quickbooks-record-and-pay-bill.md
- name: quickbooks-sync-changes
  slug: quickbooks-sync-changes
  url: https://artifacts.apis.io/quickbooks/skills/quickbooks-sync-changes.md
slug: quickbooks
tags:
- Accounting
- Bookkeeping
- Small Business
- Finance
- Invoicing
- Payroll
- Tax
website: https://quickbooks.intuit.com/
---
