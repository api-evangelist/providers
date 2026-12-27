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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 190
  human_in_the_loop: 4
  name: Block Agentic Access
  operation_count: 340
  slug: block-agentic-access
  summary_line: 340 operations · 190 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: Manage product catalog
  name: Block Catalog API
  phrasing_intents:
  - id: BatchDeleteCatalogObjects
    intent: Delete several catalog objects at once
    question: How do I delete a batch of items and their variations in one call?
  - id: BatchRetrieveCatalogObjects
    intent: Retrieve several catalog objects by ID
    question: Can I fetch a set of catalog items and their variations by ID in a single request?
  - id: BatchUpsertCatalogObjects
    intent: Create or update many catalog objects in batches
    question: How do I insert or update up to 10,000 catalog objects in batches?
  - id: CreateCatalogImage
    intent: Upload an image for a catalog object
    question: How do I upload an image file to be linked to a catalog item?
  - id: UpdateCatalogImage
    intent: Replace an existing catalog image
    question: How do I replace the image on a catalog object?
  - id: CatalogInfo
    intent: Get catalog API limits and details
    question: What are the batch size limits for the catalog API?
  - id: ListCatalog
    intent: List catalog objects of certain types
    question: How do I list all items, categories and taxes in my catalog?
  - id: UpsertCatalogObject
    intent: Create or replace a catalog object
    question: How do I create a new catalog item or update an existing one?
  phrasing_ops: 15
  slug: block-catalog-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: Customer management and engagement
  name: Block Customers API
  phrasing_intents:
  - id: ListCustomers
    intent: List customer profiles
    question: How do I list all customer profiles in my Square account?
  - id: CreateCustomer
    intent: Create a customer profile
    question: How do I create a new customer profile for a new shopper?
  - id: BulkCreateCustomers
    intent: Create many customer profiles at once
    question: Can I create a batch of customer profiles in one request?
  - id: BulkDeleteCustomers
    intent: Delete many customer profiles at once
    question: Can I delete several customer profiles in a single request?
  - id: BulkRetrieveCustomers
    intent: Retrieve many customer profiles at once
    question: Can I fetch several customer profiles by their IDs in one request?
  - id: BulkUpdateCustomers
    intent: Update many customer profiles at once
    question: Can I update several customer profiles in one request?
  - id: SearchCustomers
    intent: Search customer profiles
    question: How do I find customers by email address or phone number?
  - id: DeleteCustomer
    intent: Delete a customer profile
    question: How do I delete a customer profile from my account?
  phrasing_ops: 16
  slug: block-customers-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: Merchant and location data
  name: Block Merchants API
  phrasing_intents:
  - id: ListMerchants
    intent: List the merchant behind a token
    question: Which merchant does my access token belong to?
  - id: RetrieveMerchant
    intent: Get a merchant by ID
    question: How do I look up a merchant's details from its ID?
  - id: list-locations
    intent: List all of a seller's locations
    question: What locations does a seller have, including inactive ones?
  phrasing_ops: 3
  slug: block-merchants-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: Create and manage orders
  name: Block Orders API
  phrasing_intents:
  - id: CreateOrder
    intent: Create a new order
    question: How do I create an order for a customer's products?
  - id: BatchRetrieveOrders
    intent: Retrieve several orders by ID
    question: Can I fetch a batch of orders by their IDs?
  - id: CalculateOrder
    intent: Preview order pricing without creating it
    question: Can I preview the total of an order before creating it?
  - id: CloneOrder
    intent: Duplicate an existing order
    question: Can I make a draft copy of an order to edit?
  - id: SearchOrders
    intent: Search orders across locations
    question: How do I find orders across several locations?
  - id: RetrieveOrder
    intent: Get an order by ID
    question: How do I look up one order by its ID?
  - id: UpdateOrder
    intent: Update an open order
    question: Can I change the line items on an order that hasn't been paid yet?
  - id: PayOrder
    intent: Pay for an order with payments
    question: How do I pay for an order with approved payments?
  phrasing_ops: 9
  slug: block-orders-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: Process and manage payments
  name: Block Payments API
  phrasing_intents:
  - id: ListPayments
    intent: List payments taken by the account
    question: Which payments has my account taken over a date range?
  - id: CreatePayment
    intent: Charge a card or record an offline payment
    question: How do I charge a card using a payment token?
  - id: CancelPaymentByIdempotencyKey
    intent: Cancel a payment by idempotency key
    question: My payment request failed, can I cancel it by its idempotency key?
  - id: GetPayment
    intent: Get a payment
    question: What are the details of a specific payment?
  - id: UpdatePayment
    intent: Update an approved payment's amount or tip
    question: Can I change the amount of a payment that is already approved?
  - id: CancelPayment
    intent: Void an approved payment
    question: How do I void a payment that was approved but not yet captured?
  - id: CompletePayment
    intent: Capture an approved payment
    question: How do I capture an approved payment that is waiting to be completed?
  - id: list-payments
    intent: List payments (legacy endpoint)
    question: Is there an older endpoint that lists payments by date range?
  phrasing_ops: 10
  slug: block-payments-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The BookingCustomAttributes API from Block — 6 operation(s) for bookingcustomattributes.
  name: Block Booking Custom Attributes API
  phrasing_intents:
  - id: ListBookingCustomAttributeDefinitions
    intent: List custom attributes defined for appointments
    question: Which custom attributes are defined for appointments bookings?
  - id: CreateBookingCustomAttributeDefinition
    intent: Create a custom attribute definition for appointments
    question: How do I add a custom field to appointments bookings?
  - id: DeleteBookingCustomAttributeDefinition
    intent: Delete a custom attribute definition for appointments
    question: How do I remove a custom attribute definition from appointments bookings?
  - id: RetrieveBookingCustomAttributeDefinition
    intent: Get one custom attribute definition for appointments
    question: What schema does a particular booking custom attribute have?
  - id: UpdateBookingCustomAttributeDefinition
    intent: Update a custom attribute definition for appointments
    question: How do I change the schema of an existing booking custom attribute?
  - id: BulkDeleteBookingCustomAttributes
    intent: Delete custom attributes from many appointments
    question: Can I clear custom attribute values from several appointments at once?
  - id: BulkUpsertBookingCustomAttributes
    intent: Set custom attributes on many appointments
    question: How do I set custom attribute values on a batch of appointments?
  - id: ListBookingCustomAttributes
    intent: List custom attributes on an appointment
    question: What custom attributes are set on a particular appointment?
  phrasing_ops: 11
  slug: block-bookingcustomattributes-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Bookings API from Block — 11 operation(s) for bookings.
  name: Block Bookings API
  phrasing_intents:
  - id: ListBookings
    intent: List appointments
    question: Which appointments have been booked at my salon?
  - id: CreateBooking
    intent: Book an appointment
    question: How do I book a customer in for a service?
  - id: SearchAvailability
    intent: Check appointment availability
    question: When is a team member free for an appointment?
  - id: BulkRetrieveBookings
    intent: Retrieve several appointments
    question: Can I fetch multiple appointments by their IDs at once?
  - id: RetrieveBusinessBookingProfile
    intent: Get the business booking profile
    question: What are the business-wide appointment settings?
  - id: ListLocationBookingProfiles
    intent: List location booking profiles
    question: Which locations have their own appointment profiles?
  - id: RetrieveLocationBookingProfile
    intent: Get a location's booking profile
    question: What are the appointment settings for one location?
  - id: ListTeamMemberBookingProfiles
    intent: List team member booking profiles
    question: Which staff members are available to book?
  phrasing_ops: 13
  slug: block-bookings-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Cards API from Block — 3 operation(s) for cards.
  name: Block Cards API
  phrasing_intents:
  - id: ListCards
    intent: List cards on file
    question: Which cards are on file for my account?
  - id: CreateCard
    intent: Add a card to a merchant's file
    question: How do I save a card to a merchant's account for future charges?
  - id: RetrieveCard
    intent: Get a card on file
    question: What are the details of a specific card on file?
  - id: DisableCard
    intent: Disable a card on file
    question: How do I stop a card from being charged?
  phrasing_ops: 4
  slug: block-cards-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Channels API from Block — 3 operation(s) for channels.
  name: Block Channels API
  phrasing_intents:
  - id: ListChannels
    intent: List payment channels
    question: Which payment channels are set up for my Square account?
  - id: BulkRetrieveChannels
    intent: Retrieve several payment channels
    question: Can I fetch a batch of payment channels by id at once?
  - id: RetrieveChannel
    intent: Get a payment channel
    question: What are the details of one payment channel?
  phrasing_ops: 3
  slug: block-channels-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Checkout API from Block — 5 operation(s) for checkout.
  name: Block Checkout API
  phrasing_intents:
  - id: CreateCheckout
    intent: Create a checkout link for a location
    question: How do I send a customer a checkout link to pay for an order at my store?
  - id: RetrieveLocationSettings
    intent: Get a location's hosted checkout settings
    question: What settings are configured for the hosted checkout page at a location?
  - id: UpdateLocationSettings
    intent: Update a location's hosted checkout settings
    question: How do I change the hosted checkout settings for one location?
  - id: RetrieveMerchantSettings
    intent: Get the merchant's hosted checkout settings
    question: What are the merchant-wide settings for the hosted checkout page?
  - id: UpdateMerchantSettings
    intent: Update the merchant's hosted checkout settings
    question: How do I change the hosted checkout settings for the whole business?
  - id: ListPaymentLinks
    intent: List hosted payment links
    question: Which payment links have I created for online checkout?
  - id: CreatePaymentLink
    intent: Create a hosted checkout page
    question: How do I generate a shareable checkout page for a customer?
  - id: DeletePaymentLink
    intent: Delete a hosted payment link
    question: How do I remove a checkout link I no longer need?
  phrasing_ops: 10
  slug: block-checkout-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The CustomerCustomAttributes API from Block — 5 operation(s) for customercustomattributes.
  name: Block Customer Custom Attributes API
  phrasing_intents:
  - id: ListCustomerCustomAttributeDefinitions
    intent: List custom attribute definitions
    question: Which custom attributes can I define for my customer profiles?
  - id: CreateCustomerCustomAttributeDefinition
    intent: Create a customer custom attribute definition
    question: How do I add a custom field to customer profiles?
  - id: DeleteCustomerCustomAttributeDefinition
    intent: Delete a customer custom attribute definition
    question: Does deleting a custom attribute definition also remove it from customer profiles?
  - id: RetrieveCustomerCustomAttributeDefinition
    intent: Get a customer custom attribute definition
    question: What visibility and schema does a custom attribute definition have?
  - id: UpdateCustomerCustomAttributeDefinition
    intent: Update a customer custom attribute definition
    question: Can I rename or change the visibility of an existing custom attribute?
  - id: BulkUpsertCustomerCustomAttributes
    intent: Set custom attributes on many customers at once
    question: Can I set custom attributes on several customer profiles in one request?
  - id: ListCustomerCustomAttributes
    intent: List custom attributes on a customer
    question: What custom attributes are set on a particular customer?
  - id: DeleteCustomerCustomAttribute
    intent: Remove a custom attribute from a customer
    question: How do I clear a custom attribute value from a customer?
  phrasing_ops: 10
  slug: block-customercustomattributes-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Devices API from Block — 4 operation(s) for devices.
  name: Block Devices API
  phrasing_intents:
  - id: ListDevices
    intent: List Terminal devices
    question: Which Square Terminal devices are registered to my account?
  - id: ListDeviceCodes
    intent: List device pairing codes
    question: What device pairing codes have I issued?
  - id: CreateDeviceCode
    intent: Create a device pairing code
    question: How do I generate a code for a customer to pair their Terminal?
  - id: GetDeviceCode
    intent: Get a device pairing code
    question: What are the details of a specific device pairing code?
  - id: GetDevice
    intent: Get a Terminal device
    question: What is the status of a specific Terminal device?
  phrasing_ops: 5
  slug: block-devices-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Disputes API from Block — 8 operation(s) for disputes.
  name: Block Disputes API
  phrasing_intents:
  - id: ListDisputes
    intent: List chargeback disputes
    question: Which chargeback disputes does my account have?
  - id: RetrieveDispute
    intent: Get a chargeback dispute
    question: What are the details of one chargeback dispute?
  - id: AcceptDispute
    intent: Accept a chargeback and pay the cardholder
    question: How do I lose a chargeback and pay the cardholder?
  - id: ListDisputeEvidence
    intent: List evidence files for a dispute
    question: What evidence files have I uploaded for a dispute?
  - id: CreateDisputeEvidenceFile
    intent: Upload a file as dispute evidence
    question: How do I upload a receipt as evidence in a chargeback?
  - id: CreateDisputeEvidenceText
    intent: Add text as dispute evidence
    question: Can I add a note as evidence in a chargeback?
  - id: DeleteDisputeEvidence
    intent: Remove evidence from a dispute
    question: How do I take a file out of a chargeback?
  - id: RetrieveDisputeEvidence
    intent: Get evidence metadata for a dispute
    question: What metadata is stored for one piece of dispute evidence?
  phrasing_ops: 9
  slug: block-disputes-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Employees API from Block — 2 operation(s) for employees.
  name: Block Employees API
  phrasing_intents:
  - id: ListEmployees
    intent: List employees
    question: Which employees are on the payroll?
  - id: RetrieveEmployee
    intent: Get an employee
    question: What are the details of one employee?
  phrasing_ops: 2
  slug: block-employees-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Events API from Block — 4 operation(s) for events.
  name: Block Events API
  phrasing_intents:
  - id: SearchEvents
    intent: Search Square API events
    question: Can I pull Square events from the last 28 days?
  - id: DisableEvents
    intent: Disable events for a time period
    question: How do I stop events from being searchable for a while?
  - id: EnableEvents
    intent: Enable events for searching
    question: How do I make events searchable again?
  - id: ListEventTypes
    intent: List event types for webhooks
    question: What event types can I subscribe to as webhooks?
  phrasing_ops: 4
  slug: block-events-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The GiftCardActivities API from Block — 1 operation(s) for giftcardactivities.
  name: Block Gift Card Activities API
  phrasing_intents:
  - id: ListGiftCardActivities
    intent: List gift card activities
    question: What has happened to a gift card's balance over time?
  - id: CreateGiftCardActivity
    intent: Record a gift card activity
    question: How do I activate a gift card with an initial balance?
  phrasing_ops: 2
  slug: block-giftcardactivities-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Inventory API from Block — 19 operation(s) for inventory.
  name: Block Inventory API
  phrasing_intents:
  - id: ListInventoryAdjustmentReasons
    intent: List inventory adjustment reasons
    question: What reasons can I use to adjust inventory?
  - id: CreateInventoryAdjustmentReason
    intent: Create a custom inventory adjustment reason
    question: How do I add a custom reason for an inventory adjustment?
  - id: DeleteInventoryAdjustmentReason
    intent: Delete a custom inventory adjustment reason
    question: How do I remove a custom inventory adjustment reason?
  - id: RestoreInventoryAdjustmentReason
    intent: Restore a deleted custom adjustment reason
    question: How do I bring back a custom inventory adjustment reason I deleted?
  - id: RetrieveInventoryAdjustmentReason
    intent: Get an inventory adjustment reason
    question: What is the description of a particular inventory adjustment reason?
  - id: UpdateInventoryAdjustmentReason
    intent: Update a custom inventory adjustment reason
    question: How do I rename a custom inventory adjustment reason?
  - id: DeprecatedRetrieveInventoryAdjustment
    intent: Get an inventory adjustment (legacy)
    question: How do I read an inventory adjustment using the older endpoint?
  - id: UpdateInventoryAdjustment
    intent: Apply changes to an inventory adjustment
    question: How do I apply an adjustment to inventory quantities?
  phrasing_ops: 19
  slug: block-inventory-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Invoices API from Block — 7 operation(s) for invoices.
  name: Block Invoices API
  phrasing_intents:
  - id: ListInvoices
    intent: List invoices for a location
    question: Which invoices have been sent to customers at a location?
  - id: CreateInvoice
    intent: Create a draft invoice from an order
    question: How do I create a draft invoice for an order?
  - id: SearchInvoices
    intent: Search invoices by filter
    question: Can I search invoices by customer?
  - id: DeleteInvoice
    intent: Delete a draft invoice
    question: Can I delete an invoice that hasn't been sent yet?
  - id: GetInvoice
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: UpdateInvoice
    intent: Update an invoice
    question: Can I change the amount on an invoice after it's created?
  - id: CreateInvoiceAttachment
    intent: Attach a file to an invoice
    question: How do I attach a file to an invoice?
  - id: DeleteInvoiceAttachment
    intent: Remove an attachment from an invoice
    question: Can I remove a file from an invoice?
  phrasing_ops: 10
  slug: block-invoices-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Labor API from Block — 19 operation(s) for labor.
  name: Block Labor API
  phrasing_intents:
  - id: ListBreakTypes
    intent: List break types
    question: What break types are set up for a location?
  - id: CreateBreakType
    intent: Create a break type
    question: How do I define a paid 15-minute break for a location?
  - id: DeleteBreakType
    intent: Delete a break type
    question: Can I delete a break type that is still referenced by shifts?
  - id: GetBreakType
    intent: Get a break type
    question: What duration and paid status does a break type have?
  - id: UpdateBreakType
    intent: Update a break type
    question: Can I change the duration of an existing break type?
  - id: ListEmployeeWages
    intent: List employee wages
    question: What hourly rates are set for employees?
  - id: GetEmployeeWage
    intent: Get an employee wage
    question: What rate is an employee paid?
  - id: CreateScheduledShift
    intent: Create a draft scheduled shift
    question: How do I draft a scheduled shift for a team member?
  phrasing_ops: 27
  slug: block-labor-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The LocationCustomAttributes API from Block — 6 operation(s) for locationcustomattributes.
  name: Block Location Custom Attributes API
  phrasing_intents:
  - id: ListLocationCustomAttributeDefinitions
    intent: List custom attribute definitions for locations
    question: Which custom attributes can I attach to locations?
  - id: CreateLocationCustomAttributeDefinition
    intent: Create a custom attribute definition for locations
    question: How do I add a custom field like store type to locations?
  - id: DeleteLocationCustomAttributeDefinition
    intent: Delete a location custom attribute definition
    question: How do I remove a custom attribute from all locations at once?
  - id: RetrieveLocationCustomAttributeDefinition
    intent: Get a location custom attribute definition
    question: What type and visibility does a location custom attribute have?
  - id: UpdateLocationCustomAttributeDefinition
    intent: Update a location custom attribute definition
    question: How do I rename or change the visibility of a location custom attribute?
  - id: BulkDeleteLocationCustomAttributes
    intent: Delete custom attributes for several locations
    question: Can I clear custom attributes from many locations in one request?
  - id: BulkUpsertLocationCustomAttributes
    intent: Set custom attributes for several locations
    question: How do I set the same custom attribute value across many locations?
  - id: ListLocationCustomAttributes
    intent: List a location's custom attributes
    question: What custom attributes are set on a particular location?
  phrasing_ops: 11
  slug: block-locationcustomattributes-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Locations API from Block — 2 operation(s) for locations.
  name: Block Locations API
  phrasing_intents:
  - id: ListLocations
    intent: List all locations
    question: Which locations does my Square account have?
  - id: CreateLocation
    intent: Create a new location
    question: How do I add a new location for separate reporting?
  - id: RetrieveLocation
    intent: Get a location's details
    question: What are the details of one location?
  - id: UpdateLocation
    intent: Update a location
    question: How do I change a location's details?
  phrasing_ops: 4
  slug: block-locations-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Loyalty API from Block — 16 operation(s) for loyalty.
  name: Block Loyalty API
  phrasing_intents:
  - id: CreateLoyaltyAccount
    intent: Create a loyalty account from a phone number
    question: How do I add a new customer to my loyalty program from their phone number?
  - id: SearchLoyaltyAccounts
    intent: Find loyalty accounts by phone number or customer ID
    question: Which loyalty accounts belong to a given phone number?
  - id: RetrieveLoyaltyAccount
    intent: Get a loyalty account
    question: How do I look up a loyalty account by its ID?
  - id: AccumulateLoyaltyPoints
    intent: Add points to a loyalty account
    question: How do I award points to a loyalty member after a purchase?
  - id: AdjustLoyaltyPoints
    intent: Manually add or subtract points
    question: How do I fix a loyalty account balance by adding or subtracting points?
  - id: SearchLoyaltyEvents
    intent: Search a loyalty account's point ledger
    question: What points did a loyalty member earn or redeem over time?
  - id: ListLoyaltyPrograms
    intent: List loyalty programs
    question: Which loyalty programs exist in my account?
  - id: RetrieveLoyaltyProgram
    intent: Get a loyalty program
    question: What are the rules of my loyalty program?
  phrasing_ops: 18
  slug: block-loyalty-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The MerchantCustomAttributes API from Block — 6 operation(s) for merchantcustomattributes.
  name: Block Merchant Custom Attributes API
  phrasing_intents:
  - id: ListMerchantCustomAttributeDefinitions
    intent: List merchant custom attribute definitions
    question: Which custom attributes can my app define for merchants?
  - id: CreateMerchantCustomAttributeDefinition
    intent: Create a merchant custom attribute definition
    question: How do I define a custom attribute that merchants can fill in?
  - id: DeleteMerchantCustomAttributeDefinition
    intent: Delete a merchant custom attribute definition
    question: What happens to a merchant's custom attribute when its definition is deleted?
  - id: RetrieveMerchantCustomAttributeDefinition
    intent: Get a merchant custom attribute definition
    question: What schema and visibility does a merchant custom attribute definition have?
  - id: UpdateMerchantCustomAttributeDefinition
    intent: Update a merchant custom attribute definition
    question: How do I change the schema of a custom attribute merchants use?
  - id: BulkDeleteMerchantCustomAttributes
    intent: Delete several merchant custom attributes at once
    question: Can I remove multiple custom attributes from merchants in one call?
  - id: BulkUpsertMerchantCustomAttributes
    intent: Set several merchant custom attributes at once
    question: Can I set many custom attributes on merchants in a single request?
  - id: ListMerchantCustomAttributes
    intent: List a merchant's custom attributes
    question: What custom attributes are set on a particular merchant?
  phrasing_ops: 11
  slug: block-merchantcustomattributes-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The OAuth API from Block — 3 operation(s) for oauth.
  name: Block OAuth API
  phrasing_intents:
  - id: RevokeToken
    intent: Revoke an OAuth access token
    question: How do I invalidate an access token my app issued to a merchant?
  - id: ObtainToken
    intent: Exchange a code or refresh token for an access token
    question: How do I turn an authorization code into an access token?
  - id: RetrieveTokenStatus
    intent: Check the status of an OAuth access token
    question: Is my current access token still valid?
  phrasing_ops: 3
  slug: block-oauth-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The OrderCustomAttributes API from Block — 6 operation(s) for ordercustomattributes.
  name: Block Order Custom Attributes API
  phrasing_intents:
  - id: ListOrderCustomAttributeDefinitions
    intent: List order custom attribute definitions
    question: Which custom attributes can I attach to orders?
  - id: CreateOrderCustomAttributeDefinition
    intent: Create an order custom attribute definition
    question: How do I add a custom field to orders?
  - id: DeleteOrderCustomAttributeDefinition
    intent: Delete an order custom attribute definition
    question: How do I remove an order custom attribute definition?
  - id: RetrieveOrderCustomAttributeDefinition
    intent: Get an order custom attribute definition
    question: What is the schema of an order custom attribute?
  - id: UpdateOrderCustomAttributeDefinition
    intent: Update an order custom attribute definition
    question: How do I change the schema of an existing order custom attribute?
  - id: BulkDeleteOrderCustomAttributes
    intent: Delete order custom attributes in bulk
    question: Can I remove several custom attributes from orders at once?
  - id: BulkUpsertOrderCustomAttributes
    intent: Create or update order custom attributes in bulk
    question: How do I set custom attributes on many orders in one request?
  - id: ListOrderCustomAttributes
    intent: List an order's custom attributes
    question: What custom attributes are set on a specific order?
  phrasing_ops: 11
  slug: block-ordercustomattributes-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Payouts API from Block — 3 operation(s) for payouts.
  name: Block Payouts API
  phrasing_intents:
  - id: ListPayouts
    intent: List payouts
    question: Which payouts have been sent to my bank account?
  - id: GetPayout
    intent: Get a payout
    question: What is the status of a specific payout?
  - id: ListPayoutEntries
    intent: List the entries of a payout
    question: Which transactions made up a particular payout?
  phrasing_ops: 3
  slug: block-payouts-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Refunds API from Block — 2 operation(s) for refunds.
  name: Block Refunds API
  phrasing_intents:
  - id: ListPaymentRefunds
    intent: List refunds
    question: Which refunds have been issued on my account?
  - id: RefundPayment
    intent: Refund a payment
    question: How do I refund a customer's card payment?
  - id: GetPaymentRefund
    intent: Get a refund
    question: What is the status of a specific refund?
  phrasing_ops: 3
  slug: block-refunds-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Sites API from Block — 1 operation(s) for sites.
  name: Block Sites API
  phrasing_intents:
  - id: ListSites
    intent: List Square Online sites
    question: Which Square Online sites does my seller account have?
  phrasing_ops: 1
  slug: block-sites-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Snippets API from Block — 1 operation(s) for snippets.
  name: Block Snippets API
  phrasing_intents:
  - id: DeleteSnippet
    intent: Remove my snippet from a site
    question: How do I remove my snippet code from a Square Online site?
  - id: RetrieveSnippet
    intent: Get my snippet from a Square Online site
    question: How do I read the snippet code my app added to a Square Online site?
  - id: UpsertSnippet
    intent: Add or update a snippet on a site
    question: How do I inject custom code into the head of a Square Online site?
  phrasing_ops: 3
  slug: block-snippets-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Subscriptions API from Block — 11 operation(s) for subscriptions.
  name: Block Subscriptions API
  phrasing_intents:
  - id: CreateSubscription
    intent: Enroll a customer in a subscription
    question: How do I enroll a customer in a subscription plan variation?
  - id: BulkSwapPlan
    intent: Swap plan variations for many subscriptions
    question: How do I move all active subscriptions on one plan variation to a new plan variation?
  - id: SearchSubscriptions
    intent: Search subscriptions by location or query
    question: How do I find recurring subscriptions across a multi-location business?
  - id: RetrieveSubscription
    intent: Get a subscription
    question: What plan variation and status does a subscription have?
  - id: UpdateSubscription
    intent: Update a subscription
    question: Can I change the plan variation of an existing subscription?
  - id: DeleteSubscriptionAction
    intent: Delete a scheduled subscription action
    question: How do I cancel a scheduled pause or cancel action on a subscription?
  - id: ChangeBillingAnchorDate
    intent: Change a subscription's billing anchor date
    question: Can I move a subscription's billing date to a different day of the month?
  - id: CancelSubscription
    intent: Cancel an active subscription
    question: How do I cancel a customer's subscription before the end of the billing period?
  phrasing_ops: 12
  slug: block-subscriptions-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Team API from Block — 8 operation(s) for team.
  name: Block Team API
  phrasing_intents:
  - id: CreateTeamMember
    intent: Add one employee to the team
    question: How do I add a new employee to the Square team?
  - id: BulkCreateTeamMembers
    intent: Add several employees to the team
    question: Can I add many employees to the team in one request?
  - id: BulkUpdateTeamMembers
    intent: Update several employees at once
    question: Can I update many team members' details in a single request?
  - id: ListJobs
    intent: List jobs in the business
    question: What jobs are defined in my Square account?
  - id: CreateJob
    intent: Create a job title
    question: How do I define a new job title for team members?
  - id: RetrieveJob
    intent: Get a job
    question: What title and tip eligibility does a specific job have?
  - id: UpdateJob
    intent: Rename a job or change its tip eligibility
    question: Can I rename a job title?
  - id: SearchTeamMembers
    intent: Search team members
    question: Which employees work at a particular location?
  phrasing_ops: 12
  slug: block-team-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Terminal API from Block — 15 operation(s) for terminal.
  name: Block Terminal API
  phrasing_intents:
  - id: CreateTerminalAction
    intent: Send a command to a Terminal device
    question: How do I send a command to a Square Terminal device?
  - id: SearchTerminalActions
    intent: Search Terminal action requests
    question: Which Terminal actions have been sent to my devices?
  - id: GetTerminalAction
    intent: Get a Terminal action request
    question: What is the status of a Terminal action request?
  - id: CancelTerminalAction
    intent: Cancel a Terminal action request
    question: Can I cancel a Terminal action request that hasn't been processed yet?
  - id: DismissTerminalAction
    intent: Dismiss a Terminal action request
    question: How do I dismiss a Terminal action request on the device?
  - id: CreateTerminalCheckout
    intent: Send a payment checkout to a Terminal
    question: How do I take a payment on a Square Terminal?
  - id: SearchTerminalCheckouts
    intent: Search Terminal checkout requests
    question: Which Terminal checkouts have been sent?
  - id: GetTerminalCheckout
    intent: Get a Terminal checkout request
    question: What is the status of a Terminal checkout?
  phrasing_ops: 15
  slug: block-terminal-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Transactions API from Block — 2 operation(s) for transactions.
  name: Block Transactions API
  phrasing_intents:
  - id: ListTransactions
    intent: List transactions at a location
    question: How do I see all sales and refunds at one of my stores?
  - id: RetrieveTransaction
    intent: Get a single transaction
    question: How do I look up one sale by its ID?
  phrasing_ops: 2
  slug: block-transactions-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The TransferOrder API from Block — 6 operation(s) for transferorder.
  name: Block Transfer Order API
  phrasing_intents:
  - id: CreateTransferOrder
    intent: Create a transfer order
    question: How do I move items from one location to another?
  - id: SearchTransferOrders
    intent: Search transfer orders
    question: Which transfer orders have been sent to a location?
  - id: DeleteTransferOrder
    intent: Delete a draft transfer order
    question: Can I delete a transfer order that hasn't started?
  - id: RetrieveTransferOrder
    intent: Get a transfer order
    question: What is the status of a transfer order?
  - id: UpdateTransferOrder
    intent: Update a transfer order
    question: Can I change the shipping address on a transfer order?
  - id: CancelTransferOrder
    intent: Cancel a transfer order
    question: Can I cancel a transfer order that has already been started?
  - id: ReceiveTransferOrder
    intent: Record receipt of a transfer order
    question: How do I record that items arrived at a location?
  - id: StartTransferOrder
    intent: Start a draft transfer order
    question: How do I ship items from one location to another?
  phrasing_ops: 8
  slug: block-transferorder-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The V1Transactions API from Block — 2 operation(s) for v1transactions.
  name: Block V1Transactions API
  phrasing_intents:
  - id: V1ListOrders
    intent: List online store orders
    question: How do I see the online orders from my store?
  - id: V1RetrieveOrder
    intent: Get an online store order
    question: What's the full history of one online order?
  - id: V1UpdateOrder
    intent: Update an online store order
    question: How do I mark an online order as shipped?
  phrasing_ops: 3
  slug: block-v1transactions-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Vendors API from Block — 6 operation(s) for vendors.
  name: Block Vendors API
  phrasing_intents:
  - id: BulkCreateVendors
    intent: Create several suppliers at once
    question: How do I add a batch of new suppliers to my vendor list?
  - id: BulkRetrieveVendors
    intent: Look up several suppliers
    question: Can I fetch several vendors by their IDs in one call?
  - id: BulkUpdateVendors
    intent: Update several suppliers at once
    question: How do I update multiple existing suppliers in one request?
  - id: CreateVendor
    intent: Add a single supplier
    question: How do I add one new supplier to my vendor list?
  - id: SearchVendors
    intent: Search suppliers
    question: How do I find suppliers matching a name or location?
  - id: RetrieveVendor
    intent: Get one supplier
    question: How do I look up a single supplier by ID?
  - id: UpdateVendor
    intent: Update an existing supplier
    question: How do I change an existing supplier's details?
  phrasing_ops: 7
  slug: block-vendors-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Apple Pay API from Block — 1 operation(s) for apple pay.
  name: Block Apple Pay API
  phrasing_intents:
  - id: RegisterDomain
    intent: Activate a domain for Apple Pay on the Web
    question: How do I activate Apple Pay on the Web for a merchant's domain?
  phrasing_ops: 1
  slug: block-apple-pay-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Bank Accounts API from Block — 4 operation(s) for bank accounts.
  name: Block Bank Accounts API
  phrasing_intents:
  - id: ListBankAccounts
    intent: List bank accounts linked to a Square account
    question: Which bank accounts are linked to my Square account?
  - id: CreateBankAccount
    intent: Store a bank account on file for a customer
    question: How do I save a customer's bank account for future payments?
  - id: GetBankAccountByV1Id
    intent: Look up a bank account by its V1 ID
    question: Can I find a bank account using the ID it was issued in the older V1 Bank Accounts API?
  - id: GetBankAccount
    intent: Get a linked bank account
    question: What is the status and details of a bank account linked to my account?
  - id: DisableBankAccount
    intent: Disable a linked bank account
    question: How do I disable a bank account so it can no longer be used for payouts?
  phrasing_ops: 5
  slug: block-bank-accounts-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Cash Drawers API from Block — 3 operation(s) for cash drawers.
  name: Block Cash Drawers API
  phrasing_intents:
  - id: ListCashDrawerShifts
    intent: List cash drawer shifts at a location
    question: Which cash drawer shifts opened at a location between two dates?
  - id: RetrieveCashDrawerShift
    intent: Get a cash drawer shift summary
    question: What are the summary details of one cash drawer shift?
  - id: ListCashDrawerShiftEvents
    intent: List events in a cash drawer shift
    question: What happened during a cash drawer shift?
  phrasing_ops: 3
  slug: block-cash-drawers-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Customer Groups API from Block — 2 operation(s) for customer groups.
  name: Block Customer Groups API
  phrasing_intents:
  - id: ListCustomerGroups
    intent: List customer groups
    question: Which customer groups exist in my Square account?
  - id: CreateCustomerGroup
    intent: Create a customer group
    question: How do I create a group of customers to target with offers?
  - id: DeleteCustomerGroup
    intent: Delete a customer group
    question: How do I delete a customer group I no longer use?
  - id: RetrieveCustomerGroup
    intent: Get a customer group
    question: What is the name of a specific customer group?
  - id: UpdateCustomerGroup
    intent: Update a customer group
    question: How do I rename an existing customer group?
  phrasing_ops: 5
  slug: block-customer-groups-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Customer Segments API from Block — 2 operation(s) for customer segments.
  name: Block Customer Segments API
  phrasing_intents:
  - id: ListCustomerSegments
    intent: List customer segments
    question: Which customer segments have I defined for marketing?
  - id: RetrieveCustomerSegment
    intent: Get a customer segment
    question: How do I see the definition of one customer segment?
  phrasing_ops: 2
  slug: block-customer-segments-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Gift Cards API from Block — 6 operation(s) for gift cards.
  name: Block Gift Cards API
  phrasing_intents:
  - id: ListGiftCards
    intent: List gift cards
    question: Which gift cards have been issued at my store?
  - id: CreateGiftCard
    intent: Create a gift card
    question: How do I issue a new digital gift card?
  - id: RetrieveGiftCardFromGAN
    intent: Find a gift card by account number
    question: Can I look up a gift card using its account number?
  - id: RetrieveGiftCardFromNonce
    intent: Find a gift card from a payment token
    question: Can I find a gift card from a secure payment token?
  - id: LinkCustomerToGiftCard
    intent: Link a customer to a gift card
    question: How do I add a gift card to a customer's card on file?
  - id: UnlinkCustomerFromGiftCard
    intent: Remove a customer from a gift card
    question: How do I remove a gift card from a customer's card on file?
  - id: RetrieveGiftCard
    intent: Get a gift card
    question: What is the current balance and status of a gift card?
  phrasing_ops: 7
  slug: block-gift-cards-api
- baseURL: https://connect.squareup.com
  baseurl_source: spec
  description: The Webhook Subscriptions API from Block — 5 operation(s) for webhook subscriptions.
  name: Block Webhook Subscriptions API
  phrasing_intents:
  - id: ListWebhookEventTypes
    intent: List webhook event types
    question: Which webhook event types can my app subscribe to?
  - id: ListWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions does my app own?
  - id: CreateWebhookSubscription
    intent: Create a webhook subscription
    question: How do I subscribe my URL to Square webhook events?
  - id: DeleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook subscription?
  - id: RetrieveWebhookSubscription
    intent: Get a webhook subscription
    question: What URL and event types does a webhook subscription use?
  - id: UpdateWebhookSubscription
    intent: Update a webhook subscription
    question: How do I change the URL of an existing webhook subscription?
  - id: UpdateWebhookSubscriptionSignatureKey
    intent: Rotate a webhook subscription's signature key
    question: How do I rotate the signature key on a webhook subscription?
  - id: TestWebhookSubscription
    intent: Send a test event to a webhook subscription
    question: How do I check that my webhook URL is receiving events?
  phrasing_ops: 8
  slug: block-webhook-subscriptions-api
arazzos:
- description: Browse catalog items, open an order, and branch on whether the order is OPEN.
  name: Block Square Catalog Browse And Order Verify
  slug: block-catalog-browse-and-order-verify-workflow
- description: Browse the catalog, build an order from a selected item, and capture payment.
  name: Block Square Catalog Driven Order
  slug: block-catalog-driven-order-workflow
- description: Browse the catalog, create a customer, and open an order for them.
  name: Block Square Catalog To Customer Order
  slug: block-catalog-to-customer-order-workflow
- description: Create an order, branch on its state, and only take payment when it is OPEN.
  name: Block Square Customer Order Then Pay
  slug: block-customer-order-then-pay-workflow
- description: Pull a customer roster, list payments for a location, and detail the latest one.
  name: Block Square Customer Payment Audit
  slug: block-customer-payment-audit-workflow
- description: Resolve a location, create a customer, place an order, take payment, and verify it.
  name: Block Square Full Commerce Flow
  slug: block-full-commerce-flow-workflow
- description: Resolve the active seller location, open an order there, and take payment.
  name: Block Square Location First Sale
  slug: block-location-first-sale-workflow
- description: Resolve a location, list its recent payments, and detail the most recent one.
  name: Block Square Location Payment Reconciliation
  slug: block-location-payment-reconciliation-workflow
- description: Create a customer, place an order for them, then capture payment for that order.
  name: Block Square New Customer Checkout
  slug: block-new-customer-checkout-workflow
- description: Resolve a location, create a customer, and charge a direct payment to them.
  name: Block Square Onboard Customer And Charge
  slug: block-onboard-customer-and-charge-workflow
- description: List recent payments for a location and pull full detail on the most recent one.
  name: Block Square Reconcile Payment
  slug: block-reconcile-payment-workflow
- description: Find an existing customer or create one, then place and pay for their order.
  name: Block Square Returning Customer Checkout
  slug: block-returning-customer-checkout-workflow
- description: Take a card payment and immediately re-read it to confirm the final status.
  name: Block Square Take Payment And Verify
  slug: block-take-payment-and-verify-workflow
artifact_total: 101
collections:
- collection_type: postman
  name: Square API
  slug: postman-block-square-api
- collection_type: open
  name: Square Catalog API
  slug: open-block-catalog-api
- collection_type: open
  name: Square Catalog Customers API
  slug: open-block-customers-api
- collection_type: open
  name: Square Catalog Merchants API
  slug: open-block-merchants-api
- collection_type: open
  name: Square Catalog Orders API
  slug: open-block-orders-api
- collection_type: open
  name: Square Catalog Payments API
  slug: open-block-payments-api
common:
- group: commercial
  href: https://artifacts.apis.io/block/plans/block-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/block-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/block/rate-limits/block-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/block-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/block/finops/block-finops.yml
  title: ''
  type: FinOps
  url: finops/block-finops.yml
- group: other
  title: Cash App
  type: Subsidiary
  url: https://cash.app/
- group: company
  title: ''
  type: Blog
  url: https://block.xyz/news
- group: design
  title: ''
  type: Webhooks
  url: https://developer.squareup.com/docs/webhooks/overview
- group: start
  title: ''
  type: Sandbox
  url: https://developer.squareup.com/explorer
- group: agent
  title: ''
  type: MCPServer
  url: https://developer.squareup.com/docs/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.squareup.com/docs/release-notes
- group: agent
  href: https://artifacts.apis.io/block/agentic-access/block-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/block-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/block/security/block-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/block-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/block/authentication/block-authentication.yml
  title: ''
  type: Authentication
  url: authentication/block-authentication.yml
- group: auth
  href: https://artifacts.apis.io/block/scopes/block-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/block-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/block/overview
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-catalog-browse-and-order-verify-workflow.yml
  title: Block Square Catalog Browse And Order Verify
  type: Arazzo
  url: arazzo/block-catalog-browse-and-order-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-catalog-driven-order-workflow.yml
  title: Block Square Catalog Driven Order
  type: Arazzo
  url: arazzo/block-catalog-driven-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-catalog-to-customer-order-workflow.yml
  title: Block Square Catalog To Customer Order
  type: Arazzo
  url: arazzo/block-catalog-to-customer-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-customer-order-then-pay-workflow.yml
  title: Block Square Customer Order Then Pay
  type: Arazzo
  url: arazzo/block-customer-order-then-pay-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-customer-payment-audit-workflow.yml
  title: Block Square Customer Payment Audit
  type: Arazzo
  url: arazzo/block-customer-payment-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-full-commerce-flow-workflow.yml
  title: Block Square Full Commerce Flow
  type: Arazzo
  url: arazzo/block-full-commerce-flow-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-location-first-sale-workflow.yml
  title: Block Square Location First Sale
  type: Arazzo
  url: arazzo/block-location-first-sale-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-location-payment-reconciliation-workflow.yml
  title: Block Square Location Payment Reconciliation
  type: Arazzo
  url: arazzo/block-location-payment-reconciliation-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-new-customer-checkout-workflow.yml
  title: Block Square New Customer Checkout
  type: Arazzo
  url: arazzo/block-new-customer-checkout-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-onboard-customer-and-charge-workflow.yml
  title: Block Square Onboard Customer And Charge
  type: Arazzo
  url: arazzo/block-onboard-customer-and-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-reconcile-payment-workflow.yml
  title: Block Square Reconcile Payment
  type: Arazzo
  url: arazzo/block-reconcile-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-returning-customer-checkout-workflow.yml
  title: Block Square Returning Customer Checkout
  type: Arazzo
  url: arazzo/block-returning-customer-checkout-workflow.yml
- group: design
  href: https://artifacts.apis.io/block/arazzo/block-take-payment-and-verify-workflow.yml
  title: Block Square Take Payment And Verify
  type: Arazzo
  url: arazzo/block-take-payment-and-verify-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/joinblock
- group: company
  title: ''
  type: Website
  url: https://www.block.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://developer.squareup.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.squareup.com/docs/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://squareup.com/us/en/payments/our-rates
- group: operate
  title: ''
  type: StatusPage
  url: https://www.issquareup.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.squareup.com/forums
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/square
- group: commercial
  title: ''
  type: TermsOfService
  url: https://squareup.com/us/en/legal/developer
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://squareup.com/us/en/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://developer.squareup.com/apps
- group: build
  title: Square SDKs
  type: SDKs
  url: https://developer.squareup.com/docs/sdks
- group: design
  href: https://artifacts.apis.io/block/rules/block-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/block-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/block/vocabulary/block-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/block-vocabulary.yaml
- group: other
  href: https://artifacts.apis.io/block/privacy/block-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/block-privacy-policy.yml
created: '2024-09-27'
description: Block, Inc. is a global technology company building economic empowerment tools through a family of products including Square (commerce and payments), Cash App (personal finance and investing), Afterpay (buy now pay later), TIDAL (music streaming), and Spiral (open-source Bitcoin development). The Square API enables developers to build commerce applications with payment processing, order management, catalog, customer engagement, and business operations capabilities.
examples:
- key_count: 5
  name: Block Catalog Object Example
  slug: block-catalog-object-example
- key_count: 13
  name: Block Customer Example
  slug: block-customer-example
- key_count: 12
  name: Block Order Example
  slug: block-order-example
- key_count: 14
  name: Block Payment Example
  slug: block-payment-example
features:
- description: Accept card-present and card-not-present payments using Square hardware, web, or mobile SDKs with OAuth 2.0 or access token authentication.
  name: Payment Processing
- description: Create, update, and fulfill orders with line items, discounts, taxes, and service charges across online and in-person channels.
  name: Order Management
- description: Manage a unified product catalog with items, variations, modifiers, categories, taxes, and discounts synchronized across all locations.
  name: Catalog Management
- description: Build customer profiles, loyalty programs, gift cards, and marketing campaigns to drive repeat business and customer retention.
  name: Customer Engagement
- description: Manage multiple business locations with location-specific inventory, pricing, staff permissions, and reporting.
  name: Multi-Location Support
- description: Subscribe to real-time webhook events for payments, orders, inventory changes, customer activity, and subscription lifecycle events.
  name: Webhook Events
- description: Full sandbox environment with test card numbers, merchant accounts, and simulated hardware for development and testing.
  name: Sandbox Environment
finops:
- has_sources: false
  method: generated
  name: Block Finops
  primary_unit: request
  service_category: API
  slug: block-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/block.png
integrations:
- description: Official Square extension for WooCommerce synchronizes inventory, products, and payments between WordPress stores and Square.
  name: WooCommerce
- description: Square integration for BigCommerce enables omnichannel selling with synchronized catalog and unified payment processing.
  name: BigCommerce
- description: Square-Xero integration automatically syncs sales transactions and payments to Xero accounting for reconciliation.
  name: Xero
- description: Square connector for QuickBooks Online syncs sales, refunds, and fees to QuickBooks for financial reporting.
  name: QuickBooks
json_schemas:
- name: CatalogObject
  property_count: 4
  slug: block-catalog-object
- name: Customer
  property_count: 7
  slug: block-customer
- name: Order
  property_count: 7
  slug: block-order
- name: Payment
  property_count: 8
  slug: block-payment
json_structures:
- name: Block Catalog Object Structure
  property_count: 0
  slug: block-catalog-object-structure
- name: Block Customer Structure
  property_count: 0
  slug: block-customer-structure
- name: Block Order Structure
  property_count: 0
  slug: block-order-structure
- name: Block Payment Structure
  property_count: 0
  slug: block-payment-structure
jsonld:
- class_count: 35
  name: Block Context
  property_count: 0
  slug: block-context
layout: provider
mcp_servers:
- description: ''
  name: Block MCP Server
  slug: mcp
modified: '2026-05-19'
name: Block
nav: Providers
network: true
overview: 'Block publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Catalog API, Customers API, Merchants API, and 40 more. Tagged areas include Commerce, Cryptocurrency, E-Commerce, Fintech, and Payments.


  The Block catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Block''s developer surface includes engineering blog, sandbox, changelog, authentication, documentation, getting-started guide, pricing, and 35 more developer resources.'
plans:
- name: Block Plans Pricing
  plan_count: 3
  slug: block-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Block Rate Limits
  slug: block-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Block — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: block-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Block API Rules
  rule_count: 34
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 20
  slug: block-spectral-rules
scopes:
- name: Block Scopes
  scope_count: 6
  slug: block-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 48.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.91
  coverage:
    artifact_dirs: 28
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 27.3
    contract_quality: 61.5
    developer_ergonomics: 54.7
    discoverability: 63.3
    operational_transparency: 47.6
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 88.6
      total: 44
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/block/block-2026-07-25T203345.png
security:
- kind: authentication
  name: Block Authentication
  slug: block-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Block Domain Security
  slug: block-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: block
tags:
- Commerce
- Cryptocurrency
- E-Commerce
- Fintech
- Payments
- Point-of-Sale
- Square
use_cases:
- description: Retailers and restaurants build custom POS applications using Square's payment, catalog, and order APIs.
  name: Point of Sale Integration
- description: Online stores integrate Square's Web Payments SDK and Orders API to accept payments and manage fulfillment.
  name: eCommerce Checkout
- description: Multi-seller marketplaces use Square Connect to route payments to sellers and manage fees through the Payouts API.
  name: Marketplace Payments
- description: SaaS and service businesses use Square Subscriptions API for automated recurring billing and invoice management.
  name: Subscription Billing
- description: Businesses implement custom loyalty programs using the Loyalty API to track points, tiers, and reward redemptions.
  name: Loyalty and Rewards
website: https://www.block.xyz
---
