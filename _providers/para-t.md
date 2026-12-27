---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 0
  name: Paraşüt Agentic Access
  operation_count: 121
  slug: para-t-agentic-access
  summary_line: 121 operations · 80 acting
api_count: 1
apis:
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Accounts API from Paraşüt — 5 operation(s) for accounts.
  name: Paraşüt Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List bank and cash accounts
    question: Which bank accounts does my company have?
  - id: createAccount
    intent: Create a bank or cash account
    question: How do I open a new bank account for my company?
  - id: showAccount
    intent: Get one account
    question: What is the balance of a specific account?
  - id: updateAccount
    intent: Update an account
    question: How do I change the details of an existing account?
  - id: deleteAccount
    intent: Delete an account
    question: How do I close a bank account?
  - id: listAccountTransactions
    intent: List transactions on an account
    question: What transactions have been posted to an account?
  - id: createDebitTransaction
    intent: Record a debit transaction
    question: How do I record money leaving a bank account?
  - id: createCreditTransaction
    intent: Record a credit transaction
    question: How do I record money coming into a bank account?
  phrasing_ops: 8
  slug: para-t-accounts-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The ApiHome API from Paraşüt — 1 operation(s) for apihome.
  name: Paraşüt ApiHome API
  phrasing_intents:
  - id: showMe
    intent: Show my user profile
    question: Which companies do I have access to in Paraşüt?
  phrasing_ops: 1
  slug: para-t-apihome-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The BankFees API from Paraşüt — 5 operation(s) for bankfees.
  name: Paraşüt BankFees API
  phrasing_intents:
  - id: createBankFee
    intent: Create a bank fee
    question: How do I record a bank fee for a company?
  - id: showBankFee
    intent: Get a bank fee
    question: What are the details of one bank fee?
  - id: updateBankFee
    intent: Edit a bank fee
    question: Can I change the amount or date of an existing bank fee?
  - id: deleteBankFee
    intent: Delete a bank fee
    question: Can I permanently remove a bank fee?
  - id: archiveBankFee
    intent: Archive a bank fee
    question: How do I archive a bank fee I no longer need?
  - id: unarchiveBankFee
    intent: Restore an archived bank fee
    question: Can I bring back a bank fee I archived?
  - id: payBankFee
    intent: Pay a bank fee
    question: How do I pay a bank fee with a payment?
  phrasing_ops: 7
  slug: para-t-bankfees-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Contacts API from Paraşüt — 4 operation(s) for contacts.
  name: Paraşüt Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List customers and suppliers
    question: Which customers and suppliers are set up for my company?
  - id: createContact
    intent: Create a customer or supplier
    question: How do I add a new customer or supplier?
  - id: showContact
    intent: Get a customer or supplier
    question: What are the details of one customer or supplier?
  - id: updateContact
    intent: Update a customer or supplier
    question: How do I change a customer's email or tax number?
  - id: deleteContact
    intent: Delete a customer or supplier
    question: How do I remove a customer or supplier?
  - id: collectFromContact
    intent: Collect money from a customer
    question: How do I record a payment received from a customer?
  - id: payToContact
    intent: Pay a supplier
    question: How do I pay a supplier?
  phrasing_ops: 7
  slug: para-t-contacts-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The EArchives API from Paraşüt — 3 operation(s) for earchives.
  name: Paraşüt EArchives API
  phrasing_intents:
  - id: createEArchive
    intent: Create an e-archive
    question: How do I create an electronic archive for an invoice?
  - id: showEArchive
    intent: Get an e-archive
    question: What are the details of an electronic archive?
  - id: showEArchivePdf
    intent: Download an e-archive as PDF
    question: How do I download an electronic archive as a PDF?
  phrasing_ops: 3
  slug: para-t-earchives-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The EInvoiceInboxes API from Paraşüt — 1 operation(s) for einvoiceinboxes.
  name: Paraşüt EInvoiceInboxes API
  phrasing_intents:
  - id: listEInvoiceInboxes
    intent: List e-invoice inboxes
    question: Which e-invoice inboxes does my company receive?
  phrasing_ops: 1
  slug: para-t-einvoiceinboxes-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The EInvoices API from Paraşüt — 3 operation(s) for einvoices.
  name: Paraşüt EInvoices API
  phrasing_intents:
  - id: createEInvoice
    intent: Create an e-invoice
    question: How do I issue an electronic invoice for a customer?
  - id: showEInvoice
    intent: Get an e-invoice
    question: What are the details of an e-invoice?
  - id: showEInvoicePdf
    intent: Download an e-invoice as PDF
    question: How do I download an e-invoice as a PDF?
  phrasing_ops: 3
  slug: para-t-einvoices-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Employees API from Paraşüt — 4 operation(s) for employees.
  name: Paraşüt Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees in a company
    question: Who are the employees at my company?
  - id: createEmployee
    intent: Add an employee to a company
    question: How do I add a new employee to my company?
  - id: showEmployee
    intent: Get one employee
    question: What are the details of a specific employee?
  - id: updateEmployee
    intent: Update an employee
    question: How do I change an employee's details?
  - id: deleteEmployee
    intent: Permanently delete an employee
    question: How do I permanently remove an employee?
  - id: archiveEmployee
    intent: Archive an employee
    question: How do I archive an employee without deleting them?
  - id: unarchiveEmployee
    intent: Restore an archived employee
    question: How do I bring back an archived employee?
  phrasing_ops: 7
  slug: para-t-employees-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The ESmms API from Paraşüt — 3 operation(s) for esmms.
  name: Paraşüt ESmms API
  phrasing_intents:
  - id: createESmm
    intent: Create an e-SMMA
    question: How do I create an electronic e-SMMA for a customer?
  - id: showESmm
    intent: Get an e-SMMA
    question: What are the details of an e-SMMA?
  - id: showESmmPdf
    intent: Download an e-SMMA as PDF
    question: Can I download an e-SMMA as a PDF?
  phrasing_ops: 3
  slug: para-t-esmms-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Products API from Paraşüt — 2 operation(s) for products.
  name: Paraşüt Products API
  phrasing_intents:
  - id: listProducts
    intent: List products
    question: How do I list all products for a company?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to my company?
  - id: showProduct
    intent: Get a product
    question: How do I look up one product by ID?
  - id: updateProduct
    intent: Update a product
    question: How do I change an existing product's details?
  - id: deleteProduct
    intent: Delete a product
    question: How do I remove a product from my company?
  phrasing_ops: 5
  slug: para-t-products-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The PurchaseBills API from Paraşüt — 11 operation(s) for purchasebills.
  name: Paraşüt PurchaseBills API
  phrasing_intents:
  - id: listPurchaseBills
    intent: List purchase bills
    question: Which supplier bills are due this month?
  - id: createPurchaseBillBasic
    intent: Create a purchase bill (basic)
    question: How do I record a new supplier bill without line items?
  - id: createPurchaseBillDetailed
    intent: Create a purchase bill with line items
    question: Can I add products and quantities to a new purchase bill?
  - id: showPurchaseBill
    intent: Get a purchase bill
    question: What are the details of one supplier bill?
  - id: deletePurchaseBill
    intent: Delete a purchase bill
    question: Can I permanently delete a supplier bill?
  - id: updatePurchaseBillBasic
    intent: Edit a purchase bill (basic)
    question: Can I change the due date on a basic supplier bill?
  - id: updatePurchaseBillDetailed
    intent: Edit a purchase bill with line items
    question: Can I add or change line items on an existing supplier bill?
  - id: payPurchaseBill
    intent: Pay a purchase bill
    question: How do I pay a supplier bill from my bank account?
  phrasing_ops: 12
  slug: para-t-purchasebills-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Salaries API from Paraşüt — 5 operation(s) for salaries.
  name: Paraşüt Salaries API
  phrasing_intents:
  - id: listSalaries
    intent: List a company's salaries
    question: Which employees are owed salary by my company?
  - id: createSalary
    intent: Create a salary payment
    question: How do I add a new salary payment for an employee?
  - id: showSalary
    intent: Get a salary payment
    question: What are the details of one salary payment?
  - id: updateSalary
    intent: Update a salary payment
    question: How do I change the amount or due date of an existing salary?
  - id: deleteSalary
    intent: Delete a salary payment
    question: How do I remove a salary payment I no longer need?
  - id: archiveSalary
    intent: Archive a salary payment
    question: How do I archive a salary payment without deleting it?
  - id: unarchiveSalary
    intent: Restore an archived salary
    question: How do I bring back a salary I archived?
  - id: paySalary
    intent: Pay a salary
    question: How do I record a payment against a salary?
  phrasing_ops: 8
  slug: para-t-salaries-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The StockMovements API from Paraşüt — 1 operation(s) for stockmovements.
  name: Paraşüt StockMovements API
  phrasing_intents:
  - id: listStockMovements
    intent: List stock movements
    question: How do I see all stock movements for a warehouse?
  phrasing_ops: 1
  slug: para-t-stockmovements-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Tags API from Paraşüt — 2 operation(s) for tags.
  name: Paraşüt Tags API
  phrasing_intents:
  - id: listTags
    intent: List a company's tags
    question: What tags exist for a company?
  - id: createTag
    intent: Create a tag
    question: How do I add a new tag to a company?
  - id: showTag
    intent: Get a tag
    question: What name and color does a specific tag have?
  - id: updateTag
    intent: Update a tag
    question: How do I rename or recolor an existing tag?
  - id: deleteTag
    intent: Delete a tag
    question: How do I remove a tag from a company?
  phrasing_ops: 5
  slug: para-t-tags-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Taxes API from Paraşüt — 5 operation(s) for taxes.
  name: Paraşüt Taxes API
  phrasing_intents:
  - id: listTaxes
    intent: List a company's tax bills
    question: Which tax bills does a company owe?
  - id: createTax
    intent: Create a tax bill
    question: How do I add a new tax bill for a company?
  - id: showTax
    intent: Get a tax bill
    question: What are the details of one tax bill?
  - id: updateTax
    intent: Edit a tax bill
    question: Can I change the amount or due date of an existing tax bill?
  - id: deleteTax
    intent: Delete a tax bill
    question: Can I permanently delete a tax bill?
  - id: archiveTax
    intent: Archive a tax bill
    question: How do I archive a tax bill I no longer need to see?
  - id: unarchiveTax
    intent: Restore an archived tax bill
    question: Can I bring back a tax bill I archived?
  - id: payTax
    intent: Pay a tax bill
    question: How do I pay a company's tax bill?
  phrasing_ops: 8
  slug: para-t-taxes-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The TrackableJobs API from Paraşüt — 1 operation(s) for trackablejobs.
  name: Paraşüt TrackableJobs API
  phrasing_intents:
  - id: showTrackableJob
    intent: Get a trackable job
    question: How do I look up a trackable job by ID?
  phrasing_ops: 1
  slug: para-t-trackablejobs-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Transactions API from Paraşüt — 1 operation(s) for transactions.
  name: Paraşüt Transactions API
  phrasing_intents:
  - id: showTransaction
    intent: Get a transaction
    question: How do I look up one transaction by its ID?
  - id: deleteTransaction
    intent: Delete a transaction
    question: How do I delete a transaction?
  phrasing_ops: 2
  slug: para-t-transactions-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Warehouses API from Paraşüt — 2 operation(s) for warehouses.
  name: Paraşüt Warehouses API
  phrasing_intents:
  - id: listWarehouses
    intent: List a company's warehouses
    question: Which warehouses does my company have?
  - id: createWarehouse
    intent: Create a warehouse
    question: How do I add a new warehouse to my company?
  - id: showWarehouse
    intent: Get a warehouse
    question: What are the details of one warehouse?
  - id: updateWarehouse
    intent: Update a warehouse
    question: How do I rename or edit an existing warehouse?
  - id: deleteWarehouse
    intent: Delete a warehouse
    question: How do I remove a warehouse?
  phrasing_ops: 5
  slug: para-t-warehouses-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Inventory Levels API from Paraşüt — 1 operation(s) for inventory levels.
  name: Paraşüt Inventory Levels API
  phrasing_intents:
  - id: listInventoryLevels
    intent: List a product's stock levels across warehouses
    question: How much stock of a product is in each of my warehouses?
  phrasing_ops: 1
  slug: para-t-inventory-levels-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Item Categories API from Paraşüt — 2 operation(s) for item categories.
  name: Paraşüt Item Categories API
  phrasing_intents:
  - id: listItemCategories
    intent: List item categories
    question: What item categories exist for a company?
  - id: createItemCategory
    intent: Create an item category
    question: How do I add a new item category?
  - id: showItemCategory
    intent: Get an item category
    question: What are the details of one item category?
  - id: updateItemCategory
    intent: Update an item category
    question: Can I rename an existing item category?
  - id: deleteItemCategory
    intent: Delete an item category
    question: How do I remove an item category?
  phrasing_ops: 5
  slug: para-t-item-categories-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Sales Invoices API from Paraşüt — 8 operation(s) for sales invoices.
  name: Paraşüt Sales Invoices API
  phrasing_intents:
  - id: listSalesInvoices
    intent: List sales invoices
    question: How do I list the sales invoices for one company?
  - id: createSalesInvoice
    intent: Create a sales invoice
    question: How do I create a new sales invoice for a customer?
  - id: showSalesInvoice
    intent: Get a sales invoice
    question: How do I view one sales invoice by its ID?
  - id: updateSalesInvoice
    intent: Edit a sales invoice
    question: How do I change the items or amounts on an existing invoice?
  - id: deleteSalesInvoice
    intent: Delete a sales invoice
    question: How do I delete a sales invoice I no longer need?
  - id: paySalesInvoice
    intent: Pay a sales invoice
    question: How do I record a payment against a sales invoice?
  - id: cancelSalesInvoice
    intent: Cancel a sales invoice
    question: How do I cancel an issued sales invoice?
  - id: recoverSalesInvoice
    intent: Recover a canceled invoice
    question: How do I undo the cancellation of an invoice?
  phrasing_ops: 11
  slug: para-t-sales-invoices-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Sales Offers API from Paraşüt — 8 operation(s) for sales offers.
  name: Paraşüt Sales Offers API
  phrasing_intents:
  - id: listSalesOffers
    intent: List sales offers
    question: Which sales offers have I sent out?
  - id: createSalesOffers
    intent: Create a sales offer
    question: How do I send a quote to a customer?
  - id: showSalesOffers
    intent: Get a sales offer
    question: What are the details of one sales offer?
  - id: updateSalesOffers
    intent: Update a sales offer
    question: Can I change the amount or items on an existing offer?
  - id: deleteSalesOffers
    intent: Delete a sales offer
    question: Can I delete a sales offer I sent by mistake?
  - id: showSalesOffersPdf
    intent: Get the PDF of a sales offer
    question: Can I download a PDF of a sales offer?
  - id: archiveSalesOffers
    intent: Archive a sales offer
    question: How do I archive an old sales offer?
  - id: unarchiveSalesOffers
    intent: Restore an archived sales offer
    question: Can I bring back an offer I archived?
  phrasing_ops: 11
  slug: para-t-sales-offers-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Shipment documents API from Paraşüt — 2 operation(s) for shipment documents.
  name: Paraşüt Shipment documents API
  phrasing_intents:
  - id: listShipmentDocuments
    intent: List shipment documents
    question: Which delivery notes have been issued to a customer?
  - id: createShipmentDocument
    intent: Create a shipment document
    question: How do I create a delivery note for a shipment?
  - id: showShipmentDocument
    intent: Get a shipment document
    question: What are the details of one delivery note?
  - id: updateShipmentDocument
    intent: Update a shipment document
    question: Can I edit an existing delivery note?
  - id: deleteShipmentDocument
    intent: Delete a shipment document
    question: How do I delete a delivery note?
  phrasing_ops: 5
  slug: para-t-shipment-documents-api
- baseURL: https://api.parasut.com/v4
  baseurl_source: declared
  description: The Stock Updates API from Paraşüt — 1 operation(s) for stock updates.
  name: Paraşüt Stock Updates API
  phrasing_intents:
  - id: createStockUpdate
    intent: Record a stock update
    question: How do I record a stock update for a warehouse?
  phrasing_ops: 1
  slug: para-t-stock-updates-api
arazzos:
- description: Create a contact, issue a sales invoice, officialize it as an e-Arşiv document, and poll the trackable job until done.
  name: Paraşüt — invoice a customer and officialize as e-Arşiv
  slug: para-t-invoice-and-officialize
artifact_total: 59
collections:
- collection_type: open
  name: Paraşüt - API V4 Accounts API
  slug: open-para-t-accounts-api
- collection_type: open
  name: Paraşüt - API V4 Accounts ApiHome API
  slug: open-para-t-apihome-api
- collection_type: open
  name: Paraşüt - API V4 Accounts BankFees API
  slug: open-para-t-bankfees-api
- collection_type: open
  name: Paraşüt - API V4 Accounts Contacts API
  slug: open-para-t-contacts-api
- collection_type: open
  name: Paraşüt - API V4 Accounts EArchives API
  slug: open-para-t-earchives-api
- collection_type: open
  name: Paraşüt - API V4 Accounts EInvoiceInboxes API
  slug: open-para-t-einvoiceinboxes-api
- collection_type: open
  name: Paraşüt - API V4 Accounts EInvoices API
  slug: open-para-t-einvoices-api
- collection_type: open
  name: Paraşüt - API V4 Accounts Employees API
  slug: open-para-t-employees-api
- collection_type: open
  name: Paraşüt - API V4 Accounts ESmms API
  slug: open-para-t-esmms-api
- collection_type: open
  name: Paraşüt - API V4 Accounts InventoryLevels API
  slug: open-para-t-inventorylevels-api
- collection_type: open
  name: Paraşüt - API V4 Accounts ItemCategories API
  slug: open-para-t-itemcategories-api
- collection_type: open
  name: Paraşüt - API V4 Accounts Products API
  slug: open-para-t-products-api
- collection_type: open
  name: Paraşüt - API V4 Accounts PurchaseBills API
  slug: open-para-t-purchasebills-api
- collection_type: open
  name: Paraşüt - API V4 Accounts Salaries API
  slug: open-para-t-salaries-api
- collection_type: open
  name: Paraşüt - API V4 Accounts SalesInvoices API
  slug: open-para-t-salesinvoices-api
- collection_type: open
  name: Paraşüt - API V4 Accounts SalesOffers API
  slug: open-para-t-salesoffers-api
- collection_type: open
  name: Paraşüt - API V4 Accounts ShipmentDocuments API
  slug: open-para-t-shipmentdocuments-api
- collection_type: open
  name: Paraşüt - API V4 Accounts StockMovements API
  slug: open-para-t-stockmovements-api
- collection_type: open
  name: Paraşüt - API V4 Accounts StockUpdates API
  slug: open-para-t-stockupdates-api
- collection_type: open
  name: Paraşüt - API V4 Accounts Tags API
  slug: open-para-t-tags-api
- collection_type: open
  name: Paraşüt - API V4 Accounts Taxes API
  slug: open-para-t-taxes-api
- collection_type: open
  name: Paraşüt - API V4 Accounts TrackableJobs API
  slug: open-para-t-trackablejobs-api
- collection_type: open
  name: Paraşüt - API V4 Accounts Transactions API
  slug: open-para-t-transactions-api
- collection_type: open
  name: Paraşüt - API V4 Accounts Warehouses API
  slug: open-para-t-warehouses-api
common:
- group: commercial
  href: https://artifacts.apis.io/para-t/plans/para-t-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/para-t-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/para-t/capabilities/para-t-capability-edges.yml
  title: Paraşüt Business Capability Map
  type: CapabilityMap
  url: capabilities/para-t-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.parasut.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.parasut.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.parasut.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.parasut.com/kullanim-kilavuzu
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parasutcom
- group: operate
  title: ''
  type: Support
  url: https://www.parasut.com/destek
- group: company
  title: ''
  type: Blog
  url: https://www.parasut.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.parasut.com/on-muhasebe-fiyatlari
- group: start
  title: ''
  type: Login
  url: https://uygulama.parasut.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parasut.com/kullanim-kosullari
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parasut.com/politikalarimiz
- group: auth
  href: https://artifacts.apis.io/para-t/authentication/para-t-authentication.yml
  title: ''
  type: Authentication
  url: authentication/para-t-authentication.yml
- group: auth
  href: https://artifacts.apis.io/para-t/scopes/para-t-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/para-t-scopes.yml
- group: auth
  href: https://artifacts.apis.io/para-t/security/para-t-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/para-t-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/para-t/agentic-access/para-t-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/para-t-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/para-t/conventions/para-t-conventions.yml
  title: ''
  type: Conventions
  url: conventions/para-t-conventions.yml
- group: design
  href: https://artifacts.apis.io/para-t/errors/para-t-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/para-t-problem-types.yml
- group: design
  href: https://artifacts.apis.io/para-t/lifecycle/para-t-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/para-t-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/para-t/changelog/para-t-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/para-t-changelog.yml
- group: design
  href: https://artifacts.apis.io/para-t/conformance/para-t-conformance.yml
  title: ''
  type: Conformance
  url: conformance/para-t-conformance.yml
- group: design
  href: https://artifacts.apis.io/para-t/data-model/para-t-data-model.yml
  title: ''
  type: DataModel
  url: data-model/para-t-data-model.yml
- group: agent
  href: https://artifacts.apis.io/para-t/mcp/para-t-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/para-t-mcp.yml
- group: build
  href: https://artifacts.apis.io/para-t/packages/para-t-packages.yml
  title: ''
  type: Packages
  url: packages/para-t-packages.yml
- group: agent
  href: https://artifacts.apis.io/para-t/llms/para-t-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/para-t-llms.txt
- group: other
  href: https://artifacts.apis.io/para-t/overlays/para-t-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/para-t-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/para-t/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/para-t/arazzo/para-t-invoice-and-officialize.yml
  title: Invoice a customer and officialize as e-Arşiv
  type: Arazzo
  url: arazzo/para-t-invoice-and-officialize.yml
- group: company
  title: ''
  type: Website
  url: https://parasut.com
- group: commercial
  href: https://artifacts.apis.io/para-t/terms/para-t-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/para-t-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/para-t/eligibility/para-t-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/para-t-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/para-t/ai-preferences/para-t-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/para-t-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/para-t/data-license/para-t-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/para-t-data-license.yml
created: '2026-07-17'
description: Paraşüt is a Turkish cloud pre-accounting (ön muhasebe) and e-invoicing SaaS for small businesses, freelancers and accountants. Its REST API V4 exposes nearly everything the Paraşüt web app can do — contacts, products, inventory and warehouses, sales invoices and offers, purchase bills, bank and cash accounts and transactions, employees, salaries and taxes — plus Turkey's official electronic document flows (e-Fatura, e-Arşiv and e-SMM). The API follows JSON:API conventions, is authenticated with OAuth2, and handles e-document creation asynchronously via trackable jobs. Backed by 500 Global.
finops:
- has_sources: true
  method: derived
  name: Paraşüt Finops
  primary_unit: 50 kontör
  service_category: ''
  slug: para-t-finops
  template: false
image: https://apidocs.parasut.com/logo.png
layout: provider
modified: '2026-07-20'
name: Paraşüt
nav: Providers
network: true
overview: 'Paraşüt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Accounts API, ApiHome API, BankFees API, and 21 more. Tagged areas include Company, Accounting, Pre-Accounting, E-Invoicing, and Invoicing.


  The Paraşüt catalog on APIs.io includes 1 Spectral governance ruleset.


  Paraşüt''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 27 more developer resources.'
plans:
- name: Paraşüt Plans Pricing
  plan_count: 8
  slug: para-t-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Paraşüt API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 8
  slug: para-t-rules
scopes:
- name: Paraşüt Scopes
  scope_count: 0
  slug: para-t-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.88
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 44.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/para-t/para-t-2026-08-07T191400.png
security:
- kind: authentication
  name: Paraşüt Authentication
  slug: para-t-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Paraşüt Domain Security
  slug: para-t-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Create a contact and issue a sales invoice
  slug: para-t-invoice-a-customer
  url: https://artifacts.apis.io/para-t/skills/para-t-invoice-a-customer.md
- name: Manage products, warehouses and stock levels
  slug: para-t-manage-products-stock
  url: https://artifacts.apis.io/para-t/skills/para-t-manage-products-stock.md
- name: Officialize a sales invoice as an e-Arşiv / e-Fatura document
  slug: para-t-officialize-e-document
  url: https://artifacts.apis.io/para-t/skills/para-t-officialize-e-document.md
slug: para-t
tags:
- Company
- Accounting
- Pre-Accounting
- E-Invoicing
- Invoicing
- Fintech
- Software-as-a-Service
- Turkey
- ERP
- JSON:API
website: https://parasut.com
---
