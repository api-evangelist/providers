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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 104
  human_in_the_loop: 0
  name: FlowAccount Agentic Access
  operation_count: 153
  slug: flowaccount-agentic-access
  summary_line: 153 operations · 104 acting
api_count: 2
apis:
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The BillingNote API from FlowAccount — 8 operation(s) for billingnote.
  name: FlowAccount BillingNote API
  phrasing_intents:
  - id: BillingNote_Index
    intent: List billing notes
    question: How do I list billing notes in a culture?
  - id: BillingNote_Details
    intent: Get a billing note
    question: How do I view one billing note?
  - id: BillingNote_Delete
    intent: Delete a billing note
    question: How do I delete a billing note?
  - id: BillingNote_Create
    intent: Create a billing note (simple)
    question: How do I create a billing note with simple fields?
  - id: BillingNote_Create2
    intent: Create a billing note (inline)
    question: Can I create a billing note with inline items?
  - id: BillingNote_Edit
    intent: Update a billing note (simple)
    question: How do I edit an existing billing note?
  - id: BillingNote_Edit2
    intent: Update a billing note (inline)
    question: Can I edit a billing note with inline items?
  - id: BillingNote_ChangeStatusByKey
    intent: Change a billing note's status
    question: How do I change a billing note's status by its key?
  phrasing_ops: 9
  slug: flowaccount-billingnote-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The CashInvoice API from FlowAccount — 8 operation(s) for cashinvoice.
  name: FlowAccount CashInvoice API
  phrasing_intents:
  - id: CashInvoice_Index
    intent: List cash invoices
    question: How do I list cash invoices for a given month?
  - id: CashInvoice_Details
    intent: Get a cash invoice
    question: What are the details of one cash invoice?
  - id: CashInvoice_Delete
    intent: Delete a cash invoice
    question: How do I delete a cash invoice?
  - id: CashInvoice_Create
    intent: Create a cash invoice (simple)
    question: How do I create a simple cash invoice?
  - id: CashInvoice_Create2
    intent: Create a cash invoice (inline)
    question: Can I create a cash invoice with inline items?
  - id: CashInvoice_Edit
    intent: Update a cash invoice (simple)
    question: How do I edit an existing simple cash invoice?
  - id: CashInvoice_Edit2
    intent: Update a cash invoice inline
    question: How do I change the items or totals of a cash invoice?
  - id: CashInvoice_ChangeStatusByKey
    intent: Change a cash invoice's status
    question: How do I change a cash invoice's status by its status key?
  phrasing_ops: 9
  slug: flowaccount-cashinvoice-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The CompanyCurrency API from FlowAccount — 2 operation(s) for companycurrency.
  name: FlowAccount CompanyCurrency API
  phrasing_intents:
  - id: CompanyCurrency_GetList
    intent: List currencies selected for multi-currency
    question: Which currencies has my company selected for multi-currency?
  - id: CompanyCurrency_GetCompanyCurrencies
    intent: List currencies available to my company
    question: What currencies can my company add to multi-currency?
  phrasing_ops: 2
  slug: flowaccount-companycurrency-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The Contact API from FlowAccount — 4 operation(s) for contact.
  name: FlowAccount Contact API
  phrasing_intents:
  - id: Contact_Search
    intent: Search contacts
    question: How do I look up a contact by name in FlowAccount?
  - id: Contact_GetContactList
    intent: List contacts
    question: What contacts are in my FlowAccount contact list?
  - id: Contact_Create
    intent: Create a contact
    question: How do I add a new customer or vendor to FlowAccount?
  - id: Contact_GetContactList2
    intent: Get a contact by ID
    question: How do I look up one contact by its ID?
  - id: Contact_Update
    intent: Update a contact
    question: How do I change an existing customer's email or bank details?
  - id: Contact_RemoveContact
    intent: Delete a contact
    question: How do I remove a customer or vendor from FlowAccount?
  - id: Contact_UploadContactQRCode
    intent: Upload a contact's QR code
    question: How do I upload a QR code for a contact?
  phrasing_ops: 7
  slug: flowaccount-contact-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The DebitNote API from FlowAccount — 9 operation(s) for debitnote.
  name: FlowAccount DebitNote API
  phrasing_intents:
  - id: DebitNote_GetCumulativeDocumentReferenceList
    intent: List cumulative debit note reference numbers
    question: What cumulative reference numbers are used for debit notes in a culture?
  - id: DebitNote_Index
    intent: List debit notes
    question: Which debit notes have been issued in a given month?
  - id: DebitNote_Details
    intent: Get a debit note
    question: What are the details of a specific debit note?
  - id: DebitNote_Delete
    intent: Delete a debit note
    question: How do I delete a debit note?
  - id: DebitNote_Create
    intent: Create a debit note with simple document
    question: How do I create a debit note with simple document fields?
  - id: DebitNote_Create2
    intent: Create a debit note with inline document
    question: Can I create a debit note using inline document fields?
  - id: DebitNote_Edit
    intent: Update a debit note with simple document
    question: How do I edit an existing debit note using simple document fields?
  - id: DebitNote_Edit2
    intent: Update a debit note with inline document
    question: Can I edit an existing debit note using inline document fields?
  phrasing_ops: 10
  slug: flowaccount-debitnote-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The Employee API from FlowAccount — 3 operation(s) for employee.
  name: FlowAccount Employee API
  phrasing_intents:
  - id: Employee_GetById
    intent: Get an employee by ID
    question: Can I look up one employee's record by their ID?
  - id: Employee_Remove
    intent: Delete an employee
    question: How do I remove an employee record?
  - id: Employee_GetList
    intent: List employees
    question: Which employees are on my payroll?
  - id: Employee_Create
    intent: Create an employee
    question: How do I add a new employee?
  - id: Employee_Edit
    intent: Update an employee
    question: How do I change an employee's salary or bank account?
  - id: Employee_Count
    intent: Count employees
    question: How many employees do I have?
  phrasing_ops: 6
  slug: flowaccount-employee-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The Expense API from FlowAccount — 12 operation(s) for expense.
  name: FlowAccount Expense API
  phrasing_intents:
  - id: Expense_GetBusinessCategories
    intent: List business expense categories
    question: Which business expense categories are available in a given culture?
  - id: Expense_GetChartOfAccounts
    intent: List the accounting chart of accounts
    question: What chart of accounts is available for a culture?
  - id: Expense_GetBusinessCategoriesWithoutAsset
    intent: List business categories excluding asset accounts
    question: Can I get business expense categories that are not asset accounts?
  - id: Expense_GetChartOfAccountsWithoutAsset
    intent: List accounting chart excluding asset accounts
    question: Can I get the accounting chart without asset accounts?
  - id: Expense_Index
    intent: Search or list expense documents
    question: How do I find expense documents from a given month?
  - id: Expense_Details
    intent: Get an expense document
    question: How do I view the details of one expense document?
  - id: Expense_Delete
    intent: Delete an expense document
    question: How do I delete an expense document?
  - id: Expense_Create
    intent: Create an expense document with simple fields
    question: How do I create an expense document with simple fields?
  phrasing_ops: 13
  slug: flowaccount-expense-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The Products API from FlowAccount — 3 operation(s) for products.
  name: FlowAccount Products API
  phrasing_intents:
  - id: Products_Search
    intent: Search products
    question: How do I search products by name in a given culture?
  - id: Products_GetList
    intent: List products
    question: What products are available in a culture?
  - id: Products_Create
    intent: Create a product
    question: How do I add a new product with a barcode and price?
  - id: Products_GetById
    intent: Get a product
    question: How do I look up one product by ID?
  - id: Products_Update
    intent: Update a product
    question: How do I change a product's price or barcode?
  - id: Products_Remove
    intent: Delete a product
    question: How do I delete a product from the catalog?
  phrasing_ops: 6
  slug: flowaccount-products-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The ProductUnit API from FlowAccount — 2 operation(s) for productunit.
  name: FlowAccount ProductUnit API
  phrasing_intents:
  - id: ProductUnit_GetProductUnitList
    intent: List product units
    question: What units are defined for my products?
  - id: ProductUnit_CreateProductUnit
    intent: Create a product unit
    question: How do I define a new unit of measure for products?
  - id: ProductUnit_UpdateProductUnit
    intent: Update or delete a product unit
    question: How do I rename a unit of measure in a product?
  - id: ProductUnit_DeleteProductUnit
    intent: Delete a product unit
    question: How do I remove a product unit?
  phrasing_ops: 4
  slug: flowaccount-productunit-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The Purchase API from FlowAccount — 8 operation(s) for purchase.
  name: FlowAccount Purchase API
  phrasing_intents:
  - id: Purchase_Index
    intent: List purchase invoices
    question: How do I list purchase invoices for a given month?
  - id: Purchase_Details
    intent: Get a purchase invoice
    question: How do I see the line items on a purchase invoice?
  - id: Purchase_Delete
    intent: Delete a purchase invoice
    question: How do I delete a purchase invoice?
  - id: Purchase_Create
    intent: Create a purchase invoice with simple document
    question: How do I create a purchase invoice with simple document?
  - id: Purchase_Create2
    intent: Create a purchase invoice with inline document
    question: Can I create a purchase invoice with inline line items?
  - id: Purchase_Edit
    intent: Update a purchase invoice with simple document
    question: How do I change the line items on a purchase invoice created with simple document?
  - id: Purchase_Edit2
    intent: Update a purchase invoice with inline document
    question: Can I edit the line items on a purchase invoice created with inline document?
  - id: Purchase_ChangeStatusByKey
    intent: Change a purchase invoice's status by key
    question: How do I approve a purchase invoice by its status key?
  phrasing_ops: 9
  slug: flowaccount-purchase-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The Quotation API from FlowAccount — 10 operation(s) for quotation.
  name: FlowAccount Quotation API
  phrasing_intents:
  - id: Quotation_CreatePartialManualPayall
    intent: Pay a partial amount on a quotation manually
    question: How do I collect a partial payment on a quotation without closing it?
  - id: Quotation_PartialManualCancel
    intent: Cancel a partial manual payment on a quotation
    question: How do I cancel a partial manual payment I already collected on a quotation?
  - id: Quotation_Index
    intent: List quotations in a culture
    question: Which quotations exist in a given culture?
  - id: Quotation_Details
    intent: Get a quotation's details
    question: What are the details of a specific quotation?
  - id: Quotation_Delete
    intent: Delete a quotation
    question: How do I delete a quotation?
  - id: Quotation_Create
    intent: Create a quotation with simple document fields
    question: How do I create a quotation from a simple document?
  - id: Quotation_Create2
    intent: Create a quotation with inline document fields
    question: How do I create a quotation using the inline document format?
  - id: Quotation_Edit
    intent: Update a quotation with simple document fields
    question: How do I edit an existing quotation using simple document fields?
  phrasing_ops: 11
  slug: flowaccount-quotation-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The Receipt API from FlowAccount — 10 operation(s) for receipt.
  name: FlowAccount Receipt API
  phrasing_intents:
  - id: Receipt_GetBusinessCategories
    intent: List business receipt categories
    question: What business categories can I use for receipts?
  - id: Receipt_GetChartOfAccounts
    intent: List accounting receipt categories
    question: What accounting categories can I use for receipts?
  - id: Receipt_Index
    intent: Search receipts
    question: How do I find receipts issued in a given month?
  - id: Receipt_Details
    intent: Get a receipt
    question: How do I view the line items on a receipt?
  - id: Receipt_Delete
    intent: Delete a receipt
    question: How do I delete a receipt?
  - id: Receipt_Create
    intent: Create a simple receipt
    question: How do I create a simple receipt with a contact and total?
  - id: Receipt_Create2
    intent: Create an inline receipt
    question: How do I create a receipt with inline VAT and discount lines?
  - id: Receipt_Edit
    intent: Update a simple receipt
    question: How do I change the total on an existing simple receipt?
  phrasing_ops: 11
  slug: flowaccount-receipt-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The ReceivableInvoice API from FlowAccount — 8 operation(s) for receivableinvoice.
  name: FlowAccount ReceivableInvoice API
  phrasing_intents:
  - id: ReceivableInvoice_Index
    intent: List receivable invoices
    question: How do I list all receivable invoices for a customer?
  - id: ReceivableInvoice_Details
    intent: Get a receivable invoice
    question: What are the details of one receivable invoice?
  - id: ReceivableInvoice_Delete
    intent: Delete a receivable invoice
    question: How do I delete a customer invoice?
  - id: ReceivableInvoice_Create
    intent: Create a receivable invoice
    question: How do I create a new customer invoice?
  - id: ReceivableInvoice_Create2
    intent: Create an invoice with inline items
    question: Can I create an invoice where line items are sent inline instead of as a separate record?
  - id: ReceivableInvoice_Edit
    intent: Update a receivable invoice
    question: How do I change the amount or due date on an existing invoice?
  - id: ReceivableInvoice_Edit2
    intent: Update an invoice with inline items
    question: Can I edit an invoice whose line items are sent inline?
  - id: ReceivableInvoice_ChangeStatusByKey
    intent: Change an invoice's status by key
    question: How do I mark an invoice as paid or void by its status key?
  phrasing_ops: 9
  slug: flowaccount-receivableinvoice-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The TaxInvoice API from FlowAccount — 9 operation(s) for taxinvoice.
  name: FlowAccount TaxInvoice API
  phrasing_intents:
  - id: TaxInvoice_GetCumulativeDocumentReferenceList
    intent: Get cumulative tax invoice references
    question: What cumulative document references exist for a culture?
  - id: TaxInvoice_Index
    intent: Search tax invoices
    question: How do I find tax invoices issued in a given month?
  - id: TaxInvoice_Details
    intent: Get a tax invoice
    question: What are the details of one tax invoice?
  - id: TaxInvoice_Delete
    intent: Delete a tax invoice
    question: How do I delete a tax invoice?
  - id: TaxInvoice_Create
    intent: Create a tax invoice with simple document
    question: How do I create a tax invoice from a simple document?
  - id: TaxInvoice_Create2
    intent: Create a tax invoice with inline document
    question: Can I create a tax invoice using the inline document format?
  - id: TaxInvoice_Edit
    intent: Update a tax invoice with simple document
    question: How do I edit an existing tax invoice using the simple document format?
  - id: TaxInvoice_Edit2
    intent: Update a tax invoice inline
    question: Can I edit the contact and totals of a tax invoice with an inline update?
  phrasing_ops: 10
  slug: flowaccount-taxinvoice-api
- baseURL: https://openapi.flowaccount.com/v3-alpha
  baseurl_source: declared
  description: The Purchase Order API from FlowAccount — 8 operation(s) for purchase order.
  name: FlowAccount Purchase Order API
  phrasing_intents:
  - id: PurchaseOrder_Index
    intent: List purchase orders
    question: How do I list purchase orders in a culture?
  - id: PurchaseOrder_Details
    intent: Get a purchase order
    question: How do I view one purchase order?
  - id: PurchaseOrder_Delete
    intent: Delete a purchase order
    question: How do I delete a purchase order?
  - id: PurchaseOrder_Create
    intent: Create a purchase order with simple lines
    question: How do I create a purchase order from a simple list of items?
  - id: PurchaseOrder_Create2
    intent: Create a purchase order with inline totals
    question: Can I create a purchase order where total and lines are calculated inline?
  - id: PurchaseOrder_Edit
    intent: Edit a purchase order with simple lines
    question: How do I change a purchase order I already created with simple lines?
  - id: PurchaseOrder_Edit2
    intent: Edit a purchase order with inline totals
    question: Can I change an existing inline purchase order's totals?
  - id: PurchaseOrder_ChangeStatusByKey
    intent: Change a purchase order's status by key
    question: How do I change a purchase order's status using its status key?
  phrasing_ops: 9
  slug: flowaccount-purchase-order-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Authentication API from FlowAccount, for authentication.
  name: FlowAccount Authentication API
  slug: flowaccount-authentication-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Bank Channel API from FlowAccount, for bank channel.
  name: FlowAccount Bank Channel API
  slug: flowaccount-bank-channel-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Billing Notes API from FlowAccount, for billing notes.
  name: FlowAccount Billing Notes API
  slug: flowaccount-billing-notes-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Business Infomation API from FlowAccount, for business infomation.
  name: FlowAccount Business Infomation API
  slug: flowaccount-business-infomation-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Cash Invoice API from FlowAccount, for cash invoice.
  name: FlowAccount Cash Invoice API
  slug: flowaccount-cash-invoice-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Chart Of Accounts API from FlowAccount, for chart of accounts.
  name: FlowAccount Chart Of Accounts API
  slug: flowaccount-chart-of-accounts-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Contacts API from FlowAccount, for contacts.
  name: FlowAccount Contacts API
  slug: flowaccount-contacts-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Expenses API from FlowAccount, for expenses.
  name: FlowAccount Expenses API
  slug: flowaccount-expenses-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Journal Entry API from FlowAccount, for journal entry.
  name: FlowAccount Journal Entry API
  slug: flowaccount-journal-entry-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Product Master API from FlowAccount, for product master.
  name: FlowAccount Product Master API
  slug: flowaccount-product-master-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Quotations API from FlowAccount, for quotations.
  name: FlowAccount Quotations API
  slug: flowaccount-quotations-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Receiving Inventory API from FlowAccount, for receiving inventory.
  name: FlowAccount Receiving Inventory API
  slug: flowaccount-receiving-inventory-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Tax Invoice API from FlowAccount, for tax invoice.
  name: FlowAccount Tax Invoice API
  slug: flowaccount-tax-invoice-api
- baseURL: https://openapi.flowaccount.com/v1
  baseurl_source: declared
  description: The Withholding Tax API from FlowAccount, for withholding tax.
  name: FlowAccount Withholding Tax API
  slug: flowaccount-withholding-tax-api
- baseURL: https://openapi.flowaccount.com/sandbox
  baseurl_source: declared
  description: The Batch Import API from FlowAccount, for batch import.
  name: FlowAccount Batch Import API
  phrasing_intents:
  - id: BatchImport_GenerateBacthIdMetadata
    intent: Get batch import metadata for a file
    question: How do I get the metadata for a batch import file before uploading?
  - id: BatchImport_QueryBatchHistory
    intent: List batch import history
    question: What batch imports have been run in a culture?
  - id: BatchImport_QueryBatch
    intent: Check a cash invoice batch
    question: Is my cash invoice batch done importing?
  - id: BatchImport_RetrySimpleDocuments
    intent: Retry simple documents in a batch
    question: How do I retry documents that failed in a batch import?
  - id: BatchImport_MarkViewed
    intent: Mark a batch as viewed in notifications
    question: How do I mark a batch import as viewed?
  - id: BatchImport_GetPresign
    intent: Get a presigned URL to upload simple documents
    question: How do I upload simple documents to a batch?
  - id: BatchImport_GetOrgingalFile
    intent: Download the original batch import file
    question: How do I download the original file a batch was imported from?
  - id: BatchImport_GetBatchS3Data
    intent: Get batch data from storage
    question: How do I read the data stored for a batch?
  phrasing_ops: 11
  slug: flowaccount-batch-import-api
- baseURL: https://openapi.flowaccount.com/sandbox
  baseurl_source: declared
  description: The Credit Note API from FlowAccount, for credit note.
  name: FlowAccount Credit Note API
  phrasing_intents:
  - id: CreditNote_GetCumulativeDocumentReferenceList
    intent: List cumulative credit note references
    question: What cumulative credit note reference numbers exist for a culture?
  - id: CreditNote_Index
    intent: List credit notes
    question: How do I list credit notes for a year and month?
  - id: CreditNote_Details
    intent: Get a credit note
    question: What are the details of one credit note?
  - id: CreditNote_Delete
    intent: Delete a credit note
    question: How do I delete a credit note?
  - id: CreditNote_Create
    intent: Create a credit note (simple format)
    question: How do I create a credit note with simple line items?
  - id: CreditNote_Create2
    intent: Create a credit note (inline format)
    question: Can I create a credit note with inline line items and totals?
  - id: CreditNote_Edit
    intent: Update a credit note (simple format)
    question: How do I edit an existing credit note with simple items?
  - id: CreditNote_Edit2
    intent: Update a credit note (inline format)
    question: Can I edit an existing credit note with inline items?
  phrasing_ops: 10
  slug: flowaccount-credit-note-api
- baseURL: https://openapi.flowaccount.com/sandbox
  baseurl_source: declared
  description: The Product Category API from FlowAccount, for product category.
  name: FlowAccount Product Category API
  phrasing_intents:
  - id: ProductCategory_GetProductCategory
    intent: List product categories in a culture
    question: What product categories exist in a given language culture?
  - id: ProductCategory_CreateProductCategory
    intent: Create a product category
    question: How do I add a new product category?
  - id: ProductCategory_UpdateProductCategory
    intent: Update a product category
    question: How do I rename an existing product category?
  - id: ProductCategory_DeleteProductCategory
    intent: Delete a product category
    question: How do I delete a product category?
  phrasing_ops: 4
  slug: flowaccount-product-category-api
- baseURL: https://openapi.flowaccount.com/sandbox
  baseurl_source: declared
  description: The Product Inventory API from FlowAccount, for product inventory.
  name: FlowAccount Product Inventory API
  phrasing_intents:
  - id: ProductInventory_GetList
    intent: List product inventory for a warehouse
    question: How do I see the stock levels for one warehouse?
  - id: ProductInventory_DeleteProductInventory
    intent: Delete a product inventory record
    question: How do I remove a stock record from a warehouse?
  - id: ProductInventory_Adjust
    intent: Adjust product inventory
    question: How do I record a stock adjustment?
  phrasing_ops: 3
  slug: flowaccount-product-inventory-api
artifact_total: 114
asyncapis:
- description: ''
  name: Flowaccount Webhooks
  slug: flowaccount-webhooks
collections:
- collection_type: open
  name: FlowAccount Open BatchImport API
  slug: open-flowaccount-batchimport-api
- collection_type: open
  name: FlowAccount Open BatchImport BillingNote API
  slug: open-flowaccount-billingnote-api
- collection_type: open
  name: FlowAccount Open BatchImport CashInvoice API
  slug: open-flowaccount-cashinvoice-api
- collection_type: open
  name: FlowAccount Open BatchImport CompanyCurrency API
  slug: open-flowaccount-companycurrency-api
- collection_type: open
  name: FlowAccount Open BatchImport Contact API
  slug: open-flowaccount-contact-api
- collection_type: open
  name: FlowAccount Open BatchImport CreditNote API
  slug: open-flowaccount-creditnote-api
- collection_type: open
  name: FlowAccount Open BatchImport DebitNote API
  slug: open-flowaccount-debitnote-api
- collection_type: open
  name: FlowAccount Open BatchImport Employee API
  slug: open-flowaccount-employee-api
- collection_type: open
  name: FlowAccount Open BatchImport Expense API
  slug: open-flowaccount-expense-api
- collection_type: open
  name: FlowAccount Open BatchImport ProductCategory API
  slug: open-flowaccount-productcategory-api
- collection_type: open
  name: FlowAccount Open BatchImport ProductInventory API
  slug: open-flowaccount-productinventory-api
- collection_type: open
  name: FlowAccount Open BatchImport Products API
  slug: open-flowaccount-products-api
- collection_type: open
  name: FlowAccount Open BatchImport ProductUnit API
  slug: open-flowaccount-productunit-api
- collection_type: open
  name: FlowAccount Open BatchImport Purchase API
  slug: open-flowaccount-purchase-api
- collection_type: open
  name: FlowAccount Open BatchImport PurchaseOrder API
  slug: open-flowaccount-purchaseorder-api
- collection_type: open
  name: FlowAccount Open BatchImport Quotation API
  slug: open-flowaccount-quotation-api
- collection_type: open
  name: FlowAccount Open BatchImport Receipt API
  slug: open-flowaccount-receipt-api
- collection_type: open
  name: FlowAccount Open BatchImport ReceivableInvoice API
  slug: open-flowaccount-receivableinvoice-api
- collection_type: open
  name: FlowAccount Open BatchImport TaxInvoice API
  slug: open-flowaccount-taxinvoice-api
common:
- group: commercial
  href: https://artifacts.apis.io/flowaccount/finops/flowaccount-finops.yml
  title: ''
  type: FinOps
  url: finops/flowaccount-finops.yml
- group: design
  href: https://artifacts.apis.io/flowaccount/rules/flowaccount-rules.yml
  title: ''
  type: Spectral
  url: rules/flowaccount-rules.yml
- group: design
  href: https://artifacts.apis.io/flowaccount/json-ld/flowaccount-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flowaccount-context.jsonld
- group: design
  href: https://artifacts.apis.io/flowaccount/vocabulary/flowaccount-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowaccount-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flowaccount/errors/flowaccount-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flowaccount-problem-types.yml
- group: other
  href: https://artifacts.apis.io/flowaccount/hosts/flowaccount-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowaccount-hosts.yml
- group: build
  href: https://artifacts.apis.io/flowaccount/integrations/flowaccount-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flowaccount-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flowaccount/vendors/flowaccount-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowaccount-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.flowaccount.com/api-reference
- group: commercial
  href: https://artifacts.apis.io/flowaccount/plans/flowaccount-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowaccount-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://flowaccount.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/flowaccount/capabilities/flowaccount-capability-edges.yml
  title: FlowAccount Business Capability Map
  type: CapabilityMap
  url: capabilities/flowaccount-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/flowaccount/overlays/flowaccount-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flowaccount-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://flowaccount.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.flowaccount.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.flowaccount.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://form.flowaccount.com/request-openapi
- group: start
  title: ''
  type: SignUp
  url: https://auth.flowaccount.com/th/Account/Register
- group: start
  title: ''
  type: Login
  url: https://auth.flowaccount.com
- group: commercial
  title: ''
  type: Pricing
  url: https://flowaccount.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://flowaccount.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://flowaccount.com/help-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowaccount.com/term-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowaccount.com/privacy-statement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flowaccount
- group: operate
  title: ''
  type: StatusPage
  url: https://flowaccount.statuspage.io
- group: design
  href: https://artifacts.apis.io/flowaccount/lifecycle/flowaccount-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flowaccount-lifecycle.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.flowaccount.com/
- group: build
  href: https://artifacts.apis.io/flowaccount/packages/flowaccount-packages.yml
  title: ''
  type: Packages
  url: packages/flowaccount-packages.yml
- group: build
  href: https://artifacts.apis.io/flowaccount/packages/flowaccount-packages.yml
  title: ''
  type: SDKs
  url: packages/flowaccount-packages.yml
- group: agent
  href: https://artifacts.apis.io/flowaccount/mcp/flowaccount-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/flowaccount-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flowaccount/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/flowaccount/agentic-access/flowaccount-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flowaccount-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flowaccount/authentication/flowaccount-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowaccount-authentication.yml
- group: agent
  href: https://artifacts.apis.io/flowaccount/llms/flowaccount-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowaccount-llms.txt
- group: auth
  href: https://artifacts.apis.io/flowaccount/security/flowaccount-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowaccount-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flowaccount/security/flowaccount-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flowaccount-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowaccount/security/flowaccount-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flowaccount-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/flowaccount/terms/flowaccount-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flowaccount-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flowaccount/privacy/flowaccount-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flowaccount-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flowaccount/eligibility/flowaccount-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flowaccount-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flowaccount/ai-preferences/flowaccount-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flowaccount-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flowaccount/data-license/flowaccount-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flowaccount-data-license.yml
created: '2026-07-17'
description: FlowAccount is a Thai cloud accounting platform serving 130,000+ SMEs, 17,000+ accountants and admins, and 5,900+ accounting firms. Its products cover online accounting (quotations, invoices, tax invoices, receipts, expenses), MobilePOS point-of-sale, Payroll with bank integration, and AutoKey document capture. The FlowAccount Open API is an OAuth 2.0 (client-credentials) REST API of 153 operations across sandbox and production environments, letting integrations create and manage sales/purchase documents, contacts, and products, receive webhook event callbacks, and sync POS transactions. First-party SDKs are published for JavaScript/TypeScript, Java, PHP, .NET, and Go.
finops:
- has_sources: true
  method: derived
  name: FlowAccount Finops
  primary_unit: แพ็กเกจ
  service_category: ''
  slug: flowaccount-finops
  template: false
image: https://flowaccountcdn.com/favicon/landing/FlowAccount.png
json_schemas:
- name: AllBankAccountResponse
  property_count: 4
  slug: flowaccount-all-bank-account-response
- name: AllBankChequeResponse
  property_count: 4
  slug: flowaccount-all-bank-cheque-response
- name: AllCreditCardResponse
  property_count: 4
  slug: flowaccount-all-credit-card-response
- name: AllExpenseDocumentResponse
  property_count: 4
  slug: flowaccount-all-expense-document-response
- name: AllOtherChannelsResponse
  property_count: 4
  slug: flowaccount-all-other-channels-response
- name: AllPettyCashResponse
  property_count: 4
  slug: flowaccount-all-petty-cash-response
- name: AllWithholidingTaxDocumentResponse
  property_count: 4
  slug: flowaccount-all-withholiding-tax-document-response
- name: APIResponseOfBoolean
  property_count: 4
  slug: flowaccount-apiresponse-of-boolean
- name: APIResponseOfISimpleListResultOfIProductResult
  property_count: 4
  slug: flowaccount-apiresponse-of-isimple-list-result-of-iproduct-result
- name: AttachmentBase64Response
  property_count: 4
  slug: flowaccount-attachment-base64-response
- name: AttachmentResponse
  property_count: 4
  slug: flowaccount-attachment-response
- name: AuthenResponse
  property_count: 5
  slug: flowaccount-authen-response
- name: BankAccountResponse
  property_count: 4
  slug: flowaccount-bank-account-response
- name: BatchHistory
  property_count: 1
  slug: flowaccount-batch-history
- name: BatchImportMetadata
  property_count: 15
  slug: flowaccount-batch-import-metadata
- name: BatchImportPayload
  property_count: 4
  slug: flowaccount-batch-import-payload
- name: BatchImportRetry
  property_count: 2
  slug: flowaccount-batch-import-retry
- name: BatchStatus
  property_count: 2
  slug: flowaccount-batch-status
- name: BusinessCategory
  property_count: 4
  slug: flowaccount-business-category
- name: CompanyInfoResponse
  property_count: 4
  slug: flowaccount-company-info-response
- name: ContactResponse
  property_count: 4
  slug: flowaccount-contact-response
- name: ContactResult
  property_count: 32
  slug: flowaccount-contact-result
- name: CustomTemplate
  property_count: 9
  slug: flowaccount-custom-template
- name: DeleteResponse
  property_count: 4
  slug: flowaccount-delete-response
- name: DocumentList
  property_count: 4
  slug: flowaccount-document-list
- name: DocumentResponse
  property_count: 4
  slug: flowaccount-document-response
- name: DocumentsRemarkResponse
  property_count: 4
  slug: flowaccount-documents-remark-response
- name: EmployeeModel
  property_count: 69
  slug: flowaccount-employee-model
- name: ExpenseDocumentResponse
  property_count: 4
  slug: flowaccount-expense-document-response
- name: ExpenseInlineDocumentResponse
  property_count: 4
  slug: flowaccount-expense-inline-document-response
- name: ExpenseSimpleDocumentResponse
  property_count: 4
  slug: flowaccount-expense-simple-document-response
- name: GetDocumentResponse
  property_count: 4
  slug: flowaccount-get-document-response
- name: InlineDocumentResponse
  property_count: 4
  slug: flowaccount-inline-document-response
- name: InlineDocument
  property_count: 46
  slug: flowaccount-inline-document
- name: JournalEntryRequest
  property_count: 9
  slug: flowaccount-journal-entry-request
- name: ListOfProductMasterResponse
  property_count: 4
  slug: flowaccount-list-of-product-master-response
- name: MessageSent
  property_count: 2
  slug: flowaccount-message-sent
- name: PaymentModel
  property_count: 38
  slug: flowaccount-payment-model
- name: PayrollQuery
  property_count: 26
  slug: flowaccount-payroll-query
- name: ProductCategory
  property_count: 5
  slug: flowaccount-product-category
- name: ProductMasterResponse
  property_count: 4
  slug: flowaccount-product-master-response
- name: ProductResult
  property_count: 38
  slug: flowaccount-product-result
- name: ProductUnit
  property_count: 4
  slug: flowaccount-product-unit
- name: SendEmailResponse
  property_count: 4
  slug: flowaccount-send-email-response
- name: ShareDocumentResponse
  property_count: 4
  slug: flowaccount-share-document-response
- name: SimpleDocumentResponse
  property_count: 4
  slug: flowaccount-simple-document-response
- name: SimpleDocument
  property_count: 42
  slug: flowaccount-simple-document
- name: StockCard
  property_count: 26
  slug: flowaccount-stock-card
- name: WithholidingTaxDocumentResponse
  property_count: 4
  slug: flowaccount-withholiding-tax-document-response
jsonld:
- class_count: 120
  name: Flowaccount Context
  property_count: 660
  slug: flowaccount-context
layout: provider
modified: '2026-10-06'
name: FlowAccount
nav: Providers
network: true
overview: 'FlowAccount publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including BillingNote API, CashInvoice API, CompanyCurrency API, and 30 more. Tagged areas include Company, Accounting, Invoicing, Payroll, and Point-of-Sale.


  The FlowAccount catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FlowAccount''s developer surface includes API reference, documentation, getting-started guide, signup flow, pricing, engineering blog, support, and 36 more developer resources.'
plans:
- name: FlowAccount Plans Pricing
  plan_count: 6
  slug: flowaccount-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: FlowAccount API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 9
  slug: flowaccount-rules
scopes:
- name: FlowAccount Scopes
  scope_count: 1
  slug: flowaccount-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.29
      facet: regulatory
      mean: 18.8
      score: 40.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 64.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.21
  coverage:
    artifact_dirs: 47
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 68.2
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 69.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/flowaccount/flowaccount-2026-07-25T214832.png
security:
- kind: authentication
  name: FlowAccount Authentication
  slug: flowaccount-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: FlowAccount Domain Security
  slug: flowaccount-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FlowAccount Vulnerability Disclosure
  slug: flowaccount-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: record-a-cash-sale-and-receive-payment
  slug: flowaccount-cash-sale-and-payment
  url: https://artifacts.apis.io/flowaccount/skills/flowaccount-cash-sale-and-payment.md
- name: create-a-contact-and-issue-a-quotation
  slug: flowaccount-create-contact-and-quote
  url: https://artifacts.apis.io/flowaccount/skills/flowaccount-create-contact-and-quote.md
- name: manage-products-and-inventory
  slug: flowaccount-manage-products
  url: https://artifacts.apis.io/flowaccount/skills/flowaccount-manage-products.md
slug: flowaccount
tags:
- Company
- Accounting
- Invoicing
- Payroll
- Point-of-Sale
- Small Business
- Finance
- Tax
- Thailand
- Bookkeeping
website: https://flowaccount.com
---
