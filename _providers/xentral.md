---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Account configurations
  name: Xentral Account API
  phrasing_intents:
  - id: account.list.v1
    intent: List ledger accounts
    question: Which ledger accounts exist in my Xentral ERP?
  - id: account.create.v1
    intent: Create a ledger account
    question: How do I add a new bank or expense account to the chart of accounts?
  - id: account.get.v1
    intent: Get a ledger account
    question: What are the details of one ledger account?
  - id: account.update.v1
    intent: Update a ledger account
    question: Can I rename or renumber an existing ledger account?
  - id: account.delete.v1
    intent: Delete a ledger account
    question: How do I remove an account from the chart of accounts?
  phrasing_ops: 5
  slug: xentral-account-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Accounting Export endpoints
  name: Xentral Accounting Export API
  phrasing_intents:
  - id: accounting.datev.csvExport.invoicesAndCreditNotes
    intent: Export invoices and credit notes as a DATEV CSV
    question: How do I export my invoices and credit notes as a DATEV CSV file?
  - id: accounting.datev.csvExport.liabilities
    intent: Export liabilities as a DATEV CSV
    question: Can I export my liabilities as a DATEV CSV file?
  - id: accounting.datev.csvExport.accountTransactions
    intent: Export account transactions as a DATEV CSV
    question: How do I export a customer's account transactions as a DATEV CSV?
  - id: accounting.datev.xmlExport.invoices
    intent: Export invoices as a DATEV XML file
    question: Can I export my invoices as a DATEV XML file?
  - id: accounting.datev.xmlExport.creditNotes
    intent: Export credit notes as a DATEV XML file
    question: How do I export credit notes as a DATEV XML file?
  - id: accounting.datev.xmlExport.liabilities
    intent: Export liabilities as a DATEV XML file
    question: Can I export my liabilities as a DATEV XML file?
  - id: accounting.datev.download.status
    intent: Check an accounting export download
    question: Has my accounting export finished?
  - id: accounting.datev.download
    intent: Download an accounting export file
    question: How do I download the generated accounting export file?
  phrasing_ops: 8
  slug: xentral-accounting-export-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: AuthPlatform represents the oauth login for Xentral
  name: Xentral AuthPlatform API
  phrasing_intents:
  - id: auth-platform.exchangeToken
    intent: Exchange a subject token for a platform access token
    question: How do I turn a subject token into an access token for the platform?
  phrasing_ops: 1
  slug: xentral-authplatform-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Create and manage collections for your reports.
  name: Xentral Collection API
  phrasing_intents:
  - id: analytics.collection.get
    intent: List report collections
    question: Which report collections exist in Xentral Analytics?
  - id: analytics.collection.create
    intent: Create a report collection
    question: How do I create a new collection for my analytics reports?
  - id: analytics.collection.list
    intent: View a report collection
    question: What are the details of one collection?
  - id: analytics.collection.update
    intent: Update a report collection
    question: How do I rename or edit an existing collection?
  - id: analytics.collection.delete
    intent: Delete a report collection
    question: How do I delete a collection I no longer use?
  phrasing_ops: 5
  slug: xentral-collection-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Create collective bills
  name: Xentral Collective Bill API
  phrasing_intents:
  - id: CollectiveBill.create
    intent: Create a collective bill
    question: How do I create a collective bill for a group of customers?
  phrasing_ops: 1
  slug: xentral-collective-bill-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Get information about your current current and monthly credits regarding Report usage.
  name: Xentral Credit API
  phrasing_intents:
  - id: analytics.credit.get
    intent: Get credit usage analytics
    question: How much credit have I used in the Report module?
  phrasing_ops: 1
  slug: xentral-credit-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: A credit note is a document you send to your customer to correct a mistake on an order or an invoice, or to refund an amount paid for products or services.
  name: Xentral Credit Note API
  phrasing_intents:
  - id: creditNote.create
    intent: Create a credit note (v1)
    question: How do I issue a credit note for a returned invoice?
  - id: creditNote.list
    intent: List credit notes (v1)
    question: Which credit notes have been issued in my Xentral account?
  - id: creditNote.view
    intent: View a credit note (v1)
    question: What are the details of a specific credit note?
  - id: creditNote.update
    intent: Update a credit note (v1)
    question: Can I change the billing address on an existing credit note?
  - id: creditNote.send
    intent: Send a credit note (v1)
    question: How do I email a credit note to a customer?
  - id: creditNote.balance
    intent: View a credit note's balance (v1)
    question: How much of a credit note has been paid?
  - id: creditNote.documents.view
    intent: View documents attached to a credit note (v1)
    question: Which documents are attached to a credit note?
  - id: GET::api-v3-creditnotes
    intent: List credit notes (v3)
    question: Can I search credit notes by document number in v3?
  phrasing_ops: 24
  slug: xentral-credit-note-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Credit Note resource tags management.
  name: Xentral Credit Note Tag API
  phrasing_intents:
  - id: creditNoteTag.list
    intent: List credit notes tags
    question: What tags are used on credit notes?
  phrasing_ops: 1
  slug: xentral-credit-note-tag-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Represents the address associated with a specific customer, including details such as location, contact information, and address type.
  name: Xentral Customer Address API
  phrasing_intents:
  - id: customer.address.create.v2
    intent: Add an address to a customer
    question: How do I add a new address to a customer?
  - id: customer.address.list.v2
    intent: List a customer's addresses
    question: What addresses belong to a customer, including billing and delivery?
  - id: customer.address.view.v2
    intent: View a customer address
    question: What are the details of one address on a customer?
  - id: customer.address.update.v2
    intent: Update a customer address
    question: Can I change an existing address on a customer?
  - id: customer.address.delete.v2
    intent: Delete a customer address
    question: How do I remove a delivery address from a customer?
  phrasing_ops: 5
  slug: xentral-customer-address-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Customer represents an information related to company, or individual person.
  name: Xentral Customer API
  phrasing_intents:
  - id: customer.delete
    intent: Delete a customer
    question: How do I delete a customer record?
  - id: customer.list.v2
    intent: List customers (v2)
    question: Which customers are in my account?
  - id: customer.create.v2
    intent: Create a customer (v2)
    question: How do I create a new customer with the v2 API?
  - id: customer.view.v2
    intent: View a customer (v2)
    question: What are the details of a customer?
  - id: customer.update.v2
    intent: Update a customer (v2)
    question: How do I update an existing customer with the v2 API?
  - id: GET::api-v3-customers
    intent: List customers (v3)
    question: How do I list customers with the v3 API?
  - id: POST::api-v3-customers
    intent: Create a customer
    question: How do I add a new customer with their billing address?
  - id: GET::api-v3-customers-customerid-contactpersons
    intent: List a customer's contact persons (v3)
    question: Who are the contact persons for a customer?
  phrasing_ops: 15
  slug: xentral-customer-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Contact person information related to a specific customer
  name: Xentral Customer - Contact Person API
  phrasing_intents:
  - id: customer.contactPerson.getList
    intent: List a customer's contact persons
    question: Who are the people listed as contacts for a customer?
  - id: customer.contactPerson.create
    intent: Add a contact person to a customer
    question: How do I add a new person as a contact for a customer?
  - id: customer.contactPerson.update
    intent: Update a contact person
    question: Can I change a contact person's position or department?
  - id: customer.contactPerson.delete
    intent: Delete a contact person
    question: How do I remove a contact person from a customer?
  - id: customer.contactPerson.get
    intent: View one contact person
    question: What details are stored for a single contact person?
  phrasing_ops: 5
  slug: xentral-customer-contact-person-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Customer Delivery Address
  name: Xentral Customer Delivery Address API
  phrasing_intents:
  - id: GET::api-v3-customers-customerid-deliveryaddresses
    intent: List a customer's delivery addresses
    question: What delivery addresses does a customer have?
  - id: POST::api-v3-customers-customerid-deliveryaddresses
    intent: Add a delivery address to a customer
    question: How do I add a new shipping address for a customer?
  - id: GET::api-v3-customers-customerid-deliveryaddresses-deliveryaddressid
    intent: View one delivery address
    question: What details are stored for a single delivery address?
  - id: DELETE::api-v3-customers-customerid-deliveryaddresses-deliveryaddressid
    intent: Delete a delivery address
    question: How do I remove a delivery address from a customer?
  - id: PATCH::api-v3-customers-customerid-deliveryaddresses-deliveryaddressid
    intent: Update a delivery address
    question: How do I change the phone number on an existing delivery address?
  phrasing_ops: 5
  slug: xentral-customer-delivery-address-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Delivery information.
  name: Xentral Delivery API
  phrasing_intents:
  - id: deliveries.list
    intent: List deliveries
    question: Which deliveries have been created in Xentral?
  - id: delivery.view
    intent: View a delivery
    question: What are the details of a delivery?
  - id: shipment.view
    intent: View a shipment
    question: Has my delivery arrived and what carrier was used?
  phrasing_ops: 3
  slug: xentral-delivery-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Delivery notes.
  name: Xentral Delivery Note API
  phrasing_intents:
  - id: deliveryNote.list
    intent: List delivery notes (v1)
    question: How do I list delivery notes with the v1 API?
  - id: deliveryNote.view
    intent: View a delivery note (v1)
    question: What are the details of one delivery note in the v1 API?
  - id: deliveryNote.deliveries.list
    intent: List deliveries on a delivery note (v1)
    question: Which deliveries are attached to a v1 delivery note?
  - id: deliveryNote.shipments.list
    intent: List the shipments on a delivery note
    question: Which shipments were packed and dispatched for this delivery note?
  - id: deliveryNote.positionsCustoms.update
    intent: Update customs data on delivery note positions (deprecated)
    question: Can I still update customs data on delivery note positions with the deprecated endpoint?
  - id: deliveryNotes.assignQualityControlAttributes
    intent: Assign quality control attributes to a delivery note
    question: How do I assign quality control attributes to a delivery note?
  - id: GET::api-v3-deliverynotes
    intent: List delivery notes (v3)
    question: How do I list delivery notes with the v3 API?
  - id: POST::api-v3-deliverynotes
    intent: Create a delivery note (v3)
    question: How do I create a delivery note with the v3 API?
  phrasing_ops: 25
  slug: xentral-delivery-note-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Delivery notes tags.
  name: Xentral Delivery Note Tag API
  phrasing_intents:
  - id: deliveryNoteTag.list
    intent: List delivery notes tags
    question: What tags exist for delivery notes?
  phrasing_ops: 1
  slug: xentral-delivery-note-tag-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Delivery Terms
  name: Xentral Delivery Terms API
  phrasing_intents:
  - id: DeliveryTerms.list
    intent: List delivery terms
    question: What delivery terms are set up in Xentral?
  phrasing_ops: 1
  slug: xentral-delivery-terms-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Get documentation about our data catalog, tables and columns.
  name: Xentral Documentation API
  phrasing_intents:
  - id: analytics.documentation.list
    intent: List report builder table documentation
    question: What tables can I query in the report builder?
  phrasing_ops: 1
  slug: xentral-documentation-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: EmailAccount
  name: Xentral EmailAccount API
  phrasing_intents:
  - id: PATCH::api-v3-emailaccounts-id-actions-sendemail
    intent: Send an email through an email account
    question: How do I send an email from a company email account?
  phrasing_ops: 1
  slug: xentral-emailaccount-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Employees
  name: Xentral Employee API
  phrasing_intents:
  - id: employee.list
    intent: List employees
    question: Who are the employees in our Xentral account?
  phrasing_ops: 1
  slug: xentral-employee-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: External shop references that are linked to a product.
  name: Xentral External Reference API
  phrasing_intents:
  - id: externalReference.list
    intent: List a product's external references
    question: Which external references are linked to a product?
  - id: externalReference.create
    intent: Create an external reference on a product
    question: How do I add a barcode reference to a product?
  - id: externalReference.updateMultiple
    intent: Update external references on a product
    question: Can I change the active state of several external references at once?
  - id: externalReference.deleteMultiple
    intent: Delete a product's external references
    question: Can I remove all external references from a product?
  phrasing_ops: 4
  slug: xentral-external-reference-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: All external shops that exists within Xentral
  name: Xentral External Reference Target API
  phrasing_intents:
  - id: externalReferenceTarget.list
    intent: List external reference targets
    question: Which external reference targets are configured in Xentral?
  phrasing_ops: 1
  slug: xentral-external-reference-target-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Get a business document file and its metadata.
  name: Xentral File API
  phrasing_intents:
  - id: files.list
    intent: List files attached to a document
    question: Which files are attached to an invoice or purchase order?
  - id: files.view
    intent: Get a file attached to a document
    question: How do I get the details of one file on a document?
  phrasing_ops: 2
  slug: xentral-file-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: General Ledger transactions
  name: Xentral General Ledger API
  phrasing_intents:
  - id: generalLedger.list
    intent: List general ledger entries
    question: How do I pull all general ledger entries?
  - id: generalLedger.listWithAggregatedDocument
    intent: List general ledger entries grouped by document
    question: Can I see the general ledger entries rolled up by document?
  - id: generalLedger.listWithAggregatedAccount
    intent: List general ledger entries grouped by account
    question: Can I see the general ledger entries per account?
  - id: generalLedger.listWithAggregatedLineItem
    intent: List general ledger entries grouped by line item
    question: Can I see the general ledger entries rolled up by line item?
  - id: generalLedger.get.v1
    intent: Get a general ledger entry
    question: How do I fetch one general ledger entry by ID?
  phrasing_ops: 5
  slug: xentral-general-ledger-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Goods Receipt for physical incoming goods.
  name: Xentral Goods Receipt API
  phrasing_intents:
  - id: purchaseOrder.goodsReceipt.create
    intent: Record goods received against a purchase order
    question: How do I record that goods arrived for a purchase order?
  - id: return.goodsReceipt.create
    intent: Record goods received back from a customer
    question: How do I record returned goods coming back into stock?
  phrasing_ops: 2
  slug: xentral-goods-receipt-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: An invoice is a commercial document issued by a seller to a buyer relating to a sale transaction and indicating the products, quantities, and agreed-upon prices for products or services the seller had
  name: Xentral Invoice API
  phrasing_intents:
  - id: invoice.create
    intent: Create an invoice from a sales order
    question: How do I turn a sales order into an invoice?
  - id: invoice.list
    intent: List invoices
    question: Which invoices have been issued in Xentral?
  - id: invoice.view
    intent: View an invoice
    question: What are the details of a specific invoice?
  - id: invoice.update
    intent: Update an invoice
    question: Can I change the customer or billing address on an invoice?
  - id: invoice.balance
    intent: View an invoice's balance
    question: How much is still owed on an invoice?
  - id: invoice.documents.view
    intent: List documents attached to an invoice
    question: Which documents are attached to an invoice?
  - id: invoice.createPositions
    intent: Add positions to an invoice
    question: How do I add line items to an invoice?
  - id: invoice.send
    intent: Send an invoice (legacy)
    question: Can I send an invoice by patching its send action in the older API?
  phrasing_ops: 29
  slug: xentral-invoice-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Invoice resource tags management.
  name: Xentral Invoice Tag API
  phrasing_intents:
  - id: invoiceTag.list
    intent: List invoice tags
    question: What invoice tags are set up in Xentral?
  phrasing_ops: 1
  slug: xentral-invoice-tag-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Returns a collection with all liabilities.
  name: Xentral Liability API
  phrasing_intents:
  - id: liability.create
    intent: Record a supplier invoice as a liability
    question: How do I record a supplier invoice as a liability?
  - id: liability.list
    intent: List supplier liabilities
    question: Which supplier invoices have I recorded as liabilities?
  - id: liability.create.recurring
    intent: Create a recurring liability
    question: Can I set up a recurring liability for a fixed amount each month?
  - id: liability.view
    intent: View a supplier liability
    question: What are the details of a specific supplier liability?
  - id: liability.actions.release
    intent: Release a liability
    question: How do I release a liability so it can't be changed?
  - id: liability.document.upload
    intent: Attach a file to a liability
    question: Can I upload an invoice file as a document on a liability?
  phrasing_ops: 6
  slug: xentral-liability-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Offer
  name: Xentral Offer API
  phrasing_intents:
  - id: GET::api-v3-offers
    intent: List offers
    question: Which offers have I created?
  - id: POST::api-v3-offers
    intent: Create an offer
    question: How do I create a new offer for a customer?
  - id: GET::api-v3-offers-id
    intent: View an offer
    question: What are the details of a specific offer?
  - id: DELETE::api-v3-offers-id
    intent: Delete a draft offer
    question: Can I delete an offer that hasn't been sent yet?
  - id: PATCH::api-v3-offers-id
    intent: Update a sales offer
    question: How do I change the validity date of an offer?
  - id: PATCH::api-v3-offers-id-actions-cancel
    intent: Cancel an offer
    question: How do I cancel an offer that was sent by mistake?
  - id: PATCH::api-v3-offers-id-actions-logactivity
    intent: Log an activity on an offer
    question: Can I record a note against an offer?
  - id: PATCH::api-v3-offers-id-actions-release
    intent: Release an offer
    question: How do I release an offer so it can be sent?
  phrasing_ops: 18
  slug: xentral-offer-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Payment Methods resource
  name: Xentral Payment Methods API
  phrasing_intents:
  - id: paymentMethod.list
    intent: List payment methods
    question: Which payment methods are set up in my Xentral account?
  phrasing_ops: 1
  slug: xentral-payment-methods-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Payment Service Provider endpoints
  name: Xentral Payment Service Provider API
  phrasing_intents:
  - id: paymentServiceProvider.transaction.list.v1
    intent: List transactions for a payment service provider
    question: What transactions has my payment service provider processed?
  - id: paymentServiceProvider.transaction.create.v1
    intent: Create transactions for a payment service provider
    question: How do I post new transactions into a payment service provider account?
  phrasing_ops: 2
  slug: xentral-payment-service-provider-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: PaymentTermsGroups can be used to group customers with identical payment terms such as different discounts, payment targets, and free postage options.
  name: Xentral Payment Terms Group API
  phrasing_intents:
  - id: paymentTermsGroup.list
    intent: List payment terms groups
    question: Which customer groups have the same payment terms?
  - id: paymentTermsGroup.create
    intent: Create a payment terms group
    question: How do I set up a new group for customers who share the same payment terms in Xentral?
  - id: paymentTermsGroup.view
    intent: View a payment terms group
    question: What payment terms does a group have?
  phrasing_ops: 3
  slug: xentral-payment-terms-group-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Payment Transaction resource
  name: Xentral Payment Transaction API
  phrasing_intents:
  - id: paymentTransaction.view
    intent: Get a payment transaction
    question: What is the status of a specific payment transaction?
  - id: paymentTransaction.status
    intent: Update a payment transaction's status
    question: How do I mark a payment transaction as paid or failed?
  phrasing_ops: 2
  slug: xentral-payment-transaction-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Point Of Sale (POS) endpoints.
  name: Xentral Point Of Sale API
  phrasing_intents:
  - id: cashier.list
    intent: List active cashiers
    question: Which cashiers are currently active in my Xentral project?
  - id: cashier.pinCheck
    intent: Check a cashier's PIN
    question: How do I verify a cashier's PIN at the register?
  - id: cashRegister.balance
    intent: View a cash register's balance
    question: What is the current balance of a cash register?
  - id: journal.list
    intent: List POS journals
    question: Which point-of-sale journals exist in my project?
  - id: journal.add
    intent: Add a POS journal entry
    question: How do I record a new transaction in a POS journal?
  - id: cashCount.add
    intent: Record a cash count
    question: How do I record a cash count at the register?
  - id: qrCode.add
    intent: Add QR code data to a document
    question: How do I add QR code data to a receipt or document?
  phrasing_ops: 7
  slug: xentral-point-of-sale-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: PriceInquiry
  name: Xentral PriceInquiry API
  phrasing_intents:
  - id: POST::api-v3-priceinquiries-id-files
    intent: Attach a file to a price inquiry
    question: How do I attach a quotation or document to a price inquiry?
  - id: DELETE::api-v3-priceinquiries-id-files-fileid
    intent: Delete a file from a price inquiry
    question: How do I remove a file from a price inquiry?
  - id: PATCH::api-v3-priceinquiries-id-files-fileid
    intent: Rename or relabel a file on a price inquiry
    question: Can I change the title or keyword of a file on a price inquiry?
  phrasing_ops: 3
  slug: xentral-priceinquiry-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Print Jobs represent the jobs that are sent to the printer.
  name: Xentral Print Jobs API
  phrasing_intents:
  - id: printJobs.create
    intent: Create a print job
    question: How do I send a file to a printer for printing?
  phrasing_ops: 1
  slug: xentral-print-jobs-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Product represents the services or things given company sells in the business.
  name: Xentral Product API
  phrasing_intents:
  - id: product.updateMultipleV2
    intent: Update many products at once via v2
    question: How do I update several products in one call with the v2 API?
  - id: product.createV2
    intent: Create a product via the v2 API
    question: How do I create a product with the v2 API?
  - id: product.listV2
    intent: List products via the v2 API
    question: How do I list all products with the v2 API?
  - id: product.create
    intent: Create a product via the v1 API
    question: How do I create a product with the v1 API?
  - id: product.list
    intent: List products via the v1 API
    question: How do I list all products with the v1 API?
  - id: product.updateMultiple
    intent: Update many products at once via v1
    question: How do I update several products at once with the v1 API?
  - id: product.deleteMultiple
    intent: Delete many products at once via v1
    question: How do I delete several products in one call with the v1 API?
  - id: product.view
    intent: Get one product's details via v1
    question: How do I look up a single product's details with the v1 API?
  phrasing_ops: 37
  slug: xentral-product-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Product Category represents the Product Category Tree that can be used to categorise products.
  name: Xentral Product Category API
  phrasing_intents:
  - id: productCategory.list
    intent: List product categories
    question: What product categories are set up in Xentral?
  - id: productCategory.create
    intent: Create a product category
    question: How do I add a new product category?
  - id: productCategory.view
    intent: View a product category
    question: What are the details of one product category?
  - id: productCategory.update
    intent: Update a product category
    question: Can I rename an existing product category?
  - id: productCategory.delete
    intent: Delete a product category
    question: How do I delete a product category?
  phrasing_ops: 5
  slug: xentral-product-category-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: 40 product free fields can be used and individually labeled.
  name: Xentral Product Free Field API
  phrasing_intents:
  - id: productFreeField.list
    intent: List product free fields
    question: What custom free fields are defined on products in my company settings?
  - id: productFreeField.updateMultiple
    intent: Update several product free fields at once
    question: How do I rename many product free fields in one request?
  - id: productFreeField.view
    intent: View a product free field
    question: What are the details of one product free field?
  - id: productFreeField.update
    intent: Rename a product free field
    question: How do I rename a single product free field?
  phrasing_ops: 4
  slug: xentral-product-free-field-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Product labels management.
  name: Xentral Product Label API
  phrasing_intents:
  - id: productLabel.print
    intent: Print a product label
    question: How do I send a product label straight to a printer?
  - id: productLabel.download
    intent: Download a product label as PDF
    question: How do I get a printable PDF of a product's label?
  phrasing_ops: 2
  slug: xentral-product-label-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Images of a product
  name: Xentral Product Media API
  phrasing_intents:
  - id: productMedia.create
    intent: Upload a product image
    question: How do I add a photo to a product?
  - id: productMedia.updateMultiple
    intent: Update several product images
    question: Can I edit several product images in one request?
  - id: productMedia.deleteMultiple
    intent: Delete several product images
    question: Can I remove multiple product images at once?
  - id: productMedia.list
    intent: List product images
    question: Which images are attached to a product?
  - id: productMedia.view
    intent: Get a product image
    question: What are the details of one product image?
  - id: productMedia.createVersion
    intent: Add a version of a product image
    question: How do I add a new version of a product image?
  - id: productMedia.viewVersion
    intent: Get a product image version
    question: What does a specific version of a product image look like?
  - id: productMedia.updateVersion
    intent: Update a product image version
    question: Can I overwrite an existing product image version?
  phrasing_ops: 9
  slug: xentral-product-media-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Product merchandise groups.
  name: Xentral Product Merchandise Group API
  phrasing_intents:
  - id: productMerchandiseGroup.list
    intent: List product merchandise groups
    question: Which merchandise groups are set up for product numbering?
  - id: productMerchandiseGroup.create
    intent: Create a product merchandise group
    question: How do I create a merchandise group for a product project?
  - id: productMerchandiseGroup.view
    intent: View a product merchandise group
    question: What product numbers does a merchandise group use?
  - id: productMerchandiseGroup.update
    intent: Update a product merchandise group
    question: How do I change the product number range a merchandise group uses?
  - id: productMerchandiseGroup.delete
    intent: Delete a product merchandise group
    question: Can I delete a merchandise group?
  phrasing_ops: 5
  slug: xentral-product-merchandise-group-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Product properties describe its physical traits.
  name: Xentral Product Property API
  phrasing_intents:
  - id: productProperty.create
    intent: Create product properties
    question: How do I add new product properties for my products?
  - id: productProperty.list
    intent: List product properties
    question: What product properties are defined in Xentral?
  - id: productProperty.updateMultiple
    intent: Update product properties
    question: How do I change existing product properties?
  - id: productProperty.deleteMultiple
    intent: Delete product properties
    question: How do I remove product properties I no longer use?
  phrasing_ops: 4
  slug: xentral-product-property-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Product resource tags management.
  name: Xentral Product Tag API
  phrasing_intents:
  - id: productTag.list
    intent: List product tags
    question: What product tags are set up in Xentral?
  - id: productTag.create
    intent: Create a product tag
    question: How do I create a new tag for products?
  - id: productTag.update
    intent: Update a product tag
    question: How do I rename an existing product tag?
  phrasing_ops: 3
  slug: xentral-product-tag-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: ProductCalculation
  name: Xentral ProductCalculation API
  phrasing_intents:
  - id: GET::api-v3-products-id-calculationitems
    intent: List a product's purchase price line items
    question: What costs make up a product's purchase price calculation?
  - id: POST::api-v3-products-id-calculationitems
    intent: Add a cost line to a product's calculation
    question: How do I add a freight cost to a product's purchase price calculation?
  - id: GET::api-v3-products-id-calculationitems-itemid
    intent: View one product calculation line item
    question: What cost does a specific calculation line item record?
  - id: DELETE::api-v3-products-id-calculationitems-itemid
    intent: Delete a product calculation line item
    question: How do I remove a cost line from a product's calculation?
  - id: PATCH::api-v3-products-id-calculationitems-itemid
    intent: Update a product calculation line item
    question: Can I change the cost of a calculation line item?
  phrasing_ops: 5
  slug: xentral-productcalculation-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: ProductDeliveryThreshold
  name: Xentral ProductDeliveryThreshold API
  phrasing_intents:
  - id: POST::api-v3-products-productid-deliverythresholds
    intent: Set a delivery threshold for a product
    question: How do I set a tax rate for a product when shipping to a specific country?
  phrasing_ops: 1
  slug: xentral-productdeliverythreshold-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Production resource management
  name: Xentral Production API
  phrasing_intents:
  - id: production.list
    intent: List production orders
    question: Which production orders have been created in Xentral?
  - id: production.view
    intent: View a production order
    question: What are the details of one production order?
  - id: production.actions.release
    intent: Release a production order
    question: How do I release a production order so it can be worked on?
  - id: production.actions.cancel
    intent: Cancel a production order
    question: Can I cancel a production order that hasn't started yet?
  - id: GET::api-v3-productions
    intent: List productions (v3)
    question: Can I list production orders with the v3 API?
  - id: POST::api-v3-productions
    intent: Create a production order (v3)
    question: How do I create a new production order to make a product?
  - id: GET::api-v3-productions-id
    intent: View a production order (v3)
    question: Can I view one production order with the v3 API?
  - id: DELETE::api-v3-productions-id
    intent: Delete a draft production order (v3)
    question: Can I delete a production order that is still in draft?
  phrasing_ops: 14
  slug: xentral-production-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: ProformaInvoice
  name: Xentral ProformaInvoice API
  phrasing_intents:
  - id: GET::api-v3-proformainvoices
    intent: List proforma invoices
    question: Which proforma invoices have I created?
  - id: POST::api-v3-proformainvoices
    intent: Create a proforma invoice
    question: How do I send a proforma invoice to a customer?
  - id: GET::api-v3-proformainvoices-id
    intent: View a proforma invoice
    question: What are the line items on a proforma invoice?
  - id: DELETE::api-v3-proformainvoices-id
    intent: Delete a draft proforma invoice
    question: Can I delete a proforma invoice that hasn't been sent yet?
  - id: PATCH::api-v3-proformainvoices-id
    intent: Update a proforma invoice
    question: Can I change the delivery date on a proforma invoice?
  - id: PATCH::api-v3-proformainvoices-id-actions-logactivity
    intent: Log an activity on a proforma invoice
    question: How do I record a note on a proforma invoice?
  - id: PATCH::api-v3-proformainvoices-id-actions-release
    intent: Release a proforma invoice
    question: How do I release a proforma invoice so it can be sent?
  - id: PATCH::api-v3-proformainvoices-id-actions-removewriteprotection
    intent: Remove write protection from a proforma invoice
    question: Can I remove write protection from a proforma invoice?
  phrasing_ops: 17
  slug: xentral-proformainvoice-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Project resource.
  name: Xentral Project API
  phrasing_intents:
  - id: Project.list
    intent: List projects
    question: Which projects are set up in Xentral?
  - id: Project.posSettings
    intent: List a project's POS settings
    question: What point-of-sale settings does a project have?
  phrasing_ops: 2
  slug: xentral-project-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Provisional Return resource.
  name: Xentral Provisional Return API
  phrasing_intents:
  - id: provisionalReturns.list
    intent: List provisional returns
    question: Which provisional returns have been recorded?
  phrasing_ops: 1
  slug: xentral-provisional-return-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Purchase Orders made at a supplier.
  name: Xentral Purchase Order API
  phrasing_intents:
  - id: purchaseOrder.list
    intent: List purchase orders
    question: Which purchase orders have I created?
  - id: purchaseOrder.create
    intent: Create a purchase order
    question: How do I create a purchase order for a supplier?
  - id: purchaseOrder.view
    intent: View a purchase order
    question: What are the details of one purchase order?
  - id: purchaseOrder.update
    intent: Update a purchase order
    question: Can I change the delivery date on a purchase order?
  - id: purchaseOrder.actions.cancel
    intent: Cancel a purchase order
    question: How do I cancel a purchase order?
  - id: purchaseOrder.actions.release
    intent: Release a purchase order (legacy)
    question: How do I release a purchase order using the legacy endpoint?
  - id: GET::api-v3-purchaseorders
    intent: List purchase orders (v3)
    question: Can I search purchase orders by text?
  - id: POST::api-v3-purchaseorders
    intent: Create a purchase order (v3)
    question: How do I create a purchase order with line items in v3?
  phrasing_ops: 25
  slug: xentral-purchase-order-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: PurchasePrices determine the prices used for the purchasing of products.
  name: Xentral Purchase Price API
  phrasing_intents:
  - id: purchasePrice.create
    intent: Create a purchase price (v1)
    question: How do I set the purchase price for a product from a supplier in v1?
  - id: purchasePrice.list
    intent: List purchase prices (v1)
    question: What purchase prices have been set up for my products in v1?
  - id: purchasePrice.updateMultiple
    intent: Update many purchase prices (v1)
    question: Can I change several purchase prices in one v1 request?
  - id: purchasePrice.view
    intent: View a purchase price (v1)
    question: What price and validity does a v1 purchase price have?
  - id: purchasePrice.update
    intent: Update a purchase price (v1)
    question: Can I change the price or validity of an existing v1 purchase price?
  - id: purchasePrice.delete
    intent: Delete a purchase price (v1)
    question: How do I remove a purchase price in v1?
  - id: purchasePrice.create.V2
    intent: Create a purchase price (v2)
    question: How do I add a purchase price in v2 with a currency amount?
  - id: purchasePrice.listV2
    intent: List purchase prices (v2)
    question: What purchase prices exist in v2?
  phrasing_ops: 10
  slug: xentral-purchase-price-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Create, manage and export reports and report results based on SQL queries against your data.
  name: Xentral Query API
  phrasing_intents:
  - id: analytics.query
    intent: Run a synchronous analytics query
    question: How do I run a Redshift SQL query against my analytics data and get the results back right away?
  - id: analytics.query.export.create
    intent: Export analytics results to a file
    question: How do I export a large analytics query result to a CSV file?
  - id: analytics.query.export.list
    intent: List recent analytics exports
    question: Which analytics exports have I run recently?
  - id: analytics.query.export.getById
    intent: Download an analytics export
    question: Where do I download the CSV file from an analytics export?
  phrasing_ops: 4
  slug: xentral-query-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Create, manage and export reports and report results based on SQL queries against your data.
  name: Xentral Report API
  phrasing_intents:
  - id: analytics.report.list
    intent: List reports
    question: Which official and custom reports are available in Xentral Analytics?
  - id: analytics.report.create
    intent: Create a report
    question: How do I create a new report from a SQL statement?
  - id: analytics.report.get
    intent: View a report
    question: How do I see the SQL and settings of one report?
  - id: analytics.report.update
    intent: Update a report
    question: How do I change the SQL of an existing report?
  - id: analytics.report.delete
    intent: Delete a report
    question: How do I delete a report I no longer need?
  - id: analytics.report.export.list
    intent: List exports of a report
    question: Which exports have been run for a report?
  - id: analytics.report.export.create
    intent: Export a report's data
    question: How do I export a report's data to CSV?
  - id: analytics.report.export.getById
    intent: View a report export
    question: Where do I get the CSV download link for a finished report export?
  phrasing_ops: 18
  slug: xentral-report-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Provide information about your usage in terms of credits spent.
  name: Xentral Report Usage API
  phrasing_intents:
  - id: analytics.reportUsage.get
    intent: Get report usage history
    question: Which reports were run and how many times over a period?
  phrasing_ops: 1
  slug: xentral-report-usage-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Settings for analytics reporting platform
  name: Xentral Reporting Settings API
  phrasing_intents:
  - id: analytics.settings.get
    intent: Get analytics export settings
    question: What delimiter and number formatting are my reports currently using?
  - id: analytics.settings.update
    intent: Update analytics export settings
    question: How do I change the delimiter used in my report exports?
  phrasing_ops: 2
  slug: xentral-reporting-settings-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Return represents incoming shipments from customer to supplier
  name: Xentral Return API
  phrasing_intents:
  - id: return.create
    intent: Create a return request
    question: How do I file a return for a customer order?
  - id: return.list
    intent: List return requests
    question: Which return requests have been filed in Xentral?
  - id: return.view
    intent: View a return request
    question: What are the details of a specific return request?
  - id: return.createDocument
    intent: Create a return receipt document
    question: How do I add a receipt document to a return?
  - id: return.updateMultiple
    intent: Update several documents on a return
    question: Can I edit several documents attached to a return?
  - id: return.deleteMultiple
    intent: Delete several documents from a return
    question: Can I remove multiple documents from a return at once?
  - id: return.listDocument
    intent: List documents attached to a return
    question: Which documents are attached to a return request?
  - id: return.viewDocument
    intent: View one document on a return
    question: What does a specific document attached to a return contain?
  phrasing_ops: 9
  slug: xentral-return-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Return reason describes why an item is being returned
  name: Xentral Return Reason API
  phrasing_intents:
  - id: returnReason.list
    intent: List return reasons
    question: What reasons can I give for a customer return?
  phrasing_ops: 1
  slug: xentral-return-reason-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Revenue Account Mapping configurations
  name: Xentral Revenue Account Mapping API
  phrasing_intents:
  - id: revenueAccountMapping.create.v1
    intent: Create a revenue account mapping
    question: How do I map a revenue account to a product and country?
  - id: revenueAccountMapping.list.v1
    intent: List revenue account mappings
    question: Which revenue account mappings are set up for my projects?
  - id: revenueAccountMapping.get.v1
    intent: Get a revenue account mapping
    question: What revenue account is mapped to a particular product?
  - id: revenueAccountMapping.update.v1
    intent: Update a revenue account mapping
    question: Can I change the revenue account on an existing mapping?
  - id: revenueAccountMapping.delete.v1
    intent: Delete a revenue account mapping
    question: How do I remove a revenue account mapping?
  phrasing_ops: 5
  slug: xentral-revenue-account-mapping-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: SalesChannel are the configured Shops/Marketplaces.
  name: Xentral Sales Channel API
  phrasing_intents:
  - id: salesChannel.list.v2
    intent: List sales channels
    question: Which sales channels are set up in my Xentral account?
  phrasing_ops: 1
  slug: xentral-sales-channel-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Sales Channel Settings inside a product.
  name: Xentral Sales Channels Product Settings API
  phrasing_intents:
  - id: product.createSalesChannels
    intent: Create sales channel settings for a product
    question: How do I connect a product to a sales channel?
  - id: product.deleteSalesChannels
    intent: Delete a product's sales channel settings
    question: How do I disconnect a product from a sales channel?
  - id: product.updateSalesChannels
    intent: Update a product's sales channel settings
    question: How do I change the stock quantity sync for a product on a sales channel?
  phrasing_ops: 3
  slug: xentral-sales-channels-product-settings-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: SalesOrders are an outbound orders, meaning that someone has bought from you.
  name: Xentral Sales Order API
  phrasing_intents:
  - id: salesOrder.list
    intent: List sales orders (legacy)
    question: How do I list all sales orders with the older v1 API?
  - id: salesOrder.import
    intent: Import a sales order from a marketplace
    question: How do I import an Amazon or Shopify order into Xentral?
  - id: salesOrder.actions.dispatch
    intent: Dispatch a released sales order
    question: How do I dispatch a sales order that is ready to ship?
  - id: salesOrder.actions.cancel
    intent: Cancel a sales order
    question: How do I cancel a sales order that hasn't been shipped yet?
  - id: salesOrder.actions.createPartialSalesOrder
    intent: Create a partial delivery sales order
    question: How do I split a sales order into a partial delivery?
  - id: salesOrder.view
    intent: View a sales order
    question: How do I see the details of one sales order?
  - id: salesOrder.update
    intent: Update a sales order (legacy)
    question: How do I change the desired delivery date on a sales order with the v1 API?
  - id: salesOrder.delete
    intent: Delete a draft sales order
    question: How do I delete a sales order that is still in draft?
  phrasing_ops: 32
  slug: xentral-sales-order-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: SalesPrices determine the prices used in sales to customers.
  name: Xentral Sales Price API
  phrasing_intents:
  - id: salesPrice.create
    intent: Create a sales price
    question: How do I set a special price for a customer on a product?
  - id: salesPrice.list
    intent: List sales prices
    question: What sales prices are set up for a product?
  - id: salesPrice.updateMultiple
    intent: Update many sales prices at once
    question: Can I change the price on several sales prices in one request?
  - id: salesPrice.view
    intent: View a sales price
    question: What price and validity dates does a specific sales price have?
  - id: salesPrice.update
    intent: Update a sales price
    question: Can I change the price on an existing sales price?
  - id: salesPrice.delete
    intent: Delete a sales price
    question: How do I remove a sales price?
  - id: GET::api-v3-salesprices
    intent: List sales prices (v3)
    question: What does the v3 sales price list return, and how do I sort it?
  - id: POST::api-v3-salesprices
    intent: Create a sales price (v3)
    question: How do I create a sales price for a customer using the v3 endpoint?
  phrasing_ops: 11
  slug: xentral-sales-price-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Settings represents the application's configurations.
  name: Xentral Setting API
  phrasing_intents:
  - id: settings.masterdata.address.customFields.list.v2
    intent: List address custom fields
    question: Which custom fields are configured on addresses?
  - id: settings.masterdata.address.customFields.create.v1
    intent: Create an address custom field
    question: How do I add a custom field to addresses?
  - id: settings.text-templates.v2
    intent: List text templates
    question: What text templates are configured for offers and invoices?
  - id: settings.text-templates.v2.update
    intent: Update text templates
    question: How do I change the text of an invoice template?
  phrasing_ops: 4
  slug: xentral-setting-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Shipments
  name: Xentral Shipments API
  phrasing_intents:
  - id: shipments.create
    intent: Add tracking to a delivery note
    question: How do I add a tracking number to a delivery note?
  phrasing_ops: 1
  slug: xentral-shipments-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Shipping methods
  name: Xentral Shipping Methods API
  phrasing_intents:
  - id: shippingMethod.list
    intent: List shipping methods
    question: Which shipping methods are configured in my ERP?
  - id: shippingMethod.create
    intent: Create a shipping method
    question: How do I add a new shipping method for a carrier?
  - id: shippingMethod.view
    intent: View a shipping method
    question: What carrier and printers does a shipping method use?
  - id: shippingMethod.update
    intent: Update a shipping method
    question: Can I deactivate a shipping method?
  phrasing_ops: 4
  slug: xentral-shipping-methods-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Stock movement type
  name: Xentral Stock Movement Types API
  phrasing_intents:
  - id: stockMovementType.create
    intent: Create a stock movement type
    question: How do I define a new type of stock movement, like inbound or outbound?
  phrasing_ops: 1
  slug: xentral-stock-movement-types-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Represent a storage item in a storage location
  name: Xentral Storage Item API
  phrasing_intents:
  - id: storage_item.list
    intent: List stock items in a storage location (v1)
    question: What stock is currently in a storage location in the older v1 API?
  - id: warehouse.stockItem
    intent: Stock an item into a storage location
    question: How do I add stock to a storage location?
  - id: warehouse.retrieveItem
    intent: Retrieve stock from a storage location
    question: How do I take stock out of a storage location?
  - id: storageLocation.listV2
    intent: List stock items in a storage location (v2)
    question: What stock is in a storage location using the v2 API?
  phrasing_ops: 4
  slug: xentral-storage-item-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Represents the spaces within a warehouse
  name: Xentral Storage Location API
  phrasing_intents:
  - id: storageLocation.create
    intent: Create a storage location
    question: How do I add a new storage location to a warehouse?
  - id: storageLocation.list
    intent: List storage locations in a warehouse
    question: Which storage locations exist in a warehouse?
  - id: storageLocation.update
    intent: Update a storage location
    question: Can I change the designation or dimensions of an existing storage location?
  - id: storageLocation.delete
    intent: Delete a storage location
    question: How do I remove a storage location from a warehouse?
  - id: storageLocations.setTotalStock
    intent: Set total stock on storage locations
    question: How do I overwrite the total stock on several storage locations at once?
  phrasing_ops: 5
  slug: xentral-storage-location-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Suppliers represents an information related to providers of goods the company is managing.
  name: Xentral Supplier API
  phrasing_intents:
  - id: supplier.list
    intent: List suppliers
    question: Which suppliers are set up in my Xentral account?
  - id: supplier.updateMultiple
    intent: Update tags on many suppliers
    question: Can I change the tags on several suppliers at once?
  - id: supplier.view
    intent: View a supplier
    question: What are the details of one supplier?
  - id: supplier.update
    intent: Update tags on one supplier
    question: Can I change the tags on a single supplier?
  - id: supplier.delete
    intent: Delete a supplier
    question: How do I delete a supplier from my account?
  - id: GET::api-v3-suppliers
    intent: List suppliers (v3)
    question: Can I list suppliers with the v3 API?
  - id: POST::api-v3-suppliers
    intent: Create a new supplier
    question: How do I create a new supplier with a primary address and notes in Xentral?
  - id: GET::api-v3-suppliers-id
    intent: View a supplier (v3)
    question: Can I view one supplier's details with the v3 API?
  phrasing_ops: 15
  slug: xentral-supplier-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Supplier Delivery Address
  name: Xentral Supplier Delivery Address API
  phrasing_intents:
  - id: GET::api-v3-suppliers-supplierid-deliveryaddresses
    intent: List a supplier's delivery addresses
    question: What delivery addresses are set up for a supplier?
  - id: POST::api-v3-suppliers-supplierid-deliveryaddresses
    intent: Add a delivery address for a supplier
    question: How do I add a new delivery address for a supplier?
  - id: GET::api-v3-suppliers-supplierid-deliveryaddresses-deliveryaddressid
    intent: View one supplier delivery address
    question: What details are stored for a single delivery address of a supplier?
  - id: DELETE::api-v3-suppliers-supplierid-deliveryaddresses-deliveryaddressid
    intent: Delete a supplier delivery address
    question: How do I remove a delivery address from a supplier?
  - id: PATCH::api-v3-suppliers-supplierid-deliveryaddresses-deliveryaddressid
    intent: Update a supplier delivery address
    question: How do I change the phone number on a supplier delivery address?
  phrasing_ops: 5
  slug: xentral-supplier-delivery-address-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Supplier resource tags management.
  name: Xentral Supplier Tag API
  phrasing_intents:
  - id: supplierTag.list
    intent: List supplier tags
    question: What tags are defined for suppliers?
  phrasing_ops: 1
  slug: xentral-supplier-tag-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: SupplierInvoice
  name: Xentral SupplierInvoice API
  phrasing_intents:
  - id: POST::api-v3-supplierinvoices-id-files
    intent: Attach a file to a supplier invoice
    question: How do I attach a scanned invoice to a supplier invoice?
  - id: DELETE::api-v3-supplierinvoices-id-files-fileid
    intent: Remove a file from a supplier invoice
    question: How do I remove an attachment from a supplier invoice?
  - id: PATCH::api-v3-supplierinvoices-id-files-fileid
    intent: Update a file on a supplier invoice
    question: How do I rename the title of an attached file on a supplier invoice?
  phrasing_ops: 3
  slug: xentral-supplierinvoice-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Resource tags.
  name: Xentral Tag API
  phrasing_intents:
  - id: tag.list
    intent: List tags
    question: What tags are defined in my Xentral account?
  - id: tag.createAction
    intent: Create a tag
    question: How do I create a new tag for my products?
  - id: tag.deleteMultiple
    intent: Delete tags
    question: How do I delete several tags at once?
  - id: tag.updateMultiple
    intent: Update several tags
    question: Can I edit multiple tags in one request?
  - id: tag.bulkAssign
    intent: Assign tags to many resources
    question: How do I tag a batch of products or customers?
  - id: tag.bulkRemove
    intent: Remove tags from many resources
    question: How do I untag a batch of products?
  phrasing_ops: 6
  slug: xentral-tag-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Tax Account Mapping configurations
  name: Xentral Tax Account Mapping API
  phrasing_intents:
  - id: taxAccountMapping.create.v1
    intent: Create a tax account mapping
    question: How do I map a tax account to a country or region?
  - id: taxAccountMapping.list.v1
    intent: List tax account mappings
    question: Which tax account mappings are set up for my VAT accounts?
  - id: taxAccountMapping.get.v1
    intent: Get a tax account mapping
    question: What account and region does a given tax account mapping cover?
  - id: taxAccountMapping.update.v1
    intent: Update a tax account mapping
    question: Can I change the tax account behind an existing mapping?
  - id: taxAccountMapping.delete.v1
    intent: Delete a tax account mapping
    question: Can I remove a tax account mapping I no longer use?
  phrasing_ops: 5
  slug: xentral-tax-account-mapping-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Tax resource
  name: Xentral Tax API
  phrasing_intents:
  - id: tax.list.v1
    intent: List tax rates
    question: Which tax rates are configured in Xentral?
  - id: tax.create.v1
    intent: Create a tax rate
    question: How do I add a new VAT rate for a country?
  - id: tax.get.v1
    intent: Get a tax rate
    question: What rate and country does a particular tax entry cover?
  - id: tax.update.v1
    intent: Update a tax rate
    question: Can I change the rate of an existing tax?
  phrasing_ops: 4
  slug: xentral-tax-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Tax Obligation resource
  name: Xentral Tax Obligation API
  phrasing_intents:
  - id: taxObligation.list.v1
    intent: List tax obligation entries
    question: Which tax obligations does Xentral track for a country?
  - id: taxObligation.create.v1
    intent: Create a tax obligation
    question: How do I record a new tax obligation for a country?
  phrasing_ops: 2
  slug: xentral-tax-obligation-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Represents a tax rate for a product on given day and for given country
  name: Xentral Tax Rate API
  phrasing_intents:
  - id: taxRate.list
    intent: Get a country's tax rates
    question: What VAT rate applies in a given country?
  phrasing_ops: 1
  slug: xentral-tax-rate-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Tax Type configurations
  name: Xentral Tax Type API
  phrasing_intents:
  - id: taxType.create.v1
    intent: Create a tax type
    question: How do I add a new tax type for VAT?
  - id: taxType.list.v1
    intent: List tax types
    question: What tax types are defined in my Xentral account?
  - id: taxType.get.v1
    intent: Get a tax type
    question: What name and description does a particular tax type have?
  - id: taxType.update.v1
    intent: Update a tax type
    question: How do I rename an existing tax type?
  - id: taxType.delete.v1
    intent: Delete a tax type
    question: How do I remove a tax type I no longer use?
  phrasing_ops: 5
  slug: xentral-tax-type-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Tax Type Mapping configurations
  name: Xentral Tax Type Mapping API
  phrasing_intents:
  - id: taxTypeMapping.extendedDetail.list.v1
    intent: List tax type mappings with extended detail
    question: Which tax type mappings exist in Xentral, with their related objects loaded?
  - id: taxTypeMapping.extendedDetail.view.v1
    intent: Get a tax type mapping with extended detail
    question: What does a single tax type mapping entry include when related objects are loaded?
  phrasing_ops: 2
  slug: xentral-tax-type-mapping-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: User represents a Xentral account used to access other parts of the system.
  name: Xentral User API
  phrasing_intents:
  - id: user.create
    intent: Create a user
    question: How do I add a new user with a password?
  - id: user.list
    intent: List users (v1)
    question: Who are all the users in my Xentral account?
  - id: user.list.v2
    intent: List users (v2)
    question: Is there a v2 endpoint for listing users?
  - id: user.view
    intent: Get a user
    question: What are the details of one user?
  - id: user.update
    intent: Update a user
    question: How do I change a user's email or password?
  - id: user.delete
    intent: Delete a user
    question: How do I remove a user from the account?
  - id: user.permission.view
    intent: List a user's permissions
    question: What permissions does a user have?
  - id: user.actions.downloadPermissions
    intent: Download a user's permissions
    question: Can I download a user's permissions with German field names?
  phrasing_ops: 9
  slug: xentral-user-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Represents a location with storage space
  name: Xentral Warehouse API
  phrasing_intents:
  - id: warehouse.list
    intent: List active warehouses
    question: Which warehouses are set up in my Xentral ERP?
  - id: warehouse.create
    intent: Create a warehouse
    question: How do I add a new warehouse to my ERP?
  - id: warehouse.update
    intent: Update a warehouse
    question: Can I rename an existing warehouse?
  - id: warehouse.delete
    intent: Delete a warehouse
    question: How do I remove a warehouse I no longer use?
  phrasing_ops: 4
  slug: xentral-warehouse-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Manage webhooks.
  name: Xentral Webhook API
  phrasing_intents:
  - id: webhook.create
    intent: Create a webhook
    question: How do I get notified when an order is created?
  - id: webhook.list
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: webhook.view
    intent: View a webhook
    question: What URL and events does a specific webhook have?
  - id: webhook.update
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: webhook.delete
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: webhookEventTypes.list
    intent: List webhook event types
    question: Which events can I subscribe a webhook to?
  phrasing_ops: 6
  slug: xentral-webhook-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: Manage options for products.
  name: Xentral Matrix Product API
  phrasing_intents:
  - id: product.listOptions
    intent: List a product's options
    question: What options are defined on a matrix product?
  - id: product.createOption
    intent: Create an option on a product
    question: How do I add a new option like Size to a product?
  - id: product.updateMultipleOptions
    intent: Update several options on a product
    question: Can I change the names of several product options in one call?
  - id: product.deleteMultipleOptions
    intent: Delete several options from a product
    question: Can I remove multiple options from a product at once?
  - id: product.updateOption
    intent: Rename a single product option
    question: How do I rename one option on a matrix product?
  - id: product.viewValue
    intent: Get one value from a product option
    question: What does a single value in a product option contain?
  - id: product.updateValue
    intent: Rename or reorder a single option value
    question: Can I rename one value inside a product option?
  - id: product.deleteValue
    intent: Delete one value from a product option
    question: How do I remove a single value from a product option?
  phrasing_ops: 11
  slug: xentral-matrix-product-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: ReturnOrder
  name: Xentral Return Order API
  phrasing_intents:
  - id: GET::api-v3-returnorders
    intent: List return orders
    question: Which return orders have been created in Xentral?
  - id: POST::api-v3-returnorders
    intent: Create a return order (Beta)
    question: How do I create a return order for goods coming back from a customer?
  - id: POST::api-v3-returnorders-actions-createfromdeliverynote
    intent: Create a return order from a delivery note
    question: Can I generate a return order from an existing delivery note?
  - id: GET::api-v3-returnorders-id
    intent: View a return order
    question: What are the details of a specific return order?
  - id: DELETE::api-v3-returnorders-id
    intent: Delete a draft return order
    question: Can I delete a return order that hasn't been sent yet?
  - id: PATCH::api-v3-returnorders-id
    intent: Update a return order
    question: How do I change the address or language on an existing return order?
  - id: PATCH::api-v3-returnorders-id-actions-cancel
    intent: Cancel a return order
    question: Can I cancel a return order that's still in draft?
  - id: PATCH::api-v3-returnorders-id-actions-complete
    intent: Complete a return order
    question: How do I mark a return order as completed?
  phrasing_ops: 20
  slug: xentral-return-order-api
- baseURL: https://xentral.xentral.biz
  baseurl_source: declared
  description: ServiceOrder
  name: Xentral Service Order API
  phrasing_intents:
  - id: POST::api-v3-serviceorders-id-files
    intent: Attach a file to a service order
    question: How do I attach an invoice or delivery note to a service order?
  - id: DELETE::api-v3-serviceorders-id-files-fileid
    intent: Delete a file from a service order
    question: Can I remove an attachment from a service order?
  - id: PATCH::api-v3-serviceorders-id-files-fileid
    intent: Update a file on a service order
    question: Can I change the title or keyword of an existing service order file?
  phrasing_ops: 3
  slug: xentral-service-order-api
artifact_total: 191
collections:
- collection_type: open
  name: Xentral Account API
  slug: open-xentral-account-api
- collection_type: open
  name: Xentral Account Accounting Export API
  slug: open-xentral-accounting-export-api
- collection_type: open
  name: Xentral Account AuthPlatform API
  slug: open-xentral-authplatform-api
- collection_type: open
  name: Xentral Account Collection API
  slug: open-xentral-collection-api
- collection_type: open
  name: Xentral Account Collective Bill API
  slug: open-xentral-collective-bill-api
- collection_type: open
  name: Xentral Account Credit API
  slug: open-xentral-credit-api
- collection_type: open
  name: Xentral Account Credit Note API
  slug: open-xentral-credit-note-api
- collection_type: open
  name: Xentral Account Credit Note Tag API
  slug: open-xentral-credit-note-tag-api
- collection_type: open
  name: Xentral Account CreditNote API
  slug: open-xentral-creditnote-api
- collection_type: open
  name: Xentral Account Customer Address API
  slug: open-xentral-customer-address-api
- collection_type: open
  name: Xentral Account Customer API
  slug: open-xentral-customer-api
- collection_type: open
  name: Xentral Account Customer - Contact Person API
  slug: open-xentral-customer-contact-person-api
- collection_type: open
  name: Xentral Account Customer Delivery Address API
  slug: open-xentral-customer-delivery-address-api
- collection_type: open
  name: Xentral Account Delivery API
  slug: open-xentral-delivery-api
- collection_type: open
  name: Xentral Account Delivery Note API
  slug: open-xentral-delivery-note-api
- collection_type: open
  name: Xentral Account Delivery Note Tag API
  slug: open-xentral-delivery-note-tag-api
- collection_type: open
  name: Xentral Account Delivery Terms API
  slug: open-xentral-delivery-terms-api
- collection_type: open
  name: Xentral Account DeliveryNote API
  slug: open-xentral-deliverynote-api
- collection_type: open
  name: Xentral Account Documentation API
  slug: open-xentral-documentation-api
- collection_type: open
  name: Xentral Account EmailAccount API
  slug: open-xentral-emailaccount-api
- collection_type: open
  name: Xentral Account Employee API
  slug: open-xentral-employee-api
- collection_type: open
  name: Xentral Account External Reference API
  slug: open-xentral-external-reference-api
- collection_type: open
  name: Xentral Account External Reference Target API
  slug: open-xentral-external-reference-target-api
- collection_type: open
  name: Xentral Account File API
  slug: open-xentral-file-api
- collection_type: open
  name: Xentral Account General Ledger API
  slug: open-xentral-general-ledger-api
- collection_type: open
  name: Xentral Account Goods Receipt API
  slug: open-xentral-goods-receipt-api
- collection_type: open
  name: Xentral Account Invoice API
  slug: open-xentral-invoice-api
- collection_type: open
  name: Xentral Account Invoice Tag API
  slug: open-xentral-invoice-tag-api
- collection_type: open
  name: Xentral Account Liability API
  slug: open-xentral-liability-api
- collection_type: open
  name: Xentral Account Matrixproduct API
  slug: open-xentral-matrixproduct-api
- collection_type: open
  name: Xentral Account Offer API
  slug: open-xentral-offer-api
- collection_type: open
  name: Xentral Account Payment Methods API
  slug: open-xentral-payment-methods-api
- collection_type: open
  name: Xentral Account Payment Service Provider API
  slug: open-xentral-payment-service-provider-api
- collection_type: open
  name: Xentral Account Payment Terms Group API
  slug: open-xentral-payment-terms-group-api
- collection_type: open
  name: Xentral Account Payment Transaction API
  slug: open-xentral-payment-transaction-api
- collection_type: open
  name: Xentral Account Point Of Sale API
  slug: open-xentral-point-of-sale-api
- collection_type: open
  name: Xentral Account PriceInquiry API
  slug: open-xentral-priceinquiry-api
- collection_type: open
  name: Xentral Account Print Jobs API
  slug: open-xentral-print-jobs-api
- collection_type: open
  name: Xentral Account Product API
  slug: open-xentral-product-api
- collection_type: open
  name: Xentral Account Product Category API
  slug: open-xentral-product-category-api
- collection_type: open
  name: Xentral Account Product Free Field API
  slug: open-xentral-product-free-field-api
- collection_type: open
  name: Xentral Account Product Label API
  slug: open-xentral-product-label-api
- collection_type: open
  name: Xentral Account Product Media API
  slug: open-xentral-product-media-api
- collection_type: open
  name: Xentral Account Product Merchandise Group API
  slug: open-xentral-product-merchandise-group-api
- collection_type: open
  name: Xentral Account Product Property API
  slug: open-xentral-product-property-api
- collection_type: open
  name: Xentral Account Product Tag API
  slug: open-xentral-product-tag-api
- collection_type: open
  name: Xentral Account ProductCalculation API
  slug: open-xentral-productcalculation-api
- collection_type: open
  name: Xentral Account ProductDeliveryThreshold API
  slug: open-xentral-productdeliverythreshold-api
- collection_type: open
  name: Xentral Account Production API
  slug: open-xentral-production-api
- collection_type: open
  name: Xentral Account ProformaInvoice API
  slug: open-xentral-proformainvoice-api
- collection_type: open
  name: Xentral Account Project API
  slug: open-xentral-project-api
- collection_type: open
  name: Xentral Account Provisional Return API
  slug: open-xentral-provisional-return-api
- collection_type: open
  name: Xentral Account Purchase Order API
  slug: open-xentral-purchase-order-api
- collection_type: open
  name: Xentral Account Purchase Price API
  slug: open-xentral-purchase-price-api
- collection_type: open
  name: Xentral Account PurchaseOrder API
  slug: open-xentral-purchaseorder-api
- collection_type: open
  name: Xentral Account Query API
  slug: open-xentral-query-api
- collection_type: open
  name: Xentral Account Report API
  slug: open-xentral-report-api
- collection_type: open
  name: Xentral Account Report Usage API
  slug: open-xentral-report-usage-api
- collection_type: open
  name: Xentral Account Reporting Settings API
  slug: open-xentral-reporting-settings-api
- collection_type: open
  name: Xentral Account Return API
  slug: open-xentral-return-api
- collection_type: open
  name: Xentral Account Return Reason API
  slug: open-xentral-return-reason-api
- collection_type: open
  name: Xentral Account ReturnOrder API
  slug: open-xentral-returnorder-api
- collection_type: open
  name: Xentral Account Revenue Account Mapping API
  slug: open-xentral-revenue-account-mapping-api
- collection_type: open
  name: Xentral Account Sales Channel API
  slug: open-xentral-sales-channel-api
- collection_type: open
  name: Xentral Account Sales Channels Product Settings API
  slug: open-xentral-sales-channels-product-settings-api
- collection_type: open
  name: Xentral Account Sales Order API
  slug: open-xentral-sales-order-api
- collection_type: open
  name: Xentral Account Sales Price API
  slug: open-xentral-sales-price-api
- collection_type: open
  name: Xentral Account SalesOrder API
  slug: open-xentral-salesorder-api
- collection_type: open
  name: Xentral Account SalesPrice API
  slug: open-xentral-salesprice-api
- collection_type: open
  name: Xentral Account ServiceOrder API
  slug: open-xentral-serviceorder-api
- collection_type: open
  name: Xentral Account Setting API
  slug: open-xentral-setting-api
- collection_type: open
  name: Xentral Account Shipments API
  slug: open-xentral-shipments-api
- collection_type: open
  name: Xentral Account Shipping Methods API
  slug: open-xentral-shipping-methods-api
- collection_type: open
  name: Xentral Account Stock Movement Types API
  slug: open-xentral-stock-movement-types-api
- collection_type: open
  name: Xentral Account Storage Item API
  slug: open-xentral-storage-item-api
- collection_type: open
  name: Xentral Account Storage Location API
  slug: open-xentral-storage-location-api
- collection_type: open
  name: Xentral Account Supplier API
  slug: open-xentral-supplier-api
- collection_type: open
  name: Xentral Account Supplier Delivery Address API
  slug: open-xentral-supplier-delivery-address-api
- collection_type: open
  name: Xentral Account Supplier Tag API
  slug: open-xentral-supplier-tag-api
- collection_type: open
  name: Xentral Account SupplierInvoice API
  slug: open-xentral-supplierinvoice-api
- collection_type: open
  name: Xentral Account Tag API
  slug: open-xentral-tag-api
- collection_type: open
  name: Xentral Account Tax Account Mapping API
  slug: open-xentral-tax-account-mapping-api
- collection_type: open
  name: Xentral Account Tax API
  slug: open-xentral-tax-api
- collection_type: open
  name: Xentral Account Tax Obligation API
  slug: open-xentral-tax-obligation-api
- collection_type: open
  name: Xentral Account Tax Rate API
  slug: open-xentral-tax-rate-api
- collection_type: open
  name: Xentral Account Tax Type API
  slug: open-xentral-tax-type-api
- collection_type: open
  name: Xentral Account Tax Type Mapping API
  slug: open-xentral-tax-type-mapping-api
- collection_type: open
  name: Xentral Account User API
  slug: open-xentral-user-api
- collection_type: open
  name: Xentral Account Warehouse API
  slug: open-xentral-warehouse-api
- collection_type: open
  name: Xentral Account Webhook API
  slug: open-xentral-webhook-api
common:
- group: commercial
  href: https://artifacts.apis.io/xentral/plans/xentral-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xentral-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.xentral.com/
- group: other
  href: https://artifacts.apis.io/xentral/capabilities/xentral-capability-edges.yml
  title: Xentral Business Capability Map
  type: CapabilityMap
  url: capabilities/xentral-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/xentral/authentication/xentral-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xentral-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.xentral.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.xentral.com/reference/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developer.xentral.com/reference/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.xentral.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.xentral.com
- group: company
  title: ''
  type: Blog
  url: https://xentral.com/de/artikel
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xentral
- group: commercial
  title: ''
  type: Pricing
  url: https://xentral.com/de/preise
- group: start
  title: ''
  type: SignUp
  url: https://xentral.com/de/jetzt-starten
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xentral.com/de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xentral.com/de/datenschutz
- group: operate
  href: https://artifacts.apis.io/xentral/rate-limits/xentral-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xentral-rate-limits.yml
- group: docs
  href: https://artifacts.apis.io/xentral/asyncapi/xentral-events-asyncapi.json
  title: ''
  type: AsyncAPI
  url: asyncapi/xentral-events-asyncapi.json
- group: design
  title: ''
  type: Webhooks
  url: https://developer.xentral.com/reference/webhooks
- group: agent
  href: https://artifacts.apis.io/xentral/mcp/xentral-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/xentral-mcp.yml
- group: agent
  href: https://artifacts.apis.io/xentral/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/xentral/llms/xentral-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xentral-llms.txt
- group: build
  href: https://artifacts.apis.io/xentral/packages/xentral-packages.yml
  title: ''
  type: Packages
  url: packages/xentral-packages.yml
- group: auth
  href: https://artifacts.apis.io/xentral/scopes/xentral-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xentral-scopes.yml
- group: design
  href: https://artifacts.apis.io/xentral/conventions/xentral-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xentral-conventions.yml
- group: start
  href: https://artifacts.apis.io/xentral/sandbox/xentral-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/xentral-sandbox.yml
- group: design
  href: https://artifacts.apis.io/xentral/conformance/xentral-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xentral-conformance.yml
- group: design
  href: https://artifacts.apis.io/xentral/errors/xentral-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xentral-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xentral/lifecycle/xentral-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xentral-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.xentral.com/reference/versioning
- group: design
  href: https://artifacts.apis.io/xentral/data-model/xentral-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xentral-data-model.yml
- group: auth
  href: https://artifacts.apis.io/xentral/security/xentral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xentral-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/xentral/well-known/xentral-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xentral-well-known.yml
- group: other
  href: https://artifacts.apis.io/xentral/overlays/xentral-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xentral-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/xentral/overlays/xentral-documents-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xentral-documents-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/xentral/privacy/xentral-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xentral-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/xentral/deprecation/xentral-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/xentral-deprecation-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xentral/agent-hub-knowledge-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xentral/agent-library
created: '2026-07-17'
description: Xentral is a cloud ERP and business operations platform from Augsburg, Germany that helps small and mid-sized product businesses run sales orders, purchasing, warehousing, fulfillment, invoicing, accounting, POS, and production from one system. It exposes a versioned REST API (v1/v2/v3) with Personal Access Token authentication, a Kafka-backed event system with webhooks, an official OpenAPI specification on GitHub, a hosted MCP server behind its AgentOS, and a published Claude Code plugin with agent skills for automating the ERP.
finops:
- has_sources: true
  method: derived
  name: Xentral Finops
  primary_unit: subscription
  service_category: ''
  slug: xentral-finops
  template: false
image: https://eu-central-1-enterprise-euc1.graphassets.com/AwA5KcKRdQcurP6TExnrjz/cmp1bwlva178v07uueip5kbla
layout: provider
mcp_servers:
- description: Remote MCP server at agent-backend.eu.xentral.com over HTTP; 27 tools listed.
  name: Xentral MCP Server
  slug: xentral
modified: '2026-07-21'
name: Xentral
nav: Providers
network: true
overview: 'Xentral publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 85 APIs, including Account API, Accounting Export API, AuthPlatform API, and 82 more. Tagged areas include Company, ERP, E-Commerce, Fulfillment, and Warehousing.


  The Xentral catalog on APIs.io includes 1 Spectral governance ruleset.


  Xentral''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Xentral Plans Pricing
  plan_count: 5
  slug: xentral-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Xentral Rate Limits
  slug: xentral-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Xentral API Rules
  rule_count: 62
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 15
  slug: xentral-rules
scopes:
- name: Xentral Scopes
  scope_count: 100
  slug: xentral-scopes
  summary_line: 100 scopes
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.26
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 61.4
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 60.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 89.4
      total: 85
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xentral/xentral-2026-08-17T083012.png
security:
- kind: authentication
  name: Xentral Authentication
  slug: xentral-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Xentral Domain Security
  slug: xentral-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 8
skills:
- name: xentral-agents
  slug: xentral-agents
  url: https://artifacts.apis.io/xentral/skills/xentral-agents.md
- name: xentral-business-model
  slug: xentral-business-model
  url: https://artifacts.apis.io/xentral/skills/xentral-business-model.md
- name: xentral-dashboards
  slug: xentral-dashboards
  url: https://artifacts.apis.io/xentral/skills/xentral-dashboards.md
- name: xentral-kpi
  slug: xentral-kpi
  url: https://artifacts.apis.io/xentral/skills/xentral-kpi.md
- name: xentral-onboarding-coach
  slug: xentral-onboarding-coach
  url: https://artifacts.apis.io/xentral/skills/xentral-onboarding-coach.md
- name: xentral-pdf-templates
  slug: xentral-pdf-templates
  url: https://artifacts.apis.io/xentral/skills/xentral-pdf-templates.md
- name: xentral-studio
  slug: xentral-studio
  url: https://artifacts.apis.io/xentral/skills/xentral-studio.md
- name: xentral-workflows
  slug: xentral-workflows
  url: https://artifacts.apis.io/xentral/skills/xentral-workflows.md
slug: xentral
tags:
- Company
- ERP
- E-Commerce
- Fulfillment
- Warehousing
- Invoicing
- Accounting
- Order
- Product
- Germany
- Real-Time
website: https://www.xentral.com/
---
