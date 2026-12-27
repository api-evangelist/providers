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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: AP bill payment management operations. Bill payments record payments made to carriers and vendors.
  name: MVMNT Bill Payments API
  phrasing_intents:
  - id: filterBillPayments
    intent: Search carrier bill payments
    question: Which carriers have I paid this month?
  - id: createBillPayment
    intent: Record a payment for carrier bills
    question: How do I pay several carrier bills in one payment?
  - id: getBillPayment
    intent: Get a bill payment
    question: What bills were paid by a given payment?
  - id: updateBillPayment
    intent: Update a bill payment
    question: Can I change the payment method on an existing payment?
  - id: deleteBillPayment
    intent: Delete a bill payment
    question: Can I undo a payment I recorded by mistake?
  - id: getBillPaymentApplications
    intent: List bills paid by a payment
    question: Which bills were paid by a particular payment?
  - id: getBillPaymentRemittanceAdvice
    intent: Generate a remittance advice
    question: Can I get a remittance advice as a PDF for a payment?
  - id: sendBillPaymentRemittance
    intent: Email a remittance advice
    question: Can I email a remittance advice to a carrier?
  phrasing_ops: 8
  slug: mvmnt-bill-payments-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: AP bill management operations. Bills represent carrier and vendor invoices to be paid.
  name: MVMNT Bills API
  phrasing_intents:
  - id: filterBills
    intent: Search accounts payable bills
    question: Which carrier bills are still awaiting approval?
  - id: createBill
    intent: Record a carrier or vendor bill
    question: How do I record a carrier invoice for a load?
  - id: getBill
    intent: Get a bill
    question: What are the details of a specific bill?
  - id: updateBill
    intent: Update a bill's details
    question: Can I change the due date on a bill after it's recorded?
  - id: deleteBill
    intent: Delete a bill
    question: How do I delete a bill that hasn't been paid yet?
  - id: approveBill
    intent: Approve a bill for payment
    question: How do I approve a bill so it can be paid?
  - id: batchApproveBills
    intent: Approve several bills at once
    question: Can I approve many bills in one request?
  - id: unapproveBill
    intent: Unapprove a bill
    question: How do I take a bill back out of payment approval?
  phrasing_ops: 11
  slug: mvmnt-bills-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Carrier contact management operations
  name: MVMNT Carrier Contacts API
  phrasing_intents:
  - id: filterCarrierContacts
    intent: Find carrier contacts
    question: Which carriers have a contact named John?
  - id: createCarrierContact
    intent: Add a carrier contact
    question: How do I add a new contact for a carrier?
  - id: getCarrierContactById
    intent: Get a carrier contact
    question: What are the details of one carrier contact?
  - id: updateCarrierContact
    intent: Update a carrier contact
    question: Can I change a carrier contact's phone number?
  - id: deleteCarrierContact
    intent: Soft delete a carrier contact
    question: How do I remove a carrier contact without deleting the contact record?
  phrasing_ops: 5
  slug: mvmnt-carrier-contacts-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Carrier factor (factoring company) management operations
  name: MVMNT Carrier Factors API
  phrasing_intents:
  - id: filterCarrierFactors
    intent: Find factoring companies
    question: Which factoring companies are set up for carriers?
  - id: createCarrierFactor
    intent: Add a factoring company
    question: How do I add a factoring company so carriers can get paid?
  - id: getCarrierFactorById
    intent: Look up a factoring company
    question: What bank details are on file for one factoring company?
  - id: updateCarrierFactor
    intent: Update a factoring company
    question: Can I change the bank account on a factoring company?
  - id: deleteCarrierFactor
    intent: Delete a factoring company
    question: How do I remove a factoring company?
  - id: getCarrierFactorBillsForPayment
    intent: List bills payable to a factor
    question: Which bills should be paid to a particular factoring company?
  phrasing_ops: 6
  slug: mvmnt-carrier-factors-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Carrier payment method management operations
  name: MVMNT Carrier Payment Methods API
  phrasing_intents:
  - id: filterCarrierPaymentMethods
    intent: List carrier payment methods
    question: Which payment methods are set up for a carrier?
  - id: createCarrierPaymentMethod
    intent: Add a payment method for a carrier
    question: How do I pay a carrier by direct deposit?
  - id: getCarrierPaymentMethodById
    intent: Get a carrier payment method
    question: What bank details are on file for a carrier's payment method?
  - id: updateCarrierPaymentMethod
    intent: Update a carrier payment method
    question: How do I change the preferred payment method for a carrier?
  - id: deleteCarrierPaymentMethod
    intent: Delete a carrier payment method
    question: How do I stop a carrier from getting paid through a payment method?
  phrasing_ops: 5
  slug: mvmnt-carrier-payment-methods-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Carrier management operations
  name: MVMNT Carriers API
  phrasing_intents:
  - id: filterCarriers
    intent: Filter carriers with AND/OR logic
    question: Can I filter carriers with AND/OR logic across several fields?
  - id: createCarrier
    intent: Create a carrier
    question: How do I add a new carrier to my organization?
  - id: getCarrierById
    intent: Get a carrier by ID
    question: What type-specific fields come back for a carrier?
  - id: updateCarrier
    intent: Update a carrier
    question: Can I change a carrier's safety rating or insurance?
  - id: deleteCarrier
    intent: Soft delete a carrier
    question: How do I remove a carrier without deleting its records?
  - id: searchCarriers
    intent: Search carriers with full-text and field filters
    question: Can I search carriers by name and type with full-text search?
  - id: getCarrierOutstandingBills
    intent: List a carrier's unpaid bills
    question: Which bills are still unpaid for a carrier?
  - id: getCarrierBillsForPayment
    intent: List bills available for payment from a carrier
    question: Which bills on a carrier can be paid right now?
  phrasing_ops: 8
  slug: mvmnt-carriers-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Company management operations
  name: MVMNT Companies API
  phrasing_intents:
  - id: filterCompanies
    intent: Find companies by filter
    question: How do I find companies that are not deleted?
  - id: createCompany
    intent: Add a company
    question: How do I add a new carrier or broker company?
  - id: getCompanyById
    intent: Get a company
    question: How do I look up one company by ID?
  - id: updateCompany
    intent: Update a company
    question: How do I change a company's address or contact?
  - id: deleteCompany
    intent: Delete a company
    question: How do I remove a company?
  phrasing_ops: 5
  slug: mvmnt-companies-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: AR credit memo management operations. Credit memos represent customer credits that can be applied to invoices.
  name: MVMNT Credit Memos API
  phrasing_intents:
  - id: filterCreditMemos
    intent: Search credit memos
    question: Which customer credit memos are still open?
  - id: createCreditMemo
    intent: Create a customer credit memo
    question: How do I issue a refund to a customer as a credit memo?
  - id: getCreditMemo
    intent: Get a credit memo and its applications
    question: How much of a credit memo has been applied to invoices?
  - id: updateCreditMemo
    intent: Update a credit memo
    question: Can I change the notes on an existing credit memo?
  - id: voidCreditMemo
    intent: Void a credit memo
    question: How do I cancel a credit memo that hasn't been applied yet?
  - id: applyCreditMemo
    intent: Apply a credit memo to an invoice
    question: How do I apply a credit to an invoice?
  - id: getCreditMemoApplications
    intent: List applications of a credit memo
    question: Which invoices has a credit memo been applied to?
  - id: unapplyCreditMemo
    intent: Remove a credit application from an invoice
    question: How do I take a credit back off an invoice?
  phrasing_ops: 8
  slug: mvmnt-credit-memos-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Customer contact management operations
  name: MVMNT Customer Contacts API
  phrasing_intents:
  - id: filterCustomerContacts
    intent: Find customer contacts
    question: How do I find the contacts on a customer account?
  - id: createCustomerContact
    intent: Add a contact to a customer
    question: How do I add a contact person to a customer account?
  - id: getCustomerContactById
    intent: Get a customer contact
    question: How do I look up one customer contact by ID?
  - id: updateCustomerContact
    intent: Update a customer contact
    question: How do I change the phone extension on an existing customer contact?
  - id: deleteCustomerContact
    intent: Delete a customer contact
    question: How do I remove a contact from a customer account?
  phrasing_ops: 5
  slug: mvmnt-customer-contacts-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Customer management operations
  name: MVMNT Customers API
  phrasing_intents:
  - id: filterCustomers
    intent: Filter customers with AND/OR logic
    question: How do I find customers that match several criteria with AND/OR logic?
  - id: createCustomer
    intent: Create a customer account
    question: How do I add a new customer to my organization?
  - id: getCustomer
    intent: Get a customer by ID or client key
    question: How do I look up a customer when I only have their client key?
  - id: updateCustomer
    intent: Update a customer's details
    question: How do I change a customer's status or credit limit?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I delete a customer I no longer work with?
  - id: searchCustomers
    intent: Search customers with full-text and field filters
    question: How do I find customers by name or industry with full-text search?
  - id: getCustomerPayments
    intent: List a customer's payments
    question: Which payments have come in from a particular customer?
  - id: getCustomerOutstandingInvoices
    intent: List a customer's unpaid invoices
    question: Which invoices from a customer are still awaiting payment?
  phrasing_ops: 8
  slug: mvmnt-customers-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Document management operations. Documents are files (PDFs, images) that can be attached to orders, loads, or services.
  name: MVMNT Documents API
  phrasing_intents:
  - id: filterDocuments
    intent: Search uploaded documents
    question: Can I find all the invoices that were uploaded?
  - id: createDocument
    intent: Create a document and get an upload URL
    question: How do I upload a bill of lading to MVMNT?
  - id: getDocument
    intent: Get a document's metadata and download URL
    question: Where do I get the download link for an uploaded document?
  - id: updateDocument
    intent: Update a document's metadata
    question: Can I change the tags on a document after it's uploaded?
  - id: deleteDocument
    intent: Soft delete a document
    question: Can I remove a document record without deleting the file?
  phrasing_ops: 5
  slug: mvmnt-documents-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: AR invoice management operations. Invoices represent customer billing for shipment services.
  name: MVMNT Invoices API
  phrasing_intents:
  - id: filterInvoices
    intent: Find accounts receivable invoices
    question: Which freight invoices are still unpaid?
  - id: createInvoice
    intent: Create an invoice for an order
    question: How do I invoice a delivered order?
  - id: getInvoice
    intent: Get an invoice
    question: What are the payment and credit details on an invoice?
  - id: updateInvoice
    intent: Update an invoice's due date or reference
    question: Can I change the due date on an invoice?
  - id: voidInvoice
    intent: Void an invoice
    question: Can I cancel an invoice that has payments on it?
  - id: markInvoiceAwaiting
    intent: Mark an invoice as ready for payment
    question: How do I make an invoice ready to collect payment?
  - id: sendInvoiceEmail
    intent: Email an invoice to a customer
    question: How do I email an invoice to a customer?
  - id: getInvoicePayments
    intent: List payments on an invoice
    question: Which payments have been applied to an invoice?
  phrasing_ops: 11
  slug: mvmnt-invoices-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Load management operations. Loads represent carrier execution - which carrier is moving the freight.
  name: MVMNT Loads API
  phrasing_intents:
  - id: filterLoads
    intent: Search freight loads
    question: How do I find loads for a shipment?
  - id: createLoad
    intent: Create a load for a shipment
    question: How do I add a load to an existing shipment?
  - id: getLoad
    intent: Get a load and its carriers
    question: What carriers and stops are on a load?
  - id: updateLoad
    intent: Update load details
    question: Can I change a load's mode from LTL to TL?
  - id: deleteLoad
    intent: Soft delete a load
    question: How do I delete a load from my freight portal?
  - id: addCarrierToLoad
    intent: Add a carrier to a load
    question: How do I split a load between several carriers?
  - id: rebookLoad
    intent: Replace a TONU'd load
    question: How do I create a replacement load after a carrier TONU'd?
  - id: getLoadCarrier
    intent: Get one carrier assignment on a load
    question: What driver and truck number does a specific carrier assignment have?
  phrasing_ops: 11
  slug: mvmnt-loads-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Location contact management operations
  name: MVMNT Location Contacts API
  phrasing_intents:
  - id: filterLocationContacts
    intent: Find contact records on a location
    question: Who is the billing contact for a given location?
  - id: createLocationContact
    intent: Link a contact to a location
    question: How do I add a contact as the primary contact at a location?
  - id: getLocationContactById
    intent: Get a location contact
    question: What roles does a specific location contact have?
  - id: updateLocationContact
    intent: Change a location contact's roles or primary status
    question: Can I make a different contact the primary contact at a location?
  - id: deleteLocationContact
    intent: Delete a location contact
    question: How do I remove a contact from a location?
  phrasing_ops: 5
  slug: mvmnt-location-contacts-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Location management operations
  name: MVMNT Locations API
  phrasing_intents:
  - id: filterLocations
    intent: Filter locations with AND/OR logic
    question: Can I filter locations with AND/OR logic across fields?
  - id: createLocation
    intent: Create a location for a customer
    question: How do I add a pickup or delivery location for a customer?
  - id: getLocationById
    intent: Get a location by ID
    question: What are the details of one location?
  - id: updateLocation
    intent: Update a location
    question: Can I change the notes on an existing location?
  - id: deleteLocation
    intent: Soft delete a location
    question: How do I remove a location without deleting it permanently?
  - id: searchLocations
    intent: Search locations with full-text and geo search
    question: Can I search locations by name with full-text search?
  phrasing_ops: 6
  slug: mvmnt-locations-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Payment term management operations
  name: MVMNT Payment Terms API
  phrasing_intents:
  - id: filterPaymentTerms
    intent: Filter payment terms
    question: Which payment terms are set up for quick pay?
  - id: createPaymentTerm
    intent: Create a payment term
    question: How do I set up a new payment term for my organization?
  - id: getPaymentTerm
    intent: Get a payment term
    question: What are the days to pay and quick pay fee on a payment term?
  - id: updatePaymentTerm
    intent: Update a payment term
    question: Can I change the days to pay on an existing payment term?
  - id: deletePaymentTerm
    intent: Soft delete a payment term
    question: How do I retire a payment term without deleting it?
  phrasing_ops: 5
  slug: mvmnt-payment-terms-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: AR payment management operations. Payments represent received customer payments applied to invoices.
  name: MVMNT Payments API
  phrasing_intents:
  - id: filterPayments
    intent: Search accounts receivable payments
    question: How do I find payments made by a particular customer?
  - id: createPayment
    intent: Record a customer payment against invoices
    question: How do I record a customer's check or wire payment against open invoices?
  - id: getPayment
    intent: Get a payment and its applications
    question: What invoices and credits were applied to a specific payment?
  - id: updatePayment
    intent: Update a payment's details or applications
    question: Can I change the payment date or method on an existing payment?
  - id: deletePayment
    intent: Delete a payment and remove its applications
    question: How do I remove a payment record and all of its invoice applications?
  - id: getPaymentApplications
    intent: List invoice applications on a payment
    question: Which invoices were paid by a given payment?
  phrasing_ops: 6
  slug: mvmnt-payments-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Quote management operations. Quotes are pricing requests/responses that can be converted to shipments.
  name: MVMNT Quotes API
  phrasing_intents:
  - id: filterQuotes
    intent: Search freight quotes
    question: Which freight quotes are still in draft or quoted?
  - id: createQuote
    intent: Create a freight quote
    question: How do I create a quote for a customer's freight order?
  - id: getQuote
    intent: Get a freight quote
    question: What stops and freight details are in a quote?
  - id: updateQuote
    intent: Update a freight quote
    question: How do I mark a quote as won or lost?
  - id: deleteQuote
    intent: Delete a freight quote
    question: Can I soft delete a quote I no longer need?
  - id: convertQuoteToShipment
    intent: Convert a quote to a shipment
    question: How do I turn an accepted quote into a shipment?
  phrasing_ops: 6
  slug: mvmnt-quotes-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Saved search management operations
  name: MVMNT Saved Searches API
  phrasing_intents:
  - id: filterSavedSearches
    intent: Filter saved searches
    question: Which saved searches match a set of criteria?
  - id: createSavedSearch
    intent: Create a saved search
    question: How do I save a search so I can run it again later?
  - id: getSavedSearch
    intent: Get a saved search
    question: How do I view the criteria of one saved search?
  - id: updateSavedSearch
    intent: Update a saved search
    question: Can I rename a saved search or change its config?
  - id: deleteSavedSearch
    intent: Delete a saved search
    question: How do I permanently delete a saved search?
  phrasing_ops: 5
  slug: mvmnt-saved-searches-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Global search operations
  name: MVMNT Search API
  phrasing_intents:
  - id: globalSearch
    intent: Search across shipments, customers, carriers and more
    question: How do I find a shipment, customer or carrier by name or ID?
  phrasing_ops: 1
  slug: mvmnt-search-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Service (vended service) management operations. Services represent non-carrier vendor work (drayage, customs, warehousing).
  name: MVMNT Services API
  phrasing_intents:
  - id: filterServices
    intent: Find freight services
    question: Which freight services are still awaiting an invoice?
  - id: createService
    intent: Add a service to a shipment
    question: How do I add a vendor service to an existing shipment?
  - id: getService
    intent: Get a freight service
    question: What vendor and charges are on a freight service?
  - id: updateService
    intent: Update a freight service
    question: Can I change the scheduled date of a freight service?
  - id: deleteService
    intent: Delete a freight service
    question: Can I delete a freight service that has already been paid?
  phrasing_ops: 5
  slug: mvmnt-services-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Shipment tracking and management operations. Shipments contain orders, loads, and services.
  name: MVMNT Shipments API
  phrasing_intents:
  - id: trackShipments
    intent: Find a shipment by its reference number
    question: How do I find a shipment by its BOL number?
  - id: filterShipments
    intent: Filter shipments by status or date
    question: Which shipments are still active and not delivered or canceled?
  - id: createShipment
    intent: Create a shipment with orders and loads
    question: How do I create a new freight shipment with orders and loads?
  - id: getShipment
    intent: Get a shipment and its orders, loads and services
    question: How do I look up a shipment and see all its orders and loads?
  - id: updateShipment
    intent: Update a shipment's customer or rep
    question: Can I change the customer or customer rep on an existing shipment?
  - id: deleteShipment
    intent: Soft delete a shipment
    question: How do I soft delete a shipment and its orders?
  - id: cancelShipment
    intent: Cancel a shipment and its orders
    question: How do I cancel a shipment that hasn't been delivered yet?
  - id: uncancelShipment
    intent: Reactivate a canceled shipment
    question: Can I undo a canceled shipment?
  phrasing_ops: 12
  slug: mvmnt-shipments-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Team management operations
  name: MVMNT Teams API
  phrasing_intents:
  - id: filterTeams
    intent: Filter freight teams
    question: Which freight teams match a complex filter, like teams with a certain key?
  - id: createTeam
    intent: Create a freight team
    question: How do I create a new team for my freight brokerage?
  - id: getTeam
    intent: Get a freight team
    question: How do I look up a freight team by its client key?
  - id: updateTeam
    intent: Update a freight team
    question: How do I rename a freight team?
  - id: deleteTeam
    intent: Soft delete a freight team
    question: How do I delete a team without losing its data?
  phrasing_ops: 5
  slug: mvmnt-teams-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: User management operations
  name: MVMNT Users API
  phrasing_intents:
  - id: filterUsers
    intent: Filter users with AND/OR logic
    question: How do I find users who belong to a certain team using AND/OR logic?
  - id: createUser
    intent: Create a user in the organization
    question: How do I add a new driver or broker to my organization?
  - id: getUser
    intent: Get a user by ID or client key
    question: How do I look up a user when I only have their client key?
  - id: updateUser
    intent: Update a user's fields
    question: How do I change a user's phone number or roles?
  - id: deleteUser
    intent: Soft delete a user
    question: How do I deactivate a user without deleting their record?
  - id: searchUsers
    intent: Search users with full-text and field filters
    question: How do I find users by name or email with full-text search?
  phrasing_ops: 6
  slug: mvmnt-users-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Vendor contact management operations
  name: MVMNT Vendor Contacts API
  phrasing_intents:
  - id: filterVendorContacts
    intent: Search vendor contacts
    question: How do I find the contacts at a carrier or shipper?
  - id: createVendorContact
    intent: Add a contact for a vendor
    question: How do I add a contact person at a carrier?
  - id: getVendorContactById
    intent: Get a vendor contact
    question: How do I look up one vendor contact by ID?
  - id: updateVendorContact
    intent: Update a vendor contact
    question: How do I change a vendor contact's phone number?
  - id: deleteVendorContact
    intent: Delete a vendor contact
    question: How do I remove a contact from a vendor?
  phrasing_ops: 5
  slug: mvmnt-vendor-contacts-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Vendor payment method management operations
  name: MVMNT Vendor Payment Methods API
  phrasing_intents:
  - id: filterVendorPaymentMethods
    intent: List vendor payment methods
    question: Which payment methods are set up to pay a given vendor?
  - id: createVendorPaymentMethod
    intent: Add a payment method for a vendor
    question: How do I set up direct deposit for a carrier?
  - id: getVendorPaymentMethodById
    intent: Get a vendor payment method
    question: What bank details are on file for a vendor?
  - id: updateVendorPaymentMethod
    intent: Update a vendor payment method
    question: Can I change the preferred payment method for a vendor?
  - id: deleteVendorPaymentMethod
    intent: Delete a vendor payment method
    question: How do I stop paying a vendor by removing one of their payment methods?
  phrasing_ops: 5
  slug: mvmnt-vendor-payment-methods-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: Vendor management operations
  name: MVMNT Vendors API
  phrasing_intents:
  - id: filterVendors
    intent: Filter vendors with AND/OR logic
    question: How do I find vendors that match several criteria at once?
  - id: createVendor
    intent: Create a vendor
    question: How do I add a new vendor to my organization?
  - id: getVendorById
    intent: Get a vendor
    question: How do I look up one vendor by its ID?
  - id: updateVendor
    intent: Update a vendor
    question: How do I change a vendor's email or phone number?
  - id: deleteVendor
    intent: Soft delete a vendor
    question: How do I remove a vendor from my organization?
  - id: searchVendors
    intent: Search vendors with full-text and field filters
    question: How do I search vendors by name or address?
  - id: getVendorOutstandingBills
    intent: List a vendor's unpaid bills
    question: Which bills has a vendor not paid yet?
  - id: getVendorBillsForPayment
    intent: List bills available to pay for a vendor
    question: Which bills from a vendor can I pay right now?
  phrasing_ops: 8
  slug: mvmnt-vendors-api
- baseURL: https://api.mvmnt.io/v1
  baseurl_source: declared
  description: The Event Notifications API from MVMNT — 0 operation(s) for event notifications.
  name: MVMNT Event Notifications API
  slug: mvmnt-event-notifications-api
artifact_total: 69
asyncapis:
- description: AsyncAPI description of MVMNT's outbound webhook surface, generated by API Evangelist from the real webhook definition and event enum in the MVMNT OpenAPI 3.1 description. MVMNT POSTs a WebhookDeliver
  name: MVMNT Webhooks
  slug: mvmnt-webhooks-asyncapi
- description: ''
  name: Mvmnt Webhooks
  slug: mvmnt-webhooks
collections:
- collection_type: open
  name: MVMNT Bill Payments API
  slug: open-mvmnt-bill-payments-api
- collection_type: open
  name: MVMNT Bill Payments Bills API
  slug: open-mvmnt-bills-api
- collection_type: open
  name: MVMNT Bill Payments Carrier Contacts API
  slug: open-mvmnt-carrier-contacts-api
- collection_type: open
  name: MVMNT Bill Payments Carrier Factors API
  slug: open-mvmnt-carrier-factors-api
- collection_type: open
  name: MVMNT Bill Payments Carrier Payment Methods API
  slug: open-mvmnt-carrier-payment-methods-api
- collection_type: open
  name: MVMNT Bill Payments Carriers API
  slug: open-mvmnt-carriers-api
- collection_type: open
  name: MVMNT Bill Payments Companies API
  slug: open-mvmnt-companies-api
- collection_type: open
  name: MVMNT Bill Payments Credit Memos API
  slug: open-mvmnt-credit-memos-api
- collection_type: open
  name: MVMNT Bill Payments Customer Contacts API
  slug: open-mvmnt-customer-contacts-api
- collection_type: open
  name: MVMNT Bill Payments Customers API
  slug: open-mvmnt-customers-api
- collection_type: open
  name: MVMNT Bill Payments Documents API
  slug: open-mvmnt-documents-api
- collection_type: open
  name: MVMNT Bill Payments Invoices API
  slug: open-mvmnt-invoices-api
- collection_type: open
  name: MVMNT Bill Payments Loads API
  slug: open-mvmnt-loads-api
- collection_type: open
  name: MVMNT Bill Payments Location Contacts API
  slug: open-mvmnt-location-contacts-api
- collection_type: open
  name: MVMNT Bill Payments Locations API
  slug: open-mvmnt-locations-api
- collection_type: open
  name: MVMNT Bill Payments Payment Terms API
  slug: open-mvmnt-payment-terms-api
- collection_type: open
  name: MVMNT Bill Payments API
  slug: open-mvmnt-payments-api
- collection_type: open
  name: MVMNT Bill Payments Quotes API
  slug: open-mvmnt-quotes-api
- collection_type: open
  name: MVMNT Bill Payments Saved Searches API
  slug: open-mvmnt-saved-searches-api
- collection_type: open
  name: MVMNT Bill Payments Search API
  slug: open-mvmnt-search-api
- collection_type: open
  name: MVMNT Bill Payments Services API
  slug: open-mvmnt-services-api
- collection_type: open
  name: MVMNT Bill Payments Shipments API
  slug: open-mvmnt-shipments-api
- collection_type: open
  name: MVMNT Bill Payments Teams API
  slug: open-mvmnt-teams-api
- collection_type: open
  name: MVMNT Bill Payments Users API
  slug: open-mvmnt-users-api
- collection_type: open
  name: MVMNT Bill Payments Vendor Contacts API
  slug: open-mvmnt-vendor-contacts-api
- collection_type: open
  name: MVMNT Bill Payments Vendor Payment Methods API
  slug: open-mvmnt-vendor-payment-methods-api
- collection_type: open
  name: MVMNT Bill Payments Vendors API
  slug: open-mvmnt-vendors-api
common:
- group: operate
  href: https://artifacts.apis.io/mvmnt/rate-limits/mvmnt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mvmnt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mvmnt/plans/mvmnt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mvmnt-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mvmnt/capabilities/mvmnt-capability-edges.yml
  title: MVMNT Business Capability Map
  type: CapabilityMap
  url: capabilities/mvmnt-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mvmnt.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mvmnt.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mvmnt.io/apis/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mvmnt.io/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.mvmnt.io
- group: company
  title: ''
  type: Blog
  url: https://mvmnt.io/product-updates
- group: commercial
  title: ''
  type: Pricing
  url: https://mvmnt.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://mvmnt.io/signup
- group: start
  title: ''
  type: Login
  url: https://tms.mvmnt.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mvmnt.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mvmnt.io/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://mvmnt.io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mvmnt.io
- group: auth
  href: https://artifacts.apis.io/mvmnt/authentication/mvmnt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mvmnt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mvmnt/scopes/mvmnt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mvmnt-scopes.yml
- group: design
  href: https://artifacts.apis.io/mvmnt/conventions/mvmnt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mvmnt-conventions.yml
- group: design
  href: https://artifacts.apis.io/mvmnt/errors/mvmnt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mvmnt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mvmnt/lifecycle/mvmnt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mvmnt-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mvmnt/changelog/mvmnt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mvmnt-changelog.yml
- group: design
  href: https://artifacts.apis.io/mvmnt/data-model/mvmnt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mvmnt-data-model.yml
- group: design
  href: https://artifacts.apis.io/mvmnt/conformance/mvmnt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mvmnt-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mvmnt/security/mvmnt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mvmnt-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mvmnt/mcp/mvmnt-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mvmnt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mvmnt/llms/mvmnt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mvmnt-llms.txt
- group: other
  href: https://artifacts.apis.io/mvmnt/overlays/mvmnt-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mvmnt-openapi-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/mvmnt/asyncapi/mvmnt-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/mvmnt-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/mvmnt/asyncapi/mvmnt-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mvmnt-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mvmnt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/mvmnt/terms/mvmnt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mvmnt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mvmnt/privacy/mvmnt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mvmnt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mvmnt/eligibility/mvmnt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mvmnt-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mvmnt/data-license/mvmnt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mvmnt-data-license.yml
created: '2026-07-17'
description: 'MVMNT is a freight-brokerage transportation management system (TMS) for midmarket and small freight brokers and shippers. Its REST API (OpenAPI 3.1) and real-time webhooks let teams automate freight workflows end to end: managing customers, carriers, companies, loads, shipments, and quotes, and running accounts-receivable/accounts-payable finance (invoices, bills, payments, credit memos) so the MVMNT TMS stays in sync with internal systems. The API uses OAuth 2.0 client-credentials auth, cursor pagination, PATCH partial updates, soft deletes, and a webhook event catalog covering entity, shipment, and financial events.'
finops:
- has_sources: true
  method: derived
  name: MVMNT Finops
  primary_unit: user/month, billed annually
  service_category: ''
  slug: mvmnt-finops
  template: false
image: https://assets.mvmnt.io/xlarge_TMS_Mailer_5d2683a118.webp
layout: provider
modified: '2026-07-20'
name: MVMNT
nav: Providers
network: true
overview: 'MVMNT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Bill Payments API, Bills API, Carrier Contacts API, and 25 more. Tagged areas include Freight, Logistics, Transportation Management System, Supply Chain, and Shipping.


  The MVMNT catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  MVMNT''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: MVMNT Plans Pricing
  plan_count: 6
  slug: mvmnt-plans-pricing
- name: MVMNT Price Estimates
  plan_count: 0
  slug: mvmnt-price-estimates
random_paper: 2
rate_limits:
- limit_count: 0
  name: MVMNT Rate Limits
  slug: mvmnt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: MVMNT API Rules
  rule_count: 71
  severity_counts:
    error: 60
    hint: 0
    info: 3
    warn: 8
  slug: mvmnt-rules
scopes:
- name: MVMNT Scopes
  scope_count: 1
  slug: mvmnt-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.38
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 74.2
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 61.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 96.4
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mvmnt/mvmnt-2026-08-07T184459.png
security:
- kind: authentication
  name: MVMNT Authentication
  slug: mvmnt-authentication
  summary_line: oauth2/http · 1 scheme
- kind: domain-security
  name: MVMNT Domain Security
  slug: mvmnt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Book a load with a carrier
  slug: mvmnt-book-load-with-carrier
  url: https://artifacts.apis.io/mvmnt/skills/mvmnt-book-load-with-carrier.md
- name: Invoice a shipment and collect
  slug: mvmnt-invoice-and-collect
  url: https://artifacts.apis.io/mvmnt/skills/mvmnt-invoice-and-collect.md
- name: Onboard a carrier
  slug: mvmnt-onboard-carrier
  url: https://artifacts.apis.io/mvmnt/skills/mvmnt-onboard-carrier.md
- name: Quote to shipment
  slug: mvmnt-quote-to-shipment
  url: https://artifacts.apis.io/mvmnt/skills/mvmnt-quote-to-shipment.md
slug: mvmnt
tags:
- Freight
- Logistics
- Transportation Management System
- Supply Chain
- Shipping
- Payments
- Company
- Freight Brokerage
website: https://mvmnt.io
---
