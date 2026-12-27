---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 143
  human_in_the_loop: 0
  name: Apideck Agentic Access
  operation_count: 251
  slug: apideck-agentic-access
  summary_line: 251 operations · 143 acting
api_count: 5
apis:
- description: Apideck is the leading Unified API that doesn't store sensitive customer data. Build and maintain native integrations into your product with an exceptional Developer Experience.
  name: Apideck
  slug: apideck
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: The Activity resource represents a logged event or task, such as a meeting, call, or email, including details like type, date, duration, and associations with contacts, companies, or opportunities.
  name: Apideck Activities API
  phrasing_intents:
  - id: activitiesAll
    intent: List CRM activities
    question: What activities have been logged in our CRM?
  - id: activitiesAdd
    intent: Create a CRM activity
    question: How do I log a phone call or meeting in the CRM?
  - id: activitiesOne
    intent: Get a CRM activity
    question: What are the details of one CRM activity?
  - id: activitiesUpdate
    intent: Update a CRM activity
    question: Can I reschedule an existing activity?
  - id: activitiesDelete
    intent: Delete a CRM activity
    question: How do I remove an activity from the CRM?
  phrasing_ops: 5
  slug: apideck-activities-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Aged Creditors is a report showing amounts owed to suppliers, grouped by aging periods (current, 30, 60, 90+ days) with supplier details.
  name: Apideck Aged Creditors API
  phrasing_intents:
  - id: agedCreditorsOne
    intent: Get aged creditors
    question: How do I see which vendors I owe money to?
  phrasing_ops: 1
  slug: apideck-aged-creditors-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Aged Debtors is a report showing amounts owed by customers, grouped by aging periods (current, 30, 60, 90+ days) with customer details.
  name: Apideck Aged Debtors API
  phrasing_intents:
  - id: agedDebtorsOne
    intent: Get aged debtor balances
    question: Which customers are carrying the oldest unpaid balances?
  phrasing_ops: 1
  slug: apideck-aged-debtors-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: An Attachment represents a file linked to an accounting document, including file name, URL, content type, and the parent record reference.
  name: Apideck Attachments API
  phrasing_intents:
  - id: attachmentsAll
    intent: List attachments on an accounting record
    question: How do I see all the files attached to an invoice or bank transaction?
  - id: attachmentsUpload
    intent: Attach a file to an accounting record
    question: How do I upload a receipt onto an invoice?
  - id: attachmentsOne
    intent: Get one attachment on an accounting record
    question: How do I fetch a single attached file by its ID?
  - id: attachmentsDelete
    intent: Delete an attachment from an accounting record
    question: How do I remove a file from an invoice?
  - id: attachmentsDownload
    intent: Download an attachment from an accounting record
    question: How do I download a file attached to an invoice?
  phrasing_ops: 5
  slug: apideck-attachments-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Balance Sheet report shows the financial position at a point in time, including totals for assets, liabilities, and equity accounts.
  name: Apideck Balance Sheet API
  phrasing_intents:
  - id: balanceSheetOne
    intent: Get a balance sheet
    question: Can I pull the balance sheet for a company?
  phrasing_ops: 1
  slug: apideck-balance-sheet-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Bank Account represents a financial account, including account name, number, type (checking, savings, credit card), currency, and balance.
  name: Apideck Bank Accounts API
  phrasing_intents:
  - id: bankAccountsAll
    intent: List bank accounts
    question: Which bank accounts are set up in my accounting system?
  - id: bankAccountsAdd
    intent: Create a bank account
    question: How do I add a new bank account to my accounting system?
  - id: bankAccountsOne
    intent: Get a bank account
    question: What is the balance and status of one bank account?
  - id: bankAccountsUpdate
    intent: Update a bank account
    question: How do I change the balance or overdraft limit of an existing bank account?
  - id: bankAccountsDelete
    intent: Delete a bank account
    question: How do I remove a bank account from my accounting system?
  phrasing_ops: 5
  slug: apideck-bank-accounts-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Bank Feed Account represents a connected financial institution account, including account details and connection status for transaction imports.
  name: Apideck Bank Feed Accounts API
  phrasing_intents:
  - id: bankFeedAccountsAll
    intent: List bank feed accounts
    question: Which bank accounts are set up for bank feed syncing?
  - id: bankFeedAccountsAdd
    intent: Create a bank feed account
    question: How do I set up a bank feed account for a bank account?
  - id: bankFeedAccountsOne
    intent: Get a bank feed account
    question: What is the feed status of a bank feed account?
  - id: bankFeedAccountsUpdate
    intent: Update a bank feed account
    question: Can I change the target account a bank feed account points to?
  - id: bankFeedAccountsDelete
    intent: Delete a bank feed account
    question: How do I stop bank feed syncing for an account?
  phrasing_ops: 5
  slug: apideck-bank-feed-accounts-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Bank Feed Statement contains imported transaction data from a connected bank account, including statement period and transaction details.
  name: Apideck Bank Feed Statements API
  phrasing_intents:
  - id: bankFeedStatementsAll
    intent: List bank feed statements
    question: How do I pull bank feed statements from a bank feed account?
  - id: bankFeedStatementsAdd
    intent: Create a bank feed statement
    question: How do I add a bank feed statement for a bank feed account?
  - id: bankFeedStatementsOne
    intent: Get a bank feed statement
    question: How do I read one bank feed statement?
  - id: bankFeedStatementsUpdate
    intent: Update a bank feed statement
    question: How do I change the status of a bank feed statement?
  - id: bankFeedStatementsDelete
    intent: Delete a bank feed statement
    question: How do I delete a bank feed statement?
  phrasing_ops: 5
  slug: apideck-bank-feed-statements-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Bill Payment represents money paid to a supplier, including amount, date, payment method, and allocation to one or more bills.
  name: Apideck Bill Payments API
  phrasing_intents:
  - id: billPaymentsAll
    intent: List bill payments
    question: What bills have been paid in my accounting system?
  - id: billPaymentsAdd
    intent: Record a bill payment
    question: How do I record a payment made to a supplier?
  - id: billPaymentsOne
    intent: Get a bill payment
    question: What are the details of one bill payment?
  - id: billPaymentsUpdate
    intent: Update a bill payment
    question: Can I correct the amount or date on a bill payment?
  - id: billPaymentsDelete
    intent: Delete a bill payment
    question: How do I remove a bill payment I recorded by mistake?
  phrasing_ops: 5
  slug: apideck-bill-payments-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Bill represents an invoice from a supplier, including line items, amounts, due date, payment status, and linked supplier.
  name: Apideck Bills API
  phrasing_intents:
  - id: billsAll
    intent: List bills
    question: How do I list bills in my accounting system?
  - id: billsAdd
    intent: Create a bill
    question: How do I record a new supplier bill?
  - id: billsOne
    intent: Get a bill
    question: How do I look up one bill by ID?
  - id: billsUpdate
    intent: Update a bill
    question: How do I mark a bill as paid?
  - id: billsDelete
    intent: Delete a bill
    question: How do I delete a bill I recorded by mistake?
  phrasing_ops: 5
  slug: apideck-bills-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Category represents a product or service grouping, including name and type for organizing invoice and bill line items.
  name: Apideck Categories API
  phrasing_intents:
  - id: categoriesAll
    intent: List accounting categories
    question: What categories are set up in my accounting system?
  - id: categoriesOne
    intent: Get an accounting category
    question: How do I look up one accounting category by ID?
  phrasing_ops: 2
  slug: apideck-categories-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Company Info contains the organization's profile data including legal name, addresses, tax identifiers, currency, and fiscal year settings.
  name: Apideck Company Info API
  phrasing_intents:
  - id: companyInfoOne
    intent: Get the company's accounting info
    question: How do I pull the company's accounting details from the accounting API?
  phrasing_ops: 1
  slug: apideck-company-info-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: The Contact resource represents individuals, including details such as name, contact information, associated company, and activity history.
  name: Apideck Contacts API
  phrasing_intents:
  - id: contactsAll
    intent: List CRM contacts
    question: How do I list all contacts in my CRM?
  - id: contactsAdd
    intent: Create a CRM contact
    question: How do I add a new person to my CRM?
  - id: contactsOne
    intent: Get a CRM contact
    question: How do I look up one contact by ID?
  - id: contactsUpdate
    intent: Update a CRM contact
    question: How do I change a contact's email or phone number?
  - id: contactsDelete
    intent: Delete a CRM contact
    question: How do I delete a contact from my CRM?
  phrasing_ops: 5
  slug: apideck-contacts-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Credit Note represents a reduction in the amount owed by a customer, including line items, amounts, and the linked customer or invoice.
  name: Apideck Credit Notes API
  phrasing_intents:
  - id: creditNotesAll
    intent: List credit notes
    question: Which credit notes have been issued to a customer?
  - id: creditNotesAdd
    intent: Create a credit note
    question: How do I issue a credit note to a customer?
  - id: creditNotesOne
    intent: Get a credit note
    question: What are the details of one credit note?
  - id: creditNotesUpdate
    intent: Update a credit note
    question: How do I change the amount on an existing credit note?
  - id: creditNotesDelete
    intent: Delete a credit note
    question: Can I delete a credit note I issued by mistake?
  phrasing_ops: 5
  slug: apideck-credit-notes-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: The Custom Object Schema resource represents the schema of a custom object.
  name: Apideck Custom Object Schemas API
  phrasing_intents:
  - id: customObjectSchemasAll
    intent: List custom object schemas
    question: What custom object schemas have I defined in CRM?
  - id: customObjectSchemasAdd
    intent: Create a custom object schema
    question: How do I define a new custom object type in CRM?
  - id: customObjectSchemasOne
    intent: Get a custom object schema
    question: What fields does a particular custom object schema have?
  - id: customObjectSchemasUpdate
    intent: Update a custom object schema
    question: Can I rename an existing custom object schema?
  - id: customObjectSchemasDelete
    intent: Delete a custom object schema
    question: How do I remove a custom object schema I no longer use?
  phrasing_ops: 5
  slug: apideck-custom-object-schemas-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: The Custom Object resource represents user-defined data structures in Salesforce, allowing storage of custom records with specific fields, relationships, and business logic tailored to unique organiza
  name: Apideck Custom Objects API
  phrasing_intents:
  - id: customObjectsAll
    intent: List records of a custom object
    question: How do I list all the records of a custom object in my CRM?
  - id: customObjectsAdd
    intent: Create a record in a custom object
    question: How do I add a new record to a custom object?
  - id: customObjectsOne
    intent: Get one record of a custom object
    question: How do I fetch a single custom object record by ID?
  - id: customObjectsUpdate
    intent: Update a record in a custom object
    question: How do I change the fields of an existing custom object record?
  - id: customObjectsDelete
    intent: Delete a record from a custom object
    question: How do I delete a record from a custom object?
  phrasing_ops: 5
  slug: apideck-custom-objects-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Customer represents a buyer or client, including contact details, billing and shipping addresses, tax information, and payment terms.
  name: Apideck Customers API
  phrasing_intents:
  - id: customersAll
    intent: List customers
    question: How do I list all customers in my accounting system?
  - id: customersAdd
    intent: Create a customer
    question: How do I add a new customer to my accounting system?
  - id: customersOne
    intent: Get a customer
    question: How do I look up one customer by ID?
  - id: customersUpdate
    intent: Update a customer
    question: How do I change a customer's email or phone number?
  - id: customersDelete
    intent: Delete a customer
    question: How do I delete a customer from my accounting system?
  phrasing_ops: 5
  slug: apideck-customers-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Drive Groups resource represents the groups of drives in the cloud storage service. It provides methods for managing and accessing the drive groups, such as creating, deleting, and listing drive group
  name: Apideck Drive Groups API
  phrasing_intents:
  - id: driveGroupsAll
    intent: List file storage drive groups
    question: Which file storage drive groups exist in my account?
  - id: driveGroupsAdd
    intent: Create a file storage drive group
    question: How do I create a new drive group for file storage?
  - id: driveGroupsOne
    intent: Get a file storage drive group
    question: What are the details of one file storage drive group?
  - id: driveGroupsUpdate
    intent: Update a file storage drive group
    question: Can I rename an existing file storage drive group?
  - id: driveGroupsDelete
    intent: Delete a file storage drive group
    question: How do I delete a drive group from file storage?
  phrasing_ops: 5
  slug: apideck-drive-groups-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Drives resource represents logical containers for storing folders and files in the cloud storage service. It provides methods for managing and accessing the drives, such as creating, deleting, and lis
  name: Apideck Drives API
  phrasing_intents:
  - id: drivesAll
    intent: List file storage drives
    question: Which file storage drives are available to me?
  - id: drivesAdd
    intent: Create a file storage drive
    question: How do I create a new drive for storing files?
  - id: drivesOne
    intent: Get a file storage drive
    question: What details are stored for one drive?
  - id: drivesUpdate
    intent: Update a file storage drive
    question: Can I rename an existing drive?
  - id: drivesDelete
    intent: Delete a file storage drive
    question: How do I delete a drive I no longer need?
  phrasing_ops: 5
  slug: apideck-drives-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: An Employee Payroll represents an individual's pay details for a period, including gross pay, deductions, taxes, and net pay.
  name: Apideck Employee Payrolls API
  phrasing_intents:
  - id: employeePayrollsAll
    intent: List an employee's payrolls
    question: What paychecks have been run for an employee?
  - id: employeePayrollsOne
    intent: Get one employee payroll
    question: How do I view a single paycheck for an employee?
  phrasing_ops: 2
  slug: apideck-employee-payrolls-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: An Employee Schedule represents work time assignments, including schedule entries with start time, end time, and work location.
  name: Apideck Employee Schedules API
  phrasing_intents:
  - id: employeeSchedulesAll
    intent: List an employee's work schedules
    question: What work schedules are set for an employee?
  phrasing_ops: 1
  slug: apideck-employee-schedules-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: An Expense Category classifies types of expenses within the organization, such as travel, meals, or office supplies. Used to categorize expense report line items.
  name: Apideck Expense Categories API
  phrasing_intents:
  - id: expenseCategoriesAll
    intent: List expense categories
    question: What expense categories are set up in my accounting system?
  - id: expenseCategoriesAdd
    intent: Create an expense category
    question: How do I add a new expense category for mileage?
  - id: expenseCategoriesOne
    intent: Get an expense category
    question: What account and tax rate is set on a specific expense category?
  - id: expenseCategoriesUpdate
    intent: Update an expense category
    question: How do I change the account an expense category posts to?
  - id: expenseCategoriesDelete
    intent: Delete an expense category
    question: How do I remove an expense category I no longer use?
  phrasing_ops: 5
  slug: apideck-expense-categories-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: An Expense Report is a collection of expense line items submitted by an employee for reimbursement, including amounts, categories, and approval status.
  name: Apideck Expense Reports API
  phrasing_intents:
  - id: expenseReportsAll
    intent: List expense reports
    question: Which expense reports have been submitted in accounting?
  - id: expenseReportsAdd
    intent: Create an expense report
    question: How do I submit an expense report for an employee?
  - id: expenseReportsOne
    intent: Get an expense report
    question: What are the details of one expense report?
  - id: expenseReportsUpdate
    intent: Update an expense report
    question: How do I change the status of an expense report?
  - id: expenseReportsDelete
    intent: Delete an expense report
    question: Can I delete an expense report?
  phrasing_ops: 5
  slug: apideck-expense-reports-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: An Expense represents a business expenditure, including amount, date, category, payment method, merchant, and account allocation.
  name: Apideck Expenses API
  phrasing_intents:
  - id: expensesAll
    intent: List accounting expenses
    question: How do I pull all expenses recorded in a company's accounting system?
  - id: expensesAdd
    intent: Record an accounting expense
    question: How do I record a new expense in a company's accounting system?
  - id: expensesOne
    intent: Get an accounting expense
    question: How do I look up one expense by its ID?
  - id: expensesUpdate
    intent: Update an accounting expense
    question: How do I change an existing expense's amount or supplier?
  - id: expensesDelete
    intent: Delete an accounting expense
    question: How do I delete an expense from a company's accounting system?
  phrasing_ops: 5
  slug: apideck-expenses-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Files resource represents files stored in the cloud storage services. It provides methods for managing and accessing the files, such as uploading, downloading, and deleting files. For more information
  name: Apideck Files API
  phrasing_intents:
  - id: filesAll
    intent: List files in file storage
    question: Which files are stored in my file storage?
  - id: filesUpload
    intent: Upload a file to file storage
    question: How do I upload a file to file storage?
  - id: filesSearch
    intent: Search files in file storage
    question: Can I search files by name or content?
  - id: filesOne
    intent: Get a file
    question: How do I look up one file by ID?
  - id: filesUpdate
    intent: Rename or move a file
    question: How do I rename a file in file storage?
  - id: filesDelete
    intent: Delete a file
    question: How do I delete a file from file storage?
  - id: filesDownload
    intent: Download a file
    question: How do I download a file from file storage?
  - id: filesExport
    intent: Export a file to a format
    question: How do I export a file into a different format?
  phrasing_ops: 8
  slug: apideck-files-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Folders resource represents the folders within a drive in the cloud storage service. It provides methods for managing and accessing the folders, such as creating, deleting, and listing files & folders
  name: Apideck Folders API
  phrasing_intents:
  - id: foldersAdd
    intent: Create a folder
    question: How do I create a folder in a file storage drive?
  - id: foldersOne
    intent: Get a folder
    question: What are the details of a folder in my file storage?
  - id: foldersUpdate
    intent: Rename or move a folder
    question: How do I rename a folder?
  - id: foldersDelete
    intent: Delete a folder
    question: How do I delete a folder from file storage?
  - id: foldersCopy
    intent: Copy a folder
    question: How do I copy a folder into another folder?
  phrasing_ops: 5
  slug: apideck-folders-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: An Invoice Item represents a reusable product or service that can be added to invoices, including name, description, price, and tax settings.
  name: Apideck Invoice Items API
  phrasing_intents:
  - id: invoiceItemsAll
    intent: List invoice items
    question: What products or services are set up as invoice items?
  - id: invoiceItemsAdd
    intent: Create an invoice item
    question: How do I add a product to my accounting system as an invoice item?
  - id: invoiceItemsOne
    intent: Get an invoice item
    question: What unit price and tax schedule does a particular invoice item have?
  - id: invoiceItemsUpdate
    intent: Update an invoice item
    question: How do I change the unit price of an existing invoice item?
  - id: invoiceItemsDelete
    intent: Delete an invoice item
    question: How do I remove an invoice item I no longer sell?
  phrasing_ops: 5
  slug: apideck-invoice-items-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: An Invoice represents a sales document sent to customers, including line items, taxes, discounts, totals, due date, and payment status.
  name: Apideck Invoices API
  phrasing_intents:
  - id: invoicesAll
    intent: List accounting invoices
    question: How do I pull all invoices from a customer's accounting system?
  - id: invoicesAdd
    intent: Create an accounting invoice
    question: How do I create an invoice for a customer?
  - id: invoicesOne
    intent: Get one accounting invoice
    question: How do I look up a single invoice by ID?
  - id: invoicesUpdate
    intent: Update an accounting invoice
    question: How do I change the due date or status of an invoice?
  - id: invoicesDelete
    intent: Delete an accounting invoice
    question: How do I delete an invoice?
  phrasing_ops: 5
  slug: apideck-invoices-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Journal Entry represents a manual accounting entry with debit and credit line items, memo, posting date, and status.
  name: Apideck Journal Entries API
  phrasing_intents:
  - id: journalEntriesAll
    intent: List journal entries
    question: How do I pull all journal entries from a company's books?
  - id: journalEntriesAdd
    intent: Create a journal entry
    question: How do I post a journal entry to record a transaction?
  - id: journalEntriesOne
    intent: Get a journal entry
    question: How do I look up one journal entry by ID?
  - id: journalEntriesUpdate
    intent: Update a journal entry
    question: How do I change the memo or status of an existing journal entry?
  - id: journalEntriesDelete
    intent: Delete a journal entry
    question: How do I remove a journal entry from the books?
  phrasing_ops: 5
  slug: apideck-journal-entries-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: The Lead resource represents individuals or businesses that have shown interest in a company's products or services, including contact information and potential deal opportunities.
  name: Apideck Leads API
  phrasing_intents:
  - id: leadsAll
    intent: List leads
    question: How do I see all the leads in my CRM?
  - id: leadsAdd
    intent: Create a lead
    question: How do I add a new lead to the CRM?
  - id: leadsOne
    intent: Get a lead
    question: How do I look up one lead by ID?
  - id: leadsUpdate
    intent: Update a lead
    question: How do I change a lead's status or amount?
  - id: leadsDelete
    intent: Delete a lead
    question: How do I delete a lead from the CRM?
  phrasing_ops: 5
  slug: apideck-leads-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Ledger Account represents an entry in the chart of accounts, including name, code, type (asset, liability, equity, revenue, expense), and balance.
  name: Apideck Ledger Accounts API
  phrasing_intents:
  - id: ledgerAccountsAll
    intent: List ledger accounts
    question: What ledger accounts exist in my accounting system?
  - id: ledgerAccountsAdd
    intent: Create a ledger account
    question: How do I add a new bank or expense account?
  - id: ledgerAccountsOne
    intent: Get a ledger account
    question: What are the details of one ledger account?
  - id: ledgerAccountsUpdate
    intent: Update a ledger account
    question: How do I change the name or tax type of an existing ledger account?
  - id: ledgerAccountsDelete
    intent: Delete a ledger account
    question: How do I delete a ledger account?
  phrasing_ops: 5
  slug: apideck-ledger-accounts-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Location represents a physical business site, including name, address, and status for multi-location tracking.
  name: Apideck Locations API
  phrasing_intents:
  - id: locationsAll
    intent: List accounting locations
    question: Which locations are set up in my accounting system?
  - id: locationsAdd
    intent: Create an accounting location
    question: How do I add a new location to my accounting system?
  - id: locationsOne
    intent: Get an accounting location
    question: What are the details of one accounting location?
  - id: locationsUpdate
    intent: Update an accounting location
    question: Can I change the name of an existing accounting location?
  - id: locationsDelete
    intent: Delete an accounting location
    question: How do I remove a location from my accounting system?
  phrasing_ops: 5
  slug: apideck-locations-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: The Note resource represents textual records, such as comments or messages, associated with various entities like contacts, opportunities, or activities.
  name: Apideck Notes API
  phrasing_intents:
  - id: notesAll
    intent: List notes
    question: Can I list the notes attached to records?
  - id: notesAdd
    intent: Add a CRM note
    question: How do I record a note against a contact or deal?
  - id: notesOne
    intent: Get a CRM note
    question: What does a specific CRM note say?
  - id: notesUpdate
    intent: Update a CRM note
    question: Can I edit the content of an existing note?
  - id: notesDelete
    intent: Delete a CRM note
    question: How do I remove a note from the CRM?
  phrasing_ops: 5
  slug: apideck-notes-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: The Opportunity resource represents potential business deals, including details such as title, value, status, close date, and associated contacts or companies.
  name: Apideck Opportunities API
  phrasing_intents:
  - id: opportunitiesAll
    intent: List opportunities
    question: Which sales opportunities are in my pipeline?
  - id: opportunitiesAdd
    intent: Create an opportunity
    question: How do I add a new deal to the pipeline?
  - id: opportunitiesOne
    intent: Get an opportunity
    question: What are the details of one opportunity?
  - id: opportunitiesUpdate
    intent: Update an opportunity
    question: How do I change the stage or close date of an opportunity?
  - id: opportunitiesDelete
    intent: Delete an opportunity
    question: How do I remove a deal from the pipeline?
  phrasing_ops: 5
  slug: apideck-opportunities-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Payment represents money received from a customer, including amount, date, payment method, and allocation to one or more invoices.
  name: Apideck Payments API
  phrasing_intents:
  - id: paymentsAll
    intent: List payments
    question: Which payments have been recorded in my accounting system?
  - id: paymentsAdd
    intent: Record a payment
    question: How do I record a payment from a customer?
  - id: paymentsOne
    intent: Get a payment
    question: How do I look up one payment by its ID?
  - id: paymentsUpdate
    intent: Update a payment
    question: Can I change the amount or date of an existing payment?
  - id: paymentsDelete
    intent: Delete a payment
    question: Can I delete a payment from a connected accounting system?
  phrasing_ops: 5
  slug: apideck-payments-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Payroll represents a pay run, including pay period dates, total amounts, status, and linked company.
  name: Apideck Payrolls API
  phrasing_intents:
  - id: payrollsAll
    intent: List payrolls
    question: Which payrolls have been processed in my payroll system?
  - id: payrollsOne
    intent: Get a payroll
    question: How do I view one payroll record?
  phrasing_ops: 2
  slug: apideck-payrolls-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: The Pipeline resource represents a structured process for managing sales opportunities, including stages and associated activities.
  name: Apideck Pipelines API
  phrasing_intents:
  - id: pipelinesAll
    intent: List CRM pipelines
    question: What sales pipelines exist in our CRM?
  - id: pipelinesAdd
    intent: Create a CRM pipeline
    question: How do I add a new sales pipeline to the CRM?
  - id: pipelinesOne
    intent: Get a CRM pipeline
    question: What stages and currency does a specific pipeline have?
  - id: pipelinesUpdate
    intent: Update a CRM pipeline
    question: Can I rename an existing pipeline?
  - id: pipelinesDelete
    intent: Delete a CRM pipeline
    question: How do I delete a pipeline we no longer use?
  phrasing_ops: 5
  slug: apideck-pipelines-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Profit and Loss report shows financial performance over a period, including revenue, cost of sales, expenses, and net income.
  name: Apideck Profit and Loss API
  phrasing_intents:
  - id: profitAndLossOne
    intent: Get a profit and loss report
    question: How do I pull a profit and loss statement for my company?
  phrasing_ops: 1
  slug: apideck-profit-and-loss-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Project represents a job or engagement, including name, customer, budget amounts, budget hours, billing method, status, and profitability data.
  name: Apideck Projects API
  phrasing_intents:
  - id: projectsAll
    intent: List accounting projects
    question: What projects are tracked in our accounting system?
  - id: projectsAdd
    intent: Create an accounting project
    question: How do I create a new project in the accounting system?
  - id: projectsOne
    intent: Get an accounting project
    question: What are the details of one project?
  - id: projectsUpdate
    intent: Update an accounting project
    question: How do I change the status or completion percentage of a project?
  - id: projectsDelete
    intent: Delete an accounting project
    question: How do I delete a project from the accounting system?
  phrasing_ops: 5
  slug: apideck-projects-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Purchase Order represents a request to buy goods or services from a supplier, including line items, amounts, delivery date, and status.
  name: Apideck Purchase Orders API
  phrasing_intents:
  - id: purchaseOrdersAll
    intent: List purchase orders
    question: How do I see all my purchase orders?
  - id: purchaseOrdersAdd
    intent: Create a purchase order
    question: How do I create a purchase order for a supplier?
  - id: purchaseOrdersOne
    intent: Get a purchase order
    question: How do I look up one purchase order by ID?
  - id: purchaseOrdersUpdate
    intent: Update a purchase order
    question: How do I change the status of an existing purchase order?
  - id: purchaseOrdersDelete
    intent: Delete a purchase order
    question: How do I delete a purchase order I no longer need?
  phrasing_ops: 5
  slug: apideck-purchase-orders-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Quote represents a sales estimate sent to customers, including line items, amounts, expiry date, and status before conversion to invoice.
  name: Apideck Quotes API
  phrasing_intents:
  - id: quotesAll
    intent: List accounting quotes
    question: Which quotes have been sent to customers in my accounting system?
  - id: quotesAdd
    intent: Create an accounting quote
    question: How do I send a quote to a customer from my accounting system?
  - id: quotesOne
    intent: Get an accounting quote
    question: What are the details of one quote, like its total and status?
  - id: quotesUpdate
    intent: Update an accounting quote
    question: How do I change the expiry date of an existing quote?
  - id: quotesDelete
    intent: Delete an accounting quote
    question: How do I delete a quote that was sent by mistake?
  phrasing_ops: 5
  slug: apideck-quotes-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Refund represents money returned to a customer, supporting both itemized refunds (with line items) and allocation-based refunds (applied to invoices, credit notes, or overpayments).
  name: Apideck Refunds API
  phrasing_intents:
  - id: refundsAll
    intent: List refunds
    question: Which refunds have been issued to a customer?
  - id: refundsAdd
    intent: Create a refund
    question: How do I record a refund in a customer's accounting system?
  - id: refundsOne
    intent: Get a refund
    question: What is the status of a specific refund?
  - id: refundsUpdate
    intent: Update a refund
    question: How do I change the amount on an existing refund?
  - id: refundsDelete
    intent: Delete a refund
    question: Can I delete a refund that was recorded by mistake?
  phrasing_ops: 5
  slug: apideck-refunds-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Shared links resource represents the links to files and folders in the cloud storage service that have been shared with other users. It provides methods for managing and accessing the shared links, su
  name: Apideck Shared Links API
  phrasing_intents:
  - id: sharedLinksAll
    intent: List shared links
    question: Which shared links have been created for files in my storage?
  - id: sharedLinksAdd
    intent: Create a shared link
    question: How do I generate a shareable link to a file or folder?
  - id: sharedLinksOne
    intent: Get a shared link
    question: What are the details of one shared link?
  - id: sharedLinksUpdate
    intent: Update a shared link
    question: Can I change the expiry date of an existing shared link?
  - id: sharedLinksDelete
    intent: Delete a shared link
    question: How do I revoke a shared link?
  phrasing_ops: 5
  slug: apideck-shared-links-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Subsidiary represents a child company within an organization, including name, status, and parent company relationship.
  name: Apideck Subsidiaries API
  phrasing_intents:
  - id: subsidiariesAll
    intent: List subsidiaries
    question: Which subsidiaries are set up in my accounting system?
  - id: subsidiariesAdd
    intent: Create a subsidiary
    question: How do I add a new subsidiary to a company?
  - id: subsidiariesOne
    intent: Get a subsidiary
    question: What are the details of one subsidiary?
  - id: subsidiariesUpdate
    intent: Update a subsidiary
    question: How do I change a subsidiary's name or status?
  - id: subsidiariesDelete
    intent: Delete a subsidiary
    question: How do I remove a subsidiary?
  phrasing_ops: 5
  slug: apideck-subsidiaries-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Supplier represents a vendor or service provider, including contact information, addresses, tax details, and payment terms.
  name: Apideck Suppliers API
  phrasing_intents:
  - id: suppliersAll
    intent: List suppliers
    question: Which suppliers are set up in my accounting system?
  - id: suppliersAdd
    intent: Create a supplier
    question: How do I add a new supplier to my accounting system?
  - id: suppliersOne
    intent: Get a supplier
    question: What details are stored for one supplier?
  - id: suppliersUpdate
    intent: Update a supplier
    question: Can I change a supplier's payment terms or tax number?
  - id: suppliersDelete
    intent: Delete a supplier
    question: How do I remove a supplier from my accounting system?
  phrasing_ops: 5
  slug: apideck-suppliers-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Tax Rate defines a tax percentage applied to transactions, including name, rate, tax type, and applicable regions or conditions.
  name: Apideck Tax Rates API
  phrasing_intents:
  - id: taxRatesAll
    intent: List tax rates
    question: What tax rates are configured in my accounting system?
  - id: taxRatesAdd
    intent: Create a tax rate
    question: How do I add a new tax rate for a country?
  - id: taxRatesOne
    intent: Get a tax rate
    question: What rate and components does a specific tax rate have?
  - id: taxRatesUpdate
    intent: Update a tax rate
    question: How do I change the rate on an existing tax rate?
  - id: taxRatesDelete
    intent: Delete a tax rate
    question: How do I remove a tax rate I no longer charge?
  phrasing_ops: 5
  slug: apideck-tax-rates-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Time Off Request represents an absence request, including type (vacation, sick), dates, status, and approval information.
  name: Apideck Time Off Requests API
  phrasing_intents:
  - id: timeOffRequestsAll
    intent: List an employee's time off requests
    question: Which vacation and sick leave requests have employees submitted?
  - id: timeOffRequestsAdd
    intent: Request time off for an employee
    question: How do I submit a vacation request for a team member?
  - id: timeOffRequestsOne
    intent: Get one employee's time off request
    question: What are the dates and status of a specific time off request?
  - id: timeOffRequestsUpdate
    intent: Update an employee's time off request
    question: How do I approve or reject a time off request?
  - id: timeOffRequestsDelete
    intent: Delete an employee's time off request
    question: Can I cancel a time off request a team member submitted?
  phrasing_ops: 5
  slug: apideck-time-off-requests-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Tracking Category represents a classification dimension for reporting, including name, code, status, and parent category for hierarchies.
  name: Apideck Tracking Categories API
  phrasing_intents:
  - id: trackingCategoriesAll
    intent: List tracking categories
    question: What tracking categories exist for a company's accounting?
  - id: trackingCategoriesAdd
    intent: Create a tracking category
    question: How do I add a new tracking category to a company's accounting?
  - id: trackingCategoriesOne
    intent: Get a tracking category
    question: How do I look up one tracking category by id?
  - id: trackingCategoriesUpdate
    intent: Update a tracking category
    question: How do I rename an existing tracking category?
  - id: trackingCategoriesDelete
    intent: Delete a tracking category
    question: How do I delete a tracking category?
  phrasing_ops: 5
  slug: apideck-tracking-categories-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Upload sessions resource represents the sessions used for uploading files to the cloud storage service. It provides methods for managing and accessing the upload sessions, such as creating and resumin
  name: Apideck Upload Sessions API
  phrasing_intents:
  - id: uploadSessionsAdd
    intent: Start a large file upload session
    question: How do I upload a large file that's bigger than 100MB?
  - id: uploadSessionsOne
    intent: Get an upload session's part size
    question: How big should each part of my large file be when uploading?
  - id: uploadSessionsUpload
    intent: Upload one part of a large file
    question: How do I upload a single part of a large file to an upload session?
  - id: uploadSessionsDelete
    intent: Abort an upload session
    question: Can I cancel a large file upload that hasn't finished?
  - id: uploadSessionsFinish
    intent: Finish a large file upload session
    question: How do I finish a large file upload after all parts are uploaded?
  phrasing_ops: 5
  slug: apideck-upload-sessions-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A User represents a CRM team member, including name, email, role, status, and associated permissions within the system.
  name: Apideck Users API
  phrasing_intents:
  - id: usersAll
    intent: List users
    question: Who are the users in our CRM?
  - id: usersAdd
    intent: Create a user
    question: How do I add a new user to the CRM?
  - id: usersOne
    intent: Get a user
    question: What are the details of one user?
  - id: usersUpdate
    intent: Update a user
    question: How do I change a user's details?
  - id: usersDelete
    intent: Delete a user
    question: How do I delete a user from the CRM?
  phrasing_ops: 5
  slug: apideck-users-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: The Webhook Events API from Apideck — 0 operation(s) for webhook events.
  name: Apideck Webhook Events API
  slug: apideck-webhook-events-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Invoices, bills, payments, journal entries, ledger accounts, tax rates and more across 33 accounting platforms.
  name: Apideck Accounting API
  slug: apideck-accounting-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Applicants, applications and jobs across 11 applicant tracking systems.
  name: Apideck ATS API
  slug: apideck-ats-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Contacts, companies, opportunities, leads and pipelines across 21 CRM platforms.
  name: Apideck CRM API
  slug: apideck-crm-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Orders, products, customers and stores across Shopify, WooCommerce, BigCommerce and more.
  name: Apideck Ecommerce API
  slug: apideck-ecommerce-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Files, folders, shared links and drives across Google Drive, Dropbox, OneDrive, Box and SharePoint.
  name: Apideck File Storage API
  slug: apideck-file-storage-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Employees, departments, time off and payroll across 60 HR platforms.
  name: Apideck HRIS API
  slug: apideck-hris-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: Collections, tickets and comments across Jira, Linear, Asana and more.
  name: Apideck Issue Tracking API
  slug: apideck-issue-tracking-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: List companies accessible through the current connection. Only available for multi-company connectors.
  name: Apideck Companies API
  phrasing_intents:
  - id: companiesAll
    intent: List accounting companies
    question: Which accounting companies can my connection see?
  - id: companiesAll
    intent: List CRM companies
    question: How do I list companies in the CRM?
  - id: companiesAdd
    intent: Create a CRM company
    question: How do I add a new company to the CRM?
  - id: companiesOne
    intent: Get a CRM company
    question: How do I look up one company in the CRM?
  - id: companiesUpdate
    intent: Update a CRM company
    question: How do I change an existing company's details in the CRM?
  - id: companiesDelete
    intent: Delete a CRM company
    question: How do I delete a company from the CRM?
  - id: companiesAll
    intent: List HRIS companies
    question: Which companies exist in the HR system?
  - id: companiesAdd
    intent: Create an HRIS company
    question: How do I add a company to the HR system?
  phrasing_ops: 11
  slug: apideck-companies-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: A Department represents an organizational unit, including name, code, and parent department for hierarchical structures.
  name: Apideck Departments API
  phrasing_intents:
  - id: departmentsAll
    intent: List accounting departments
    question: Which departments are set up in our accounting system?
  - id: departmentsAdd
    intent: Create an accounting department
    question: How do I add a new department to our accounting system?
  - id: departmentsOne
    intent: Get an accounting department
    question: What are the details of one accounting department?
  - id: departmentsUpdate
    intent: Update an accounting department
    question: How do I rename an existing accounting department?
  - id: departmentsDelete
    intent: Delete an accounting department
    question: How do I delete a department from our accounting system?
  - id: departmentsAll
    intent: List HR departments
    question: What HR departments exist in the connected HR system?
  - id: departmentsAdd
    intent: Create an HR department
    question: How do I add a department to our HR system?
  - id: departmentsOne
    intent: Get an HR department
    question: What are the details of one HR department?
  phrasing_ops: 10
  slug: apideck-departments-api
- baseURL: https://unify.apideck.com
  baseurl_source: declared
  description: An Employee represents an individual within the organization for accounting purposes, including name, department, hire date, and employment status.
  name: Apideck Employees API
  phrasing_intents:
  - id: employeesAll
    intent: List employees from the accounting integration
    question: Which employees are on the books in the accounting system?
  - id: employeesAdd
    intent: Create an employee in the accounting integration
    question: How do I add a new employee to the accounting system?
  - id: employeesOne
    intent: Get an accounting employee
    question: What are the details of one employee in the accounting system?
  - id: employeesUpdate
    intent: Update an accounting employee
    question: Can I change an employee's job title in the accounting system?
  - id: employeesDelete
    intent: Delete an accounting employee
    question: How do I remove an employee from the accounting system?
  - id: employeesAll
    intent: List employees from the HRIS integration
    question: Which employees are in the HR system?
  - id: employeesAdd
    intent: Create an employee in the HRIS integration
    question: How do I add a new hire to the HR system?
  - id: employeesOne
    intent: Get an HRIS employee
    question: What are the full details of one employee in the HR system?
  phrasing_ops: 10
  slug: apideck-employees-api
artifact_total: 1012
asyncapis:
- description: ''
  name: Apideck Webhooks
  slug: apideck-webhooks
collections:
- collection_type: postman
  name: Apideck Accounting Activities API
  slug: postman-apideck-activities-api
- collection_type: postman
  name: Apideck Accounting Activities Aged Creditors API
  slug: postman-apideck-aged-creditors-api
- collection_type: postman
  name: Apideck Accounting Activities Aged Debtors API
  slug: postman-apideck-aged-debtors-api
- collection_type: postman
  name: Apideck Accounting Activities Attachments API
  slug: postman-apideck-attachments-api
- collection_type: postman
  name: Apideck Accounting Activities Balance Sheet API
  slug: postman-apideck-balance-sheet-api
- collection_type: postman
  name: Apideck Accounting Activities Bank Accounts API
  slug: postman-apideck-bank-accounts-api
- collection_type: postman
  name: Apideck Accounting Activities Bank Feed Accounts API
  slug: postman-apideck-bank-feed-accounts-api
- collection_type: postman
  name: Apideck Accounting Activities Bank Feed Statements API
  slug: postman-apideck-bank-feed-statements-api
- collection_type: postman
  name: Apideck Accounting Activities Bill Payments API
  slug: postman-apideck-bill-payments-api
- collection_type: postman
  name: Apideck Accounting Activities Bills API
  slug: postman-apideck-bills-api
- collection_type: postman
  name: Apideck Accounting Activities Categories API
  slug: postman-apideck-categories-api
- collection_type: postman
  name: Apideck Accounting Activities Companies API
  slug: postman-apideck-companies-api
- collection_type: postman
  name: Apideck Accounting Activities Company Info API
  slug: postman-apideck-company-info-api
- collection_type: postman
  name: Apideck Accounting Activities Contacts API
  slug: postman-apideck-contacts-api
- collection_type: postman
  name: Apideck Accounting Activities Credit Notes API
  slug: postman-apideck-credit-notes-api
- collection_type: postman
  name: Apideck Accounting Activities Custom Object Schemas API
  slug: postman-apideck-custom-object-schemas-api
- collection_type: postman
  name: Apideck Accounting Activities Custom Objects API
  slug: postman-apideck-custom-objects-api
- collection_type: postman
  name: Apideck Accounting Activities Customers API
  slug: postman-apideck-customers-api
- collection_type: postman
  name: Apideck Accounting Activities Departments API
  slug: postman-apideck-departments-api
- collection_type: postman
  name: Apideck Accounting Activities Drive Groups API
  slug: postman-apideck-drive-groups-api
- collection_type: postman
  name: Apideck Accounting Activities Drives API
  slug: postman-apideck-drives-api
- collection_type: postman
  name: Apideck Accounting Activities Employee Payrolls API
  slug: postman-apideck-employee-payrolls-api
- collection_type: postman
  name: Apideck Accounting Activities Employee Schedules API
  slug: postman-apideck-employee-schedules-api
- collection_type: postman
  name: Apideck Accounting Activities Employees API
  slug: postman-apideck-employees-api
- collection_type: postman
  name: Apideck Accounting Activities Expense Categories API
  slug: postman-apideck-expense-categories-api
- collection_type: postman
  name: Apideck Accounting Activities Expense Reports API
  slug: postman-apideck-expense-reports-api
- collection_type: postman
  name: Apideck Accounting Activities Expenses API
  slug: postman-apideck-expenses-api
- collection_type: postman
  name: Apideck Accounting Activities Files API
  slug: postman-apideck-files-api
- collection_type: postman
  name: Apideck Accounting Activities Folders API
  slug: postman-apideck-folders-api
- collection_type: postman
  name: Apideck Accounting Activities Invoice Items API
  slug: postman-apideck-invoice-items-api
- collection_type: postman
  name: Apideck Accounting Activities Invoices API
  slug: postman-apideck-invoices-api
- collection_type: postman
  name: Apideck Accounting Activities Journal Entries API
  slug: postman-apideck-journal-entries-api
- collection_type: postman
  name: Apideck Accounting Activities Leads API
  slug: postman-apideck-leads-api
- collection_type: postman
  name: Apideck Accounting Activities Ledger Accounts API
  slug: postman-apideck-ledger-accounts-api
- collection_type: postman
  name: Apideck Accounting Activities Locations API
  slug: postman-apideck-locations-api
- collection_type: postman
  name: Apideck Accounting Activities Notes API
  slug: postman-apideck-notes-api
- collection_type: postman
  name: Apideck Accounting Activities Opportunities API
  slug: postman-apideck-opportunities-api
- collection_type: postman
  name: Apideck Accounting Activities Payments API
  slug: postman-apideck-payments-api
- collection_type: postman
  name: Apideck Accounting Activities Payrolls API
  slug: postman-apideck-payrolls-api
- collection_type: postman
  name: Apideck Accounting Activities Pipelines API
  slug: postman-apideck-pipelines-api
- collection_type: postman
  name: Apideck Accounting Activities Profit and Loss API
  slug: postman-apideck-profit-and-loss-api
- collection_type: postman
  name: Apideck Accounting Activities Projects API
  slug: postman-apideck-projects-api
- collection_type: postman
  name: Apideck Accounting Activities Purchase Orders API
  slug: postman-apideck-purchase-orders-api
- collection_type: postman
  name: Apideck Accounting Activities Quotes API
  slug: postman-apideck-quotes-api
- collection_type: postman
  name: Apideck Accounting Activities Refunds API
  slug: postman-apideck-refunds-api
- collection_type: postman
  name: Apideck Accounting Activities Shared Links API
  slug: postman-apideck-shared-links-api
- collection_type: postman
  name: Apideck Accounting Activities Subsidiaries API
  slug: postman-apideck-subsidiaries-api
- collection_type: postman
  name: Apideck Accounting Activities Suppliers API
  slug: postman-apideck-suppliers-api
- collection_type: postman
  name: Apideck Accounting Activities Tax Rates API
  slug: postman-apideck-tax-rates-api
- collection_type: postman
  name: Apideck Accounting Activities Time Off Requests API
  slug: postman-apideck-time-off-requests-api
- collection_type: postman
  name: Apideck Accounting Activities Tracking Categories API
  slug: postman-apideck-tracking-categories-api
- collection_type: postman
  name: Apideck Accounting Activities Upload Sessions API
  slug: postman-apideck-upload-sessions-api
- collection_type: postman
  name: Apideck Accounting Activities Users API
  slug: postman-apideck-users-api
- collection_type: open
  name: Apideck Accounting API
  slug: open-apideck-accounting
- collection_type: open
  name: Apideck Accounting Activities API
  slug: open-apideck-activities-api
- collection_type: open
  name: Apideck Accounting Activities Aged Creditors API
  slug: open-apideck-aged-creditors-api
- collection_type: open
  name: Apideck Accounting Activities Aged Debtors API
  slug: open-apideck-aged-debtors-api
- collection_type: open
  name: Apideck Accounting Activities Attachments API
  slug: open-apideck-attachments-api
- collection_type: open
  name: Apideck Accounting Activities Balance Sheet API
  slug: open-apideck-balance-sheet-api
- collection_type: open
  name: Apideck Accounting Activities Bank Accounts API
  slug: open-apideck-bank-accounts-api
- collection_type: open
  name: Apideck Accounting Activities Bank Feed Accounts API
  slug: open-apideck-bank-feed-accounts-api
- collection_type: open
  name: Apideck Accounting Activities Bank Feed Statements API
  slug: open-apideck-bank-feed-statements-api
- collection_type: open
  name: Apideck Accounting Activities Bill Payments API
  slug: open-apideck-bill-payments-api
- collection_type: open
  name: Apideck Accounting Activities Bills API
  slug: open-apideck-bills-api
- collection_type: open
  name: Apideck Accounting Activities Categories API
  slug: open-apideck-categories-api
- collection_type: open
  name: Apideck Accounting Activities Companies API
  slug: open-apideck-companies-api
- collection_type: open
  name: Apideck Accounting Activities Company Info API
  slug: open-apideck-company-info-api
- collection_type: open
  name: Apideck Accounting Activities Contacts API
  slug: open-apideck-contacts-api
- collection_type: open
  name: Apideck Accounting Activities Credit Notes API
  slug: open-apideck-credit-notes-api
- collection_type: open
  name: Apideck CRM API
  slug: open-apideck-crm
- collection_type: open
  name: Apideck Accounting Activities Custom Object Schemas API
  slug: open-apideck-custom-object-schemas-api
- collection_type: open
  name: Apideck Accounting Activities Custom Objects API
  slug: open-apideck-custom-objects-api
- collection_type: open
  name: Apideck Accounting Activities Customers API
  slug: open-apideck-customers-api
- collection_type: open
  name: Apideck Accounting Activities Departments API
  slug: open-apideck-departments-api
- collection_type: open
  name: Apideck Accounting Activities Drive Groups API
  slug: open-apideck-drive-groups-api
- collection_type: open
  name: Apideck Accounting Activities Drives API
  slug: open-apideck-drives-api
- collection_type: open
  name: Apideck Accounting Activities Employee Payrolls API
  slug: open-apideck-employee-payrolls-api
- collection_type: open
  name: Apideck Accounting Activities Employee Schedules API
  slug: open-apideck-employee-schedules-api
- collection_type: open
  name: Apideck Accounting Activities Employees API
  slug: open-apideck-employees-api
- collection_type: open
  name: Apideck Accounting Activities Expense Categories API
  slug: open-apideck-expense-categories-api
- collection_type: open
  name: Apideck Accounting Activities Expense Reports API
  slug: open-apideck-expense-reports-api
- collection_type: open
  name: Apideck Accounting Activities Expenses API
  slug: open-apideck-expenses-api
- collection_type: open
  name: Apideck File storage API
  slug: open-apideck-file-storage
- collection_type: open
  name: Apideck Accounting Activities Files API
  slug: open-apideck-files-api
- collection_type: open
  name: Apideck Accounting Activities Folders API
  slug: open-apideck-folders-api
- collection_type: open
  name: Apideck HRIS API
  slug: open-apideck-hris
- collection_type: open
  name: Apideck Accounting Activities Invoice Items API
  slug: open-apideck-invoice-items-api
- collection_type: open
  name: Apideck Accounting Activities Invoices API
  slug: open-apideck-invoices-api
- collection_type: open
  name: Apideck Accounting Activities Journal Entries API
  slug: open-apideck-journal-entries-api
- collection_type: open
  name: Apideck Accounting Activities Leads API
  slug: open-apideck-leads-api
- collection_type: open
  name: Apideck Accounting Activities Ledger Accounts API
  slug: open-apideck-ledger-accounts-api
- collection_type: open
  name: Apideck Accounting Activities Locations API
  slug: open-apideck-locations-api
- collection_type: open
  name: Apideck Accounting Activities Notes API
  slug: open-apideck-notes-api
- collection_type: open
  name: Apideck Accounting Activities Opportunities API
  slug: open-apideck-opportunities-api
- collection_type: open
  name: Apideck Accounting Activities Payments API
  slug: open-apideck-payments-api
- collection_type: open
  name: Apideck Accounting Activities Payrolls API
  slug: open-apideck-payrolls-api
- collection_type: open
  name: Apideck Accounting Activities Pipelines API
  slug: open-apideck-pipelines-api
- collection_type: open
  name: Apideck Accounting Activities Profit and Loss API
  slug: open-apideck-profit-and-loss-api
- collection_type: open
  name: Apideck Accounting Activities Projects API
  slug: open-apideck-projects-api
- collection_type: open
  name: Apideck Accounting Activities Purchase Orders API
  slug: open-apideck-purchase-orders-api
- collection_type: open
  name: Apideck Accounting Activities Quotes API
  slug: open-apideck-quotes-api
- collection_type: open
  name: Apideck Accounting Activities Refunds API
  slug: open-apideck-refunds-api
- collection_type: open
  name: Apideck Accounting Activities Shared Links API
  slug: open-apideck-shared-links-api
- collection_type: open
  name: Apideck Accounting Activities Subsidiaries API
  slug: open-apideck-subsidiaries-api
- collection_type: open
  name: Apideck Accounting Activities Suppliers API
  slug: open-apideck-suppliers-api
- collection_type: open
  name: Apideck Accounting Activities Tax Rates API
  slug: open-apideck-tax-rates-api
- collection_type: open
  name: Apideck Accounting Activities Time Off Requests API
  slug: open-apideck-time-off-requests-api
- collection_type: open
  name: Apideck Accounting Activities Tracking Categories API
  slug: open-apideck-tracking-categories-api
- collection_type: open
  name: Apideck Accounting Activities Upload Sessions API
  slug: open-apideck-upload-sessions-api
- collection_type: open
  name: Apideck Accounting Activities Users API
  slug: open-apideck-users-api
common:
- group: agent
  href: https://artifacts.apis.io/apideck/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/apideck/cli/apideck-cli.yml
  title: ''
  type: CLI
  url: cli/apideck-cli.yml
- group: design
  href: https://artifacts.apis.io/apideck/rules/apideck-rules.yml
  title: ''
  type: Spectral
  url: rules/apideck-rules.yml
- group: design
  href: https://artifacts.apis.io/apideck/rules/apideck-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/apideck-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apideck/json-ld/apideck-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apideck-context.jsonld
- group: design
  href: https://artifacts.apis.io/apideck/vocabulary/apideck-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apideck-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apideck/asyncapi/apideck-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apideck-webhooks.yml
- group: design
  href: https://artifacts.apis.io/apideck/data-model/apideck-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apideck-data-model.yml
- group: design
  href: https://artifacts.apis.io/apideck/errors/apideck-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apideck-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apideck/conformance/apideck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apideck-conformance.yml
- group: other
  href: https://artifacts.apis.io/apideck/overlays/apideck-activities-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apideck-activities-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/apideck/llms/apideck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apideck-llms.txt
- group: agent
  href: https://artifacts.apis.io/apideck/mcp/apideck-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apideck-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apideck/well-known/apideck-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apideck-well-known.yml
- group: other
  href: https://artifacts.apis.io/apideck/hosts/apideck-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apideck-hosts.yml
- group: build
  href: https://artifacts.apis.io/apideck/integrations/apideck-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apideck-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apideck/vendors/apideck-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apideck-vendors.yml
- group: build
  href: https://artifacts.apis.io/apideck/packages/apideck-packages.yml
  title: ''
  type: Packages
  url: packages/apideck-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.apideck.com/webhooks
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.apideck.com/
- group: auth
  href: https://artifacts.apis.io/apideck/security/apideck-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/apideck-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/apideck/security/apideck-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apideck-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/apideck/rate-limits/apideck-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apideck-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apideck/finops/apideck-finops.yml
  title: ''
  type: FinOps
  url: finops/apideck-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apideck.com/pricing
- group: commercial
  href: https://artifacts.apis.io/apideck/plans/apideck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apideck-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/apideck/capabilities/apideck-capability-edges.yml
  title: Apideck Business Capability Map
  type: CapabilityMap
  url: capabilities/apideck-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/apideck/overview
- group: other
  href: https://artifacts.apis.io/apideck/a2a/apideck-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/apideck-a2a.yml
- group: agent
  href: https://artifacts.apis.io/apideck/agentic-access/apideck-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apideck-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apideck/security/apideck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apideck-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apideck/authentication/apideck-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apideck-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apideck
- group: company
  title: The Realtime Unified API
  type: Website
  url: https://www.apideck.com/
- group: docs
  title: Developer Docs - Apideck
  type: Documentation
  url: https://developers.apideck.com/
- group: start
  title: Get Started - Apideck
  type: GettingStarted
  url: https://developers.apideck.com/get-started
- group: build
  title: Typescript SDK - Apideck
  type: SDKs
  url: https://developers.apideck.com/sdks/node
- group: build
  title: Python SDK - Apideck
  type: SDKs
  url: https://developers.apideck.com/sdks/python
- group: build
  title: Go SDK - Apideck
  type: SDKs
  url: https://developers.apideck.com/sdks/go
- group: build
  title: Java SDK - Apideck
  type: SDKs
  url: https://developers.apideck.com/sdks/java
- group: build
  title: PHP SDK - Apideck
  type: SDKs
  url: https://developers.apideck.com/sdks/php
- group: build
  title: .NET SDK - Apideck
  type: SDKs
  url: https://developers.apideck.com/sdks/dot-net
- group: docs
  title: Guides & tutorials - Apideck
  type: Guide
  url: https://developers.apideck.com/guides
- group: build
  title: Connectors - Apideck
  type: Integrations
  url: https://developers.apideck.com/connectors
- group: build
  title: Connectors - Apideck
  type: Integrations
  url: https://developers.apideck.com/connectors
- group: other
  title: API Explorer - Apideck
  type: Explorer
  url: https://developers.apideck.com/api-explorer
- group: start
  title: none
  type: Login
  url: https://platform.apideck.com/login
- group: start
  title: none
  type: Signup
  url: https://platform.apideck.com/login
- group: operate
  title: Apideck Help Center
  type: Support
  url: https://help.apideck.com/
- group: operate
  title: API Changelog - Apideck
  type: ChangeLog
  url: https://developers.apideck.com/changelog
- group: design
  title: Errors - Apideck
  type: ErrorCodes
  url: https://developers.apideck.com/errors
- group: build
  title: Samples & integration examples - Apideck
  type: Examples
  url: https://developers.apideck.com/samples
- group: other
  title: Use cases & examples - Apideck
  type: UseCases
  url: https://developers.apideck.com/use-cases
- group: auth
  title: Welcome to our Compliance Center | Apideck Compliance Center
  type: Security
  url: https://compliance.apideck.com/
- group: auth
  title: Welcome to our Compliance Center | Apideck Compliance Center
  type: Compliance
  url: https://compliance.apideck.com/
- group: commercial
  title: Privacy Policy | Apideck Compliance Center
  type: PrivacyPolicy
  url: https://compliance.apideck.com/privacy-policy
- group: commercial
  title: Terms | Apideck Compliance Center
  type: TermsOfService
  url: https://compliance.apideck.com/terms
- group: commercial
  title: SLA | Apideck Compliance Center
  type: ServiceLevelAgreement
  url: https://compliance.apideck.com/sla
- group: auth
  title: GDPR (EU) | Apideck Compliance Center
  type: GDPR
  url: https://compliance.apideck.com/gdpr
- group: commercial
  title: Apideck Unify - Pricing
  type: Pricing
  url: https://www.apideck.com/pricing
- group: operate
  title: Apideck Status
  type: StatusPage
  url: https://status.apideck.com/
- group: company
  title: Apideck Blog
  type: Blog
  url: https://www.apideck.com/blog
- group: docs
  title: Apideck OpenAPI Specifications
  type: OpenAPI
  url: https://github.com/apideck-libraries/openapi-specs
- group: build
  title: Apideck Libraries - GitHub
  type: GitHubOrganization
  url: https://github.com/apideck-libraries
- group: build
  title: Apideck - GitHub
  type: GitHubOrganization
  url: https://github.com/apideck-io
- group: auth
  title: Apideck Vault
  type: Authentication
  url: https://www.apideck.com/products/vault
- group: other
  title: Apideck Unified APIs
  type: Products
  url: https://www.apideck.com/unified-apis
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.apideck.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/apideck/terms/apideck-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apideck-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apideck/privacy/apideck-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apideck-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apideck/eligibility/apideck-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apideck-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apideck-libraries/api-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apideck.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.apideck.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.apideck.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-07'
  detail: Apideck developer docs are JavaScript‑rendered, preventing reliable machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.apideck.com/
  reason: js-rendered-docs
  state: unreadable
created: '2025-07-15'
description: Apideck offers a unified API that connects to 55+ accounting and ERP platforms, enabling developers to read and write standardized accounting data such as invoices, bills, transactions, and financial statements through a single set of endpoints. The service targets vertical SaaS, B2B FinTech, and other product teams that need to integrate accounting functionality quickly, providing token handling, connection management, and real‑time data processing without storing customer records.
features:
- name: Unified APIs
- name: Data Sync
- name: Native Webhooks
- name: Virtualized Webhooks
- name: Authenticaiton
- name: Authorization
- name: Vault
- name: Secure environment
- name: Multi-factor authentication
- name: Restricted network access
- name: Data encryption
- name: Secure development practices
- name: Realtime monitoring
- name: SDKs
- name: Login With GitHub
- name: Login With Google
- name: API Testing
- name: Scalable Pricing
- name: Debugging
- name: Proxies
finops:
- has_sources: true
  method: derived
  name: Apideck Finops
  primary_unit: month, 25 consumers
  service_category: ''
  slug: apideck-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
integrations:
- name: Acerta
- name: Act
- name: ActiveCampaign
- name: Acumatica
- name: ADP iHCM
- name: ADP Workforce Now
- name: AFAS Software
- name: Albacross
- name: AlexisHR
- name: Amazon Seller Central
- name: Asana
- name: Attio
- name: auth-only
- name: Azure DevOps
- name: BambooHR
- name: banqUP
- name: Basecamp
- name: BigCommerce
- name: bol.com
- name: Box
- name: Breathe HR
- name: Bullhorn ATS
- name: Calendly
- name: CatalystOne
- name: Cegid Talentsoft
- name: Ceridian Dayforce
- name: Cezanne HR
- name: CharlieHR
- name: chatchat
- name: CIPHR
- name: Clear Books
- name: ClickUp
- name: Close.io
- name: Clover
- name: Copper
- name: Crisp
- name: Deel
- name: DigitalOcean
- name: Drift
- name: Dropbox
- name: early-access
- name: Employment Hero
- name: Etsy
- name: Exact Online
- name: Exact Online NL
- name: Exact Online UK
- name: Factorial
- name: Flexmail
- name: Folks HR
- name: Fourth
- name: FreeAgent
- name: FreshBooks
- name: Freshteam
- name: Freshworks CRM
- name: GeoDynamics
- name: GitHub
- name: GitLab
- name: GitLab server (on-prem)
- name: Gmail
- name: Google Analytics
- name: Google BigQuery
- name: Google Calendar
- name: Google Contacts
- name: Google Drive
- name: Google Sheets
- name: Google Tag Manager
- name: Google Workspace
- name: Greenhouse
- name: Group S
- name: Heap
- name: Hibob
- name: Holded
- name: Homerun HR
- name: HR Works
- name: HubSpot
- name: Humaans
- name: Intercom
- name: IRIS Cascade HR
- name: Iubenda
- name: JetBrains YouTrack
- name: Jira
- name: Jira Data Center
- name: Jira Service Desk
- name: journy.io
- name: JumpCloud
- name: Justworks
- name: Kashflow
- name: Keka HR
- name: Kenjo
- name: Kustomer
- name: Lever
- name: Lightspeed
- name: Lightspeed eCom (C-Series)
- name: Linear
- name: Loket.nl
- name: Lucca
- name: Magento
- name: MailChimp
- name: Mailgun
- name: MessageBird
- name: Metomic
- name: Microsoft Dynamics 365 Business Central
- name: Microsoft Dynamics 365 Human Resources
- name: Microsoft Dynamics CRM
- name: Microsoft Entra
- name: Microsoft Outlook
- name: Microsoft Teams
- name: Mollie
- name: monday.com
- name: MRI Software
- name: MYOB
- name: MYOB Acumatica
- name: Namely
- name: NetSuite
- name: Notion
- name: Odoo
- name: Officient
- name: Okta
- name: OneDrive
- name: OneLogin
- name: OneTrust
- name: Outlook Calendar
- name: Paychex
- name: PayFit
- name: Paylocity
- name: People HR
- name: Personio
- name: Picqer
- name: Pipedrive
- name: Planhat
- name: Plivo
- name: Portt
- name: Prestashop
- name: Procountor
- name: QuickBooks
- name: Recruitee
- name: RUN Powered by ADP
- name: Sage Business Cloud Accounting
- name: Sage HR
- name: Sage Intacct
- name: Salesflare
- name: Salesforce
- name: SAP SuccessFactors
- name: Sapling
- name: SD Worx
- name: SD Worx (Web service)
- name: Securex
- name: Segment
- name: Sendgrid
- name: ServiceNow
- name: Sesame HR
- name: SharePoint
- name: Shopify
- name: Shopware
- name: Shortcut
- name: Slack
- name: Square
- name: Sympa
- name: Teamleader
- name: Teamtailor
- name: Telnyx
- name: TikTok Shop
- name: Toast
- name: TriNet
- name: Twilio
- name: Typeform
- name: UKG Pro
- name: Visma Netvisor
- name: Visma Nmbrs
- name: Vonage
- name: Walmart
- name: Webexpenses
- name: Wix
- name: WooCommerce
- name: Workable
- name: Workday
- name: Xero
- name: Zendesk
- name: Zendesk Sell
- name: Zenefits
- name: Zoho Books
- name: Zoho CRM
- name: Zoho People
json_schemas:
- name: Account Code
  property_count: 0
  slug: apideck-accountcode
- name: Account Id
  property_count: 0
  slug: apideck-accountid
- name: AccountingBankAccount
  property_count: 27
  slug: apideck-accounting-bank-account
- name: AccountingDepartment
  property_count: 15
  slug: apideck-accounting-department
- name: AccountingEmployee
  property_count: 31
  slug: apideck-accounting-employee
- name: AccountingLocation
  property_count: 16
  slug: apideck-accounting-location
- name: AccountingBankAccount
  property_count: 27
  slug: apideck-accountingbankaccount
- name: Accounting by Row
  property_count: 0
  slug: apideck-accountingbyrow
- name: CompanyId
  property_count: 0
  slug: apideck-accountingcompanyid
- name: AccountingConnectionCompany
  property_count: 2
  slug: apideck-accountingconnectioncompany
- name: AccountingCustomer
  property_count: 0
  slug: apideck-accountingcustomer
- name: AccountingDepartment
  property_count: 15
  slug: apideck-accountingdepartment
- name: AccountingDepartmentsFilter
  property_count: 1
  slug: apideck-accountingdepartmentsfilter
- name: AccountingEmployee
  property_count: 31
  slug: apideck-accountingemployee
- name: AccountingEmployeesFilter
  property_count: 2
  slug: apideck-accountingemployeesfilter
- name: AccountingEventType
  property_count: 0
  slug: apideck-accountingeventtype
- name: Invoice Id
  property_count: 0
  slug: apideck-accountinginvoiceid
- name: AccountingLocation
  property_count: 16
  slug: apideck-accountinglocation
- name: AccountingLocationsFilter
  property_count: 1
  slug: apideck-accountinglocationsfilter
- name: Accounting period
  property_count: 0
  slug: apideck-accountingperiod
- name: Project ID
  property_count: 0
  slug: apideck-accountingprojectid
- name: Sales Order ID
  property_count: 0
  slug: apideck-accountingsalesorderid
- name: AccountingWebhookEvent
  property_count: 1
  slug: apideck-accountingwebhookevent
- name: Account Name
  property_count: 0
  slug: apideck-accountname
- name: Is active
  property_count: 0
  slug: apideck-active
- name: ActivitiesFilter
  property_count: 5
  slug: apideck-activitiesfilter
- name: ActivitiesSort
  property_count: 2
  slug: apideck-activitiessort
- name: Activity
  property_count: 52
  slug: apideck-activity
- name: ActivityAttendee
  property_count: 14
  slug: apideck-activityattendee
- name: Address
  property_count: 25
  slug: apideck-address
- name: AgedCreditors
  property_count: 5
  slug: apideck-agedcreditors
- name: AgedDebtors
  property_count: 5
  slug: apideck-ageddebtors
- name: AgedReportFilter
  property_count: 5
  slug: apideck-agedreportfilter
- name: Allocation
  property_count: 5
  slug: apideck-allocation
- name: Amount
  property_count: 0
  slug: apideck-amount
- name: Applicant
  property_count: 6
  slug: apideck-applicant
- name: ApplicantsResponse
  property_count: 4
  slug: apideck-applicants-response
- name: Attachment
  property_count: 13
  slug: apideck-attachment
- name: AttachmentReference
  property_count: 2
  slug: apideck-attachmentreference
- name: AttachmentReferenceType
  property_count: 0
  slug: apideck-attachmentreferencetype
- name: BadRequestResponse
  property_count: 7
  slug: apideck-badrequestresponse
- name: Balance by Period
  property_count: 4
  slug: apideck-balancebyperiod
- name: Balance by Transaction
  property_count: 7
  slug: apideck-balancebytransaction
- name: BalanceSheet
  property_count: 1
  slug: apideck-balancesheet
- name: Balance Sheet Account
  property_count: 5
  slug: apideck-balancesheetaccount
- name: Balance Sheet Account Record
  property_count: 4
  slug: apideck-balancesheetaccountrecord
- name: Balance Sheet Accounts
  property_count: 0
  slug: apideck-balancesheetaccounts
- name: BalanceSheetFilter
  property_count: 6
  slug: apideck-balancesheetfilter
- name: BankFeedAccount
  property_count: 15
  slug: apideck-bank-feed-account
- name: BankFeedStatement
  property_count: 14
  slug: apideck-bank-feed-statement
- name: BankAccount
  property_count: 12
  slug: apideck-bankaccount
- name: BankAccountFilter
  property_count: 1
  slug: apideck-bankaccountfilter
- name: Account Name
  property_count: 0
  slug: apideck-bankaccountname
- name: Account Number
  property_count: 0
  slug: apideck-bankaccountnumber
- name: BankAccountsFilter
  property_count: 3
  slug: apideck-bankaccountsfilter
- name: BankAccountsSort
  property_count: 2
  slug: apideck-bankaccountssort
- name: Bank Code
  property_count: 0
  slug: apideck-bankcode
- name: BankFeedAccount
  property_count: 15
  slug: apideck-bankfeedaccount
- name: BankFeedStatement
  property_count: 14
  slug: apideck-bankfeedstatement
- name: Bank Name
  property_count: 0
  slug: apideck-bankname
- name: Benefit
  property_count: 3
  slug: apideck-benefit
- name: BIC/SWIFT Code
  property_count: 0
  slug: apideck-bic
- name: BillPayment
  property_count: 29
  slug: apideck-bill-payment
- name: Bill
  property_count: 51
  slug: apideck-bill
- name: Bill Line Item
  property_count: 38
  slug: apideck-billlineitem
- name: BillPayment
  property_count: 29
  slug: apideck-billpayment
- name: BillsFilter
  property_count: 2
  slug: apideck-billsfilter
- name: BillsSort
  property_count: 2
  slug: apideck-billssort
- name: Birth Date
  property_count: 0
  slug: apideck-birthday
- name: Branch Identifier
  property_count: 0
  slug: apideck-branchidentifier
- name: BSB Number
  property_count: 0
  slug: apideck-bsbnumber
- name: CategoriesFilter
  property_count: 1
  slug: apideck-categoriesfilter
- name: Category
  property_count: 12
  slug: apideck-category
- name: Channel
  property_count: 0
  slug: apideck-channel
- name: CompaniesFilter
  property_count: 3
  slug: apideck-companiesfilter
- name: CompaniesSort
  property_count: 2
  slug: apideck-companiessort
- name: Company
  property_count: 42
  slug: apideck-company
- name: Company ID
  property_count: 0
  slug: apideck-companyid
- name: CompanyInfo
  property_count: 24
  slug: apideck-companyinfo
- name: Company name
  property_count: 0
  slug: apideck-companyname
- name: Compensation
  property_count: 6
  slug: apideck-compensation
- name: Contact
  property_count: 41
  slug: apideck-contact
- name: ContactsResponse
  property_count: 4
  slug: apideck-contacts-response
- name: ContactsFilter
  property_count: 9
  slug: apideck-contactsfilter
- name: ContactsSort
  property_count: 2
  slug: apideck-contactssort
- name: CopyFolderRequest
  property_count: 4
  slug: apideck-copy-folder-request
- name: CopyFolderRequest
  property_count: 4
  slug: apideck-copyfolderrequest
- name: Country Code
  property_count: 0
  slug: apideck-country
- name: CreateFolderRequest
  property_count: 6
  slug: apideck-create-folder-request
- name: CreateUploadSessionRequest
  property_count: 5
  slug: apideck-create-upload-session-request
- name: CreateAccountingDepartmentResponse
  property_count: 7
  slug: apideck-createaccountingdepartmentresponse
- name: CreateAccountingEmployeeResponse
  property_count: 7
  slug: apideck-createaccountingemployeeresponse
- name: CreateAccountingLocationResponse
  property_count: 7
  slug: apideck-createaccountinglocationresponse
- name: CreateActivityResponse
  property_count: 7
  slug: apideck-createactivityresponse
- name: CreateAttachmentRequest
  property_count: 4
  slug: apideck-createattachmentrequest
- name: CreateAttachmentResponse
  property_count: 7
  slug: apideck-createattachmentresponse
- name: CreateBankAccountResponse
  property_count: 6
  slug: apideck-createbankaccountresponse
- name: CreateBankFeedAccountResponse
  property_count: 7
  slug: apideck-createbankfeedaccountresponse
- name: CreateBankFeedStatementResponse
  property_count: 7
  slug: apideck-createbankfeedstatementresponse
- name: CreateBillPaymentResponse
  property_count: 7
  slug: apideck-createbillpaymentresponse
- name: CreateBillResponse
  property_count: 7
  slug: apideck-createbillresponse
- name: CreateCompanyResponse
  property_count: 7
  slug: apideck-createcompanyresponse
- name: CreateContactResponse
  property_count: 7
  slug: apideck-createcontactresponse
- name: CreateCreditNoteResponse
  property_count: 7
  slug: apideck-createcreditnoteresponse
- name: CreateCustomerResponse
  property_count: 7
  slug: apideck-createcustomerresponse
- name: CreateCustomObjectResponse
  property_count: 7
  slug: apideck-createcustomobjectresponse
- name: CreateCustomObjectSchemaResponse
  property_count: 7
  slug: apideck-createcustomobjectschemaresponse
- name: Created at (timestamp)
  property_count: 0
  slug: apideck-createdat
- name: Created by
  property_count: 0
  slug: apideck-createdby
- name: CreateDepartmentResponse
  property_count: 7
  slug: apideck-createdepartmentresponse
- name: CreateDriveGroupResponse
  property_count: 7
  slug: apideck-createdrivegroupresponse
- name: CreateDriveResponse
  property_count: 7
  slug: apideck-createdriveresponse
- name: CreateEmployeeResponse
  property_count: 7
  slug: apideck-createemployeeresponse
- name: CreateExpenseCategoryResponse
  property_count: 7
  slug: apideck-createexpensecategoryresponse
- name: CreateExpenseReportResponse
  property_count: 7
  slug: apideck-createexpensereportresponse
- name: CreateExpenseResponse
  property_count: 7
  slug: apideck-createexpenseresponse
- name: CreateFileRequest
  property_count: 5
  slug: apideck-createfilerequest
- name: CreateFileResponse
  property_count: 7
  slug: apideck-createfileresponse
- name: CreateFolderRequest
  property_count: 6
  slug: apideck-createfolderrequest
- name: CreateFolderResponse
  property_count: 7
  slug: apideck-createfolderresponse
- name: CreateHrisCompanyResponse
  property_count: 7
  slug: apideck-createhriscompanyresponse
- name: CreateInvoiceItemResponse
  property_count: 7
  slug: apideck-createinvoiceitemresponse
- name: CreateInvoiceResponse
  property_count: 7
  slug: apideck-createinvoiceresponse
- name: CreateJournalEntryResponse
  property_count: 7
  slug: apideck-createjournalentryresponse
- name: CreateLeadResponse
  property_count: 7
  slug: apideck-createleadresponse
- name: CreateLedgerAccountResponse
  property_count: 7
  slug: apideck-createledgeraccountresponse
- name: CreateNoteResponse
  property_count: 7
  slug: apideck-createnoteresponse
- name: CreateOpportunityResponse
  property_count: 7
  slug: apideck-createopportunityresponse
- name: CreatePaymentResponse
  property_count: 7
  slug: apideck-createpaymentresponse
- name: CreatePipelineResponse
  property_count: 7
  slug: apideck-createpipelineresponse
- name: CreateProjectResponse
  property_count: 6
  slug: apideck-createprojectresponse
- name: CreatePurchaseOrderResponse
  property_count: 7
  slug: apideck-createpurchaseorderresponse
- name: CreateQuoteResponse
  property_count: 6
  slug: apideck-createquoteresponse
- name: CreateRefundResponse
  property_count: 7
  slug: apideck-createrefundresponse
- name: CreateSharedLinkResponse
  property_count: 7
  slug: apideck-createsharedlinkresponse
- name: CreateSubsidiaryResponse
  property_count: 7
  slug: apideck-createsubsidiaryresponse
- name: CreateSupplierResponse
  property_count: 7
  slug: apideck-createsupplierresponse
- name: CreateTaxRateResponse
  property_count: 7
  slug: apideck-createtaxrateresponse
- name: CreateTimeOffRequestResponse
  property_count: 7
  slug: apideck-createtimeoffrequestresponse
- name: CreateTrackingCategoryResponse
  property_count: 7
  slug: apideck-createtrackingcategoryresponse
- name: CreateUploadSessionRequest
  property_count: 5
  slug: apideck-createuploadsessionrequest
- name: CreateUploadSessionResponse
  property_count: 7
  slug: apideck-createuploadsessionresponse
- name: CreateUserResponse
  property_count: 7
  slug: apideck-createuserresponse
- name: CreditNote
  property_count: 37
  slug: apideck-credit-note
- name: CreditNote
  property_count: 37
  slug: apideck-creditnote
- name: CreditNotesFilter
  property_count: 1
  slug: apideck-creditnotesfilter
- name: CreditNotesSort
  property_count: 2
  slug: apideck-creditnotessort
- name: Credit or Debit
  property_count: 0
  slug: apideck-creditordebit
- name: CrmEventType
  property_count: 0
  slug: apideck-crmeventtype
- name: CrmWebhookEvent
  property_count: 10
  slug: apideck-crmwebhookevent
- name: Currency
  property_count: 0
  slug: apideck-currency
- name: Currency Exchange Rate
  property_count: 0
  slug: apideck-currencyrate
- name: CustomObjectSchema
  property_count: 11
  slug: apideck-custom-object-schema
- name: CustomObject
  property_count: 9
  slug: apideck-custom-object
- name: Customer
  property_count: 39
  slug: apideck-customer
- name: CustomersFilter
  property_count: 8
  slug: apideck-customersfilter
- name: CustomersSort
  property_count: 2
  slug: apideck-customerssort
- name: CustomField
  property_count: 4
  slug: apideck-customfield
- name: CustomMappings
  property_count: 0
  slug: apideck-custommappings
- name: CustomObject
  property_count: 9
  slug: apideck-customobject
- name: CustomObjectSchema
  property_count: 11
  slug: apideck-customobjectschema
- name: CustomObjectSchemasSort
  property_count: 2
  slug: apideck-customobjectschemassort
- name: CustomObjectsSort
  property_count: 2
  slug: apideck-customobjectssort
- name: Deceased Date
  property_count: 0
  slug: apideck-deceasedon
- name: Deduction
  property_count: 2
  slug: apideck-deduction
- name: DeleteAccountingDepartmentResponse
  property_count: 7
  slug: apideck-deleteaccountingdepartmentresponse
- name: DeleteAccountingEmployeeResponse
  property_count: 7
  slug: apideck-deleteaccountingemployeeresponse
- name: DeleteAccountingLocationResponse
  property_count: 7
  slug: apideck-deleteaccountinglocationresponse
- name: DeleteActivityResponse
  property_count: 7
  slug: apideck-deleteactivityresponse
- name: DeleteAttachmentResponse
  property_count: 7
  slug: apideck-deleteattachmentresponse
- name: DeleteBankAccountResponse
  property_count: 6
  slug: apideck-deletebankaccountresponse
- name: DeleteBankFeedAccountResponse
  property_count: 7
  slug: apideck-deletebankfeedaccountresponse
- name: DeleteBankFeedStatementResponse
  property_count: 7
  slug: apideck-deletebankfeedstatementresponse
- name: DeleteBillPaymentResponse
  property_count: 7
  slug: apideck-deletebillpaymentresponse
- name: DeleteBillResponse
  property_count: 7
  slug: apideck-deletebillresponse
- name: DeleteCompanyResponse
  property_count: 7
  slug: apideck-deletecompanyresponse
- name: DeleteContactResponse
  property_count: 7
  slug: apideck-deletecontactresponse
- name: DeleteCreditNoteResponse
  property_count: 7
  slug: apideck-deletecreditnoteresponse
- name: DeleteCustomerResponse
  property_count: 7
  slug: apideck-deletecustomerresponse
- name: DeleteCustomObjectResponse
  property_count: 7
  slug: apideck-deletecustomobjectresponse
- name: DeleteCustomObjectSchemaResponse
  property_count: 7
  slug: apideck-deletecustomobjectschemaresponse
- name: Deleted
  property_count: 0
  slug: apideck-deleted
- name: DeleteDepartmentResponse
  property_count: 7
  slug: apideck-deletedepartmentresponse
- name: DeleteDriveGroupResponse
  property_count: 7
  slug: apideck-deletedrivegroupresponse
- name: DeleteDriveResponse
  property_count: 7
  slug: apideck-deletedriveresponse
- name: DeleteEmployeeResponse
  property_count: 7
  slug: apideck-deleteemployeeresponse
- name: DeleteExpenseCategoryResponse
  property_count: 7
  slug: apideck-deleteexpensecategoryresponse
- name: DeleteExpenseReportResponse
  property_count: 7
  slug: apideck-deleteexpensereportresponse
- name: DeleteExpenseResponse
  property_count: 7
  slug: apideck-deleteexpenseresponse
- name: DeleteFileResponse
  property_count: 7
  slug: apideck-deletefileresponse
- name: DeleteFolderResponse
  property_count: 7
  slug: apideck-deletefolderresponse
- name: DeleteHrisCompanyResponse
  property_count: 7
  slug: apideck-deletehriscompanyresponse
- name: DeleteInvoiceItemResponse
  property_count: 0
  slug: apideck-deleteinvoiceitemresponse
- name: DeleteInvoiceResponse
  property_count: 7
  slug: apideck-deleteinvoiceresponse
- name: DeleteJournalEntryResponse
  property_count: 7
  slug: apideck-deletejournalentryresponse
- name: DeleteLeadResponse
  property_count: 7
  slug: apideck-deleteleadresponse
- name: DeleteLedgerAccountResponse
  property_count: 7
  slug: apideck-deleteledgeraccountresponse
- name: DeleteNoteResponse
  property_count: 7
  slug: apideck-deletenoteresponse
- name: DeleteOpportunityResponse
  property_count: 7
  slug: apideck-deleteopportunityresponse
- name: DeletePaymentResponse
  property_count: 7
  slug: apideck-deletepaymentresponse
- name: DeletePipelineResponse
  property_count: 7
  slug: apideck-deletepipelineresponse
- name: DeleteProjectResponse
  property_count: 6
  slug: apideck-deleteprojectresponse
- name: DeletePurchaseOrderResponse
  property_count: 7
  slug: apideck-deletepurchaseorderresponse
- name: DeleteQuoteResponse
  property_count: 6
  slug: apideck-deletequoteresponse
- name: DeleteRefundResponse
  property_count: 7
  slug: apideck-deleterefundresponse
- name: DeleteSharedLinkResponse
  property_count: 7
  slug: apideck-deletesharedlinkresponse
- name: DeleteSubsidiaryResponse
  property_count: 7
  slug: apideck-deletesubsidiaryresponse
- name: DeleteSupplierResponse
  property_count: 7
  slug: apideck-deletesupplierresponse
- name: DeleteTaxRateResponse
  property_count: 7
  slug: apideck-deletetaxrateresponse
- name: DeleteTimeOffRequestResponse
  property_count: 7
  slug: apideck-deletetimeoffrequestresponse
- name: DeleteTrackingCategoryResponse
  property_count: 7
  slug: apideck-deletetrackingcategoryresponse
- name: DeleteUploadSessionResponse
  property_count: 7
  slug: apideck-deleteuploadsessionresponse
- name: DeleteUserResponse
  property_count: 7
  slug: apideck-deleteuserresponse
- name: Department
  property_count: 11
  slug: apideck-department
- name: Department ID
  property_count: 0
  slug: apideck-departmentid
- name: Department
  property_count: 0
  slug: apideck-deprecateddepartment
- name: Linked Supplier
  property_count: 5
  slug: apideck-deprecatedlinkedsupplier
- name: DeprecatedLinkedTrackingCategory
  property_count: 2
  slug: apideck-deprecatedlinkedtrackingcategory
- name: Description
  property_count: 0
  slug: apideck-description
- name: Discount Percentage
  property_count: 0
  slug: apideck-discountpercentage
- name: Display id
  property_count: 0
  slug: apideck-displayid
- name: Division
  property_count: 0
  slug: apideck-division
- name: DownstreamId
  property_count: 0
  slug: apideck-downstreamid
- name: DriveGroup
  property_count: 10
  slug: apideck-drive-group
- name: Drive
  property_count: 9
  slug: apideck-drive
- name: DriveGroup
  property_count: 10
  slug: apideck-drivegroup
- name: DriveGroupsFilter
  property_count: 1
  slug: apideck-drivegroupsfilter
- name: DrivesFilter
  property_count: 1
  slug: apideck-drivesfilter
- name: Due date
  property_count: 0
  slug: apideck-duedate
- name: Email
  property_count: 3
  slug: apideck-email
- name: Employee
  property_count: 67
  slug: apideck-employee
- name: compensation
  property_count: 8
  slug: apideck-employeecompensation
- name: Employee ID
  property_count: 0
  slug: apideck-employeeid
- name: job
  property_count: 14
  slug: apideck-employeejob
- name: EmployeeList
  property_count: 5
  slug: apideck-employeelist
- name: Employee number
  property_count: 0
  slug: apideck-employeenumber
- name: EmployeePayroll
  property_count: 10
  slug: apideck-employeepayroll
- name: EmployeeSchedules
  property_count: 2
  slug: apideck-employeeschedules
- name: EmployeesFilter
  property_count: 11
  slug: apideck-employeesfilter
- name: EmployeesOneFilter
  property_count: 1
  slug: apideck-employeesonefilter
- name: EmployeesSort
  property_count: 2
  slug: apideck-employeessort
- name: Employment status
  property_count: 0
  slug: apideck-employmentstatus
- name: ExpenseCategory
  property_count: 19
  slug: apideck-expense-category
- name: ExpenseReport
  property_count: 33
  slug: apideck-expense-report
- name: Expense
  property_count: 35
  slug: apideck-expense
- name: ExpenseCategoriesFilter
  property_count: 2
  slug: apideck-expensecategoriesfilter
- name: ExpenseCategory
  property_count: 19
  slug: apideck-expensecategory
- name: ExpenseLineItem
  property_count: 20
  slug: apideck-expenselineitem
- name: ExpenseReport
  property_count: 33
  slug: apideck-expensereport
- name: ExpenseReportLineItem
  property_count: 24
  slug: apideck-expensereportlineitem
- name: ExpenseReportsFilter
  property_count: 3
  slug: apideck-expensereportsfilter
- name: ExpensesFilter
  property_count: 3
  slug: apideck-expensesfilter
- name: ExpiresAt
  property_count: 0
  slug: apideck-expiresat
- name: File
  property_count: 6
  slug: apideck-file
- name: FilesResponse
  property_count: 4
  slug: apideck-files-response
- name: FilesSearch
  property_count: 3
  slug: apideck-files-search
- name: FilesFilter
  property_count: 3
  slug: apideck-filesfilter
- name: FileSize
  property_count: 0
  slug: apideck-filesize
- name: FilesSearch
  property_count: 3
  slug: apideck-filessearch
- name: FilesSort
  property_count: 2
  slug: apideck-filessort
- name: FileStorageEventType
  property_count: 0
  slug: apideck-filestorageeventtype
- name: FileStorageWebhookEvent
  property_count: 10
  slug: apideck-filestoragewebhookevent
- name: FileType
  property_count: 0
  slug: apideck-filetype
- name: First name
  property_count: 0
  slug: apideck-firstname
- name: Folder
  property_count: 15
  slug: apideck-folder
- name: Gender
  property_count: 0
  slug: apideck-gender
- name: GetAccountingDepartmentResponse
  property_count: 7
  slug: apideck-getaccountingdepartmentresponse
- name: GetAccountingDepartmentsResponse
  property_count: 9
  slug: apideck-getaccountingdepartmentsresponse
- name: GetAccountingEmployeeResponse
  property_count: 7
  slug: apideck-getaccountingemployeeresponse
- name: GetAccountingEmployeesResponse
  property_count: 9
  slug: apideck-getaccountingemployeesresponse
- name: GetAccountingLocationResponse
  property_count: 7
  slug: apideck-getaccountinglocationresponse
- name: GetAccountingLocationsResponse
  property_count: 9
  slug: apideck-getaccountinglocationsresponse
- name: GetActivitiesResponse
  property_count: 9
  slug: apideck-getactivitiesresponse
- name: GetActivityResponse
  property_count: 7
  slug: apideck-getactivityresponse
- name: GetAgedCreditorsResponse
  property_count: 7
  slug: apideck-getagedcreditorsresponse
- name: GetAgedDebtorsResponse
  property_count: 7
  slug: apideck-getageddebtorsresponse
- name: GetAttachmentResponse
  property_count: 7
  slug: apideck-getattachmentresponse
- name: GetAttachmentsResponse
  property_count: 9
  slug: apideck-getattachmentsresponse
- name: GetBalanceSheetResponse
  property_count: 7
  slug: apideck-getbalancesheetresponse
- name: GetBankAccountResponse
  property_count: 6
  slug: apideck-getbankaccountresponse
- name: GetBankAccountsResponse
  property_count: 8
  slug: apideck-getbankaccountsresponse
- name: GetBankFeedAccountResponse
  property_count: 7
  slug: apideck-getbankfeedaccountresponse
- name: GetBankFeedAccountsResponse
  property_count: 9
  slug: apideck-getbankfeedaccountsresponse
- name: GetBankFeedStatementResponse
  property_count: 7
  slug: apideck-getbankfeedstatementresponse
- name: GetBankFeedStatementsResponse
  property_count: 9
  slug: apideck-getbankfeedstatementsresponse
- name: GetBillPaymentResponse
  property_count: 7
  slug: apideck-getbillpaymentresponse
- name: GetBillPaymentsResponse
  property_count: 9
  slug: apideck-getbillpaymentsresponse
- name: GetBillResponse
  property_count: 7
  slug: apideck-getbillresponse
- name: GetBillsResponse
  property_count: 9
  slug: apideck-getbillsresponse
- name: GetCategoriesResponse
  property_count: 9
  slug: apideck-getcategoriesresponse
- name: GetCategoryResponse
  property_count: 7
  slug: apideck-getcategoryresponse
- name: GetCompaniesResponse
  property_count: 8
  slug: apideck-getcompaniesresponse
- name: GetCompanyInfoResponse
  property_count: 7
  slug: apideck-getcompanyinforesponse
- name: GetCompanyResponse
  property_count: 7
  slug: apideck-getcompanyresponse
- name: GetContactResponse
  property_count: 7
  slug: apideck-getcontactresponse
- name: GetContactsResponse
  property_count: 9
  slug: apideck-getcontactsresponse
- name: GetCreditNoteResponse
  property_count: 7
  slug: apideck-getcreditnoteresponse
- name: GetCreditNotesResponse
  property_count: 9
  slug: apideck-getcreditnotesresponse
- name: GetCustomerResponse
  property_count: 7
  slug: apideck-getcustomerresponse
- name: GetCustomersResponse
  property_count: 9
  slug: apideck-getcustomersresponse
- name: GetCustomObjectResponse
  property_count: 7
  slug: apideck-getcustomobjectresponse
- name: GetCustomObjectSchemaResponse
  property_count: 7
  slug: apideck-getcustomobjectschemaresponse
- name: GetCustomObjectSchemasResponse
  property_count: 9
  slug: apideck-getcustomobjectschemasresponse
- name: GetCustomObjectsResponse
  property_count: 9
  slug: apideck-getcustomobjectsresponse
- name: GetDepartmentResponse
  property_count: 7
  slug: apideck-getdepartmentresponse
- name: GetDepartmentsResponse
  property_count: 9
  slug: apideck-getdepartmentsresponse
- name: GetDriveGroupResponse
  property_count: 7
  slug: apideck-getdrivegroupresponse
- name: GetDriveGroupsResponse
  property_count: 9
  slug: apideck-getdrivegroupsresponse
- name: GetDriveResponse
  property_count: 7
  slug: apideck-getdriveresponse
- name: GetDrivesResponse
  property_count: 9
  slug: apideck-getdrivesresponse
- name: GetEmployeePayrollResponse
  property_count: 7
  slug: apideck-getemployeepayrollresponse
- name: GetEmployeePayrollsResponse
  property_count: 7
  slug: apideck-getemployeepayrollsresponse
- name: GetEmployeeResponse
  property_count: 7
  slug: apideck-getemployeeresponse
- name: GetEmployeeSchedulesResponse
  property_count: 7
  slug: apideck-getemployeeschedulesresponse
- name: GetEmployeesResponse
  property_count: 9
  slug: apideck-getemployeesresponse
- name: GetExpenseCategoriesResponse
  property_count: 9
  slug: apideck-getexpensecategoriesresponse
- name: GetExpenseCategoryResponse
  property_count: 7
  slug: apideck-getexpensecategoryresponse
- name: GetExpenseReportResponse
  property_count: 7
  slug: apideck-getexpensereportresponse
- name: GetExpenseReportsResponse
  property_count: 9
  slug: apideck-getexpensereportsresponse
- name: GetExpenseResponse
  property_count: 7
  slug: apideck-getexpenseresponse
- name: GetExpensesResponse
  property_count: 9
  slug: apideck-getexpensesresponse
- name: GetFileResponse
  property_count: 7
  slug: apideck-getfileresponse
- name: GetFilesResponse
  property_count: 9
  slug: apideck-getfilesresponse
- name: GetFolderResponse
  property_count: 7
  slug: apideck-getfolderresponse
- name: GetFoldersResponse
  property_count: 9
  slug: apideck-getfoldersresponse
- name: GetHrisCompaniesResponse
  property_count: 9
  slug: apideck-gethriscompaniesresponse
- name: GetHrisCompanyResponse
  property_count: 7
  slug: apideck-gethriscompanyresponse
- name: GetHrisJobResponse
  property_count: 7
  slug: apideck-gethrisjobresponse
- name: GetHrisJobsResponse
  property_count: 7
  slug: apideck-gethrisjobsresponse
- name: GetInvoiceItemResponse
  property_count: 7
  slug: apideck-getinvoiceitemresponse
- name: GetInvoiceItemsResponse
  property_count: 9
  slug: apideck-getinvoiceitemsresponse
- name: GetInvoiceResponse
  property_count: 7
  slug: apideck-getinvoiceresponse
- name: GetInvoicesResponse
  property_count: 9
  slug: apideck-getinvoicesresponse
- name: GetJournalEntriesResponse
  property_count: 9
  slug: apideck-getjournalentriesresponse
- name: GetJournalEntryResponse
  property_count: 7
  slug: apideck-getjournalentryresponse
- name: GetLeadResponse
  property_count: 7
  slug: apideck-getleadresponse
- name: GetLeadsResponse
  property_count: 9
  slug: apideck-getleadsresponse
- name: GetLedgerAccountResponse
  property_count: 7
  slug: apideck-getledgeraccountresponse
- name: GetLedgerAccountsResponse
  property_count: 9
  slug: apideck-getledgeraccountsresponse
- name: GetNoteResponse
  property_count: 7
  slug: apideck-getnoteresponse
- name: GetNotesResponse
  property_count: 9
  slug: apideck-getnotesresponse
- name: GetOpportunitiesResponse
  property_count: 9
  slug: apideck-getopportunitiesresponse
- name: GetOpportunityResponse
  property_count: 7
  slug: apideck-getopportunityresponse
- name: GetPaymentResponse
  property_count: 7
  slug: apideck-getpaymentresponse
- name: GetPaymentsResponse
  property_count: 9
  slug: apideck-getpaymentsresponse
- name: GetPayrollResponse
  property_count: 7
  slug: apideck-getpayrollresponse
- name: GetPayrollsResponse
  property_count: 7
  slug: apideck-getpayrollsresponse
- name: GetPipelineResponse
  property_count: 7
  slug: apideck-getpipelineresponse
- name: GetPipelinesResponse
  property_count: 9
  slug: apideck-getpipelinesresponse
- name: GetProfitAndLossResponse
  property_count: 7
  slug: apideck-getprofitandlossresponse
- name: GetProjectResponse
  property_count: 6
  slug: apideck-getprojectresponse
- name: GetProjectsResponse
  property_count: 8
  slug: apideck-getprojectsresponse
- name: GetPurchaseOrderResponse
  property_count: 7
  slug: apideck-getpurchaseorderresponse
- name: GetPurchaseOrdersResponse
  property_count: 9
  slug: apideck-getpurchaseordersresponse
- name: GetQuoteResponse
  property_count: 6
  slug: apideck-getquoteresponse
- name: GetQuotesResponse
  property_count: 8
  slug: apideck-getquotesresponse
- name: GetRefundResponse
  property_count: 7
  slug: apideck-getrefundresponse
- name: GetRefundsResponse
  property_count: 9
  slug: apideck-getrefundsresponse
- name: GetSharedLinkResponse
  property_count: 7
  slug: apideck-getsharedlinkresponse
- name: GetSharedLinksResponse
  property_count: 9
  slug: apideck-getsharedlinksresponse
- name: GetSubsidiariesResponse
  property_count: 9
  slug: apideck-getsubsidiariesresponse
- name: GetSubsidiaryResponse
  property_count: 7
  slug: apideck-getsubsidiaryresponse
- name: GetSupplierResponse
  property_count: 7
  slug: apideck-getsupplierresponse
- name: GetSuppliersResponse
  property_count: 9
  slug: apideck-getsuppliersresponse
- name: GetTaxRateResponse
  property_count: 7
  slug: apideck-gettaxrateresponse
- name: GetTaxRatesResponse
  property_count: 9
  slug: apideck-gettaxratesresponse
- name: GetTimeOffRequestResponse
  property_count: 7
  slug: apideck-gettimeoffrequestresponse
- name: GetTimeOffRequestsResponse
  property_count: 9
  slug: apideck-gettimeoffrequestsresponse
- name: GetTrackingCategoriesResponse
  property_count: 9
  slug: apideck-gettrackingcategoriesresponse
- name: GetTrackingCategoryResponse
  property_count: 7
  slug: apideck-gettrackingcategoryresponse
- name: GetUploadSessionResponse
  property_count: 7
  slug: apideck-getuploadsessionresponse
- name: GetUserResponse
  property_count: 7
  slug: apideck-getuserresponse
- name: GetUsersResponse
  property_count: 9
  slug: apideck-getusersresponse
- name: HrisCompany
  property_count: 19
  slug: apideck-hris-company
- name: HrisCompany
  property_count: 19
  slug: apideck-hriscompany
- name: HrisEventType
  property_count: 0
  slug: apideck-hriseventtype
- name: HrisJob
  property_count: 10
  slug: apideck-hrisjob
- name: HrisJobs
  property_count: 2
  slug: apideck-hrisjobs
- name: HrisWebhookEvent
  property_count: 1
  slug: apideck-hriswebhookevent
- name: IBAN
  property_count: 0
  slug: apideck-iban
- name: ID
  property_count: 0
  slug: apideck-id
- name: ID
  property_count: 0
  slug: apideck-idornull
- name: Initials
  property_count: 0
  slug: apideck-initials
- name: InvoiceItem
  property_count: 34
  slug: apideck-invoice-item
- name: Invoice
  property_count: 51
  slug: apideck-invoice
- name: InvoiceItem
  property_count: 34
  slug: apideck-invoiceitem
- name: InvoiceItemAssetAccount
  property_count: 0
  slug: apideck-invoiceitemassetaccount
- name: InvoiceItemExpenseAccount
  property_count: 0
  slug: apideck-invoiceitemexpenseaccount
- name: InvoiceItemFilter
  property_count: 2
  slug: apideck-invoiceitemfilter
- name: InvoiceItemIncomeAccount
  property_count: 0
  slug: apideck-invoiceitemincomeaccount
- name: InvoiceItemsFilter
  property_count: 4
  slug: apideck-invoiceitemsfilter
- name: InvoiceItemsSort
  property_count: 2
  slug: apideck-invoiceitemssort
- name: Invoice Line Item
  property_count: 35
  slug: apideck-invoicelineitem
- name: InvoiceResponse
  property_count: 2
  slug: apideck-invoiceresponse
- name: InvoicesResponse
  property_count: 4
  slug: apideck-invoices-response
- name: InvoicesFilter
  property_count: 4
  slug: apideck-invoicesfilter
- name: InvoicesSort
  property_count: 2
  slug: apideck-invoicessort
- name: Is Reconciled
  property_count: 0
  slug: apideck-isreconciled
- name: Job role
  property_count: 0
  slug: apideck-jobrole
- name: JournalEntry
  property_count: 28
  slug: apideck-journal-entry
- name: JournalEntriesFilter
  property_count: 2
  slug: apideck-journalentriesfilter
- name: JournalEntriesSort
  property_count: 2
  slug: apideck-journalentriessort
- name: JournalEntry
  property_count: 28
  slug: apideck-journalentry
- name: JournalEntryLineItem
  property_count: 18
  slug: apideck-journalentrylineitem
- name: Language
  property_count: 0
  slug: apideck-language
- name: Last name
  property_count: 0
  slug: apideck-lastname
- name: Lead
  property_count: 30
  slug: apideck-lead
- name: LeadsFilter
  property_count: 5
  slug: apideck-leadsfilter
- name: LeadsSort
  property_count: 2
  slug: apideck-leadssort
- name: LedgerAccount
  property_count: 34
  slug: apideck-ledger-account
- name: LedgerAccount
  property_count: 34
  slug: apideck-ledgeraccount
- name: LedgerAccounts
  property_count: 0
  slug: apideck-ledgeraccounts
- name: LedgerAccountsFilter
  property_count: 3
  slug: apideck-ledgeraccountsfilter
- name: LedgerAccountsSort
  property_count: 2
  slug: apideck-ledgeraccountssort
- name: Type
  property_count: 0
  slug: apideck-lineitemtype
- name: Line number
  property_count: 0
  slug: apideck-linenumber
- name: LinkedAttachment
  property_count: 6
  slug: apideck-linkedattachment
- name: LinkedBankAccount
  property_count: 4
  slug: apideck-linkedbankaccount
- name: LinkedCustomer
  property_count: 6
  slug: apideck-linkedcustomer
- name: LinkedDepartment
  property_count: 4
  slug: apideck-linkeddepartment
- name: LinkedEmployee
  property_count: 3
  slug: apideck-linkedemployee
- name: LinkedExpenseCategory
  property_count: 4
  slug: apideck-linkedexpensecategory
- name: LinkedFinancialAccount
  property_count: 7
  slug: apideck-linkedfinancialaccount
- name: LinkedFolder
  property_count: 2
  slug: apideck-linkedfolder
- name: LinkedInvoiceItem
  property_count: 3
  slug: apideck-linkedinvoiceitem
- name: LinkedLedgerAccount
  property_count: 6
  slug: apideck-linkedledgeraccount
- name: LinkedLocation
  property_count: 4
  slug: apideck-linkedlocation
- name: LinkedParentCustomer
  property_count: 2
  slug: apideck-linkedparentcustomer
- name: LinkedPurchaseOrder
  property_count: 3
  slug: apideck-linkedpurchaseorder
- name: LinkedSubsidiary
  property_count: 3
  slug: apideck-linkedsubsidiary
- name: LinkedSupplier
  property_count: 5
  slug: apideck-linkedsupplier
- name: LinkedTaxDetail
  property_count: 4
  slug: apideck-linkedtaxdetail
- name: LinkedTaxRate
  property_count: 4
  slug: apideck-linkedtaxrate
- name: LinkedTaxStatusDetail
  property_count: 2
  slug: apideck-linkedtaxstatusdetail
- name: Linked tracking categories
  property_count: 0
  slug: apideck-linkedtrackingcategories
- name: LinkedTrackingCategory
  property_count: 5
  slug: apideck-linkedtrackingcategory
- name: LinkedWorktag
  property_count: 2
  slug: apideck-linkedworktag
- name: Links
  property_count: 3
  slug: apideck-links
- name: Location ID
  property_count: 0
  slug: apideck-locationid
- name: Meta
  property_count: 2
  slug: apideck-meta
- name: Middle name
  property_count: 0
  slug: apideck-middlename
- name: Name
  property_count: 0
  slug: apideck-name
- name: Nationality
  property_count: 0
  slug: apideck-nationality
- name: Note
  property_count: 16
  slug: apideck-note
- name: NotFoundResponse
  property_count: 6
  slug: apideck-notfoundresponse
- name: NotImplementedResponse
  property_count: 6
  slug: apideck-notimplementedresponse
- name: OpportunitiesFilter
  property_count: 7
  slug: apideck-opportunitiesfilter
- name: OpportunitiesSort
  property_count: 2
  slug: apideck-opportunitiessort
- name: Opportunity
  property_count: 42
  slug: apideck-opportunity
- name: Order
  property_count: 7
  slug: apideck-order
- name: OrdersResponse
  property_count: 4
  slug: apideck-orders-response
- name: Outstanding Balance by Currency
  property_count: 3
  slug: apideck-outstandingbalancebycurrency
- name: Outstanding Balance
  property_count: 3
  slug: apideck-outstandingbalancebycustomer
- name: Outstanding Balance
  property_count: 3
  slug: apideck-outstandingbalancebysupplier
- name: Owner
  property_count: 3
  slug: apideck-owner
- name: ParentFolderId
  property_count: 0
  slug: apideck-parentfolderid
- name: PassThroughBody
  property_count: 0
  slug: apideck-passthroughbody
- name: PassThroughQuery
  property_count: 1
  slug: apideck-passthroughquery
- name: Payment
  property_count: 32
  slug: apideck-payment
- name: Payment Frequency
  property_count: 0
  slug: apideck-paymentfrequency
- name: Payment method
  property_count: 0
  slug: apideck-paymentmethod
- name: Payment method reference
  property_count: 0
  slug: apideck-paymentmethodreference
- name: PaymentRequiredResponse
  property_count: 6
  slug: apideck-paymentrequiredresponse
- name: PaymentsFilter
  property_count: 5
  slug: apideck-paymentsfilter
- name: PaymentsSort
  property_count: 2
  slug: apideck-paymentssort
- name: Payment status
  property_count: 0
  slug: apideck-paymentstatus
- name: Payment Type
  property_count: 0
  slug: apideck-paymenttype
- name: Payment Unit
  property_count: 0
  slug: apideck-paymentunit
- name: Payroll
  property_count: 10
  slug: apideck-payroll
- name: PayrollsFilter
  property_count: 2
  slug: apideck-payrollsfilter
- name: PayrollTotals
  property_count: 9
  slug: apideck-payrolltotals
- name: Period Count
  property_count: 0
  slug: apideck-periodcount
- name: Period Length
  property_count: 0
  slug: apideck-periodlength
- name: Person
  property_count: 9
  slug: apideck-person
- name: PhoneNumber
  property_count: 6
  slug: apideck-phonenumber
- name: Photo URL
  property_count: 0
  slug: apideck-photourl
- name: Pipeline
  property_count: 11
  slug: apideck-pipeline
- name: PolicyType
  property_count: 0
  slug: apideck-policytype
- name: ProfitAndLoss
  property_count: 16
  slug: apideck-profitandloss
- name: ProfitAndLossFilter
  property_count: 5
  slug: apideck-profitandlossfilter
- name: ProfitAndLossIndicator
  property_count: 1
  slug: apideck-profitandlossindicator
- name: ProfitAndLossRecord
  property_count: 6
  slug: apideck-profitandlossrecord
- name: ProfitAndLossRecords
  property_count: 0
  slug: apideck-profitandlossrecords
- name: ProfitAndLossSection
  property_count: 6
  slug: apideck-profitandlosssection
- name: Profit and Loss Type
  property_count: 0
  slug: apideck-profitandlosstype
- name: Project
  property_count: 44
  slug: apideck-project
- name: ProjectsFilter
  property_count: 4
  slug: apideck-projectsfilter
- name: ProjectsSort
  property_count: 2
  slug: apideck-projectssort
- name: Pronouns
  property_count: 0
  slug: apideck-pronouns
- name: PurchaseOrder
  property_count: 49
  slug: apideck-purchase-order
- name: PurchaseOrder
  property_count: 49
  slug: apideck-purchaseorder
- name: PurchaseOrdersFilter
  property_count: 2
  slug: apideck-purchaseordersfilter
- name: PurchaseOrdersSort
  property_count: 2
  slug: apideck-purchaseorderssort
- name: Quantity
  property_count: 0
  slug: apideck-quantity
- name: Quote
  property_count: 38
  slug: apideck-quote
- name: Quote Line Item
  property_count: 27
  slug: apideck-quotelineitem
- name: raw
  property_count: 0
  slug: apideck-raw
- name: Rebilling
  property_count: 4
  slug: apideck-rebilling
- name: Record URL
  property_count: 0
  slug: apideck-recordurl
- name: Reference
  property_count: 0
  slug: apideck-reference
- name: Refund
  property_count: 38
  slug: apideck-refund
- name: RefundsFilter
  property_count: 2
  slug: apideck-refundsfilter
- name: RefundsSort
  property_count: 2
  slug: apideck-refundssort
- name: Refund status
  property_count: 0
  slug: apideck-refundstatus
- name: Refund Type
  property_count: 0
  slug: apideck-refundtype
- name: Report As Of Date
  property_count: 0
  slug: apideck-reportasofdate
- name: Report Generated At
  property_count: 0
  slug: apideck-reportgeneratedat
- name: Routing Number
  property_count: 0
  slug: apideck-routingnumber
- name: Row version
  property_count: 0
  slug: apideck-rowversion
- name: Sales Tax Number
  property_count: 0
  slug: apideck-salestaxnumber
- name: Salutation
  property_count: 0
  slug: apideck-salutation
- name: Schedule
  property_count: 4
  slug: apideck-schedule
- name: SharedLink
  property_count: 11
  slug: apideck-shared-link
- name: SharedLink
  property_count: 11
  slug: apideck-sharedlink
- name: SharedLinkTarget
  property_count: 3
  slug: apideck-sharedlinktarget
- name: SocialLink
  property_count: 3
  slug: apideck-sociallink
- name: Social Security Number
  property_count: 0
  slug: apideck-socialsecuritynumber
- name: SortDirection
  property_count: 0
  slug: apideck-sortdirection
- name: Subsidiary
  property_count: 15
  slug: apideck-subsidiary
- name: Subsidiary ID
  property_count: 0
  slug: apideck-subsidiaryid
- name: SubsidiaryReference
  property_count: 2
  slug: apideck-subsidiaryreference
- name: Subtotal amount
  property_count: 0
  slug: apideck-subtotal
- name: Suffix
  property_count: 0
  slug: apideck-suffix
- name: Supplier
  property_count: 43
  slug: apideck-supplier
- name: SuppliersFilter
  property_count: 6
  slug: apideck-suppliersfilter
- name: SuppliersSort
  property_count: 2
  slug: apideck-supplierssort
- name: Tags
  property_count: 0
  slug: apideck-tags
- name: TaxRate
  property_count: 24
  slug: apideck-tax-rate
- name: Tax
  property_count: 3
  slug: apideck-tax
- name: Taxable
  property_count: 0
  slug: apideck-taxable
- name: Tax amount
  property_count: 0
  slug: apideck-taxamount
- name: Tax Code
  property_count: 0
  slug: apideck-taxcode
- name: Tax inclusive
  property_count: 0
  slug: apideck-taxinclusive
- name: Tax number
  property_count: 0
  slug: apideck-taxnumber
- name: TaxRate
  property_count: 24
  slug: apideck-taxrate
- name: TaxRatesFilter
  property_count: 5
  slug: apideck-taxratesfilter
- name: Team
  property_count: 2
  slug: apideck-team
- name: Payment Terms ID
  property_count: 0
  slug: apideck-termsid
- name: Ticket
  property_count: 6
  slug: apideck-ticket
- name: TicketsResponse
  property_count: 4
  slug: apideck-tickets-response
- name: TimeOffRequest
  property_count: 21
  slug: apideck-time-off-request
- name: TimeOffRequest
  property_count: 21
  slug: apideck-timeoffrequest
- name: TimeOffRequestsFilter
  property_count: 6
  slug: apideck-timeoffrequestsfilter
- name: Timezone
  property_count: 0
  slug: apideck-timezone
- name: Job title
  property_count: 0
  slug: apideck-title
- name: TooManyRequestsResponse
  property_count: 6
  slug: apideck-toomanyrequestsresponse
- name: Total Amount
  property_count: 0
  slug: apideck-totalamount
- name: Total Amount
  property_count: 0
  slug: apideck-totalplamount
- name: Total tax amount
  property_count: 0
  slug: apideck-totaltax
- name: TrackingCategory
  property_count: 14
  slug: apideck-tracking-category
- name: TrackingCategory
  property_count: 14
  slug: apideck-trackingcategory
- name: Transaction Date
  property_count: 0
  slug: apideck-transactiondate
- name: Transaction note
  property_count: 0
  slug: apideck-transactionnote
- name: Transaction number
  property_count: 0
  slug: apideck-transactionnumber
- name: Transaction Reference
  property_count: 0
  slug: apideck-transactionreference
- name: UnauthorizedResponse
  property_count: 6
  slug: apideck-unauthorizedresponse
- name: UnexpectedErrorResponse
  property_count: 6
  slug: apideck-unexpectederrorresponse
- name: UnifiedFile
  property_count: 20
  slug: apideck-unifiedfile
- name: UnifiedId
  property_count: 1
  slug: apideck-unifiedid
- name: Unit of measure
  property_count: 0
  slug: apideck-unitofmeasure
- name: Unit price
  property_count: 0
  slug: apideck-unitprice
- name: UnprocessableResponse
  property_count: 6
  slug: apideck-unprocessableresponse
- name: UpdateFileRequest
  property_count: 4
  slug: apideck-update-file-request
- name: UpdateFolderRequest
  property_count: 5
  slug: apideck-update-folder-request
- name: UpdateAccountingDepartmentResponse
  property_count: 7
  slug: apideck-updateaccountingdepartmentresponse
- name: UpdateAccountingEmployeeResponse
  property_count: 7
  slug: apideck-updateaccountingemployeeresponse
- name: UpdateAccountingLocationResponse
  property_count: 7
  slug: apideck-updateaccountinglocationresponse
- name: UpdateActivityResponse
  property_count: 7
  slug: apideck-updateactivityresponse
- name: UpdateBankAccountResponse
  property_count: 6
  slug: apideck-updatebankaccountresponse
- name: UpdateBankFeedAccountResponse
  property_count: 7
  slug: apideck-updatebankfeedaccountresponse
- name: UpdateBankFeedStatementResponse
  property_count: 7
  slug: apideck-updatebankfeedstatementresponse
- name: UpdateBillPaymentResponse
  property_count: 7
  slug: apideck-updatebillpaymentresponse
- name: UpdateBillResponse
  property_count: 7
  slug: apideck-updatebillresponse
- name: UpdateCompanyResponse
  property_count: 7
  slug: apideck-updatecompanyresponse
- name: UpdateContactResponse
  property_count: 7
  slug: apideck-updatecontactresponse
- name: UpdateCreditNoteResponse
  property_count: 7
  slug: apideck-updatecreditnoteresponse
- name: UpdateCustomerResponse
  property_count: 7
  slug: apideck-updatecustomerresponse
- name: UpdateCustomObjectResponse
  property_count: 7
  slug: apideck-updatecustomobjectresponse
- name: UpdateCustomObjectSchemaResponse
  property_count: 7
  slug: apideck-updatecustomobjectschemaresponse
- name: Updated at (timestamp)
  property_count: 0
  slug: apideck-updatedat
- name: Updated by
  property_count: 0
  slug: apideck-updatedby
- name: UpdateDepartmentResponse
  property_count: 7
  slug: apideck-updatedepartmentresponse
- name: UpdateDriveGroupResponse
  property_count: 7
  slug: apideck-updatedrivegroupresponse
- name: UpdateDriveResponse
  property_count: 7
  slug: apideck-updatedriveresponse
- name: UpdateEmployeeResponse
  property_count: 7
  slug: apideck-updateemployeeresponse
- name: UpdateExpenseCategoryResponse
  property_count: 7
  slug: apideck-updateexpensecategoryresponse
- name: UpdateExpenseReportResponse
  property_count: 7
  slug: apideck-updateexpensereportresponse
- name: UpdateExpenseResponse
  property_count: 7
  slug: apideck-updateexpenseresponse
- name: UpdateFileRequest
  property_count: 4
  slug: apideck-updatefilerequest
- name: UpdateFileResponse
  property_count: 7
  slug: apideck-updatefileresponse
- name: UpdateFolderRequest
  property_count: 5
  slug: apideck-updatefolderrequest
- name: UpdateFolderResponse
  property_count: 7
  slug: apideck-updatefolderresponse
- name: UpdateHrisCompanyResponse
  property_count: 7
  slug: apideck-updatehriscompanyresponse
- name: UpdateInvoiceItemsResponse
  property_count: 7
  slug: apideck-updateinvoiceitemsresponse
- name: UpdateInvoiceResponse
  property_count: 7
  slug: apideck-updateinvoiceresponse
- name: UpdateJournalEntryResponse
  property_count: 7
  slug: apideck-updatejournalentryresponse
- name: UpdateLeadResponse
  property_count: 7
  slug: apideck-updateleadresponse
- name: UpdateLedgerAccountResponse
  property_count: 7
  slug: apideck-updateledgeraccountresponse
- name: UpdateNoteResponse
  property_count: 7
  slug: apideck-updatenoteresponse
- name: UpdateOpportunityResponse
  property_count: 7
  slug: apideck-updateopportunityresponse
- name: UpdatePaymentResponse
  property_count: 7
  slug: apideck-updatepaymentresponse
- name: UpdatePipelineResponse
  property_count: 7
  slug: apideck-updatepipelineresponse
- name: UpdateProjectResponse
  property_count: 6
  slug: apideck-updateprojectresponse
- name: UpdatePurchaseOrderResponse
  property_count: 7
  slug: apideck-updatepurchaseorderresponse
- name: UpdateQuoteResponse
  property_count: 6
  slug: apideck-updatequoteresponse
- name: UpdateRefundResponse
  property_count: 7
  slug: apideck-updaterefundresponse
- name: UpdateSharedLinkResponse
  property_count: 7
  slug: apideck-updatesharedlinkresponse
- name: UpdateSubsidiaryResponse
  property_count: 7
  slug: apideck-updatesubsidiaryresponse
- name: UpdateSupplierResponse
  property_count: 7
  slug: apideck-updatesupplierresponse
- name: UpdateTaxRateResponse
  property_count: 7
  slug: apideck-updatetaxrateresponse
- name: UpdateTimeOffRequestResponse
  property_count: 7
  slug: apideck-updatetimeoffrequestresponse
- name: UpdateTrackingCategoryResponse
  property_count: 7
  slug: apideck-updatetrackingcategoryresponse
- name: UpdateUploadSessionResponse
  property_count: 7
  slug: apideck-updateuploadsessionresponse
- name: UpdateUserResponse
  property_count: 7
  slug: apideck-updateuserresponse
- name: UploadSession
  property_count: 6
  slug: apideck-uploadsession
- name: User
  property_count: 22
  slug: apideck-user
- name: WebhookEvent
  property_count: 10
  slug: apideck-webhookevent
- name: Website
  property_count: 3
  slug: apideck-website
- name: ID
  property_count: 0
  slug: apideck-writableid
json_structures:
- name: Apideck Structure
  property_count: 0
  slug: apideck-structure
jsonld:
- class_count: 120
  name: Apideck Context
  property_count: 273
  slug: apideck-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.apideck.com over HTTP.
  name: Apideck MCP Server
  slug: apideck
modified: '2026-05-19'
name: Apideck
nav: Providers
network: true
overview: 'Apideck publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including Activities API, Aged Creditors API, Aged Debtors API, and 59 more. Tagged areas include Integration, Unified API, A2A, Accounting, and ERP.


  The Apideck catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Apideck''s developer surface includes CLI, pricing, authentication, documentation, getting-started guide, signup flow, support, and 68 more developer resources.'
plans:
- name: Apideck Plans Pricing
  plan_count: 3
  slug: apideck-plans-pricing
- name: Apideck Price Estimates
  plan_count: 0
  slug: apideck-price-estimates
random_paper: 1
rate_limits:
- limit_count: 2
  name: Apideck Rate Limits
  slug: apideck-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Apideck — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: apideck-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Apideck API Rules
  rule_count: 71
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 12
  slug: apideck-rules
score:
  band: exemplar
  composite: 77.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 75.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.42
  coverage:
    artifact_dirs: 47
    catalog_earned: 82.4
    catalog_earned_first_party: 12.0
    catalog_gap: 32.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 81.0
    developer_ergonomics: 77.3
    discoverability: 96.7
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 77.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 42.6
      total: 61
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apideck/apideck-2026-06-20T172302.png
security:
- kind: authentication
  name: Apideck Authentication
  slug: apideck-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Apideck Domain Security
  slug: apideck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apideck Vulnerability Disclosure
  slug: apideck-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Apideck Trust Center
  slug: apideck-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: apideck-invoices-create-and-retrieve
  slug: apideck-invoices-create-and-retrieve
  url: https://artifacts.apis.io/apideck/skills/apideck-invoices-create-and-retrieve.md
- name: apideck-manage-payments
  slug: apideck-manage-payments
  url: https://artifacts.apis.io/apideck/skills/apideck-manage-payments.md
- name: apideck-purchase-order-create-and-retrieve
  slug: apideck-purchase-order-create-and-retrieve
  url: https://artifacts.apis.io/apideck/skills/apideck-purchase-order-create-and-retrieve.md
slug: apideck
tags:
- Integration
- Unified API
- A2A
- Accounting
- ERP
- Software-as-a-Service
- Fintech
website: https://www.apideck.com/
---
