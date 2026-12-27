---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: ServiceTitan Agentic Access
  operation_count: 90
  slug: servicetitan-agentic-access
  summary_line: 90 operations · 37 acting
api_count: 8
apis:
- description: Manage marketing campaigns, campaign categories, suppression lists, and attribution data that powers cost-per-lead and cost-per-booked-job reporting. Underpins Marketing Pro email and SMS campaigns.
  name: ServiceTitan Marketing API
  slug: servicetitan-marketing-api
- description: Retrieve aggregated customer reviews and reputation metrics across Google, Facebook, Yelp, BBB, and other connected review providers. Read-only API surfacing review text, ratings, sentiment, and respo
  name: ServiceTitan Marketing Reputation API
  slug: servicetitan-marketing-reputation-api
- description: 'Manage membership types, customer memberships, membership invoice templates, recurring service types, and recurring service events. Drives the recurring revenue surface — maintenance agreements, club '
  name: ServiceTitan Memberships API
  slug: servicetitan-memberships-api
- description: Manage commercial service agreements — contract terms, billed locations, line items, renewal cadence, and invoice generation rules. Used by commercial trades for multi-site recurring service contracts
  name: ServiceTitan Service Agreements API
  slug: servicetitan-service-agreements-api
- description: Retrieve form definitions and field-completed form submissions including photos, signatures, checkbox values, and free-text responses. Used for safety checklists, equipment commissioning, compliance a
  name: ServiceTitan Forms API
  slug: servicetitan-forms-api
- description: Manage payroll adjustments, gross-pay items, job splits, timesheet codes, activity codes, non-job timesheets, and payroll settings. Exports to ADP, Paychex, Gusto, Paylocity, and other downstream payr
  name: ServiceTitan Payroll API
  slug: servicetitan-payroll-api
- description: Read and write timesheet entries, activity codes, and shift segments tying technician time to jobs, non-job activities, paid time off, and travel. Feeds the Payroll API and FieldRoutes reconciliation.
  name: ServiceTitan Timesheets API
  slug: servicetitan-timesheets-api
- description: 'Run published custom reports with parameters and retrieve dynamic value sets used by report inputs. Lower rate limit than other surfaces — 1 of the same report per minute per tenant. Replaces fragile '
  name: ServiceTitan Reporting API
  slug: servicetitan-reporting-api
- description: Create and retrieve estimates, estimate items, and proposal templates. Backs the Proposal Builder feature used to convert leads into approved scopes of work — including good / better / best presentati
  name: ServiceTitan Sales & Estimates API
  slug: servicetitan-sales-estimates-api
- description: Submit and retrieve post-service technician ratings and customer feedback. Powers the "How did we do?" SMS / email flow that aggregates into Marketing Reputation.
  name: ServiceTitan Customer Interactions API
  slug: servicetitan-customer-interactions-api
- description: Create, update, and resolve internal tasks, task types, sub-tasks, and task statuses. Used for office-to-field handoffs, escalations, and back-office workflows that aren't customer jobs.
  name: ServiceTitan Task Management API
  slug: servicetitan-task-management-api
- description: Retrieve inbound and outbound call records, call recordings, call analytics, and call reasons. Powers Contact Center Pro reporting and Voice Agent transcript analysis.
  name: ServiceTitan Telecom API
  slug: servicetitan-telecom-api
- description: 'Power online booking widgets — list configured schedulers, retrieve scheduler availability, create and update booking sessions. Backed by the Schedule Engine acquisition; required for customer-facing '
  name: ServiceTitan Scheduling Pro API
  slug: servicetitan-scheduling-pro-api
- description: Retrieve call reasons, job booking call reason metadata, capacity-aware booking windows, and recommended slot suggestions. Bridges Telecom call intake with JPM job creation.
  name: ServiceTitan Job Booking & Capacity API
  slug: servicetitan-jbce-api
- description: Manage webhook subscriptions for customer, job, appointment, invoice, payment, and membership lifecycle events. V1 is closed to new subscriptions; V2 webhooks are in development. Polling-based change-
  name: ServiceTitan Webhooks API
  slug: servicetitan-webhooks-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Adjustments API from ServiceTitan — 1 operation(s) for adjustments.
  name: ServiceTitan Adjustments API
  phrasing_intents:
  - id: createAdjustment
    intent: Record an inventory adjustment
    question: How do I adjust inventory levels up or down for a warehouse?
  phrasing_ops: 1
  slug: servicetitan-adjustments-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Appointment Assignments API from ServiceTitan — 3 operation(s) for appointment assignments.
  name: ServiceTitan Appointment Assignments API
  phrasing_intents:
  - id: listAppointmentAssignments
    intent: List technician appointment assignments
    question: Which technicians are assigned to a given appointment?
  - id: assignTechnicians
    intent: Assign technicians to an appointment
    question: How do I assign several technicians to one appointment?
  - id: unassignTechnicians
    intent: Unassign technicians from an appointment
    question: How do I remove technicians from an appointment?
  phrasing_ops: 3
  slug: servicetitan-appointment-assignments-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: Job appointments and visits
  name: ServiceTitan Appointments API
  phrasing_intents:
  - id: listAppointments
    intent: List appointments
    question: Which appointments are scheduled for a job?
  - id: createAppointment
    intent: Schedule an appointment
    question: How do I schedule a technician visit for a job?
  - id: getAppointment
    intent: Get an appointment
    question: What are the details of one appointment?
  - id: updateAppointment
    intent: Update an appointment's special instructions
    question: How do I add special instructions to an existing appointment?
  - id: rescheduleAppointment
    intent: Reschedule an appointment
    question: How do I move an appointment to a new time?
  phrasing_ops: 5
  slug: servicetitan-appointments-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Attachments API from ServiceTitan — 1 operation(s) for attachments.
  name: ServiceTitan Attachments API
  phrasing_intents:
  - id: createEquipmentAttachment
    intent: Attach a file to installed equipment
    question: How do I attach a photo or document to a piece of installed equipment?
  phrasing_ops: 1
  slug: servicetitan-attachments-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: Customer-initiated booking requests
  name: ServiceTitan Bookings API
  phrasing_intents:
  - id: listBookings
    intent: List service bookings
    question: Which service bookings have been created or modified recently?
  - id: createBooking
    intent: Schedule a service booking
    question: How do I schedule a technician visit for a customer?
  phrasing_ops: 2
  slug: servicetitan-bookings-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Business Hours API from ServiceTitan — 1 operation(s) for business hours.
  name: ServiceTitan Business Hours API
  phrasing_intents:
  - id: getBusinessHours
    intent: Get business hours
    question: What are the business hours for my dispatch location?
  phrasing_ops: 1
  slug: servicetitan-business-hours-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Business Units API from ServiceTitan — 2 operation(s) for business units.
  name: ServiceTitan Business Units API
  phrasing_intents:
  - id: listBusinessUnits
    intent: List business units
    question: What business units exist in my account?
  - id: getBusinessUnit
    intent: Get a business unit
    question: How do I look up one business unit by ID?
  phrasing_ops: 2
  slug: servicetitan-business-units-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Capacity API from ServiceTitan — 1 operation(s) for capacity.
  name: ServiceTitan Capacity API
  phrasing_intents:
  - id: getCapacity
    intent: Get technician capacity for a date range
    question: How much capacity do my technicians have this week?
  phrasing_ops: 1
  slug: servicetitan-capacity-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Categories API from ServiceTitan — 1 operation(s) for categories.
  name: ServiceTitan Categories API
  phrasing_intents:
  - id: listCategories
    intent: List flat-rate pricebook categories
    question: What flat-rate categories are in my pricebook?
  phrasing_ops: 1
  slug: servicetitan-categories-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: Customer contact methods (phone, email)
  name: ServiceTitan Contacts API
  phrasing_intents:
  - id: listCustomerContacts
    intent: List a customer's contacts
    question: Who are the contacts on a customer account?
  - id: createCustomerContact
    intent: Add a contact to a customer account
    question: How do I add a phone number or email to a customer's account?
  phrasing_ops: 2
  slug: servicetitan-contacts-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: Customer-of-record records
  name: ServiceTitan Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: Which customers were added or changed recently?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new residential or commercial customer?
  - id: getCustomer
    intent: Get a customer
    question: What are the details of one customer?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's name or do-not-mail flag?
  phrasing_ops: 4
  slug: servicetitan-customers-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Discounts And Fees API from ServiceTitan — 1 operation(s) for discounts and fees.
  name: ServiceTitan Discounts And Fees API
  phrasing_intents:
  - id: listDiscountsAndFees
    intent: List discounts and fees
    question: What discounts and fees are set up in the pricebook?
  phrasing_ops: 1
  slug: servicetitan-discounts-and-fees-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Employees API from ServiceTitan — 1 operation(s) for employees.
  name: ServiceTitan Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees
    question: Who are the employees in my company?
  phrasing_ops: 1
  slug: servicetitan-employees-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Equipment API from ServiceTitan — 2 operation(s) for equipment.
  name: ServiceTitan Equipment API
  phrasing_intents:
  - id: listEquipment
    intent: List flat-rate equipment
    question: What equipment is in the technician pricebook?
  - id: getEquipment
    intent: Get flat-rate equipment
    question: What are the details of one equipment item?
  phrasing_ops: 2
  slug: servicetitan-equipment-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The GL Accounts API from ServiceTitan — 1 operation(s) for gl accounts.
  name: ServiceTitan GL Accounts API
  phrasing_intents:
  - id: listGlAccounts
    intent: List general ledger accounts
    question: What general ledger accounts are set up in ServiceTitan?
  phrasing_ops: 1
  slug: servicetitan-gl-accounts-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The GPS API from ServiceTitan — 1 operation(s) for gps.
  name: ServiceTitan GPS API
  phrasing_intents:
  - id: listGpsPings
    intent: List a technician's GPS pings
    question: Can I see where a technician was tracked between two times?
  phrasing_ops: 1
  slug: servicetitan-gps-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Installed Equipment API from ServiceTitan — 2 operation(s) for installed equipment.
  name: ServiceTitan Installed Equipment API
  phrasing_intents:
  - id: listInstalledEquipment
    intent: List installed equipment at locations
    question: Which HVAC equipment is installed at my customer locations?
  - id: createInstalledEquipment
    intent: Install equipment at a location
    question: How do I record a new furnace installed at a customer's home?
  - id: getInstalledEquipment
    intent: Get installed equipment
    question: What serial number and model are on a piece of installed equipment?
  - id: updateInstalledEquipment
    intent: Update installed equipment
    question: Can I change the model or serial number of installed equipment?
  phrasing_ops: 4
  slug: servicetitan-installed-equipment-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Invoices API from ServiceTitan — 3 operation(s) for invoices.
  name: ServiceTitan Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have been created for a job?
  - id: getInvoice
    intent: Get an invoice
    question: How do I view one invoice by ID?
  - id: updateInvoice
    intent: Change an invoice's date or summary
    question: Can I change the due date on an invoice?
  - id: updateInvoiceItems
    intent: Replace the items on an invoice
    question: How do I replace the line items on an invoice?
  phrasing_ops: 4
  slug: servicetitan-invoices-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: Job type definitions
  name: ServiceTitan Job Types API
  phrasing_intents:
  - id: listJobTypes
    intent: List job types
    question: What job types are available for scheduling work orders?
  phrasing_ops: 1
  slug: servicetitan-job-types-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: Service jobs (work orders)
  name: ServiceTitan Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List jobs
    question: Which jobs were created or modified recently?
  - id: createJob
    intent: Create a job
    question: How do I create a new job for a customer?
  - id: getJob
    intent: Get a job
    question: What are the details of a specific job?
  - id: updateJob
    intent: Update a job
    question: Can I change the priority of an existing job?
  - id: cancelJob
    intent: Cancel a job
    question: How do I cancel a job?
  - id: holdJob
    intent: Hold a job
    question: Can I put a job on hold?
  - id: getJobHistory
    intent: Get a job's history
    question: What has happened to a job over time?
  - id: listJobCancelReasons
    intent: List job cancel reasons
    question: What reasons can I choose when cancelling a job?
  phrasing_ops: 8
  slug: servicetitan-jobs-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Journal Entries API from ServiceTitan — 1 operation(s) for journal entries.
  name: ServiceTitan Journal Entries API
  phrasing_intents:
  - id: listJournalEntries
    intent: List journal entries
    question: Can I pull the general ledger journal entries from ServiceTitan?
  phrasing_ops: 1
  slug: servicetitan-journal-entries-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: Pre-customer lead records
  name: ServiceTitan Leads API
  phrasing_intents:
  - id: listLeads
    intent: List leads
    question: Which leads have I not worked on yet?
  - id: createLead
    intent: Create a lead
    question: How do I add a new lead from a form submission?
  - id: dismissLead
    intent: Dismiss a lead
    question: How do I mark a lead as not a good fit?
  phrasing_ops: 3
  slug: servicetitan-leads-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: Customer service locations and addresses
  name: ServiceTitan Locations API
  phrasing_intents:
  - id: listLocations
    intent: List customer locations
    question: Which locations belong to a customer?
  - id: createLocation
    intent: Create a customer location
    question: How do I add a new location for a customer?
  - id: getLocation
    intent: Get a customer location
    question: What address is stored for a location?
  - id: updateLocation
    intent: Update a customer location
    question: How do I change the address of an existing location?
  phrasing_ops: 4
  slug: servicetitan-locations-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Materials API from ServiceTitan — 2 operation(s) for materials.
  name: ServiceTitan Materials API
  phrasing_intents:
  - id: listMaterials
    intent: List materials in the pricebook
    question: What materials are in the technician pricebook?
  - id: createMaterial
    intent: Add a material to the pricebook
    question: How do I add a new material to the technician pricebook?
  - id: getMaterial
    intent: Get a material
    question: What cost and price does a particular material have?
  - id: updateMaterial
    intent: Update a material
    question: How do I change the price of an existing material?
  phrasing_ops: 4
  slug: servicetitan-materials-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Payments API from ServiceTitan — 3 operation(s) for payments.
  name: ServiceTitan Payments API
  phrasing_intents:
  - id: listPayments
    intent: List payments
    question: Which payments have been recorded in ServiceTitan?
  - id: createPayment
    intent: Record a payment
    question: How do I record a customer's payment against an invoice?
  - id: getPayment
    intent: Get a payment
    question: What amount and type is a specific payment?
  - id: updatePayment
    intent: Update a payment
    question: Can I correct the amount on a payment I already recorded?
  - id: listPaymentTypes
    intent: List payment types
    question: What payment types can I record, like cash or credit card?
  phrasing_ops: 5
  slug: servicetitan-payments-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: Multi-job projects
  name: ServiceTitan Projects API
  phrasing_intents:
  - id: listProjects
    intent: List service projects
    question: What service projects exist?
  - id: createProject
    intent: Create a project
    question: How do I create a new project for a customer?
  - id: getProject
    intent: Get a project
    question: What are the details of a project?
  phrasing_ops: 3
  slug: servicetitan-projects-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Purchase Orders API from ServiceTitan — 2 operation(s) for purchase orders.
  name: ServiceTitan Purchase Orders API
  phrasing_intents:
  - id: listPurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have I placed with a vendor?
  - id: createPurchaseOrder
    intent: Create a purchase order
    question: How do I order parts from a vendor?
  - id: getPurchaseOrder
    intent: Get a purchase order
    question: What items and status does a purchase order have?
  phrasing_ops: 3
  slug: servicetitan-purchase-orders-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Receipts API from ServiceTitan — 1 operation(s) for receipts.
  name: ServiceTitan Receipts API
  phrasing_intents:
  - id: createReceipt
    intent: Record a purchase order receipt
    question: How do I record that a purchase order has arrived?
  phrasing_ops: 1
  slug: servicetitan-receipts-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Services API from ServiceTitan — 2 operation(s) for services.
  name: ServiceTitan Services API
  phrasing_intents:
  - id: listServices
    intent: List flat-rate services
    question: Which flat-rate services are in my technician pricebook?
  - id: createService
    intent: Add a flat-rate service
    question: How do I add a new flat-rate service to the pricebook?
  - id: getService
    intent: Get a flat-rate service
    question: What are the details of one flat-rate service?
  - id: updateService
    intent: Update a flat-rate service
    question: How do I change the price of a flat-rate service?
  - id: deleteService
    intent: Delete a flat-rate service
    question: How do I remove a flat-rate service from the pricebook?
  phrasing_ops: 5
  slug: servicetitan-services-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Tag Types API from ServiceTitan — 1 operation(s) for tag types.
  name: ServiceTitan Tag Types API
  phrasing_intents:
  - id: listTagTypes
    intent: List tag types
    question: What tag types are available for tagging records?
  phrasing_ops: 1
  slug: servicetitan-tag-types-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: Tag types and customer tagging
  name: ServiceTitan Tags API
  phrasing_intents:
  - id: listTagTypes
    intent: List tag types
    question: What tag types are available for tagging contacts and customers?
  phrasing_ops: 1
  slug: servicetitan-tags-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Tax Zones API from ServiceTitan — 1 operation(s) for tax zones.
  name: ServiceTitan Tax Zones API
  phrasing_intents:
  - id: listTaxZones
    intent: List tax zones
    question: Which tax zones are set up for my accounting?
  phrasing_ops: 1
  slug: servicetitan-tax-zones-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Technician Shifts API from ServiceTitan — 1 operation(s) for technician shifts.
  name: ServiceTitan Technician Shifts API
  phrasing_intents:
  - id: listTechnicianShifts
    intent: List technician shifts
    question: Which technician shifts are scheduled for today?
  - id: createTechnicianShift
    intent: Create a technician shift
    question: How do I schedule a technician for a shift?
  phrasing_ops: 2
  slug: servicetitan-technician-shifts-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Technicians API from ServiceTitan — 2 operation(s) for technicians.
  name: ServiceTitan Technicians API
  phrasing_intents:
  - id: listTechnicians
    intent: List technicians
    question: Which technicians are set up in ServiceTitan?
  - id: createTechnician
    intent: Create a technician
    question: How do I add a new technician to a business unit?
  - id: getTechnician
    intent: Get a technician
    question: What are the details of a specific technician?
  - id: updateTechnician
    intent: Update a technician
    question: How do I deactivate a technician?
  phrasing_ops: 4
  slug: servicetitan-technicians-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Transfers API from ServiceTitan — 1 operation(s) for transfers.
  name: ServiceTitan Transfers API
  phrasing_intents:
  - id: createTransfer
    intent: Transfer inventory between warehouses
    question: How do I move stock from one warehouse to another?
  phrasing_ops: 1
  slug: servicetitan-transfers-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Trucks API from ServiceTitan — 1 operation(s) for trucks.
  name: ServiceTitan Trucks API
  phrasing_intents:
  - id: listTrucks
    intent: List inventory trucks
    question: Which trucks are in my inventory?
  phrasing_ops: 1
  slug: servicetitan-trucks-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The User Roles API from ServiceTitan — 1 operation(s) for user roles.
  name: ServiceTitan User Roles API
  phrasing_intents:
  - id: listUserRoles
    intent: List user roles
    question: What user roles exist in my ServiceTitan tenant?
  phrasing_ops: 1
  slug: servicetitan-user-roles-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Vendors API from ServiceTitan — 1 operation(s) for vendors.
  name: ServiceTitan Vendors API
  phrasing_intents:
  - id: listVendors
    intent: List inventory vendors
    question: Which vendors do we buy inventory from?
  phrasing_ops: 1
  slug: servicetitan-vendors-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Warehouses API from ServiceTitan — 1 operation(s) for warehouses.
  name: ServiceTitan Warehouses API
  phrasing_intents:
  - id: listWarehouses
    intent: List inventory warehouses
    question: Which inventory warehouses does ServiceTitan track?
  phrasing_ops: 1
  slug: servicetitan-warehouses-api
- baseURL: https://api.servicetitan.io/crm/v2/{tenant}/
  baseurl_source: declared
  description: The Zones API from ServiceTitan — 1 operation(s) for zones.
  name: ServiceTitan Zones API
  phrasing_intents:
  - id: listZones
    intent: List dispatch zones
    question: What dispatch zones are set up for my account?
  phrasing_ops: 1
  slug: servicetitan-zones-api
artifact_total: 182
collections:
- collection_type: postman
  name: ServiceTitan Accounting Adjustments API
  slug: postman-servicetitan-adjustments-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Appointment Assignments API
  slug: postman-servicetitan-appointment-assignments-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Appointments API
  slug: postman-servicetitan-appointments-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Attachments API
  slug: postman-servicetitan-attachments-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Bookings API
  slug: postman-servicetitan-bookings-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Business Hours API
  slug: postman-servicetitan-business-hours-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Business Units API
  slug: postman-servicetitan-business-units-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Capacity API
  slug: postman-servicetitan-capacity-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Categories API
  slug: postman-servicetitan-categories-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Contacts API
  slug: postman-servicetitan-contacts-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Customers API
  slug: postman-servicetitan-customers-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Discounts And Fees API
  slug: postman-servicetitan-discounts-and-fees-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Employees API
  slug: postman-servicetitan-employees-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Equipment API
  slug: postman-servicetitan-equipment-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments GL Accounts API
  slug: postman-servicetitan-gl-accounts-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments GPS API
  slug: postman-servicetitan-gps-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Installed Equipment API
  slug: postman-servicetitan-installed-equipment-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Invoices API
  slug: postman-servicetitan-invoices-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Job Types API
  slug: postman-servicetitan-job-types-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Jobs API
  slug: postman-servicetitan-jobs-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Journal Entries API
  slug: postman-servicetitan-journal-entries-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Leads API
  slug: postman-servicetitan-leads-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Locations API
  slug: postman-servicetitan-locations-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Materials API
  slug: postman-servicetitan-materials-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Payments API
  slug: postman-servicetitan-payments-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Projects API
  slug: postman-servicetitan-projects-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Purchase Orders API
  slug: postman-servicetitan-purchase-orders-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Receipts API
  slug: postman-servicetitan-receipts-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Services API
  slug: postman-servicetitan-services-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Tag Types API
  slug: postman-servicetitan-tag-types-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Tags API
  slug: postman-servicetitan-tags-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Tax Zones API
  slug: postman-servicetitan-tax-zones-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Technician Shifts API
  slug: postman-servicetitan-technician-shifts-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Technicians API
  slug: postman-servicetitan-technicians-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Transfers API
  slug: postman-servicetitan-transfers-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Trucks API
  slug: postman-servicetitan-trucks-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments User Roles API
  slug: postman-servicetitan-user-roles-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Vendors API
  slug: postman-servicetitan-vendors-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Warehouses API
  slug: postman-servicetitan-warehouses-api
- collection_type: postman
  name: ServiceTitan Accounting Adjustments Zones API
  slug: postman-servicetitan-zones-api
- collection_type: open
  name: ServiceTitan Accounting API
  slug: open-servicetitan-accounting-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments API
  slug: open-servicetitan-adjustments-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Appointment Assignments API
  slug: open-servicetitan-appointment-assignments-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Appointments API
  slug: open-servicetitan-appointments-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Attachments API
  slug: open-servicetitan-attachments-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Bookings API
  slug: open-servicetitan-bookings-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Business Hours API
  slug: open-servicetitan-business-hours-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Business Units API
  slug: open-servicetitan-business-units-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Capacity API
  slug: open-servicetitan-capacity-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Categories API
  slug: open-servicetitan-categories-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Contacts API
  slug: open-servicetitan-contacts-api
- collection_type: open
  name: ServiceTitan CRM API
  slug: open-servicetitan-crm-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Customers API
  slug: open-servicetitan-customers-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Discounts And Fees API
  slug: open-servicetitan-discounts-and-fees-api
- collection_type: open
  name: ServiceTitan Dispatch API
  slug: open-servicetitan-dispatch-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Employees API
  slug: open-servicetitan-employees-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Equipment API
  slug: open-servicetitan-equipment-api
- collection_type: open
  name: ServiceTitan Equipment Systems API
  slug: open-servicetitan-equipment-systems-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments GL Accounts API
  slug: open-servicetitan-gl-accounts-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments GPS API
  slug: open-servicetitan-gps-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Installed Equipment API
  slug: open-servicetitan-installed-equipment-api
- collection_type: open
  name: ServiceTitan Inventory API
  slug: open-servicetitan-inventory-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Invoices API
  slug: open-servicetitan-invoices-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Job Types API
  slug: open-servicetitan-job-types-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Jobs API
  slug: open-servicetitan-jobs-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Journal Entries API
  slug: open-servicetitan-journal-entries-api
- collection_type: open
  name: ServiceTitan Job Planning & Management API
  slug: open-servicetitan-jpm-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Leads API
  slug: open-servicetitan-leads-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Locations API
  slug: open-servicetitan-locations-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Materials API
  slug: open-servicetitan-materials-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Payments API
  slug: open-servicetitan-payments-api
- collection_type: open
  name: ServiceTitan Pricebook API
  slug: open-servicetitan-pricebook-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Projects API
  slug: open-servicetitan-projects-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Purchase Orders API
  slug: open-servicetitan-purchase-orders-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Receipts API
  slug: open-servicetitan-receipts-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Services API
  slug: open-servicetitan-services-api
- collection_type: open
  name: ServiceTitan Settings API
  slug: open-servicetitan-settings-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Tag Types API
  slug: open-servicetitan-tag-types-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Tags API
  slug: open-servicetitan-tags-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Tax Zones API
  slug: open-servicetitan-tax-zones-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Technician Shifts API
  slug: open-servicetitan-technician-shifts-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Technicians API
  slug: open-servicetitan-technicians-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Transfers API
  slug: open-servicetitan-transfers-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Trucks API
  slug: open-servicetitan-trucks-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments User Roles API
  slug: open-servicetitan-user-roles-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Vendors API
  slug: open-servicetitan-vendors-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Warehouses API
  slug: open-servicetitan-warehouses-api
- collection_type: open
  name: ServiceTitan Accounting Adjustments Zones API
  slug: open-servicetitan-zones-api
common:
- group: design
  href: https://artifacts.apis.io/servicetitan/rules/servicetitan-rules.yml
  title: ''
  type: Spectral
  url: rules/servicetitan-rules.yml
- group: design
  href: https://artifacts.apis.io/servicetitan/rules/servicetitan-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/servicetitan-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/servicetitan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/servicetitan/data-model/servicetitan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/servicetitan-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.servicetitan.com/
- group: design
  href: https://artifacts.apis.io/servicetitan/conformance/servicetitan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/servicetitan-conformance.yml
- group: other
  href: https://artifacts.apis.io/servicetitan/overlays/servicetitan-adjustments-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/servicetitan-adjustments-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/servicetitan/llms/servicetitan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/servicetitan-llms.txt
- group: auth
  href: https://artifacts.apis.io/servicetitan/well-known/servicetitan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/servicetitan-security.txt
- group: agent
  href: https://artifacts.apis.io/servicetitan/well-known/servicetitan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/servicetitan-well-known.yml
- group: other
  href: https://artifacts.apis.io/servicetitan/hosts/servicetitan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/servicetitan-hosts.yml
- group: build
  href: https://artifacts.apis.io/servicetitan/integrations/servicetitan-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/servicetitan-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/servicetitan/vendors/servicetitan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/servicetitan-vendors.yml
- group: build
  href: https://artifacts.apis.io/servicetitan/packages/servicetitan-packages.yml
  title: ''
  type: SDKs
  url: packages/servicetitan-packages.yml
- group: build
  href: https://artifacts.apis.io/servicetitan/packages/servicetitan-packages.yml
  title: ''
  type: Packages
  url: packages/servicetitan-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.servicetitan.com/
- group: auth
  title: ''
  type: Security
  url: https://www.servicetitan.com/legal/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.servicetitan.com/press
- group: auth
  href: https://artifacts.apis.io/servicetitan/security/servicetitan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/servicetitan-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/servicetitan/security/servicetitan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/servicetitan-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.servicetitan.com/
- group: other
  href: https://artifacts.apis.io/servicetitan/capabilities/servicetitan-capability-edges.yml
  title: ServiceTitan Business Capability Map
  type: CapabilityMap
  url: capabilities/servicetitan-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/servicetitan/overview
- group: agent
  href: https://artifacts.apis.io/servicetitan/agentic-access/servicetitan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/servicetitan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/servicetitan/security/servicetitan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servicetitan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/servicetitan/authentication/servicetitan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/servicetitan-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/servicetitan
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/servicetitan
- group: start
  title: ServiceTitan Developer Portal
  type: Portal
  url: https://developer.servicetitan.io/
- group: start
  title: Developer Welcome
  type: GettingStarted
  url: https://developer.servicetitan.io/docs/welcome/
- group: docs
  title: APIs Overview
  type: Documentation
  url: https://developer.servicetitan.io/docs/apis
- group: docs
  title: API Reference
  type: Documentation
  url: https://developer.servicetitan.io/api-details/
- group: docs
  title: Environments
  type: Documentation
  url: https://developer.servicetitan.io/docs/get-going-environments/
- group: docs
  title: APIs, App Keys & Client Keys
  type: Documentation
  url: https://developer.servicetitan.io/docs/faqs-apis-app-keys-client-keys/
- group: start
  title: Partner APIs Portal
  type: Portal
  url: https://partnerapis.servicetitan.io/apis/
- group: start
  title: Get started with API dev portal V2
  type: GettingStarted
  url: https://help.servicetitan.com/how-to/get-started-with-apidev-portal-v2
- group: operate
  title: Default API rate limits
  type: RateLimits
  url: https://help.servicetitan.com/problem-solution/what-are-the-default-api-rate-limits-in-servicetitan-for-regular-apis-and
- group: operate
  title: ServiceTitan Status
  type: StatusPage
  url: https://status.servicetitan.com/
- group: start
  title: ServiceTitan
  type: Portal
  url: https://www.servicetitan.com/
- group: docs
  title: Products
  type: Documentation
  url: https://www.servicetitan.com/products
- group: company
  title: ServiceTitan Blog
  type: Blog
  url: https://www.servicetitan.com/blog
- group: company
  title: ServiceTitan News
  type: Blog
  url: https://www.servicetitan.com/news
- group: company
  title: ''
  type: AboutUs
  url: https://www.servicetitan.com/about-us
- group: other
  title: ''
  type: CaseStudies
  url: https://www.servicetitan.com/customer-stories
- group: company
  title: ''
  type: Careers
  url: https://www.servicetitan.com/careers
- group: operate
  title: ServiceTitan Community
  type: Forums
  url: https://community.servicetitan.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.servicetitan.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.servicetitan.com/legal/terms-of-service
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.servicetitan.com/trust
- group: commercial
  title: ''
  type: Pricing
  url: https://www.servicetitan.com/pricing
- group: operate
  title: ''
  type: Contact
  url: https://www.servicetitan.com/contact
- group: company
  title: ServiceTitan Partners
  type: Partners
  url: https://www.servicetitan.com/partners
- group: start
  title: ServiceTitan App
  type: Login
  url: https://app.servicetitan.com/
- group: build
  title: Supply Chain Middleware Templates
  type: Tools
  url: https://github.com/servicetitan/request-middleware-templates
- group: build
  title: Stl.Fusion Real-Time Library
  type: Tools
  url: https://github.com/servicetitan/Stl.Fusion
- group: docs
  title: Postman Workspace (community)
  type: Documentation
  url: https://www.postman.com/api-evangelist/servicetitan
- group: other
  title: Marketplace
  type: Marketplace
  url: https://www.servicetitan.com/products/integrations
- group: docs
  title: Conduit Integration Platform
  type: Documentation
  url: https://www.servicetitan.com/products/conduit
- group: docs
  title: FieldRoutes
  type: Documentation
  url: https://www.servicetitan.com/products/fieldroutes
- group: docs
  title: Aspire
  type: Documentation
  url: https://www.servicetitan.com/products/aspire
- group: docs
  title: Convex
  type: Documentation
  url: https://www.servicetitan.com/products/convex
- group: docs
  title: Atlas Data Platform
  type: Documentation
  url: https://www.servicetitan.com/products/atlas
- group: commercial
  href: https://artifacts.apis.io/servicetitan/plans/servicetitan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/servicetitan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/servicetitan/rate-limits/servicetitan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/servicetitan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/servicetitan/finops/servicetitan-finops.yml
  title: ''
  type: FinOps
  url: finops/servicetitan-finops.yml
- group: design
  href: https://artifacts.apis.io/servicetitan/vocabulary/servicetitan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/servicetitan-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/servicetitan/rules/servicetitan-rules.yml
  title: ''
  type: SpectralRules
  url: rules/servicetitan-rules.yml
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: other
  title: ''
  type: Environments
  url: ''
- group: other
  href: https://artifacts.apis.io/servicetitan/privacy/servicetitan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/servicetitan-privacy-policy.yml
coverage:
  checked: '2026-12-11'
  detail: OpenAPI endpoints on api.servicetitan.com and api.servicetitan.io return 403/404, showing the API requires authentication.
  evidence:
  - status: 403
    url: https://api.servicetitan.com/openapi.json
  - status: 404
    url: https://api.servicetitan.io/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-25T00:00:00.000Z'
description: ServiceTitan is the operating system for the trades — all-in-one field service management software for residential and commercial contractors in HVAC, plumbing, electrical, roofing, garage door, pest control, refrigeration, fire & life safety, septic, landscape, and other service-based industries. The platform unifies CRM, dispatch, scheduling, job management, pricebook, mobile field execution, invoicing, payments, payroll, marketing attribution, memberships, service agreements, reporting, and Contact Center / Voice Agent capabilities behind a tenant-scoped V2 REST API surface accessed via OAuth 2.0 client credentials and a per-application App Key. ServiceTitan is the parent of FieldRoutes (pest), Aspire (landscape), and Convex (commercial sales), and ships Conduit as its integration platform.
examples:
- key_count: 2
  name: ServiceTitan Customer Create Example
  slug: servicetitan-customer-create-example
- key_count: 2
  name: ServiceTitan Invoice List Example
  slug: servicetitan-invoice-list-example
- key_count: 2
  name: ServiceTitan Job Create Example
  slug: servicetitan-job-create-example
features:
- All-in-one field service management for residential and commercial trades
- 24 published REST API surfaces covering CRM, JPM, Dispatch, Accounting, Pricebook, Inventory, and more
- OAuth 2.0 client-credentials authentication with per-tenant App Keys and Client IDs
- Default rate limit of 60 calls per second per application per tenant; Reporting API limited to 1 of the same report per minute per tenant
- Production and Integration (sandbox) environments with separate auth endpoints
- Webhooks V1 (closed to new subscriptions) plus polling via `modifiedOnOrAfter` for change tracking; Webhooks V2 in development
- Developer Portal V2 with API & Webhook Reference, app key management, and request access flow
- Tenant-scoped data — every API path includes the tenant ID and every request includes ST-App-Key
- Marketplace of certified partner integrations (Conduit, Zapier, Celigo, Prismatic, Workato, Rollout)
- 'Pro add-ons exposed via the same API surface: Marketing Pro, Dispatch Pro, Pricebook Pro, Scheduling Pro, Fleet Pro, Contact Center Pro, Field Pro, Voice Agent'
- Supply chain partner integrations through the open-source request-middleware-templates Liquid framework
- Sister platforms — FieldRoutes (pest), Aspire (landscape), Convex (commercial sales) — share the ServiceTitan account but have separate API surfaces not yet documented in the public developer portal
finops:
- has_sources: true
  method: derived
  name: ServiceTitan Finops
  primary_unit: ''
  service_category: ''
  slug: servicetitan-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/servicetitan.png
json_schemas:
- name: ServiceTitan Appointment
  property_count: 13
  slug: servicetitan-appointment
- name: ServiceTitan Customer
  property_count: 16
  slug: servicetitan-customer
- name: ServiceTitan Invoice
  property_count: 20
  slug: servicetitan-invoice
- name: ServiceTitan Job
  property_count: 22
  slug: servicetitan-job
- name: ServiceTitan Location
  property_count: 11
  slug: servicetitan-location
- name: ServiceTitan Pricebook Material
  property_count: 16
  slug: servicetitan-material
- name: ServiceTitan Payment
  property_count: 14
  slug: servicetitan-payment
- name: ServiceTitan Project
  property_count: 15
  slug: servicetitan-project
- name: ServiceTitan Pricebook Service
  property_count: 20
  slug: servicetitan-service
jsonld:
- class_count: 0
  name: Servicetitan Context
  property_count: 12
  slug: servicetitan-context
layout: provider
modified: '2026-05-25'
name: ServiceTitan
nav: Providers
network: true
overview: 'ServiceTitan publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 55 APIs, including Adjustments API, Appointment Assignments API, Appointments API, and 52 more. Tagged areas include Field Service Management, Trade, HVAC, Plumbing, and Electrical.


  The ServiceTitan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ServiceTitan''s developer surface includes support, authentication, developer portal, getting-started guide, documentation, engineering blog, pricing, and 61 more developer resources.'
plans:
- name: ServiceTitan Plans Pricing
  plan_count: 3
  slug: servicetitan-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: ServiceTitan Rate Limits
  slug: servicetitan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ServiceTitan — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: servicetitan-jsonschema-spectral-rules
scopes:
- name: ServiceTitan Scopes
  scope_count: 0
  slug: servicetitan-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.75
      facet: regulatory
      mean: 15.1
      score: 46.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.13
  coverage:
    artifact_dirs: 39
    catalog_earned: 78.8
    catalog_earned_first_party: 12.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 70.2
    contract_governance: 28.0
    contract_quality: 62.0
    developer_ergonomics: 58.7
    discoverability: 91.1
    operational_transparency: 33.3
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/servicetitan/servicetitan-2026-06-20T193732.png
security:
- kind: authentication
  name: ServiceTitan Authentication
  slug: servicetitan-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: ServiceTitan Domain Security
  slug: servicetitan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ServiceTitan Vulnerability Disclosure
  slug: servicetitan-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ServiceTitan Trust Center
  slug: servicetitan-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, PCI DSS
skill_count: 4
skills:
- name: servicetitan-create-and-retrieve-customer
  slug: servicetitan-create-and-retrieve-customer
  url: https://artifacts.apis.io/servicetitan/skills/servicetitan-create-and-retrieve-customer.md
- name: servicetitan-invoice-management
  slug: servicetitan-invoice-management
  url: https://artifacts.apis.io/servicetitan/skills/servicetitan-invoice-management.md
- name: servicetitan-payments-create-and-retrieve
  slug: servicetitan-payments-create-and-retrieve
  url: https://artifacts.apis.io/servicetitan/skills/servicetitan-payments-create-and-retrieve.md
- name: servicetitan-purchase-orders-workflow
  slug: servicetitan-purchase-orders-workflow
  url: https://artifacts.apis.io/servicetitan/skills/servicetitan-purchase-orders-workflow.md
slug: servicetitan
tags:
- Field Service Management
- Trade
- HVAC
- Plumbing
- Electrical
- Construction
- CRM
- Dispatch
- Accounting
- Pricebook
- Marketing
- Membership
- Webhook
- Scheduling
website: https://www.servicetitan.com/
---
