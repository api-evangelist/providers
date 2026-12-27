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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 679
  human_in_the_loop: 9
  name: Nordlet Agentic Access
  operation_count: 696
  slug: nordlet-agentic-access
  summary_line: 696 operations · 679 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The account API from Nordlet — 38 operation(s) for account.
  name: Nordlet Account API
  phrasing_intents:
  - id: accountLoginLinkRequest
    intent: Send a sign-in link by email
    question: How do I send a magic sign-in link to a user's email?
  - id: accountLoginLinkConsume
    intent: Sign in with a sign-in link
    question: How do I exchange a sign-in link token for a session?
  - id: accountLogout
    intent: End the current session
    question: How do I log the current user out of Nordlet?
  - id: accountMe
    intent: Get the signed-in user and their company
    question: Which company am I signed in to, and what role do I have in it?
  - id: accountMembersList
    intent: List the members of my company
    question: Who are the members of the company I'm signed in to?
  - id: accountMembersSetRole
    intent: Change a member's role
    question: How do I promote a teammate to admin?
  - id: accountMembersTransferOwnership
    intent: Transfer company ownership
    question: How do I hand over ownership of my company to someone else?
  - id: accountMembersRemove
    intent: Remove a member from my company
    question: How do I remove a teammate from my company?
  phrasing_ops: 38
  slug: nordlet-account-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The agreements API from Nordlet — 14 operation(s) for agreements.
  name: Nordlet Agreements API
  phrasing_intents:
  - id: agreementsSettingsGet
    intent: Check automatic agreement billing
    question: Is automatic billing turned on for agreements?
  - id: agreementsSettingsUpdate
    intent: Switch automatic agreement billing on or off
    question: How do I turn on automatic billing for agreements?
  - id: agreementsTypesCreate
    intent: Create an agreement type
    question: How do I add a new type of agreement?
  - id: agreementsTypesList
    intent: List agreement types
    question: What agreement types exist in my company?
  - id: agreementsAgreementsCreate
    intent: Create an agreement
    question: How do I create an agreement for a partner, employee or bank account?
  - id: agreementsAgreementsGet
    intent: Get an agreement
    question: What are the details and items of one agreement?
  - id: agreementsAgreementsUpdate
    intent: Update an agreement
    question: How do I change the end date or status of an agreement?
  - id: agreementsAgreementsDelete
    intent: Delete an agreement
    question: How do I mark an agreement as deleted?
  phrasing_ops: 14
  slug: nordlet-agreements-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The assets API from Nordlet — 13 operation(s) for assets.
  name: Nordlet Assets API
  phrasing_intents:
  - id: assetsSettingsGet
    intent: Get fixed asset depreciation settings
    question: Is automatic depreciation turned on for fixed assets?
  - id: assetsSettingsUpdate
    intent: Turn automatic depreciation on or off
    question: Can I switch automatic depreciation on or off?
  - id: assetsGroupsCreate
    intent: Create a fixed asset group
    question: How do I group fixed assets with their own depreciation accounts?
  - id: assetsGroupsList
    intent: List fixed asset groups
    question: Which asset groups exist and what are their useful lives?
  - id: assetsAssetsCreate
    intent: Register a fixed asset
    question: How do I register a new fixed asset in an asset group?
  - id: assetsAssetsUpdate
    intent: Edit a fixed asset before depreciation
    question: Can I change an asset's useful life before any depreciation is posted?
  - id: assetsAssetsInputVat
    intent: Record input VAT facts for a capital good
    question: How do I record input VAT on a capital good for the annual VAT return?
  - id: assetsAssetsGet
    intent: Get a fixed asset's totals and disposal
    question: What is the net book value and accumulated depreciation of an asset?
  phrasing_ops: 13
  slug: nordlet-assets-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The audit API from Nordlet — 1 operation(s) for audit.
  name: Nordlet Audit API
  phrasing_intents:
  - id: auditList
    intent: List the company audit log
    question: Who changed what in our company's accounting data?
  phrasing_ops: 1
  slug: nordlet-audit-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The bank API from Nordlet — 50 operation(s) for bank.
  name: Nordlet Bank API
  phrasing_intents:
  - id: bankAccountsCreate
    intent: Create a bank or broker account
    question: How do I add a new bank account to my company?
  - id: bankAccountsList
    intent: List bank accounts
    question: Which bank accounts does my company hold?
  - id: bankAccountsUpdate
    intent: Update a bank account
    question: How do I change the IBAN on a bank account?
  - id: bankTransactionsImport
    intent: Import bank statement lines
    question: How do I import bank statement lines into an account?
  - id: bankStatementsImport
    intent: Import a bank statement file
    question: How do I import a camt.053 or MT940 bank statement?
  - id: bankTransactionsList
    intent: List bank transactions
    question: What transactions have been posted to my bank accounts?
  - id: bankTransactionsMatch
    intent: Match a bank transaction to a document
    question: How do I match a bank deposit to an invoice?
  - id: bankTransactionsMatchMany
    intent: Split a bank payment across several invoices
    question: How do I split one bank payment across several invoices?
  phrasing_ops: 50
  slug: nordlet-bank-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The billing API from Nordlet — 13 operation(s) for billing.
  name: Nordlet Billing API
  phrasing_intents:
  - id: billingAccountGet
    intent: Get my billing account details
    question: What plan am I on and what is my balance?
  - id: billingAccountSetPlan
    intent: Change my billing plan
    question: How do I upgrade my billing plan?
  - id: billingAccountSetAccountType
    intent: Switch billing account type
    question: Can I switch from flat-rate billing to per-request billing?
  - id: billingAccountSetAutoTopUp
    intent: Turn on automatic top-ups
    question: How do I set automatic top-ups to a fixed amount?
  - id: billingAccountSetOverdraftCap
    intent: Set the overdraft cap
    question: How far below zero can my balance go before the account is suspended?
  - id: billingTopupCreate
    intent: Open a credit top-up checkout
    question: How do I buy more credits for my account?
  - id: billingTopupConfirm
    intent: Confirm a paid top-up checkout
    question: How do I credit the account immediately after a top-up checkout?
  - id: billingFlatRateCreate
    intent: Open a flat-rate subscription checkout
    question: How do I sign up for a flat-rate subscription?
  phrasing_ops: 13
  slug: nordlet-billing-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The calendar API from Nordlet — 7 operation(s) for calendar.
  name: Nordlet Calendar API
  phrasing_intents:
  - id: calendarList
    intent: List filing deadlines and company events
    question: What tax and VAT deadlines does Nordlet calculate for my company?
  - id: calendarGet
    intent: Get one calendar row
    question: What are the details of a specific filing deadline or company event?
  - id: calendarSubmit
    intent: File a deadline with the administration
    question: How do I submit a VAT return to the tax authority through Nordlet?
  - id: calendarDownload
    intent: Download a deadline's file for self-filing
    question: Can I download the file of a deadline so I can send it myself?
  - id: calendarCreate
    intent: Add a company event
    question: How do I add a custom deadline or event to the company calendar?
  - id: calendarUpdate
    intent: Update a company event or deadline notes
    question: Can I change the due date of a company event?
  - id: calendarDelete
    intent: Delete a company event or clear a deadline's notes
    question: How do I remove a company event from the calendar?
  phrasing_ops: 7
  slug: nordlet-calendar-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The capture API from Nordlet — 10 operation(s) for capture.
  name: Nordlet Capture API
  phrasing_intents:
  - id: captureSettingsGet
    intent: Get document capture settings
    question: Is document intake by e-mail enabled for my company?
  - id: captureSettingsUpdate
    intent: Turn e-mail intake on or off
    question: How do I switch off document intake by e-mail?
  - id: captureSettingsRegenerateIntake
    intent: Rotate the intake e-mail token
    question: How do I make the old intake e-mail address stop working?
  - id: captureInboundEmail
    intent: Receive a supplier e-mail with attachments
    question: How do I send a supplier invoice by e-mail to the intake address?
  - id: captureDocumentsUpload
    intent: Read a supplier document and return a draft invoice
    question: How do I turn a scanned supplier bill into a draft purchase invoice?
  - id: captureDocumentsExtract
    intent: Re-read a stored capture
    question: How do I re-read a capture that was already processed?
  - id: captureDocumentsGet
    intent: Get one capture with its draft
    question: What supplier, dates and totals did a capture extract?
  - id: captureDocumentsList
    intent: List captures without raw text
    question: Which captures have been processed but not yet linked to an invoice?
  phrasing_ops: 10
  slug: nordlet-capture-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The cash API from Nordlet — 8 operation(s) for cash.
  name: Nordlet Cash API
  phrasing_intents:
  - id: cashOrdersCreate
    intent: Create a cash receipt or disbursement
    question: How do I record a cash payment from a customer?
  - id: cashOrdersGet
    intent: Get a cash order
    question: What are the details of one cash receipt or disbursement?
  - id: cashOrdersList
    intent: List cash orders
    question: Which cash receipts and disbursements have I posted?
  - id: cashBalance
    intent: Get a cash account balance
    question: What is the balance of my cash account?
  - id: cashExpenseReportsCreate
    intent: Settle an employee's cash advance
    question: How do I record an employee's travel expenses against their cash advance?
  - id: cashExpenseReportsGet
    intent: Get an expense report
    question: What did an employee report on one expense report?
  - id: cashExpenseReportsList
    intent: List expense reports
    question: Which employee expense reports have I submitted?
  - id: cashAdvanceHoldersBalances
    intent: See employees' cash advance balances
    question: How much cash has each employee been advanced?
  phrasing_ops: 8
  slug: nordlet-cash-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The catalog API from Nordlet — 28 operation(s) for catalog.
  name: Nordlet Catalog API
  phrasing_intents:
  - id: catalogItemsCreate
    intent: Create a product or service catalog item
    question: How do I add a new product to the catalog?
  - id: catalogItemsGet
    intent: Get a catalog item
    question: What are the details of one catalog item?
  - id: catalogItemsUpdate
    intent: Update a catalog item
    question: How do I change the price of an existing catalog item?
  - id: catalogItemsDelete
    intent: Soft-delete a catalog item
    question: How do I remove a product from the catalog?
  - id: catalogItemsList
    intent: List active catalog items
    question: Which products are currently in the catalog?
  - id: catalogItemsFilesList
    intent: List files attached to a catalog item
    question: What documents are attached to a catalog item?
  - id: catalogItemsKindsCreate
    intent: Create an item kind
    question: How do I define a new kind of catalog item?
  - id: catalogItemsKindsUpdate
    intent: Update an item kind
    question: How do I rename an existing item kind?
  phrasing_ops: 28
  slug: nordlet-catalog-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The consolidation API from Nordlet — 13 operation(s) for consolidation.
  name: Nordlet Consolidation API
  phrasing_intents:
  - id: consolidationGroupsCreate
    intent: Create a consolidation group
    question: How do I set up a group of companies for financial consolidation?
  - id: consolidationGroupsList
    intent: List consolidation groups
    question: Which consolidation groups does my company own?
  - id: consolidationGroupsGet
    intent: Get a consolidation group
    question: What ownership percentages and consolidation methods do the members of one group use?
  - id: consolidationGroupsUpdate
    intent: Rename or change a group's currency
    question: Can I rename a consolidation group?
  - id: consolidationGroupsDelete
    intent: Delete a consolidation group
    question: How do I delete a consolidation group I no longer need?
  - id: consolidationMembersAdd
    intent: Add or change a member of a group
    question: How do I add a company to a consolidation group?
  - id: consolidationMembersRemove
    intent: Remove a company from a group
    question: How do I take a company out of a consolidation group?
  - id: consolidationIntercompanyCandidates
    intent: Find intercompany partner matches
    question: Which partner records in my group's companies look like other member companies?
  phrasing_ops: 13
  slug: nordlet-consolidation-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The declarations API from Nordlet — 99 operation(s) for declarations.
  name: Nordlet Declarations API
  phrasing_intents:
  - id: declarationsLtIntrastatCompute
    intent: Build a Lithuanian Intrastat report for a flow
    question: How do I build the Lithuanian Intrastat dispatches and arrivals report for a flow?
  - id: declarationsLtIvazGenerate
    intent: Build i.VAZ transport documents for waybills
    question: How do I generate the i.VAZ transport document for my waybills?
  - id: declarationsLtIntrastatObligation
    intent: Check Intrastat reporting obligation for a year
    question: Am I required to file Intrastat for the previous year?
  - id: declarationsLtIsafGenerate
    intent: Build the Lithuanian i.SAF register XML
    question: How do I generate the Lithuanian i.SAF register file for a month?
  - id: declarationsLtFr0600Compute
    intent: Compute fields of the Lithuanian VAT return FR0600
    question: How do I compute the VAT return FR0600 for a period?
  - id: declarationsLtGpm313Compute
    intent: Compute fields 5 to 7 of the monthly GPM313
    question: How do I compute the monthly GPM313 withholding tax figures?
  - id: declarationsLtSamCompute
    intent: Compute monthly SAM figures from payroll
    question: How do I compute the monthly SAM figures from my payroll run?
  - id: declarationsLtSdGenerate
    intent: List 1-SD or 2-SD employment contract rows
    question: How do I list employment contracts that started in a date range?
  phrasing_ops: 99
  slug: nordlet-declarations-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The ecommerce API from Nordlet — 8 operation(s) for ecommerce.
  name: Nordlet Ecommerce API
  phrasing_intents:
  - id: ecommerceOrdersCreate
    intent: Create an ecommerce sales order
    question: How do I create a sales order from my online store?
  - id: ecommerceOrdersGet
    intent: Get an ecommerce sales order
    question: What lines are on a particular ecommerce order?
  - id: ecommerceOrdersList
    intent: List ecommerce sales orders
    question: Which ecommerce orders have I created?
  - id: ecommerceOrdersReserve
    intent: Reserve stock for an ecommerce order
    question: Can I reserve stock for an order before fulfilling it?
  - id: ecommerceOrdersFulfill
    intent: Fulfill an ecommerce order
    question: How do I fulfil an order and post cost of goods sold?
  - id: ecommerceOrdersCancel
    intent: Cancel an unfilled ecommerce order
    question: Can I cancel an order that hasn't been fulfilled yet?
  - id: ecommerceProductsList
    intent: List items in the shop catalogue
    question: What items are in my shop catalogue with their stock?
  - id: ecommerceStockList
    intent: List stock position per item and warehouse
    question: How much stock do I have on hand and reserved in each warehouse?
  phrasing_ops: 8
  slug: nordlet-ecommerce-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The files API from Nordlet — 4 operation(s) for files.
  name: Nordlet Files API
  phrasing_intents:
  - id: filesUpload
    intent: Store a scanned invoice or document
    question: How do I upload a PDF of an invoice so it can be attached to a payment?
  - id: filesGet
    intent: Download a stored document
    question: How do I fetch the stored content of a scanned receipt I uploaded earlier?
  - id: filesList
    intent: List the company's stored files
    question: Can I list the files stored in the accounting system?
  - id: filesDelete
    intent: Delete a stored document
    question: How do I remove a scanned receipt I uploaded by mistake?
  phrasing_ops: 4
  slug: nordlet-files-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The fleet API from Nordlet — 8 operation(s) for fleet.
  name: Nordlet Fleet API
  phrasing_intents:
  - id: fleetVehiclesCreate
    intent: Register a company car
    question: How do I register a company vehicle with its plate number?
  - id: fleetVehiclesUpdate
    intent: Update a company car or change its status
    question: How do I change the status of a company car to sold or scrapped?
  - id: fleetVehiclesGet
    intent: Get a company car and its current assignment
    question: Which employee is driving a particular company car today?
  - id: fleetVehiclesList
    intent: List company cars
    question: Which company cars are still active?
  - id: fleetAssignmentsCreate
    intent: Assign a company car to an employee
    question: How do I assign a company car to an employee for private use?
  - id: fleetAssignmentsEnd
    intent: End an open car assignment
    question: How do I end a company car assignment early?
  - id: fleetAssignmentsList
    intent: List company car assignments
    question: Which employees have been assigned company cars?
  - id: fleetNaturaPreview
    intent: Preview the car benefit in kind
    question: What is the car benefit in kind for a Lithuanian company in a given month?
  phrasing_ops: 8
  slug: nordlet-fleet-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The hr API from Nordlet — 35 operation(s) for hr.
  name: Nordlet Hr API
  phrasing_intents:
  - id: hrPositionsCreate
    intent: Create a job position
    question: How do I add a new job title to the company's positions?
  - id: hrPositionsUpdate
    intent: Update a job position
    question: How do I rename an existing position?
  - id: hrPositionsList
    intent: List job positions
    question: Which job positions exist in the company?
  - id: hrEmployeesCreate
    intent: Add an employee
    question: How do I add a new employee to the payroll?
  - id: hrEmployeesUpdate
    intent: Update an employee
    question: How do I change an employee's phone number or address?
  - id: hrEmployeesGet
    intent: Get an employee
    question: What details are stored for one employee?
  - id: hrEmployeesFields
    intent: See the extra employee fields a country needs
    question: What additional personal details does the payroll ask for, like sex or place of birth?
  - id: hrEmployeesList
    intent: List employees
    question: Which employees are on the payroll?
  phrasing_ops: 35
  slug: nordlet-hr-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The inventory API from Nordlet — 22 operation(s) for inventory.
  name: Nordlet Inventory API
  phrasing_intents:
  - id: inventorySettingsGet
    intent: Get the negative stock policy
    question: Is negative stock allowed for my items?
  - id: inventorySettingsUpdate
    intent: Set the negative stock policy
    question: Can I allow negative stock so I can keep selling an item after it runs out?
  - id: inventoryWarehousesCreate
    intent: Create a warehouse
    question: How do I add a new warehouse for stock?
  - id: inventoryWarehousesList
    intent: List warehouses
    question: Which warehouses do we have?
  - id: inventoryWarehousesUpdate
    intent: Rename or re-code a warehouse
    question: Can I rename a warehouse?
  - id: inventoryStockReceive
    intent: Record a manual receipt into a warehouse
    question: How do I record a manual receipt of stock into a warehouse?
  - id: inventoryStockWriteOff
    intent: Consume stock from a warehouse
    question: How do I consume stock from a warehouse?
  - id: inventoryStockTransfer
    intent: Move stock between warehouses
    question: How do I move stock from one warehouse to another?
  phrasing_ops: 22
  slug: nordlet-inventory-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The ledger API from Nordlet — 31 operation(s) for ledger.
  name: Nordlet Ledger API
  phrasing_intents:
  - id: ledgerAccountsList
    intent: List chart of accounts
    question: What accounts are in my chart of accounts?
  - id: ledgerAccountsCreate
    intent: Add an account to the chart of accounts
    question: How do I add a new bank or expense account to the chart of accounts?
  - id: ledgerAccountsUpdate
    intent: Rename, re-parent or toggle postability of an account
    question: Can I change the parent account of an existing chart account?
  - id: ledgerAccountsApplyTemplate
    intent: Add missing accounts from the chart template
    question: How do I fill in the gaps in my chart of accounts with the template accounts?
  - id: ledgerAccountsSwitchChart
    intent: Switch to the country's chart of accounts
    question: How do I replace my seeded chart of accounts with the country's standard chart?
  - id: ledgerPeriodsList
    intent: List accounting periods
    question: Which accounting periods are open and which are locked?
  - id: ledgerPeriodsLock
    intent: Lock an accounting period
    question: How do I close a month so no more postings can be made to it?
  - id: ledgerPeriodsUnlock
    intent: Unlock an accounting period
    question: Can I reopen a locked month for posting?
  phrasing_ops: 31
  slug: nordlet-ledger-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The migration API from Nordlet — 2 operation(s) for migration.
  name: Nordlet Migration API
  phrasing_intents:
  - id: migrationBooksValidate
    intent: Preview an accounting import without saving
    question: Can I check my old books for errors before importing them?
  - id: migrationBooksImport
    intent: Import historical books from another system
    question: How do I bring my old chart of accounts and partners into Nordlet?
  phrasing_ops: 2
  slug: nordlet-migration-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The Nordlet Accounting API API from Nordlet — 0 operation(s) for nordlet accounting api.
  name: Nordlet Nordlet Accounting API
  slug: nordlet-nordlet-accounting-api-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The partners API from Nordlet — 62 operation(s) for partners.
  name: Nordlet Partners API
  phrasing_intents:
  - id: partnersAddressesCreate
    intent: Add an address to a partner
    question: How do I add a billing or shipping address to a partner?
  - id: partnersAddressesUpdate
    intent: Edit an existing partner address
    question: How do I fix the street or postal code on an address I already saved for a partner?
  - id: partnersAddressesDelete
    intent: Delete a partner address
    question: Can I remove an address record from a partner?
  - id: partnersAddressesList
    intent: List a partner's address book
    question: What addresses are listed for my partners?
  - id: partnersContactsCreate
    intent: Add a contact to a partner
    question: How do I add a contact person to a partner?
  - id: partnersContactsUpdate
    intent: Update a partner contact
    question: Can I change a partner contact's email?
  - id: partnersContactsDelete
    intent: Delete a partner contact
    question: Can I remove a partner contact?
  - id: partnersContactsList
    intent: List a partner's contacts
    question: Which people are listed as contacts for my partners?
  phrasing_ops: 62
  slug: nordlet-partners-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The payroll API from Nordlet — 14 operation(s) for payroll.
  name: Nordlet Payroll API
  phrasing_intents:
  - id: payrollDepartmentsCreate
    intent: Create a payroll department
    question: How do I create a department code for payroll?
  - id: payrollDepartmentsList
    intent: List payroll departments
    question: Which departments exist in our payroll?
  - id: payrollSchedulesCreate
    intent: Create a work schedule
    question: How do I set up a work schedule with hours per week?
  - id: payrollSchedulesList
    intent: List work schedules
    question: What work schedules are set up for payroll?
  - id: payrollPaymentTypesList
    intent: List payroll payment types and rules
    question: What payment types does our country's payroll use and what taxes apply to each?
  - id: payrollCalc
    intent: Calculate one employee payment
    question: How much net pay would an employee get for a given taxable base and date?
  - id: payrollRunsCreate
    intent: Create a draft payroll run
    question: How do I create a draft payroll run for a month?
  - id: payrollRunsGet
    intent: Get a payroll run with its lines
    question: What lines are in a particular payroll run?
  phrasing_ops: 14
  slug: nordlet-payroll-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The peppol API from Nordlet — 2 operation(s) for peppol.
  name: Nordlet Peppol API
  phrasing_intents:
  - id: peppolParticipantsLookup
    intent: Look up a Peppol participant
    question: How do I find out which Peppol BIS Billing 3.0 documents a receiver accepts?
  - id: peppolWebhooks
    intent: Receive Peppol access point events
    question: How do I get delivery status updates for invoices sent over Peppol?
  phrasing_ops: 2
  slug: nordlet-peppol-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The pos API from Nordlet — 13 operation(s) for pos.
  name: Nordlet Pos API
  phrasing_intents:
  - id: posDevicesCreate
    intent: Register a cash register
    question: How do I register a new cash register in the POS?
  - id: posDevicesUpdate
    intent: Update a cash register
    question: Can I deactivate a cash register so it can't start new shifts?
  - id: posDevicesList
    intent: List cash registers
    question: Which cash registers are registered in my company?
  - id: posReportsCreate
    intent: Post a Z-report for a cash register
    question: How do I post a daily cash register report to the ledger?
  - id: posReportsGet
    intent: Get a Z-report
    question: Can I read one cash register report with its VAT lines?
  - id: posReportsList
    intent: List cash register reports
    question: Which daily cash register reports have been posted?
  - id: posShiftsOpen
    intent: Open a cash register shift
    question: How do I start a new shift on a cash register?
  - id: posShiftsGet
    intent: Get a cash register shift
    question: Can I read the status of one open cash register shift?
  phrasing_ops: 13
  slug: nordlet-pos-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The production API from Nordlet — 21 operation(s) for production.
  name: Nordlet Production API
  phrasing_intents:
  - id: productionWorkCentersCreate
    intent: Create a production work center
    question: How do I set up a machine as a work center with its hourly labor cost?
  - id: productionWorkCentersUpdate
    intent: Update a production work center
    question: Can I change the hourly cost of an existing work center?
  - id: productionWorkCentersList
    intent: List production work centers
    question: Which work centers are set up in production?
  - id: productionRoutingsCreate
    intent: Create a production routing
    question: How do I define the sequence of operations for a finished item?
  - id: productionRoutingsGet
    intent: Get a production routing
    question: What operations and setup times does a routing contain?
  - id: productionRoutingsList
    intent: List production routings
    question: Which routings are available for production?
  - id: productionMaintenanceCreate
    intent: Plan maintenance for a work center
    question: How do I schedule a preventive maintenance visit for a machine?
  - id: productionMaintenanceComplete
    intent: Complete planned maintenance
    question: How do I mark a planned maintenance visit as done?
  phrasing_ops: 21
  slug: nordlet-production-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The projects API from Nordlet — 10 operation(s) for projects.
  name: Nordlet Projects API
  phrasing_intents:
  - id: projectsCreate
    intent: Create a project
    question: How do I set up a new project with its own customer?
  - id: projectsUpdate
    intent: Update a project
    question: Can I change a project's status to completed?
  - id: projectsGet
    intent: Get a project
    question: What customer and status is a project set to?
  - id: projectsList
    intent: List projects
    question: Which projects are still active?
  - id: projectsTimeEntriesCreate
    intent: Record time worked on a project
    question: How do I log hours worked on a project?
  - id: projectsTimeEntriesUpdate
    intent: Update a project time entry
    question: Can I change the hours on a time entry?
  - id: projectsTimeEntriesDelete
    intent: Delete a project time entry
    question: Can I delete a time entry after billing?
  - id: projectsTimeEntriesList
    intent: List time entries on a project
    question: How many hours did one employee log on a project?
  phrasing_ops: 10
  slug: nordlet-projects-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The public API from Nordlet — 5 operation(s) for public.
  name: Nordlet Public API
  phrasing_intents:
  - id: publicIntegrationRequests
    intent: Request an integration
    question: How do I ask a customer to integrate with my accounting system?
  - id: publicPay
    intent: Open a customer's invoice payment page
    question: How does a customer pay an invoice from the link I sent them?
  - id: publicInvoicesGet
    intent: Get an issued invoice
    question: Can I fetch the issued invoice a customer token points to?
  - id: publicInvoicesCheckout
    intent: Open Stripe Checkout for an invoice
    question: How do I send a customer to Stripe to pay an invoice?
  - id: publicInvoicesPdf
    intent: Get an issued invoice as PDF
    question: Can I download the issued invoice as a PDF?
  phrasing_ops: 5
  slug: nordlet-public-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The purchases API from Nordlet — 22 operation(s) for purchases.
  name: Nordlet Purchases API
  phrasing_intents:
  - id: purchasesInvoicesCreate
    intent: Create a purchase invoice or credit note
    question: How do I turn a supplier invoice into a purchase invoice?
  - id: purchasesInvoicesGet
    intent: Get a purchase invoice
    question: What lines and totals are on a purchase invoice?
  - id: purchasesInvoicesUpdate
    intent: Update a draft purchase invoice
    question: Can I change the due date on a draft purchase invoice?
  - id: purchasesInvoicesDelete
    intent: Delete a draft purchase invoice
    question: How do I delete a purchase invoice I haven't posted yet?
  - id: purchasesInvoicesRegister
    intent: Post a draft purchase invoice
    question: How do I post a purchase invoice so it shows in the books?
  - id: purchasesDeferralsList
    intent: List prepaid expense releases
    question: Which prepaid expense lines are scheduled to release each month?
  - id: purchasesDeferralsPost
    intent: Release prepaid expenses to expense
    question: How do I post prepaid expense releases up to a date?
  - id: purchasesInvoicesList
    intent: List purchase invoices and credit notes
    question: Which purchase invoices have I received this month?
  phrasing_ops: 22
  slug: nordlet-purchases-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The reference API from Nordlet — 25 operation(s) for reference.
  name: Nordlet Reference API
  phrasing_intents:
  - id: referenceExchangeRatesSync
    intent: Sync the shared euro exchange rates
    question: How do I load the Bank of Lithuania's euro exchange rates for a date?
  - id: referenceExchangeRatesList
    intent: List the shared euro exchange rates
    question: What are the euro exchange rates shared by all companies?
  - id: referenceExchangeRatesSet
    intent: Set a company's own euro exchange rate
    question: How do I set my own euro exchange rate for a currency on a date?
  - id: referenceExchangeRatesOverridesList
    intent: List my company's exchange rate overrides
    question: Which exchange rate overrides have I set for my company?
  - id: referenceExchangeRatesOverridesDelete
    intent: Remove my company's exchange rate override
    question: How do I remove an exchange rate override I set for my company?
  - id: referenceCountriesList
    intent: List all countries Nordlet knows
    question: Which countries does Nordlet know with their EU and EEA membership?
  - id: referenceLtCountiesList
    intent: List Lithuanian counties
    question: What are the ten Lithuanian counties?
  - id: referenceLtMunicipalitiesList
    intent: List Lithuanian municipalities and their counties
    question: Which Lithuanian municipalities belong to a given county?
  phrasing_ops: 25
  slug: nordlet-reference-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The reports API from Nordlet — 30 operation(s) for reports.
  name: Nordlet Reports API
  phrasing_intents:
  - id: reportsTrialBalance
    intent: Report a trial balance for a period
    question: What is the trial balance for my ledger between two dates?
  - id: reportsSizeCategory
    intent: Classify the company's size for a year
    question: How big is my company classified as for a given year?
  - id: reportsFinancialStatements
    intent: Generate a year-end financial statement
    question: Can I get a balance sheet for a year-end closing?
  - id: reportsGeneralJournal
    intent: Report posted journal transactions for a period
    question: Can I page through the posted journal transactions of a period?
  - id: reportsGlDetail
    intent: Report the ledger card of one account
    question: Can I see every posted line of one account for a period?
  - id: reportsPartnerBalances
    intent: Report open balances per partner
    question: What are the open receivables and payables per partner?
  - id: reportsDebtAging
    intent: Report debt aging per partner
    question: How old are the open receivables or payables?
  - id: reportsMonthlySummary
    intent: Report monthly balances and results
    question: What were the receivable and payable balances each month last year?
  phrasing_ops: 30
  slug: nordlet-reports-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The sales API from Nordlet — 64 operation(s) for sales.
  name: Nordlet Sales API
  phrasing_intents:
  - id: salesInvoicesCreate
    intent: Create a sales invoice
    question: How do I create a draft invoice with lines for a customer?
  - id: salesInvoicesGet
    intent: Get a sales invoice
    question: How do I fetch one issued invoice with its lines?
  - id: salesInvoicesPdf
    intent: Render a sales invoice as PDF
    question: How do I get a PDF of an issued invoice?
  - id: salesInvoicesView
    intent: View an invoice as the customer sees it
    question: What does a customer see when they open an invoice?
  - id: salesInvoicesSend
    intent: Email an issued invoice
    question: How do I email an issued invoice to a customer?
  - id: salesInvoicesPeppolXml
    intent: Render an invoice as a Peppol XML file
    question: How do I get an issued invoice as a Peppol BIS Billing 3.0 UBL file?
  - id: salesInvoicesPeppolSend
    intent: Send an invoice over Peppol
    question: How do I send an issued invoice to a customer over Peppol?
  - id: salesInvoicesPeppolStatus
    intent: Check an invoice's Peppol send status
    question: Has the customer received the invoice I sent over Peppol?
  phrasing_ops: 64
  slug: nordlet-sales-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The transport API from Nordlet — 6 operation(s) for transport.
  name: Nordlet Transport API
  phrasing_intents:
  - id: transportWaybillsCreate
    intent: Create a draft transport waybill
    question: How do I create a draft waybill to a consignee?
  - id: transportWaybillsUpdate
    intent: Update a draft waybill
    question: How do I change the estimated arrival date on a draft waybill?
  - id: transportWaybillsIssue
    intent: Issue a draft waybill
    question: How do I issue a draft waybill so it can go into i.VAZ?
  - id: transportWaybillsCancel
    intent: Cancel a draft or issued waybill
    question: How do I cancel a waybill that hasn't been issued yet?
  - id: transportWaybillsGet
    intent: Read one waybill with its lines
    question: What lines and value are on a specific waybill?
  - id: transportWaybillsList
    intent: List transport waybills with consignee name
    question: How do I get waybills for a partner?
  phrasing_ops: 6
  slug: nordlet-transport-api
- baseURL: https://api.nordlet.com
  baseurl_source: declared
  description: The webhooks API from Nordlet — 6 operation(s) for webhooks.
  name: Nordlet Webhooks API
  phrasing_intents:
  - id: webhooksSubscriptionsCreate
    intent: Register a webhook endpoint
    question: How do I get notified when a customer pays or fails to pay?
  - id: webhooksSubscriptionsList
    intent: List webhook subscriptions
    question: Which webhook endpoints are registered for my company?
  - id: webhooksSubscriptionsUpdate
    intent: Update a webhook subscription
    question: How do I pause a webhook subscription without deleting it?
  - id: webhooksSubscriptionsDelete
    intent: Delete a webhook subscription
    question: How do I stop a webhook from receiving events?
  - id: webhooksDeliveriesList
    intent: List webhook deliveries
    question: Which webhook deliveries failed recently?
  - id: webhooksDeliveriesRedeliver
    intent: Redeliver a webhook delivery
    question: How do I retry a webhook that failed?
  phrasing_ops: 6
  slug: nordlet-webhooks-api
artifact_total: 52
common:
- group: other
  href: https://artifacts.apis.io/nordlet/capabilities/nordlet-capability-edges.yml
  title: Nordlet Business Capability Map
  type: CapabilityMap
  url: capabilities/nordlet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nordlet/agentic-access/nordlet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nordlet-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nordlet/plans/nordlet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nordlet-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nordlet/rules/nordlet-rules.yml
  title: ''
  type: Spectral
  url: rules/nordlet-rules.yml
- group: design
  href: https://artifacts.apis.io/nordlet/json-ld/nordlet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nordlet-context.jsonld
- group: design
  href: https://artifacts.apis.io/nordlet/vocabulary/nordlet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nordlet-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nordlet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nordlet/data-model/nordlet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nordlet-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nordlet/changelog/nordlet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nordlet-changelog.yml
- group: design
  href: https://artifacts.apis.io/nordlet/conventions/nordlet-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nordlet-conventions.yml
- group: design
  href: https://artifacts.apis.io/nordlet/conventions/nordlet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nordlet-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nordlet/authentication/nordlet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nordlet-authentication.yml
- group: design
  href: https://artifacts.apis.io/nordlet/errors/nordlet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nordlet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nordlet/conformance/nordlet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nordlet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nordlet/mcp/nordlet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nordlet-mcp.yml
- group: other
  href: https://artifacts.apis.io/nordlet/hosts/nordlet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nordlet-hosts.yml
- group: other
  href: https://artifacts.apis.io/nordlet/vendors/nordlet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nordlet-vendors.yml
- group: build
  href: https://artifacts.apis.io/nordlet/packages/nordlet-packages.yml
  title: ''
  type: SDKs
  url: packages/nordlet-packages.yml
- group: build
  href: https://artifacts.apis.io/nordlet/packages/nordlet-packages.yml
  title: ''
  type: Packages
  url: packages/nordlet-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://nordlet.com/en/blog/tag/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nordlet.com/
- group: auth
  title: ''
  type: Security
  url: https://nordlet.com/en/blog/tag/security
- group: start
  title: ''
  type: Login
  url: https://app.nordlet.com/en/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://nordlet.com/en/docs/changelog
- group: auth
  href: https://artifacts.apis.io/nordlet/security/nordlet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nordlet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nordlet.com
- group: docs
  title: ''
  type: Documentation
  url: https://nordlet.com/en/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://nordlet.com/en/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://nordlet.com/en
- group: company
  title: ''
  type: Blog
  url: https://nordlet.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nordlet.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nordlet.com/en/docs/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nordlet.com/en/docs/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://nordlet.com/nordlet.postman_collection.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nordlet
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nordlet.com/en/docs/api
- group: commercial
  href: https://artifacts.apis.io/nordlet/terms/nordlet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nordlet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nordlet/privacy/nordlet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nordlet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nordlet/eligibility/nordlet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nordlet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nordlet/data-license/nordlet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nordlet-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nordlet/plugin
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.nordlet.com/mcp
  - status: 200
    url: https://nordlet.com
  reason: partner-login
  state: gated
created: '2026-10-25'
description: Nordlet provides a cloud accounting API targeting the EU/EEA market, initially launched in Lithuania. The platform offers comprehensive accounting functionalities, including invoicing, tax calculations, compliance reporting, and multi‑currency support. It follows an API‑first design with OpenAPI 3.0.3 specifications, detailed documentation, SDKs, and a robust webhook system. Nordlet emphasizes security with HMAC‑signed webhooks, idempotent operations, and granular API‑key scopes, catering to small businesses and enterprises seeking automated financial workflows.
finops:
- has_sources: true
  method: derived
  name: Nordlet Finops
  primary_unit: subscription
  service_category: ''
  slug: nordlet-finops
  template: false
json_schemas:
- name: Equity
  property_count: 16
  slug: nordlet-equity
- name: Error
  property_count: 2
  slug: nordlet-error
- name: ForexQuoteResponse
  property_count: 2
  slug: nordlet-forex-quote-response
- name: GoldQuoteResponse
  property_count: 2
  slug: nordlet-gold-quote-response
- name: HistoricalPointsResponse
  property_count: 9
  slug: nordlet-historical-points-response
- name: SilverQuoteResponse
  property_count: 2
  slug: nordlet-silver-quote-response
jsonld:
- class_count: 1
  name: Nordlet Context
  property_count: 1
  slug: nordlet-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.nordlet.com requiring an API key.
  name: Nordlet MCP Server
  slug: nordlet-mcp-yml
modified: '2026-10-25'
name: Nordlet
nav: Providers
network: true
overview: 'Nordlet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Account API, Agreements API, Assets API, and 30 more. Tagged areas include Company, Accounting, Cloud, and EU.


  The Nordlet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nordlet''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Nordlet Plans Pricing
  plan_count: 4
  slug: nordlet-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Nordlet API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: nordlet-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 55.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.11
  coverage:
    artifact_dirs: 39
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 52.2
    developer_ergonomics: 64.5
    discoverability: 56.7
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 63.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/nordlet/nordlet-2026-11-03T140316.png
security:
- kind: authentication
  name: Nordlet Authentication
  slug: nordlet-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nordlet Domain Security
  slug: nordlet-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: nordlet-account-manage-members
  slug: nordlet-account-manage-members
  url: https://artifacts.apis.io/nordlet/skills/nordlet-account-manage-members.md
- name: nordlet-billing-topup
  slug: nordlet-billing-topup
  url: https://artifacts.apis.io/nordlet/skills/nordlet-billing-topup.md
- name: nordlet-capture-create-invoice
  slug: nordlet-capture-create-invoice
  url: https://artifacts.apis.io/nordlet/skills/nordlet-capture-create-invoice.md
- name: nordlet-ecommerce-create-and-fulfill-order
  slug: nordlet-ecommerce-create-and-fulfill-order
  url: https://artifacts.apis.io/nordlet/skills/nordlet-ecommerce-create-and-fulfill-order.md
- name: nordlet-manage-webhook-subscriptions
  slug: nordlet-manage-webhook-subscriptions
  url: https://artifacts.apis.io/nordlet/skills/nordlet-manage-webhook-subscriptions.md
slug: nordlet
tags:
- Company
- Accounting
- Cloud
- EU
website: https://nordlet.com
---
