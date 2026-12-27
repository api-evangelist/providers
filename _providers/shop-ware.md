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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Shop-Ware Agentic Access
  operation_count: 104
  slug: shop-ware-agentic-access
  summary_line: 104 operations · 41 acting
api_count: 2
apis:
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The API Partners API from Shop-Ware — 2 operation(s) for api partners.
  name: Shop-Ware API Partners API
  phrasing_intents:
  - id: getApiV1PartnersByPartnerIdAuthorizations
    intent: List a partner's current authorizations (v1)
    question: Which API scopes has a partner been granted in the v1 API?
  - id: getApiV2PartnersByPartnerIdAuthorizations
    intent: List a partner's current authorizations (v2)
    question: Which scopes has a partner been granted in the v2 API?
  phrasing_ops: 2
  slug: shop-ware-api-partners-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Appointments API from Shop-Ware — 4 operation(s) for appointments.
  name: Shop-Ware Appointments API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdAppointments
    intent: List appointments (v1)
    question: Which appointments are scheduled at a shop in the v1 API?
  - id: postApiV1TenantsByTenantIdAppointments
    intent: Create an appointment (v1)
    question: How do I schedule a technician appointment in the v1 API?
  - id: getApiV1TenantsByTenantIdAppointmentsById
    intent: Get an appointment (v1)
    question: How do I read one appointment record for a tenant through the v1 API?
  - id: putApiV1TenantsByTenantIdAppointmentsById
    intent: Update an appointment (v1)
    question: How do I reschedule an existing appointment in the v1 API?
  - id: deleteApiV1TenantsByTenantIdAppointmentsById
    intent: Delete an appointment (v1)
    question: How do I cancel a customer's booking through the v1 API?
  - id: getApiV2TenantsByTenantIdAppointments
    intent: List appointments (v2)
    question: Which appointments are scheduled at a shop in the v2 API?
  - id: postApiV2TenantsByTenantIdAppointments
    intent: Create an appointment (v2)
    question: How do I schedule a technician appointment in the v2 API?
  - id: getApiV2TenantsByTenantIdAppointmentsById
    intent: Get an appointment (v2)
    question: What does the v2 API return for a single appointment?
  phrasing_ops: 10
  slug: shop-ware-appointments-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Assignments API from Shop-Ware — 4 operation(s) for assignments.
  name: Shop-Ware Assignments API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdAssignments
    intent: List tenant assignments (v1)
    question: Which users or roles are assigned to my tenant in the v1 API?
  - id: getApiV1TenantsByTenantIdAssignmentsById
    intent: Get a tenant assignment (v1)
    question: How do I look up one assignment by ID in the v1 API?
  - id: getApiV2TenantsByTenantIdAssignments
    intent: List tenant assignments (v2)
    question: Which assignments exist for my tenant in the v2 API?
  - id: getApiV2TenantsByTenantIdAssignmentsById
    intent: Get a tenant assignment (v2)
    question: How do I fetch one assignment by ID in the v2 API?
  phrasing_ops: 4
  slug: shop-ware-assignments-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Canned Jobs API from Shop-Ware — 2 operation(s) for canned jobs.
  name: Shop-Ware Canned Jobs API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdCannedJobs
    intent: List canned jobs
    question: What canned jobs are available for my tenant?
  - id: getApiV1TenantsByTenantIdCannedJobsById
    intent: Get a canned job
    question: How do I look up one canned job by ID?
  phrasing_ops: 2
  slug: shop-ware-canned-jobs-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Categories API from Shop-Ware — 2 operation(s) for categories.
  name: Shop-Ware Categories API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdCategories
    intent: List a tenant's categories
    question: What categories exist in my shop's catalog?
  - id: getApiV1TenantsByTenantIdCategoriesById
    intent: Get one category
    question: How do I look up a single category by its ID?
  phrasing_ops: 2
  slug: shop-ware-categories-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Contacts API from Shop-Ware — 2 operation(s) for contacts.
  name: Shop-Ware Contacts API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdCustomersByCustomerIdContacts
    intent: List a corporate customer's contacts
    question: Who are the contacts on a corporate customer account?
  - id: postApiV1TenantsByTenantIdCustomersByCustomerIdContacts
    intent: Add a contact to a corporate customer
    question: How do I add a new contact to a corporate customer account?
  - id: putApiV1TenantsByTenantIdCustomersByCustomerIdContactsById
    intent: Update a customer contact
    question: Can I change a contact's email on a corporate customer account?
  phrasing_ops: 3
  slug: shop-ware-contacts-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Customers API from Shop-Ware — 2 operation(s) for customers.
  name: Shop-Ware Customers API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdCustomers
    intent: List customers in a tenant
    question: How do I list all customers in a tenant?
  - id: postApiV1TenantsByTenantIdCustomers
    intent: Create a customer
    question: How do I add a new customer to a tenant?
  - id: getApiV1TenantsByTenantIdCustomersById
    intent: Get a customer
    question: How do I look up one customer by ID?
  - id: putApiV1TenantsByTenantIdCustomersById
    intent: Update a customer
    question: How do I change a customer's email or address?
  phrasing_ops: 4
  slug: shop-ware-customers-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Estimates API from Shop-Ware — 2 operation(s) for estimates.
  name: Shop-Ware Estimates API
  phrasing_intents:
  - id: putApiV1TenantsByTenantIdEstimatesByEstimateIdCannedJobsByCannedJobId
    intent: Add a canned job to an estimate
    question: How do I add a saved job to an estimate?
  - id: deleteApiV1TenantsByTenantIdEstimatesByEstimateIdServicesByServiceId
    intent: Remove a service from an estimate
    question: How do I remove a service from an estimate?
  phrasing_ops: 2
  slug: shop-ware-estimates-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The GP Exceptions API from Shop-Ware — 2 operation(s) for gp exceptions.
  name: Shop-Ware GP Exceptions API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdGpExceptions
    intent: List GP exceptions for a tenant
    question: Which general practitioner exceptions have been raised for a tenant?
  - id: getApiV1TenantsByTenantIdGpExceptionsById
    intent: Get a GP exception
    question: What are the details of one GP exception?
  phrasing_ops: 2
  slug: shop-ware-gp-exceptions-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Integrator Tags API from Shop-Ware — 2 operation(s) for integrator tags.
  name: Shop-Ware Integrator Tags API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdIntegratorTags
    intent: List integrator tags on a tenant
    question: Which integrator tags have been set on my tenant?
  - id: postApiV1TenantsByTenantIdIntegratorTags
    intent: Tag an entity with an integrator tag
    question: How do I attach a tag to a customer or payment?
  - id: getApiV1TenantsByTenantIdIntegratorTagsById
    intent: Get an integrator tag
    question: What value does a specific integrator tag hold?
  - id: putApiV1TenantsByTenantIdIntegratorTagsById
    intent: Update an integrator tag
    question: How do I change the value of an existing integrator tag?
  - id: deleteApiV1TenantsByTenantIdIntegratorTagsById
    intent: Delete an integrator tag
    question: How do I remove an integrator tag?
  phrasing_ops: 5
  slug: shop-ware-integrator-tags-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Inventory API from Shop-Ware — 3 operation(s) for inventory.
  name: Shop-Ware Inventory API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdInventories
    intent: List a tenant's inventory
    question: What is the on-hand quantity of every part in my shop?
  - id: getApiV1TenantsByTenantIdInventoriesActiveRosPartsNetValue
    intent: Get net value of parts on active ROs
    question: What is the total net value of parts assigned to active work orders?
  - id: getApiV1TenantsByTenantIdInventoriesById
    intent: Get one inventory item
    question: How do I look up a single part's details by its ID?
  - id: putApiV1TenantsByTenantIdInventoriesById
    intent: Update an inventory item
    question: Can I change the cost or MSRP of a part?
  phrasing_ops: 4
  slug: shop-ware-inventory-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Labels API from Shop-Ware — 2 operation(s) for labels.
  name: Shop-Ware Labels API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdLabels
    intent: List labels for a tenant
    question: What labels are defined for my tenant?
  - id: getApiV1TenantsByTenantIdLabelsById
    intent: Get a label by ID
    question: How do I fetch one label by its ID?
  phrasing_ops: 2
  slug: shop-ware-labels-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Notes API from Shop-Ware — 2 operation(s) for notes.
  name: Shop-Ware Notes API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdNotes
    intent: List notes for a repair order
    question: Which notes have been added to a repair order?
  - id: postApiV1TenantsByTenantIdNotes
    intent: Add a note to a repair order
    question: How do I add a note to a repair order?
  - id: getApiV1TenantsByTenantIdNotesById
    intent: Get a note on my tenant
    question: How do I read a single note left on a tenant?
  - id: putApiV1TenantsByTenantIdNotesById
    intent: Update a note on a repair order
    question: Can I edit the description of a note on a repair order?
  phrasing_ops: 4
  slug: shop-ware-notes-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Past Recommendations API from Shop-Ware — 2 operation(s) for past recommendations.
  name: Shop-Ware Past Recommendations API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdPastRecommendations
    intent: List past recommendations
    question: Which past recommendations did my shop make for a customer?
  - id: getApiV1TenantsByTenantIdPastRecommendationsById
    intent: Get a past recommendation
    question: What did a past recommendation say?
  phrasing_ops: 2
  slug: shop-ware-past-recommendations-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Pay Rates API from Shop-Ware — 3 operation(s) for pay rates.
  name: Shop-Ware Pay Rates API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdPayRates
    intent: List pay rates for a tenant
    question: What pay rates are set for a tenant?
  - id: postApiV1TenantsByTenantIdPayRates
    intent: Create pay rates for an employee
    question: How do I set pay rates for a specific employee?
  - id: putApiV1TenantsByTenantIdPayRates
    intent: Update a tenant's pay rates
    question: How do I change the pay rates for a tenant?
  - id: getApiV1TenantsByTenantIdPayRatesById
    intent: Get one pay rate
    question: What are the details of a single pay rate?
  - id: postApiV1TenantsByTenantIdPayRatesDelete
    intent: Delete pay rates
    question: How do I remove several pay rates at once?
  phrasing_ops: 5
  slug: shop-ware-pay-rates-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Payment Transactions API from Shop-Ware — 2 operation(s) for payment transactions.
  name: Shop-Ware Payment Transactions API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdPaymentTransactions
    intent: List a tenant's payment transactions
    question: Which payments have been processed for a store?
  - id: getApiV1TenantsByTenantIdPaymentTransactionsById
    intent: Get a payment transaction
    question: What are the details of one payment transaction?
  phrasing_ops: 2
  slug: shop-ware-payment-transactions-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Payments API from Shop-Ware — 3 operation(s) for payments.
  name: Shop-Ware Payments API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdPaymentsCustomerPaymentTypes
    intent: List a tenant's custom payment types
    question: Which custom payment types are configured for my tenant?
  - id: getApiV1TenantsByTenantIdPayments
    intent: List a tenant's payments
    question: What payments have been processed in my tenant?
  - id: getApiV1TenantsByTenantIdPaymentsById
    intent: Get a payment by ID
    question: How do I look up one payment by its ID?
  phrasing_ops: 3
  slug: shop-ware-payments-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Purchase Records API from Shop-Ware — 2 operation(s) for purchase records.
  name: Shop-Ware Purchase Records API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdPurchaseRecords
    intent: List purchase records
    question: What purchase records have been recorded for my tenant?
  - id: getApiV1TenantsByTenantIdPurchaseRecordsById
    intent: Get a purchase record
    question: How do I look up one purchase record by its ID?
  phrasing_ops: 2
  slug: shop-ware-purchase-records-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Recommendations API from Shop-Ware — 2 operation(s) for recommendations.
  name: Shop-Ware Recommendations API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdRecommendations
    intent: List recommendations for a tenant
    question: Which product recommendations exist for one of my customers?
  - id: postApiV1TenantsByTenantIdRecommendations
    intent: Create a repair recommendation
    question: How do I recommend a repair job to a customer?
  - id: getApiV1TenantsByTenantIdRecommendationsById
    intent: Get a repair recommendation
    question: What does a specific repair recommendation say?
  - id: putApiV1TenantsByTenantIdRecommendationsById
    intent: Update a repair recommendation
    question: Can I change the description of a recommendation?
  phrasing_ops: 4
  slug: shop-ware-recommendations-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Repair Orders API from Shop-Ware — 5 operation(s) for repair orders.
  name: Shop-Ware Repair Orders API
  phrasing_intents:
  - id: postApiV1TenantsByTenantIdRepairOrdersByIdStart
    intent: Start a repair order
    question: How do I kick off a repair order once the estimate is approved?
  - id: postApiV1TenantsByTenantIdRepairOrdersByIdShare
    intent: Text a repair order to the customer
    question: How do I send a customer a text with a link to their repair order?
  - id: getApiV1TenantsByTenantIdRepairOrders
    intent: List repair orders (v1)
    question: What repair orders exist in my v1 repair order list?
  - id: postApiV1TenantsByTenantIdRepairOrders
    intent: Create a repair order (v1)
    question: How do I create a repair order through the v1 API?
  - id: getApiV1TenantsByTenantIdRepairOrdersById
    intent: Get a repair order (v1)
    question: What are the details of one repair order from the v1 API?
  - id: putApiV1TenantsByTenantIdRepairOrdersById
    intent: Update a repair order (v1)
    question: How do I change the technician or status of a repair order with the v1 API?
  - id: getApiV2TenantsByTenantIdRepairOrders
    intent: List repair orders (v2)
    question: What repair orders exist in my v2 repair order list?
  - id: postApiV2TenantsByTenantIdRepairOrders
    intent: Create a repair order (v2)
    question: How do I create a repair order through the v2 API?
  phrasing_ops: 8
  slug: shop-ware-repair-orders-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Services API from Shop-Ware — 2 operation(s) for services.
  name: Shop-Ware Services API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdServices
    intent: List a tenant's services
    question: Which repair services have been assigned to a technician?
  - id: getApiV1TenantsByTenantIdServicesById
    intent: Get a service
    question: How do I look up one repair service by ID?
  - id: putApiV1TenantsByTenantIdServicesById
    intent: Update a service's comment
    question: How do I add a comment to a repair service?
  phrasing_ops: 3
  slug: shop-ware-services-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Shift clocks API from Shop-Ware — 1 operation(s) for shift clocks.
  name: Shop-Ware Shift clocks API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdTimeClocks
    intent: List time clocks for a tenant
    question: How do I see when employees clocked in and out at a tenant?
  phrasing_ops: 1
  slug: shop-ware-shift-clocks-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Shops API from Shop-Ware — 2 operation(s) for shops.
  name: Shop-Ware Shops API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdShops
    intent: List all shops in a tenant
    question: Which shops exist in my tenant?
  - id: getApiV1TenantsByTenantIdShopsById
    intent: Get one shop by ID
    question: How do I look up a single shop by its ID?
  phrasing_ops: 2
  slug: shop-ware-shops-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Staff Members API from Shop-Ware — 3 operation(s) for staff members.
  name: Shop-Ware Staff Members API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdStaffs
    intent: List staff members
    question: Which staff members are set up in my tenant?
  - id: postApiV1TenantsByTenantIdStaffs
    intent: Create a staff member
    question: How do I add a new technician or advisor to a shop?
  - id: putApiV1TenantsByTenantIdStaffs
    intent: Update an existing staff member
    question: How do I change an existing staff member's email or shop?
  - id: getApiV1TenantsByTenantIdStaffsById
    intent: Get a staff member
    question: How do I look up one staff member by ID?
  - id: putApiV1TenantsByTenantIdStaffsById
    intent: Update a staff member
    question: How do I change a technician's email and shop assignment?
  - id: postApiV1TenantsByTenantIdStaffsNotification
    intent: Notify staff
    question: How do I send a notification to all staff?
  phrasing_ops: 6
  slug: shop-ware-staff-members-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Staff shift clocks API from Shop-Ware — 1 operation(s) for staff shift clocks.
  name: Shop-Ware Staff shift clocks API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdStaffsByStaffIdTimeClocks
    intent: List a staff member's shift clocks
    question: How do I see when a staff member clocked in and out?
  phrasing_ops: 1
  slug: shop-ware-staff-shift-clocks-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Statuses API from Shop-Ware — 2 operation(s) for statuses.
  name: Shop-Ware Statuses API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdStatuses
    intent: List statuses for a tenant
    question: What statuses are defined for my tenant?
  - id: getApiV1TenantsByTenantIdStatusesById
    intent: Get a status by ID
    question: How do I fetch one status by its ID?
  phrasing_ops: 2
  slug: shop-ware-statuses-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Tenants API from Shop-Ware — 2 operation(s) for tenants.
  name: Shop-Ware Tenants API
  phrasing_intents:
  - id: getApiV1Tenants
    intent: List tenants I can access
    question: Which tenants can my API client see?
  - id: getApiV1TenantsById
    intent: Get one tenant
    question: How do I look up a single tenant by ID?
  phrasing_ops: 2
  slug: shop-ware-tenants-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Vehicles API from Shop-Ware — 2 operation(s) for vehicles.
  name: Shop-Ware Vehicles API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdVehicles
    intent: List a tenant's vehicles
    question: Which vehicles are registered to a customer?
  - id: postApiV1TenantsByTenantIdVehicles
    intent: Add a vehicle
    question: How do I register a new car for a customer?
  - id: getApiV1TenantsByTenantIdVehiclesById
    intent: Get a vehicle
    question: What details are stored for one vehicle?
  - id: putApiV1TenantsByTenantIdVehiclesById
    intent: Update a vehicle
    question: How do I change a vehicle's registration expiry date?
  phrasing_ops: 4
  slug: shop-ware-vehicles-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Vendors API from Shop-Ware — 2 operation(s) for vendors.
  name: Shop-Ware Vendors API
  phrasing_intents:
  - id: getApiV1TenantsByTenantIdVendors
    intent: List vendors in a tenant
    question: Which vendors are set up in my tenant?
  - id: getApiV1TenantsByTenantIdVendorsById
    intent: Get a vendor
    question: What details are stored for one vendor?
  phrasing_ops: 2
  slug: shop-ware-vendors-api
- baseURL: https://api.shop-ware.com
  baseurl_source: declared
  description: The Webhooks API from Shop-Ware — 2 operation(s) for webhooks.
  name: Shop-Ware Webhooks API
  phrasing_intents:
  - id: getApiV1Webhooks
    intent: List registered webhooks
    question: Which webhooks are registered in my shop?
  - id: postApiV1Webhooks
    intent: Register a webhook
    question: How do I get notified when an order is placed by registering a webhook?
  - id: getApiV1WebhooksById
    intent: Get a webhook
    question: What URL and events does a specific webhook have?
  - id: putApiV1WebhooksById
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteApiV1WebhooksById
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 5
  slug: shop-ware-webhooks-api
artifact_total: 72
asyncapis:
- description: AsyncAPI description GENERATED by the API Evangelist enrichment pipeline from Shop-Ware's documented webhook event catalog (Webhooks tag of the public V1 OpenAPI). Subscribers register an HTTPS endpoi
  name: Shop-Ware Webhooks
  slug: shop-ware-webhooks-asyncapi
- description: ''
  name: Shop Ware Webhooks
  slug: shop-ware-webhooks
collections:
- collection_type: open
  name: API V1 API Partners API
  slug: open-shop-ware-api-partners-api
- collection_type: open
  name: API V1 API Partners Appointments API
  slug: open-shop-ware-appointments-api
- collection_type: open
  name: API V1 API Partners Assignments API
  slug: open-shop-ware-assignments-api
- collection_type: open
  name: API V1 API Partners Canned Jobs API
  slug: open-shop-ware-canned-jobs-api
- collection_type: open
  name: API V1 API Partners Categories API
  slug: open-shop-ware-categories-api
- collection_type: open
  name: API V1 API Partners Contacts API
  slug: open-shop-ware-contacts-api
- collection_type: open
  name: API V1 API Partners Customers API
  slug: open-shop-ware-customers-api
- collection_type: open
  name: API V1 API Partners Estimates API
  slug: open-shop-ware-estimates-api
- collection_type: open
  name: API V1 API Partners GP Exceptions API
  slug: open-shop-ware-gp-exceptions-api
- collection_type: open
  name: API V1 API Partners Integrator Tags API
  slug: open-shop-ware-integrator-tags-api
- collection_type: open
  name: API V1 API Partners Inventory API
  slug: open-shop-ware-inventory-api
- collection_type: open
  name: API V1 API Partners Labels API
  slug: open-shop-ware-labels-api
- collection_type: open
  name: API V1 API Partners Notes API
  slug: open-shop-ware-notes-api
- collection_type: open
  name: API V1 API Partners Past Recommendations API
  slug: open-shop-ware-past-recommendations-api
- collection_type: open
  name: API V1 API Partners Pay Rates API
  slug: open-shop-ware-pay-rates-api
- collection_type: open
  name: API V1 API Partners Payment Transactions API
  slug: open-shop-ware-payment-transactions-api
- collection_type: open
  name: API V1 API Partners Payments API
  slug: open-shop-ware-payments-api
- collection_type: open
  name: API V1 API Partners Purchase Records API
  slug: open-shop-ware-purchase-records-api
- collection_type: open
  name: API V1 API Partners Recommendations API
  slug: open-shop-ware-recommendations-api
- collection_type: open
  name: API V1 API Partners Repair Orders API
  slug: open-shop-ware-repair-orders-api
- collection_type: open
  name: API V1 API Partners Services API
  slug: open-shop-ware-services-api
- collection_type: open
  name: API V1 API Partners Shift clocks API
  slug: open-shop-ware-shift-clocks-api
- collection_type: open
  name: API V1 API Partners Shops API
  slug: open-shop-ware-shops-api
- collection_type: open
  name: API V1 API Partners Staff Members API
  slug: open-shop-ware-staff-members-api
- collection_type: open
  name: API V1 API Partners Staff shift clocks API
  slug: open-shop-ware-staff-shift-clocks-api
- collection_type: open
  name: API V1 API Partners Statuses API
  slug: open-shop-ware-statuses-api
- collection_type: open
  name: API V1 API Partners Tenants API
  slug: open-shop-ware-tenants-api
- collection_type: open
  name: API V1 API Partners Vehicles API
  slug: open-shop-ware-vehicles-api
- collection_type: open
  name: API V1 API Partners Vendors API
  slug: open-shop-ware-vendors-api
- collection_type: open
  name: API V1 API Partners Webhooks API
  slug: open-shop-ware-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/shop-ware/plans/shop-ware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shop-ware-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://shop-ware.com/category/blog/feed/
- group: other
  href: https://artifacts.apis.io/shop-ware/capabilities/shop-ware-capability-edges.yml
  title: Shop-Ware Business Capability Map
  type: CapabilityMap
  url: capabilities/shop-ware-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/shop-ware/overlays/shop-ware-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shop-ware-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.shop-ware.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.shop-ware.com/api-docs/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://api.shop-ware.com/api-docs/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.shop-ware.com/api-docs/index.html
- group: operate
  title: ''
  type: Support
  url: https://support.shop-ware.com/s/
- group: company
  title: ''
  type: Blog
  url: https://shop-ware.com/category/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shop-ware
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shop-ware.com
- group: start
  title: ''
  type: Login
  url: https://app.shop-ware.com/authentication
- group: start
  title: ''
  type: SignUp
  url: https://shop-ware.com/schedule-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shop-ware.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shop-ware.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/shop-ware/authentication/shop-ware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shop-ware-authentication.yml
- group: design
  href: https://artifacts.apis.io/shop-ware/conventions/shop-ware-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shop-ware-conventions.yml
- group: design
  href: https://artifacts.apis.io/shop-ware/lifecycle/shop-ware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shop-ware-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shop-ware/conformance/shop-ware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shop-ware-conformance.yml
- group: design
  href: https://artifacts.apis.io/shop-ware/data-model/shop-ware-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shop-ware-data-model.yml
- group: auth
  href: https://artifacts.apis.io/shop-ware/security/shop-ware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shop-ware-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/shop-ware/agentic-access/shop-ware-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shop-ware-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/shop-ware/mcp/shop-ware-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/shop-ware-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shop-ware/llms/shop-ware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shop-ware-llms.txt
- group: design
  href: https://artifacts.apis.io/shop-ware/asyncapi/shop-ware-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shop-ware-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/shop-ware/asyncapi/shop-ware-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/shop-ware-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/shop-ware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/shop-ware/privacy/shop-ware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shop-ware-privacy-policy.yml
created: '2026-07-17'
description: 'Shop-Ware is cloud-based auto repair shop management software for independent automotive repair shops, backed by Insight Partners. It runs the digital workflow of a shop: digital vehicle inspections, repair orders, estimates, canned jobs and services, parts inventory and purchasing, customer and vehicle records, staff time clocks and pay rates, and integrated payments. Shop-Ware exposes a multi-tenant Partner API (V1 and V2, OpenAPI 3.0.1) that lets integrators read and manage these resources per shop (tenant) using two partner header credentials, plus an HTTPS webhook surface delivering object_type.event_action events (created / updated / deleted, and customer.merged) for near-real-time synchronization.'
finops:
- has_sources: true
  method: derived
  name: Shop-Ware Finops
  primary_unit: location
  service_category: ''
  slug: shop-ware-finops
  template: false
image: https://shop-ware.com/wp-content/uploads/Motor-logo.png
layout: provider
modified: '2026-10-06'
name: Shop-Ware
nav: Providers
network: true
overview: 'Shop-Ware publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including API Partners API, Appointments API, Assignments API, and 27 more. Tagged areas include Company, Automotive, Auto Repair, Shop Management, and Repair Orders.


  The Shop-Ware catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Shop-Ware''s developer surface includes documentation, API reference, support, engineering blog, signup flow, authentication, and 23 more developer resources.'
plans:
- name: Shop-Ware Plans Pricing
  plan_count: 9
  slug: shop-ware-plans-pricing
- name: Shop-Ware Price Estimates
  plan_count: 0
  slug: shop-ware-price-estimates
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Shop-Ware API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: shop-ware-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.97
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 55.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 86.7
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shop-ware/shop-ware-2026-08-17T081834.png
security:
- kind: authentication
  name: Shop-Ware Authentication
  slug: shop-ware-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Shop-Ware Domain Security
  slug: shop-ware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Manage Shop-Ware customers and vehicles
  slug: shop-ware-manage-customers-vehicles
  url: https://artifacts.apis.io/shop-ware/skills/shop-ware-manage-customers-vehicles.md
- name: Manage Shop-Ware repair orders
  slug: shop-ware-manage-repair-orders
  url: https://artifacts.apis.io/shop-ware/skills/shop-ware-manage-repair-orders.md
- name: Subscribe to Shop-Ware webhooks
  slug: shop-ware-subscribe-webhooks
  url: https://artifacts.apis.io/shop-ware/skills/shop-ware-subscribe-webhooks.md
slug: shop-ware
tags:
- Company
- Automotive
- Auto Repair
- Shop Management
- Repair Orders
- Field Service Management
- Software-as-a-Service
- Webhook
- Payments
website: https://www.shop-ware.com/
---
