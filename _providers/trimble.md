---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 952
  human_in_the_loop: 11
  name: Trimble Agentic Access
  operation_count: 3138
  slug: trimble-agentic-access
  summary_line: 3138 operations · 952 acting · 11 human-in-the-loop
api_count: 34
apis:
- description: PC*MILER provides commercial vehicle routing and distance calculation APIs for logistics, freight, and transportation management. Delivers mileage, routing, tolls, and fuel optimization for trucking o
  name: Trimble PC*MILER API
  slug: trimble-pcmiler
- description: The Tekla API provides programmatic access to Tekla Structures, a leading Building Information Modeling (BIM) software for structural engineering and detailing. Enables custom model creation, data ext
  name: Tekla API
  slug: trimble-tekla
- description: The SketchUp API enables extension development for Trimble SketchUp, a widely-used 3D modeling and design tool. Supports Ruby and JavaScript APIs for building custom tools, plugins, and integrations f
  name: SketchUp API
  slug: trimble-sketchup
- description: The Trimble ProjectSight API provides portfolio and project information management for construction. Enables programmatic access to project data, submittals, RFIs, and document workflows for construct
  name: ProjectSight API
  slug: trimble-projectsight
- description: The Trimble CoPilot Navigation API enables in-cab navigation integration with cloud-based services for commercial vehicle fleets. Provides route delivery, real-time traffic, and truck-specific navigat
  name: CoPilot Navigation API
  slug: trimble-copilot
- description: Trimble Identity provides OAuth 2.0 / OpenID Connect authentication and authorization for all Trimble developer applications. Enables single sign-on across the Trimble platform for web, mobile, and de
  name: Trimble Identity API
  slug: trimble-identity
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to 2D Views. A 2D View can be created, viewed, updated, and deleted for any 2D file.
  name: Trimble 2D Views API
  phrasing_intents:
  - id: Listall2DViews
    intent: List 2D views in a project
    question: Which 2D views exist in a project?
  - id: CreateaNew2DView
    intent: Create a 2D view
    question: How do I add a new 2D view of a drawing to a project?
  - id: Createa2DViewMultipart
    intent: Create a 2D view with a multipart image upload
    question: Can I upload the thumbnail image separately when creating a 2D view?
  - id: Update2DViewMultipart
    intent: Update a 2D view with a multipart image upload
    question: Can I replace just the thumbnail of an existing 2D view?
  - id: Get2DViewdetails
    intent: Get a 2D view
    question: What rotation, zoom and page does a 2D view have?
  - id: Update2DView
    intent: Update a 2D view
    question: Can I change the rotation or zoom of an existing 2D view?
  - id: Delete2DView
    intent: Delete a 2D view
    question: How do I delete a 2D view?
  phrasing_ops: 7
  slug: trimble-2d-views-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate accessorial charge codes. Accessorial charge codes can be viewed and maintained in the TruckMate Codes Maintenance application.
  name: Trimble Accessorial Charge Codes API
  phrasing_intents:
  - id: GetAChargeCodes
    intent: List accessorial charge codes
    question: What accessorial charge codes can I use when billing freight?
  - id: PostACharge_Code
    intent: Create accessorial charge codes
    question: How do I add a new accessorial charge code?
  - id: GetAChargeCode
    intent: Get an accessorial charge code
    question: What are the settings of one accessorial charge code?
  - id: PutACharge_Code
    intent: Update an accessorial charge code
    question: How do I change the charge behavior of an accessorial charge code?
  - id: DeleteACharge_Code
    intent: Delete an accessorial charge code
    question: Can I delete an accessorial charge code that's already been used on a freight bill?
  - id: AccessorialChargeCodesGetAllAChargeDetails
    intent: List an accessorial charge code's details
    question: What detail lines make up a freight bill charge code?
  - id: AccessorialChargeCodesPostAChargeDetails
    intent: Add detail lines to an accessorial charge code
    question: How do I add new detail lines to an accessorial charge code?
  - id: AccessorialChargeCodesDeleteAllAChargeDetails
    intent: Remove all detail lines from an accessorial charge code
    question: Can I clear every detail line from a freight bill charge code?
  phrasing_ops: 53
  slug: trimble-accessorial-charge-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Accidents API from Trimble — 7 operation(s) for accidents.
  name: Trimble Accidents API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/accidents/cache
    intent: List safety accident records from the cache
    question: How do I pull all safety accident records from the Vista HR cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/accidents/cache/search/search
    intent: Search the accidents cache
    question: How do I pull safety accidents and injury records from Vista into a third party?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/accidents/cache/{ryvitId_value}
    intent: Get an accident record by its Ryvit ID
    question: How do I fetch one accident record using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/accidents/cache/__ryvitId/{ryvitId_value}
    intent: Get an accident by its Ryvit ID
    question: How do I fetch one injury record using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/accidents/cache/keyid/{KeyID}
    intent: Get an accident by its KeyID
    question: How do I find an accident record by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/accidents/cache/natural/{HRCo,Accident}
    intent: Get an accident by its natural key
    question: How do I fetch an accident record using its natural key (HRCo, Accident)?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/accidents/actions/add
    intent: Add a new accident record
    question: How do I add a new safety accident record to Vista HR?
  phrasing_ops: 7
  slug: trimble-accidents-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Account Parts API from Trimble — 6 operation(s) for account parts.
  name: Trimble Account Parts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/account_parts/cache
    intent: List cached account parts
    question: Which account parts are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/account_parts/cache/search/search
    intent: Search cached account parts
    question: How do I search cached account parts by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/account_parts/cache/{ryvitId_value}
    intent: Get an account part by Ryvit ID
    question: How do I fetch one account part by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/account_parts/cache/__ryvitId/{ryvitId_value}
    intent: Get an account part by Ryvit ID path
    question: Is there a Ryvit ID path to fetch an account part?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/account_parts/cache/keyid/{KeyID}
    intent: Get a cached account part by its KeyID
    question: Can I fetch a single cached GL account part using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/account_parts/cache/natural/{GLCo,PartNo}
    intent: Get a cached account part by GL company and part number
    question: Can I find a cached account part using its GL company and part number?
  phrasing_ops: 6
  slug: trimble-account-parts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate accounts payable invoices. Accounts payable invoices can be viewed in the AP Invoice Entry application.
  name: Trimble Accounts Payable Invoices API
  phrasing_intents:
  - id: GetApInvoices
    intent: List accounts payable invoices
    question: Which vendor bills have I entered into accounts payable?
  - id: PostApInvoices
    intent: Create accounts payable invoices
    question: How do I enter a new vendor bill into accounts payable?
  - id: GetApInvoice
    intent: Get an accounts payable invoice
    question: What vendor, amount and due date are on a specific AP invoice?
  - id: PutApInvoice
    intent: Update an accounts payable invoice
    question: Can I change the vendor bill number or amount on an AP invoice?
  - id: DeleteApInvoice
    intent: Delete an accounts payable invoice
    question: Can I remove a vendor bill I entered by mistake?
  - id: AccountsPayableInvoicesGetApInvoiceDriverDeductions
    intent: List driver deductions on an AP invoice
    question: Which driver deductions are included on a vendor bill?
  - id: AccountsPayableInvoicesPostApInvoiceDriverDeduction
    intent: Add driver deductions to an AP invoice
    question: How do I record that a driver deduction was taken from an accounts payable invoice?
  - id: AccountsPayableInvoicesGetApInvoiceDriverDeduction
    intent: Get a driver deduction on an AP invoice
    question: What amount and deduction code does one driver deduction line have?
  phrasing_ops: 20
  slug: trimble-accounts-payable-invoices-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate Accounts Receivables information. Accounts receivable information can be viewed in the AR Inquiry application.
  name: Trimble Accounts Receivables API
  phrasing_intents:
  - id: GetAccountsReceivables
    intent: List accounts receivable records
    question: Which customers have open accounts receivable?
  phrasing_ops: 1
  slug: trimble-accounts-receivables-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate Accounts Receivables Transaction Types. Accounts receivables transaction types can be viewed in the Codes Maintenance application > AR Transaction Types tab.
  name: Trimble Accounts Receivables Transaction Types API
  phrasing_intents:
  - id: GetArTransactionTypes
    intent: List accounts receivables transaction types
    question: What transaction types are set up for accounts receivables?
  phrasing_ops: 1
  slug: trimble-accounts-receivables-transaction-types-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to Activities
  name: Trimble Activities API
  phrasing_intents:
  - id: ListActivitiesofaProject/Object
    intent: List activities in a project or object
    question: What actions have been logged on a project or object?
  - id: PostCreateanewexportRequest
    intent: Export activities from a project
    question: How do I export activity logs from a project?
  - id: GetExportdetails
    intent: Get an activity export
    question: Has my activity export finished?
  - id: postActivitiesList
    intent: List activities with filters
    question: Can I filter activities by date range, users or activity types?
  - id: ActivityDetailsbyactivityId
    intent: Get an activity
    question: What happened in a specific activity?
  - id: ActivitylogsbyactivityId
    intent: List logs for an activity
    question: What log entries exist for an activity?
  phrasing_ops: 6
  slug: trimble-activities-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Add-Ons API from Trimble — 6 operation(s) for add-ons.
  name: Trimble Add Ons API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/addons/cache
    intent: List cached add-on records
    question: Which add-on records are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sl/2/data/addons/cache/search/search
    intent: Search cached add-on records
    question: How do I search cached add-on records by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/addons/cache/{ryvitId_value}
    intent: Get a cached add-on by Ryvit ID
    question: How do I fetch one cached add-on by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/addons/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached add-on by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a cached add-on by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/addons/cache/keyid/{KeyID}
    intent: Get a cached Vista SL add-on by key ID
    question: Can I fetch one Vista SL add-on object from the cache by its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/addons/cache/natural/{SLCo,Addon}
    intent: Get a cached Vista SL add-on by SLCo and add-on name
    question: Can I look up a Vista SL add-on by its SLCo code and add-on name?
  phrasing_ops: 6
  slug: trimble-add-ons-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Adjustment Batch Entries API from Trimble — 9 operation(s) for adjustment batch entries.
  name: Trimble Adjustment Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batch_entries/cache
    intent: List adjustment batch entries from the cache
    question: Which inventory adjustment batch entries have been posted in the current month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batch_entries/cache/search/search
    intent: Search adjustment batch entries in the cache
    question: Can I find adjustment batch entries changed since a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batch_entries/cache/{ryvitId_value}
    intent: Get an adjustment batch entry by Ryvit ID
    question: Can I fetch one adjustment batch entry using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get an adjustment batch entry by Ryvit ID (alternate path)
    question: Is there another path to fetch an adjustment batch entry by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batch_entries/cache/keyid/{KeyID}
    intent: Get one adjustment batch entry from the cache
    question: Can I fetch a single adjustment batch entry from the data cache by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get an adjustment batch entry by natural key
    question: Can I fetch an adjustment batch entry using its company, month, batch ID and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batch_entries/actions/add
    intent: Add an adjustment batch entry
    question: How do I post a new inventory adjustment batch entry?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batch_entries/actions/change
    intent: Change an adjustment batch entry
    question: Can I change the material or units on an existing adjustment batch entry?
  phrasing_ops: 9
  slug: trimble-adjustment-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Adjustment Batches API from Trimble — 7 operation(s) for adjustment batches.
  name: Trimble Adjustment Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batches/cache
    intent: List adjustment batches from the cache
    question: Which adjustment batches have been modified since a given date?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batches/cache/search/search
    intent: Search adjustment batches in the cache
    question: How do I find adjustment batches matching certain filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batches/cache/{ryvitId_value}
    intent: Get an adjustment batch by Ryvit ID
    question: How do I fetch one adjustment batch using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get an adjustment batch by Ryvit ID path
    question: Is there a Ryvit ID path to fetch one adjustment batch?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batches/cache/keyid/{KeyID}
    intent: Get an adjustment batch from Vista
    question: How do I pull one Vista adjustment batch by its cache key?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batches/actions/add
    intent: Add an adjustment batch
    question: How do I create a new adjustment batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/adj_batches/actions/post
    intent: Post an adjustment batch
    question: How do I post an adjustment batch to the ledger?
  phrasing_ops: 7
  slug: trimble-adjustment-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Agreement Services API from Trimble — 6 operation(s) for agreement services.
  name: Trimble Agreement Services API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/ag_services/cache
    intent: List cached agreement services
    question: Which agreement services are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/ag_services/cache/search/search
    intent: Search cached agreement services
    question: How do I search cached agreement services by name or status?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/ag_services/cache/{ryvitId_value}
    intent: Get an agreement service by Ryvit ID
    question: How do I fetch one agreement service by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/ag_services/cache/__ryvitId/{ryvitId_value}
    intent: Get an agreement service by Ryvit ID (legacy path)
    question: Is there an older Ryvit ID path to fetch an agreement service?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/ag_services/cache/id/{SMAgreementServiceID}
    intent: Get an agreement service by ID
    question: How do I look up one agreement service by its ID cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/ag_services/cache/natural/{SMCo,Agreement,Version,Service}
    intent: Get an agreement service by natural key
    question: How do I fetch an agreement service using its company, agreement, version and service parts?
  phrasing_ops: 6
  slug: trimble-agreement-services-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Agreements API from Trimble — 8 operation(s) for agreements.
  name: Trimble Agreements API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/agreements/cache
    intent: List cached agreements
    question: Which agreements are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/agreements/cache/search/search
    intent: Search cached agreements
    question: How do I search cached agreements by customer?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/agreements/cache/{ryvitId_value}
    intent: Get a cached agreement by Ryvit ID
    question: Can I fetch one cached agreement by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/agreements/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached agreement by Ryvit ID (alternate path)
    question: Is there a second path to fetch a cached agreement by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/agreements/cache/id/{SMAgreementID}
    intent: Look up an SM agreement by agreement ID
    question: How do I check the details of one Vista SM agreement when I have its agreement ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/agreements/cache/natural/{SMCo,Agreement,Revision}
    intent: Get a cached SM agreement by company, number and revision
    question: Can I find a cached agreement using its company, agreement number and revision instead of an agreement ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/agreements/actions/add
    intent: Create a new agreement
    question: How do I add a new agreement for a customer?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/agreements/actions/change
    intent: Change an existing agreement
    question: How do I change an existing agreement's price or renewal date?
  phrasing_ops: 8
  slug: trimble-agreements-api
- baseURL: https://tmm-api-local.fieldsystems.trimble.com:9638
  baseurl_source: declared
  description: The Antenna API from Trimble — 1 operation(s) for antenna.
  name: Trimble Antenna API
  phrasing_intents:
  - id: AntennaAPIController_GetAntennaInfoAsync
    intent: Get GNSS antenna parameters
    question: What GNSS antenna parameters are available for my receiver?
  - id: AntennaAPIController_SetAntennaHeightAsync
    intent: Set GNSS antenna height
    question: How do I set the height of my GNSS antenna?
  phrasing_ops: 2
  slug: trimble-antenna-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Appointments API allows e-commerce partners to select a delivery appointment for orders not yet created in TruckMate. The list of available appointment windows can be constrained to be not earlier
  name: Trimble Appointments API
  phrasing_intents:
  - id: GetAppointments
    intent: List pre-booked appointments
    question: Which appointments have been booked at a terminal zone?
  - id: PostAppointment
    intent: Create a pre-booked appointment
    question: How do I book a pickup or delivery appointment at a terminal zone?
  - id: GetAppointment
    intent: Get a pre-booked appointment
    question: What are the details of one booked appointment?
  - id: PutAppointment
    intent: Update a pre-booked appointment
    question: Can I change the earliest and latest delivery times on an appointment?
  phrasing_ops: 4
  slug: trimble-appointments-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Approved Change Orders API from Trimble — 14 operation(s) for approved change orders.
  name: Trimble Approved Change Orders API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/appd_change_orders/cache
    intent: List cached approved change orders
    question: What approved change orders are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/appd_change_orders/cache/search/search
    intent: Search cached approved change orders
    question: How do I search cached approved change orders by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/appd_change_orders/cache/{ryvitId_value}
    intent: Get one cached approved change order by Ryvit ID
    question: Can I fetch a cached approved change order by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/appd_change_orders/cache/__ryvitId/{ryvitId_value}
    intent: Get one cached approved change order by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a cached approved change order?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/appd_change_orders/cache/keyid/{KeyID}
    intent: Get an approved change order by key ID
    question: How do I fetch an approved change order when I only have its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/appd_change_orders/cache/natural/{PMCo,Project,ACO}
    intent: Get an approved change order by project and ACO
    question: How can I find an approved change order from its company, project and ACO number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/appd_change_orders/actions/add
    intent: Create an approved change order
    question: How do I add a new approved change order to a project?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/appd_change_orders/actions/add_line
    intent: Add a line item to an approved change order
    question: Can I add a line item to an approved change order after it's created?
  phrasing_ops: 14
  slug: trimble-approved-change-orders-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Assets API from Trimble — 6 operation(s) for assets.
  name: Trimble Assets API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/assets/cache
    intent: List cached equipment assets
    question: Which equipment assets have been set up in Vista Equipment Management?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/assets/cache/search/search
    intent: Search cached equipment assets
    question: How do I sync equipment asset master data from Vista EM into my system?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/assets/cache/{ryvitId_value}
    intent: Get a cached asset by Ryvit ID
    question: How do I fetch one cached asset by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/assets/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached asset by Ryvit ID (legacy path)
    question: Is there an older path that still resolves a cached asset by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/assets/cache/keyid/{KeyID}
    intent: Get a cached equipment asset by KeyID
    question: How do I fetch one equipment asset from the EM cache by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/assets/cache/natural/{EMCo,Equipment,Asset}
    intent: Get a cached asset by EMCo, equipment and asset
    question: Can I find an equipment asset in the EM cache using its EMCo, Equipment and Asset values?
  phrasing_ops: 6
  slug: trimble-assets-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Attachment Files API from Trimble — 7 operation(s) for attachment files.
  name: Trimble Attachment Files API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_files/cache
    intent: List cached Vista DM attachment file handles
    question: Which Vista DM attachments have been staged in App Xchange for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_files/cache/search/search
    intent: Search cached Vista DM attachment files
    question: How do I search cached Vista DM attachments by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_files/cache/{ryvitId_value}
    intent: Get a cached Vista DM attachment file handle
    question: Can I look up one cached Vista DM attachment by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_files/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached Vista DM attachment by Ryvit ID
    question: Is there a way to fetch a cached Vista DM attachment using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_files/cache/keyid/{KeyID}
    intent: Get a cached Vista DM attachment by KeyID
    question: Can I fetch a cached Vista DM attachment using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_files/cache/natural/{AttachmentID}
    intent: Get a cached Vista DM attachment by natural ID
    question: Can I fetch a cached Vista DM attachment using its natural AttachmentID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_files/actions/cache_file
    intent: Stage Vista DM attachment bytes in App Xchange
    question: How do I stage Vista DM attachment bytes in App Xchange so I can download them?
  phrasing_ops: 7
  slug: trimble-attachment-files-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Attachment Option API from Trimble — 5 operation(s) for attachment option.
  name: Trimble Attachment Option API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_options/cache
    intent: List cached attachment options
    question: Which attachment options are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_options/cache/search/search
    intent: Search cached attachment options
    question: How do I search cached attachment options by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_options/cache/{ryvitId_value}
    intent: Get one cached attachment option
    question: How do I fetch a single cached attachment option by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_options/cache/__ryvitId/{ryvitId_value}
    intent: Get cached attachment option by natural key
    question: Can I fetch a cached attachment option using its natural key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_options/cache/natural/{OnlyOneRow}
    intent: Get one Vista attachment option
    question: Where is the attachment option stored — database or filesystem?
  phrasing_ops: 5
  slug: trimble-attachment-option-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Attachment Types API from Trimble — 5 operation(s) for attachment types.
  name: Trimble Attachment Types API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_types/cache
    intent: List cached attachment types
    question: What attachment types are defined for document management in Vista?
  - id: POST/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_types/cache/search/search
    intent: Search cached attachment types
    question: Can I find attachment types modified after a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_types/cache/{ryvitId_value}
    intent: Get an attachment type by Ryvit ID
    question: How do I fetch one attachment type using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_types/cache/__ryvitId/{ryvitId_value}
    intent: Get an attachment type by Ryvit ID (alternate path)
    question: Is there another path to fetch an attachment type by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachment_types/cache/natural/{AttachmentTypeID}
    intent: Get a cached attachment type by its AttachmentTypeID
    question: What classification and retention rules apply to a Vista DM attachment type?
  phrasing_ops: 5
  slug: trimble-attachment-types-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Attachments API from Trimble — 7 operation(s) for attachments.
  name: Trimble Attachments API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachments/cache
    intent: List cached Vista DM attachment metadata
    question: Which attachments have been synced from Vista DM to the cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachments/cache/search/search
    intent: Search cached Vista DM attachment metadata
    question: How can I find Vista DM attachments changed since a date, without downloading the files?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachments/cache/{ryvitId_value}
    intent: Get a cached Vista DM attachment by Ryvit ID
    question: How do I fetch one cached Vista DM attachment by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachments/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached Vista DM attachment by Ryvit ID
    question: How do I fetch a cached Vista DM attachment using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachments/cache/keyid/{KeyID}
    intent: Look up a cached Vista DM attachment by KeyID
    question: What does the cached meta of a Vista DM attachment look like?
  - id: GET/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachments/cache/natural/{AttachmentID}
    intent: Look up a cached Vista DM attachment by natural ID
    question: Which file number does a cached Vista DM attachment have?
  - id: POST/direct/subscribers/{subscriber_code}/vista/dm/2/data/attachments/actions/add
    intent: Add an attachment to a Vista record
    question: How do I attach a file to a Vista record through the Direct API?
  phrasing_ops: 7
  slug: trimble-attachments-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: Gets Auth DTO
  name: Trimble Auth (BCF 2.1) API
  phrasing_intents:
  - id: ListAuthDetails
    intent: Get the BCF 2.1 authentication details
    question: What does the BCF 2.1 authentication endpoint return?
  phrasing_ops: 1
  slug: trimble-auth-bcf-2-1-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Automatic Earnings API from Trimble — 8 operation(s) for automatic earnings.
  name: Trimble Automatic Earnings API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/automatic_earnings/cache
    intent: List cached automatic earnings
    question: What automatic earnings are stored in the Vista PR cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/automatic_earnings/cache/search/search
    intent: Search automatic earnings cache entries
    question: What automatic earnings records were added or changed since a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/automatic_earnings/cache/{ryvitId_value}
    intent: Get an automatic earnings record by Ryvit ID
    question: How do I fetch one automatic earnings record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/automatic_earnings/cache/__ryvitId/{ryvitId_value}
    intent: Get cached automatic earnings by Ryvit ID
    question: Is there a way to pull one cached payroll automatic earnings entry using only its Ryvit identifier?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/automatic_earnings/cache/keyid/{KeyID}
    intent: Get an automatic earnings record by KeyID
    question: Can I look up an automatic earnings record by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/automatic_earnings/cache/natural/{PRCo,Employee,EarnCode,Seq}
    intent: Get an automatic earnings record by natural key
    question: How do I fetch automatic earnings by PR company, employee, earning code and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/automatic_earnings/actions/add
    intent: Add an automatic earnings record
    question: How do I add a new automatic earnings record for an employee?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/automatic_earnings/actions/change
    intent: Change an automatic earnings record
    question: How do I update an existing automatic earnings record?
  phrasing_ops: 8
  slug: trimble-automatic-earnings-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Batch Entries API from Trimble — 17 operation(s) for batch entries.
  name: Trimble Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entries/cache
    intent: List AR batch entries from the cache
    question: How do I pull all accounts receivable batch entries from the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entries/cache/search/search
    intent: Search AR batch entries in the cache
    question: How do I find past-due customer invoices that were added to an AR batch this month?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entries/cache/{ryvitId_value}
    intent: Get one AR batch entry by Ryvit ID
    question: How do I fetch a single AR batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get one AR batch entry by Ryvit ID path
    question: Is there a Ryvit ID path to fetch an AR batch entry by its record ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entries/cache/keyid/{KeyID}
    intent: Get one cached AR batch entry
    question: What are the details of a specific AR batch entry I found in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a cached AR batch entry by its natural key
    question: Can I fetch an AR batch entry from the cache using company, month, batch ID and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entries/actions/add_adjustment
    intent: Add an AR adjustment against an invoice
    question: How do I adjust an invoice that was already applied in Vista AR?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entries/actions/add_contract_inv
    intent: Add a contract-based invoice to an AR batch
    question: How do I invoice a customer for a contract?
  phrasing_ops: 17
  slug: trimble-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Batch Entry Lines API from Trimble — 5 operation(s) for batch entry lines.
  name: Trimble Batch Entry Lines API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entry_lines/cache
    intent: List AR batch entry lines from the cache
    question: How do I pull all the batch entry lines for a customer's AR batch process?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entry_lines/cache/search/search
    intent: Search AR batch entry lines in the cache
    question: How do I find AR batch lines that were modified within a date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entry_lines/cache/{ryvitId_value}
    intent: Get one AR batch entry line by Ryvit ID
    question: How do I fetch a single AR batch line using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entry_lines/cache/__ryvitId/{ryvitId_value}
    intent: Get one AR batch entry line by Ryvit ID (legacy path)
    question: Is there an older path that still fetches an AR batch line by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batch_entry_lines/cache/natural/{Co,Mth,BatchId,BatchSeq,ARLine}
    intent: Get one AR batch line by natural key
    question: How do I fetch an AR batch line using its company, month, batch and line?
  phrasing_ops: 5
  slug: trimble-batch-entry-lines-api
- baseURL: https://model-api11.connect.trimble.com
  baseurl_source: declared
  description: Batch Operations
  name: Trimble Batch Operations API
  phrasing_intents:
  - id: BatchGet
    intent: Get many entities or property sets in one request
    question: How do I fetch a large list of entities from a model in one call?
  phrasing_ops: 1
  slug: trimble-batch-operations-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Batches API from Trimble — 11 operation(s) for batches.
  name: Trimble Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batches/cache
    intent: List AR batches from the cache
    question: Which AR invoice and receipt batches are in the cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/batches/cache/search/search
    intent: Search AR batches cached for a subscriber
    question: How do I pull the cached AR batches for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batches/cache/{ryvitId_value}
    intent: Get an AR batch by its ID
    question: How do I fetch one cached AR batch by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batches/cache/__ryvitId/{ryvitId_value}
    intent: Get an AR batch by its __ryvitId
    question: Can I fetch a cached AR batch using its __ryvitId path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batches/cache/keyid/{KeyID}
    intent: Get a cached AR batch by KeyID
    question: What does the KeyID lookup return for a cached AR batch?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/batches/cache/natural/{Co,Mth,BatchId}
    intent: Get an AR batch by company, month and batch ID
    question: Can I fetch a cached AR batch by company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/batches/actions/add_invoice
    intent: Add an AR invoice batch
    question: How do I add a new AR invoice batch to the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/batches/actions/add_receipt
    intent: Add an AR receipt batch
    question: How do I add a new AR receipt batch to the cache?
  phrasing_ops: 11
  slug: trimble-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Benefit Codes API from Trimble — 7 operation(s) for benefit codes.
  name: Trimble Benefit Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/benefit_codes/cache
    intent: List benefit codes from the cache
    question: What benefit codes are set up for a company in Vista HR?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/benefit_codes/cache/search/search
    intent: Search benefit codes from the Vista HR cache
    question: Which benefit codes are set up for our Vista HR system?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/benefit_codes/cache/{ryvitId_value}
    intent: Get a benefit code by Ryvit ID
    question: How do I look up a benefit code using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/benefit_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a benefit code by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a benefit code by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/benefit_codes/cache/keyid/{KeyID}
    intent: Get a cached benefit code by its KeyID
    question: How do I retrieve a single cached benefit code when I have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/benefit_codes/cache/natural/{HRCo,BenefitCode}
    intent: Get a benefit code by HR Company and code
    question: How do I fetch a benefit code by its HR Company and Benefit Code?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/benefit_codes/actions/add
    intent: Add a benefit code
    question: How do I add a new health benefit code to Vista HR?
  phrasing_ops: 7
  slug: trimble-benefit-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Bill Of Materials API from Trimble — 11 operation(s) for bill of materials.
  name: Trimble Bill Of Materials API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mats/cache
    intent: List cached bill of materials
    question: What bill of materials records are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mats/cache/search/search
    intent: Search cached bill of materials
    question: How do I search cached bill of materials by filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mats/cache/{ryvitId_value}
    intent: Get a cached bill of materials by Ryvit ID
    question: Can I fetch one cached bill of materials by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mats/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached bill of materials by Ryvit ID (legacy path)
    question: Is there an older path to fetch a cached bill of materials by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mats/cache/keyid/{KeyID}
    intent: Get a BOM from the IN cache by key ID
    question: Can I read one Vista bill of materials from the cache using just its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mats/cache/natural/{INCo,LocGroup,MatlGroup,FinMatl}
    intent: Get a BOM from the IN cache by natural key
    question: Can I fetch a bill of materials from the IN cache by its natural key?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mats/actions/add
    intent: Add a bill of materials record
    question: How do I add a new bill of materials record to the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mats/actions/add_component
    intent: Add a component to a bill of materials
    question: How do I add a component to an existing bill of materials?
  phrasing_ops: 11
  slug: trimble-bill-of-materials-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Bill Of Materials Override API from Trimble — 6 operation(s) for bill of materials override.
  name: Trimble Bill Of Materials Override API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mat_overs/cache
    intent: List cached bill of materials overrides
    question: Which bill of materials overrides are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mat_overs/cache/search/search
    intent: Search cached bill of materials overrides
    question: How do I search cached BOM overrides by material group?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mat_overs/cache/{ryvitId_value}
    intent: Get a cached BOM override by Ryvit ID
    question: Can I fetch one cached bill of materials override by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mat_overs/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached BOM override by Ryvit ID
    question: Is there a Ryvit ID lookup for cached BOM overrides?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mat_overs/cache/keyid/{KeyID}
    intent: Get one Vista bill of materials override
    question: How do I read a single Bill Of Materials Override from the Vista cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/bill_of_mat_overs/cache/natural/{INCo,Loc,MatlGroup,FinMatl}
    intent: Get a cached BOM override by natural key
    question: Can I fetch a cached BOM override by its natural key of company, location, material group and finished material?
  phrasing_ops: 6
  slug: trimble-bill-of-materials-override-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Budget Codes API from Trimble — 6 operation(s) for budget codes.
  name: Trimble Budget Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/budget_codes/cache
    intent: List budget codes from the cache
    question: Which budget codes are in the Vista JC budget codes cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/budget_codes/cache/search/search
    intent: Search budget codes in the cache
    question: How do I search budget codes in the cache by name or code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/budget_codes/cache/{ryvitId_value}
    intent: Get a budget code by Ryvit ID
    question: How do I look up a budget code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/budget_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a budget code by Ryvit ID (legacy path)
    question: Is there an older path that still fetches a budget code by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/budget_codes/cache/keyid/{KeyID}
    intent: Get a cached job cost budget code
    question: What does a cached Vista job cost budget code contain?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/budget_codes/cache/natural/{PMCo,BudgetCode}
    intent: Get a budget code by PMCo and budget code
    question: How do I look up a budget code by its PMCo and budget code?
  phrasing_ops: 6
  slug: trimble-budget-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Call Handler API from Trimble — 8 operation(s) for call handler.
  name: Trimble Call Handler API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/call_handlers/cache
    intent: List cached call handlers
    question: What call handlers are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/call_handlers/cache/search/search
    intent: Search cached Vista call handlers
    question: Can I search the Vista call handler cache for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/call_handlers/cache/{ryvitId_value}
    intent: Get a cached call handler by Ryvit ID
    question: Can I fetch one cached call handler by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/call_handlers/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached call handler by Ryvit ID (alternate path)
    question: Is there another path to fetch a cached call handler by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/call_handlers/cache/id/{SMCallID}
    intent: Get a call handler by SMCallID
    question: Can I fetch one call handler from the cache using its SMCallID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/call_handlers/cache/natural/{SMCo,Call}
    intent: Get a call handler by co and call number
    question: Can I get a call handler by its natural key, co and call number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/call_handlers/actions/add
    intent: Add a call handler
    question: How do I add a new call handler for a customer?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/call_handlers/actions/change
    intent: Change an existing call handler
    question: Can I update an existing call handler record?
  phrasing_ops: 8
  slug: trimble-call-handler-api
- baseURL: https://us-east.api.trimble.com/connect/v2
  baseurl_source: declared
  description: Bind registry capabilities to a context and toggle them. Context-scoped capability bindings. A binding links a registry capability to a context (a project TRN) and tracks whether it is enabled there.
  name: Trimble Capabilities API
  phrasing_intents:
  - id: listContextCapabilities
    intent: List capabilities bound to a context
    question: Which registry capabilities are bound to my project context?
  - id: addContextCapability
    intent: Bind a registry capability to a context
    question: How do I turn on a registry capability for a project?
  - id: getContextCapability
    intent: Get a capability binding
    question: Is a particular capability bound to my context?
  - id: enableDisableContextCapability
    intent: Enable or disable a capability binding
    question: How do I turn off a capability binding without deleting it?
  - id: deleteContextCapability
    intent: Delete a capability binding (reserved)
    question: Is there a way to delete a capability binding from a context?
  phrasing_ops: 5
  slug: trimble-capabilities-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate Cash Receipts. Cash receipts can be viewed in the AR Cash Receipts application.
  name: Trimble Cash Receipts API
  phrasing_intents:
  - id: GetCashReceipts
    intent: List cash receipts
    question: What cash receipts have been recorded in TruckMate?
  - id: PostCashReceipts
    intent: Record a cash receipt
    question: How do I record a customer payment as a cash receipt?
  - id: GetCashReceipt
    intent: Get a cash receipt
    question: What details are on a specific cash receipt?
  - id: DeleteCashReceipt
    intent: Delete a cash receipt
    question: How do I remove a cash receipt I recorded by mistake?
  - id: PutCashReceipt
    intent: Update a cash receipt
    question: How do I change the check number or amount on a cash receipt?
  - id: CashReceiptsGetCashReceiptArPayments
    intent: List payments applied to a cash receipt
    question: Which invoices has a cash receipt been applied to?
  - id: CashReceiptsPostCashReceiptArPayments
    intent: Apply payments to a cash receipt
    question: How do I apply a payment to specific invoices on a cash receipt?
  - id: CashReceiptsGetCashReceiptArPayment
    intent: Get an applied payment on a cash receipt
    question: What amount was applied to a particular invoice on a cash receipt?
  phrasing_ops: 15
  slug: trimble-cash-receipts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Categories API from Trimble — 6 operation(s) for categories.
  name: Trimble Categories API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/categories/cache
    intent: List cached EM categories
    question: Which EM categories are in the Vista EM cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/categories/cache/search/search
    intent: Search cached EM categories
    question: How do I search cached EM categories by name or code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/categories/cache/{ryvitId_value}
    intent: Get one cached EM category by Ryvit ID
    question: How do I fetch a single EM category by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/categories/cache/__ryvitId/{ryvitId_value}
    intent: Get cached EM category by Ryvit ID path
    question: Is there a Ryvit ID path to fetch one EM category?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/categories/cache/keyid/{KeyID}
    intent: Get a Vista EM Categories cache entry by key
    question: How do I read a cached Vista EM Categories object from its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/categories/cache/natural/{EMCo,Category}
    intent: Get a Vista EM Categories cache entry by natural key
    question: Can I fetch a Vista EM category from its natural key of EMCo and category?
  phrasing_ops: 6
  slug: trimble-categories-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Category Discounts API from Trimble — 6 operation(s) for category discounts.
  name: Trimble Category Discounts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/category_discounts/cache
    intent: List cached category discounts
    question: Which material groups get discounts from a vendor group?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/category_discounts/cache/search/search
    intent: Search cached category discounts
    question: Can I find category discounts for one vendor and material group?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/category_discounts/cache/{ryvitId_value}
    intent: Get a cached category discount by ID
    question: How do I look up one category discount by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/category_discounts/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached category discount by ID
    question: Is there a way to fetch a category discount record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/category_discounts/cache/keyid/{KeyID}
    intent: Get a cached category discount by key
    question: How can I read one category discount from the cache using its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/category_discounts/cache/natural/{VendorGroup,Vendor,MatlGroup,Category}
    intent: Get a cached category discount by natural key
    question: How do I fetch a category discount from the cache using vendor group, vendor and material group?
  phrasing_ops: 6
  slug: trimble-category-discounts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Chart of Accounts API from Trimble — 6 operation(s) for chart of accounts.
  name: Trimble Chart of Accounts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/chart_of_accounts/cache
    intent: List all chart of accounts entries
    question: What accounts are in my chart of accounts?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/chart_of_accounts/cache/search/search
    intent: Search chart of accounts entries
    question: Can I search the chart of accounts by name or number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/chart_of_accounts/cache/{ryvitId_value}
    intent: Get a chart of accounts entry by Ryvit ID
    question: How do I look up one account by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/chart_of_accounts/cache/__ryvitId/{ryvitId_value}
    intent: Get a chart of accounts entry by Ryvit ID (legacy path)
    question: Is there an older path to fetch a chart of accounts entry by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/chart_of_accounts/cache/keyid/{KeyID}
    intent: Get a chart of accounts from the cache via cache key
    question: How do I pull a single chart of accounts row out of the cache using its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/chart_of_accounts/cache/natural/{GLCo,GLAcct}
    intent: Get a chart of accounts from the cache via GL Co and account
    question: Can I look up a chart of accounts row by its natural key of company and account number?
  phrasing_ops: 6
  slug: trimble-chart-of-accounts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate checks and check bills. Checks can be viewed in the AP Invoice Entry application.
  name: Trimble Checks API
  phrasing_intents:
  - id: GetChecks
    intent: List checks
    question: Which checks have been issued in TruckMate?
  - id: PostChecks
    intent: Create checks for vendors
    question: How do I issue a vendor check through Instant Checks?
  - id: GetCheck
    intent: Get a check
    question: What are the details of one check?
  - id: PutCheck
    intent: Update a check
    question: Can I change the payee or amount of a check?
  - id: DeleteCheck
    intent: Delete a check
    question: Can I delete a check that's already been voided?
  - id: ChecksGetBills
    intent: List bills on a check
    question: Which bills are attached to a check?
  - id: ChecksPostBills
    intent: Add bills to a check
    question: Can I add bills to a check that has already been posted?
  - id: ChecksGetBill
    intent: Get a bill on a check
    question: What amount and reference does one check bill show?
  phrasing_ops: 10
  slug: trimble-checks-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: 'APIs related to Clashes TC supports max length of 255 characters for clash names. Names are validated according to OS supported rules, so ones that contain non-printable ascii or with special meaning '
  name: Trimble Clashes API
  phrasing_intents:
  - id: ListallClashesinaproject
    intent: List clash reports in a project
    question: Which clash reports exist in my project?
  - id: CreateaNewClash
    intent: Create a clash report
    question: How do I create a clash report from several model versions?
  - id: GetClashDetails
    intent: Get a clash report's details
    question: What models and tolerance does a clash report use?
  - id: UpdateClash
    intent: Rename or reassign a clash report
    question: Can I change the name of a clash report?
  - id: DeleteClash
    intent: Delete a clash report
    question: How do I remove a clash report I no longer need?
  - id: ListAllClashItems
    intent: List items in a clash report
    question: Which model elements are involved in a clash report?
  phrasing_ops: 6
  slug: trimble-clashes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Class Templates API from Trimble — 8 operation(s) for class templates.
  name: Trimble Class Templates API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/class_templates/cache
    intent: List cached craft class templates
    question: Which craft class templates are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/class_templates/cache/search/search
    intent: Search cached craft class templates
    question: How do I find a cached class template modified after a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/class_templates/cache/{ryvitId_value}
    intent: Get a cached class template by Ryvit ID
    question: Can I fetch a cached class template using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/class_templates/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached class template by Ryvit ID path
    question: Is there a Ryvit ID path for cached class templates?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/class_templates/cache/keyid/{KeyID}
    intent: Get a cached craft class template by key id
    question: What are the details of a cached class template when I know its key id?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/class_templates/cache/natural/{PRCo,Craft,Class,Template}
    intent: Get a cached class template by its natural key
    question: Can I look up one cached craft class template by company, craft, class and template?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/class_templates/actions/add
    intent: Add a craft class template
    question: How do I add a new craft class template?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/class_templates/actions/change
    intent: Update a craft class template
    question: How do I change an existing craft class template?
  phrasing_ops: 8
  slug: trimble-class-templates-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Classes API from Trimble — 8 operation(s) for classes.
  name: Trimble Classes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/classes/cache
    intent: List craft classes
    question: What craft classes are set up for a trade?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/classes/cache/search/search
    intent: Search craft classes
    question: How do I find craft classes matching a name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/classes/cache/{ryvitId_value}
    intent: Get a craft class by Ryvit ID
    question: How do I look up a craft class by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/classes/cache/__ryvitId/{ryvitId_value}
    intent: Get a craft class by Ryvit ID (legacy path)
    question: Is there an older path to fetch a craft class by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/classes/cache/keyid/{KeyID}
    intent: Get a craft class by KeyID
    question: How do I fetch a craft class when I only have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/classes/cache/natural/{PRCo,Craft,Class}
    intent: Get a craft class by PRCo, Craft and Class
    question: How do I fetch a craft class by its trade, craft and class?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/classes/actions/add
    intent: Add a craft class
    question: How do I add a new craft class to a trade?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/classes/actions/change
    intent: Change an existing craft class
    question: How do I change the pay rates on an existing craft class?
  phrasing_ops: 8
  slug: trimble-classes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate client profiles. Client profiles can be viewed and maintained in the TruckMate Customer & Vendor Profiles application.
  name: Trimble Clients API
  phrasing_intents:
  - id: GetClients
    intent: List customer clients
    question: Which customer clients are set up in TruckMate?
  - id: PostClients
    intent: Create customer clients
    question: How do I add a new customer client?
  - id: GetClient
    intent: Get a customer client
    question: What are the details of one customer client?
  - id: PutClients
    intent: Update a customer client
    question: How do I change a customer client's address or phone?
  - id: DeleteClient
    intent: Delete a customer client
    question: How do I remove a customer client?
  - id: ClientsGetAChargeCodess
    intent: List a client's accessorial charges
    question: What accessorial charges are set on a customer client?
  - id: ClientsPostAChargeCodes
    intent: Add a client accessorial charge
    question: How do I bill a customer for an extra charge like a layover?
  - id: ClientsDeleteAllAChargeCodes
    intent: Remove all accessorial charges from a client
    question: How do I clear every extra charge code from a client?
  phrasing_ops: 82
  slug: trimble-clients-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Queue a cloud message for processing
  name: Trimble Cloud Events API
  phrasing_intents:
  - id: PostCloudEvents
    intent: Queue a cloud event message
    question: How do I send a cloud event from a third-party source to TruckMate?
  phrasing_ops: 1
  slug: trimble-cloud-events-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Codes API from Trimble — 6 operation(s) for codes.
  name: Trimble Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/codes/cache
    intent: List cached HR codes
    question: What HR codes are in the Vista HR cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/codes/cache/search/search
    intent: Search cached HR codes
    question: How do I search the cached HR codes for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/codes/cache/{ryvitId_value}
    intent: Get a cached HR code by ID
    question: How do I fetch one cached HR code by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached HR code by ID (legacy path)
    question: Is there an older path that still fetches a cached code by ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/codes/cache/natural/{HRCo,Code,Type}
    intent: Get a cached HR code by natural key
    question: How do I fetch a cached HR code using its HR company, code and type?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/codes/cache/keyid/{KeyID}
    intent: Get a cached HR code by key
    question: How do I read a Vista HR code from the cache?
  phrasing_ops: 6
  slug: trimble-codes-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to Comments
  name: Trimble Comments API
  phrasing_intents:
  - id: ListallComments
    intent: List comments on an object
    question: How do I see all comments on a model or issue?
  - id: CreateaNewComment
    intent: Post a comment on an object
    question: How do I comment on a model or issue?
  - id: GetCommentDetails
    intent: Get a comment's details
    question: What does a specific comment say?
  - id: UpdateComment
    intent: Edit a comment's text
    question: How do I edit a comment I already posted?
  - id: DeleteComment
    intent: Delete a comment
    question: How do I delete a comment?
  - id: GetListallattachments
    intent: List attachments on a comment
    question: Which files are attached to a comment?
  - id: PostAddattachments
    intent: Attach files to a comment
    question: How do I attach files to a comment?
  - id: DeleteRemoveattachments
    intent: Remove an attachment from a comment
    question: How do I remove a file from a comment?
  phrasing_ops: 11
  slug: trimble-comments-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Comments
  name: Trimble Comments (BCF 2.1) API
  phrasing_intents:
  - id: ListAllComments
    intent: List comments on a BCF topic
    question: What comments have been left on a BCF topic?
  - id: CreateCommentsForTopic
    intent: Add a comment to a BCF topic
    question: How do I reply to a BCF topic with a comment?
  - id: GetCommentByCommentId
    intent: Get one comment on a BCF topic
    question: What does a specific comment on a BCF topic say?
  - id: UpdateCommentByCommentId
    intent: Edit a comment on a BCF topic
    question: Can I change the text of a comment I already posted on a BCF topic?
  - id: DeleteCommentByCommentId
    intent: Delete a comment on a BCF topic
    question: How do I delete a comment from a BCF topic?
  phrasing_ops: 5
  slug: trimble-comments-bcf-2-1-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Comments
  name: Trimble Comments (BCF 3.0) API
  phrasing_intents:
  - id: getBcf30ProjectsByProjectIdTopicsByTopicIdComments
    intent: List comments on a BCF topic
    question: What comments have been posted on a BIM Collaboration Format topic?
  - id: postBcf30ProjectsByProjectIdTopicsByTopicIdComments
    intent: Comment on a BCF topic
    question: How do I reply to a comment on a BCF topic?
  - id: getBcf30ProjectsByProjectIdTopicsByTopicIdCommentsByCommentId
    intent: Get a BCF comment
    question: What does a specific comment on a BCF topic say?
  - id: putBcf30ProjectsByProjectIdTopicsByTopicIdCommentsByCommentId
    intent: Edit a BCF comment
    question: Can I edit a comment I already posted on a BCF topic?
  - id: deleteBcf30ProjectsByProjectIdTopicsByTopicIdCommentsByCommentId
    intent: Delete a BCF comment
    question: How do I delete a comment from a BCF topic?
  phrasing_ops: 5
  slug: trimble-comments-bcf-3-0-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate commodity codes. Commodity codes can be viewed and maintained in the TruckMate Codes Maintenance application.
  name: Trimble Commodities API
  phrasing_intents:
  - id: GetCommodities
    intent: List freight commodity codes
    question: What freight commodity codes can I use on freight bills?
  - id: PostCommodities
    intent: Create freight commodity codes
    question: How do I add a new commodity code for freight?
  - id: GetCommodity
    intent: Get one freight commodity code
    question: What are the details of a specific commodity code?
  - id: PutCommodityCode
    intent: Update a freight commodity code
    question: How do I change the description or class of an existing commodity code?
  - id: DeleteCommodityCode
    intent: Delete a freight commodity code
    question: How do I remove a commodity code I no longer use?
  phrasing_ops: 5
  slug: trimble-commodities-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to Companies
  name: Trimble Companies API
  phrasing_intents:
  - id: ListCompanies
    intent: List companies
    question: Which companies are set up in my account?
  - id: GetCompanyDetails
    intent: Get a company's details
    question: What are the details of one company?
  - id: UpdateCompany
    intent: Update a company's name, website and domains
    question: How do I change a company's name or website?
  - id: AddCompanyEmailDomains
    intent: Add email domains to a company
    question: How do I add new email domains to a company?
  - id: RemoveCompanyEmailDomains
    intent: Remove all email domains from a company
    question: How do I clear every email domain from a company?
  - id: UploadCompanyImage
    intent: Upload a company logo
    question: How do I upload a company logo?
  - id: ListUsersinaCompany
    intent: List users in a company
    question: Who are the users in a company?
  - id: AddUserstoCompany
    intent: Add users to a company
    question: How do I add new users to a company?
  phrasing_ops: 11
  slug: trimble-companies-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Compliance Codes API from Trimble — 6 operation(s) for compliance codes.
  name: Trimble Compliance Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_codes/cache
    intent: List cached compliance codes
    question: What compliance codes are in the Vista HQ cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_codes/cache/search/search
    intent: Search cached compliance codes
    question: How do I search the cached compliance codes for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_codes/cache/{ryvitId_value}
    intent: Get a cached compliance code by ID
    question: How do I fetch one compliance code from the cache by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached compliance code by ID (legacy path)
    question: Is there an older path that still resolves a compliance code by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_codes/cache/keyid/{KeyID}
    intent: Get a cached compliance code by key ID
    question: How do I fetch a compliance code using its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_codes/cache/natural/{CompCode}
    intent: Get a cached compliance code by its CompCode
    question: How do I look up a cached compliance code by its CompCode?
  phrasing_ops: 6
  slug: trimble-compliance-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Compliance Groups API from Trimble — 6 operation(s) for compliance groups.
  name: Trimble Compliance Groups API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_groups/cache
    intent: List cached compliance groups
    question: Which compliance groups are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_groups/cache/search/search
    intent: Search cached compliance groups
    question: How do I search cached compliance groups by name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_groups/cache/{ryvitId_value}
    intent: Get a cached compliance group by Ryvit ID
    question: Can I fetch one cached compliance group by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_groups/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached compliance group by Ryvit ID (legacy path)
    question: Is there an older path to fetch a compliance group by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_groups/cache/keyid/{KeyID}
    intent: Look up a compliance group by key ID
    question: Can I retrieve a compliance group object from the cache using its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/compliance_groups/cache/natural/{CompGroup}
    intent: Get a cached compliance group by CompGroup code
    question: How do I pull a single cached compliance group when I only know its CompGroup code?
  phrasing_ops: 6
  slug: trimble-compliance-groups-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Component Transfers API from Trimble — 6 operation(s) for component transfers.
  name: Trimble Component Transfers API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/component_transfers/cache
    intent: List cached component transfers
    question: What component transfers have been cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/component_transfers/cache/search/search
    intent: Search cached component transfers
    question: Can I search cached component transfers by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/component_transfers/cache/{ryvitId_value}
    intent: Get a cached component transfer by Ryvit ID
    question: How do I fetch one cached component transfer by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/component_transfers/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached component transfer by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a cached component transfer?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/component_transfers/cache/keyid/{KeyID}
    intent: Get a cached component transfer by cache key
    question: Can I fetch a cached component transfer record from Vista EM by its cache ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/component_transfers/cache/natural/{EMCo,Component,Seq}
    intent: Get a cached component transfer by EMCo, Component and Seq
    question: Can I look up one cached component transfer using its EMCo, Component and Seq values?
  phrasing_ops: 6
  slug: trimble-component-transfers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Component Types API from Trimble — 6 operation(s) for component types.
  name: Trimble Component Types API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/component_types/cache
    intent: List cached component types
    question: Which component types are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/component_types/cache/search/search
    intent: Search cached component types
    question: How do I search cached component types by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/component_types/cache/{ryvitId_value}
    intent: Get a cached component type by Ryvit ID
    question: How do I fetch one cached component type by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/component_types/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached component type by Ryvit ID path
    question: Is there a Ryvit ID path to fetch one cached component type?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/component_types/cache/keyid/{KeyID}
    intent: Get a cached component type by its KeyID
    question: How do I fetch one cached Vista EM component type using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/component_types/cache/natural/{EMGroup,ComponentTypeCode}
    intent: Get a cached component type by EM group and code
    question: How do I fetch a cached component type by EM group and component type code?
  phrasing_ops: 6
  slug: trimble-component-types-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Contacts API from Trimble — 7 operation(s) for contacts.
  name: Trimble Contacts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/contacts/cache
    intent: List cached Vista contacts
    question: What contacts are in the Vista HQ contacts cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/contacts/cache/search/search
    intent: Search cached contacts
    question: Can I search the cached contacts for a name or company?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/contacts/cache/{ryvitId_value}
    intent: Get a cached contact by Ryvit ID
    question: How do I fetch one cached contact when I know its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/contacts/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached contact by Ryvit ID (alternate path)
    question: Is there another path to fetch a cached contact by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/contacts/cache/hqcontactid/{HQContactID}
    intent: Get one HQ contact by HQ contact ID
    question: Can I fetch a single contact from the HQ cache by its HQ contact ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/contacts/cache/natural/{ContactGroup,ContactSeq}
    intent: Get a cached contact by group and sequence
    question: Can I fetch a cached contact using its contact group and contact sequence pair?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/contacts/actions/add
    intent: Add a contact record
    question: How do I add a new contact record to Vista HQ?
  phrasing_ops: 7
  slug: trimble-contacts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate container profile data. Container profiles can be viewed and maintained in the TruckMate Container Profiles application.
  name: Trimble Containers API
  phrasing_intents:
  - id: GetContainers
    intent: List containers
    question: Which containers have been registered in TruckMate?
  - id: GetContainer
    intent: Get a container
    question: What are the details of one container?
  phrasing_ops: 2
  slug: trimble-containers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Contract Close Batches API from Trimble — 7 operation(s) for contract close batches.
  name: Trimble Contract Close Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_batches/cache
    intent: List contract close batches from the cache
    question: Which contract close batches have been processed for a customer?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_batches/cache/search/search
    intent: Search contract close batches from the cache
    question: How do I pull contract close batches from the Vista JC contract close cache through Direct?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_batches/cache/{ryvitId_value}
    intent: Get a contract close batch by Ryvit ID
    question: Can I fetch one contract close batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a contract close batch by internal ID
    question: Can I fetch a single contract close batch when I know its internal Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a contract close batch by company, month and batch ID
    question: Can I look up a contract close batch by its company, month and batch ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_batches/cache/keyid/{KeyID}
    intent: Get a contract close batch by its KeyID
    question: Is there a way to fetch a contract close batch when I only have the KeyID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_batches/actions/add
    intent: Add a contract close batch
    question: How do I add a new contract close batch for a company and month?
  phrasing_ops: 7
  slug: trimble-contract-close-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Contract Closes Batch Entries API from Trimble — 7 operation(s) for contract closes batch entries.
  name: Trimble Contract Closes Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_entries/cache
    intent: List contract close batch entries
    question: What contract close batch entries have been added to the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_entries/cache/search/search
    intent: Search contract close batch entries
    question: How do I search contract close batch entries by contract?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_entries/cache/{ryvitId_value}
    intent: Get a contract close batch entry by ID
    question: How do I fetch one contract close batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a contract close batch entry by Ryvit ID
    question: Can I fetch a contract close batch entry using its Ryvit ID in the path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_entries/cache/keyid/{KeyID}
    intent: Get a cached contract close batch entry
    question: Can I look up a contract close batch entry from the cache by its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a contract close batch entry by natural key
    question: Can I fetch a contract close batch entry by company, month, batch ID and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_cls_entries/actions/add
    intent: Add a contract close batch entry
    question: How do I add a contract close batch entry for a job?
  phrasing_ops: 7
  slug: trimble-contract-closes-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Contract Headers API from Trimble — 10 operation(s) for contract headers.
  name: Trimble Contract Headers API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_headers/cache
    intent: List cached contract headers
    question: How do I get all the contract headers cached for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_headers/cache/search/search
    intent: Search cached contract headers
    question: How do I search cached contract headers by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_headers/cache/{ryvitId_value}
    intent: Get a cached contract header by Ryvit ID
    question: How do I fetch one cached contract header by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_headers/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached contract header by Ryvit ID path
    question: Is there a path that fetches a cached contract header using its Ryvit ID in the path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_headers/cache/keyid/{KeyID}
    intent: Get a Vista JC contract header by cache key ID
    question: Can I read one Vista JC contract header from the cache using only its cache key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_headers/cache/natural/{JCCo,Contract}
    intent: Get a Vista JC contract header by natural key
    question: How do I fetch a Vista JC contract header by company and contract number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_headers/actions/add
    intent: Add a contract header
    question: How do I add a new contract header to a company?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_headers/actions/change
    intent: Update a contract header
    question: How do I change an existing contract header's status or amount?
  phrasing_ops: 10
  slug: trimble-contract-headers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Contract Items API from Trimble — 9 operation(s) for contract items.
  name: Trimble Contract Items API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_items/cache
    intent: List cached contract items
    question: What contract items are in the Vista JC cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_items/cache/search/search
    intent: Search cached contract items
    question: How do I search the cached contract items for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_items/cache/{ryvitId_value}
    intent: Get a cached contract item by Ryvit ID
    question: How do I fetch one cached contract item by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_items/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached contract item by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a cached contract item?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_items/cache/keyid/{KeyID}
    intent: Get a cached contract item by its KeyID
    question: Can I read one Vista contract item out of the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_items/cache/natural/{JCCo,Contract,Item}
    intent: Get a cached contract item by company, contract and item
    question: Can I fetch a cached Vista contract item by its company, contract and item number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_items/actions/add
    intent: Add a contract item to a contract
    question: How do I add a new schedule of values item to an existing contract?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contract_items/actions/refresh_cache
    intent: Refresh the contract items cache
    question: How do I force a refresh of the cached contract items?
  phrasing_ops: 9
  slug: trimble-contract-items-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Contracts Forecast API from Trimble — 9 operation(s) for contracts forecast.
  name: Trimble Contracts Forecast API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts_forecast/cache
    intent: List cached contracts forecast rows
    question: What revenue and cost forecasts are stored for my contracts?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts_forecast/cache/search/search
    intent: Search cached contracts forecast data
    question: How do I pull forecasted revenue and cost percentages from Vista JC for one contract?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts_forecast/cache/{ryvitId_value}
    intent: Get a cached contracts forecast row
    question: Can I fetch one contracts forecast row by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts_forecast/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached contracts forecast row by Ryvit ID
    question: Can I fetch a contracts forecast row using its Ryvit ID in the path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts_forecast/cache/keyid/{KeyID}
    intent: Get a cached contracts forecast by KeyID
    question: Can I look up a single cached contracts forecast record by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts_forecast/cache/natural/{JCCo,Contract,ForecastMonth}
    intent: Get a cached contracts forecast row by natural key
    question: Can I fetch a contracts forecast row using its natural key (company, contract, month)?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts_forecast/actions/add
    intent: Add a forecast month to a JC contract
    question: How do I add a forecast month with revenue and cost percentages to a JC contract?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts_forecast/actions/change
    intent: Change a contract forecast month's percentages
    question: Can I change only the revenue percentage on a contract forecast month?
  phrasing_ops: 9
  slug: trimble-contracts-forecast-api
- baseURL: https://tmm-api-local.fieldsystems.trimble.com:9638
  baseurl_source: declared
  description: The CorrectionSource API from Trimble — 1 operation(s) for correctionsource.
  name: Trimble Correction Source API
  phrasing_intents:
  - id: CorrectionSourceController_GetCorrectionSourceAsync
    intent: Get GNSS correction source settings
    question: What GNSS correction source is my rover currently using?
  - id: CorrectionSourceController_SetCorrectionSourceAsync
    intent: Set correction source parameters
    question: How do I change the base station correction source for my GNSS receiver?
  phrasing_ops: 2
  slug: trimble-correctionsource-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Cost Adjustment Batch Entries API from Trimble — 8 operation(s) for cost adjustment batch entries.
  name: Trimble Cost Adjustment Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_bat_entries/cache
    intent: List cost adjustment batch entries
    question: Which cost adjustment batch entries have been posted in my job costing system?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_bat_entries/cache/search/search
    intent: Search cost adjustment batch entries in the cache
    question: How do I pull cost adjustment batches from the Vista JC cache for a single year?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_bat_entries/cache/{ryvitId_value}
    intent: Get a cost adjustment batch entry by Ryvit ID
    question: Can I fetch one cost adjustment batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_bat_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a cost adjustment batch entry by Ryvit ID
    question: Can I fetch a single cost adjustment batch using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_bat_entries/cache/keyid/{KeyID}
    intent: Get a cost adjustment batch by its KeyID
    question: Can I resolve a cost adjustment batch entry from its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_bat_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a cost adjustment batch by natural key
    question: How do I fetch a cost adjustment batch by company, month, batch ID and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_bat_entries/actions/add
    intent: Add a cost adjustment entry to a batch
    question: How do I add a cost adjustment entry to a job costing batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_bat_entries/actions/add_many
    intent: Add many entries to a cost adjustment batch
    question: How do I load several cost adjustment entries into an existing batch?
  phrasing_ops: 8
  slug: trimble-cost-adjustment-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Cost Adjustment Batches API from Trimble — 10 operation(s) for cost adjustment batches.
  name: Trimble Cost Adjustment Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_batches/cache
    intent: List cost adjustment batches
    question: Which cost adjustment batches exist for a month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_batches/cache/search/search
    intent: Search cost adjustment batches
    question: How do I find cost adjustment batches matching a filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_batches/cache/{ryvitId_value}
    intent: Get a cost adjustment batch by Ryvit ID
    question: How do I fetch one cost adjustment batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a cost adjustment batch by Ryvit ID (alternate path)
    question: Is there another path to fetch a cost adjustment batch by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_batches/cache/keyid/{KeyID}
    intent: Get a cost adjustment batch by KeyID
    question: How do I fetch a cost adjustment batch by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a cached job cost adjustment batch
    question: Can I read a job cost adjustment batch back from the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_batches/actions/add
    intent: Add a cost adjustment batch
    question: How do I add a new cost adjustment batch for a month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_adj_batches/actions/cancel
    intent: Cancel a job cost adjustment batch
    question: Can I cancel a cost adjustment batch so it isn't processed?
  phrasing_ops: 10
  slug: trimble-cost-adjustment-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Cost Codes API from Trimble — 6 operation(s) for cost codes.
  name: Trimble Cost Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_codes/cache
    intent: List cached cost codes
    question: What cost codes are in the Vista EM cost codes cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_codes/cache/search/search
    intent: Search cached cost codes
    question: How do I search cost codes by name or description in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_codes/cache/{ryvitId_value}
    intent: Get a cached cost code by Ryvit ID
    question: How do I look up one cost code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached cost code by Ryvit ID (legacy path)
    question: Is there an older path that fetches a cost code by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_codes/cache/keyid/{KeyID}
    intent: Get a cached cost code by its KeyID
    question: Can I retrieve a single cached cost code using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_codes/cache/natural/{EMGroup,CostCode}
    intent: Get a cached cost code by EM group and code
    question: How do I fetch a cost code by its EM group and cost code?
  phrasing_ops: 6
  slug: trimble-cost-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Cost Detail API from Trimble — 8 operation(s) for cost detail.
  name: Trimble Cost Detail API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail/cache
    intent: List cached cost detail records
    question: How do I pull all cost detail records from the Vista JC cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail/cache/search/search
    intent: Search cached cost detail records
    question: How do I find cost detail records modified within a date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail/cache/{ryvitId_value}
    intent: Get a cached cost detail record
    question: How do I fetch one cost detail record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached cost detail record by Ryvit ID
    question: Can I fetch a cost detail record using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail/cache/natural/{JCCo,Mth,CostTrans}
    intent: Get a cached cost detail record by natural key
    question: How do I fetch cost detail by its natural key of job, month and cost transaction?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail/cache/keyid/{KeyID}
    intent: Get one Vista JC cost detail from the cache
    question: How do I read a specific cost detail row from Vista JC from the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail/actions/refresh_cache
    intent: Refresh the cost detail cache
    question: How do I force a refresh of the cost detail cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail/actions/refresh_many
    intent: Refresh many cost detail records at once
    question: How do I bulk refresh cost detail records in one call?
  phrasing_ops: 8
  slug: trimble-cost-detail-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Cost Detail Period API from Trimble — 7 operation(s) for cost detail period.
  name: Trimble Cost Detail Period API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail_period/cache
    intent: List cost detail periods from the cache
    question: Which cost detail periods are in the Vista JC cost period cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail_period/cache/search/search
    intent: Search cost detail periods in the data cache
    question: How do I find cost detail periods changed since a date in Vista JC?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail_period/cache/{ryvitId_value}
    intent: Get a cost detail period by Ryvit ID
    question: How do I fetch one cost detail period by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail_period/cache/__ryvitId/{ryvitId_value}
    intent: Get a cost detail period by Ryvit ID (legacy path)
    question: Is there an older path that fetches a cost detail period by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail_period/cache/natural/{JCCo,Job,Phase,PhaseGroup,CostType,Mth}
    intent: Get a cost detail period by natural key
    question: How do I fetch a cost detail period by its natural key of job, phase and month?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail_period/cache/keyid/{KeyID}
    intent: Get a cached cost detail period by KeyID
    question: Can I fetch a single cached cost detail period using just its KeyID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_detail_period/actions/refresh_cache
    intent: Refresh the cost detail period cache
    question: How do I refresh the cost detail period cache for one job?
  phrasing_ops: 7
  slug: trimble-cost-detail-period-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Cost Details API from Trimble — 6 operation(s) for cost details.
  name: Trimble Cost Details API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_details/cache
    intent: List cached cost details
    question: How do I pull all cost details for a subscriber from the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_details/cache/search/search
    intent: Search cached cost details
    question: How do I search cached cost details for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_details/cache/{ryvitId_value}
    intent: Get a cached cost detail by Ryvit ID
    question: How do I fetch one cost detail by its Ryvit ID from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_details/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached cost detail by Ryvit ID (legacy path)
    question: Is there an older path that still fetches a cached cost detail by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_details/cache/natural/{EMCo,Mth,EMTrans}
    intent: Get a cached cost detail by natural key
    question: How do I fetch a cached cost detail by its natural key (EMCo, Mth, EMTrans)?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_details/cache/keyid/{KeyID}
    intent: Get a Vista EM cost details object from the cache
    question: How do I read a cost details object from the Vista EM cost cache using its key?
  phrasing_ops: 6
  slug: trimble-cost-details-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Cost Projection Batches API from Trimble — 8 operation(s) for cost projection batches.
  name: Trimble Cost Projection Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_batches/cache
    intent: List cost projection batches
    question: What cost projection batches exist for a job cost subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_batches/cache/search/search
    intent: Search cost projection batches
    question: How do I find cost projection batches changed since a date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_batches/cache/{ryvitId_value}
    intent: Get a cost projection batch by Ryvit ID
    question: How do I fetch one cost projection batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a cost projection batch by Ryvit ID (alternate path)
    question: Is there another path to fetch a cost projection batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_batches/cache/keyid/{KeyID}
    intent: Get a cached cost projection batch by KeyID
    question: How do I retrieve a single cached cost projection batch using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a cost projection batch by company, month and batch ID
    question: How do I fetch a cost projection batch by company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_batches/actions/add
    intent: Add a cost projection batch
    question: How do I add a new cost projection batch for a job?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_batches/actions/post
    intent: Post a cost projection batch
    question: How do I post a cost projection batch so it can be used?
  phrasing_ops: 8
  slug: trimble-cost-projection-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Cost Projection Entries API from Trimble — 8 operation(s) for cost projection entries.
  name: Trimble Cost Projection Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_bat_entries/cache
    intent: List cached cost projection entries
    question: What cost projection entries are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_bat_entries/cache/search/search
    intent: Search cached cost projection entries
    question: How do I search cached cost projection entries by job and cost type?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_bat_entries/cache/{ryvitId_value}
    intent: Get a cached cost projection entry by Ryvit ID
    question: How do I fetch one cached cost projection entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_bat_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached cost projection entry by Ryvit ID (legacy path)
    question: Is there an older path that still fetches a cached cost projection entry by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_bat_entries/cache/keyid/{KeyID}
    intent: Get a cached cost projection entry by KeyID
    question: Can I read a single cached cost projection entry using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_bat_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a cached cost projection entry by natural key
    question: How do I fetch a cached cost projection entry by company, month, batch and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_bat_entries/actions/change
    intent: Change a cost projection batch entry
    question: Can I plug a new projection amount into a job's cost projection batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/proj_bat_entries/actions/change_many
    intent: Change many cost projection entries at once
    question: Can I update several cost projection entries in one request?
  phrasing_ops: 8
  slug: trimble-cost-projection-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Countries API from Trimble — 5 operation(s) for countries.
  name: Trimble Countries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/countries/cache
    intent: List cached countries
    question: Which countries are in the Vista HQ cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/countries/cache/search/search
    intent: Search cached countries
    question: How do I find countries matching a name in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/countries/cache/{ryvitId_value}
    intent: Get a cached country by ID
    question: How do I fetch one cached country by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/countries/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached country by natural ID
    question: Can I fetch a cached country using its natural ID instead of Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/countries/cache/natural/{Country}
    intent: Get a cached country by its country key
    question: Can I retrieve a single HQ country from the cache using just its Country key?
  phrasing_ops: 5
  slug: trimble-countries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Craft Templates API from Trimble — 8 operation(s) for craft templates.
  name: Trimble Craft Templates API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/craft_templates/cache
    intent: List cached craft templates
    question: What craft templates are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/craft_templates/cache/search/search
    intent: Search cached craft templates
    question: Which craft templates were changed since a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/craft_templates/cache/{ryvitId_value}
    intent: Get a cached craft template by Ryvit ID
    question: How do I fetch one cached craft template by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/craft_templates/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached craft template by Ryvit ID (legacy path)
    question: Is there a legacy path to fetch a cached craft template by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/craft_templates/cache/keyid/{KeyID}
    intent: Get a cached craft template by its KeyID
    question: Can I pull one craft template out of the cache using only its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/craft_templates/cache/natural/{PRCo,Craft,Template}
    intent: Get a cached craft template by natural key
    question: Can I fetch a cached craft template using its construction code, craft and template?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/craft_templates/actions/add
    intent: Add a craft template
    question: How do I add a new craft template to the payroll program?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/craft_templates/actions/change
    intent: Change an existing craft template
    question: How do I update an existing craft template?
  phrasing_ops: 8
  slug: trimble-craft-templates-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Crafts API from Trimble — 8 operation(s) for crafts.
  name: Trimble Crafts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crafts/cache
    intent: List cached crafts
    question: Which crafts are in the Vista Payroll Craft cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/crafts/cache/search/search
    intent: Search cached Crafts records
    question: Can I search cached Crafts records for a company?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crafts/cache/{ryvitId_value}
    intent: Get a cached crafts record
    question: How do I read one cached crafts record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crafts/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached crafts record by Ryvit ID
    question: Can I fetch a cached crafts record using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crafts/cache/keyid/{KeyID}
    intent: Get a Crafts record by key ID
    question: Can I fetch one Crafts material by its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crafts/cache/natural/{PRCo,Craft}
    intent: Get a cached craft by company and craft code
    question: Can I fetch a single cached craft using its PRCo and Craft code?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/crafts/actions/add
    intent: Add a craft to payroll
    question: How do I add a new craft to the payroll craft program?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/crafts/actions/change
    intent: Update a craft in payroll
    question: How do I change an existing craft in the payroll craft program?
  phrasing_ops: 8
  slug: trimble-crafts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Credit Notes API from Trimble — 6 operation(s) for credit notes.
  name: Trimble Credit Notes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/credit_notes/cache
    intent: List credit notes cached for a subscriber
    question: Which credit notes are stored in the Vista AR cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/credit_notes/cache/search/search
    intent: Search cached credit notes
    question: How do I search credit notes in the Vista AR cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/credit_notes/cache/{ryvitId_value}
    intent: Get a cached credit note by Ryvit ID
    question: How do I fetch one credit note from the cache using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/credit_notes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached credit note by Ryvit ID (alternate path)
    question: Is there another path to fetch a credit note by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/credit_notes/cache/keyid/{KeyID}
    intent: Get an AR credit note by key ID
    question: How do I get a credit note when I only have its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/credit_notes/cache/natural/{CustGroup,Customer,Seq}
    intent: Get an AR credit note from its natural key
    question: Can I look up a credit note by customer group, customer and sequence?
  phrasing_ops: 6
  slug: trimble-credit-notes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Crew Timesheets API from Trimble — 7 operation(s) for crew timesheets.
  name: Trimble Crew Timesheets API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crew_timesheets/cache
    intent: List cached crew timesheets
    question: What crew timesheets have been cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/crew_timesheets/cache/search/search
    intent: Search cached crew timesheets
    question: How do I find crew timesheet entries in Vista PR for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crew_timesheets/cache/{ryvitId_value}
    intent: Get a cached crew timesheet by ID
    question: How do I fetch one cached crew timesheet by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crew_timesheets/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached crew timesheets row by Ryvit ID
    question: Can I fetch a crew timesheet cache entry using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crew_timesheets/cache/natural/{PRCo,Crew,PostDate,SheetNum}
    intent: Get a cached crew timesheet by crew, date and sheet
    question: How do I look up one cached crew timesheet using its PRCo, crew, post date and sheet number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crew_timesheets/cache/keyid/{KeyID}
    intent: Get a cached crew timesheet by its KeyID
    question: Can I fetch a cached crew timesheet by its Vista KeyID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/crew_timesheets/actions/refresh_cache
    intent: Refresh the crew timesheets cache
    question: How do I force a refresh of the cached crew timesheets?
  phrasing_ops: 7
  slug: trimble-crew-timesheets-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Crews API from Trimble — 7 operation(s) for crews.
  name: Trimble Crews API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crews/cache
    intent: List cached Vista PR crews
    question: What crews are cached for my Vista PR subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/crews/cache/search/search
    intent: Search cached Vista PR crews
    question: How do I search cached crews for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crews/cache/{ryvitId_value}
    intent: Get a cached Vista PR crew by ID
    question: Can I fetch one cached crew by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crews/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached Vista PR crew by its __ryvitId
    question: Can I look up a cached crew by its __ryvitId?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crews/cache/natural/{PRCo,Crew}
    intent: Get a cached Vista PR crew by PRCo and crew number
    question: How do I fetch a cached Vista PR crew by its PRCo and crew number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/crews/cache/keyid/{KeyID}
    intent: Look up a Vista PR Crews cache object
    question: Can I read a cached Vista PR Crews record by its key?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/crews/actions/add
    intent: Add a Vista PR crew
    question: How do I add a new crew to Vista PR?
  phrasing_ops: 7
  slug: trimble-crews-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: 'Retrieves, creates, updates and deletes TruckMate currency rates. Currency rate information can be viewed in the GL Chart of Accounts application > Currency tab and Driver Pay Contracts application > '
  name: Trimble Currency Rates API
  phrasing_intents:
  - id: GetCurrencyRates
    intent: List currency exchange rates
    question: What exchange rates are set up for a location?
  - id: PostCurrencyRates
    intent: Create currency rates
    question: How do I add a new exchange rate for a currency?
  - id: GetCurrencyRate
    intent: Get a currency rate
    question: What exchange rate is set for a specific currency?
  - id: PutCurrencyRate
    intent: Update a currency rate
    question: How do I change an existing exchange rate?
  - id: DeleteCurrencyRate
    intent: Delete a currency rate
    question: How do I remove an outdated exchange rate?
  phrasing_ops: 5
  slug: trimble-currency-rates-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate custom defined field definitions. Custom defined fields are configured in the User Fields application.
  name: Trimble Custom Defined Fields API
  phrasing_intents:
  - id: GetCustomDefinedFields
    intent: List custom defined fields
    question: What custom fields have been defined in TruckMate?
  - id: GetCustomDefinedField
    intent: Get one custom defined field
    question: How do I look up a single custom field definition by ID?
  - id: CustomDefinedFieldsGetCustomDefinedFieldValidValues
    intent: List valid values of a custom field
    question: What options are available for a LIST-type custom field?
  phrasing_ops: 3
  slug: trimble-custom-defined-fields-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Daily Logs API from Trimble — 6 operation(s) for daily logs.
  name: Trimble Daily Logs API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/daily_logs/cache
    intent: List cached daily logs
    question: What daily logs have been cached for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/daily_logs/cache/search/search
    intent: Search cached daily logs
    question: How do I search daily logs for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/daily_logs/cache/{ryvitId_value}
    intent: Get a cached daily log by Ryvit ID
    question: How do I fetch one cached daily log by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/daily_logs/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached daily log by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a daily log from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/daily_logs/cache/keyid/{KeyID}
    intent: Get a cached Viewpoint PM daily log
    question: Can I fetch a cached daily log by its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/daily_logs/cache/natural/{PMCo,Project,LogDate,DailyLog}
    intent: Get a cached daily log by natural key
    question: How do I fetch a cached daily log by its natural key?
  phrasing_ops: 6
  slug: trimble-daily-logs-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Deduction and Liability Codes API from Trimble — 6 operation(s) for deduction and liability codes.
  name: Trimble Deduction and Liability Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/dedn_liab_codes/cache
    intent: List deduction and liability codes
    question: What deduction and liability codes are set up in Vista PR for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/dedn_liab_codes/cache/search/search
    intent: Search deduction and liability codes
    question: How do I find a deduction code by its description?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/dedn_liab_codes/cache/{ryvitId_value}
    intent: Get a deduction or liability code by ID
    question: What is the description of a deduction code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/dedn_liab_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a deduction or liability code by Ryvit ID
    question: Is there a way to fetch a deduction code using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/dedn_liab_codes/cache/key/{KeyID}
    intent: Get a deduction or liability code from the cache
    question: How do I read a cached deduction or liability code by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/dedn_liab_codes/cache/natural/{PRCo,DLCode}
    intent: Get a deduction or liability code by PRCo and code
    question: How do I find a deduction code by its PRCo and code?
  phrasing_ops: 6
  slug: trimble-deduction-and-liability-codes-api
- baseURL: https://pset-api.eu-west-1.connect.trimble.com/v1
  baseurl_source: declared
  description: Operations with `definition` resources.
  name: Trimble Definitions API
  phrasing_intents:
  - id: ListDefinitions
    intent: List property set definitions in a library
    question: Which property set definitions exist in a property set library?
  - id: CreateDefinition
    intent: Create a property set definition
    question: How do I define a new property set schema for a library?
  - id: GetDefinition
    intent: Get a property set definition
    question: What schema and types does a property set definition have?
  - id: DeleteDefinition
    intent: Mark a property set definition as deleted
    question: How do I retire a property set definition without deleting its data?
  - id: UpsertDefinition
    intent: Update or undelete a property set definition
    question: How do I change the schema of an existing property set definition?
  - id: ListDefinitionVersions
    intent: List versions of a property set definition
    question: What versions exist for a property set definition?
  - id: ValidatePsets
    intent: Validate existing property sets against a definition schema
    question: How many existing property sets pass validation against a proposed definition schema?
  - id: GetDefinitionVersion
    intent: Get one version of a property set definition
    question: What did a property set definition look like at a specific version?
  phrasing_ops: 9
  slug: trimble-definitions-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Doc Types API from Trimble — 6 operation(s) for doc types.
  name: Trimble Doc Types API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/doc_types/cache
    intent: List document types from the cache
    question: Which document types are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/doc_types/cache/search/search
    intent: Search cached document types
    question: How do I find document types matching certain filters in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/doc_types/cache/{ryvitId_value}
    intent: Get a cached document type by Ryvit ID
    question: How do I fetch one cached document type by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/doc_types/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached document type by Ryvit ID (path version)
    question: Is there a path-based lookup for a cached document type by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/doc_types/cache/keyid/{KeyID}
    intent: Get a cached Vista PM doc type by key ID
    question: How do I look up a Vista PM doc type from the cache using its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/doc_types/cache/natural/{DocType}
    intent: Get a cached Vista PM doc type by type name
    question: Can I fetch a cached Vista PM document type using its natural type name?
  phrasing_ops: 6
  slug: trimble-doc-types-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Document References
  name: Trimble Document References (BCF 2.1) API
  phrasing_intents:
  - id: ListAllDocumentReferences
    intent: List document references on a BCF topic
    question: Which documents are referenced on a BCF topic?
  - id: CreateDocumentReferenceForTopic
    intent: Add a document reference to a BCF topic
    question: How do I attach a project document to a BCF topic?
  - id: UpdateDocumentReferenceById
    intent: Update a document reference on a BCF topic
    question: Can I change the document a BCF topic references?
  - id: DeleteDocumentReferenceById
    intent: Remove a document reference from a BCF topic
    question: How do I remove a document reference from a BCF topic?
  phrasing_ops: 4
  slug: trimble-document-references-bcf-2-1-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Document References
  name: Trimble Document References (BCF 3.0) API
  phrasing_intents:
  - id: getBcf30ProjectsByProjectIdTopicsByTopicIdDocumentReferences
    intent: List document references on a BCF topic
    question: Which documents are referenced on a BCF topic?
  - id: postBcf30ProjectsByProjectIdTopicsByTopicIdDocumentReferences
    intent: Add a document reference to a BCF topic
    question: How do I attach a document to a BCF topic?
  - id: putBcf30ProjectsByProjectIdTopicsByTopicIdDocumentReferencesByDocumentReferenceId
    intent: Update a document reference on a BCF topic
    question: Can I change the document a topic reference points to?
  - id: deleteBcf30ProjectsByProjectIdTopicsByTopicIdDocumentReferencesByDocumentReferenceId
    intent: Delete a document reference from a BCF topic
    question: Can I remove a document reference from a topic?
  phrasing_ops: 4
  slug: trimble-document-references-bcf-3-0-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Documents API allows for public viewing of specific imaging documents through a URL linked with a time sensitive token. Synergize by Microdea is currently the only Document Management System suppo
  name: Trimble Documents API
  phrasing_intents:
  - id: GetImagingDocumentConfigs
    intent: List imaging document configurations
    question: Which imaging document types are configured for my TruckMate account?
  - id: GetDocument
    intent: Get an imaging document
    question: How do I download a bill as a PDF from the imaging system?
  - id: PostToken
    intent: Generate a document access token
    question: How do I get a time-sensitive token to read a document?
  phrasing_ops: 3
  slug: trimble-documents-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Documents
  name: Trimble Documents (BCF 2.1) API
  phrasing_intents:
  - id: ListAllDocumentsInAProject
    intent: List documents in a BCF 2.1 project
    question: Which documents have been uploaded to a BCF 2.1 project?
  - id: CreateNewDocumentsInProject
    intent: Upload a document to a BCF 2.1 project
    question: How do I upload a file into a BCF 2.1 project?
  - id: GetDocumentByDocumentId
    intent: Download a BCF 2.1 document
    question: How do I download a document from a BCF 2.1 project?
  phrasing_ops: 3
  slug: trimble-documents-bcf-2-1-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Documents
  name: Trimble Documents (BCF 3.0) API
  phrasing_intents:
  - id: getBcf30ProjectsByProjectIdDocuments
    intent: List documents uploaded to a project
    question: Which files have been uploaded to a BCF 3.0 project?
  - id: postBcf30ProjectsByProjectIdDocuments
    intent: Upload a file to a BCF 3.0 project
    question: How do I upload a file into a BCF 3.0 project?
  - id: getBcf30ProjectsByProjectIdDocumentsByDocumentId
    intent: Download a document from a BCF 3.0 project
    question: Can I download a document from a BCF 3.0 project as a file?
  phrasing_ops: 3
  slug: trimble-documents-bcf-3-0-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Drawing Logs API from Trimble — 6 operation(s) for drawing logs.
  name: Trimble Drawing Logs API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/drawing_logs/cache
    intent: List drawing logs from the cache
    question: How do I pull all drawing logs for a subscriber from the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/drawing_logs/cache/search/search
    intent: Search cached drawing logs
    question: How do I search drawing logs in the cache for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/drawing_logs/cache/{ryvitId_value}
    intent: Get a cached drawing log by Ryvit ID
    question: How do I fetch one drawing log from the cache by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/drawing_logs/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached drawing log by Ryvit ID (legacy path)
    question: Is there an older path that still fetches a cached drawing log by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/drawing_logs/cache/keyid/{KeyID}
    intent: Get one Vista PM drawing log
    question: How do I fetch a single Viewpoint Vista PM drawing log from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/drawing_logs/cache/natural/{PMCo,Project,DrawingType,Drawing}
    intent: Get a cached drawing log by natural key
    question: How do I fetch a drawing log from the cache using its project, drawing type and drawing?
  phrasing_ops: 6
  slug: trimble-drawing-logs-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate driver deduction codes. Driver deduction codes can be viewed in the Driver Pay Contracts application > Deduction tab.
  name: Trimble Driver Deduction Codes API
  phrasing_intents:
  - id: GetDriverDeductionCodes
    intent: List driver deduction codes
    question: What deduction codes can be used on driver pay contracts?
  phrasing_ops: 1
  slug: trimble-driver-deduction-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate driver deductions. Driver deductions can be viewed in the Driver Pay Audit application > Deductions tab.
  name: Trimble Driver Deductions API
  phrasing_intents:
  - id: GetDriverDeductions
    intent: List driver deductions
    question: Which deductions have been taken from a driver's pay?
  - id: PostDriverDeductions
    intent: Create driver deduction records
    question: How do I record a new deduction against a driver's pay in TruckMate?
  - id: GetDriverDeduction
    intent: Get one driver deduction
    question: What is recorded on a specific deduction taken from a driver?
  - id: PutDriverDeduction
    intent: Update a driver deduction
    question: Can I change the deduction code or amount on a deduction?
  - id: DeleteDriverDeduction
    intent: Delete a driver deduction
    question: Can I delete a deduction that was already approved?
  phrasing_ops: 5
  slug: trimble-driver-deductions-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate driver payment codes. Driver payment codes can be viewed in the Driver Pay Contracts application > Pay tab.
  name: Trimble Driver Payment Codes API
  phrasing_intents:
  - id: GetDriverPaymentCodes
    intent: List driver payment codes
    question: What pay codes are set up for drivers?
  phrasing_ops: 1
  slug: trimble-driver-payment-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate driver payments. Driver payments can be viewed in the Driver Pay Audit application > Payments tab.
  name: Trimble Driver Payments API
  phrasing_intents:
  - id: GetDriverPayments
    intent: List driver payments
    question: Which payments have been recorded for my drivers?
  - id: PostDriverPayments
    intent: Create a driver payment record
    question: How do I record a new payment for a driver in TruckMate?
  - id: GetDriverPayment
    intent: Get a driver payment
    question: What are the details of one driver payment?
  - id: PutDriverPayment
    intent: Update a driver payment record
    question: Can I change the payment state of an existing driver payment?
  - id: DeleteDriverPayment
    intent: Delete a driver payment
    question: Can I remove a driver payment record?
  phrasing_ops: 5
  slug: trimble-driver-payments-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate driver statements. Driver statements can be viewed in the Driver Pay Audit application > Pay Statement History.
  name: Trimble Driver Statements API
  phrasing_intents:
  - id: GetDriverStatements
    intent: List driver pay statements
    question: Can I see every driver statement in the pay audit history?
  - id: GetDriverStatement
    intent: Get one driver statement
    question: How do I open a single driver statement?
  phrasing_ops: 2
  slug: trimble-driver-statements-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate driver profiles. Driver profiles can be viewed and maintained in the TruckMate Driver Profiles application.
  name: Trimble Drivers API
  phrasing_intents:
  - id: GetDrivers
    intent: List drivers
    question: Which drivers are set up in TruckMate?
  - id: PostDrivers
    intent: Create drivers
    question: How do I add a new driver to TruckMate?
  - id: GetDriver
    intent: Get a driver
    question: What are the details of one driver?
  - id: PutDriver
    intent: Update a driver
    question: How do I change a driver's pay type or status?
  - id: DeleteDriver
    intent: Delete a driver
    question: How do I remove a driver from TruckMate?
  - id: DriversGetDriverAvailability
    intent: Get a driver's projected availability
    question: When is a particular driver projected to be available?
  phrasing_ops: 6
  slug: trimble-drivers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Earn Types API from Trimble — 6 operation(s) for earn types.
  name: Trimble Earn Types API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/earn_types/cache
    intent: List cached earn types
    question: What earn types are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/earn_types/cache/search/search
    intent: Search cached earn types
    question: How do I search cached earn types by name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/earn_types/cache/{ryvitId_value}
    intent: Get a cached earn type by ID
    question: How do I fetch one cached earn type by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/earn_types/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached earn type by Ryvit ID
    question: Can I fetch a cached earn type using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/earn_types/cache/keyid/{KeyID}
    intent: Get an earned item by cache key
    question: Can I fetch an earn type object from the Vista HM cache by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/earn_types/cache/natural/{EarnType}
    intent: Get a cached earn type by its natural key
    question: Can I retrieve a cached earn type directly by its EarnType code instead of a cache key ID?
  phrasing_ops: 6
  slug: trimble-earn-types-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Earning Codes API from Trimble — 6 operation(s) for earning codes.
  name: Trimble Earning Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/earning_codes/cache
    intent: List cached earning codes
    question: What earning codes are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/earning_codes/cache/search/search
    intent: Search cached earning codes
    question: Can I search earning codes by name or code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/earning_codes/cache/{ryvitId_value}
    intent: Get an earning code by Ryvit ID
    question: How do I look up one earning code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/earning_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get an earning code by Ryvit ID (legacy path)
    question: Is there an older path to fetch an earning code by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/earning_codes/cache/keyid/{KeyID}
    intent: Get an earnings code from the Vista PR cache
    question: What does a Vista PR earning code look like when fetched from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/earning_codes/cache/natural/{PRCo,EarnCode}
    intent: Get an earning code by PRCo and EarnCode
    question: Can I look up an earning code by its PRCo and EarnCode?
  phrasing_ops: 6
  slug: trimble-earning-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: 'Retrieves TruckMate eligible carriers based on a provided order interliner identifier and list of carrier identifiers to verify. Carriers can be viewed in the Customer & Vendor profiles application > '
  name: Trimble Eligible Carriers API
  phrasing_intents:
  - id: GetEligibleCarriers
    intent: Check which carriers are eligible for an interliner order
    question: Is a particular carrier eligible to haul an interliner order?
  phrasing_ops: 1
  slug: trimble-eligible-carriers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Employee Daily Times API from Trimble — 8 operation(s) for employee daily times.
  name: Trimble Employee Daily Times API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_daily_times/cache
    intent: List cached employee daily times
    question: What daily times have been recorded for employees in my Vista Payroll system?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_daily_times/cache/search/search
    intent: Search employee daily times in Vista PR
    question: Can I read daily times entries for a Vista PR subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_daily_times/cache/{ryvitId_value}
    intent: Get a cached employee daily time by Ryvit ID
    question: Can I fetch one employee daily time record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_daily_times/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached daily time by Ryvit ID path
    question: Is there a Ryvit ID path for fetching one employee daily time?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_daily_times/cache/keyid/{KeyID}
    intent: Get a cached daily time by KeyID
    question: Can I fetch an employee daily time by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_daily_times/cache/natural/{PRCo,Employee,Date,Seq}
    intent: Get a cached daily time by natural key
    question: Can I fetch an employee daily time by PR company, employee, date and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_daily_times/actions/add
    intent: Add an employee daily time
    question: How do I record a day's hours for an employee in Vista Payroll?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_daily_times/actions/change
    intent: Update an employee daily time
    question: How do I change the hours on an existing daily time entry?
  phrasing_ops: 8
  slug: trimble-employee-daily-times-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Employee Deductions and Liabilities API from Trimble — 8 operation(s) for employee deductions and liabilities.
  name: Trimble Employee Deductions and Liabilities API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_dedn_liabs/cache
    intent: List employee deduction and liability records
    question: Which employee deductions and liabilities are set up for a payroll company?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_dedn_liabs/cache/search/search
    intent: Search employee deduction and liability records
    question: How do I find a deduction or liability by employee and deduction code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_dedn_liabs/cache/{ryvitId_value}
    intent: Get a deduction or liability record by Ryvit ID
    question: How do I look up a deduction record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_dedn_liabs/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached employee deduction record
    question: How do I read one employee deduction and liability record from the Vista PR cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_dedn_liabs/cache/keyid/{KeyID}
    intent: Get a cached deduction record by its KeyID
    question: How do I pull up a single employee deduction record when I only have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_dedn_liabs/cache/natural/{PRCo,Employee,DLCode}
    intent: Get a deduction or liability record by natural key
    question: Can I fetch a deduction record using the natural key PRCo, employee and deduction code?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_dedn_liabs/actions/add
    intent: Add an employee deduction or liability
    question: How do I add a new deduction or liability for an employee?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_dedn_liabs/actions/change
    intent: Change an existing deduction or liability
    question: How do I change an existing deduction or liability record?
  phrasing_ops: 8
  slug: trimble-employee-deductions-and-liabilities-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Employee Leave History API from Trimble — 6 operation(s) for employee leave history.
  name: Trimble Employee Leave History API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leave_history/cache
    intent: List leave history records from the cache
    question: How do I pull all leave history records for a subscriber from the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leave_history/cache/search/search
    intent: Search leave history records in the cache
    question: Can I search leave history records by employee or leave code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leave_history/cache/{ryvitId_value}
    intent: Get a leave history record by Ryvit ID
    question: How do I fetch one leave history record when I know its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leave_history/cache/__ryvitId/{ryvitId_value}
    intent: Get a leave history record by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a leave history record?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leave_history/cache/keyid/{KeyID}
    intent: Get a cached leave history record by KeyID
    question: How do I read a single cached employee leave history record when I have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leave_history/cache/natural/{PRCo,Mth,Trans,Employee,LeaveCode,ActDate,PostDate,BatchId}
    intent: Get a leave history record by natural key
    question: Can I fetch a leave history record using its natural key components?
  phrasing_ops: 6
  slug: trimble-employee-leave-history-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Employee Leaves API from Trimble — 7 operation(s) for employee leaves.
  name: Trimble Employee Leaves API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leaves/cache
    intent: List cached employee leave records
    question: Which employee leave records are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leaves/cache/search/search
    intent: Search cached employee leave records
    question: How do I search cached employee leave records by leave code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leaves/cache/{ryvitId_value}
    intent: Get a cached employee leave record by ID
    question: How do I read one cached leave record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leaves/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached leave record by its Ryvit ID
    question: Can I fetch a cached leave record using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leaves/cache/keyid/{KeyID}
    intent: Get an employee leave record from Vista PR
    question: Can I read one Vista PR employee leave record by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leaves/cache/natural/{PRCo,Employee,LeaveCode}
    intent: Get a cached leave record by natural key
    question: How do I read a cached leave record by employee and leave code?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employee_leaves/actions/change
    intent: Update an employee leave record
    question: How do I change an employee's leave record?
  phrasing_ops: 7
  slug: trimble-employee-leaves-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate employee payments. Employee payments can be viewed in the Payroll Time Sheets application.
  name: Trimble Employee Payments API
  phrasing_intents:
  - id: GetEmployeePayments
    intent: List employee payroll batches
    question: Which employee payments have been processed in TruckMate?
  - id: GetEmployeePayment
    intent: Get an employee payroll batch
    question: What does one employee payment batch contain?
  phrasing_ops: 2
  slug: trimble-employee-payments-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Employees API from Trimble — 12 operation(s) for employees.
  name: Trimble Employees API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees/cache
    intent: List cached Vista payroll employees
    question: How do I get all employees from the Vista payroll cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees/cache/search/search
    intent: Search cached Vista payroll employees
    question: Can I search the Vista payroll cache for employees matching a name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees/cache/{ryvitId_value}
    intent: Get one cached Vista payroll employee
    question: How do I fetch a single Vista payroll employee by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached Vista payroll employee by Ryvit ID
    question: Can I fetch a cached Vista payroll employee using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees/cache/keyid/{KeyID}
    intent: Look up an employee by cache key
    question: How do I read one employee record using its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees/cache/natural/{PRCo,Employee}
    intent: Look up an employee by PR company and ID
    question: Can I fetch an employee record using its natural key of PR company and employee number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees/actions/add
    intent: Add a Vista payroll employee
    question: How do I add a new employee to the Vista payroll system?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees/actions/add_adtnl_direct_dep
    intent: Add an additional direct deposit to a Vista payroll employee
    question: Can I add another direct deposit account to an existing Vista payroll employee?
  phrasing_ops: 12
  slug: trimble-employees-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Employees Lite API from Trimble — 5 operation(s) for employees lite.
  name: Trimble Employees Lite API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees_lite/cache
    intent: List cached employees lite records
    question: Which employees are in my Vista Payroll cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees_lite/cache/search/search
    intent: Search cached employees lite records
    question: How do I search employees lite in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees_lite/cache/{ryvitId_value}
    intent: Get an employees lite record by Ryvit ID
    question: How do I fetch one employee by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees_lite/cache/__ryvitId/{ryvitId_value}
    intent: Get an employees lite record by Ryvit ID path
    question: Is there a Ryvit ID path to fetch an employee record?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/employees_lite/cache/keyid/{KeyID}
    intent: Get one employees lite object from cache
    question: Can I read one cached employees lite record by its key ID?
  phrasing_ops: 5
  slug: trimble-employees-lite-api
- baseURL: https://model-api11.connect.trimble.com
  baseurl_source: declared
  description: Operations for querying Entities.
  name: Trimble Entities API
  phrasing_intents:
  - id: ListEntities
    intent: List entities in a model
    question: Which entities are in a model?
  - id: AggregateEntities
    intent: Aggregate entities in a model
    question: Can I get the count of entities in a model?
  - id: QueryEntities
    intent: Query model entities with a request body
    question: Can I query entities by product name, description or property sets in one request?
  - id: GetEntityById
    intent: Get one entity by id
    question: How do I look up a single entity's details by its id?
  - id: ListIdentifiers
    intent: List source identifiers for a model
    question: Can I get every entity's source identifier in a compact sorted list?
  phrasing_ops: 5
  slug: trimble-entities-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Equipment Depreciation API from Trimble — 8 operation(s) for equipment depreciation.
  name: Trimble Equipment Depreciation API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_depreciation/cache
    intent: List equipment depreciation records
    question: How do I pull all equipment depreciation records for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_depreciation/cache/search/search
    intent: Search equipment depreciation records
    question: How do I search equipment depreciation records by asset ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_depreciation/cache/{ryvitId_value}
    intent: Get an equipment depreciation record by Ryvit ID
    question: How do I look up one equipment depreciation record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_depreciation/cache/__ryvitId/{ryvitId_value}
    intent: Get equipment depreciation by Ryvit ID path
    question: Is there a Ryvit ID path to fetch equipment depreciation?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_depreciation/cache/keyid/{KeyID}
    intent: Get one equipment depreciation cache object
    question: How do I read a piece of equipment depreciation data from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_depreciation/cache/natural/{EMCo,Equipment,Asset}
    intent: Get equipment depreciation by natural key
    question: How do I fetch equipment depreciation by company, equipment and asset?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_depreciation/actions/add
    intent: Add an equipment depreciation record
    question: How do I add a new equipment depreciation record?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_depreciation/actions/change
    intent: Update an equipment depreciation record
    question: How do I change the depreciation method on an existing equipment depreciation record?
  phrasing_ops: 8
  slug: trimble-equipment-depreciation-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Equipment Parts API from Trimble — 6 operation(s) for equipment parts.
  name: Trimble Equipment Parts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_parts/cache
    intent: List cached equipment parts
    question: What equipment parts are in the Vista EM parts cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_parts/cache/search/search
    intent: Search cached equipment parts
    question: How do I search the cached equipment parts for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_parts/cache/{ryvitId_value}
    intent: Get an equipment part by Ryvit ID
    question: How do I fetch one equipment part by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_parts/cache/__ryvitId/{ryvitId_value}
    intent: Get an equipment part by Ryvit ID (alternate path)
    question: Is there another path to fetch an equipment part by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_parts/cache/keyid/{KeyID}
    intent: Look up an equipment part by its cached key
    question: How do I read one Vista EM equipment part from the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_parts/cache/natural/{EMCo,Equipment,PartNo}
    intent: Get a cached equipment part by company, equipment, part
    question: How do I pull a single equipment part from the cache using its company, equipment and part number?
  phrasing_ops: 6
  slug: trimble-equipment-parts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Equipment Warranties API from Trimble — 6 operation(s) for equipment warranties.
  name: Trimble Equipment Warranties API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_warranties/cache
    intent: List equipment warranties
    question: Which equipment warranties are on file for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_warranties/cache/search/search
    intent: Search equipment warranties
    question: How do I find equipment warranties matching a model or serial number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_warranties/cache/{ryvitId_value}
    intent: Get an equipment warranty by Ryvit ID
    question: How do I look up one equipment warranty by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_warranties/cache/__ryvitId/{ryvitId_value}
    intent: Get an equipment warranty by Ryvit ID (legacy path)
    question: Is there an older path that fetches a warranty by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_warranties/cache/keyid/{KeyID}
    intent: Get one equipment warranty from the cache
    question: Can I fetch a cached Vista EM equipment warranty by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment_warranties/cache/natural/{EMCo,Equipment,Sequence}
    intent: Get an equipment warranty by natural key
    question: How do I look up a warranty by equipment, sequence and EMCo?
  phrasing_ops: 6
  slug: trimble-equipment-warranties-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Escalation Indexes API from Trimble — 6 operation(s) for escalation indexes.
  name: Trimble Escalation Indexes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_indexes/cache
    intent: List cached escalation indexes
    question: What escalation indexes are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_indexes/cache/search/search
    intent: Search cached escalation indexes
    question: How do I search cached escalation indexes for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_indexes/cache/{ryvitId_value}
    intent: Get one cached escalation index by Ryvit ID
    question: How do I fetch a single cached escalation index by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_indexes/cache/__ryvitId/{ryvitId_value}
    intent: Get one cached escalation index by Ryvit ID (legacy path)
    question: Is there an older path to fetch a cached escalation index by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_indexes/cache/keyid/{KeyID}
    intent: Get one escalation index by KeyID
    question: How do I get a cached escalation index value by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_indexes/cache/natural/{Country,State,PriceIndex}
    intent: Get one escalation index by country, state and index
    question: How do I look up an escalation index for a state and price index?
  phrasing_ops: 6
  slug: trimble-escalation-indexes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Escalation Materials API from Trimble — 6 operation(s) for escalation materials.
  name: Trimble Escalation Materials API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_materials/cache
    intent: List cached escalation materials
    question: What escalation materials are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_materials/cache/search/search
    intent: Search cached escalation materials
    question: How do I search escalation materials by price index or material group?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_materials/cache/{ryvitId_value}
    intent: Get an escalation material by Ryvit ID
    question: How do I fetch one escalation material by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_materials/cache/__ryvitId/{ryvitId_value}
    intent: Get an escalation material by Ryvit ID (alternate path)
    question: Is there another path to fetch an escalation material by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_materials/cache/keyid/{KeyID}
    intent: Get one cached escalation materials record
    question: How do I read one cached escalation materials record by its cache key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/escalation_materials/cache/natural/{Country,State,PriceIndex,MatlGroup,FinishedMatl,ComponentMatl}
    intent: Get an escalation material by natural key
    question: How do I fetch an escalation material by country, state, price index and material group?
  phrasing_ops: 6
  slug: trimble-escalation-materials-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: External trace configuration settings
  name: Trimble External Trace API
  phrasing_intents:
  - id: GetExternalTrace
    intent: Get external trace configuration
    question: What external trace settings are configured for my account?
  phrasing_ops: 1
  slug: trimble-external-trace-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Field Tickets API from Trimble — 6 operation(s) for field tickets.
  name: Trimble Field Tickets API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/field_tickets/cache
    intent: List cached field tickets
    question: How do I pull all cached field tickets for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/field_tickets/cache/search/search
    intent: Search cached field tickets
    question: How do I search cached field tickets by contract or ticket number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/field_tickets/cache/{ryvitId_value}
    intent: Get a cached field ticket by Ryvit ID
    question: How do I fetch one cached field ticket by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/field_tickets/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached field ticket by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a cached field ticket?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/field_tickets/cache/keyid/{KeyID}
    intent: Get a cached field ticket by key ID
    question: Can I read one Vista Field Tickets record from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/field_tickets/cache/natural/{JCCo,FieldTicket,Contract}
    intent: Get a cached field ticket by its natural key
    question: Can I look up one cached field ticket using its company, ticket number and contract?
  phrasing_ops: 6
  slug: trimble-field-tickets-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to Files. TC supports max length of 255 characters for file names. Names are validated according to OS supported rules, so ones that contain non-printable ascii or with special meaning wi
  name: Trimble Files API
  phrasing_intents:
  - id: GetFileVersionsV21
    intent: List versions of a file
    question: How do I see every version of a file in a project?
  - id: UploadFile
    intent: Copy an existing file
    question: How do I copy a version of a file into a folder?
  - id: CreateNewExportRequest
    intent: Export files from a project
    question: How do I export files from a project?
  - id: GetExportDetails
    intent: Get a file export request
    question: What's the status of a file export request?
  - id: ListSupported2D,3D&Spatialfileformats
    intent: List supported file formats
    question: Which 2D, 3D and spatial file formats can I upload?
  - id: commitFileUpload
    intent: Complete a file upload
    question: How do I finish uploading a file after streaming it?
  - id: initiateFileUpload
    intent: Start a file upload
    question: How do I start uploading a file to a folder?
  - id: getActiveFileFolderSnapshot
    intent: Get a project's file and folder structure
    question: What files and folders exist in a project right now?
  phrasing_ops: 27
  slug: trimble-files-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Files in Topics
  name: Trimble Files (BCF 2.1) API
  phrasing_intents:
  - id: ListAllFilesByTopicId
    intent: List files referenced in a topic
    question: Which IFC files are referenced in a BCF topic?
  - id: UpdateFilesInTopicsByTopicId
    intent: Replace files referenced in a topic
    question: How do I replace the files referenced in a BCF topic?
  phrasing_ops: 2
  slug: trimble-files-bcf-2-1-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Files in Topics
  name: Trimble Files (BCF 3.0) API
  phrasing_intents:
  - id: getBcf30ProjectsByProjectIdFilesInformation
    intent: List files available to reference in topics
    question: Which models can I attach to a new topic in a project?
  - id: getBcf30ProjectsByProjectIdTopicsByTopicIdFiles
    intent: List files attached to a topic
    question: Which files are already attached to a topic?
  - id: putBcf30ProjectsByProjectIdTopicsByTopicIdFiles
    intent: Update files on a topic header
    question: How do I change the files attached to a topic?
  phrasing_ops: 3
  slug: trimble-files-bcf-3-0-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Firm Contacts API from Trimble — 7 operation(s) for firm contacts.
  name: Trimble Firm Contacts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/firm_contacts/cache
    intent: List cached firm contacts
    question: How do I pull all firm contacts from the Vista PM cache for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/firm_contacts/cache/search/search
    intent: Search cached firm contacts
    question: How do I find cached Vista PM firm contacts modified after a date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/firm_contacts/cache/{ryvitId_value}
    intent: Get a cached firm contact by Ryvit ID
    question: How do I fetch one cached firm contact by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/firm_contacts/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached firm contact by Ryvit ID (alternate path)
    question: Is there another path to fetch a cached firm contact by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/firm_contacts/cache/keyid/{KeyID}
    intent: Get a cached firm contact by KeyID
    question: How do I fetch a single cached Vista PM firm contact when I only have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/firm_contacts/cache/natural/{VendorGroup,FirmNumber,ContactCode}
    intent: Get a cached firm contact by natural key
    question: How do I fetch a cached firm contact by Vendor Group, Firm Number and Contact Code?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/firm_contacts/actions/add
    intent: Add a firm contact record
    question: How do I add a new firm contact record to Vista PM Firm Contacts?
  phrasing_ops: 7
  slug: trimble-firm-contacts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Firms API from Trimble — 7 operation(s) for firms.
  name: Trimble Firms API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/firms/cache
    intent: List cached firms
    question: Which firms are in the Vista PM cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/firms/cache/search/search
    intent: Search cached firms
    question: How do I search the cached firms for a vendor group and firm number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/firms/cache/{ryvitId_value}
    intent: Get a cached firm by Ryvit ID
    question: How do I fetch one cached firm by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/firms/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached firm by Ryvit ID (alternate path)
    question: Is there another path to fetch a cached firm by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/firms/cache/keyid/{KeyID}
    intent: Get a cached firm by its KeyID
    question: How do I pull a single Vista PM firm from the cache when all I have is its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/firms/cache/natural/{VendorGroup,FirmNumber}
    intent: Get a cached firm by vendor group and firm number
    question: How do I look up a cached Vista PM firm using its vendor group and firm number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/firms/actions/add
    intent: Add a firm to Vista PM
    question: How do I add a new firm to the Vista PM Firm Master?
  phrasing_ops: 7
  slug: trimble-firms-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Fiscal Years API from Trimble — 6 operation(s) for fiscal years.
  name: Trimble Fiscal Years API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/fiscal_years/cache
    intent: List fiscal years from the cache
    question: What fiscal years exist for a customer's general ledger?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/fiscal_years/cache/search/search
    intent: Search cached fiscal years
    question: How do I find fiscal years changed after a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/fiscal_years/cache/{ryvitId_value}
    intent: Get a cached fiscal year by ID
    question: How do I read one cached fiscal year by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/fiscal_years/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached fiscal year by its record ID
    question: Is there a path to fetch a cached fiscal year using its record ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/fiscal_years/cache/keyid/{KeyID}
    intent: Get a cached fiscal year by its KeyID
    question: How can I pull a single cached Vista GL fiscal year using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/fiscal_years/cache/natural/{GLCo,FYEMO}
    intent: Get a cached fiscal year by natural key
    question: Can I fetch a fiscal year from the cache using its natural key of GL Co and FYEMO?
  phrasing_ops: 6
  slug: trimble-fiscal-years-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Fixed Rate Template API from Trimble — 6 operation(s) for fixed rate template.
  name: Trimble Fixed Rate Template API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/fixed_rate_templates/cache
    intent: List fixed rate templates
    question: Which fixed rate templates are set up for a customer?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/fixed_rate_templates/cache/search/search
    intent: Search cached fixed rate templates for a subscriber
    question: Can I find fixed rate templates cached for my subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/fixed_rate_templates/cache/{ryvitId_value}
    intent: Get a fixed rate template by Ryvit ID
    question: How do I fetch one fixed rate template by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/fixed_rate_templates/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached fixed rate template by Ryvit ID
    question: How do I look up a cached fixed rate template using its __ryvitId value?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/fixed_rate_templates/cache/keyid/{KeyID}
    intent: Get a cached fixed rate template by KeyID
    question: How do I fetch a cached fixed rate template using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/fixed_rate_templates/cache/natural/{JCCo,RateTemplate}
    intent: Get a fixed rate template by customer and rate template
    question: How do I fetch a fixed rate template for a customer and rate template?
  phrasing_ops: 6
  slug: trimble-fixed-rate-template-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: 'APIs related to Folder object. TC supports max length of 255 characters for folder names. Names are validated according to OS supported rules, so ones that contain non-printable ascii or with special '
  name: Trimble Folders API
  phrasing_intents:
  - id: ListItemsinaFolderByPath
    intent: List items in a folder by path
    question: How do I list everything in a folder when I know its path in a project?
  - id: ListItemsinaFolder
    intent: List items in a folder by folder ID
    question: What files and folders sit inside a folder I have the ID of?
  - id: GetFolderVersionsV21
    intent: List a folder's revisions
    question: How do I see the revision history of a folder in a project?
  - id: CreateaNewFolder
    intent: Create a folder
    question: How do I create a new folder inside a parent folder?
  - id: ListItemsinaFolderbypath
    intent: List folders and files in a project
    question: How do I see all folders and files inside a folder in a project?
  - id: getFolderPermissions
    intent: Get a folder's access control list
    question: Who has access to a folder and what permissions do they have?
  - id: patchFolderPermissions
    intent: Update a folder's access control list
    question: How do I change who can read or edit a folder?
  - id: getFolderDeletionJobStatus
    intent: Check a folder deletion job
    question: Has the asynchronous deletion of a folder finished?
  phrasing_ops: 16
  slug: trimble-folders-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Foundation
  name: Trimble Foundation API
  phrasing_intents:
  - id: getFoundationVersions
    intent: List supported API versions
    question: Which versions of the Trimble Foundation APIs are supported on this server?
  - id: getFoundation10Auth
    intent: Get OAuth discovery for Foundation 1.0
    question: Where can I find the OAuth discovery document for Foundation 1.0?
  - id: getFoundation10CurrentUser
    intent: Get the current user
    question: Who am I authenticated as on the foundation 1.0 endpoint?
  phrasing_ops: 3
  slug: trimble-foundation-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Frequency Codes API from Trimble — 6 operation(s) for frequency codes.
  name: Trimble Frequency Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/frequency_codes/cache
    intent: List cached frequency codes
    question: What frequency codes are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/frequency_codes/cache/search/search
    intent: Search cached frequency codes
    question: How do I search frequency codes by name or description?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/frequency_codes/cache/{ryvitId_value}
    intent: Get a cached frequency code by Ryvit ID
    question: How do I look up a frequency code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/frequency_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached frequency code by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a frequency code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/frequency_codes/cache/keyid/{KeyID}
    intent: Get a frequency code by cache key
    question: How do I read a frequency code using its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/frequency_codes/cache/natural/{Frequency}
    intent: Get a frequency code by natural frequency
    question: How do I look up a frequency code by its natural frequency value?
  phrasing_ops: 6
  slug: trimble-frequency-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Fuel Batch Entries API from Trimble — 8 operation(s) for fuel batch entries.
  name: Trimble Fuel Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batch_entries/cache
    intent: List cached fuel batch entries
    question: What fuel batch entries have been loaded into the Vista EM cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batch_entries/cache/search/search
    intent: Search cached fuel batch entries
    question: Can I search cached fuel batch entries by modified date or filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batch_entries/cache/{ryvitId_value}
    intent: Get a cached fuel batch entry
    question: Can I fetch one cached fuel batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached fuel batch entry by natural key
    question: Can I fetch a cached fuel batch entry using its natural key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a cached fuel batch entry by natural key
    question: Can I fetch a cached fuel batch entry by company, month, batch ID and sequence?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batch_entries/cache/keyid/{KeyID}
    intent: Get a batch fuel entries cache entry
    question: How do I pull one cached fuel batch entry from Vista EM by key ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batch_entries/actions/add
    intent: Add a fuel batch entry
    question: How do I add a fuel batch entry for a vehicle?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batch_entries/actions/change
    intent: Change a fuel batch entry
    question: Can I change the cost code or tax code on an existing fuel batch entry?
  phrasing_ops: 8
  slug: trimble-fuel-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Fuel Batches API from Trimble — 7 operation(s) for fuel batches.
  name: Trimble Fuel Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batches/cache
    intent: List cached fuel batches
    question: Which fuel batches have been cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batches/cache/search/search
    intent: Search cached fuel batches
    question: How do I search cached fuel batches by key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batches/cache/{ryvitId_value}
    intent: Get a cached fuel batch by Ryvit ID
    question: How do I fetch one cached fuel batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached fuel batch by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a cached fuel batch?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batches/cache/keyid/{KeyID}
    intent: Get one fuel batch by cache key
    question: Can I look up a Vista fuel batch by its cache key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a cached fuel batch by company, month and batch
    question: How do I fetch a cached fuel batch by company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/fuel_batches/actions/upsert
    intent: Upsert a fuel batch
    question: How do I create or update a fuel batch for a company and month?
  phrasing_ops: 7
  slug: trimble-fuel-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate fuel tax information. Fuel taxes can be viewed in the Fuel Tax Trip application > Fuel tab.
  name: Trimble Fuel Taxes API
  phrasing_intents:
  - id: GetFuelTaxes
    intent: List fuel tax records
    question: Which fuel tax records have been filed for a tax period?
  - id: GetFuelTax
    intent: Get one fuel tax record
    question: What is the status of a specific fuel tax record?
  - id: FuelTaxesGetFuelTaxTripFuelPurchases
    intent: List a fuel tax's trip fuel purchases
    question: Which fuel purchases were made on a trip for a fuel tax?
  - id: FuelTaxesPostFuelTaxTripFuelPurchase
    intent: Add a fuel purchase to a fuel tax
    question: How do I add a fuel purchase to a fuel tax record?
  - id: FuelTaxesGetFuelTaxTripFuelPurchase
    intent: Get one trip fuel purchase
    question: What date and volume were recorded for a single trip fuel purchase?
  - id: FuelTaxesPutFuelTaxTripFuelPurchase
    intent: Update a trip fuel purchase
    question: Can I correct the volume or cost of a trip fuel purchase?
  - id: FuelTaxesDeleteFuelTaxTripFuelPurchase
    intent: Delete a trip fuel purchase
    question: Can I remove a fuel purchase from a fuel tax?
  - id: FuelTaxesGetFuelTaxTripSegments
    intent: List a fuel tax's trip segments
    question: Which trip segments were driven for a fuel tax?
  phrasing_ops: 11
  slug: trimble-fuel-taxes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate general ledger account segments. General ledger account segments can be viewed in the GL Chart of Accounts application > Segments tab.
  name: Trimble GL Account Segments API
  phrasing_intents:
  - id: GetGLAccountSegments
    intent: List general ledger account segments
    question: What segments are defined in my general ledger chart of accounts?
  phrasing_ops: 1
  slug: trimble-gl-account-segments-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate general ledger account types. General ledger account types can be viewed in the GL Chart of Accounts application > Type box.
  name: Trimble GL Account Types API
  phrasing_intents:
  - id: GetGLAccountTypes
    intent: List general ledger account types
    question: What general ledger account types exist in TruckMate?
  phrasing_ops: 1
  slug: trimble-gl-account-types-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates and updates TruckMate general ledger accounts. General ledger accounts can be viewed in the GL Chart of Accounts application.
  name: Trimble GL Accounts API
  phrasing_intents:
  - id: GetGlAccounts
    intent: List general ledger accounts
    question: What general ledger accounts exist in my TruckMate finance system?
  - id: PostGlAccounts
    intent: Create a general ledger account
    question: How do I add a new general ledger account to the TruckMate chart of accounts?
  - id: GetGlAccount
    intent: Get a general ledger account
    question: What are the details of one specific general ledger account?
  - id: PutGlAccount
    intent: Update an existing general ledger account
    question: How do I change the note or currency on a GL account?
  phrasing_ops: 4
  slug: trimble-gl-accounts-api
- baseURL: https://model-api11.connect.trimble.com
  baseurl_source: declared
  description: Operations for querying Hierarchies.
  name: Trimble Hierarchies API
  phrasing_intents:
  - id: ListHierarchies
    intent: List all hierarchy relations in a model
    question: What parent-child relationships exist in a model?
  - id: GetHierarchyByType
    intent: List hierarchy relations of one type
    question: What relations belong to a specific hierarchy type?
  phrasing_ops: 2
  slug: trimble-hierarchies-api
- baseURL: https://model-api11.connect.trimble.com
  baseurl_source: declared
  description: Operations for querying History.
  name: Trimble History API
  phrasing_intents:
  - id: ListHistory
    intent: List a model's history events
    question: Who changed a model and when?
  phrasing_ops: 1
  slug: trimble-history-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Hold Codes API from Trimble — 6 operation(s) for hold codes.
  name: Trimble Hold Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/hold_codes/cache
    intent: List cached hold codes
    question: What hold codes are set on a subscriber's account?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/hold_codes/cache/search/search
    intent: Search cached hold codes
    question: How do I find hold codes matching certain criteria?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/hold_codes/cache/{ryvitId_value}
    intent: Get a cached hold code by Ryvit ID
    question: How do I fetch one hold code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/hold_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached hold code by Ryvit ID path
    question: Is there a path that fetches a hold code using its Ryvit ID in the path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/hold_codes/cache/keyid/{KeyID}
    intent: Fetch a cached hold code by its KeyID
    question: Can I retrieve a single cached hold code using just its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/hold_codes/cache/natural/{HoldCode}
    intent: Fetch a cached hold code by its HoldCode value
    question: Can I retrieve a cached hold code by the HoldCode value itself rather than an internal key?
  phrasing_ops: 6
  slug: trimble-hold-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The HR Resource Salary History API from Trimble — 8 operation(s) for hr resource salary history.
  name: Trimble HR Resource Salary History API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_slry_histry/cache
    intent: List salary history records
    question: What salary history records exist for an employee?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_slry_histry/cache/search/search
    intent: Search HR salary history records
    question: How do I find past salary changes for a resource?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_slry_histry/cache/{ryvitId_value}
    intent: Get a salary history record by ID
    question: How do I fetch one salary history record by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_slry_histry/cache/__ryvitId/{ryvitId_value}
    intent: Get one cached salary history record by Ryvit ID
    question: Can I retrieve a cached salary history record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_slry_histry/cache/keyid/{KeyID}
    intent: Get salary history by KeyID
    question: How do I look up salary history by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_slry_histry/cache/natural/{HRCo,HRRef,EffectiveDate}
    intent: Get a salary history record by natural keys
    question: How do I read a salary history record using its HR company, reference and effective date?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_slry_histry/actions/add
    intent: Add a salary history record
    question: How do I add a new salary history record for a resource?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_slry_histry/actions/change
    intent: Update an existing salary history record
    question: How do I update an existing salary history record?
  phrasing_ops: 8
  slug: trimble-hr-resource-salary-history-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Imaging Documents API allows for public viewing of specific imaging documents through a URL linked with a time sensitive token. Synergize by Microdea is currently the only Imaging Document Managem
  name: Trimble Imaging Documents API
  phrasing_intents:
  - id: GetServerImagingDocuments
    intent: Search imaging documents by type and value
    question: How do I find imaging documents of a given type by a search value?
  - id: GetImagingDocument
    intent: Retrieve one imaging document
    question: How do I fetch a single imaging document by its ID?
  phrasing_ops: 2
  slug: trimble-imaging-documents-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Import Estimate Headers API from Trimble — 7 operation(s) for import estimate headers.
  name: Trimble Import Estimate Headers API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_header/cache
    intent: List cached import estimate headers
    question: Which import estimate headers have been cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_header/cache/search/search
    intent: Search cached import estimate headers
    question: Can I search cached import estimate headers by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_header/cache/{ryvitId_value}
    intent: Get a cached import estimate header by Ryvit ID
    question: How do I fetch one cached import estimate header by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_header/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached import estimate header by Ryvit ID
    question: What's the way to pull a single Vista PM import estimate header when all I have is its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_header/cache/keyid/{KeyID}
    intent: Get a cached import estimate header by KeyID
    question: Can I fetch an import estimate header from the cache if I only know its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_header/cache/natural/{PMCo,ImportId}
    intent: Get a cached import estimate header by company and import
    question: Can I fetch an import estimate header using its PM company and import ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_header/actions/import
    intent: Import an estimate into PM
    question: How do I import an estimate into PM using a template?
  phrasing_ops: 7
  slug: trimble-import-estimate-headers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Import Estimate Materials API from Trimble — 6 operation(s) for import estimate materials.
  name: Trimble Import Estimate Materials API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials/cache
    intent: List cached estimate materials
    question: What estimate materials have been imported into Vista PM for a project?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials/cache/search/search
    intent: Search cached estimate materials
    question: Can I search imported estimate materials by material name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials/cache/{ryvitId_value}
    intent: Get an estimate material by Ryvit ID
    question: How do I look up one imported estimate material by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials/cache/__ryvitId/{ryvitId_value}
    intent: Get an estimate material by Ryvit ID (legacy path)
    question: Is there an older path that still resolves an estimate material by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials/cache/keyid/{KeyID}
    intent: Get an estimate materials import from the cache
    question: How do I read one imported material estimate into Vista PM from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials/cache/natural/{PMCo,ImportId,Sequence}
    intent: Get a cached material import by PMCo, ImportId and Sequence
    question: How do I find a material estimate in the cache using its PMCo, ImportId and sequence?
  phrasing_ops: 6
  slug: trimble-import-estimate-materials-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Import Estimate Materials V2 API from Trimble — 8 operation(s) for import estimate materials v2.
  name: Trimble Import Estimate Materials V2 API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials_v2/cache
    intent: List cached estimate materials
    question: What materials were imported into estimate materials in Vista PM?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials_v2/cache/search/search
    intent: Search cached estimate materials
    question: How do I filter cached estimate materials by material group?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials_v2/cache/{ryvitId_value}
    intent: Get an estimate material by Ryvit ID
    question: How do I fetch one estimate material by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials_v2/cache/__ryvitId/{ryvitId_value}
    intent: Get an estimate material by Ryvit ID (legacy path)
    question: Is there an older path that fetches an estimate material by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials_v2/cache/keyid/{KeyID}
    intent: Get a staged materials import row from cache
    question: Can I read one staged materials import row by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials_v2/cache/natural/{PMCo,ImportId,Sequence}
    intent: Find a staged materials row by natural key
    question: How do I find a staged materials import row by project, import and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials_v2/actions/add
    intent: Add one staged materials row to an import
    question: How do I add a single staged materials row to a staged estimate import?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/imp_est_materials_v2/actions/add_many
    intent: Bulk add staged material rows to an import
    question: Can I add many staged materials rows to an import in one request?
  phrasing_ops: 8
  slug: trimble-import-estimate-materials-v2-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Inquiries API from Trimble — 7 operation(s) for inquiries.
  name: Trimble Inquiries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiries/cache
    intent: List cached VA inquiries
    question: What inquiries are stored in the Vista VA cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiries/cache/search/search
    intent: Search cached VA inquiries
    question: How do I search the cached VA inquiries for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiries/cache/{ryvitId_value}
    intent: Get a cached VA inquiry by Ryvit ID
    question: How do I fetch one cached inquiry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiries/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached VA inquiry by its __ryvitId
    question: Can I fetch a cached inquiry using its __ryvitId path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiries/cache/keyid/{KeyID}
    intent: Get an inquiries key by KeyID
    question: Can I fetch an Inquiries object from the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiries/cache/natural/{QueryName}
    intent: Get a cached inquiry by its query name
    question: Can I look up a cached Vista VA inquiry by its query name?
  - id: POST/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiries/actions/run_inquiry
    intent: Run a VA inquiry
    question: How do I execute a VA inquiry for a subscriber?
  phrasing_ops: 7
  slug: trimble-inquiries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Inquiry Data API from Trimble — 7 operation(s) for inquiry data.
  name: Trimble Inquiry Data API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_data/cache
    intent: List cached inquiry data
    question: What inquiry data has been cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_data/cache/search/search
    intent: Search inquiry runs in a subscriber's cache
    question: Can I pull cached inquiry run data that changed after a given date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_data/cache/{ryvitId_value}
    intent: Get one cached inquiry data object
    question: How do I fetch a single cached inquiry data object by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_data/cache/__ryvitId/{ryvitId_value}
    intent: Get cached inquiry data by natural key
    question: Can I fetch cached inquiry data using its natural key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_data/cache/natural/{__inquiry_run_key,__key}
    intent: Get cached inquiry data by natural key
    question: How do I fetch cached inquiry data by its natural key?
  - id: POST/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_data/actions/clear_inquiry
    intent: Clear cached inquiry data
    question: How do I clear all cached inquiry data for an inquiry run?
  - id: POST/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_data/actions/refresh
    intent: Refresh cached inquiry data
    question: How do I refresh cached inquiry data for an inquiry run?
  phrasing_ops: 7
  slug: trimble-inquiry-data-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Inquiry Runs API from Trimble — 5 operation(s) for inquiry runs.
  name: Trimble Inquiry Runs API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_runs/cache
    intent: List cached inquiry runs
    question: What inquiry runs has my subscriber run recently?
  - id: POST/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_runs/cache/search/search
    intent: Search cached inquiry runs
    question: How do I find inquiry runs that match a date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_runs/cache/{ryvitId_value}
    intent: Get an inquiry run by ID
    question: How do I look up one inquiry run by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_runs/cache/__ryvitId/{ryvitId_value}
    intent: Get an inquiry run by __ryvitId
    question: Can I fetch an inquiry run using its __ryvitId?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/inquiry_runs/cache/__key/{__key}
    intent: Get an inquiry run by __key
    question: How do I retrieve an inquiry run using its __key?
  phrasing_ops: 5
  slug: trimble-inquiry-runs-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Inspection Logs API from Trimble — 6 operation(s) for inspection logs.
  name: Trimble Inspection Logs API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/inspection_logs/cache
    intent: List inspection logs for a subscriber
    question: How do I pull all inspection logs for a Viewpoint Vista PM subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/inspection_logs/cache/search/search
    intent: Search inspection logs
    question: Can I search inspection logs by inspection type or code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/inspection_logs/cache/{ryvitId_value}
    intent: Get an inspection log by Ryvit ID
    question: How do I fetch one inspection log using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/inspection_logs/cache/__ryvitId/{ryvitId_value}
    intent: Get an inspection log by Ryvit ID (legacy path)
    question: Is there an older path that still resolves inspection logs by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/inspection_logs/cache/keyid/{KeyID}
    intent: Get an inspection log from the cache
    question: What is stored in a cached inspection log by KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/inspection_logs/cache/natural/{PMCo,Project,InspectionType,InspectionCode}
    intent: Get an inspection log by natural key
    question: How do I fetch an inspection log by project, inspection type and code?
  phrasing_ops: 6
  slug: trimble-inspection-logs-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Insurance Templates API from Trimble — 6 operation(s) for insurance templates.
  name: Trimble Insurance Templates API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/insurance_templates/cache
    intent: List cached insurance templates
    question: Which insurance templates are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/insurance_templates/cache/search/search
    intent: Search cached insurance templates
    question: How do I search cached insurance templates by key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/insurance_templates/cache/{ryvitId_value}
    intent: Get an insurance template by Ryvit ID
    question: How do I fetch one insurance template by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/insurance_templates/cache/__ryvitId/{ryvitId_value}
    intent: Get an insurance template by Ryvit ID (legacy path)
    question: Is there an older path that fetches an insurance template by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/insurance_templates/cache/keyid/{KeyID}
    intent: Get one Vista insurance template from the cache
    question: Can I read a single Vista insurance template by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/insurance_templates/cache/natural/{JCCo,InsTemplate}
    intent: Get an insurance template by natural key
    question: How do I fetch an insurance template by its company and template name?
  phrasing_ops: 6
  slug: trimble-insurance-templates-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Accounting endpoints allow access to retrieve, create, and update accounting data. This includes getting AP, AR, and GL documents for export as well as marking records as exported.
  name: Trimble Integration/Accounting API
  phrasing_intents:
  - id: AP_Get
    intent: List unprocessed AP invoices
    question: Which vendor invoices are waiting to be exported to my accounting system?
  - id: getIntegrationAccountingAPByKey
    intent: Get one AP invoice by key and receipt
    question: How do I fetch the full lines of a vendor invoice I already found in the AP list?
  - id: AR_Get
    intent: List unprocessed AR invoices
    question: Which customer invoices are still unexported to my accounting system?
  - id: getIntegrationAccountingARByKey
    intent: Get one AR invoice by key
    question: How do I get the full customer invoice lines for an AR document?
  - id: GL_Get
    intent: List unprocessed GL expense transactions
    question: Which expense transactions like fuel and repair are waiting to be exported?
  - id: getIntegrationAccountingGLByKey
    intent: Get one GL expense transaction by key
    question: How do I get the full expense lines for a GL transaction?
  - id: Accounting_Post
    intent: Mark an accounting document as exported
    question: How do I tell the system a vendor invoice was exported to my accounting system?
  - id: postIntegrationAccountingCurrencyRates
    intent: Create a currency conversion rate
    question: How do I add a foreign currency exchange rate for my accounting system?
  phrasing_ops: 11
  slug: trimble-integration-accounting-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Integration/DRCRMemo API from Trimble — 2 operation(s) for integration/drcrmemo.
  name: Trimble Integration/DRCR Memo API
  phrasing_intents:
  - id: DRCRMemo_CreditMemoUpdate
    intent: Create or update a credit memo
    question: How do I create a credit memo in TMW AMS from a DR number?
  - id: DRCRMemo_DRAcknowledgement
    intent: Acknowledge a DR as submitted or rejected
    question: How do I acknowledge a DR as submitted or rejected?
  phrasing_ops: 2
  slug: trimble-integration-drcrmemo-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: These endpoints provide the ability to interact with orders.
  name: Trimble Integration/Fleet Service Center API
  phrasing_intents:
  - id: Order_Post
    intent: Create or update a repair order
    question: How do I create a repair order for a vehicle?
  - id: Campaign_Get
    intent: Get fleet campaign orders
    question: What fleet campaign orders are open at a shop?
  - id: PO_GetPOSections
    intent: Get sections of a purchase order
    question: What sections make up a purchase order?
  - id: PO_PostPOInvoice
    intent: Add or update a purchase order invoice
    question: How do I record an invoice against a purchase order?
  - id: PO_PostClosePO
    intent: Close a purchase order
    question: How do I close a purchase order when it's paid?
  - id: PO_GetPurchaseOrder
    intent: Get purchase order details
    question: What are the details of a vendor purchase order?
  - id: PO_PostPurchaseOrder
    intent: Create or update a purchase order
    question: How do I create a new vendor purchase order?
  - id: PO_DeletePurchaseOrder
    intent: Cancel or delete a purchase order
    question: How do I cancel a vendor purchase order?
  phrasing_ops: 12
  slug: trimble-integration-fleet-servicecenter-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Integration/LTC API from Trimble — 2 operation(s) for integration/ltc.
  name: Trimble Integration/LTC API
  phrasing_intents:
  - id: LTCVendor_Post
    intent: Create or update an LTC vendor
    question: How do I add a new vendor to the LTC vendor list?
  - id: LtcCustomer_Get
    intent: Look up an LTC customer
    question: How do I find an LTC customer by name?
  - id: LtcCustomer_Post
    intent: Create or update LTC customers
    question: How do I add a new customer to the LTC customer master?
  phrasing_ops: 3
  slug: trimble-integration-ltc-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: 'These endpoints expose common integration points. These include functionality for reading and creating: driver vehicle inspection reports, fault codes, position updates, and meter readings. Additional'
  name: Trimble Integration/Mobile API
  phrasing_intents:
  - id: Messages_Get
    intent: List integration messages
    question: What messages have been sent to a mobile integration?
  - id: Messages_Post
    intent: Send or update an integration message
    question: How do I send a message to a mobile integration?
  - id: getIntegrationMobileIntegrationErrorMessage
    intent: List integration error messages
    question: Which messages failed to integrate?
  - id: postIntegrationMobileIntegrationErrorMessage
    intent: Record an integration error
    question: How do I log an error that occurred during an integration?
  - id: Meter_Get
    intent: Get a unit's meter reading
    question: What was the last meter reading for a unit?
  - id: Meter_Post
    intent: Set a unit's meter reading
    question: How do I record a new meter reading for a unit?
  - id: getIntegrationMobileLifeToDateUtilization
    intent: Get a unit's life-to-date meter hours
    question: How many total hours has a unit run?
  - id: Faults_Get
    intent: List vehicle faults
    question: What faults are recorded on a vehicle?
  phrasing_ops: 13
  slug: trimble-integration-mobile-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: OAuth endpoints allow for secure authentication into the Integration Toolkit REST API.
  name: Trimble Integration/O Auth API
  phrasing_intents:
  - id: OAuth_GenerateToken
    intent: Get an access token with username and password
    question: How do I get an access token for the integration API using my username and password?
  - id: OAuth_RefreshToken
    intent: Refresh an access token with a refresh token
    question: How do I get a new access token when my refresh token expires?
  - id: OAuth_RevokeToken
    intent: Revoke a refresh token
    question: How do I invalidate a refresh token so it can't be used again?
  phrasing_ops: 3
  slug: trimble-integration-oauth-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Integration/Parts/FCA API from Trimble — 2 operation(s) for integration/parts/fca.
  name: Trimble Integration/Parts/FCA API
  phrasing_intents:
  - id: ReservationRequest_Post
    intent: Reserve parts through FCA
    question: How do I reserve parts from a field service contractor's FCA system?
  - id: BalanceOnHand_Get
    intent: Get FCA balance on hand
    question: How many parts are on hand at a field service contractor's plant?
  phrasing_ops: 2
  slug: trimble-integration-parts-fca-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: 'These endpoints allow for working with master and Setup data, including: Shops, Customers, Employees, Units, and Vendors (as well as related functionality).'
  name: Trimble Integration/System API
  phrasing_intents:
  - id: Unit_Get
    intent: Look up a unit's details
    question: How do I find the make, model and status of a unit by its number?
  - id: Unit_Post
    intent: Create or update a unit
    question: How do I add a new truck to TMW AMS with its make, model and status?
  - id: getIntegrationSystemUnitLicenses
    intent: Check a unit's license details
    question: How many licenses are left for a unit I'm adding?
  - id: Unit_GetUnitSpecifications
    intent: Get a unit's specifications
    question: What are the specifications of a particular unit?
  - id: Unit_GetWorkPending
    intent: List pending work for a unit
    question: What work orders are still pending on a unit?
  - id: Unit_GetPMHistory
    intent: List a unit's preventive maintenance history
    question: What preventive maintenance has been done on a unit over time?
  - id: Unit_GetPMDue
    intent: List preventive maintenance due on a unit
    question: Which preventive maintenance items are due on a unit?
  - id: Unit_GetUnitRepairStatus
    intent: Check a unit's repair status
    question: Is a unit currently in shop or still pending repair?
  phrasing_ops: 19
  slug: trimble-integration-system-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: These are used for an external tax integration with the Vertex web service.
  name: Trimble Integration/Tax/Vertex API
  phrasing_intents:
  - id: CalculateVertexTax_Post
    intent: Calculate Vertex tax for a transaction
    question: How do I calculate sales tax for a transaction through Vertex?
  phrasing_ops: 1
  slug: trimble-integration-tax-vertex-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Intercompany Accounts API from Trimble — 6 operation(s) for intercompany accounts.
  name: Trimble Intercompany Accounts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/intercomp_accounts/cache
    intent: List intercompany accounts from the cache
    question: Which intercompany accounts exist in the Vista GL cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/intercomp_accounts/cache/search/search
    intent: Search intercompany accounts in the cache
    question: How do I find intercompany accounts matching a filter in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/intercomp_accounts/cache/{ryvitId_value}
    intent: Get an intercompany account by Ryvit ID
    question: How do I fetch one intercompany account by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/intercomp_accounts/cache/__ryvitId/{ryvitId_value}
    intent: Get an intercompany account by Ryvit ID path
    question: Is there a path that fetches an intercompany account using its Ryvit ID in the path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/intercomp_accounts/cache/keyid/{KeyID}
    intent: Get an intercompany account by cache key
    question: How do I look up an intercompany account by its cache key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/intercomp_accounts/cache/natural/{ARGLCo,APGLCo}
    intent: Get an intercompany account by natural keys
    question: How do I find an intercompany account using the creditor and debtor company codes?
  phrasing_ops: 6
  slug: trimble-intercompany-accounts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves and updates TruckMate interliner payables. Interliner payables can be viewed in the Interline Payable Audit application.
  name: Trimble Interliner Payables API
  phrasing_intents:
  - id: GetInterlinerPayables
    intent: List interliner payables
    question: Which interline payables are owed to carriers?
  - id: GetInterlinerPayable
    intent: Get an interliner payable
    question: What status and totals does one interliner payable have?
  - id: PutInterlinerPayable
    intent: Update an interliner payable
    question: Can I change the status of an interliner payable?
  phrasing_ops: 3
  slug: trimble-interliner-payables-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Inventory Transfer Batch Entry API from Trimble — 9 operation(s) for inventory transfer batch entry.
  name: Trimble Inventory Transfer Batch Entry API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_bat_entries/cache
    intent: List inventory transfer batch entries
    question: Which inventory transfer batch entries exist in the cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_bat_entries/cache/search/search
    intent: Search cached inventory transfer batch entries
    question: How do I search the cached transfer batch entries that were modified after a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_bat_entries/cache/{ryvitId_value}
    intent: Get a transfer batch entry by ID
    question: How do I fetch one inventory transfer batch entry by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_bat_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a transfer batch entry by its natural key
    question: Can I fetch an inventory transfer batch entry using its company, month, batch ID and sequence?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_bat_entries/cache/keyid/{KeyID}
    intent: Get a transfer batch entry by its KeyID
    question: How do I look up a single cached transfer batch entry when I only have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_bat_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a transfer batch entry by its natural key
    question: How do I get a transfer batch entry using the company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_bat_entries/actions/add
    intent: Add an inventory transfer batch entry
    question: How do I add a batch of inventory transfers for a company and month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_bat_entries/actions/change
    intent: Change an inventory transfer batch entry
    question: How do I change the units or cost of an existing transfer batch entry?
  phrasing_ops: 9
  slug: trimble-inventory-transfer-batch-entry-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Inventory Transfer Batches API from Trimble — 8 operation(s) for inventory transfer batches.
  name: Trimble Inventory Transfer Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_batches/cache
    intent: List inventory transfer batches from the cache
    question: What inventory transfer batches have been loaded into the cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_batches/cache/search/search
    intent: Search cached inventory transfer batches
    question: Can I search cached inventory transfer batches by date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_batches/cache/{ryvitId_value}
    intent: Get a cached transfer batch by Ryvit ID
    question: How do I fetch one cached inventory transfer batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached transfer batch by Ryvit ID path
    question: Is there a Ryvit ID path for looking up a cached transfer batch?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_batches/cache/keyid/{KeyID}
    intent: Look up a transfer batch by cache key
    question: Can I look up an inventory transfer batch by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_batches/cache/natural/{Co,Mth,BatchId}
    intent: Look up a transfer batch by natural key
    question: How do I look up a transfer batch by company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_batches/actions/add
    intent: Add a transfer batch to inventory
    question: How do I add a new inventory transfer batch for a company and month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/transfer_batches/actions/post
    intent: Post an inventory transfer batch
    question: How do I post an existing transfer batch to inventory?
  phrasing_ops: 8
  slug: trimble-inventory-transfer-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Invoice Holds API from Trimble — 7 operation(s) for invoice holds.
  name: Trimble Invoice Holds API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_holds/cache
    intent: List invoice holds for a subscriber
    question: Which invoices are currently on hold for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_holds/cache/search/search
    intent: Search cached invoice holds
    question: Can I search cached invoice holds by date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_holds/cache/{ryvitId_value}
    intent: Get a cached invoice hold by Ryvit ID
    question: Can I fetch one cached invoice hold by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_holds/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached invoice hold by Ryvit ID (legacy path)
    question: Is there an older path that fetches a cached invoice hold by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_holds/cache/natural/{APCo,Mth,APTrans,APLine,APSeq,HoldCode}
    intent: Get one cached invoice hold by its natural key
    question: Can I fetch one invoice hold from the Vista AP cache using its company, month, transaction, line, sequence and hold code?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_holds/actions/hold_invoice
    intent: Put a hold on an invoice
    question: How do I put a hold on an invoice?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_holds/actions/release_invoice
    intent: Release a hold on an invoice
    question: How do I release a hold on an invoice?
  phrasing_ops: 7
  slug: trimble-invoice-holds-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Invoice Line Details API from Trimble — 6 operation(s) for invoice line details.
  name: Trimble Invoice Line Details API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_line_details/cache
    intent: List cached AP invoice line details
    question: Which lines from my AP invoices are in the data cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_line_details/cache/search/search
    intent: Search cached AP invoice line details
    question: How do I find invoice lines modified between two dates?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_line_details/cache/{ryvitId_value}
    intent: Get one cached invoice line detail
    question: Can I fetch a single invoice line detail by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_line_details/cache/__ryvitId/{ryvitId_value}
    intent: Get one invoice line detail by Ryvit ID
    question: Is there a Ryvit ID path to fetch one invoice line detail?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_line_details/cache/keyid/{KeyID}
    intent: Get one cached invoice line detail by KeyID
    question: Can I retrieve a single cached AP invoice line detail using just its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_line_details/cache/natural/{APCo,Mth,APTrans,APLine,APSeq}
    intent: Get one invoice line detail by natural key
    question: Can I fetch an invoice line detail by its natural key components?
  phrasing_ops: 6
  slug: trimble-invoice-line-details-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Invoice Lines API from Trimble — 7 operation(s) for invoice lines.
  name: Trimble Invoice Lines API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_lines/cache
    intent: List cached AP invoice distribution lines
    question: What AP invoice lines have been posted to the cache for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_lines/cache/search/search
    intent: Search cached AP invoice lines
    question: How do I search posted AP invoice lines in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_lines/cache/{ryvitId_value}
    intent: Get one cached AP invoice line by Ryvit ID
    question: How do I fetch a single posted AP distribution line by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_lines/cache/__ryvitId/{ryvitId_value}
    intent: Get one cached AP invoice line by Ryvit ID (alternate path)
    question: Is there another path to fetch a cached AP invoice line by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_lines/cache/keyid/{KeyID}
    intent: Get a cached AP invoice line by cache key
    question: Can I look up a posted AP invoice line using its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_lines/cache/natural/{APCo,Mth,APTrans,APLine}
    intent: Get a cached AP invoice line by natural key
    question: Can I fetch a posted AP invoice distribution line by its natural key?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_lines/actions/refresh_cache
    intent: Refresh the cached AP invoice lines
    question: How do I force a refresh of the cached AP invoice lines?
  phrasing_ops: 7
  slug: trimble-invoice-lines-api
- baseURL: https://app.connect.trimble.com/v1/issues
  baseurl_source: declared
  description: The Issue Links API from Trimble — 5 operation(s) for issue links.
  name: Trimble Issue Links API
  phrasing_intents:
  - id: getContextIssueLinkById
    intent: Get one issue link
    question: How do I fetch a single issue link by its ID?
  - id: updateContextIssueLink
    intent: Update an issue link
    question: How do I change the description of an issue link?
  - id: deleteContextIssueLink
    intent: Delete an issue link
    question: How do I unlink an issue from a resource?
  - id: bulkUpdateIssueLinksByResourceType
    intent: Replace all links of one resource type
    question: How do I replace every 3D view link on an issue at once?
  - id: getContextIssueLinks
    intent: List issue links
    question: Which files and views are linked to an issue?
  - id: createIssueLink
    intent: Link an issue to a resource
    question: How do I link an issue to a 3D model or clash item?
  - id: getLinkObjects
    intent: Sync all issue links in a context
    question: How do I sync every issue link in a context for the first time?
  - id: getLinkChanges
    intent: Get changed issue links since a change token
    question: How do I get only the issue links that changed since my last sync?
  phrasing_ops: 8
  slug: trimble-issue-links-api
- baseURL: https://app.connect.trimble.com/v1/issues
  baseurl_source: declared
  description: The Issues Configuration API from Trimble — 5 operation(s) for issues configuration.
  name: Trimble Issues Configuration API
  phrasing_intents:
  - id: getConfiguration
    intent: Get the issue configuration for a context
    question: What priority, status and stage settings does a project use for issues?
  - id: updateConfiguration
    intent: Update the issue configuration for a context
    question: How do I change the default priority or status for issues in a project?
  - id: listIcons
    intent: List custom issue icons in a context
    question: Which custom icons are defined for a project's issues?
  - id: createIcon
    intent: Create a custom issue icon
    question: How do I add a custom icon for issues in a project?
  - id: getDefaultIcons
    intent: List default issue icons
    question: What default icons are available for issues?
  - id: getDefaultConfiguration
    intent: Get the default issue configuration
    question: What are the default priority, status and stage settings for issues?
  - id: deleteIconById
    intent: Delete a custom issue icon
    question: How do I remove a custom icon from a project's issues?
  phrasing_ops: 7
  slug: trimble-issues-configuration-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Job Costs API from Trimble — 8 operation(s) for job costs.
  name: Trimble Job Costs API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_costs/cache
    intent: List cached job cost records
    question: What job cost records are in the cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_costs/cache/search/search
    intent: Search cached job costs
    question: Can I search cached job cost records by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_costs/cache/{ryvitId_value}
    intent: Get a cached job cost by Ryvit ID
    question: How do I fetch one cached job cost by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_costs/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached job cost by Ryvit ID (alternate path)
    question: Is there another path to fetch a cached job cost by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_costs/cache/keyid/{KeyID}
    intent: Get one cached job costs record
    question: How do I pull one cached job costs object by its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_costs/cache/natural/{JCCo,Job,PhaseGroup,Phase,CostType}
    intent: Get a cached job cost by natural key
    question: Can I fetch a cached job cost using its natural key of company, job, phase group, phase and cost type?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_costs/actions/refresh_cache
    intent: Refresh the job cost cache
    question: How do I force a refresh of the cached job cost data?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_costs/actions/refresh_many
    intent: Refresh several cached job cost records
    question: Can I refresh multiple cached job cost records in one call?
  phrasing_ops: 8
  slug: trimble-job-costs-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Job Phases API from Trimble — 16 operation(s) for job phases.
  name: Trimble Job Phases API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_phases/cache
    intent: List cached job phase records
    question: What job phases are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_phases/cache/search/search
    intent: Search cached job phases
    question: How do I search cached job phases for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_phases/cache/{ryvitId_value}
    intent: Get a cached job phase by Ryvit ID
    question: How do I look up a cached job phase by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_phases/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached job phase by Ryvit ID (legacy path)
    question: Is there an older path that fetches a cached job phase by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_phases/cache/keyid/{KeyID}
    intent: Get a cached job phases object
    question: Can I fetch one cached job phases record by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_phases/cache/natural/{JCCo,Job,PhaseGroup,Phase}
    intent: Get a cached job phase by natural key
    question: How do I fetch a cached job phase by its company, job, phase group and phase?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_phases/actions/add
    intent: Add a job phase
    question: How do I add a new job phase to a contract?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/job_phases/actions/add_many
    intent: Add many job phases at once
    question: Can I bulk add several job phases in one request?
  phrasing_ops: 16
  slug: trimble-job-phases-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Job Templates API from Trimble — 6 operation(s) for job templates.
  name: Trimble Job Templates API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/job_templates/cache
    intent: List cached job templates
    question: Which job templates are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/job_templates/cache/search/search
    intent: Search cached job templates
    question: How do I search cached job templates by key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/job_templates/cache/{ryvitId_value}
    intent: Get a cached job template by Ryvit ID
    question: How do I fetch one cached job template by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/job_templates/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached job template by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a cached job template?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/job_templates/cache/keyid/{KeyID}
    intent: Get a cached job template by its KeyID
    question: How do I read a Vista EM job template from the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/job_templates/cache/natural/{EMCo,JCCo,Job}
    intent: Get a cached job template by company and job
    question: Can I fetch a cached job template using an EM company, JC company and job?
  phrasing_ops: 6
  slug: trimble-job-templates-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Jobs API from Trimble — 9 operation(s) for jobs.
  name: Trimble Jobs API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/jobs/cache
    intent: List cached jobs
    question: How do I get every job from the Vista JC job cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/jobs/cache/search/search
    intent: Search cached job records
    question: Can I pull my cached Vista Job Master records through the Direct API?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/jobs/cache/{ryvitId_value}
    intent: Get a cached job by Ryvit ID
    question: How do I fetch one cached job using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/jobs/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached job by Ryvit ID (legacy path)
    question: Is there an older path that still fetches a cached job by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/jobs/cache/keyid/{KeyID}
    intent: Get one cached job record
    question: How do I read a single cached job by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/jobs/cache/natural/{JCCo,Job}
    intent: Get a cached job by natural key
    question: How do I fetch a cached job using its natural key (JCCo, Job)?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/jobs/actions/add
    intent: Add a new job record
    question: How do I add a new job to the job cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/jobs/actions/change
    intent: Update an existing job record
    question: Can I change the description or contact phone of an existing job?
  phrasing_ops: 9
  slug: trimble-jobs-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Journal Transaction Batch Entries API from Trimble — 9 operation(s) for journal transaction batch entries.
  name: Trimble Journal Transaction Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batch_entries/cache
    intent: List journal batch entries from the cache
    question: Which journal batch entries exist in the Vista GL cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batch_entries/cache/search/search
    intent: Search cached journal batch entries
    question: What journal transactions sit in the cache for a batch?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batch_entries/cache/{ryvitId_value}
    intent: Get a journal batch entry by Ryvit ID
    question: How do I fetch one journal batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a journal batch entry by Ryvit ID (legacy path)
    question: Is there an older endpoint that fetches a journal entry by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batch_entries/cache/keyid/{KeyID}
    intent: Get one cached journal batch entry
    question: How do I read a single journal batch entry from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a journal batch entry by natural key
    question: How do I fetch a journal batch entry by its natural key?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batch_entries/actions/add
    intent: Add a single journal transaction to a batch
    question: How do I add one journal transaction to an existing batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batch_entries/actions/add_many
    intent: Add several journal transactions to a batch
    question: How do I add many journal transactions to a batch at once?
  phrasing_ops: 9
  slug: trimble-journal-transaction-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Journal Transaction Batches API from Trimble — 10 operation(s) for journal transaction batches.
  name: Trimble Journal Transaction Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batches/cache
    intent: List journal transaction batches from the cache
    question: Which GL journal batches are in the cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batches/cache/search/search
    intent: Search cached journal batches
    question: How do I find journal batches that were modified after a date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batches/cache/{ryvitId_value}
    intent: Get a cached journal batch by Ryvit ID
    question: How do I read one cached journal batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached journal batch by Ryvit ID path
    question: Is there a Ryvit ID path to read a cached journal batch?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batches/cache/keyid/{KeyID}
    intent: Get a GL journal batch from cache
    question: How do I get a GL journal batch from the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a GL journal batch using Co, month and batch ID
    question: Can I look up a GL journal batch by company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batches/actions/add
    intent: Add a new journal transaction batch
    question: How do I add a new journal batch to the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/trans_batches/actions/cancel
    intent: Cancel a GL journal batch
    question: How do I cancel a posted GL journal batch?
  phrasing_ops: 10
  slug: trimble-journal-transaction-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Journals API from Trimble — 6 operation(s) for journals.
  name: Trimble Journals API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/journals/cache
    intent: List cached GL journals
    question: What journals are in the Vista GL cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/journals/cache/search/search
    intent: Search cached GL journals
    question: How do I search the cached journals for a date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/journals/cache/{ryvitId_value}
    intent: Get a cached journal by Ryvit ID
    question: How do I fetch one cached journal by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/journals/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached journal by Ryvit ID (legacy path)
    question: Is there an older path that still fetches a cached journal by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/journals/cache/keyid/{KeyID}
    intent: Get a cached Vista GL journal by cache key ID
    question: How do I look up a Vista general ledger journal using its cache key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/journals/cache/natural/{GLCo,Jrnl}
    intent: Get a cached Vista GL journal by natural key
    question: Can I fetch a Vista general ledger journal by its natural key of GL Co and journal number?
  phrasing_ops: 6
  slug: trimble-journals-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate lane information. Lane information can be viewed in the TruckMate Crossdock Traffic Lanes application.
  name: Trimble Lanes API
  phrasing_intents:
  - id: GetLanes
    intent: List traffic lanes
    question: Which traffic lanes are set up in Crossdock?
  - id: GetLane
    intent: Get a traffic lane
    question: What are the details of one traffic lane?
  - id: LanesGetLaneZones
    intent: List zones on a traffic lane
    question: What zones are on a given traffic lane?
  - id: LanesGetLaneZone
    intent: Get a zone on a traffic lane
    question: What are the details of one zone on a traffic lane?
  phrasing_ops: 4
  slug: trimble-lanes-api
- baseURL: https://model-api11.connect.trimble.com
  baseurl_source: declared
  description: Operations for querying Layers.
  name: Trimble Layers API
  phrasing_intents:
  - id: ListLayers
    intent: List the layers of a model
    question: What layers are in a model, and in what order?
  phrasing_ops: 1
  slug: trimble-layers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Leave Batch Entries API from Trimble — 7 operation(s) for leave batch entries.
  name: Trimble Leave Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batch_entries/cache
    intent: List leave batch entries from the cache
    question: How do I pull all leave batch entries for a subscriber from the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batch_entries/cache/search/search
    intent: Search leave batch entries in the cache
    question: How do I search leave batch entries by leave code or employee?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batch_entries/cache/{ryvitId_value}
    intent: Get a leave batch entry by its Ryvit ID
    question: How do I fetch one leave batch entry when I know its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a leave batch entry by its Ryvit ID (alternate path)
    question: Is there another path to fetch a leave batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batch_entries/cache/keyid/{KeyID}
    intent: Get a leave batch entry by its KeyID
    question: How do I fetch a leave batch entry when I only have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a cached leave batch entry by its natural key
    question: How do I read one cached leave batch entry using its company, month, batch ID and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batch_entries/actions/add
    intent: Add a leave batch entry
    question: How do I add a leave entry to a batch for an employee?
  phrasing_ops: 7
  slug: trimble-leave-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Leave Batches API from Trimble — 7 operation(s) for leave batches.
  name: Trimble Leave Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batches/cache
    intent: List leave batches from the cache
    question: Which leave batches are in the Vista PR cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batches/cache/search/search
    intent: Search leave batches in the cache
    question: How do I search leave batches in the Vista PR cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batches/cache/{ryvitId_value}
    intent: Get a leave batch by its Ryvit ID
    question: How do I fetch a leave batch when I know its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a leave batch by its Ryvit ID path
    question: Is there a Ryvit-ID-path version of the leave batch lookup?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batches/cache/keyid/{KeyID}
    intent: Get a leave batch by cache key ID
    question: How do I open a specific leave batch cached in Vista Payroll?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a leave batch by company, month and batch
    question: How do I pull a leave batch for a company in a given month by its natural key?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_batches/actions/add
    intent: Add a leave batch
    question: How do I add a new leave batch for a company and month?
  phrasing_ops: 7
  slug: trimble-leave-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Leave Codes API from Trimble — 8 operation(s) for leave codes.
  name: Trimble Leave Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_codes/cache
    intent: List leave codes for a subscriber
    question: What leave codes are set up for a payroll company?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_codes/cache/search/search
    intent: Search cached leave codes
    question: How do I find leave codes for one employee?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_codes/cache/{ryvitId_value}
    intent: Get a leave code by its record ID
    question: How do I look up a leave code by its record ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a leave code by its record ID (legacy path)
    question: Is there an older path that fetches a leave code by record ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_codes/cache/keyid/{KeyID}
    intent: Get one cached leave code by its KeyID
    question: How do I pull a single cached leave code using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_codes/cache/natural/{PRCo,LeaveCode}
    intent: Get a leave code by company and leave code
    question: How do I fetch a leave code by its company and leave code?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_codes/actions/add
    intent: Add a leave code
    question: How do I add a new leave type to payroll?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/leave_codes/actions/change
    intent: Update a leave code
    question: How do I change an existing leave code?
  phrasing_ops: 8
  slug: trimble-leave-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Liability Templates API from Trimble — 6 operation(s) for liability templates.
  name: Trimble Liability Templates API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/liability_templates/cache
    intent: List liability templates
    question: Which liability templates are set up in Vista JC?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/liability_templates/cache/search/search
    intent: Search liability templates
    question: Can I search liability templates by name or code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/liability_templates/cache/{ryvitId_value}
    intent: Get a liability template by Ryvit ID
    question: How do I look up one liability template by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/liability_templates/cache/__ryvitId/{ryvitId_value}
    intent: Get a liability template by Ryvit ID (legacy path)
    question: Is there a legacy path to fetch a liability template by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/liability_templates/cache/keyid/{KeyID}
    intent: Get a cached liability template
    question: How do I read a cached liability template for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/liability_templates/cache/natural/{JCCo,LiabTemplate}
    intent: Get a liability template by natural key
    question: Can I fetch a liability template using its natural key of company and template name?
  phrasing_ops: 6
  slug: trimble-liability-templates-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Liability Types API from Trimble — 6 operation(s) for liability types.
  name: Trimble Liability Types API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/liability_types/cache
    intent: List liability types from the cache
    question: What liability types are set up for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/liability_types/cache/search/search
    intent: Search cached liability types
    question: Can I search liability types by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/liability_types/cache/{ryvitId_value}
    intent: Get a liability type by Ryvit ID
    question: How do I fetch one liability type by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/liability_types/cache/__ryvitId/{ryvitId_value}
    intent: Get a liability type by Ryvit ID (legacy path)
    question: Is there an older path to fetch a liability type by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/liability_types/cache/keyid/{KeyID}
    intent: Load a liability type by its KeyID
    question: How do I read a cached liability type using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/liability_types/cache/natural/{LiabType}
    intent: Load a liability type by its LiabType code
    question: How do I pull up a cached liability type using its LiabType code?
  phrasing_ops: 6
  slug: trimble-liability-types-api
- baseURL: https://pset-api.eu-west-1.connect.trimble.com/v1
  baseurl_source: declared
  description: Operations with `library` resources.
  name: Trimble Libraries API
  phrasing_intents:
  - id: GetLibraryPolicy
    intent: Get a library's access policy
    question: What access control policy is attached to a library?
  - id: UpdateLibraryPolicy
    intent: Update a library's access policy
    question: How do I change who can access a library?
  - id: CreateLibrary
    intent: Create a library
    question: How do I create a new library?
  - id: GetLibrary
    intent: Get a library
    question: What are the details of a library?
  - id: DeleteLibrary
    intent: Delete a library
    question: How do I delete a library?
  - id: UpsertLibrary
    intent: Create or update a library
    question: How do I create a library that might already exist?
  phrasing_ops: 6
  slug: trimble-libraries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Locals API from Trimble — 6 operation(s) for locals.
  name: Trimble Locals API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/locals/cache
    intent: List cached local codes
    question: What local codes are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/locals/cache/search/search
    intent: Search cached local codes
    question: How do I search cached local codes by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/locals/cache/{ryvitId_value}
    intent: Get a cached local code by Ryvit ID
    question: How do I fetch one cached local code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/locals/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached local code by Ryvit ID
    question: Is there a path to fetch a cached local code by Ryvit ID with a double underscore?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/locals/cache/keyid/{KeyID}
    intent: Look up a local code by KeyID
    question: Can I fetch a local code object by its local cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/locals/cache/natural/{PRCo,LocalCode}
    intent: Look up a local code by PRCo and local code
    question: Can I find a local code using its PRCo and local code together?
  phrasing_ops: 6
  slug: trimble-locals-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Location Category Override API from Trimble — 6 operation(s) for location category override.
  name: Trimble Location Category Override API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_cat_over/cache
    intent: List location category overrides
    question: Which material group and category overrides exist for a location in Vista?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/location_cat_over/cache/search/search
    intent: Search location category overrides
    question: How do I find location category overrides matching a material group and category?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_cat_over/cache/{ryvitId_value}
    intent: Get a location category override by ID
    question: What material group and category override is set for a given override ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_cat_over/cache/__ryvitId/{ryvitId_value}
    intent: Get a location category override by ID (alternate path)
    question: Is there another path to fetch a location category override by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_cat_over/cache/keyid/{KeyID}
    intent: Get a cached location category override
    question: Where can I get the cached override of a location category in Vista IN?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_cat_over/cache/natural/{INCo,Loc,MatlGroup,Category}
    intent: Get a location category override by natural key
    question: What category override is set for a material group at a location in a company?
  phrasing_ops: 6
  slug: trimble-location-category-override-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Location Co & Category Over API from Trimble — 6 operation(s) for location co & category over.
  name: Trimble Location Co & Category Over API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_cat_over/cache
    intent: List cached location co & category over records
    question: What location co and category over data is cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_cat_over/cache/search/search
    intent: Search cached location co & category over records
    question: How do I search cached location co & category over data for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_cat_over/cache/{ryvitId_value}
    intent: Get a cached location co & category over record
    question: How do I fetch one cached location co & category over record by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_cat_over/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached location co & category over record by ID
    question: Can I look up a cached location co & category over record using its ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_cat_over/cache/keyid/{KeyID}
    intent: Get a cached location co & category over
    question: How do I read a location co & category over object from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_cat_over/cache/natural/{INCo,Loc,Co,MatlGroup,Category}
    intent: Get a cached location co & category over record by key
    question: How do I fetch a cached location co & category over record by its natural key?
  phrasing_ops: 6
  slug: trimble-location-co-category-over-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Location Company Override API from Trimble — 6 operation(s) for location company override.
  name: Trimble Location Company Override API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_over/cache
    intent: List cached location company overrides
    question: Which location company overrides are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_over/cache/search/search
    intent: Search cached location company overrides
    question: How do I search cached location company overrides by location and company?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_over/cache/{ryvitId_value}
    intent: Get a cached location company override by ID
    question: How do I fetch one cached location company override by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_over/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached location company override by Ryvit ID
    question: Can I fetch a cached location company override using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_over/cache/keyid/{KeyID}
    intent: Get a cached location company override by key ID
    question: Is there a cached location company override record for a given cache key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_co_over/cache/natural/{INCo,Loc,Co}
    intent: Get a cached location company override by natural key
    question: Can I fetch a cached location company override using its INCo, Loc and Co values?
  phrasing_ops: 6
  slug: trimble-location-company-override-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Location Groups API from Trimble — 6 operation(s) for location groups.
  name: Trimble Location Groups API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_groups/cache
    intent: List cached location groups
    question: What location groups are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/location_groups/cache/search/search
    intent: Search cached location groups
    question: How do I find a location group by name in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_groups/cache/{ryvitId_value}
    intent: Get a cached location group by Ryvit ID
    question: How do I look up one location group by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_groups/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached location group by Ryvit ID path
    question: Is there a path that fetches a location group using only its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_groups/cache/keyid/{KeyID}
    intent: Get a cached location group by KeyID
    question: Where do I find one INLG record when all I have is its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_groups/cache/natural/{INCo,LocGroup}
    intent: Get a cached location group by company and group
    question: Which INCo and LocGroup values do I need to pull a single cached INLG record?
  phrasing_ops: 6
  slug: trimble-location-groups-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Location Master API from Trimble — 8 operation(s) for location master.
  name: Trimble Location Master API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/locations/cache
    intent: List cached location master records
    question: How do I pull all cached location master records for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/locations/cache/search/search
    intent: Search cached Location Master locations
    question: Can I find locations in the Vista Location Master cache by filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/locations/cache/{ryvitId_value}
    intent: Get a cached location master record by Ryvit ID
    question: How do I fetch one cached location master record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/locations/cache/__ryvitId/{ryvitId_value}
    intent: Get a location master object by Ryvit ID
    question: How do I read a location master record using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/locations/cache/keyid/{KeyID}
    intent: Get a location master object by KeyID
    question: Can I retrieve a location master record by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/locations/cache/natural/{INCo,Loc}
    intent: Get a location master object by natural key
    question: How do I read a location master object by its natural key (INCo, Loc)?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/locations/actions/add
    intent: Add a location master object
    question: How do I add a new location to the Location Master?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/locations/actions/change
    intent: Change a location master record
    question: How do I change an existing location master record?
  phrasing_ops: 8
  slug: trimble-location-master-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Location Materials API from Trimble — 11 operation(s) for location materials.
  name: Trimble Location Materials API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_mats/cache
    intent: List cached location materials
    question: Which location materials are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/location_mats/cache/search/search
    intent: Search the location materials cache
    question: How are materials on the job site named and organized in the location materials cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_mats/cache/{ryvitId_value}
    intent: Get a cached location materials object
    question: Can I fetch one cached location materials object by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_mats/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached location materials object by Ryvit ID
    question: Can I fetch a cached location materials object using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_mats/cache/keyid/{KeyID}
    intent: Get a cached location materials object by KeyID
    question: Can I fetch a cached location materials object by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/in/2/data/location_mats/cache/natural/{INCo,Loc,MatlGroup,Material}
    intent: Get a cached location materials object by natural key
    question: Can I fetch a cached location materials object by its natural key (INCo, Loc, MatlGroup, Material)?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/location_mats/actions/add
    intent: Add a location materials object
    question: How do I add a new location materials object to a location?
  - id: POST/direct/subscribers/{subscriber_code}/vista/in/2/data/location_mats/actions/add_addlums
    intent: Add additional units of measure to location materials
    question: How do I add an additional unit of measure to location materials?
  phrasing_ops: 11
  slug: trimble-location-materials-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Location Transfers API from Trimble — 7 operation(s) for location transfers.
  name: Trimble Location Transfers API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/location_transfers/cache
    intent: List cached location transfers
    question: What location transfers have been cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/location_transfers/cache/search/search
    intent: Search cached equipment location transfers
    question: Can I pull the history of where equipment was moved between locations?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/location_transfers/cache/{ryvitId_value}
    intent: Get a cached location transfer by ID
    question: How do I fetch one cached location transfer by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/location_transfers/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached location transfer by Ryvit ID
    question: Can I fetch a cached location transfer using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/location_transfers/cache/natural/{EMCo,Equipment,Sequence}
    intent: Get a cached location transfer by equipment and sequence
    question: How do I find a cached location transfer by equipment and sequence number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/location_transfers/cache/LocationHistoryId/{LocationHistoryId}
    intent: Get one location transfer
    question: How do I read a single equipment location transfer by its ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/location_transfers/actions/add
    intent: Add an equipment location transfer
    question: How do I record that a piece of equipment moved from one location to another?
  phrasing_ops: 7
  slug: trimble-location-transfers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Locations API from Trimble — 6 operation(s) for locations.
  name: Trimble Locations API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/locations/cache
    intent: List cached location records
    question: Which locations are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/locations/cache/search/search
    intent: Search cached locations
    question: How do I search cached locations by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/locations/cache/{ryvitId_value}
    intent: Get a cached location by Ryvit ID
    question: How do I fetch one cached location by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/locations/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached location by Ryvit ID (legacy path)
    question: Is there an older path that fetches a cached location by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/locations/cache/keyid/{KeyID}
    intent: Get a cached EM location by its KeyID
    question: Can I read one cached Vista EM location when I only have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/locations/cache/natural/{EMCo,EMLoc}
    intent: Get a cached EM location by company and location
    question: Can I fetch a cached Vista EM location using its EM company and location code?
  phrasing_ops: 6
  slug: trimble-locations-api
- baseURL: https://model-wf11.connect.trimble.com
  baseurl_source: declared
  description: Operations with manual groups.
  name: Trimble Manual Groups API
  phrasing_intents:
  - id: getManualGroups
    intent: List manual groups in a project
    question: Which manual groups exist in a Trimble Connect project?
  - id: getManualGroup
    intent: Get a manual group
    question: How do I look up one manual group by id?
  - id: getManualSubgroups
    intent: List subgroups of a manual group
    question: What subgroups belong to a manual group?
  - id: getManualSubgroup
    intent: Get a manual group subgroup
    question: How do I fetch one subgroup of a manual group?
  phrasing_ops: 4
  slug: trimble-manual-groups-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Material Categories API from Trimble — 6 operation(s) for material categories.
  name: Trimble Material Categories API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/material_categories/cache
    intent: List cached material categories
    question: What material categories are in the Vista HQ cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/material_categories/cache/search/search
    intent: Search cached material categories
    question: How do I search material categories in the Vista HQ cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/material_categories/cache/{ryvitId_value}
    intent: Get a cached material category by Ryvit ID
    question: How do I look up one material category by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/material_categories/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached material category by Ryvit ID (alternate path)
    question: Is there another path to fetch a material category by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/material_categories/cache/keyid/{KeyID}
    intent: Get a material category by cache key ID
    question: How do I read a Vista material category entry from the HQ cache when I know its cache key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/material_categories/cache/natural/{MatlGroup,Category}
    intent: Get a cached material category by group and category
    question: How do I look up a material category by its material group and category code?
  phrasing_ops: 6
  slug: trimble-material-categories-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Material Usage Batch Entries API from Trimble — 10 operation(s) for material usage batch entries.
  name: Trimble Material Usage Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_bat_entries/cache
    intent: List material usage batch entries
    question: How do I pull all material usage batch entries for a company?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_bat_entries/cache/search/search
    intent: Search material usage batch entries
    question: Can I search material use batch entries by company and month?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_bat_entries/cache/{ryvitId_value}
    intent: Get a material usage batch entry by ID
    question: How do I fetch one material use batch entry by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_bat_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a material usage batch entry by natural key
    question: Can I fetch a material use batch entry using its company, month, batch ID and sequence?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_bat_entries/cache/keyid/{KeyID}
    intent: Retrieve a material usage batch from the cache by key ID
    question: How do I read a material usage batch entry from the cache using its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_bat_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Retrieve a material usage batch by its natural key
    question: Can I look up a material usage batch entry by company, month, batch ID and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_bat_entries/actions/add
    intent: Add a material usage batch entry
    question: How do I add a material use entry for a job and phase?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_bat_entries/actions/add_many
    intent: Add many material usage batch entries
    question: Can I add several material use batch entries in one request?
  phrasing_ops: 10
  slug: trimble-material-usage-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Material Usage Batches API from Trimble — 12 operation(s) for material usage batches.
  name: Trimble Material Usage Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_batches/cache
    intent: List material usage batches
    question: Which material usage batches exist for a company in Vista JC?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_batches/cache/search/search
    intent: Search material usage batches
    question: How do I find material use batches matching a company and month?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_batches/cache/{ryvitId_value}
    intent: Get a material usage batch by Ryvit ID
    question: How do I fetch one material use batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a material usage batch by Ryvit ID
    question: Is there a Ryvit ID path to fetch one material use batch?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_batches/cache/keyid/{KeyID}
    intent: Get a material use batch by cache key
    question: Can I fetch one material usage batch by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a material use batch by natural key
    question: Can I get a material usage batch by company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_batches/actions/add
    intent: Add a material usage batch
    question: How do I add a new material use batch for a company and month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/mat_use_batches/actions/cancel
    intent: Cancel a material use batch
    question: Can I cancel a material usage batch that hasn't been locked yet?
  phrasing_ops: 12
  slug: trimble-material-usage-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Materials API from Trimble — 11 operation(s) for materials.
  name: Trimble Materials API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/materials/cache
    intent: List cached materials
    question: What materials are in the Vista HQ materials cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/materials/cache/search/search
    intent: Search cached materials
    question: Which materials were added or changed in Vista HQ since a date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/materials/cache/{ryvitId_value}
    intent: Get a cached material by Ryvit ID
    question: How do I fetch one cached material by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/materials/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached material by Ryvit ID (legacy path)
    question: Is there an older endpoint that fetches a cached material by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/materials/cache/keyid/{KeyID}
    intent: Get one cached materials item
    question: How do I look up a single material by KeyID in Vista HQ?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/materials/cache/natural/{MatlGroup,Material}
    intent: Get a cached material by natural key
    question: How do I fetch a cached material by its material group and name?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/materials/actions/add
    intent: Add a material
    question: How do I add a new material to Vista HQ?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/materials/actions/add_addlum
    intent: Add an additional unit of measure to a material
    question: How do I add a new unit of measure to an existing material?
  phrasing_ops: 11
  slug: trimble-materials-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Meeting Minutes API from Trimble — 6 operation(s) for meeting minutes.
  name: Trimble Meeting Minutes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/meeting_minutes/cache
    intent: List cached meeting minutes
    question: Which cached meeting minutes have been modified since a certain date?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/meeting_minutes/cache/search/search
    intent: Search cached meeting minutes
    question: Can I search meeting minutes by meeting type or project?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/meeting_minutes/cache/{ryvitId_value}
    intent: Get a cached meeting minutes record
    question: Can I fetch one meeting minutes record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/meeting_minutes/cache/__ryvitId/{ryvitId_value}
    intent: Get meeting minutes by Ryvit ID
    question: Can I look up meeting minutes using the Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/meeting_minutes/cache/keyid/{KeyID}
    intent: Get meeting minutes by KeyID
    question: Can I fetch meeting minutes using the KeyID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/meeting_minutes/cache/natural/{PMCo,Project,MeetingType,Meeting}
    intent: Get meeting minutes by natural key
    question: Can I fetch meeting minutes by project, meeting type and meeting name?
  phrasing_ops: 6
  slug: trimble-meeting-minutes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Meter Batch Entries API from Trimble — 8 operation(s) for meter batch entries.
  name: Trimble Meter Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batch_entries/cache
    intent: List meter batch entries from the cache
    question: Which meter batch entries have been modified since a given date?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batch_entries/cache/search/search
    intent: Search cached meter batch entries
    question: Can I search cached meter batch entries by equipment or date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batch_entries/cache/{ryvitId_value}
    intent: Get a cached meter batch entry by Ryvit ID
    question: How do I fetch one meter batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached meter batch entry by Ryvit ID (alternate path)
    question: Is there another path to fetch a cached batch entry by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batch_entries/cache/keyid/{KeyID}
    intent: Get a meter batch entry cache key
    question: How do I read a meter batch entry from the cache using its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a meter batch entry by natural key
    question: Can I fetch a Vista meter batch entry by company, month, batch ID and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batch_entries/actions/add
    intent: Add a meter batch entry
    question: How do I add a new meter batch entry for a meter read?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batch_entries/actions/change
    intent: Change an existing meter batch entry
    question: Can I change the meter read date on an existing batch entry?
  phrasing_ops: 8
  slug: trimble-meter-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Meter Reading Batches API from Trimble — 7 operation(s) for meter reading batches.
  name: Trimble Meter Reading Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batches/cache
    intent: List meter reading batches
    question: Which meter reading batches have been added to Vista EM for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batches/cache/search/search
    intent: Search meter reading batches
    question: How do I find meter batches that were modified within a date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batches/cache/{ryvitId_value}
    intent: Get a meter reading batch by Ryvit ID
    question: Can I fetch one meter reading batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a meter reading batch by Ryvit ID (alternate path)
    question: Is there another path to fetch a meter batch by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batches/cache/keyid/{KeyID}
    intent: Look up a meter reading batch by cache key ID
    question: Can I fetch a meter reading batch using its cache key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batches/cache/natural/{Co,Mth,BatchId}
    intent: Look up a meter reading batch by company, month and batch ID
    question: Which company and month is a particular meter reading batch for?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_batches/actions/add
    intent: Add a new meter reading batch
    question: How do I add a new meter reading batch for a company and month?
  phrasing_ops: 7
  slug: trimble-meter-reading-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Meter Readings API from Trimble — 6 operation(s) for meter readings.
  name: Trimble Meter Readings API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_readings/cache
    intent: List cached meter readings
    question: How do I pull all cached meter readings for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_readings/cache/search/search
    intent: Search cached meter readings
    question: How do I search cached meter readings with filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_readings/cache/{ryvitId_value}
    intent: Get a cached meter reading by Ryvit ID
    question: How do I fetch one cached meter reading by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_readings/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached meter reading by Ryvit ID (legacy path)
    question: Is there an older path that fetches a cached meter reading by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_readings/cache/keyid/{KeyID}
    intent: Get one cached meter reading by key
    question: Can I look up a single cached meter reading by its key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/meter_readings/cache/natural/{EMCo,Mth,EMTrans}
    intent: Get a cached meter reading by company, month and transaction
    question: Can I fetch a cached meter reading using its EMCo, month and EM transaction number?
  phrasing_ops: 6
  slug: trimble-meter-readings-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Metric Conversions API from Trimble — 6 operation(s) for metric conversions.
  name: Trimble Metric Conversions API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/metric_conversions/cache
    intent: List cached metric conversion records
    question: Which metric conversions are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/metric_conversions/cache/search/search
    intent: Search cached metric conversions
    question: How do I search cached metric conversions by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/metric_conversions/cache/{ryvitId_value}
    intent: Get a cached metric conversion by Ryvit ID
    question: Can I fetch one cached metric conversion by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/metric_conversions/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached metric conversion by Ryvit ID (legacy path)
    question: Is there an older path to fetch a cached metric conversion by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/metric_conversions/cache/keyid/{KeyID}
    intent: Get a cached metric conversion by key ID
    question: How do I fetch a cached metric conversion from Vista JC using its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/metric_conversions/cache/natural/{UM,MUM}
    intent: Get a cached metric conversion by UM and MUM
    question: Can I retrieve a cached metric conversion by its UM and MUM values?
  phrasing_ops: 6
  slug: trimble-metric-conversions-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Misc Distribution Codes API from Trimble — 6 operation(s) for misc distribution codes.
  name: Trimble Misc Distribution Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/distribution_codes/cache
    intent: List misc distribution codes
    question: What misc distribution codes are set up for a customer?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/distribution_codes/cache/search/search
    intent: Search misc distribution codes
    question: How do I find misc distribution codes by customer group and code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/distribution_codes/cache/{ryvitId_value}
    intent: Get a misc distribution code by Ryvit ID
    question: How do I look up one misc distribution code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/distribution_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a misc distribution code by Ryvit ID path
    question: Is there a Ryvit ID path to fetch one misc distribution code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/distribution_codes/cache/keyid/{KeyID}
    intent: Get an AR misc distribution code from the cache
    question: How do I get the cached AR misc distribution code for a key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/distribution_codes/cache/natural/{CustGroup,MiscDistCode}
    intent: Get a misc distribution code by customer group and code
    question: How do I fetch a misc distribution code by customer group and code?
  phrasing_ops: 6
  slug: trimble-misc-distribution-codes-api
- baseURL: https://model-wf11.connect.trimble.com
  baseurl_source: declared
  description: Miscellaneous operations.
  name: Trimble Miscellaneous API
  phrasing_intents:
  - id: health
    intent: Check service health
    question: Is the service up and running?
  phrasing_ops: 1
  slug: trimble-miscellaneous-api
- baseURL: https://model-api11.connect.trimble.com
  baseurl_source: declared
  description: Operations for querying Model.
  name: Trimble Model API
  phrasing_intents:
  - id: GetModelInfo
    intent: Get information about a model
    question: What are the details of a model I uploaded?
  phrasing_ops: 1
  slug: trimble-model-api
- baseURL: https://org-api.eu-west-1.connect.trimble.com/v1
  baseurl_source: declared
  description: Operations with `node` resources.
  name: Trimble Nodes API
  phrasing_intents:
  - id: SearchNodesInForest
    intent: Search nodes across a whole forest
    question: How do I find nodes in a Trimble Connect forest that match a link?
  - id: SearchNodesInTree
    intent: Search nodes in a BIM tree
    question: How do I find nodes in a BIM tree that match a link?
  - id: ListNodes
    intent: List nodes in a tree
    question: How do I list every node in a tree?
  - id: CreateNode
    intent: Create a node in a tree
    question: How do I add a new node to a tree?
  - id: GetNode
    intent: Get a node in a tree
    question: How do I read a node's name and links?
  - id: DeleteNode
    intent: Mark a node as deleted
    question: How do I delete a node without removing it from the system?
  - id: UpsertNode
    intent: Update or create a node
    question: How do I create a node that might already exist?
  - id: GetNodeLinks
    intent: Get the links on a node
    question: How do I get the links attached to a node?
  phrasing_ops: 15
  slug: trimble-nodes-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: API related to 3d model object linkage to entity. Object link is a relationship between a 3d model (source) and a Trimble Connect entity or some external reference (target). The linked entity (target)
  name: Trimble Object Link to Entity API
  phrasing_intents:
  - id: Listlinkedentitiesforobjects
    intent: List object links for a file or model
    question: Which objects in a file are linked to entities?
  - id: Createobjectlink
    intent: Link an object to an entity
    question: How do I link a model object to an entity?
  - id: Bulkcreateobjectlinks
    intent: Bulk create object links
    question: Can I create many object links in one request?
  - id: Listlinksforthegiventargetentity
    intent: List object links for a target entity
    question: Which objects are linked to a given entity?
  - id: Updateobjectlinks
    intent: Change the target of an object link
    question: Can I point an existing object link at a different entity?
  - id: Deleteaobjectlink
    intent: Delete an object link
    question: How do I unlink an object from an entity?
  phrasing_ops: 6
  slug: trimble-object-link-to-entity-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to synchronizing objects state with local storages and caches
  name: Trimble Object Sync API
  phrasing_intents:
  - id: GetProjectSyncObjects
    intent: Get changes to a project's files and folders
    question: How do I pull new versions of files and folders since my last sync?
  - id: GetProjectSyncStatus
    intent: Get the project sync cursor
    question: Where do I get the cursor to start syncing a project's content?
  phrasing_ops: 2
  slug: trimble-object-sync-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate operation codes.
  name: Trimble Operation Codes API
  phrasing_intents:
  - id: GetOperationCodes
    intent: List operation codes
    question: What operation codes are available for equipment?
  - id: GetOperationCode
    intent: Get an operation code
    question: What does a specific operation code mean?
  phrasing_ops: 2
  slug: trimble-operation-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The TruckMate Order Customs API allows access to retrieve, create and update TruckMate Order Customs information. Customs Information for an order can be viewed in the TruckMate Customer Service appli
  name: Trimble Order Customs API
  phrasing_intents:
  - id: GetOrderCustoms
    intent: List customs records for orders
    question: What customs information is on file for my freight orders?
  - id: PostOrderCustom
    intent: Create customs records for orders
    question: How do I add customs information to a freight order?
  - id: GetOrderCustom
    intent: Get one order customs record
    question: What customs details are on a specific order?
  - id: PutOrderCustom
    intent: Update order customs information
    question: How do I change the customs broker on an order?
  - id: DeleteOrderCustom
    intent: Delete an order customs record
    question: How do I remove customs information from an order?
  - id: OrderCustomsGetOrderCustomAce
    intent: Get an order customs ACE record
    question: Where is the ACE information for an order's customs record?
  - id: OrderCustomsGetOrderCustomAci
    intent: Get an order customs ACI record
    question: Where is the ACI information for an order's customs record?
  - id: OrderCustomsGetOrderCustomBroker
    intent: Get an order customs broker record
    question: Which customs broker is on an order's customs record?
  phrasing_ops: 9
  slug: trimble-order-customs-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The TruckMate Orders API allows access to TruckMate orders, rate quotes and pickup requests. Orders refers to the freight bills created and managed by TruckMate for dispatch operations, billing, colle
  name: Trimble Orders API
  phrasing_intents:
  - id: GetOrders
    intent: List orders, pickup requests and rate quotes
    question: How do I see all my orders, pickup requests and rate quotes?
  - id: PostOrders
    intent: Create an order, pickup request or rate quote
    question: How do I create a new truckload order?
  - id: GetOrder
    intent: Get an order, pickup request or rate quote
    question: How do I view one order's details?
  - id: PutOrder
    intent: Update an order, pickup request or rate quote
    question: How do I change the shipper or consignee on an order?
  - id: OrdersGetACharges
    intent: List an order's accessorial charges
    question: What extra charges are on an order?
  - id: OrdersPostACharge
    intent: Add an accessorial charge to an order
    question: How do I add a stop-off or detention charge to an order?
  - id: OrdersGetACharge
    intent: Get an order accessorial charge
    question: How do I see one extra charge on an order?
  - id: OrdersPutACharge
    intent: Update an order accessorial charge
    question: How do I change the rate of an accessorial charge?
  phrasing_ops: 88
  slug: trimble-orders-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Original Estimates API from Trimble — 13 operation(s) for original estimates.
  name: Trimble Original Estimates API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/original_estimates/cache
    intent: List cached original estimates
    question: How do I get all original estimates from the cache for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/original_estimates/cache/search/search
    intent: Search cached original estimates
    question: Which original estimates were added or changed recently?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/original_estimates/cache/{ryvitId_value}
    intent: Get an original estimate by Ryvit ID
    question: How do I fetch one cached original estimate by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/original_estimates/cache/__ryvitId/{ryvitId_value}
    intent: Get an original estimate by Ryvit ID (legacy path)
    question: Is there an older path that still resolves an original estimate by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/original_estimates/cache/keyid/{KeyID}
    intent: Get an original estimate by KeyID
    question: How do I fetch an original estimate when I only have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/original_estimates/cache/natural/{JCCo,Job,PhaseGroup,Phase,CostType}
    intent: Get an original estimate by natural key
    question: How do I fetch an original estimate using its natural key of job, phase and cost type?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/original_estimates/actions/add
    intent: Add an original estimate
    question: How do I load a new original estimate for a cost type and phase on a job?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/original_estimates/actions/add_many
    intent: Add many original estimates at once
    question: Can I add up to 1,000 original estimates in a single request?
  phrasing_ops: 13
  slug: trimble-original-estimates-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Other Documents API from Trimble — 6 operation(s) for other documents.
  name: Trimble Other Documents API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/other_documents/cache
    intent: List cached other documents
    question: What other documents are stored in the Vista PM cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/other_documents/cache/search/search
    intent: Search cached other documents
    question: How do I search other documents by type or project?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/other_documents/cache/{ryvitId_value}
    intent: Get one cached other document by Ryvit ID
    question: Can I fetch a single other document by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/other_documents/cache/__ryvitId/{ryvitId_value}
    intent: Get one cached other document by Ryvit ID path
    question: Is there a Ryvit ID path to fetch one other document?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/other_documents/cache/keyid/{KeyID}
    intent: Get one other documents object from cache
    question: Can I read a cached other documents item by its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/other_documents/cache/natural/{PMCo,Project,DocType,Document}
    intent: Get one cached other document by natural key
    question: Can I fetch a cached other document by its natural key?
  phrasing_ops: 6
  slug: trimble-other-documents-api
- baseURL: https://model-api11.connect.trimble.com
  baseurl_source: declared
  description: Operations for querying Owners.
  name: Trimble Owners API
  phrasing_intents:
  - id: ListOwners
    intent: List owners of a model
    question: Who owns a model in Trimble Connect?
  phrasing_ops: 1
  slug: trimble-owners-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Pay Batch Entries API from Trimble — 8 operation(s) for pay batch entries.
  name: Trimble Pay Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batch_entries/cache
    intent: List AP payment batches
    question: Which AP payment batches have been posted in Vista?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batch_entries/cache/search/search
    intent: Search AP payment batches
    question: Can I find AP payment batches modified within a date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batch_entries/cache/{ryvitId_value}
    intent: Get one AP payment batch by ID
    question: Can I fetch a single AP payment batch by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get an AP payment batch by its ID
    question: Is there a way to fetch a payment batch using its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batch_entries/cache/keyid/{KeyID}
    intent: Get an AP payment batch by KeyID
    question: Can I fetch a payment batch by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get an AP payment batch by natural key
    question: Can I fetch a payment batch by company, month, batch ID and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batch_entries/actions/add
    intent: Add an AP payment batch
    question: How do I add a new AP payment batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batch_entries/actions/add_many
    intent: Add many AP payment batches
    question: Can I add several AP payment batches in one request?
  phrasing_ops: 8
  slug: trimble-pay-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Pay Batches API from Trimble — 8 operation(s) for pay batches.
  name: Trimble Pay Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batches/cache
    intent: List AP payment batches
    question: Which AP payment batches have been posted in a Vista subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batches/cache/search/search
    intent: Search AP payment batches
    question: How do I find AP payment batches modified after a date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batches/cache/{ryvitId_value}
    intent: Get an AP payment batch by Ryvit ID
    question: Can I fetch one AP payment batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get an AP payment batch by Ryvit ID (alternate path)
    question: Is there another path to fetch an AP payment batch by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batches/cache/keyid/{KeyID}
    intent: Look up an AP payment batch by key ID
    question: Can I fetch one AP payment batch from the Vista cache using its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batches/cache/natural/{Co,Mth,BatchId}
    intent: Look up an AP payment batch by company, month and batch ID
    question: Can I find an AP payment batch by co, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batches/actions/add
    intent: Add a payment posting batch
    question: How do I add a new payment posting batch for a month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_batches/actions/post
    intent: Post a payment posting batch
    question: How do I post a payment posting batch to the general ledger?
  phrasing_ops: 8
  slug: trimble-pay-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Pay Categories API from Trimble — 6 operation(s) for pay categories.
  name: Trimble Pay Categories API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_categories/cache
    intent: List pay categories from the cache
    question: Which pay categories exist for a subscriber in the Vista AP cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_categories/cache/search/search
    intent: Search pay categories in the cache
    question: How do I search pay categories by name or code in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_categories/cache/{ryvitId_value}
    intent: Get a pay category by Ryvit ID
    question: How do I look up a pay category by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_categories/cache/__ryvitId/{ryvitId_value}
    intent: Get a pay category by Ryvit ID (alternate path)
    question: Is there another path to fetch a pay category by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_categories/cache/keyid/{KeyID}
    intent: Get a cached pay categories object
    question: Can I read a pay categories object from the Vista AP cache by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_categories/cache/natural/{APCo,PayCategory}
    intent: Get a pay category by natural key
    question: How do I fetch a pay category by its natural key (APCo and PayCategory)?
  phrasing_ops: 6
  slug: trimble-pay-categories-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Pay Periods API from Trimble — 8 operation(s) for pay periods.
  name: Trimble Pay Periods API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_periods/cache
    intent: List pay periods from the cache
    question: What pay periods are set up in Vista Pay Period Control for a company?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_periods/cache/search/search
    intent: Search cached pay periods
    question: Can I search cached pay periods by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_periods/cache/{ryvitId_value}
    intent: Get a cached pay period by Ryvit ID
    question: How do I read one cached pay period by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_periods/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached pay period by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a cached pay period?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_periods/cache/keyid/{KeyID}
    intent: Get a cached pay period by cache id
    question: Can I read a pay period by its cache key ID for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_periods/cache/natural/{PRCo,PRGroup,PREndDate}
    intent: Get a cached pay period by natural key
    question: Can I fetch a pay period from the cache using an employer, group and end date?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_periods/actions/add
    intent: Add a pay period
    question: How do I add a new pay period to Vista Pay Period Control?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_periods/actions/change
    intent: Change an existing pay period
    question: How do I change an existing pay period record?
  phrasing_ops: 8
  slug: trimble-pay-periods-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Pay Sequences API from Trimble — 10 operation(s) for pay sequences.
  name: Trimble Pay Sequences API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_sequences/cache
    intent: List cached pay sequences
    question: Which pay sequences are in the Vista PR cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_sequences/cache/search/search
    intent: Search cached pay sequences
    question: Can I search the cached pay sequences for a specific employee?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_sequences/cache/{ryvitId_value}
    intent: Get a cached pay sequence by Ryvit ID
    question: Can I fetch one cached pay sequence by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_sequences/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached pay sequence by Ryvit ID (alternate path)
    question: Is there another way to fetch a cached pay sequence using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_sequences/cache/keyid/{KeyID}
    intent: Get a Vista PR pay sequence
    question: Where is pay sequence data for the Vista payroll register?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_sequences/cache/natural/{PRCo,PRGroup,PREndDate,Employee,PaySeq}
    intent: Get a cached pay sequence by natural key
    question: Can I fetch a cached pay sequence using its natural key of company, group, end date, employee and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_sequences/actions/add_deductions
    intent: Add a deduction to a pay sequence
    question: How do I add a deduction to an employee's pay sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/pay_sequences/actions/change_deductions
    intent: Change deductions on a pay sequence
    question: Can I change the deduction amount on an existing pay sequence?
  phrasing_ops: 10
  slug: trimble-pay-sequences-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Pay Types API from Trimble — 6 operation(s) for pay types.
  name: Trimble Pay Types API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_types/cache
    intent: List payable pay types
    question: What pay types are set up for accounts payable in Vista?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_types/cache/search/search
    intent: Search payable pay types
    question: Which payable types match a name or code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_types/cache/{ryvitId_value}
    intent: Get a pay type by Ryvit ID
    question: How do I look up one payable type by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_types/cache/__ryvitId/{ryvitId_value}
    intent: Get a pay type by Ryvit ID path
    question: Is there a path that fetches a pay type using only its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_types/cache/keyid/{KeyID}
    intent: Get a pay type by KeyID
    question: How do I fetch a payable type using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/pay_types/cache/natural/{APCo,PayType}
    intent: Get a pay type by natural key
    question: Can I fetch a payable type using its natural key (APCo, PayType)?
  phrasing_ops: 6
  slug: trimble-pay-types-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Payment Histories API from Trimble — 8 operation(s) for payment histories.
  name: Trimble Payment Histories API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/payment_histories/cache
    intent: List cached payment histories
    question: What payments have been posted to the AP payment history cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/payment_histories/cache/search/search
    intent: Search cached payment histories
    question: Is there a way to pull cached payment history records modified within a date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/payment_histories/cache/{ryvitId_value}
    intent: Get a cached payment history by ID
    question: How do I fetch one payment history object from the cache by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/payment_histories/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached payment history by its __ryvitId
    question: Can I fetch a payment history using its __ryvitId path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/payment_histories/cache/keyid/{KeyID}
    intent: Get one cached payment history
    question: What does one cached payment history record include?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/payment_histories/cache/natural/{APCo,CMCo,CMAcct,PayMethod,CMRef,CMRefSeq,EFTSeq}
    intent: Get a cached payment history by natural key
    question: How do I fetch a payment history using its natural key components?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/payment_histories/actions/post_payment
    intent: Post a payment to the AP history cache
    question: How do I post a payment to the AP payment history cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/payment_histories/actions/refresh_cache
    intent: Refresh the payment history cache
    question: How do I update the cached payment history records for a company?
  phrasing_ops: 8
  slug: trimble-payment-histories-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Payment Terms API from Trimble — 6 operation(s) for payment terms.
  name: Trimble Payment Terms API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/payment_terms/cache
    intent: List cached payment terms
    question: Which payment terms are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/payment_terms/cache/search/search
    intent: Search cached payment terms
    question: Can I search cached payment terms by date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/payment_terms/cache/{ryvitId_value}
    intent: Get a cached payment terms record
    question: How do I fetch one cached payment terms record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/payment_terms/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached payment terms record by Ryvit ID
    question: Is there a path to fetch a cached payment terms record using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/payment_terms/cache/keyid/{KeyID}
    intent: Get a payment terms object by cache key
    question: How do I read payment terms from the cache using its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/payment_terms/cache/natural/{PayTerms}
    intent: Get cached payment terms by terms code
    question: Can I look up a cached payment terms record by its terms code, like NET 30?
  phrasing_ops: 6
  slug: trimble-payment-terms-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Pending Change Orders API from Trimble — 19 operation(s) for pending change orders.
  name: Trimble Pending Change Orders API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/pend_change_orders/cache
    intent: List pending change orders from the cache
    question: Which pending change orders have been cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/pend_change_orders/cache/search/search
    intent: Search cached pending change orders
    question: How do I search cached pending change orders by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/pend_change_orders/cache/{ryvitId_value}
    intent: Get a cached pending change order by Ryvit ID
    question: Can I fetch one cached pending change order by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/pend_change_orders/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached pending change order
    question: Can I fetch a pending change order from the cache using its ryvitId?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/pend_change_orders/cache/keyid/{KeyID}
    intent: Get a cached pending change order by KeyID
    question: Can I look up a cached pending change order using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/pend_change_orders/cache/natural/{PMCo,Project,PCOType,PCO}
    intent: Get a cached pending change order by project and number
    question: Can I look up a cached pending change order from its company, project, type and PCO number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/pend_change_orders/actions/add
    intent: Add a pending change order
    question: How do I add a new pending change order?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/pend_change_orders/actions/add_estimate
    intent: Add an estimate line to a pending change order
    question: How do I add an estimate line to an existing pending change order?
  phrasing_ops: 19
  slug: trimble-pending-change-orders-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Pending Purchase Order Details API from Trimble — 6 operation(s) for pending purchase order details.
  name: Trimble Pending Purchase Order Details API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_lines/cache
    intent: List cached pending purchase order lines
    question: What pending purchase order lines are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_lines/cache/search/search
    intent: Search cached pending purchase order lines
    question: Can I search cached pending purchase order lines by PO number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_lines/cache/{ryvitId_value}
    intent: Get a cached pending purchase order line
    question: How do I read one cached pending PO line by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_lines/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached pending PO line by Ryvit ID
    question: Can I fetch a cached pending PO line using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_lines/cache/keyid/{KeyID}
    intent: Get one pending purchase order line
    question: What line item data is in a customer's Vista pending purchase order?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_lines/cache/natural/{POCo,PO,POItem}
    intent: Get a cached pending PO line by PO number and item
    question: Can I fetch a cached pending PO line by purchase order number and item?
  phrasing_ops: 6
  slug: trimble-pending-purchase-order-details-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Pending Purchase Order Headers API from Trimble — 7 operation(s) for pending purchase order headers.
  name: Trimble Pending Purchase Order Headers API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_headers/cache
    intent: List pending purchase order headers
    question: Which purchase order headers are sitting in the pending list?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_headers/cache/search/search
    intent: Search pending purchase order headers
    question: How do I find pending purchase orders modified after a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_headers/cache/{ryvitId_value}
    intent: Get a pending purchase order header by ID
    question: How do I fetch one pending PO header by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_headers/cache/__ryvitId/{ryvitId_value}
    intent: Get a pending PO header by its Ryvit ID
    question: Can I fetch a pending purchase order header using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_headers/cache/keyid/{KeyID}
    intent: Look up a pending PO header by cache key
    question: Can I pull a pending purchase order header using the cache key that the PO cache returned?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_headers/cache/natural/{POCo,PO}
    intent: Look up a pending PO by PO number
    question: Can I find a pending purchase order header by its PO number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/pending_po_headers/actions/add
    intent: Add a pending purchase order header with items
    question: How do I add a pending purchase order header together with its child items?
  phrasing_ops: 7
  slug: trimble-pending-purchase-order-headers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Phases API from Trimble — 6 operation(s) for phases.
  name: Trimble Phases API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/phases/cache
    intent: List cached construction phases
    question: What phases are stored in the Vista JC phase master cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/phases/cache/search/search
    intent: Search cached construction phases
    question: How do I search the cached phase master for a phase modified after a date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/phases/cache/{ryvitId_value}
    intent: Get a cached phase by Ryvit ID
    question: How do I fetch one cached phase when I know its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/phases/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached phase by Ryvit ID (legacy path)
    question: Is there an older path that still fetches a phase by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/phases/cache/keyid/{KeyID}
    intent: Get one Vista JC phase from the cache
    question: How do I read a single Vista JC phase from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/phases/cache/natural/{PhaseGroup,Phase}
    intent: Get a cached phase by PhaseGroup and Phase
    question: How do I fetch a cached phase by its PhaseGroup and Phase name?
  phrasing_ops: 6
  slug: trimble-phases-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Position Codes API from Trimble — 8 operation(s) for position codes.
  name: Trimble Position Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/position_codes/cache
    intent: List cached position codes
    question: What position codes are stored in the Vista HR cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/position_codes/cache/search/search
    intent: Search cached position codes
    question: Which cached Vista position codes match certain filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/position_codes/cache/{ryvitId_value}
    intent: Get a cached position code by surrogate ID
    question: How do I fetch one cached position code using its surrogate KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/position_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached position code by surrogate ID
    question: Is there a surrogate-ID path for position codes in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/position_codes/cache/keyid/{KeyID}
    intent: Get a cached position code by KeyID
    question: How do I retrieve a single cached position code using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/position_codes/cache/natural/{HRCo,PositionCode}
    intent: Get a cached position code by natural key
    question: How do I fetch a cached position code by its company and position code?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/position_codes/actions/add
    intent: Add a position code
    question: How do I add a new HR position code to the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/position_codes/actions/change
    intent: Update a position code
    question: How do I change the salary range of an existing position code?
  phrasing_ops: 8
  slug: trimble-position-codes-api
- baseURL: https://tmm-api-local.fieldsystems.trimble.com:9638
  baseurl_source: declared
  description: The PositionStream API from Trimble — 2 operation(s) for positionstream.
  name: Trimble Position Stream API
  phrasing_intents:
  - id: PositionStreamController_GetPositionStreamAsync
    intent: Get the position stream
    question: What is the current position stream configuration?
  - id: PositionStreamLocationV2Controller_PutLocationV2Async
    intent: Configure the LocationV2 broadcast
    question: How do I set up LocationV2 broadcast for the position stream?
  phrasing_ops: 2
  slug: trimble-positionstream-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Potential Projects API from Trimble — 7 operation(s) for potential projects.
  name: Trimble Potential Projects API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pc/2/data/potential_projects/cache
    intent: List cached potential projects
    question: How do I pull all potential projects from the Vista PC cache for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pc/2/data/potential_projects/cache/search/search
    intent: Search cached potential projects
    question: How do I search cached potential projects by name or status?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pc/2/data/potential_projects/cache/{ryvitId_value}
    intent: Get a cached potential project by Ryvit ID
    question: How do I fetch one cached potential project by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pc/2/data/potential_projects/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached potential project by Ryvit ID path
    question: Is there a path that fetches a cached potential project using its Ryvit ID in the path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pc/2/data/potential_projects/cache/keyid/{KeyID}
    intent: Get a cached potential project
    question: Can I read the cached data for a potential project by its KeyID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pc/2/data/potential_projects/actions/add
    intent: Add a potential project
    question: How do I add a new potential project to Vista?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pc/2/data/potential_projects/actions/change
    intent: Change a potential project
    question: How do I update an existing potential project?
  phrasing_ops: 7
  slug: trimble-potential-projects-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate Power Unit profile data. Power Unit profiles can be viewed and maintained in the TruckMate Power Unit Profiles application.
  name: Trimble Power Units API
  phrasing_intents:
  - id: GetPowerUnits
    intent: List power units
    question: Which power units are registered in TruckMate?
  - id: GetPowerUnit
    intent: Get a power unit
    question: How do I look up one power unit by ID?
  phrasing_ops: 2
  slug: trimble-power-units-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Prior Years Activity API from Trimble — 6 operation(s) for prior years activity.
  name: Trimble Prior Years Activity API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/prior_years_activity/cache
    intent: List cached prior years activity
    question: What prior years activity is cached for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/prior_years_activity/cache/search/search
    intent: Search cached prior years activity
    question: Can I search cached prior years activity by filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/prior_years_activity/cache/{ryvitId_value}
    intent: Get a cached prior years activity record
    question: How do I fetch one cached prior years activity record by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/prior_years_activity/cache/__ryvitId/{ryvitId_value}
    intent: Get cached prior years activity by Ryvit ID
    question: Can I fetch cached prior years activity using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/prior_years_activity/cache/keyid/{KeyID}
    intent: Get cached prior years activity by KeyID
    question: How do I fetch cached prior years activity using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/prior_years_activity/cache/natural/{GLCo,GLAcct,FYEMO}
    intent: Get cached prior years activity by natural key
    question: Can I fetch cached prior years activity by its natural key?
  phrasing_ops: 6
  slug: trimble-prior-years-activity-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Progress Batch Entries API from Trimble — 10 operation(s) for progress batch entries.
  name: Trimble Progress Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_bat_entries/cache
    intent: List cached progress batch entries
    question: What progress batch entries exist in the cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_bat_entries/cache/search/search
    intent: Search cached progress batch entries
    question: How do I find progress batch entries matching a company, month and batch?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_bat_entries/cache/{ryvitId_value}
    intent: Get a progress batch entry by Ryvit ID
    question: How do I fetch one progress batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_bat_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a progress batch entry by Ryvit ID (alternate path)
    question: Is there another path to fetch a progress batch entry by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_bat_entries/cache/keyid/{KeyID}
    intent: Get a cached progress batch entry by KeyID
    question: Can I fetch a cached progress batch entry using just its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_bat_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a progress batch entry by natural key
    question: How do I fetch a progress batch entry by company, month, batch and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_bat_entries/actions/add
    intent: Add a progress batch entry
    question: How do I add a progress batch entry for a job and phase?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_bat_entries/actions/add_many
    intent: Add many progress batch entries
    question: Can I add several progress batch entries in one request?
  phrasing_ops: 10
  slug: trimble-progress-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Progress Batches API from Trimble — 12 operation(s) for progress batches.
  name: Trimble Progress Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_batches/cache
    intent: List progress batches from the cache
    question: Which progress batches are in the cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_batches/cache/search/search
    intent: Search cached job progress batches
    question: How do I search Vista job progress batches cached on Direct for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_batches/cache/{ryvitId_value}
    intent: Get a cached progress batch by Ryvit ID
    question: How do I fetch one cached progress batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached progress batch by Ryvit ID
    question: Is there a Ryvit ID path to fetch a cached progress batch?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_batches/cache/keyid/{KeyID}
    intent: Get a cached progress batch by its KeyID
    question: Can I fetch one Vista JC progress batch straight from the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a cached progress batch by company, month and batch ID
    question: Is there a way to pull a cached JC progress batch using its company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_batches/actions/add
    intent: Add a new progress batch
    question: How do I add a new progress batch for a company and month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/progress_batches/actions/cancel
    intent: Cancel a progress batch
    question: How do I cancel a progress batch that is locked?
  phrasing_ops: 12
  slug: trimble-progress-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Project Managers API from Trimble — 9 operation(s) for project managers.
  name: Trimble Project Managers API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/project_managers/cache
    intent: List cached project managers
    question: Which project managers are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/project_managers/cache/search/search
    intent: Search cached project managers
    question: How do I search cached project managers by name or company?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/project_managers/cache/{ryvitId_value}
    intent: Get a cached project manager by Ryvit ID
    question: How do I fetch one cached project manager by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/project_managers/cache/__ryvitId/{ryvitId_value}
    intent: Get one project manager by Ryvit ID
    question: How can I fetch a Vista JC project manager record from the cache using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/project_managers/cache/keyid/{KeyID}
    intent: Get a project manager by KeyID
    question: Can I look up a project manager by its KeyID instead of Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/project_managers/cache/natural/{JCCo,ProjectMgr}
    intent: Get a project manager by company and name
    question: What is the way to read a project manager record by its natural key of company and name?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/project_managers/actions/add
    intent: Add a project manager
    question: How do I add a new project manager to Vista JC?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/project_managers/actions/change
    intent: Change a project manager's details
    question: How do I update a project manager's phone number or email in Vista JC?
  phrasing_ops: 9
  slug: trimble-project-managers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Project Phases API from Trimble — 7 operation(s) for project phases.
  name: Trimble Project Phases API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/project_phases/cache
    intent: List cached project phases
    question: What project phases are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/project_phases/cache/search/search
    intent: Search cached project phases
    question: How do I search cached project phases by name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/project_phases/cache/{ryvitId_value}
    intent: Get a cached project phase by Ryvit ID
    question: How do I fetch one cached project phase by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/project_phases/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached project phase by Ryvit ID (legacy path)
    question: Is there a legacy path to fetch a cached project phase by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/project_phases/cache/natural/{PMCo,Project,PhaseGroup,Phase}
    intent: Get a cached project phase by natural key
    question: How do I read one Vista PM project phase from the cached data?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/project_phases/cache/keyid/{KeyID}
    intent: Get a cached project phase by KeyID
    question: Can I fetch a project phase using its KeyID from the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/project_phases/actions/add
    intent: Add a project phase to a project
    question: How do I add a new project phase to a Vista PM project?
  phrasing_ops: 7
  slug: trimble-project-phases-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Project Statuses API from Trimble — 6 operation(s) for project statuses.
  name: Trimble Project Statuses API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/project_statuses/cache
    intent: List cached project statuses
    question: What project statuses are stored in the Vista HQ cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/project_statuses/cache/search/search
    intent: Search cached project statuses
    question: How do I find a project status by its code in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/project_statuses/cache/{ryvitId_value}
    intent: Get a cached project status by Ryvit ID
    question: How do I read one project status from the cache using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/project_statuses/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached project status by Ryvit ID (legacy path)
    question: Is there an older path that still fetches a cached project status by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/project_statuses/cache/keyid/{KeyID}
    intent: Look up a cached project status by KeyID
    question: How do I get one project status record from the Vista HQ cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/project_statuses/cache/natural/{ProjectStatusCode}
    intent: Look up a cached project status by status code
    question: What are the details of a project status when I know its ProjectStatusCode?
  phrasing_ops: 6
  slug: trimble-project-statuses-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Projection Notes API from Trimble — 6 operation(s) for projection notes.
  name: Trimble Projection Notes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/projection_notes/cache
    intent: List cached projection notes
    question: What notes have been added to a Vista JC cost projection?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/projection_notes/cache/search/search
    intent: Search cached projection notes
    question: Can I search cached projection notes by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/projection_notes/cache/{ryvitId_value}
    intent: Get one cached projection note by Ryvit ID
    question: How do I fetch a cached projection note by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/projection_notes/cache/__ryvitId/{ryvitId_value}
    intent: Get one cached projection note by Ryvit ID (legacy path)
    question: Is there an older path that fetches a cached note by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/projection_notes/cache/keyid/{KeyID,__NoteKey}
    intent: Get a cost projection note by cache key ID
    question: Can I fetch a Vista cost projection note when I only have its cache KeyID and NoteKey?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/projection_notes/cache/natural/{JCCo,Job,Phase,CostType,__NoteKey}
    intent: Get a cost projection note by natural key
    question: How do I look up a projection note by job, phase and cost type?
  phrasing_ops: 6
  slug: trimble-projection-notes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Projection Totals API from Trimble — 5 operation(s) for projection totals.
  name: Trimble Projection Totals API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/projection_totals/cache
    intent: List cached cost projection totals
    question: What are the current cost projection totals per job, phase and cost type for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/projection_totals/cache/search/search
    intent: Search cached cost projection totals
    question: Can I search cached cost projection totals by modification date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/projection_totals/cache/{ryvitId_value}
    intent: Get one cached cost projection totals record
    question: Can I fetch a single cached cost projection totals record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/projection_totals/cache/__ryvitId/{ryvitId_value}
    intent: Get cached cost projection totals by Ryvit ID
    question: Is there a Ryvit ID path to fetch one cached cost projection totals record?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/projection_totals/cache/natural/{JCCo,Job,PhaseGroup,Phase,CostType}
    intent: Get cached cost projection totals by natural key
    question: Can I fetch cached cost projection totals by job, phase and cost type?
  phrasing_ops: 5
  slug: trimble-projection-totals-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Projects
  name: Trimble Projects (BCF 2.1) API
  phrasing_intents:
  - id: ListAllProjects
    intent: List projects I have access to
    question: Which Trimble Connect projects can I access?
  - id: ListProjectByProjectId
    intent: Get one project
    question: How do I look up a single project by its ID?
  - id: ListProjectExtensions
    intent: List a project's topic extensions
    question: What topic types, statuses and labels are set up for a project?
  - id: UpdateProjectExtensions
    intent: Update a project's topic extensions
    question: How do I change the topic types or statuses a project uses?
  - id: ListDefaultExtensions
    intent: Get a project's default extension values
    question: What are the default topic values for a project without its members?
  phrasing_ops: 5
  slug: trimble-projects-bcf-2-1-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Projects
  name: Trimble Projects (BCF 3.0) API
  phrasing_intents:
  - id: getBcf30Projects
    intent: List projects I have access to
    question: Which Trimble Connect projects can I see?
  - id: getBcf30ProjectsByProjectId
    intent: Get a project
    question: Can I fetch one project by its ID?
  - id: getBcf30ProjectsByProjectIdExtensions
    intent: Get a project's topic extensions
    question: What topic labels and priorities are valid in a project right now?
  - id: putBcf30ProjectsByProjectIdExtensions
    intent: Update a project's topic extensions
    question: Can I change the allowed topic labels or priorities in a project?
  - id: getBcf30ProjectsByProjectIdDefaultextensions
    intent: Get default topic extensions
    question: What are the default topic extensions for a project, ignoring project members?
  phrasing_ops: 5
  slug: trimble-projects-bcf-3-0-api
- baseURL: https://model-api11.connect.trimble.com
  baseurl_source: declared
  description: Operations for querying Property Set Definitions.
  name: Trimble Property Set Definitions API
  phrasing_intents:
  - id: ListPSetDefs
    intent: List property set definitions in a model
    question: What property set definitions exist in a model?
  - id: GetPSetDef
    intent: Get one property set definition by index
    question: How do I read a single property set definition by its index?
  phrasing_ops: 2
  slug: trimble-property-set-definitions-api
- baseURL: https://pset-api.eu-west-1.connect.trimble.com/v1
  baseurl_source: declared
  description: Operations with `pset` resources.
  name: Trimble P Sets API
  phrasing_intents:
  - id: ListPSetsByLib
    intent: List property sets in a library
    question: Which property sets exist in a given pset library?
  - id: ListPSetsByDef
    intent: List property sets for a definition
    question: What property sets are defined by a particular pset definition?
  - id: ListPSetsOld
    intent: List property sets by definition (legacy)
    question: Is there an older endpoint that lists property sets for a definition?
  - id: ListPsetsByLink
    intent: List property sets attached to a link
    question: Which property sets are attached to a given external link?
  - id: GetPSet
    intent: Get a property set by link and definition
    question: How do I read a property set attached to an external link?
  - id: DeletePSet
    intent: Mark a property set as deleted
    question: How do I delete a property set without removing its data?
  - id: UpdatePSet
    intent: Create or update a property set
    question: How do I create a property set for an external link?
  - id: ListPSetVersions
    intent: List versions of a property set
    question: What versions exist for a property set?
  phrasing_ops: 11
  slug: trimble-psets-api
- baseURL: https://pset-api.eu-west-1.connect.trimble.com/v1
  baseurl_source: declared
  description: '**BETA** APIs related to PSets synchronization'
  name: Trimble PSets Syncing BETA API
  phrasing_intents:
  - id: psetsSync
    intent: Get property set definitions for sync
    question: How do I sync property set definitions from a library and definition?
  phrasing_ops: 1
  slug: trimble-psets-syncing-beta-api
- baseURL: https://tmm-api-local.fieldsystems.trimble.com:9638
  baseurl_source: declared
  description: The PublicKey API from Trimble — 1 operation(s) for publickey.
  name: Trimble Public Key API
  phrasing_intents:
  - id: PublicKeyController_GetPublicKeyAsync
    intent: Get the TMM API public key
    question: Where do I get the public key for the TMM API?
  phrasing_ops: 1
  slug: trimble-publickey-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Punch Lists API from Trimble — 6 operation(s) for punch lists.
  name: Trimble Punch Lists API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/punch_lists/cache
    intent: List punch lists
    question: Which punch lists exist in Viewpoint Vista PM for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/punch_lists/cache/search/search
    intent: Search punch lists
    question: Can I search punch lists by name or status?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/punch_lists/cache/{ryvitId_value}
    intent: Get a punch list by Ryvit ID
    question: How do I fetch one punch list by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/punch_lists/cache/__ryvitId/{ryvitId_value}
    intent: Get a punch list by Ryvit ID (legacy path)
    question: Is there an older path that still resolves a punch list by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/punch_lists/cache/keyid/{KeyID}
    intent: Get one cached Punch Lists object
    question: Can I read a cached Punch Lists object by its key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/punch_lists/cache/natural/{PMCo,Project,PunchList}
    intent: Get a punch list by natural key
    question: Can I fetch a punch list using its natural key of company, project and list name?
  phrasing_ops: 6
  slug: trimble-punch-lists-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Purchase Order Batch Entries API from Trimble — 9 operation(s) for purchase order batch entries.
  name: Trimble Purchase Order Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batch_entries/cache
    intent: List purchase order batch entries
    question: What purchase order batches have been modified since a date?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batch_entries/cache/search/search
    intent: Search PO batch entries
    question: Can I find PO batches matching a vendor or date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batch_entries/cache/{ryvitId_value}
    intent: Get a PO batch entry by Ryvit ID
    question: How do I fetch one PO batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a PO batch entry by Ryvit ID (alternate path)
    question: Is there another path to fetch a PO batch by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batch_entries/cache/keyid/{KeyID}
    intent: Get a purchase order batch entry from the cache
    question: How do I fetch a single purchase order batch entry using its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Look up a PO batch entry by company, month and batch
    question: How do I find a purchase order batch entry using company, month, batch ID and batch sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batch_entries/actions/add
    intent: Add a PO to an existing PO batch
    question: How do I add a new purchase order to an existing PO batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batch_entries/actions/add_attach
    intent: Attach a file to a PO batch entry
    question: How do I attach a file to the header of a purchase order batch entry?
  phrasing_ops: 9
  slug: trimble-purchase-order-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Purchase Order Batches API from Trimble — 10 operation(s) for purchase order batches.
  name: Trimble Purchase Order Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batches/cache
    intent: List purchase order batches from the cache
    question: Which purchase order batches exist in the PO Entry cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batches/cache/search/search
    intent: Search cached PO batches
    question: Can I find PO batches matching a company and month?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batches/cache/{ryvitId_value}
    intent: Get a PO batch by its Ryvit ID
    question: How do I fetch one PO batch using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a PO batch by Ryvit ID via the __ryvitId path
    question: Is there a path that fetches a PO batch by Ryvit ID using the __ryvitId route?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batches/cache/keyid/{KeyID}
    intent: Get a purchase order batch by cache key
    question: How do I read a purchase order batch stored in the Vista PO Entry cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a cached PO batch by company, month and batch ID
    question: Can I fetch a cached PO batch using its company, month and batch ID composite key?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batches/actions/add
    intent: Add a new PO batch
    question: How do I create a new purchase order batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_batches/actions/cancel
    intent: Cancel a PO batch
    question: How do I cancel a purchase order batch?
  phrasing_ops: 10
  slug: trimble-purchase-order-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Purchase Order Distributions API from Trimble — 6 operation(s) for purchase order distributions.
  name: Trimble Purchase Order Distributions API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_distributions/cache
    intent: List purchase order distribution lines
    question: Which purchase order distribution lines have been modified since a date?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_distributions/cache/search/search
    intent: Search purchase order distribution lines
    question: Can I search PO distribution lines by PO number or item?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_distributions/cache/{ryvitId_value}
    intent: Get a PO distribution line by Ryvit ID
    question: How do I fetch one purchase order distribution line by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_distributions/cache/__ryvitId/{ryvitId_value}
    intent: Get a PO distribution line by Ryvit ID (alternate path)
    question: Is there another path to fetch a PO distribution line by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_distributions/cache/keyid/{KeyID}
    intent: Get a PO distribution line by KeyID
    question: How do I fetch a purchase order distribution line by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_distributions/cache/natural/{POCo,PO,POItem,POItemLine}
    intent: Get a PO distribution line by PO natural key
    question: Can I fetch a purchase order distribution line by its PO company, PO, item and line?
  phrasing_ops: 6
  slug: trimble-purchase-order-distributions-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Purchase Order Headers API from Trimble — 8 operation(s) for purchase order headers.
  name: Trimble Purchase Order Headers API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_headers/cache
    intent: List cached purchase order headers
    question: Which purchase order headers are in the cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_headers/cache/search/search
    intent: Search cached purchase order headers
    question: How do I search cached PO headers by PO number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_headers/cache/{ryvitId_value}
    intent: Get a cached PO header by Ryvit ID
    question: How do I fetch one cached purchase order header by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_headers/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached PO header by Ryvit ID path
    question: Is there a Ryvit ID path to fetch one cached PO header?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_headers/cache/keyid/{KeyID}
    intent: Get a purchase order header by cache key
    question: Can I fetch a purchase order header when I have its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_headers/cache/natural/{POCo,PO}
    intent: Get a purchase order header by PO number
    question: Can I look up a purchase order header by its PO number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_headers/actions/refresh_cache
    intent: Refresh the PO header cache
    question: How do I force a refresh of the cached purchase order headers?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_headers/actions/refresh_many
    intent: Refresh many PO headers in bulk
    question: Can I refresh several purchase order headers in one call?
  phrasing_ops: 8
  slug: trimble-purchase-order-headers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Purchase Order Line Items API from Trimble — 8 operation(s) for purchase order line items.
  name: Trimble Purchase Order Line Items API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_lines/cache
    intent: List cached purchase order line items
    question: How do I pull all purchase order line items from the Vista PO cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_lines/cache/search/search
    intent: Search purchase order line items in the cache
    question: Can I search cached Vista purchase order lines modified since a date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_lines/cache/{ryvitId_value}
    intent: Get a cached PO line item by Ryvit ID
    question: How do I fetch one PO line item from the cache using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_lines/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached PO line item by Ryvit ID (alternative path)
    question: Is there another path to fetch a PO line item by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_lines/cache/keyid/{KeyID}
    intent: Get one cached purchase order line item
    question: Can I fetch a single cached PO line by its key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/po_lines/cache/natural/{POCo,PO,POItem}
    intent: Get a cached PO line item by PO number and item
    question: How do I fetch a PO line item by its PO number and item number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_lines/actions/refresh_cache
    intent: Refresh the PO line item cache
    question: How do I force a refresh of the cached PO line items?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/po_lines/actions/refresh_many
    intent: Refresh many PO line items in bulk
    question: How do I refresh a batch of PO line items at once?
  phrasing_ops: 8
  slug: trimble-purchase-order-line-items-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Purchase Orders API from Trimble — 8 operation(s) for purchase orders.
  name: Trimble Purchase Orders API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/purchase_orders/cache
    intent: List cached purchase orders
    question: How do I pull all purchase orders from the Vista PO cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/purchase_orders/cache/search/search
    intent: Search cached purchase orders
    question: Can I search cached purchase orders by PO number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/purchase_orders/cache/{ryvitId_value}
    intent: Get a cached purchase order by Ryvit ID
    question: How do I fetch one cached purchase order by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/purchase_orders/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached purchase order by Ryvit ID (alternate path)
    question: Is there another path to fetch a cached purchase order by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/purchase_orders/cache/keyid/{KeyID}
    intent: Get one purchase order from the deprecated cache
    question: How do I read one Vista purchase order record through the older PO cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/purchase_orders/cache/natural/{POCo,PO}
    intent: Get a cached purchase order by PO number
    question: How do I fetch a cached purchase order by its PO number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/purchase_orders/actions/refresh_cache
    intent: Refresh the purchase order cache
    question: How do I force a refresh of the cached purchase orders?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/purchase_orders/actions/refresh_many
    intent: Refresh many cached purchase orders
    question: Can I refresh several cached purchase orders in one request?
  phrasing_ops: 8
  slug: trimble-purchase-orders-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Quote Price Overrides API from Trimble — 8 operation(s) for quote price overrides.
  name: Trimble Quote Price Overrides API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/quote_prc_override/cache
    intent: List quote price overrides
    question: What price overrides are set for a customer's quotes?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/quote_prc_override/cache/search/search
    intent: Search quote price overrides
    question: How do I find quote price overrides matching certain filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/quote_prc_override/cache/{ryvitId_value}
    intent: Get a quote price override by Ryvit ID
    question: How do I look up one quote price override by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/quote_prc_override/cache/__ryvitId/{ryvitId_value}
    intent: Get a quote price override by Ryvit ID path
    question: Is there a Ryvit ID path for fetching one quote price override?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/quote_prc_override/cache/keyid/{KeyID}
    intent: Get a cached quote price override by KeyID
    question: Can I read one cached quote price override using its cache KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/quote_prc_override/cache/natural/{MSCo,Quote,Seq}
    intent: Get a cached quote price override by company, quote and seq
    question: Can I look up a cached price override by its company, quote and sequence number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/quote_prc_override/actions/add
    intent: Add a quote price override
    question: How do I override the unit price for a location group on a quote?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/quote_prc_override/actions/change
    intent: Change a quote price override
    question: Can I change the rate on an existing quote price override?
  phrasing_ops: 8
  slug: trimble-quote-price-overrides-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Quotes API from Trimble — 10 operation(s) for quotes.
  name: Trimble Quotes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/quotes/cache
    intent: List cached quotes for a subscriber
    question: How do I pull all cached quotes for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/quotes/cache/search/search
    intent: Search cached quotes
    question: How do I find cached quotes matching filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/quotes/cache/{ryvitId_value}
    intent: Get a cached quote by Ryvit ID
    question: How do I fetch one cached quote by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/quotes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached quote by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a cached quote?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/quotes/cache/keyid/{KeyID}
    intent: Get a cached Vista quote
    question: Can I fetch one Vista quote from the cache by its key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/quotes/cache/natural/{MSCo,Quote}
    intent: Get a cached quote by natural key
    question: How do I fetch a cached quote by its natural key (MSCo, Quote)?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/quotes/actions/add
    intent: Add a new quote
    question: How do I add a new quote for a customer?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/quotes/actions/add_detail
    intent: Add a detail to a quote
    question: How do I add a material detail to an existing quote?
  phrasing_ops: 10
  slug: trimble-quotes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Race Codes API from Trimble — 6 operation(s) for race codes.
  name: Trimble Race Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/race_codes/cache
    intent: List cached PR race codes
    question: Which Vista PR race codes are in my cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/race_codes/cache/search/search
    intent: Search cached PR race codes
    question: How do I search my cached Vista PR race codes?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/race_codes/cache/{ryvitId_value}
    intent: Get a cached PR race code by ID
    question: Can I fetch one cached race code by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/race_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached PR race code by __ryvitId
    question: Is there a way to fetch a cached race code using its __ryvitId?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/race_codes/cache/keyid/{KeyID}
    intent: Get a Vista Payroll race code by key ID
    question: How do I get a race code from Vista Payroll by its internal key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/race_codes/cache/natural/{PRCo,Race}
    intent: Get a Vista Payroll race code by project and race
    question: What does Vista Payroll charge a project's race code for a payroll?
  phrasing_ops: 6
  slug: trimble-race-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: List rate sheets
  name: Trimble Rate Sheets API
  phrasing_intents:
  - id: GetRateSheets
    intent: List rate sheets
    question: Which rate sheets are available for pricing?
  - id: PostRateSheet
    intent: Create a rate sheet
    question: How do I create a new rate sheet for pricing?
  - id: GetRateSheet
    intent: Get a rate sheet
    question: What are the details of one rate sheet?
  - id: PutRateSheet
    intent: Update a rate sheet
    question: How do I change the factor on an existing rate sheet?
  - id: DeleteRateSheet
    intent: Delete a rate sheet
    question: How do I delete a rate sheet?
  phrasing_ops: 5
  slug: trimble-ratesheets-api
- baseURL: https://app.connect.trimble.com/v1/issues
  baseurl_source: declared
  description: The Reactions API from Trimble — 2 operation(s) for reactions.
  name: Trimble Reactions API
  phrasing_intents:
  - id: listReactions
    intent: List emoji reactions on an issue
    question: What emoji reactions have been left on an issue?
  - id: addReaction
    intent: React to an issue with an emoji
    question: How do I react to an issue with an emoji?
  - id: deleteReaction
    intent: Remove a reaction from an issue
    question: How do I take back a reaction I posted on an issue?
  phrasing_ops: 3
  slug: trimble-reactions-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Receipt Batch Entries API from Trimble — 7 operation(s) for receipt batch entries.
  name: Trimble Receipt Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_bat_entries/cache
    intent: List PO receipt batch entries from the cache
    question: Which PO receipt batch entries have been received for a vendor this month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_bat_entries/cache/search/search
    intent: Search cached PO receipt batch entries
    question: Can I search PO receipt batch entries by PO number or date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_bat_entries/cache/{ryvitId_value}
    intent: Get a cached PO receipt batch entry by Ryvit ID
    question: How do I look up one PO receipt batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_bat_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a receipt batch entry from the cache
    question: How do I read one PO receipt batch entry out of the cache by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_bat_entries/cache/keyid/{KeyID}
    intent: Get a receipt batch entry from the cache by KeyID
    question: Can I fetch a PO receipt batch entry from the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_bat_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a cached PO receipt batch entry by natural key
    question: Can I fetch a PO receipt batch entry using its company, month, batch and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_bat_entries/actions/add
    intent: Add a receipt batch entry to a PO batch
    question: How do I record the receipt of a purchase order line item in Vista PO?
  phrasing_ops: 7
  slug: trimble-receipt-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Receipt Batches API from Trimble — 10 operation(s) for receipt batches.
  name: Trimble Receipt Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_batches/cache
    intent: List cached PO receipt batches
    question: Which PO receipt batches are in the cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_batches/cache/search/search
    intent: Search cached PO receipt batches
    question: Can I search cached PO receipt batches by filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_batches/cache/{ryvitId_value}
    intent: Get a cached PO receipt batch by Ryvit ID
    question: How do I fetch one PO receipt batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached PO receipt batch by Ryvit ID
    question: Can I fetch a cached receipt batch using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_batches/cache/keyid/{KeyID}
    intent: Get a PO receipt batch by its cache key
    question: How do I fetch one PO receipt batch by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a PO receipt batch by company, month and batch
    question: How do I find a purchase order receipt batch by company, month and batch number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_batches/actions/add
    intent: Add a PO receipt batch
    question: How do I add a new PO receipt batch for a company and month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/receipt_batches/actions/cancel
    intent: Cancel a PO receipt batch
    question: Can I cancel a PO receipt batch that's still locked?
  phrasing_ops: 10
  slug: trimble-receipt-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Receipts API from Trimble — 6 operation(s) for receipts.
  name: Trimble Receipts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipts/cache
    intent: List cached PO receipts
    question: Which purchase order receipts have been received for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/receipts/cache/search/search
    intent: Search cached PO receipts
    question: How do I find PO receipts received in a date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipts/cache/{ryvitId_value}
    intent: Get a cached PO receipt by Ryvit ID
    question: How do I fetch one PO receipt from the cache using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipts/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached PO receipt by Ryvit ID (alternate path)
    question: Is there another path to fetch a cached receipt by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipts/cache/keyid/{KeyID}
    intent: Get a cached receipt
    question: Can I fetch a cached purchase order receipt by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/receipts/cache/natural/{POCo,Mth,POTrans,PO,POItem}
    intent: Get a cached PO receipt by PO key
    question: How do I fetch a cached PO receipt using its PO company, month, transaction, PO and item?
  phrasing_ops: 6
  slug: trimble-receipts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Receivable Types API from Trimble — 6 operation(s) for receivable types.
  name: Trimble Receivable Types API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/receivable_types/cache
    intent: List receivable types from the cache
    question: Which receivable types are set up in my Vista AR cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/receivable_types/cache/search/search
    intent: Search receivable types in the cache
    question: How do I find receivable types matching a name or code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/receivable_types/cache/{ryvitId_value}
    intent: Get a receivable type by its cache ID
    question: What are the details of one receivable type in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/receivable_types/cache/__ryvitId/{ryvitId_value}
    intent: Get a receivable type by its cache ID (legacy path)
    question: Is there an older path that fetches a receivable type by cache ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/receivable_types/cache/keyid/{KeyID}
    intent: Get a cached receivable type by KeyID
    question: How do I read a single receivable type from the Vista AR cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/receivable_types/cache/natural/{ARCo,RecType}
    intent: Get a receivable type by ARCo and RecType
    question: How do I fetch a receivable type using its natural key of ARCo and RecType?
  phrasing_ops: 6
  slug: trimble-receivable-types-api
- baseURL: https://tmm-api-local.fieldsystems.trimble.com:9638
  baseurl_source: declared
  description: The Receiver API from Trimble — 1 operation(s) for receiver.
  name: Trimble Receiver API
  phrasing_intents:
  - id: ReceiverInfoController_GetReceiverInfoAsync
    intent: Get the receiver's current information
    question: What is the current status of my receiver?
  - id: ReceiverInfoController_SetReceiverConnectionAsync
    intent: Set receiver connection parameters
    question: How do I change the receiver's connection settings?
  phrasing_ops: 2
  slug: trimble-receiver-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: Regions discovery
  name: Trimble Regions API
  phrasing_intents:
  - id: GetAvailableRegionsV21
    intent: List available regions (v2.1)
    question: Which regions are available in the v2.1 API?
  - id: GetAvailableRegions
    intent: List available regions (v1)
    question: Which regions are available in the v1 API?
  phrasing_ops: 2
  slug: trimble-regions-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Related Topics
  name: Trimble Related Topics (BCF 2.1) API
  phrasing_intents:
  - id: ListAllRelatedTopics
    intent: List topics a topic is related to
    question: Which topics are related to a given topic in a BCF 2.1 project?
  - id: UpdateRelatedTopics
    intent: Update related topics on a BCF topic
    question: How do I set the related topics on a BCF issue?
  phrasing_ops: 2
  slug: trimble-related-topics-bcf-2-1-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Related Topics
  name: Trimble Related Topics (BCF 3.0) API
  phrasing_intents:
  - id: getBcf30ProjectsByProjectIdTopicsByTopicIdRelatedTopics
    intent: List topics a topic is related to
    question: Which topics are linked to a given topic in a BCF 3.0 project?
  - id: putBcf30ProjectsByProjectIdTopicsByTopicIdRelatedTopics
    intent: Set a topic's related topics
    question: How do I replace the list of topics a topic is related to?
  phrasing_ops: 2
  slug: trimble-related-topics-bcf-3-0-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Release Retainage Batch Entry API from Trimble — 6 operation(s) for release retainage batch entry.
  name: Trimble Release Retainage Batch Entry API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_ret_bat_entries/cache
    intent: List release retainage batch entries
    question: Which retainage batch entries have been released for a vendor's invoice batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_ret_bat_entries/cache/search/search
    intent: Search release retainage batch entries
    question: Which vendor retainage batches were released in a given period?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_ret_bat_entries/cache/{ryvitId_value}
    intent: Get a release retainage batch entry
    question: What are the details of one release retainage batch entry?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_ret_bat_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a release retainage batch entry by direct ID
    question: Can I fetch one release retainage batch entry by its RYVIT ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_ret_bat_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a retainage batch entry by its natural key
    question: How do I look up a cached release retainage batch entry by company, month, batch ID and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_ret_bat_entries/actions/add
    intent: Add a release retainage entry to a batch
    question: How do I release withheld retainage on an AP transaction line by adding it to a batch?
  phrasing_ops: 6
  slug: trimble-release-retainage-batch-entry-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Release Retainage Batches API from Trimble — 8 operation(s) for release retainage batches.
  name: Trimble Release Retainage Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_retainage_batch/cache
    intent: List release retainage batches
    question: Which retainage batches have been released to accounts payable?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_retainage_batch/cache/search/search
    intent: Search release retainage batches
    question: Can I search release retainage batches by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_retainage_batch/cache/{ryvitId_value}
    intent: Get a release retainage batch by ID
    question: How do I fetch one release retainage batch by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_retainage_batch/cache/__ryvitId/{ryvitId_value}
    intent: Get a release retainage batch by its Ryvit ID
    question: Can I fetch a release retainage batch using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_retainage_batch/cache/keyid/{KeyID}
    intent: Get a release retainage batch by cache key
    question: How do I read one AP release retainage batch from the cache using its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_retainage_batch/cache/natural/{Co,Mth,BatchId}
    intent: Get a release retainage batch by company, month and batch id
    question: Can I look up a vendor retainage hold batch by company and month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_retainage_batch/actions/post
    intent: Post a release retainage batch
    question: How do I post a release retainage batch to accounts payable?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/rel_retainage_batch/actions/upsert
    intent: Upsert a release retainage batch
    question: Can I create or update a release retainage batch by company and month?
  phrasing_ops: 8
  slug: trimble-release-retainage-batches-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to Releases TC supports max length of 255 characters for release names. Names are validated according to OS supported rules, so ones that contain non-printable ascii or with special meani
  name: Trimble Releases API
  phrasing_intents:
  - id: ListallReleases
    intent: List a project's releases
    question: What releases exist for a project?
  - id: CreateaNewRelease
    intent: Create a release
    question: How do I create a new release for a project?
  - id: Downloadfilesinrelease
    intent: Download files in a release
    question: How do I download the files attached to a release?
  - id: GetReleaseDetails
    intent: Get a release's details
    question: What are the details of a release?
  - id: EditRelease
    intent: Update or send an existing release
    question: How do I change the recipients of a release I already created?
  - id: DeleteRelease
    intent: Delete a release
    question: How do I delete a release?
  - id: Listallfiles
    intent: List files in a release
    question: Which files are in a release?
  - id: Addfiles
    intent: Add files to a release
    question: How do I attach files to a release?
  phrasing_ops: 9
  slug: trimble-releases-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Report Categories API from Trimble — 6 operation(s) for report categories.
  name: Trimble Report Categories API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/report_categories/cache
    intent: List report categories from the cache
    question: What report categories are in the Vista GL cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/report_categories/cache/search/search
    intent: Search report categories in the cache
    question: How do I find report categories matching a filter in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/report_categories/cache/{ryvitId_value}
    intent: Get a report category by Ryvit ID
    question: How do I fetch one report category using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/report_categories/cache/__ryvitId/{ryvitId_value}
    intent: Get a report category by Ryvit ID (alternate path)
    question: Is there another path to fetch a report category by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/report_categories/cache/keyid/{KeyID}
    intent: Get a cached report category by key
    question: Can I read one Vista GL report category from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/report_categories/cache/natural/{MajorCategory}
    intent: Get a report category by major category name
    question: How do I fetch a report category by its major category name?
  phrasing_ops: 6
  slug: trimble-report-categories-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The TruckMate Reports API allows for retrieval and generation of Crystal and Zebra reports that are configured in TruckMate. Report parameters can be included when the API is used for report generatio
  name: Trimble Reports API
  phrasing_intents:
  - id: GetReports
    intent: List reports
    question: Which reports are available to run in TruckMate Crystal?
  - id: GetReport
    intent: Get a report
    question: How do I fetch the data for one report?
  phrasing_ops: 2
  slug: trimble-reports-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Request for Information API from Trimble — 6 operation(s) for request for information.
  name: Trimble Request for Information API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/request_for_info/cache
    intent: List cached RFIs for a subscriber
    question: Which RFIs have been cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/request_for_info/cache/search/search
    intent: Search cached RFIs
    question: How do I search cached RFIs by type or status?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/request_for_info/cache/{ryvitId_value}
    intent: Get a cached RFI by Ryvit ID
    question: Can I fetch one cached RFI by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/request_for_info/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached RFI by Ryvit ID path
    question: Is there a Ryvit ID path for fetching a cached RFI?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/request_for_info/cache/keyid/{KeyID}
    intent: Get a cached request for information
    question: How do I fetch a cached request for information by its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/request_for_info/cache/natural/{PMCo,Project,RFIType,RFI}
    intent: Get a cached RFI by natural key
    question: Can I fetch a cached RFI using its natural key?
  phrasing_ops: 6
  slug: trimble-request-for-information-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Resource Benefits API from Trimble — 8 operation(s) for resource benefits.
  name: Trimble Resource Benefits API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_benefits/cache
    intent: List cached resource benefit records
    question: How do I pull all resource benefit records for a subscriber from the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_benefits/cache/search/search
    intent: Search cached resource benefit records
    question: How do I search cached resource benefit records with filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_benefits/cache/{ryvitId_value}
    intent: Get a cached resource benefit record
    question: How do I fetch one cached resource benefit record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_benefits/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached resource benefit record by Ryvit ID
    question: How do I fetch a cached resource benefit record using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_benefits/cache/keyid/{KeyID}
    intent: Get one benefits record by cache key
    question: Can I read a single resource benefits record from the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_benefits/cache/natural/{HRCo,HRRef,BenefitCode,DependentSeq}
    intent: Get one benefits record by natural key
    question: Can I fetch a benefits record from the cache with its company, employee, benefit and dependent sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_benefits/actions/add
    intent: Add a resource benefit record
    question: How do I add a new resource benefit record for an employee?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_benefits/actions/change
    intent: Change an existing resource benefit record
    question: How do I update an existing resource benefit record?
  phrasing_ops: 8
  slug: trimble-resource-benefits-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Resource Contacts API from Trimble — 8 operation(s) for resource contacts.
  name: Trimble Resource Contacts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_contacts/cache
    intent: List cached resource contacts
    question: Which resource contacts are stored in the Vista HR cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_contacts/cache/search/search
    intent: Search cached resource contacts
    question: How do I find resource contacts matching a name or phone number in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_contacts/cache/{ryvitId_value}
    intent: Get a cached resource contact by Ryvit ID
    question: How do I fetch one resource contact from the cache using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_contacts/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached resource contact by Ryvit ID path
    question: Is there a path that fetches a resource contact using only its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_contacts/cache/keyid/{KeyID}
    intent: Get an employee resource contact by key
    question: Can I look up one employee record by its cached key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_contacts/cache/natural/{HRCo,HRRef,Seq}
    intent: Get an employee resource contact by natural key
    question: Can I fetch a resource contact with its HR company, reference and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_contacts/actions/add
    intent: Add a resource contact
    question: How do I add a new resource contact to Vista HR?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_contacts/actions/change
    intent: Update a resource contact
    question: How do I change an existing resource contact's phone number?
  phrasing_ops: 8
  slug: trimble-resource-contacts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Resource Dependents API from Trimble — 8 operation(s) for resource dependents.
  name: Trimble Resource Dependents API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_dependents/cache
    intent: List cached dependents
    question: How do I pull all dependents from the Vista HR cache for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_dependents/cache/search/search
    intent: Search cached employee dependents data
    question: How do I find benefit dependents on a Vista Human Resources account?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_dependents/cache/{ryvitId_value}
    intent: Get a cached dependent by Ryvit ID
    question: How do I fetch one cached dependent by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_dependents/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached dependent by Ryvit ID (legacy path)
    question: Is there an older path that fetches a cached dependent by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_dependents/cache/keyid/{KeyID}
    intent: Get a cached dependents object by KeyID
    question: How do I read one employee dependency from the cache by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_dependents/cache/natural/{HRCo,HRRef,Seq}
    intent: Get a cached dependents object by natural key
    question: How do I fetch one dependents record using the natural key (HRCo, HRRef, Seq)?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_dependents/actions/add
    intent: Add a dependent
    question: How do I add a new dependent to Vista HR?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_dependents/actions/change
    intent: Update a dependent
    question: How do I update an existing dependent's address or phone?
  phrasing_ops: 8
  slug: trimble-resource-dependents-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Resource Employment History API from Trimble — 8 operation(s) for resource employment history.
  name: Trimble Resource Employment History API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_emp_history/cache
    intent: List cached resource employment history
    question: How do I pull all resource employment history records from the cache for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_emp_history/cache/search/search
    intent: Search cached resource employment history
    question: Can I search cached employment history records by filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_emp_history/cache/{ryvitId_value}
    intent: Get one cached employment history record
    question: How do I fetch a single resource employment history record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_emp_history/cache/__ryvitId/{ryvitId_value}
    intent: Get one cached employment history record by Ryvit ID
    question: Can I fetch a resource employment history record using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_emp_history/cache/keyid/{KeyID}
    intent: Get a cached HR employment history record
    question: Can I read an employee's job history from the HR cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_emp_history/cache/natural/{HRCo,HRRef,Seq}
    intent: Look up an HR employment history record
    question: How do I pull an employee's job history by natural key?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_emp_history/actions/add
    intent: Add a resource employment history record
    question: How do I add a new employment history record for a resource?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_emp_history/actions/change
    intent: Change an existing employment history record
    question: How do I change an existing resource employment history record?
  phrasing_ops: 8
  slug: trimble-resource-employment-history-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Resource Master API from Trimble — 8 operation(s) for resource master.
  name: Trimble Resource Master API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resources/cache
    intent: List cached Resource Master records
    question: How do I pull all Resource Master records from the Vista HR cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resources/cache/search/search
    intent: Search Resource Master objects in the HR cache
    question: How do I search the Vista HR Resource Master cache for changed records?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resources/cache/{ryvitId_value}
    intent: Get a cached Resource Master record by ID
    question: How do I read one Resource Master record from the cache by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resources/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached Resource Master record by Ryvit ID
    question: Is there a path to fetch a Resource Master record using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resources/cache/keyid/{KeyID}
    intent: Get an HR Resource Master object from the cache
    question: How do I fetch a single Vista HR Resource Master object by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resources/cache/natural/{HRCo,HRRef}
    intent: Get an HR Resource Master object by natural key
    question: How do I look up a Vista HR Resource Master record by HRCo and HRRef?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resources/actions/add
    intent: Add a Resource Master record
    question: How do I add a new employee record to the Resource Master?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resources/actions/update
    intent: Update a Resource Master record
    question: How do I change an existing employee record in the Resource Master?
  phrasing_ops: 8
  slug: trimble-resource-master-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Resource Scheduling API from Trimble — 6 operation(s) for resource scheduling.
  name: Trimble Resource Scheduling API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_scheduling/cache
    intent: List cached resource scheduling records
    question: What resource scheduling records are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_scheduling/cache/search/search
    intent: Search cached resource scheduling records
    question: How do I search cached resource scheduling records for a date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_scheduling/cache/{ryvitId_value}
    intent: Get one cached resource scheduling record
    question: How do I fetch a single cached resource scheduling record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_scheduling/cache/__ryvitId/{ryvitId_value}
    intent: Get a resource scheduling record by Ryvit ID
    question: Can I fetch a resource scheduling record using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_scheduling/cache/keyid/{KeyID}
    intent: Get one cached resource scheduling object
    question: Can I fetch a single resource scheduling record from the cache by its key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_scheduling/cache/natural/{HRCo,HRRef,Date,Seq}
    intent: Get a resource scheduling record by natural key
    question: Can I fetch a resource scheduling record using its natural key components?
  phrasing_ops: 6
  slug: trimble-resource-scheduling-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Resource Skills API from Trimble — 6 operation(s) for resource skills.
  name: Trimble Resource Skills API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_skills/cache
    intent: List cached resource skills
    question: What skills are stored in the Vista HR skills cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_skills/cache/search/search
    intent: Search cached resource skills
    question: How do I find a skill in the resource skills cache by name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_skills/cache/{ryvitId_value}
    intent: Get a cached resource skill by ID
    question: How do I fetch one skill from the cache using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_skills/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached skill by Ryvit ID path
    question: Is there a path that fetches a skill by Ryvit ID with a double underscore?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_skills/cache/keyid/{KeyID}
    intent: Get a cached skill by KeyID
    question: How do I fetch a skill by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_skills/cache/natural/{HRCo,HRRef,Code}
    intent: Get a cached skill by natural key
    question: How do I fetch a skill using its natural key of HRCo, HRRef and Code?
  phrasing_ops: 6
  slug: trimble-resource-skills-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Resource Training API from Trimble — 6 operation(s) for resource training.
  name: Trimble Resource Training API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_training/cache
    intent: List cached resource training records
    question: What training records are cached for a Vista HR subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_training/cache/search/search
    intent: Search cached resource training records
    question: How do I search cached training records for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_training/cache/{ryvitId_value}
    intent: Get a cached resource training record
    question: How do I fetch one cached training record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_training/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached resource training record by Ryvit ID
    question: Can I fetch a cached training record using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_training/cache/keyid/{KeyID}
    intent: Get a cached training record by key ID
    question: How do I read a Vista human resource training record from the cache by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hr/2/data/resource_training/cache/natural/{HRCo,HRRef,Seq}
    intent: Get a cached training record by company, HR ref and sequence
    question: How do I read a Vista HR training record from the cache using its company, HR reference and sequence number?
  phrasing_ops: 6
  slug: trimble-resource-training-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Revenue Breakdown Codes API from Trimble — 6 operation(s) for revenue breakdown codes.
  name: Trimble Revenue Breakdown Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_breakdown_codes/cache
    intent: List revenue breakdown codes
    question: What revenue breakdown codes are set up for a customer?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_breakdown_codes/cache/search/search
    intent: Search revenue breakdown codes
    question: How do I find revenue breakdown codes matching a group and code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_breakdown_codes/cache/{ryvitId_value}
    intent: Get a revenue breakdown code by ID
    question: How do I look up a revenue breakdown code by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_breakdown_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a revenue breakdown code by ID (legacy path)
    question: Is there an older path that fetches a revenue breakdown code by ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_breakdown_codes/cache/keyid/{KeyID}
    intent: Get a cached revenue breakdown code by KeyID
    question: Can I fetch a cached revenue breakdown code when I only have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_breakdown_codes/cache/natural/{EMGroup,RevBdownCode}
    intent: Get a revenue breakdown code by EM group and code
    question: How do I fetch a revenue breakdown code by EM group and revenue code?
  phrasing_ops: 6
  slug: trimble-revenue-breakdown-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Revenue Codes API from Trimble — 6 operation(s) for revenue codes.
  name: Trimble Revenue Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_codes/cache
    intent: List cached revenue codes
    question: What revenue codes are in the Vista EM cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_codes/cache/search/search
    intent: Search cached revenue codes
    question: How do I find revenue codes that match a group and code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_codes/cache/{ryvitId_value}
    intent: Get a cached revenue code by ID
    question: Can I fetch one revenue code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached revenue code by Ryvit ID
    question: Is there a Ryvit ID path to fetch a revenue code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_codes/cache/keyid/{KeyID}
    intent: Get one cached revenue code by KeyID
    question: Can I read a single revenue code object by its key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_codes/cache/natural/{EMGroup,RevCode}
    intent: Get a cached revenue code by EM group and code
    question: Can I fetch a revenue code by its EM group and revenue code?
  phrasing_ops: 6
  slug: trimble-revenue-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Revenue Projection Batches API from Trimble — 9 operation(s) for revenue projection batches.
  name: Trimble Revenue Projection Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_batches/cache
    intent: List revenue projection batches
    question: Which revenue projection batches exist for a contract?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_batches/cache/search/search
    intent: Search revenue projection batches
    question: How do I search JC revenue projection batches by contract?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_batches/cache/{ryvitId_value}
    intent: Get a revenue projection batch by ID
    question: How do I fetch one revenue projection batch by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a revenue projection batch by record key
    question: How do I fetch a revenue projection batch by its record key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_batches/cache/keyid/{KeyID}
    intent: Get a revenue projection batch by cache key ID
    question: How do I fetch a Vista JC revenue projection batch when I have its cache key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a revenue projection batch by company, month and batch
    question: How do I look up a Vista JC revenue projection batch using the natural key of company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_batches/actions/add
    intent: Create a revenue projection batch
    question: How do I create a new JC revenue projection batch for a contract?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_batches/actions/calculate_projections
    intent: Calculate projections for a revenue batch
    question: How do I run the revenue calculation on an open revenue projection batch?
  phrasing_ops: 9
  slug: trimble-revenue-projection-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Revenue Projection Entries API from Trimble — 7 operation(s) for revenue projection entries.
  name: Trimble Revenue Projection Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_bat_entries/cache
    intent: List revenue projection batch entries
    question: What revenue projection batch entries exist for a customer?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_bat_entries/cache/search/search
    intent: Search revenue projection batch entries
    question: How do I find revenue projection batch entries matching a contract and item?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_bat_entries/cache/{ryvitId_value}
    intent: Get a revenue projection batch entry by ID
    question: How do I fetch one revenue projection batch entry by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_bat_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a revenue projection batch entry by its record ID
    question: Can I fetch a revenue projection batch entry using its record ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_bat_entries/cache/keyid/{KeyID}
    intent: Get a cached revenue projection entry by KeyID
    question: Can I pull a single cached revenue projection entry using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_bat_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a revenue projection batch entry by natural key
    question: How do I fetch a revenue projection batch entry by company, month, batch and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/rev_proj_bat_entries/actions/change
    intent: Plug revenue projection units or dollars
    question: How do I plug projected units or dollars onto a revenue projection batch line?
  phrasing_ops: 7
  slug: trimble-revenue-projection-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Revenue Rates By Category API from Trimble — 6 operation(s) for revenue rates by category.
  name: Trimble Revenue Rates By Category API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_category_rates/cache
    intent: List cached revenue rates by category
    question: What revenue rates by category are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_category_rates/cache/search/search
    intent: Search cached revenue rates by category
    question: How do I search cached revenue rates by category for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_category_rates/cache/{ryvitId_value}
    intent: Get a cached revenue rate by Ryvit ID
    question: How do I fetch one cached revenue rate by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_category_rates/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached revenue rate by Ryvit ID (legacy path)
    question: Is there an older path to fetch a revenue rate by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_category_rates/cache/keyid/{KeyID}
    intent: Look up a revenue rate by cache key
    question: How do I read one revenue rates by category record from the cache using its key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_category_rates/cache/natural/{EMCo,Category,RevCode,EMGroup}
    intent: Look up a revenue rate by category, business and group
    question: How do I get revenue rates for a category, business and group?
  phrasing_ops: 6
  slug: trimble-revenue-rates-by-category-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Revenue Rates By Equipment API from Trimble — 6 operation(s) for revenue rates by equipment.
  name: Trimble Revenue Rates By Equipment API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_equipment_rates/cache
    intent: List revenue rates by equipment
    question: What revenue rates by equipment are set up for a customer?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_equipment_rates/cache/search/search
    intent: Search equipment rates
    question: How do I find equipment rates for a specific equipment type?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_equipment_rates/cache/{ryvitId_value}
    intent: Get an equipment rate by Ryvit ID
    question: How do I look up one equipment rate by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_equipment_rates/cache/__ryvitId/{ryvitId_value}
    intent: Get an equipment rate by Ryvit ID via the __ryvitId path
    question: Is there a special Ryvit ID path for equipment rates?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_equipment_rates/cache/keyid/{KeyID}
    intent: Get a revenue rate by cache key
    question: Can I fetch one equipment revenue rate by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_equipment_rates/cache/natural/{EMCo,Equipment,RevCode,EMGroup}
    intent: Get a revenue rate by equipment and revenue code
    question: Can I find equipment revenue rates for one equipment type and revenue code?
  phrasing_ops: 6
  slug: trimble-revenue-rates-by-equipment-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Revenue Template API from Trimble — 6 operation(s) for revenue template.
  name: Trimble Revenue Template API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_templates/cache
    intent: List cached revenue templates
    question: Which revenue templates are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_templates/cache/search/search
    intent: Search cached revenue templates
    question: Can I search cached revenue templates by key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_templates/cache/{ryvitId_value}
    intent: Get a cached revenue template by ID
    question: How do I fetch one cached revenue template by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_templates/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached revenue template by key
    question: Can I fetch a cached revenue template using its key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_templates/cache/keyid/{KeyID}
    intent: Get a revenue template by key ID
    question: How do I read one revenue template from the cache using its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/rev_templates/cache/natural/{EMCo,RevTemplate}
    intent: Get a revenue template by EMCo and template name
    question: Can I fetch a revenue template by its EMCo and template name?
  phrasing_ops: 6
  slug: trimble-revenue-template-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Reviewer Groups API from Trimble — 6 operation(s) for reviewer groups.
  name: Trimble Reviewer Groups API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewer_groups/cache
    intent: List cached reviewer groups
    question: Which reviewer groups are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewer_groups/cache/search/search
    intent: Search cached reviewer groups
    question: How do I search cached reviewer groups by name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewer_groups/cache/{ryvitId_value}
    intent: Get a cached reviewer group by Ryvit ID
    question: Can I fetch one cached reviewer group by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewer_groups/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached reviewer group by Ryvit ID (legacy path)
    question: Is there an older path to fetch a cached reviewer group by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewer_groups/cache/keyid/{KeyID}
    intent: Get a reviewer group by cache key
    question: Can I look up a reviewer group by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewer_groups/cache/natural/{ReviewerGroup}
    intent: Get a reviewer group by natural name
    question: Can I look up a reviewer group by its natural name?
  phrasing_ops: 6
  slug: trimble-reviewer-groups-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Reviewers API from Trimble — 6 operation(s) for reviewers.
  name: Trimble Reviewers API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewers/cache
    intent: List cached reviewers
    question: Which reviewers are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewers/cache/search/search
    intent: Search cached reviewers
    question: How do I search cached reviewers by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewers/cache/{ryvitId_value}
    intent: Get a cached reviewer by ID
    question: How do I fetch one cached reviewer by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewers/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached reviewer by key
    question: Can I fetch a cached reviewer using its key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewers/cache/keyid/{KeyID}
    intent: Get a cached Vista reviewer by key ID
    question: How do I read one cached reviewer entry when I know its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reviewers/cache/natural/{Reviewer}
    intent: Get a cached reviewer by its Reviewer name
    question: Can I look up a cached Vista HQ reviewer by the Reviewer value from its natural key?
  phrasing_ops: 6
  slug: trimble-reviewers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Roles API from Trimble — 6 operation(s) for roles.
  name: Trimble Roles API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/roles/cache
    intent: List cached roles for a subscriber
    question: What roles are cached for my Vista subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/roles/cache/search/search
    intent: Search cached roles
    question: How do I search cached roles by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/roles/cache/{ryvitId_value}
    intent: Get a cached role by Ryvit ID
    question: How do I fetch one cached role by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/roles/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached role by Ryvit ID (alternate path)
    question: Is there another path to fetch a cached role by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/roles/cache/keyid/{KeyID}
    intent: Get a cached role by KeyID
    question: How do I fetch a cached role by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/roles/cache/natural/{Role}
    intent: Get one Vista HQ role from the cache
    question: Can I look up a single Vista HQ role by its natural key?
  phrasing_ops: 6
  slug: trimble-roles-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate route information. Route information can be viewed in the TruckMate Crossdock traffic lanes application.
  name: Trimble Routes API
  phrasing_intents:
  - id: GetRoutes
    intent: List route information records
    question: Which route information records exist in Crossdock traffic lanes?
  - id: GetRoute
    intent: Get a route
    question: What are the details of one route?
  - id: RoutesGetRouteZones
    intent: List zones on a route
    question: Which zones are on a given route?
  - id: RoutesGetRouteZone
    intent: Get one zone on a route
    question: What are the details of a specific zone on a route?
  phrasing_ops: 4
  slug: trimble-routes-api
- baseURL: https://model-wf11.connect.trimble.com
  baseurl_source: declared
  description: Operations with rule-based groups.
  name: Trimble Rule-Based Groups API
  phrasing_intents:
  - id: getRuleBasedGroups
    intent: List rule-based groups in a project
    question: Which rule-based groups exist in a Trimble Connect project?
  - id: getRuleBasedGroup
    intent: Get a rule-based group
    question: How do I see the rules of one rule-based group?
  - id: getRuleBasedSubgroups
    intent: List subgroups of a rule-based group
    question: What subgroups belong to a rule-based group?
  - id: getRuleBasedSubgroup
    intent: Get a subgroup in a rule-based group
    question: What are the rules and settings of one subgroup in a rule-based group?
  phrasing_ops: 4
  slug: trimble-rule-based-groups-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to Search
  name: Trimble Search API
  phrasing_intents:
  - id: ListAllSearchResults
    intent: Search all items across projects
    question: How do I search everything in Trimble Connect?
  phrasing_ops: 1
  slug: trimble-search-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Security Groups API from Trimble — 8 operation(s) for security groups.
  name: Trimble Security Groups API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/security_groups/cache
    intent: List cached security groups
    question: Which security groups are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/va/2/data/security_groups/cache/search/search
    intent: Search cached security groups
    question: How do I search cached security groups by name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/security_groups/cache/{ryvitId_value}
    intent: Get a cached security group by ID
    question: How do I look up one cached security group by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/security_groups/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached security group by its internal ID
    question: Can I fetch a cached security group using its internal ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/security_groups/cache/keyid/{KeyID}
    intent: Get a security group by key ID
    question: Can I look up one Vista VA security group by its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/va/2/data/security_groups/cache/natural/{SecurityGroup}
    intent: Get a cached security group by its group name
    question: Can I fetch a cached Vista VA security group by its natural key, the SecurityGroup value?
  - id: POST/direct/subscribers/{subscriber_code}/vista/va/2/data/security_groups/actions/add
    intent: Create a security group
    question: How do I create a new security group?
  - id: POST/direct/subscribers/{subscriber_code}/vista/va/2/data/security_groups/actions/remove
    intent: Remove a security group
    question: How do I delete a security group?
  phrasing_ops: 8
  slug: trimble-security-groups-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Service Center API from Trimble — 6 operation(s) for service center.
  name: Trimble Service Center API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_centers/cache
    intent: List cached service centers
    question: What service centers are in the Vista SM cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_centers/cache/search/search
    intent: Search cached service centers
    question: How do I search the cached service centers for a customer?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_centers/cache/{ryvitId_value}
    intent: Get a cached service center by Ryvit ID
    question: How do I fetch one cached service center by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_centers/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached service center by Ryvit ID (alternate path)
    question: Is there another path to fetch a service center by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_centers/cache/id/{ServiceCenterID}
    intent: Get a cached service center by its ServiceCenterID
    question: How do I fetch a cached Vista SM service center when I already know its ServiceCenterID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_centers/cache/natural/{SMCo,ServiceCenter}
    intent: Get a cached service center by company and code
    question: Can I look up a cached service center using its SM company and service center code?
  phrasing_ops: 6
  slug: trimble-service-center-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate service level codes. Service level codes can be viewed and maintained in the TruckMate Codes Maintenance application.
  name: Trimble Service Levels API
  phrasing_intents:
  - id: GetServiceLevels
    intent: List freight service level codes
    question: What service level codes can I use on freight bills?
  - id: GetServiceLevel
    intent: Get a freight service level code
    question: What does one freight service level code contain?
  phrasing_ops: 2
  slug: trimble-service-levels-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Service Site API from Trimble — 6 operation(s) for service site.
  name: Trimble Service Site API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_sites/cache
    intent: List cached service sites
    question: Which service sites are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_sites/cache/search/search
    intent: Search cached service sites
    question: How do I search cached service sites by filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_sites/cache/{ryvitId_value}
    intent: Get a cached service site by Ryvit ID
    question: How do I read one cached service site by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_sites/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached service site by Ryvit ID (legacy path)
    question: Is there an older path that still finds a service site by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_sites/cache/id/{SMServiceSiteID}
    intent: Get a cached service site by SMServiceSiteID
    question: How do I look up a cached service site by its SMServiceSiteID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_sites/cache/natural/{SMCo,ServiceSite}
    intent: Get a cached service site by company and site code
    question: Can I read one cached service site using its SMCo and ServiceSite natural key?
  phrasing_ops: 6
  slug: trimble-service-site-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Service Site (Header Only) API from Trimble — 6 operation(s) for service site (header only).
  name: Trimble Service Site (Header Only) API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_site_headers/cache
    intent: List cached service site headers
    question: Which service site headers are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_site_headers/cache/search/search
    intent: Search cached service site headers
    question: How do I search cached service site headers by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_site_headers/cache/{ryvitId_value}
    intent: Get a cached service site header by Ryvit ID
    question: How do I fetch one cached service site header by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_site_headers/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached service site header by Ryvit ID (legacy path)
    question: Is there an older path that still fetches a cached service site header by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_site_headers/cache/id/{SMServiceSiteID}
    intent: Get a Vista service site header by ID
    question: Can I read the header record for a Vista service site by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/service_site_headers/cache/natural/{SMCo,ServiceSite}
    intent: Get a cached service site header by company and site
    question: How do I look up a cached service site header using its company and service site key pair?
  phrasing_ops: 6
  slug: trimble-service-site-header-only-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Serviceable Items API from Trimble — 6 operation(s) for serviceable items.
  name: Trimble Serviceable Items API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/serviceable_items/cache
    intent: List cached serviceable items
    question: Which serviceable items are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/serviceable_items/cache/search/search
    intent: Search cached serviceable items
    question: How do I search cached serviceable items by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/serviceable_items/cache/{ryvitId_value}
    intent: Get a cached serviceable item by Ryvit ID
    question: How do I read one cached serviceable item by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/serviceable_items/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached serviceable item by Ryvit ID (legacy path)
    question: Is there an older path to fetch a cached serviceable item by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/serviceable_items/cache/natural/{SMCo,ServiceSite,ServiceItem}
    intent: Load a serviceable item by natural key
    question: How do I look up a visible serviceable item's data in Vista?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/serviceable_items/cache/id/{SMServiceItemID}
    intent: Get a cached serviceable item by its SM service item ID
    question: Can I fetch a cached serviceable item using just its SMServiceItemID?
  phrasing_ops: 6
  slug: trimble-serviceable-items-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to Sharing Data
  name: Trimble Shares API
  phrasing_intents:
  - id: ListallShares
    intent: List shares I've created
    question: Which files have I shared across my projects?
  - id: CreateaNewShare
    intent: Create a share link
    question: How do I share files with a colleague by email?
  - id: GetShareDetailsWithAccessTokenUsingStoken
    intent: Get public share details with token
    question: How do I look up a public share using its token?
  - id: GetShareDetails
    intent: Get a share's details
    question: Who is a share shared with and when does it expire?
  - id: EditShare
    intent: Update a share
    question: Can I change the expiry date of an existing share?
  - id: DeleteShare
    intent: Revoke a share
    question: How do I invalidate a share link I no longer want?
  phrasing_ops: 6
  slug: trimble-shares-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate global shipping instructions. Global shipping instructions can be viewed and maintained in the TruckMate Codes Maintenance application > Shipping Instruction Definitions tab.
  name: Trimble Shipping Instructions API
  phrasing_intents:
  - id: GetShippingInstructions
    intent: List global shipping instructions
    question: What global shipping instructions are defined for my fleet?
  - id: GetShippingInstruction
    intent: Get one global shipping instruction
    question: What does a specific shipping instruction define?
  phrasing_ops: 2
  slug: trimble-shipping-instructions-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Shipping Locations API from Trimble — 6 operation(s) for shipping locations.
  name: Trimble Shipping Locations API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/shipping_locations/cache
    intent: List shipping locations from the cache
    question: Which shipping locations are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/shipping_locations/cache/search/search
    intent: Search cached shipping locations
    question: How do I search cached shipping locations by PO company and ship location?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/shipping_locations/cache/{ryvitId_value}
    intent: Get a cached shipping location by Ryvit ID
    question: How do I look up one shipping location by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/shipping_locations/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached shipping location by Ryvit ID
    question: Is there a path to fetch a shipping location by Ryvit ID with a double underscore in the path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/shipping_locations/cache/natural/{POCo,ShipLoc}
    intent: Look up a Vista PO shipping location by key
    question: Where can a Vista PO purchase order ship to?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/shipping_locations/cache/keyid/{KeyID}
    intent: Look up a Vista PO shipping location by KeyID
    question: Can I fetch a Vista PO shipping location by its KeyID?
  phrasing_ops: 6
  slug: trimble-shipping-locations-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Shops API from Trimble — 6 operation(s) for shops.
  name: Trimble Shops API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/shops/cache
    intent: List cached shop records
    question: What shops are in my Vista EM cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/shops/cache/search/search
    intent: Search cached shop records
    question: How do I find shops matching a filter in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/shops/cache/{ryvitId_value}
    intent: Get a cached shop by Ryvit ID
    question: Can I fetch one shop record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/shops/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached shop by Ryvit ID (legacy path)
    question: Is there an older path that still fetches a shop by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/shops/cache/keyid/{KeyID}
    intent: Get a Shops object by key ID
    question: How do I read one Shop from the Vista EM cache when I only have the key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/shops/cache/natural/{ShopGroup,Shop}
    intent: Get a Shops object by shop and group
    question: How do I look up a shop by shop group and shop name in the cache?
  phrasing_ops: 6
  slug: trimble-shops-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves sites
  name: Trimble Sites API
  phrasing_intents:
  - id: GetSites
    intent: List construction sites
    question: Which construction sites are set up in TruckMate?
  - id: GetSite
    intent: Get one construction site
    question: What are the details of a specific site?
  phrasing_ops: 2
  slug: trimble-sites-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The SMSA Codes API from Trimble — 6 operation(s) for smsa codes.
  name: Trimble SMSA Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/smsa_codes/cache
    intent: List SMSA codes for a subscriber
    question: What SMSA codes are in my subscriber's cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/smsa_codes/cache/search/search
    intent: Search cached SMSA codes
    question: Can I search the Vista HQ SMSA codes cache for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/smsa_codes/cache/{ryvitId_value}
    intent: Get an SMSA code by Ryvit ID
    question: How do I fetch one SMSA code when I know its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/smsa_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get an SMSA code by Ryvit ID (alternate path)
    question: Is there another path to fetch an SMSA code by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/smsa_codes/cache/keyid/{KeyID}
    intent: Get an SMSA code by KeyID
    question: How do I fetch an SMSA code when I only have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/smsa_codes/cache/natural/{SMSACode}
    intent: Get an SMSA code by its natural code
    question: How do I look up an SMSA code by its natural code?
  phrasing_ops: 6
  slug: trimble-smsa-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves and creates TruckMate special event codes. Special event codes can be viewed and maintained in the Special Events application > Codes tab.
  name: Trimble Special Event Codes API
  phrasing_intents:
  - id: GetSpecialEventCodes
    intent: List special event codes
    question: What special event codes are defined in TruckMate?
  - id: PostSpecialEventCodes
    intent: Create special event codes
    question: How do I add a new special event code?
  - id: GetSpecialEventCode
    intent: Get a special event code
    question: What does a particular special event code mean?
  - id: DeleteSpecialEventCode
    intent: Delete a special event code
    question: How do I delete a special event code?
  - id: PutSpecialEventCode
    intent: Update a special event code
    question: How do I change the description of a special event code?
  phrasing_ops: 5
  slug: trimble-special-event-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Standard Item Codes API from Trimble — 6 operation(s) for standard item codes.
  name: Trimble Standard Item Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/std_item_codes/cache
    intent: List cached standard item codes
    question: What standard item codes are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/std_item_codes/cache/search/search
    intent: Search cached standard item codes
    question: How do I search cached standard item codes by name or description?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/std_item_codes/cache/{ryvitId_value}
    intent: Get a cached standard item code by Ryvit ID
    question: How do I look up one cached item code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/std_item_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached item code by Ryvit ID (legacy path)
    question: Is there an older path that still resolves a cached item code by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/std_item_codes/cache/keyid/{KeyID}
    intent: Get a standard item code by cache key
    question: How do I read one standard item code from the Vista JC item code cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/std_item_codes/cache/natural/{SIRegion,SICode}
    intent: Get a cached item code by region and code
    question: How do I look up a cached standard item code by its region and code?
  phrasing_ops: 6
  slug: trimble-standard-item-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Standard Items API from Trimble — 6 operation(s) for standard items.
  name: Trimble Standard Items API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/standard_items/cache
    intent: List cached standard items
    question: What standard items are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/standard_items/cache/search/search
    intent: Search cached standard items
    question: How do I search cached standard items by name or code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/standard_items/cache/{ryvitId_value}
    intent: Get a cached standard item by Ryvit ID
    question: How do I fetch one cached standard item by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/standard_items/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached standard item by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a cached standard item?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/standard_items/cache/id/{SMStandardItemID}
    intent: Get a cached standard item by its SM item ID
    question: Can I fetch a cached standard item using its SMStandardItemID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/standard_items/cache/natural/{SMCo,StandardItem}
    intent: Get a cached standard item by company and item code
    question: Can I fetch a cached standard item using its SM company and standard item code?
  phrasing_ops: 6
  slug: trimble-standard-items-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Standard Maintenance Groups API from Trimble — 6 operation(s) for standard maintenance groups.
  name: Trimble Standard Maintenance Groups API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/std_maint_groups/cache
    intent: List cached standard maintenance groups
    question: Which standard maintenance groups are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/std_maint_groups/cache/search/search
    intent: Search cached standard maintenance groups
    question: How do I find standard maintenance groups modified after a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/std_maint_groups/cache/{ryvitId_value}
    intent: Get a cached standard maintenance group by Ryvit ID
    question: How do I fetch one standard maintenance group by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/std_maint_groups/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached standard maintenance group by Ryvit ID path
    question: Is there a Ryvit ID path for standard maintenance groups?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/std_maint_groups/cache/keyid/{KeyID}
    intent: Get a cached maintenance group by KeyID
    question: How do I read one standard maintenance group from the cache when I only have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/std_maint_groups/cache/natural/{EMCo,Equipment,StdMaintGroup}
    intent: Get a cached standard maintenance group by natural key
    question: How do I fetch a standard maintenance group by its natural key of EMCo, equipment and group?
  phrasing_ops: 6
  slug: trimble-standard-maintenance-groups-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Standard Notes API from Trimble — 6 operation(s) for standard notes.
  name: Trimble Standard Notes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/standard_notes/cache
    intent: List cached Standard Notes objects
    question: Which Standard Notes objects are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/standard_notes/cache/search/search
    intent: Search cached Standard Notes
    question: How do I search cached Standard Notes for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/standard_notes/cache/{ryvitId_value}
    intent: Get a cached Standard Notes object
    question: How do I fetch one cached Standard Notes object by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/standard_notes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached Standard Notes object by its __ryvitId
    question: Can I fetch a Standard Notes object using its __ryvitId path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/standard_notes/cache/keyid/{KeyID}
    intent: Get a standard note by cache key keyid
    question: How do I read a standard note object from the Vista HQ cache when I only have its keyid?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/standard_notes/cache/natural/{StdNote}
    intent: Get a cached standard note by its StdNote name
    question: How do I look up a cached standard note when I know its StdNote value?
  phrasing_ops: 6
  slug: trimble-standard-notes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The States API from Trimble — 6 operation(s) for states.
  name: Trimble States API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/states/cache
    intent: List cached states for a subscriber
    question: What states are cached for my Vista PR subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/states/cache/search/search
    intent: Search cached states
    question: How do I search cached states for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/states/cache/{ryvitId_value}
    intent: Get a cached states object by Ryvit ID
    question: How do I fetch one cached states object by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/states/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached states object by Ryvit ID path
    question: Is there a path that fetches cached states by Ryvit ID with a double underscore?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/states/cache/keyid/{KeyID}
    intent: Look up a Vista PR state by key ID
    question: How do I pull a Vista PR state record using its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/states/cache/natural/{PRCo,State}
    intent: Look up a Vista PR state by project and state
    question: Can I look up Vista PR state data for a project code and state?
  phrasing_ops: 6
  slug: trimble-states-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Subcontract Ledger Batch Entries API from Trimble — 7 operation(s) for subcontract ledger batch entries.
  name: Trimble Subcontract Ledger Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batch_entries/cache
    intent: List subcontract ledger batch entries
    question: Which subcontract ledger batch entries have been added to a batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batch_entries/cache/search/search
    intent: Search subcontract ledger batch entries
    question: How do I find subcontract ledger entries that match a vendor or job?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batch_entries/cache/{ryvitId_value}
    intent: Get a subcontract ledger batch entry by ID
    question: How do I look up one subcontract ledger batch entry by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a subcontract ledger batch entry by its record ID
    question: Can I fetch a subcontract ledger entry using its record ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batch_entries/cache/keyid/{KeyID}
    intent: Get a cached subcontract batch entry by KeyID
    question: How do I read one cached Vista SL subcontract batch entry using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a subcontract ledger batch entry by natural key
    question: How do I fetch a subcontract ledger entry by company, month, batch and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batch_entries/actions/add
    intent: Add subcontract ledger entries to a batch
    question: How do I add subcontract ledger entries to a batch?
  phrasing_ops: 7
  slug: trimble-subcontract-ledger-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Subcontract Ledger Batches API from Trimble — 9 operation(s) for subcontract ledger batches.
  name: Trimble Subcontract Ledger Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batches/cache
    intent: List subcontract ledger batches
    question: Which subcontract ledger batches exist for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batches/cache/search/search
    intent: Search Subcontract Ledger batches
    question: Can I pull subcontract ledger batches that were modified after a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batches/cache/{ryvitId_value}
    intent: Get a subcontract ledger batch by Ryvit ID
    question: How do I look up one subcontract ledger batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a subcontract ledger batch by Ryvit ID (alternate path)
    question: Is there another path to fetch an SL batch by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batches/cache/keyid/{KeyID}
    intent: Get one Subcontract Ledger batch by KeyID
    question: How do I look up a subcontract ledger batch using its KeyID from the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a Subcontract Ledger batch by natural key
    question: Can I fetch a subcontract ledger batch using its company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batches/actions/add
    intent: Add a subcontract ledger batch
    question: How do I add a new subcontract ledger batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sl/2/data/sl_batches/actions/cancel
    intent: Cancel a subcontract ledger batch
    question: How do I cancel a subcontract ledger batch?
  phrasing_ops: 9
  slug: trimble-subcontract-ledger-batches-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to tags and the data model structures used for the same.
  name: Trimble Tags API
  phrasing_intents:
  - id: ListTagsinaproject
    intent: List tags in a project or object
    question: Which tags are used across my Connect project?
  - id: CreateTag
    intent: Create a tag in a project
    question: How do I create a new tag to organize files in a project?
  - id: GetTagDetails
    intent: Get a tag's details
    question: What label and color does a particular tag have?
  - id: DeleteTag
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  - id: EditTag
    intent: Edit a tag's label or color
    question: Can I rename an existing tag?
  - id: ListobjectsinaTag
    intent: List objects mapped to a tag
    question: Which files and folders carry a given tag?
  - id: AddobjectstoTag
    intent: Map objects to a tag
    question: How do I tag a file or folder with an existing tag?
  - id: RemoveobjectsfromTag
    intent: Remove objects from a tag
    question: How do I untag a file or folder?
  phrasing_ops: 8
  slug: trimble-tags-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Tax Codes API from Trimble — 6 operation(s) for tax codes.
  name: Trimble Tax Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/tax_codes/cache
    intent: List tax codes from the cache
    question: What tax codes are set up for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/tax_codes/cache/search/search
    intent: Search cached tax codes
    question: Can I search tax codes by name or code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/tax_codes/cache/{ryvitId_value}
    intent: Get a cached tax code by ID
    question: How do I fetch one tax code by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/tax_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached tax code by ID (legacy path)
    question: Is there an older path that still returns a tax code by ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/tax_codes/cache/keyid/{KeyID}
    intent: Get one cached tax code
    question: Can I read a single tax code from the Vista HQ tax codes cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/tax_codes/cache/natural/{TaxGroup,TaxCode}
    intent: Get a cached tax code by tax group and code
    question: Can I fetch a tax code by its tax group and tax code?
  phrasing_ops: 6
  slug: trimble-tax-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate tax code information. Tax codes can be viewed in the Tax Calculation Configuration application.
  name: Trimble Taxes API
  phrasing_intents:
  - id: GetTaxes
    intent: List tax codes
    question: Which tax codes are configured for tax calculation?
  - id: GetTax
    intent: Get a tax code
    question: What does a particular tax code cover?
  - id: TaxesGetTaxRates
    intent: List tax rates for a tax code
    question: What tax rates apply to a given tax code?
  - id: TaxesPostTaxRates
    intent: Add tax rates to a tax code
    question: How do I add a new tax rate to a tax code?
  - id: TaxesGetTaxRate
    intent: Get a tax rate
    question: What rate and zone does a specific tax rate use?
  - id: TaxesPutTaxRate
    intent: Update a tax rate
    question: How do I change the rate or effective date of a tax rate?
  - id: TaxesDeleteTaxRate
    intent: Delete a tax rate
    question: How do I remove a tax rate from a tax code?
  phrasing_ops: 7
  slug: trimble-taxes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Templates API from Trimble — 8 operation(s) for templates.
  name: Trimble Templates API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/templates/cache
    intent: List PR templates from the cache
    question: Which PR templates are stored in the Vista PR Template Master cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/templates/cache/search/search
    intent: Search cached PR templates
    question: How do I search the cached PR templates for a specific template?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/templates/cache/{ryvitId_value}
    intent: Get a cached PR template by Ryvit ID
    question: Can I fetch one cached PR template by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/templates/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached PR template by Ryvit ID path
    question: Is there a path that fetches a cached PR template using its Ryvit ID in the path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/templates/cache/keyid/{KeyID}
    intent: Get a cached template by KeyID
    question: How do I read a purchase requisition template from the Vista PR cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/templates/cache/natural/{PRCo,Template}
    intent: Get a cached template by PR company and template name
    question: Which templates exist in Vista PR for a given PR company?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/templates/actions/add
    intent: Add a PR template
    question: How do I add a new PR template to Vista Payroll?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/templates/actions/change
    intent: Change a PR template
    question: How do I change an existing PR template record?
  phrasing_ops: 8
  slug: trimble-templates-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Terminal master data endpoint.
  name: Trimble Terminals API
  phrasing_intents:
  - id: GetTerminals
    intent: List terminals
    question: Which terminals are set up in TruckMate?
  - id: GetTerminal
    intent: Get a terminal
    question: What are the details of one terminal?
  - id: TerminalsGetTerminalDoors
    intent: List a terminal's doors
    question: Which doors are attached to a terminal?
  - id: TerminalsGetTerminalDoor
    intent: Get a terminal door
    question: What is the status of one door on a terminal?
  - id: TerminalsGetTerminalLocations
    intent: List a terminal's bays
    question: Which bays are assigned to a terminal?
  - id: TerminalsGetTerminalLocation
    intent: Get a terminal bay
    question: What are the details of one bay on a terminal?
  phrasing_ops: 6
  slug: trimble-terminals-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Ticket Batch Entries API from Trimble — 7 operation(s) for ticket batch entries.
  name: Trimble Ticket Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batch_entries/cache
    intent: List ticket batch entries from the cache
    question: How do I pull all ticket batch entries for a subscriber from the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batch_entries/cache/search/search
    intent: Search cached ticket batch entries
    question: Which Vista ticket batch entries were modified since a date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batch_entries/cache/{ryvitId_value}
    intent: Get a ticket batch entry by Ryvit ID
    question: How do I look up one ticket batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a ticket batch entry by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a ticket batch entry?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batch_entries/cache/KeyID/{KeyID}
    intent: Get a cached ticket batch entry
    question: Can I fetch one cached ticket batch entry by its KeyID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batch_entries/actions/add
    intent: Add a ticket batch entry
    question: How do I add a new ticket batch entry for a month and batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batch_entries/actions/remove
    intent: Remove a ticket batch entry
    question: How do I remove a ticket batch entry?
  phrasing_ops: 7
  slug: trimble-ticket-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Ticket Batches API from Trimble — 9 operation(s) for ticket batches.
  name: Trimble Ticket Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batches/cache
    intent: List cached ticket batches
    question: Which ticket batches are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batches/cache/search/search
    intent: Search cached ticket batches
    question: How do I search cached ticket batches by date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batches/cache/{ryvitId_value}
    intent: Get a cached ticket batch
    question: How do I read one cached ticket batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached ticket batch by Ryvit ID
    question: Can I fetch a cached ticket batch using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batches/cache/keyid/{KeyID}
    intent: Get a ticket batch from the HQBC cache
    question: How do I read a ticket batch back from the HQBC cache by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batches/cache/post/{Co,Mth,BatchId}
    intent: Get a ticket batch by company, month and batch ID
    question: How do I read a ticket batch from the HQBC cache using company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batches/actions/cancel
    intent: Cancel a ticket batch
    question: How do I cancel a ticket batch that hasn't been posted yet?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/ticket_batches/actions/post
    intent: Post a ticket batch
    question: How do I post a ticket batch to the ledger?
  phrasing_ops: 9
  slug: trimble-ticket-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Tickets API from Trimble — 6 operation(s) for tickets.
  name: Trimble Tickets API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/tickets/cache
    intent: List cached tickets
    question: Which tickets are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ms/2/data/tickets/cache/search/search
    intent: Search cached tickets
    question: How do I search cached tickets for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/tickets/cache/{ryvitId_value}
    intent: Get a cached ticket by Ryvit ID
    question: How do I fetch one cached ticket by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/tickets/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached ticket by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a cached ticket?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/tickets/cache/keyid/{KeyID}
    intent: Get a Vista ticket from its key
    question: How do I fetch a single Vista MS ticket by its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ms/2/data/tickets/cache/natural/{MSCo,Mth,MSTrans}
    intent: Get a cached Vista ticket by MSCo, Mth and MSTrans
    question: How do I pull one cached ticket using its MSCo, month and MSTrans composite key?
  phrasing_ops: 6
  slug: trimble-tickets-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Time Batch Entry API from Trimble — 9 operation(s) for time batch entry.
  name: Trimble Time Batch Entry API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batch_entries/cache
    intent: List time batch entries in the cache
    question: How do I pull all time batch entries for a Vista PR subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batch_entries/cache/search/search
    intent: Search time batch entries in the cache
    question: How do I search time batch entries by employee or date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batch_entries/cache/{ryvitId_value}
    intent: Get a time batch entry by its ID
    question: How do I fetch one time batch entry by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a time batch entry by RYVIT ID
    question: Can I fetch a single time batch entry when I know its RYVIT ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batch_entries/cache/keyid/{KeyID}
    intent: Get a cached time batch entry by KeyID
    question: Is there a way to look up a cached timecard batch entry using only its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a cached time batch entry by natural key
    question: Can I find a cached time batch entry using its company, month, batch ID and batch sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batch_entries/actions/add
    intent: Enter a new time batch entry
    question: How do I add a new timecard batch entry to an existing time batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batch_entries/actions/add_job
    intent: Add a job time entry (deprecated add_job action)
    question: Can I still add a job time entry to an existing time batch with the deprecated add_job action?
  phrasing_ops: 9
  slug: trimble-time-batch-entry-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Time Entry API from Trimble — 6 operation(s) for time entry.
  name: Trimble Time Entry API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_entries/cache
    intent: List cached time entries
    question: How do I pull all processed time entries from the Vista PR cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_entries/cache/search/search
    intent: Search cached time entries
    question: How do I search the cached time entries for a given employee?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_entries/cache/{ryvitId_value}
    intent: Get a cached time entry by Ryvit ID
    question: How do I fetch one cached time entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached time entry by Ryvit ID (legacy path)
    question: Is there an older path that still resolves a cached time entry by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_entries/cache/keyid/{KeyID}
    intent: Get one cached PR time entry
    question: Can I read a cached Vista PR time entry by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_entries/cache/natural/{PRCo,PRGroup,PREndDate,Employee,PaySeq,PostSeq}
    intent: Get a cached time entry by natural key
    question: How do I fetch a cached time entry by its natural key (co, group, end date, employee, pay and post sequence)?
  phrasing_ops: 6
  slug: trimble-time-entry-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Timecard batch API from Trimble — 11 operation(s) for timecard batch.
  name: Trimble Timecard batch API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batches/cache
    intent: List PR timecard batches in the cache
    question: Which PR timecard batches are in the Vista PR Entry cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batches/cache/search/search
    intent: Search PR Entry timecard batches
    question: How do I find Vista Payroll PR Entry batches modified after a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batches/cache/{ryvitId_value}
    intent: Get a PR timecard batch by Ryvit ID
    question: How do I fetch one PR timecard batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a PR timecard batch by Ryvit ID (alternate path)
    question: Is there another path to fetch a PR batch by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batches/cache/keyid/{KeyID}
    intent: Get a PR Entry timecard batch by KeyID
    question: Can I fetch one PR Entry timecard batch from the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a cached timecard batch by company, month and batch ID
    question: How do I look up one cached timecard batch when I know its company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batches/actions/add
    intent: Add a new timecard batch
    question: How do I create a new timecard batch for a company and month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/time_batches/actions/cancel
    intent: Cancel a PR timecard batch
    question: Can I cancel a PR timecard batch that is locked?
  phrasing_ops: 11
  slug: trimble-timecard-batch-api
- baseURL: https://tmm-api-local.fieldsystems.trimble.com:9638
  baseurl_source: declared
  description: The TmmInfo API from Trimble — 1 operation(s) for tmminfo.
  name: Trimble Tmm Info API
  phrasing_intents:
  - id: TmmController_GetTmmInfoAsync
    intent: Get TMM information
    question: What does the TMM information endpoint return?
  phrasing_ops: 1
  slug: trimble-tmminfo-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to ToDos
  name: Trimble To Dos API
  phrasing_intents:
  - id: ListallToDos
    intent: List todos in a project
    question: How do I list todos for a project?
  - id: CreateaNewToDo
    intent: Create a todo
    question: How do I create a todo in a project?
  - id: ListallTodoTypesofaProject
    intent: List todo types in a project
    question: What todo types are available in a project?
  - id: GetToDoDetails
    intent: Get a todo
    question: How do I view the details of one todo?
  - id: UpdateToDo
    intent: Update a todo
    question: How do I change the due date or assignees of a todo?
  - id: DeleteToDo
    intent: Delete a todo
    question: How do I delete a todo?
  - id: Listallattachments
    intent: List attachments on a todo
    question: Which files are attached to a todo?
  - id: Addattachments
    intent: Attach files to a todo
    question: How do I attach files to a todo?
  phrasing_ops: 9
  slug: trimble-todos-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Topics
  name: Trimble Topics (BCF 2.1) API
  phrasing_intents:
  - id: ListAllTopics
    intent: List topics in a BCF 2.1 project
    question: What topics are open on a BCF 2.1 project?
  - id: CreateNewTopic
    intent: Create a topic in a BCF 2.1 project
    question: How do I open a new topic on a BCF 2.1 project?
  - id: ListTopicByTopicId
    intent: Get one topic in a BCF 2.1 project
    question: What are the details of a single topic?
  - id: UpdateTopicByTopicId
    intent: Update a topic in a BCF 2.1 project
    question: Can I change the status or due date of an existing topic?
  - id: DeleteTopicByTopicId
    intent: Delete a topic in a BCF 2.1 project
    question: How do I delete a topic from a BCF 2.1 project?
  phrasing_ops: 5
  slug: trimble-topics-bcf-2-1-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Topics
  name: Trimble Topics (BCF 3.0) API
  phrasing_intents:
  - id: getBcf30ProjectsByProjectIdTopics
    intent: List topics in a project
    question: What topics exist in a Trimble Connect project?
  - id: postBcf30ProjectsByProjectIdTopics
    intent: Create a topic in a project
    question: How do I create a new topic in a project?
  - id: getBcf30ProjectsByProjectIdTopicsByTopicId
    intent: Get a topic in a project
    question: How do I view one topic in a project?
  - id: putBcf30ProjectsByProjectIdTopicsByTopicId
    intent: Update a topic in a project
    question: How do I edit an existing topic in a project?
  - id: deleteBcf30ProjectsByProjectIdTopicsByTopicId
    intent: Delete a topic from a project
    question: How do I delete a topic from a project?
  phrasing_ops: 5
  slug: trimble-topics-bcf-3-0-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Topics objects synchronization
  name: Trimble Topics Syncing (BCF 2.1 extension) API
  phrasing_intents:
  - id: CreateTopicBatch
    intent: Create topics in a project in one batch
    question: How do I create several topics in a Trimble Connect project at once?
  - id: UpdateTopicsBatch
    intent: Update topics in a project in one batch
    question: How do I update several topics in a project in one request?
  - id: CreateCommentsBatch
    intent: Create comments in a project in one batch
    question: How do I post many comments in a project at once?
  - id: UpdateCommentsBatch
    intent: Update comments in a project in one batch
    question: How do I edit many comments in a project in one request?
  - id: ListObjects
    intent: List topics, comments or viewpoints in a project
    question: Which topics or comments exist in a project?
  - id: FetchChangedObjects
    intent: Get topics, comments or viewpoints changed since a cursor
    question: What topics or comments changed in a project since my last sync?
  phrasing_ops: 6
  slug: trimble-topics-syncing-bcf-2-1-extension-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate trace number type codes. Trace number type codes can be viewed and maintained in the TruckMate Codes Maintenance application.
  name: Trimble Trace Types API
  phrasing_intents:
  - id: GetTraceTypes
    intent: List trace number types
    question: What trace number types are defined for my TruckMate account?
  - id: GetTraceType
    intent: Get one trace number type
    question: What code and settings does a specific trace number type have?
  phrasing_ops: 2
  slug: trimble-trace-types-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate trailer profiles and trailer special events. Trailer profiles can be viewed and maintained in the TruckMate Trailer Profiles application.
  name: Trimble Trailers API
  phrasing_intents:
  - id: GetTrailers
    intent: List trailers
    question: What trailers are in my fleet?
  - id: PostTrailers
    intent: Add trailers to the fleet
    question: How do I add new trailers to my fleet?
  - id: GetTrailer
    intent: Get a trailer
    question: What year, make and model is a specific trailer?
  - id: PutTrailer
    intent: Update a trailer
    question: How do I change a trailer's status or update its VIN?
  - id: DeleteTrailer
    intent: Delete a trailer
    question: How do I remove a trailer from my fleet?
  - id: TrailersGetSpecialEvents
    intent: List a trailer's special events
    question: What maintenance or inspection events are recorded for a trailer?
  - id: TrailersGetSpecialEvent
    intent: Get a trailer special event
    question: What details are recorded for one special event on a trailer?
  phrasing_ops: 7
  slug: trimble-trailers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Transaction Lines API from Trimble — 6 operation(s) for transaction lines.
  name: Trimble Transaction Lines API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/transaction_lines/cache
    intent: List AR transaction lines from the cache
    question: How do I pull all the line items from an AR transaction in the Vista cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/transaction_lines/cache/search/search
    intent: Search AR transaction lines in the cache
    question: Can I find AR transaction lines matching a set of filters?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/transaction_lines/cache/{ryvitId_value}
    intent: Get one AR transaction line by Ryvit ID
    question: How do I fetch a single AR transaction line using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/transaction_lines/cache/__ryvitId/{ryvitId_value}
    intent: Get one AR transaction line by Ryvit ID path
    question: Is there a Ryvit-ID path to fetch one AR transaction line?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/transaction_lines/cache/keyid/{KeyID}
    intent: Get one AR transaction line from the cache
    question: How do I read a single line from a customer's AR transaction by cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/transaction_lines/cache/natural/{ARCo,Mth,ARTrans,ARLine}
    intent: Get one AR transaction line by natural key
    question: Can I fetch an AR transaction line using its natural key parts?
  phrasing_ops: 6
  slug: trimble-transaction-lines-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves transit times using TruckMate's Service Level Matrix to calculate estimated delivery dates given pickup and delivery locations, service level(s) and pickup date(s).
  name: Trimble Transit Times API
  phrasing_intents:
  - id: GetTransitTimes
    intent: Get transit times between zones
    question: How many days will it take to deliver from zone 1 to zone 2?
  phrasing_ops: 1
  slug: trimble-transit-times-api
- baseURL: https://org-api.eu-west-1.connect.trimble.com/v1
  baseurl_source: declared
  description: Operations with `tree` resources.
  name: Trimble Trees API
  phrasing_intents:
  - id: ListTrees
    intent: List trees in a forest
    question: Which trees are in a given forest?
  - id: CreateTree
    intent: Create a tree in a forest
    question: How do I add a new tree to a forest?
  - id: GetTree
    intent: Get a forest tree
    question: What type and description does a specific tree have?
  - id: DeleteTree
    intent: Mark a tree as deleted
    question: How do I delete a tree from a forest?
  - id: UpsertTree
    intent: Update or create a tree
    question: How do I update a tree's description or metadata?
  - id: GetTreePolicy
    intent: Get a tree's access policy
    question: What access policy is attached to a tree?
  - id: UpdateTreePolicy
    intent: Update a tree's access policy
    question: How do I change who can access a tree?
  phrasing_ops: 7
  slug: trimble-trees-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The TruckMate Trip Reefer Monitoring API allows access to retrieve TruckMate Trip Reefer Monitoring information.
  name: Trimble Trip Reefer Monitoring API
  phrasing_intents:
  - id: GetTripReefers
    intent: List trip reefer monitoring settings
    question: What reefer monitoring settings are configured for my trips?
  phrasing_ops: 1
  slug: trimble-trip-reefer-monitoring-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The TruckMate Trips API allows access to TruckMate trips. Trips can have resources assigned such as orders, carriers, drivers, power units and trailers. LTL, single leg and multi-leg trips can be crea
  name: Trimble Trips API
  phrasing_intents:
  - id: GetTrips
    intent: List trips
    question: What trips have been planned for a terminal?
  - id: PostTrip
    intent: Create a trip
    question: How do I create a pickup-and-delivery trip?
  - id: GetTrip
    intent: Get a trip
    question: What are the details of a specific trip?
  - id: PutTrip
    intent: Update a trip
    question: Can I change the origin zone of a trip?
  - id: DeleteTrip
    intent: Cancel a trip
    question: How do I cancel a trip and release its resources?
  - id: TripsGetCarrierss
    intent: List carriers assigned to a trip
    question: Which carriers are assigned to a trip?
  - id: TripsPostCarriers
    intent: Assign a carrier to a trip
    question: How do I assign a carrier to a trip?
  - id: TripsDeleteCarriers
    intent: Deassign all carriers from a trip
    question: How do I remove every carrier from a trip?
  phrasing_ops: 84
  slug: trimble-trips-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate UN numbers. UN numbers can be viewed and maintained in the TruckMate Codes Maintenance application.
  name: Trimble Un Numbers API
  phrasing_intents:
  - id: GetUnNumbers
    intent: List UN numbers
    question: Which UN numbers are assigned to dangerous goods codes?
  - id: GetUnNumber
    intent: Get a UN number
    question: What does a single UN number record contain?
  phrasing_ops: 2
  slug: trimble-un-numbers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Unapproved Invoices API from Trimble — 10 operation(s) for unapproved invoices.
  name: Trimble Unapproved Invoices API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/unapproved_invoices/cache
    intent: List unapproved invoices from the cache
    question: Which invoices are sitting unapproved in the Vista AP cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/unapproved_invoices/cache/search/search
    intent: Search the unapproved invoices cache
    question: Can I search the unapproved invoices cache by vendor or date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/unapproved_invoices/cache/{ryvitId_value}
    intent: Get an unapproved invoice by its cache key
    question: How do I fetch one unapproved invoice from the cache by its key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/unapproved_invoices/cache/__ryvitId/{ryvitId_value}
    intent: Get an unapproved invoice by its Ryvit ID
    question: Can I fetch an unapproved invoice using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/unapproved_invoices/cache/keyid/{KeyID}
    intent: Read one cached unapproved invoice
    question: Can I read a single unapproved invoice from the cache by its KeyID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/unapproved_invoices/actions/add
    intent: Add an unapproved invoice
    question: How do I add an unapproved invoice to the AP cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/unapproved_invoices/actions/add_attach
    intent: Attach a file to an unapproved invoice
    question: How do I attach a scanned invoice to an unapproved invoice record?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/unapproved_invoices/actions/add_lineitem_attach
    intent: Attach a file to an unapproved invoice line item
    question: How do I attach a delivery ticket to a line item on an unapproved invoice?
  phrasing_ops: 10
  slug: trimble-unapproved-invoices-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Unit of Measures API from Trimble — 6 operation(s) for unit of measures.
  name: Trimble Unit of Measures API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/unit_of_measures/cache
    intent: List cached unit of measure objects
    question: What units of measure are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/unit_of_measures/cache/search/search
    intent: Search cached units of measure
    question: How do I search cached units of measure by name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/unit_of_measures/cache/{ryvitId_value}
    intent: Get a cached unit of measure by Ryvit ID
    question: How do I look up a cached unit of measure by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/unit_of_measures/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached unit of measure by Ryvit ID path
    question: Is there a Ryvit ID path for fetching a cached unit of measure?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/unit_of_measures/cache/keyid/{KeyID}
    intent: Look up a unit of measure by KeyID
    question: How do I get the cached unit-of-measure object for a key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/unit_of_measures/cache/natural/{UM}
    intent: Get a cached unit of measure by its UM code
    question: Can I look up a cached unit of measure directly by its UM code?
  phrasing_ops: 6
  slug: trimble-unit-of-measures-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate units of measurement. Units can be viewed and maintained in the TruckMate Codes Maintenance application.
  name: Trimble Units API
  phrasing_intents:
  - id: GetUnits
    intent: List units of measurement
    question: What units of measurement are available for weights and measures?
  - id: GetUnit
    intent: Look up one unit of measurement
    question: How do I get the details of a single unit of measurement?
  phrasing_ops: 2
  slug: trimble-units-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Usage Batch Entries API from Trimble — 10 operation(s) for usage batch entries.
  name: Trimble Usage Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batch_entries/cache
    intent: List cached usage batch entries
    question: Which equipment and job usage batches have been recorded for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batch_entries/cache/search/search
    intent: Search cached usage batch entries
    question: How do I find usage batch entries matching a date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batch_entries/cache/{ryvitId_value}
    intent: Get a cached usage batch entry
    question: How do I read one cached usage batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a usage batch entry by Ryvit ID
    question: How do I look up a usage batch entry by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batch_entries/cache/keyid/{KeyID}
    intent: Get a cached usage batch entry by KeyID
    question: Can I fetch a cached usage batch entry using just its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a cached usage batch entry by natural key
    question: Can I fetch a cached usage batch entry by company, month, batch ID and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batch_entries/actions/add
    intent: Add a usage entry to a batch
    question: How do I add a single equipment or job usage entry to an existing batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batch_entries/actions/add_many
    intent: Add many usage batch entries
    question: How do I bulk upload several usage batch entries in one request?
  phrasing_ops: 10
  slug: trimble-usage-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Usage Batches API from Trimble — 11 operation(s) for usage batches.
  name: Trimble Usage Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batches/cache
    intent: List cached EM usage batches
    question: Which EM usage batches have been cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batches/cache/search/search
    intent: Search cached usage batches
    question: How do I find usage batches for one subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batches/cache/{ryvitId_value}
    intent: Get a cached EM usage batch
    question: What are the details of one cached EM usage batch?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached EM usage batch by Ryvit ID
    question: Can I fetch a cached usage batch using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batches/cache/keyid/{KeyID}
    intent: Get a cached usage batch
    question: How do I look up one usage batch by its key?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batches/actions/add
    intent: Add a new EM usage batch
    question: How do I add a new EM usage batch for a month?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batches/actions/cancel
    intent: Cancel an EM usage batch
    question: How do I cancel an EM usage batch that is locked?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_batches/actions/lock
    intent: Lock an EM usage batch
    question: How do I lock an EM usage batch so no one else can edit it?
  phrasing_ops: 11
  slug: trimble-usage-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Usage Rules Table API from Trimble — 6 operation(s) for usage rules table.
  name: Trimble Usage Rules Table API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_rules/cache
    intent: List cached usage rules
    question: What usage rules are cached for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_rules/cache/search/search
    intent: Search cached usage rules
    question: How do I search cached usage rules by key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_rules/cache/{ryvitId_value}
    intent: Get a cached usage rule by ID
    question: How do I fetch one cached usage rule by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_rules/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached usage rule by ID (legacy path)
    question: Is there a legacy path to fetch a cached usage rule by ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_rules/cache/keyid/{KeyID}
    intent: Get a cached usage rules table by KeyID
    question: How do I get a Vista usage rules table item from the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/usage_rules/cache/natural/{EMCo,RulesTable}
    intent: Get a cached usage rules table by EMCo and table name
    question: Can I fetch a cached usage rules table by the EMCo and table name?
  phrasing_ops: 6
  slug: trimble-usage-rules-table-api
- baseURL: https://us-east.api.trimble.com/connect/v2
  baseurl_source: declared
  description: The User API from Trimble — 4 operation(s) for user.
  name: Trimble User API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the signed-in user's details
    question: Who am I logged in as?
  - id: getUserById
    intent: Get a user's details by ID
    question: How do I look up a user's profile by their TC ID?
  - id: getUserProperties
    intent: List all properties of a user
    question: What properties are stored on a user's profile?
  - id: putUserProperty
    intent: Set or update a user property
    question: How do I store a custom property on a user's profile?
  - id: getUserPropertyByKey
    intent: Get one property of a user
    question: What value is stored for a specific property key on a user?
  - id: deleteUserPropertyByKey
    intent: Delete a user property
    question: How do I remove a custom property from a user's profile?
  phrasing_ops: 6
  slug: trimble-user-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to User
  name: Trimble User (BCF 2.1) API
  phrasing_intents:
  - id: ListCurrentUser
    intent: Get the current user
    question: Who am I logged in as in BCF 2.1?
  - id: ListApiClaims
    intent: List my API claims
    question: What claims does my API token carry?
  phrasing_ops: 2
  slug: trimble-user-bcf-2-1-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The User Defined Tables and Columns API from Trimble — 6 operation(s) for user defined tables and columns.
  name: Trimble User Defined Tables and Columns API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_tables/cache
    intent: List cached user-defined tables and columns
    question: What user-defined tables and columns are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_tables/cache/search/search
    intent: Search cached user-defined tables and columns
    question: How do I search cached user-defined tables and columns by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_tables/cache/{ryvitId_value}
    intent: Get a cached user-defined table or column
    question: How do I fetch one cached user-defined table by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_tables/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached UDT by Ryvit ID
    question: Can I fetch a cached user-defined table by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_tables/cache/natural/{TableName}
    intent: Get a cached user defined table by name
    question: How do I read a cached user-defined table using its TableName?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_tables/cache/keyid/{KeyID}
    intent: Get a cached user defined table by KeyID
    question: Can I fetch a cached user-defined table when all I have is its KeyID?
  phrasing_ops: 6
  slug: trimble-user-defined-tables-and-columns-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The User Defined Tables Data API from Trimble — 10 operation(s) for user defined tables data.
  name: Trimble User Defined Tables Data API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_table_data/cache
    intent: List cached user-defined table data
    question: How do I pull all cached user-defined table data for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_table_data/cache/search/search
    intent: Search cached user-defined table data
    question: How do I search cached user-defined table records by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_table_data/cache/{ryvitId_value}
    intent: Get a cached user-defined table record by Ryvit ID
    question: How do I fetch one cached user-defined table record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_table_data/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached user-defined table record by natural key
    question: How do I fetch a cached user-defined table record by its natural key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_table_data/cache/natural/{__TableName,KeyID}
    intent: Get a cached user-defined table record by natural key
    question: How do I fetch a cached user-defined table record by its table name and key ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_table_data/actions/add
    intent: Add a record to a user-defined table
    question: How do I create a new record in a user-defined table?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_table_data/actions/change
    intent: Update a record in a user-defined table
    question: How do I change an existing record in a user-defined table?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ud/2/data/ud_table_data/actions/refresh_cache
    intent: Refresh the user-defined table data cache
    question: How do I force a refresh of the cached user-defined table data?
  phrasing_ops: 10
  slug: trimble-user-defined-tables-data-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, and updates User Field entries for a specified type. User fields of order and order interliner can be viewed in the Customer Service application. User fields of trip carrier can be viewed i
  name: Trimble User Fields Data API
  phrasing_intents:
  - id: GetUserFieldsDatas
    intent: List user field records
    question: What user-defined fields are set on an order or carrier?
  - id: PutUserFieldsData
    intent: Update a user field record
    question: How do I change a user-defined field on a carrier?
  phrasing_ops: 2
  slug: trimble-userfieldsdata-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to Users
  name: Trimble Users API
  phrasing_intents:
  - id: ListAllSupportedLanguages
    intent: List languages available to users
    question: Which languages can users choose from in Trimble Connect?
  - id: ListUserLicenses
    intent: List the licenses a user holds
    question: Which licenses are mapped to my user account?
  - id: ListAllAvailableTimezones
    intent: List timezones available to users
    question: Which timezones can users pick from?
  - id: GetUserDetails
    intent: Get a user's profile details
    question: How do I get the profile details of a user by their ID?
  - id: UpdateUserDetails
    intent: Update a user's profile settings
    question: How do I change a user's language or timezone?
  phrasing_ops: 5
  slug: trimble-users-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Vendor Compliances API from Trimble — 9 operation(s) for vendor compliances.
  name: Trimble Vendor Compliances API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_compliances/cache
    intent: List vendor compliance records
    question: Which vendor compliance records exist for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_compliances/cache/search/search
    intent: Search vendor compliance records in the cache
    question: Can I list vendor compliance records modified since a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_compliances/cache/{ryvitId_value}
    intent: Get a vendor compliance record
    question: What is the status of one vendor compliance record?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_compliances/cache/__ryvitId/{ryvitId_value}
    intent: Get a vendor compliance by Ryvit ID
    question: Is there a path to fetch a vendor compliance record using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_compliances/cache/keyid/{KeyID}
    intent: Get a vendor compliance record by key ID
    question: How do I get a single compliance record by its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_compliances/cache/natural/{APCo,VendorGroup,Vendor,CompCode}
    intent: Get a compliance record by natural key
    question: How do I retrieve a compliance record by company, vendor group, vendor and compliance code?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_compliances/actions/add
    intent: Add a compliance record to a vendor
    question: How do I add a new compliance record to a vendor?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_compliances/actions/change
    intent: Change a vendor compliance record
    question: How do I change an existing compliance record on a vendor?
  phrasing_ops: 9
  slug: trimble-vendor-compliances-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Vendor Holds API from Trimble — 6 operation(s) for vendor holds.
  name: Trimble Vendor Holds API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_holds/cache
    intent: List cached vendor hold codes
    question: Which vendor hold codes are set in my Vista AP account?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_holds/cache/search/search
    intent: Search cached vendor hold codes
    question: How do I find vendor hold codes for a specific vendor?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_holds/cache/{ryvitId_value}
    intent: Get a cached vendor hold by Ryvit ID
    question: How do I look up one vendor hold by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_holds/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached vendor hold by Ryvit ID (alternate path)
    question: Is there another path to fetch a vendor hold by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_holds/cache/keyid/{KeyID}
    intent: Get a cached vendor hold by its KeyID
    question: How do I retrieve one cached vendor hold using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/vendor_holds/cache/natural/{APCo,VendorGroup,Vendor,HoldCode}
    intent: Get a vendor hold by natural key
    question: Can I fetch a vendor hold using its natural key of company, vendor group, vendor and hold code?
  phrasing_ops: 6
  slug: trimble-vendor-holds-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Vendor Materials API from Trimble — 6 operation(s) for vendor materials.
  name: Trimble Vendor Materials API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/vendor_materials/cache
    intent: List cached vendor materials
    question: Which vendor materials are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/vendor_materials/cache/search/search
    intent: Search cached vendor materials
    question: How do I search cached vendor materials by vendor or material?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/vendor_materials/cache/{ryvitId_value}
    intent: Get a cached vendor materials record
    question: What does one cached vendor materials record contain?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/vendor_materials/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached vendor materials record by Ryvit ID
    question: Is there a Ryvit ID path to fetch a vendor materials record?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/vendor_materials/cache/keyod/{KeyID}
    intent: Get a cached vendor materials record by KeyID
    question: How do I fetch a single vendor materials record from the Vista PO cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/vendor_materials/cache/natural/{VendorGroup,Vendor,MatlGroup,Material,UM}
    intent: Get a cached vendor materials record by natural key
    question: Can I fetch a vendor materials record by vendor group, vendor, material group, material and unit of measure?
  phrasing_ops: 6
  slug: trimble-vendor-materials-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate vendor payments. Vendor payments can be viewed in the AP Inquiry application.
  name: Trimble Vendor Payments API
  phrasing_intents:
  - id: GetVendorPayments
    intent: List vendor payments
    question: Can I see all the payments made to my vendors?
  phrasing_ops: 1
  slug: trimble-vendor-payments-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Versions
  name: Trimble Versions (BCF 2.1) API
  phrasing_intents:
  - id: ListTopicVersions
    intent: List BCF versions of a topic
    question: Which BCF versions exist for a topic?
  phrasing_ops: 1
  slug: trimble-versions-bcf-2-1-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: The View Groups API from Trimble — 2 operation(s) for view groups.
  name: Trimble View Groups API
  phrasing_intents:
  - id: ListallViewGroups
    intent: List view groups in a project
    question: Which view groups exist in a project?
  - id: CreateaViewGroup
    intent: Create a view group
    question: How do I create a new view group for a project?
  - id: GetViewGroupDetails
    intent: Get a view group's details
    question: What views are in a particular view group?
  - id: UpdateViewGroupDetails
    intent: Rename or reorder views in a view group
    question: Can I rename a view group?
  - id: DeleteViewGroup
    intent: Delete a view group
    question: How do I delete a view group?
  phrasing_ops: 5
  slug: trimble-view-groups-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Viewpoints
  name: Trimble Viewpoints (BCF 2.1) API
  phrasing_intents:
  - id: ListAllViewpoints
    intent: List viewpoints on a model topic
    question: What viewpoints have been saved on a model topic?
  - id: CreateNewViewpoint
    intent: Save a new viewpoint on a topic
    question: Can I save a new camera viewpoint on a model topic?
  - id: ListViewpointByViewpointId
    intent: Get one viewpoint on a topic
    question: What camera settings and clipping planes does a specific viewpoint use?
  - id: DeleteViewpointByviewpointId
    intent: Delete a viewpoint on a topic
    question: Can I remove a saved viewpoint from a model topic?
  - id: ListViewpointSnapshot
    intent: Get the snapshot image of a viewpoint
    question: Can I download the rendered snapshot image of a viewpoint?
  - id: ListViewpointSelection
    intent: List selected components in a viewpoint
    question: Which components were selected in a saved viewpoint?
  - id: GetViewpointColoring
    intent: List colored components in a viewpoint
    question: Which components are colored in a saved viewpoint?
  - id: ListViewPointsVisibility
    intent: Check component visibility in a viewpoint
    question: Are any components hidden in a saved viewpoint?
  phrasing_ops: 8
  slug: trimble-viewpoints-bcf-2-1-api
- baseURL: https://open11.connect.trimble.com
  baseurl_source: declared
  description: APIs related to Viewpoints
  name: Trimble Viewpoints (BCF 3.0) API
  phrasing_intents:
  - id: getBcf30ProjectsByProjectIdTopicsByTopicIdViewpoints
    intent: List viewpoints on a BCF topic
    question: Which viewpoints have been saved on a BCF topic?
  - id: postBcf30ProjectsByProjectIdTopicsByTopicIdViewpoints
    intent: Save a new viewpoint on a BCF topic
    question: How do I save a new camera view of a BCF topic?
  - id: getBcf30ProjectsByProjectIdTopicsByTopicIdViewpointsByViewpointId
    intent: Get one BCF viewpoint
    question: What camera and clipping planes does a specific viewpoint use?
  - id: deleteBcf30ProjectsByProjectIdTopicsByTopicIdViewpointsByViewpointId
    intent: Delete a BCF viewpoint
    question: How do I remove a saved view from a BCF topic?
  - id: getBcf30ProjectsByProjectIdTopicsByTopicIdViewpointsByViewpointIdSnapshot
    intent: Download a BCF viewpoint snapshot
    question: Can I download the image snapshot of a saved viewpoint?
  - id: getBcf30ProjectsByProjectIdTopicsByTopicIdViewpointsByViewpointIdSelection
    intent: List selected components in a BCF viewpoint
    question: Which components are selected in a saved viewpoint?
  - id: getBcf30ProjectsByProjectIdTopicsByTopicIdViewpointsByViewpointIdColoring
    intent: List colored components in a BCF viewpoint
    question: Which components are colored in a saved viewpoint?
  - id: getBcf30ProjectsByProjectIdTopicsByTopicIdViewpointsByViewpointIdVisibility
    intent: Check component visibility in a BCF viewpoint
    question: Are some components hidden in a saved viewpoint?
  phrasing_ops: 8
  slug: trimble-viewpoints-bcf-3-0-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to Views. TC supports max length of 255 characters for view names. Names are validated according to OS supported rules, so ones that contain non-printable ascii or with special meaning wi
  name: Trimble Views API
  phrasing_intents:
  - id: ListallViewsinaproject
    intent: List views in a project
    question: What views exist in a Trimble Connect project?
  - id: CreateView
    intent: Create a model view
    question: How do I create a 3D view of models in a project?
  - id: CreateViewWithThumbnail
    intent: Create a view with a thumbnail image
    question: Can I upload a thumbnail image when creating a view?
  - id: UpdateViewWithThumbnail
    intent: Update a view's thumbnail image
    question: How do I replace the thumbnail image on an existing view?
  - id: GetViewDetails
    intent: Get a view's details
    question: What are the details of a specific view?
  - id: UpdateView
    intent: Update a view
    question: Can I change the camera or background color of an existing view?
  - id: DeleteView
    intent: Delete a view
    question: How do I delete a view I no longer need?
  - id: GetCameraDetails
    intent: Get a view's camera settings
    question: What camera settings does a view use?
  phrasing_ops: 24
  slug: trimble-views-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves per-access-code group options (Address Book permissions) for TruckMate Web Access Codes. The relatedIds, webUsers and addressBookClients collections can be retrieved with the $expand query p
  name: Trimble Web Access Codes API
  phrasing_intents:
  - id: GetWebAccessCodes
    intent: List web access codes
    question: Which web access codes exist for my TruckMate account?
  - id: GetWebAccessCode
    intent: Get a web access code
    question: What address-book permissions does a specific web access code have?
  phrasing_ops: 2
  slug: trimble-web-access-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates and updates TM4Web address book entries. TM4WEB address book entries can be viewed in the TruckMate Web Administration program > Client Features > Contacts tab > Address Book sub-ta
  name: Trimble Web Address Book API
  phrasing_intents:
  - id: GetWebAddressBooks
    intent: List TM4WEB address book entries
    question: How do I list all the shippers and carriers in my TM4WEB address book?
  - id: PostWebAddressBooks
    intent: Add a TM4WEB address book entry
    question: How do I add a new shipper to the TM4WEB address book?
  - id: GetWebAddressBook
    intent: Get one TM4WEB address book entry
    question: How do I look up a single address book entry by its ID?
  - id: PutWebAddressBook
    intent: Edit a TM4WEB address book entry
    question: How do I update an existing address book entry?
  - id: DeleteWebAddressBook
    intent: Delete a TM4WEB address book entry
    question: How do I remove a contact from the TM4WEB address book?
  - id: PostWebAddressBooksBulk
    intent: Add many address book entries at once
    question: How do I import a batch of shippers into the address book in one request?
  phrasing_ops: 6
  slug: trimble-web-address-book-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates and updates TM4Web users. TM4Web users can be viewed and maintained in the TruckMate Customer & Vendor Profiles program on the TM4Web Configuration tab. TM4Web users can log into th
  name: Trimble Web Users API
  phrasing_intents:
  - id: GetWebusers
    intent: List TM4Web users
    question: Which users have access to TruckMate Web?
  - id: PostWebusers
    intent: Create a TM4Web user
    question: How do I add a new user to TruckMate Web?
  - id: GetWebuser
    intent: Get a TM4Web user
    question: What are the details of one TruckMate Web user?
  - id: PutWebUsers
    intent: Update a TM4Web user
    question: How do I change an existing web user's email or password?
  phrasing_ops: 4
  slug: trimble-web-users-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Work Order Completed API from Trimble — 11 operation(s) for work order completed.
  name: Trimble Work Order Completed API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_work_completeds/cache
    intent: List work orders marked completed
    question: Which work orders have been completed in Vista Service Management?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_work_completeds/cache/search/search
    intent: Search completed work orders
    question: How do I find completed work orders matching a filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_work_completeds/cache/{ryvitId_value}
    intent: Get a completed work order by Ryvit ID
    question: How do I fetch one completed work order by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_work_completeds/cache/__ryvitId/{ryvitId_value}
    intent: Look up one work completed record by Ryvit ID
    question: How do I pull a completed work order record when I have its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_work_completeds/cache/keyid/{KeyID}
    intent: Look up one work completed record by key ID
    question: Can I get a completed work line when I only know its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_work_completeds/cache/natural/{SMCo,WorkOrder,WorkCompleted}
    intent: Look up one work completed record by natural keys
    question: How do I retrieve a completed work line using its company, work order and completed keys?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_work_completeds/actions/add_combined
    intent: Add a combined work completed record
    question: How do I add a combined work completed record?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_work_completeds/actions/add_equip
    intent: Add equipment to a completed work line
    question: How do I add equipment hours and material to a completed work order?
  phrasing_ops: 11
  slug: trimble-work-order-completed-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Work Order Quotes API from Trimble — 8 operation(s) for work order quotes.
  name: Trimble Work Order Quotes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/work_order_quotes/cache
    intent: List cached work order quotes
    question: Which work order quotes are in the Vista cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/work_order_quotes/cache/search/search
    intent: Search cached work order quotes by date or filter
    question: How do I find work order quotes changed since a certain date in the cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/work_order_quotes/cache/{ryvitId_value}
    intent: Get a cached work order quote by Ryvit ID
    question: How do I fetch one cached work order quote by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/work_order_quotes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached work order quote by Ryvit ID (alternate path)
    question: Is there another path to fetch a cached work order quote by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/work_order_quotes/cache/id/{SMWorkOrderQuoteID}
    intent: Get a cached work order quote by SMWorkOrderQuoteID
    question: Can I fetch a cached work order quote by its SMWorkOrderQuoteID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/work_order_quotes/cache/natural/{SMCo,WorkOrderQuote}
    intent: Get a cached work order quote by natural key
    question: How do I fetch a cached work order quote by its natural key?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/work_order_quotes/actions/add
    intent: Add a new work order quote
    question: How do I create a new work order quote for a customer?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/work_order_quotes/actions/change
    intent: Change an existing work order quote
    question: How do I update the header of an existing work order quote?
  phrasing_ops: 8
  slug: trimble-work-order-quotes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Work Order Scopes API from Trimble — 5 operation(s) for work order scopes.
  name: Trimble Work Order Scopes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_scopes/cache
    intent: List cached work order scopes
    question: What work order scopes are cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_scopes/cache/search/search
    intent: Search cached work order scopes
    question: How do I search cached work order scopes by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_scopes/cache/{ryvitId_value}
    intent: Get a cached work order scope by ID
    question: Can I fetch one cached work order scope by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_scopes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached work order scope by ID
    question: Can I fetch a cached work order scope by its ID using the __ryvitId path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_scopes/cache/natural/{SMWorkOrderScopeID,SMCo,WorkOrder}
    intent: Get a cached work order scope by natural key
    question: Can I fetch a cached work order scope by its natural key?
  phrasing_ops: 5
  slug: trimble-work-order-scopes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Work Order Trips API from Trimble — 6 operation(s) for work order trips.
  name: Trimble Work Order Trips API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_trips/cache
    intent: List cached work order trips
    question: What work order trips are stored in the Vista SM cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_trips/cache/search/search
    intent: Search cached work order trips
    question: How do I search cached work order trips by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_trips/cache/{ryvitId_value}
    intent: Get a cached work order trip by Ryvit ID
    question: Can I fetch one cached work order trip by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_trips/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached trip by Ryvit ID (legacy path)
    question: Is there an older path that still fetches a cached trip by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_trips/cache/id/{SMTripID}
    intent: Get a cached Trip record
    question: How do I read one Vista SM trip from the cache by its trip id?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/wo_trips/cache/natural/{SMCo,WorkOrder,Trip,Assignment}
    intent: Get a cached Trip record
    question: How do I read a trip record by its natural keys?
  phrasing_ops: 6
  slug: trimble-work-order-trips-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate zone codes. Zone codes can be viewed and maintained in the TruckMate Codes Maintenance application.
  name: Trimble Zones API
  phrasing_intents:
  - id: GetZones
    intent: List freight zones
    question: What zone codes are set up for freight billing?
  - id: PostZones
    intent: Create freight zone codes
    question: How do I add a new zone code for freight billing?
  - id: GetZone
    intent: Get a freight zone
    question: What are the details of one zone code?
  - id: PutZone
    intent: Update a freight zone
    question: How do I change the latitude or longitude of a zone?
  - id: DeleteZone
    intent: Delete a freight zone
    question: How do I remove a zone code I no longer use?
  phrasing_ops: 5
  slug: trimble-zones-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: Building Collaboration Format issue tracking
  name: Trimble BCF Topics API
  phrasing_intents:
  - id: listBCFTopics
    intent: List issues (BCF topics) in a project
    question: What issues are open in my BIM project?
  - id: createBCFTopic
    intent: Create a BCF issue
    question: How do I log a clash or comment as an issue in a BIM model?
  - id: getBCFTopic
    intent: Get a BCF issue
    question: What are the details of one BCF issue?
  - id: updateBCFTopic
    intent: Update a BCF issue
    question: How do I close an issue or change its assignee?
  phrasing_ops: 4
  slug: trimble-bcf-topics-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Catalyst API from Trimble, for catalyst.
  name: Trimble Catalyst API
  phrasing_intents:
  - id: getCatalystLicenses
    intent: List Catalyst licenses for the DA2
    question: Which Trimble Catalyst licenses are available for my DA2 receiver?
  - id: activateCatalystLicense
    intent: Activate a Catalyst license on the DA2
    question: How do I activate an On Demand license so my DA2 receiver gets precision corrections?
  phrasing_ops: 2
  slug: trimble-catalyst-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Corrections API from Trimble, for corrections.
  name: Trimble Corrections API
  phrasing_intents:
  - id: getCorrectionsStatus
    intent: Check GNSS correction status
    question: Is my receiver getting RTK or SBAS corrections right now?
  - id: configureCorrections
    intent: Configure GNSS correction source
    question: How do I switch my receiver to CenterPoint RTX corrections?
  phrasing_ops: 2
  slug: trimble-corrections-api
- baseURL: https://pcmiler.alk.com/apis/rest/v1.0
  baseurl_source: declared
  description: Address and coordinate conversion
  name: Trimble Geocoding API
  phrasing_intents:
  - id: geocodeAddress
    intent: Geocode an address to coordinates
    question: How do I turn a street address into latitude and longitude?
  - id: reverseGeocode
    intent: Convert coordinates to an address
    question: How do I get the nearest address for a latitude and longitude?
  phrasing_ops: 2
  slug: trimble-geocoding-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Positioning API from Trimble, for positioning.
  name: Trimble Positioning API
  phrasing_intents:
  - id: startPositionStream
    intent: Start streaming GNSS positions
    question: How do I get real-time GNSS positions from my connected receiver?
  phrasing_ops: 1
  slug: trimble-positioning-api
- baseURL: https://pcmiler.alk.com/apis/rest/v1.0
  baseurl_source: declared
  description: Route calculation and optimization
  name: Trimble Routing API
  phrasing_intents:
  - id: calculateRoute
    intent: Calculate a truck route between stops
    question: How do I get a truck-optimized route between stops with toll costs and drive time?
  - id: getMileage
    intent: Get mileage between stops
    question: How many miles and how long does it take to drive between stops?
  phrasing_ops: 2
  slug: trimble-routing-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The System API from Trimble, for system.
  name: Trimble System API
  phrasing_intents:
  - id: getTmmInfo
    intent: Get Trimble Mobile Manager system info
    question: What version of Trimble Mobile Manager is running?
  phrasing_ops: 1
  slug: trimble-system-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Actions API from Trimble, for actions.
  name: Trimble Actions API
  phrasing_intents:
  - id: GET/direct/actions/{action_key_value}
    intent: Get an action instance
    question: How do I look up one action instance by its key?
  phrasing_ops: 1
  slug: trimble-actions-api
- baseURL: https://org-api.eu-west-1.connect.trimble.com/v1
  baseurl_source: declared
  description: Mass operations to retrive data in order to reduce chattiness of the client-server communication.
  name: Trimble Batch API
  phrasing_intents:
  - id: BatchGet
    intent: Get many trees or nodes in one request
    question: How do I fetch a large number of trees or nodes in a single request?
  - id: BatchGetNodes
    intent: Batch get nodes from a forest tree
    question: Can I fetch several nodes from one forest tree in one call?
  - id: BatchGetDefinitions
    intent: Batch get property set definitions
    question: How do I fetch several property set definitions at once?
  - id: BatchGetPSets
    intent: Batch fetch property set instances
    question: How do I fetch several property set instances in one request?
  - id: BatchGetPSetsByDef
    intent: Batch get psets of one definition
    question: How do I fetch all instances of a single property set definition?
  phrasing_ops: 5
  slug: trimble-batch-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Change Order Batch Entries API from Trimble, for change order batch entries.
  name: Trimble Change Order Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batch_entries/cache
    intent: List PO change order batch entries
    question: Which purchase order change order batches exist in Vista PO?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batch_entries/cache/search/search
    intent: Search PO change order batch entries
    question: How do I find PO change order batches by PO number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batch_entries/cache/{ryvitId_value}
    intent: Get a PO change order batch entry
    question: What is in one PO change order batch entry?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get a PO change order batch by Ryvit ID
    question: Can I look up a PO change order batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batch_entries/cache/keyid/{KeyID}
    intent: Get a PO change order batch entry by KeyID
    question: How do I pull up a single PO change order batch entry when I only have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a PO change order batch entry by natural key
    question: Can I fetch a PO change order batch entry by its natural key of Co, month, batch and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batch_entries/actions/add
    intent: Add a PO change order batch entry
    question: How do I add a change order entry to an existing PO change order batch?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sl/2/data/co_batch_entries/cache
    intent: List subcontract change order batch entries
    question: Which subcontract change order batches exist in Vista SL?
  phrasing_ops: 14
  slug: trimble-change-order-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Change Order Batches API from Trimble, for change order batches.
  name: Trimble Change Order Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batches/cache
    intent: List PO change order batches
    question: Which purchase order change order batches have been added or modified recently?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batches/cache/search/search
    intent: Search PO change order batches
    question: Can I search PO change order batches by modified date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batches/cache/{ryvitId_value}
    intent: Get a PO change order batch by Ryvit ID
    question: Can I fetch one PO change order batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get a PO change order batch by Ryvit ID
    question: Is there a Ryvit ID lookup for PO change order batches?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batches/cache/keyid/{KeyID}
    intent: Get a purchase order change order batch from cache
    question: How do I fetch a purchase order change order batch by its key ID from cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get a PO change order batch by company, month and batch
    question: Can I fetch a PO change order batch using its company, month and batch ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batches/actions/add
    intent: Add a PO change order batch
    question: How do I add a new purchase order change order batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/co_batches/actions/cancel
    intent: Cancel a PO change order batch
    question: Can I cancel a purchase order change order batch?
  phrasing_ops: 19
  slug: trimble-change-order-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Change Orders API from Trimble, for change orders.
  name: Trimble Change Orders API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/change_orders/cache
    intent: List cached change orders
    question: What change orders exist in the Vista JC cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/change_orders/cache/search/search
    intent: Search change orders in the JC data cache
    question: How do I search the Construction and Labor change orders cache for a customer?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/change_orders/cache/{ryvitId_value}
    intent: Get a cached change order by Ryvit ID
    question: How do I read one change order from the cache using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/change_orders/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached change order by Ryvit ID
    question: Can I fetch a cached change order by its Ryvit ID using the __ryvitId path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/change_orders/cache/keyid/{KeyID}
    intent: Get a JC change order by cache key
    question: How do I fetch a Vista construction change order using its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/change_orders/cache/natural/{JCCo,Job,ACO}
    intent: Get a JC change order by natural key
    question: Can I look up a Vista construction change order by contract, job and ACO?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/change_orders/actions/add
    intent: Add a new contract change order
    question: How do I add a new change order to a job?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/change_orders/actions/add_line
    intent: Add one line to a change order
    question: How do I add a single line to an existing change order?
  phrasing_ops: 39
  slug: trimble-change-orders-api
- baseURL: https://org-api.eu-west-1.connect.trimble.com/v1
  baseurl_source: declared
  description: Mass publishing operations to reduce chattiness of the client-server communication.
  name: Trimble Changeset API
  phrasing_intents:
  - id: Changeset
    intent: Apply a batch of mutations to a tree
    question: How do I upsert a tree and modify its nodes in one atomic batch?
  - id: ChangesetAsync
    intent: Submit a tree changeset for async processing
    question: Can I submit a large tree changeset asynchronously instead of waiting for it to finish?
  - id: GetChangesetStatus
    intent: Check a tree changeset's status
    question: Has my tree changeset finished processing?
  - id: GetChangesetStatus2
    intent: Check a changeset's status
    question: Did my changeset finish processing?
  - id: ChangesetPSets
    intent: Apply a batch of property set changes
    question: How do I insert, update or delete property sets in one request?
  - id: ChangesetPSetsAsync
    intent: Start an async property set changeset
    question: Can I upload a very large property set changeset in chunks?
  - id: GetChangesetStatus
    intent: Check a property set changeset's status
    question: Has my property set changeset finished processing?
  phrasing_ops: 7
  slug: trimble-changeset-api
- baseURL: https://org-api.eu-west-1.connect.trimble.com/v1
  baseurl_source: declared
  description: Operations to control user claims cache used for making access control decisions.
  name: Trimble Claims Cache API
  phrasing_intents:
  - id: Me
    intent: Get the claims for the bearer token
    question: What claims does my bearer token carry?
  phrasing_ops: 1
  slug: trimble-claims-cache-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Company Parameters API from Trimble, for company parameters.
  name: Trimble Company Parameters API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/company_parameters/cache
    intent: List Accounts Payable company parameters
    question: What company parameters are configured for Accounts Payable?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/company_parameters/cache/search/search
    intent: Search Accounts Payable company parameters
    question: How do I find an AP company parameter by its key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/company_parameters/cache/{ryvitId_value}
    intent: Get one AP company parameter by Ryvit ID
    question: How do I fetch a single Accounts Payable company parameter by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/company_parameters/cache/__ryvitId/{ryvitId_value}
    intent: Get one AP company parameter by Ryvit ID (alternate path)
    question: Is there another path to fetch an AP company parameter by Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/company_parameters/cache/keyid/{KeyID}
    intent: Get one AP company parameter by KeyID
    question: How do I find an Accounts Payable company parameter by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/company_parameters/cache/natural/{APCo}
    intent: Get one Vista AP company parameters object
    question: How do I read a single company parameters record from the Vista Accounts Payable cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/company_parameters/cache
    intent: List Accounts Receivable company parameters
    question: What company parameters are configured for Accounts Receivable?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/company_parameters/cache/search/search
    intent: Search Accounts Receivable company parameters
    question: How do I find an AR company parameter by its key?
  phrasing_ops: 78
  slug: trimble-company-parameters-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Compliances API from Trimble, for compliances.
  name: Trimble Compliances API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/compliances/cache
    intent: List purchase order compliance records
    question: Which compliance records are on a purchase order?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/compliances/cache/search/search
    intent: Search purchase order compliance records
    question: How do I find PO compliance records matching a vendor?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/compliances/cache/{ryvitId_value}
    intent: Get a purchase order compliance record
    question: What vendor and expiry does a PO compliance record have?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/compliances/cache/__ryvitId/{ryvitId_value}
    intent: Get a purchase order compliance record by Ryvit ID
    question: Can I look up a PO compliance record by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/compliances/cache/natural/{POCo,PO,CompCode,Seq}
    intent: Get one receiving-compliance record
    question: How do I look up a single receiving compliance on a purchase order?
  - id: GET/direct/subscribers/{subscriber_code}/vista/po/2/data/compliances/cache/keyid/{KeyID}
    intent: Get a PO compliance record from its key ID
    question: Can I fetch a purchase-order compliance by its key ID?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/compliances/actions/add
    intent: Add a compliance record to a purchase order
    question: How do I add a new compliance record to a purchase order?
  - id: POST/direct/subscribers/{subscriber_code}/vista/po/2/data/compliances/actions/change
    intent: Change a PO compliance record
    question: How do I mark a receiving compliance on a purchase order as verified?
  phrasing_ops: 18
  slug: trimble-compliances-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Contracts API from Trimble, for contracts.
  name: Trimble Contracts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts/cache
    intent: List cached job cost contracts (deprecated)
    question: Can I still list job cost contracts from the deprecated cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts/cache/search/search
    intent: Search cached job cost contracts (deprecated)
    question: Can I search the deprecated job cost contract cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts/cache/{ryvitId_value}
    intent: Get a cached job cost contract (deprecated)
    question: Can I still read one job cost contract from the deprecated cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached job cost contract by Ryvit ID (deprecated)
    question: Can I fetch a job cost contract by its Ryvit ID from the deprecated cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts/cache/keyid/{KeyID}
    intent: Get a deprecated JC contract by cache key
    question: How do I read a single job costing contract from the cache by its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts/cache/natural/{JCCo,Contract}
    intent: Get a deprecated JC contract by company and contract
    question: Can I read one job costing contract from the cache using its company code and contract number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts/actions/add
    intent: Add a job cost contract (deprecated)
    question: Can I still create a job cost contract through the deprecated cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/contracts/actions/add_line
    intent: Add a line to a job cost contract (deprecated)
    question: Can I still add a line to a job cost contract through the deprecated cache?
  phrasing_ops: 19
  slug: trimble-contracts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Cost Types API from Trimble, for cost types.
  name: Trimble Cost Types API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_types/cache
    intent: List cost types in Enterprise Manager
    question: What cost types are set up in my Vista Enterprise Manager account?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_types/cache/search/search
    intent: Search cost types in Enterprise Manager
    question: How do I find cost types in Enterprise Manager by name or code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_types/cache/{ryvitId_value}
    intent: Get one cost type by Ryvit ID (EM)
    question: How do I look up a single cost type by its Ryvit ID in Enterprise Manager?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_types/cache/__ryvitId/{ryvitId_value}
    intent: Get a Vista EM cost type by Ryvit ID
    question: How do I look up a Vista EM cost type in the Direct API?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_types/cache/keyid/{KeyID}
    intent: Get an Equipment cost type by KeyID
    question: What are the details of a Vista EM cost type when I already have its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/cost_types/cache/natural/{EMGroup,CostType}
    intent: Get one cost type by natural key (EM)
    question: How do I fetch an Enterprise Manager cost type by its natural key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_types/cache
    intent: List Vista JC cost types
    question: Which cost types exist in the Vista Job Costing program?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/cost_types/cache/search/search
    intent: Search Vista JC cost types
    question: Can I filter Vista Job Costing cost types by name?
  phrasing_ops: 18
  slug: trimble-cost-types-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Customers API from Trimble, for customers.
  name: Trimble Customers API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/customers/cache
    intent: List AR customers from the cache
    question: How do I pull all customers from the AR customer cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/customers/cache/search/search
    intent: Search AR customers in the cache
    question: Can I search the AR customer cache for a customer by name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/customers/cache/{ryvitId_value}
    intent: Get one AR customer by Ryvit ID
    question: How do I look up a single AR customer using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/customers/cache/__ryvitId/{ryvitId_value}
    intent: Get an AR customer by Ryvit ID
    question: Can I fetch an AR customer record using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/customers/cache/keyid/{KeyID}
    intent: Get an Accounts Receivable customer
    question: What are the details of an AR customer in the Vista billing system?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/customers/cache/natural/{CustGroup,Customer}
    intent: Get an AR customer by natural key
    question: Can I fetch an AR customer using its natural key (CustGroup, Customer)?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/customers/actions/add
    intent: Add an AR customer
    question: How do I add a new customer to the AR customer program?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/customers/actions/change
    intent: Update an Accounts Receivable customer
    question: How do I change an existing customer's billing address in Vista AR?
  phrasing_ops: 16
  slug: trimble-customers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Departments API from Trimble, for departments.
  name: Trimble Departments API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/departments/cache
    intent: List Vista EM departments
    question: What departments exist in the Vista EM system for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/departments/cache/search/search
    intent: Search Vista EM departments
    question: How do I search Vista EM departments by name?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/departments/cache/{ryvitId_value}
    intent: Get one Vista EM department
    question: What details are stored for a single Vista EM department?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/departments/cache/__ryvitId/{ryvitId_value}
    intent: Get Vista EM department by Ryvit ID
    question: Is there a way to fetch an EM department using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/departments/cache/keyid/{KeyID}
    intent: Get a construction department from EM
    question: How do I look up an EM construction department by its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/departments/cache/natural/{EMCo,Department}
    intent: Get Vista EM department by natural key
    question: How do I fetch an EM department using its natural key of company and department?
  - id: GET/direct/subscribers/{subscriber_code}/vista/jc/2/data/departments/cache
    intent: List Vista JC departments
    question: What departments exist in the Vista JC system for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/jc/2/data/departments/cache/search/search
    intent: Search Vista JC departments
    question: How do I search Vista JC departments by name?
  phrasing_ops: 24
  slug: trimble-departments-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate equipment profiles. Equipment profiles can be viewed and maintained in the TruckMate Misc. Equipment Profiles application.
  name: Trimble Equipment API
  phrasing_intents:
  - id: GetEquipmentList
    intent: List equipment profiles
    question: Which machines are in my equipment profile list?
  - id: GetEquipment
    intent: Get one equipment profile
    question: How do I look up a single equipment profile by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment/cache
    intent: List cached equipment for a subscriber
    question: How do I get all equipment records from the Vista EM cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment/cache/search/search
    intent: Search cached equipment for a subscriber
    question: How do I search the Vista EM equipment cache for a subscriber?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment/cache/{ryvitId_value}
    intent: Get one cached equipment record by Ryvit ID
    question: How do I fetch a single equipment record from the cache using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment/cache/__ryvitId/{ryvitId_value}
    intent: Get cached equipment by Ryvit ID path
    question: Is there a Ryvit ID path to fetch one cached equipment record?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment/cache/keyid/{KeyID}
    intent: Get cached equipment by KeyID
    question: How do I fetch cached equipment using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/equipment/cache/natural/{EMCo,Equipment}
    intent: Get a cached equipment record
    question: Can I look up a cached piece of equipment by its EMCo and Equipment keys?
  phrasing_ops: 10
  slug: trimble-equipment-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to Group object TC supports max length of 255 characters for group names. Names are validated according to OS supported rules, so ones that contain non-printable ascii or with special mea
  name: Trimble Groups API
  phrasing_intents:
  - id: ListGroupsinaproject
    intent: List groups in a Connect project
    question: Which groups exist in a Connect project?
  - id: CreateaNewGroup
    intent: Create a group in a project
    question: How do I create a new group in a Connect project?
  - id: GetGroupDetails
    intent: Get a group's details
    question: What are the details of a Connect group?
  - id: RenameGroup
    intent: Rename a group
    question: Can I rename an existing group?
  - id: DeleteGroup
    intent: Delete a group
    question: How do I delete a group from a project?
  - id: ListUsersinaGroup
    intent: List users in a group
    question: Who belongs to a particular group?
  - id: Adduserstogroup
    intent: Add users to a group
    question: How do I add people to an existing group?
  - id: Deleteusersfromgroup
    intent: Remove users from a group
    question: How do I take people out of a group?
  phrasing_ops: 21
  slug: trimble-groups-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Insurance Codes API from Trimble, for insurance codes.
  name: Trimble Insurance Codes API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/insurance_codes/cache
    intent: List HQ insurance codes
    question: What insurance codes are available in Vista HQ for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/insurance_codes/cache/search/search
    intent: Search HQ insurance codes
    question: How do I search HQ insurance codes by state or code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/insurance_codes/cache/{ryvitId_value}
    intent: Get an HQ insurance code by Ryvit ID
    question: How do I look up one HQ insurance code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/insurance_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get an HQ insurance code by Ryvit ID path
    question: Is there a path that fetches an HQ insurance code using only its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/insurance_codes/cache/keyid/{KeyID}
    intent: Get an HQ insurance code by its KeyID
    question: Can I pull a single Vista HQ insurance code straight from the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/insurance_codes/cache/natural/{InsCode}
    intent: Get an HQ insurance code by its InsCode
    question: Can I retrieve a cached Vista HQ insurance code using the InsCode itself rather than an ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pr/2/data/insurance_codes/cache
    intent: List PR state insurance codes
    question: What state insurance codes are available in Vista PR for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pr/2/data/insurance_codes/cache/search/search
    intent: Search PR state insurance codes
    question: How do I search PR state insurance codes by state or code?
  phrasing_ops: 12
  slug: trimble-insurance-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Invoice Batch Entries API from Trimble, for invoice batch entries.
  name: Trimble Invoice Batch Entries API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batch_entries/cache
    intent: List AP invoice batch entries
    question: What AP invoice batches have been added to a Vista AP batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batch_entries/cache/search/search
    intent: Search AP invoice batch entries
    question: Which AP invoice batches match a vendor or date range?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batch_entries/cache/{ryvitId_value}
    intent: Get an AP invoice batch entry
    question: How do I look up one AP invoice batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batch_entries/cache/__ryvitId/{ryvitId_value}
    intent: Get an AP invoice batch by Ryvit ID
    question: Can I fetch an AP invoice batch using its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batch_entries/cache/keyid/{KeyID}
    intent: Get an AP invoice batch entry by cache key
    question: Can I look up an accounts payable invoice batch entry by its cache key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batch_entries/cache/natural/{Co,Mth,BatchId,BatchSeq}
    intent: Get a cached AP invoice batch entry by natural key
    question: Can I fetch a Vista AP transaction entry batch record by company, month, batch ID and sequence?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batch_entries/actions/add
    intent: Add an AP invoice batch entry
    question: How do I add an invoice batch entry to an AP batch?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batch_entries/actions/add_attach
    intent: Attach a file to an AP invoice batch header
    question: How do I attach a scanned invoice to an AP invoice batch?
  phrasing_ops: 20
  slug: trimble-invoice-batch-entries-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Invoice Batches API from Trimble, for invoice batches.
  name: Trimble Invoice Batches API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batches/cache
    intent: List AP invoice batches
    question: Which AP invoice batches exist in my Vista AP subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batches/cache/search/search
    intent: Search AP invoice batches
    question: Can I search AP invoice batches by date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batches/cache/{ryvitId_value}
    intent: Get an AP invoice batch by Ryvit ID
    question: How do I fetch one AP invoice batch by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batches/cache/__ryvitId/{ryvitId_value}
    intent: Get an AP invoice batch by Ryvit ID
    question: Can I fetch an AP invoice batch using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batches/cache/keyid/{KeyID}
    intent: Get a cached AP batch by its KeyID
    question: Can I fetch a cached AP Entry batch using just its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batches/cache/natural/{Co,Mth,BatchId}
    intent: Get an AP invoice batch by natural key
    question: How do I open an AP invoice batch in the company and month it belongs to?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batches/actions/add
    intent: Add an AP invoice batch
    question: How do I add a new invoice batch to the AP subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/inv_batches/actions/cancel
    intent: Cancel an AP invoice batch
    question: How do I cancel an invoice batch in the AP subscriber?
  phrasing_ops: 21
  slug: trimble-invoice-batches-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Invoice Headers API from Trimble, for invoice headers.
  name: Trimble Invoice Headers API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_headers/cache
    intent: List cached AP invoice headers
    question: How do I pull all posted AP invoice headers from the cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_headers/cache/search/search
    intent: Search cached AP invoice headers
    question: Can I search posted AP invoice headers by vendor or invoice number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_headers/cache/{ryvitId_value}
    intent: Get one AP invoice header by Ryvit ID
    question: How do I fetch a single posted AP invoice header by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_headers/cache/__ryvitId/{ryvitId_value}
    intent: Get one AP invoice header by Ryvit ID path
    question: Is there a path that fetches an AP invoice header using its Ryvit ID in the path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_headers/cache/keyid/{KeyID}
    intent: Get an Accounts Payable invoice header by cache key
    question: Can I look up an Accounts Payable invoice header by its cache key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_headers/cache/natural/{APCo,Mth,APTrans}
    intent: Get one AP invoice header by natural key
    question: Can I fetch a posted AP invoice header using its natural key APCo, Mth and APTrans?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoice_headers/actions/refresh_cache
    intent: Refresh the AP invoice header cache
    question: How do I force a refresh of the posted AP invoice header cache?
  - id: GET/direct/subscribers/{subscriber_code}/vista/sm/2/data/invoice_headers/cache
    intent: List cached SM invoice headers
    question: How do I pull all customer invoice headers from the cache?
  phrasing_ops: 13
  slug: trimble-invoice-headers-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Invoices API from Trimble, for invoices.
  name: Trimble Invoices API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoices/cache
    intent: List accounts payable invoices from the cache
    question: What AP invoices have been processed and cached for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoices/cache/search/search
    intent: Search cached AP invoices
    question: Can I search cached AP invoices by vendor or invoice number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoices/cache/{ryvitId_value}
    intent: Get one cached AP invoice by Ryvit ID
    question: How do I fetch a single cached AP invoice by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoices/cache/__ryvitId/{ryvitId_value}
    intent: Look up a purchased invoice by its Ryvit ID (AP)
    question: How do I pull a purchased Vista AP invoice from its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoices/cache/keyid/{KeyID}
    intent: Get a cached AP invoice by Key ID
    question: Can I retrieve a processed AP invoice from the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoices/cache/natural/{APCo,Mth,APTrans}
    intent: Get one cached AP invoice by natural key
    question: Can I fetch a cached AP invoice using its natural key (APCo, Mth, APTrans)?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoices/actions/refresh_cache
    intent: Refresh the cached AP invoices
    question: How do I force a refresh of the cached AP invoices?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ap/2/data/invoices/actions/update_discount_offered
    intent: Update the discount offered on an AP invoice line
    question: How do I record a discount offered on an AP invoice line?
  phrasing_ops: 14
  slug: trimble-invoices-api
- baseURL: https://app.connect.trimble.com/v1/issues
  baseurl_source: declared
  description: The Issues API from Trimble, for issues.
  name: Trimble Issues API
  phrasing_intents:
  - id: getIssueById
    intent: Get an issue's details
    question: How do I read the details of one issue in a project?
  - id: updateIssuesById
    intent: Update an issue's details
    question: How do I change the status or priority of an issue?
  - id: deleteIssuesById
    intent: Delete an issue
    question: How do I delete an issue from a project?
  - id: listIssues
    intent: List active issues in a context
    question: Which issues are open in a project right now?
  - id: createIssue
    intent: Create a new issue
    question: How do I create a new issue in a project?
  - id: getBulkIssueAccess
    intent: Check access to many issues at once
    question: Can I check what actions I have on a batch of issues?
  - id: getIssuePermissions
    intent: Get an issue's permissions
    question: Who has edit and view access to a specific issue?
  - id: patchIssuePermissions
    intent: Replace an issue's explicit ACL
    question: How do I fully replace the explicit ACL on an issue?
  phrasing_ops: 17
  slug: trimble-issues-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The login authentication endpoints are used to generate a JWT (JSON Web Token) to be used as the authorization bearer token for subsequent API calls. Web users and their login credentials are configur
  name: Trimble Login API
  phrasing_intents:
  - id: GetAuth
    intent: Renew a login session JWT
    question: How do I get a new JWT with an updated expiry time?
  - id: PostAuth
    intent: Generate a login JWT
    question: How do I get a JWT to call the TruckMate API?
  phrasing_ops: 2
  slug: trimble-login-api
- baseURL: https://org-api.eu-west-1.connect.trimble.com/v1
  baseurl_source: declared
  description: Miscallaneous service-level methods.
  name: Trimble Misc API
  phrasing_intents:
  - id: LandingPage
    intent: Open the API landing page
    question: Where is the API documentation hosted?
  - id: xdomain
    intent: Use the CORS xdomain proxy
    question: How do I avoid CORS pre-flight requests in a web app?
  phrasing_ops: 2
  slug: trimble-misc-api
- baseURL: https://org-api.eu-west-1.connect.trimble.com/v1
  baseurl_source: declared
  description: Operations for working with change notifications.
  name: Trimble Notifications API
  phrasing_intents:
  - id: Subscribe
    intent: Get the subscription URL for notifications
    question: How do I connect to the notifications websocket?
  phrasing_ops: 1
  slug: trimble-notifications-api
- baseURL: https://app.connect.trimble.com/tc/api/2.0
  baseurl_source: declared
  description: APIs related to Projects TC supports max length of 255 characters for project names. Names are validated according to OS supported rules, so ones that contain non-printable ascii or with special meani
  name: Trimble Projects API
  phrasing_intents:
  - id: ListAllProjectsV21
    intent: List projects with v2.1 pagination
    question: How do I page through all my projects with the v2.1 API?
  - id: ListallProjects
    intent: List projects with file counts
    question: How many files and folders does each of my projects contain?
  - id: CreateaNewProject
    intent: Create a new project
    question: How do I create a new Trimble Connect project?
  - id: RequestProjectAccess
    intent: Request access to a project
    question: How do I ask to join a project I'm not part of?
  - id: cloneProject
    intent: Clone an existing project
    question: How do I copy an existing project with its users and settings?
  - id: getProjectCloneDetails
    intent: Check a project clone's status
    question: Has my project clone finished?
  - id: ListAllProjectsMini
    intent: List projects the current user belongs to
    question: Which projects am I a member of?
  - id: GetProjectDetails
    intent: Get a project's details
    question: How do I see the full details of one project?
  phrasing_ops: 29
  slug: trimble-projects-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate reason codes. Reason codes can be viewed and maintained in the TruckMate Codes Maintenance application.
  name: Trimble Reason Codes API
  phrasing_intents:
  - id: GetSFReasonCodes
    intent: List service failure reason codes
    question: What service failure reason codes are set up in TruckMate?
  - id: PostReasonCodes
    intent: Create service failure reason codes
    question: How do I add a new service failure reason code?
  - id: GetSFReasonCode
    intent: Get a service failure reason code
    question: What description and delivery offset does a given reason code have?
  - id: PutReasonCode
    intent: Update a service failure reason code
    question: How do I change the description or delivery offset of a reason code?
  - id: DeleteReasonCode
    intent: Delete a service failure reason code
    question: How do I remove a service failure reason code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reason_codes/cache
    intent: List cached reason codes for a subscriber
    question: What reason codes are cached for my Vista HQ subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/hq/2/data/reason_codes/cache/search/search
    intent: Search cached reason codes for a subscriber
    question: Which reason codes have been updated since a certain date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/hq/2/data/reason_codes/cache/{ryvitId_value}
    intent: Get a cached reason code by Ryvit ID
    question: How do I fetch one cached reason code by its Ryvit ID?
  phrasing_ops: 11
  slug: trimble-reason-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves TruckMate status codes. Status codes can be viewed and maintained in the TruckMate Codes Maintenance application.
  name: Trimble Status Codes API
  phrasing_intents:
  - id: GetStatuses
    intent: List status codes
    question: What status codes have been set up for my trucking fleet?
  - id: GetStatus
    intent: Get a status code
    question: What does a particular status code mean?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/status_codes/cache
    intent: List cached status codes
    question: Which status codes have changed since a given date?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/status_codes/cache/search/search
    intent: Search cached status codes
    question: Can I search cached status codes by key?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/status_codes/cache/{ryvitId_value}
    intent: Get a cached status code by Ryvit ID
    question: Can I fetch one cached status code by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/status_codes/cache/__ryvitId/{ryvitId_value}
    intent: Get a cached status code by Ryvit ID path
    question: Is there a Ryvit ID path to fetch a single cached status code?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/status_codes/cache/keyid/{KeyID}
    intent: Get a cached PM status code by KeyID
    question: How do I pull a single Vista PM status ID from the cache when I already know its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/status_codes/cache/natural/{Status}
    intent: Get a cached PM status code by Status value
    question: Can I find a cached Vista PM status ID by its Status value rather than a KeyID?
  phrasing_ops: 8
  slug: trimble-status-codes-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Subcontracts API from Trimble, for subcontracts.
  name: Trimble Subcontracts API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/subcontracts/cache
    intent: List cached PM subcontract items
    question: What subcontract items are in the PM subcontract cache for my subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/subcontracts/cache/search/search
    intent: Search cached PM subcontract items
    question: How do I find PM subcontract items matching a filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/subcontracts/cache/{ryvitId_value}
    intent: Get one PM subcontract item by Ryvit ID
    question: Can I fetch a single PM subcontract item by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/subcontracts/cache/__ryvitId/{ryvitId_value}
    intent: Get one PM subcontract item by Ryvit ID (alternate path)
    question: Is there another path to fetch a PM subcontract item by its Ryvit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/subcontracts/cache/keyid/{KeyID}
    intent: Get one PM subcontract from cache by KeyID
    question: How do I look up a PM subcontract in the cache using its KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/pm/2/data/subcontracts/cache/natural/{SLCo,SL}
    intent: Get one PM subcontract from cache by natural key
    question: How do I fetch a PM subcontract by its natural key (SLCo, SL)?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/subcontracts/actions/add
    intent: Add a non-interfaced PM subcontract item
    question: How do I add a new subcontract item to a PM project without interfacing it immediately?
  - id: POST/direct/subscribers/{subscriber_code}/vista/pm/2/data/subcontracts/actions/chg_non-intfc_item
    intent: Change a non-interfaced PM subcontract item
    question: How do I edit a subcontract item that hasn't been interfaced yet?
  phrasing_ops: 18
  slug: trimble-subcontracts-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Transactions API from Trimble, for transactions.
  name: Trimble Transactions API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/transactions/cache
    intent: List accounts receivable transactions
    question: How do I pull all accounts receivable transactions for a subscriber?
  - id: POST/direct/subscribers/{subscriber_code}/vista/ar/2/data/transactions/cache/search/search
    intent: Search accounts receivable transactions
    question: How do I search AR transactions by customer or date?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/transactions/cache/{ryvitId_value}
    intent: Get an AR transaction by ID
    question: How do I fetch one accounts receivable transaction by its ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/transactions/cache/__ryvitId/{ryvitId_value}
    intent: Get an AR transaction by Ryvit ID
    question: How do I fetch an AR transaction using its Ryvit ID path?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/transactions/cache/keyid/{KeyID}
    intent: Get an accounts receivable transaction by cache key
    question: Is there a cached AR transaction matching a particular KeyID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/ar/2/data/transactions/cache/natural/{ARCo,Mth,ARTrans}
    intent: Get an accounts receivable transaction by natural key
    question: Can I look up an AR transaction by company, month and transaction number?
  - id: GET/direct/subscribers/{subscriber_code}/vista/gl/2/data/transactions/cache
    intent: List general ledger transactions
    question: How do I pull all processed general ledger transactions?
  - id: POST/direct/subscribers/{subscriber_code}/vista/gl/2/data/transactions/cache/search/search
    intent: Search general ledger transactions
    question: How do I search GL transactions by account or date?
  phrasing_ops: 12
  slug: trimble-transactions-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves user field records for finance-related sources.
  name: Trimble User Fields Data API
  phrasing_intents:
  - id: GetFinanceUserFieldsData
    intent: Read user field data for a source
    question: What user fields are set on an AP invoice?
  - id: PutFinanceUserFieldsData
    intent: Update a user field on a source
    question: How do I change a user field on an AP invoice?
  phrasing_ops: 2
  slug: trimble-user-fields-data-api
- baseURL: https://tmm-api-local.fieldsystems.trimble.com:9638
  baseurl_source: declared
  description: The User Info API from Trimble, for user info.
  name: Trimble User Info API
  phrasing_intents:
  - id: UserInfoController_GetUserInfoAsync
    intent: Get my user information
    question: What user information is stored for me in Mobile Manager?
  phrasing_ops: 1
  slug: trimble-user-info-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves, creates, updates and deletes TruckMate vendor profiles. Vendor profiles can be viewed and maintained in the TruckMate Customer & Vendor Profiles application.
  name: Trimble Vendors API
  phrasing_intents:
  - id: GetVendors
    intent: List vendors
    question: Which carriers are set up as vendors in TruckMate?
  - id: PostVendors
    intent: Create vendors
    question: How do I add a new carrier as a vendor?
  - id: GetVendor
    intent: Get a vendor
    question: What are the details of one vendor?
  - id: PutVendors
    intent: Update a vendor
    question: How do I change a vendor's address or phone number?
  - id: DeleteVendor
    intent: Delete a vendor
    question: How do I remove a vendor from TruckMate?
  - id: VendorsGetAChargeCodes
    intent: List a vendor's accessorial charges
    question: What accessorial charges are set up for a vendor?
  - id: VendorsPostAChargeCodes
    intent: Add accessorial charges to a vendor
    question: How do I add a new accessorial charge code to a vendor?
  - id: VendorsDeleteAllVendorAChargeCodes
    intent: Delete all accessorial charges from a vendor
    question: How do I clear every accessorial charge code from a vendor?
  phrasing_ops: 76
  slug: trimble-vendors-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The version endpoint allows the ART server version information to be retrieved. This will include the version number of the TruckMate ART Server (Windows Service) application.
  name: Trimble Version API
  phrasing_intents:
  - id: GetVersion
    intent: Get the ART server version
    question: Which version of the ART server is running?
  phrasing_ops: 1
  slug: trimble-version-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: Retrieves identity of the user associated with the provided authorization method.
  name: Trimble Whoami API
  phrasing_intents:
  - id: GetWhoAmI
    intent: Get the authenticated user
    question: Which user is my current authorization token authenticated as?
  phrasing_ops: 1
  slug: trimble-whoami-api
- baseURL: https://pcmiler.alk.com/APIs/REST/v1.0/Service.svc
  baseurl_source: declared
  description: The Work Orders API from Trimble, for work orders.
  name: Trimble Work Orders API
  phrasing_intents:
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/work_orders/cache
    intent: List equipment maintenance work orders
    question: What work orders exist in the equipment maintenance cache?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/work_orders/cache/search/search
    intent: Search equipment maintenance work orders
    question: How do I search equipment maintenance work orders by filter?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/work_orders/cache/{ryvitId_value}
    intent: Get an equipment maintenance work order
    question: What are the details of one equipment maintenance work order?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/work_orders/cache/__ryvitId/{ryvitId_value}
    intent: Get an equipment maintenance work order by RyVit ID
    question: Can I look up an equipment maintenance work order using its RyVit ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/work_orders/cache/keyid/{KeyID}
    intent: Get a cached EM work order by cache key
    question: How do I get a Vista EM work order from the cache using its key ID?
  - id: GET/direct/subscribers/{subscriber_code}/vista/em/2/data/work_orders/cache/natural/{EMCo,WorkOrder}
    intent: Get a cached EM work order by company and number
    question: How do I pull a cached equipment maintenance work order using its EM company and work order number?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/work_orders/actions/add
    intent: Add an equipment maintenance work order
    question: How do I create a new equipment maintenance work order?
  - id: POST/direct/subscribers/{subscriber_code}/vista/em/2/data/work_orders/actions/add_item
    intent: Add an item to an equipment maintenance work order
    question: How do I add a part or labor item to an existing equipment maintenance work order?
  phrasing_ops: 19
  slug: trimble-work-orders-api
artifact_total: 598
collections:
- collection_type: open
  name: Trimble Connect BCF Topics API
  slug: open-trimble-bcf-topics-api
- collection_type: open
  name: Trimble Connect API
  slug: open-trimble-connect
- collection_type: open
  name: Trimble Connect BCF Topics Files API
  slug: open-trimble-files-api
- collection_type: open
  name: Trimble Connect BCF Topics Geocoding API
  slug: open-trimble-geocoding-api
- collection_type: open
  name: Trimble Maps API
  slug: open-trimble-maps
- collection_type: open
  name: Trimble Connect BCF Topics Projects API
  slug: open-trimble-projects-api
- collection_type: open
  name: Trimble Connect BCF Topics Routing API
  slug: open-trimble-routing-api
- collection_type: open
  name: Trimble Connect BCF Topics Users API
  slug: open-trimble-users-api
common:
- group: design
  href: https://artifacts.apis.io/trimble/rules/trimble-rules.yml
  title: ''
  type: Spectral
  url: rules/trimble-rules.yml
- group: design
  href: https://artifacts.apis.io/trimble/rules/trimble-openapi-spectral-rules-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/trimble-openapi-spectral-rules-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/trimble/rules/trimble-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/trimble-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/trimble/json-ld/trimble-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trimble-context.jsonld
- group: agent
  href: https://artifacts.apis.io/trimble/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trimble/data-model/trimble-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trimble-data-model.yml
- group: design
  href: https://artifacts.apis.io/trimble/components/trimble-components.yml
  title: ''
  type: Components
  url: components/trimble-components.yml
- group: operate
  href: https://artifacts.apis.io/trimble/changelog/trimble-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trimble-changelog.yml
- group: design
  href: https://artifacts.apis.io/trimble/conventions/trimble-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trimble-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trimble.com/
- group: operate
  href: https://artifacts.apis.io/trimble/lifecycle/trimble-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/trimble-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.developer.trimble.com
- group: design
  href: https://artifacts.apis.io/trimble/lifecycle/trimble-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trimble-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trimble/errors/trimble-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trimble-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trimble/conformance/trimble-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trimble-conformance.yml
- group: other
  href: https://artifacts.apis.io/trimble/wsdl/trimble-pcmiler-rest-wsdl0.wsdl
  title: ''
  type: WSDL
  url: wsdl/trimble-pcmiler-rest-wsdl0.wsdl
- group: other
  href: https://artifacts.apis.io/trimble/overlays/trimble-connect-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trimble-connect-core-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trimble/llms/trimble-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trimble-llms.txt
- group: build
  href: https://artifacts.apis.io/trimble/mcp/trimble-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/trimble-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trimble/mcp/trimble-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trimble-mcp.yml
- group: other
  href: https://artifacts.apis.io/trimble/hosts/trimble-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trimble-hosts.yml
- group: build
  href: https://artifacts.apis.io/trimble/integrations/trimble-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/trimble-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trimble/vendors/trimble-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trimble-vendors.yml
- group: build
  href: https://artifacts.apis.io/trimble/packages/trimble-packages.yml
  title: ''
  type: SDKs
  url: packages/trimble-packages.yml
- group: build
  href: https://artifacts.apis.io/trimble/packages/trimble-packages.yml
  title: ''
  type: Packages
  url: packages/trimble-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://community.trimble.com/HigherLogic/Security/OIDC/SignIn.aspx?ReturnUrl=https%3a%2f%2fcommunity.trimble.com%2fhome
- group: auth
  href: https://artifacts.apis.io/trimble/scopes/trimble-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trimble-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/trimble/plans/trimble-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trimble-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trimble/rate-limits/trimble-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trimble-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trimble/finops/trimble-finops.yml
  title: ''
  type: FinOps
  url: finops/trimble-finops.yml
- group: other
  href: https://artifacts.apis.io/trimble/capabilities/trimble-capability-edges.yml
  title: Trimble Business Capability Map
  type: CapabilityMap
  url: capabilities/trimble-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trimble/agentic-access/trimble-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trimble-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trimble/security/trimble-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trimble-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trimble/security/trimble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trimble-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trimble/authentication/trimble-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trimble-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trimble
- group: company
  title: ''
  type: Website
  url: https://www.trimble.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.trimble.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://developer.trimble.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.trimble.com/docs/console/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.trimble.com/pricing
- group: start
  title: ''
  type: Login
  url: https://console.developer.trimble.com
- group: operate
  title: ''
  type: Support
  url: https://www.trimble.com/en/support
- group: operate
  title: ''
  type: Community
  url: https://networkcommunity.trimble.com/trimble-developer-788
- group: company
  title: ''
  type: Newsroom
  url: https://news.trimble.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trimble-oss
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trimble.com/en/legal/terms-and-conditions/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trimble.com/en/our-commitment/responsible-business/data-privacy-and-security/data-privacy-center/privacy-notice
- group: auth
  title: ''
  type: Authentication
  url: https://developer.trimble.com/docs/authentication
- group: other
  title: ''
  type: Marketplace
  url: https://developer.trimble.com/docs/marketplace
- group: other
  title: ''
  type: DesignSystem
  url: https://modus.trimble.com/
- group: company
  title: ''
  type: Blog
  url: https://www.trimble.com/en/blog/trimble
- group: design
  href: https://artifacts.apis.io/trimble/vocabulary/trimble-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trimble-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trimble/json-ld/trimble-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/trimble-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://www.trimble.com/en/partners
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/trimble-oss/openapi-spectral-rules/blob/b2d1164182a2d1799f8e4cbf8089bf53b9077804/spectral.yaml
created: '2026-05-03'
description: Trimble Inc. is a global technology company that provides advanced positioning, navigation, and data analytics solutions across construction, agriculture, transportation, and geospatial industries. Founded in 1978 as Trimble Navigation Limited, the company integrates GPS, laser, optical, and inertial technologies with software and services. Trimble's developer platform spans construction collaboration (Trimble Connect), commercial vehicle routing (PC*MILER, Trimble Maps), building information modeling (Tekla, SketchUp), fleet management (TruckMate, TMT, CoPilot), precision positioning (Mobile Manager, TAP Store), and construction ERP (Viewpoint). Publicly traded on NASDAQ as TRMB.
examples:
- key_count: 2
  name: Trimble Connect Create Bcf Topic Example
  slug: trimble-connect-create-bcf-topic-example
- key_count: 2
  name: Trimble Connect List Projects Example
  slug: trimble-connect-list-projects-example
- key_count: 2
  name: Trimble Maps Calculate Route Example
  slug: trimble-maps-calculate-route-example
- key_count: 2
  name: Trimble Maps Geocode Address Example
  slug: trimble-maps-geocode-address-example
finops:
- has_sources: true
  method: derived
  name: Trimble Finops
  primary_unit: ''
  service_category: ''
  slug: trimble-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trimble.png
json_schemas:
- name: AddressResponse
  property_count: 6
  slug: trimble-addressresponse
- name: AntennaInfoSchema
  property_count: 5
  slug: trimble-antenna-info-schema
- name: apInvoice
  property_count: 30
  slug: trimble-ap-invoice
- name: barcode
  property_count: 50
  slug: trimble-barcode
- name: The tree changeset response.
  property_count: 13
  slug: trimble-changeset-response-inline
- name: The status of changeset processing.
  property_count: 13
  slug: trimble-changeset-response
- name: check
  property_count: 33
  slug: trimble-check
- name: ConfigurationResponse
  property_count: 11
  slug: trimble-configuration-response
- name: container
  property_count: 84
  slug: trimble-container
- name: Coords
  property_count: 2
  slug: trimble-coords
- name: CorrectionSourceSchema
  property_count: 6
  slug: trimble-correction-source-schema
- name: CreateTopicDto
  property_count: 19
  slug: trimble-create-topic-dto
- name: The tree descriptor returned from the tree creation request. Might include the collection of deeply inserted nodes if were requested. If some nodes insertion failed with errors or because of throttling they are returned in `nodes.unprocessed` collection with error codes. If there were too many nodes in request to execute synchronously then asynchronous operation (changeset) is initiated and the descriptor is returned in the `nodes.async` property.
  property_count: 17
  slug: trimble-create-tree-response
- name: Createa2DViewRequest
  property_count: 10
  slug: trimble-createa2-dview-request
- name: data_adj_batch_entries_withKeys
  property_count: 33
  slug: trimble-data-adj-batch-entries-with-keys
- name: data_appd_change_orders_withKeys
  property_count: 36
  slug: trimble-data-appd-change-orders-with-keys
- name: data_attachment_files_withKeys
  property_count: 7
  slug: trimble-data-attachment-files-with-keys
- name: data_attachment_options_withKeys
  property_count: 23
  slug: trimble-data-attachment-options-with-keys
- name: data_attachment_types_withKeys
  property_count: 9
  slug: trimble-data-attachment-types-with-keys
- name: data_attachments_withKeys
  property_count: 19
  slug: trimble-data-attachments-with-keys
- name: data_automatic_earnings_withKeys
  property_count: 34
  slug: trimble-data-automatic-earnings-with-keys
- name: data_batch_entries_withKeys
  property_count: 57
  slug: trimble-data-batch-entries-with-keys
- name: data_batch_entry_lines_withKeys
  property_count: 139
  slug: trimble-data-batch-entry-lines-with-keys
- name: data_bill_of_mat_overs_withKeys
  property_count: 11
  slug: trimble-data-bill-of-mat-overs-with-keys
- name: data_change_orders_withKeys
  property_count: 25
  slug: trimble-data-change-orders-with-keys
- name: data_chart_of_accounts_withKeys
  property_count: 26
  slug: trimble-data-chart-of-accounts-with-keys
- name: data_co_batch_entries_withKeys
  property_count: 35
  slug: trimble-data-co-batch-entries-with-keys
- name: data_codes_withKeys
  property_count: 14
  slug: trimble-data-codes-with-keys
- name: data_company_parameters_withKeys
  property_count: 112
  slug: trimble-data-company-parameters-with-keys
- name: data_compliance_groups_withKeys
  property_count: 9
  slug: trimble-data-compliance-groups-with-keys
- name: data_compliances_withKeys
  property_count: 17
  slug: trimble-data-compliances-with-keys
- name: data_component_transfers_withKeys
  property_count: 25
  slug: trimble-data-component-transfers-with-keys
- name: data_contacts_withKeys
  property_count: 25
  slug: trimble-data-contacts-with-keys
- name: data_contract_cls_batches_withKeys
  property_count: 21
  slug: trimble-data-contract-cls-batches-with-keys
- name: data_contract_cls_entries_withKeys
  property_count: 17
  slug: trimble-data-contract-cls-entries-with-keys
- name: data_cost_detail_period_withKeys
  property_count: 32
  slug: trimble-data-cost-detail-period-with-keys
- name: data_cost_detail_withKeys
  property_count: 108
  slug: trimble-data-cost-detail-with-keys
- name: data_cost_details_withKeys
  property_count: 67
  slug: trimble-data-cost-details-with-keys
- name: data_cost_types_withKeys
  property_count: 16
  slug: trimble-data-cost-types-with-keys
- name: data_crew_timesheets_withKeys
  property_count: 50
  slug: trimble-data-crew-timesheets-with-keys
- name: data_distribution_codes_withKeys
  property_count: 9
  slug: trimble-data-distribution-codes-with-keys
- name: data_employee_daily_times_withKeys
  property_count: 27
  slug: trimble-data-employee-daily-times-with-keys
- name: data_employee_dedn_liabs_withKeys
  property_count: 56
  slug: trimble-data-employee-dedn-liabs-with-keys
- name: data_employee_leave_history_withKeys
  property_count: 23
  slug: trimble-data-employee-leave-history-with-keys
- name: data_equipment_depreciation_withKeys
  property_count: 26
  slug: trimble-data-equipment-depreciation-with-keys
- name: data_equipment_warranties_withKeys
  property_count: 35
  slug: trimble-data-equipment-warranties-with-keys
- name: data_escalation_indexes_withKeys
  property_count: 15
  slug: trimble-data-escalation-indexes-with-keys
- name: data_escalation_materials_withKeys
  property_count: 12
  slug: trimble-data-escalation-materials-with-keys
- name: data_fuel_batch_entries_withKeys
  property_count: 91
  slug: trimble-data-fuel-batch-entries-with-keys
- name: data_imp_est_materials_v2_withKeys
  property_count: 44
  slug: trimble-data-imp-est-materials-v2-with-keys
- name: data_imp_est_materials_withKeys
  property_count: 43
  slug: trimble-data-imp-est-materials-with-keys
- name: data_inquiries_withKeys
  property_count: 17
  slug: trimble-data-inquiries-with-keys
- name: data_inquiry_data_withKeys
  property_count: 4
  slug: trimble-data-inquiry-data-with-keys
- name: data_inquiry_runs_withKeys
  property_count: 7
  slug: trimble-data-inquiry-runs-with-keys
- name: data_intercomp_accounts_withKeys
  property_count: 10
  slug: trimble-data-intercomp-accounts-with-keys
- name: data_inv_batch_entries_withKeys
  property_count: 43
  slug: trimble-data-inv-batch-entries-with-keys
- name: data_invoice_batches_withKeys
  property_count: 21
  slug: trimble-data-invoice-batches-with-keys
- name: data_invoice_holds_withKeys
  property_count: 8
  slug: trimble-data-invoice-holds-with-keys
- name: data_invoice_line_details_withKeys
  property_count: 36
  slug: trimble-data-invoice-line-details-with-keys
- name: data_leave_batch_entries_withKeys
  property_count: 35
  slug: trimble-data-leave-batch-entries-with-keys
- name: data_location_cat_over_withKeys
  property_count: 28
  slug: trimble-data-location-cat-over-with-keys
- name: data_location_co_cat_over_withKeys
  property_count: 26
  slug: trimble-data-location-co-cat-over-with-keys
- name: data_location_transfers_withKeys
  property_count: 22
  slug: trimble-data-location-transfers-with-keys
- name: data_material_categories_withKeys
  property_count: 10
  slug: trimble-data-material-categories-with-keys
- name: data_pend_change_orders_withKeys
  property_count: 36
  slug: trimble-data-pend-change-orders-with-keys
- name: data_potential_projects_withKeys
  property_count: 75
  slug: trimble-data-potential-projects-with-keys
- name: data_prior_years_activity_withKeys
  property_count: 12
  slug: trimble-data-prior-years-activity-with-keys
- name: data_project_phases_withKeys
  property_count: 19
  slug: trimble-data-project-phases-with-keys
- name: data_projection_notes_withKeys
  property_count: 9
  slug: trimble-data-projection-notes-with-keys
- name: data_projection_totals_withKeys
  property_count: 11
  slug: trimble-data-projection-totals-with-keys
- name: data_quote_prc_override_withKeys
  property_count: 19
  slug: trimble-data-quote-prc-override-with-keys
- name: data_receivable_types_withKeys
  property_count: 18
  slug: trimble-data-receivable-types-with-keys
- name: data_rel_ret_bat_entries_withKeys
  property_count: 21
  slug: trimble-data-rel-ret-bat-entries-with-keys
- name: data_rel_retainage_batch_withKeys
  property_count: 21
  slug: trimble-data-rel-retainage-batch-with-keys
- name: data_resource_dependents_withKeys
  property_count: 27
  slug: trimble-data-resource-dependents-with-keys
- name: data_resource_emp_history_withKeys
  property_count: 14
  slug: trimble-data-resource-emp-history-with-keys
- name: data_resource_scheduling_withKeys
  property_count: 19
  slug: trimble-data-resource-scheduling-with-keys
- name: data_resource_slry_histry_withKeys
  property_count: 20
  slug: trimble-data-resource-slry-histry-with-keys
- name: data_security_groups_withKeys
  property_count: 9
  slug: trimble-data-security-groups-with-keys
- name: data_service_site_headers_withKeys
  property_count: 43
  slug: trimble-data-service-site-headers-with-keys
- name: data_serviceable_items_withKeys
  property_count: 24
  slug: trimble-data-serviceable-items-with-keys
- name: data_shipping_locations_withKeys
  property_count: 17
  slug: trimble-data-shipping-locations-with-keys
- name: data_sl_batch_entries_withKeys
  property_count: 43
  slug: trimble-data-sl-batch-entries-with-keys
- name: data_subcontracts_withKeys
  property_count: 40
  slug: trimble-data-subcontracts-with-keys
- name: data_ticket_batch_entries_withKeys
  property_count: 193
  slug: trimble-data-ticket-batch-entries-with-keys
- name: data_ticket_batches_withKeys
  property_count: 20
  slug: trimble-data-ticket-batches-with-keys
- name: data_trans_batch_entries_withKeys
  property_count: 23
  slug: trimble-data-trans-batch-entries-with-keys
- name: data_transaction_lines_withKeys
  property_count: 73
  slug: trimble-data-transaction-lines-with-keys
- name: data_transactions_withKeys
  property_count: 23
  slug: trimble-data-transactions-with-keys
- name: data_transfer_bat_entries_withKeys
  property_count: 21
  slug: trimble-data-transfer-bat-entries-with-keys
- name: data_ud_table_data_withKeys
  property_count: 4
  slug: trimble-data-ud-table-data-with-keys
- name: data_ud_tables_withKeys
  property_count: 19
  slug: trimble-data-ud-tables-with-keys
- name: data_unapproved_invoices_withKeys
  property_count: 43
  slug: trimble-data-unapproved-invoices-with-keys
- name: data_wo_scopes_withKeys
  property_count: 70
  slug: trimble-data-wo-scopes-with-keys
- name: data_work_order_quotes_withKeys
  property_count: 49
  slug: trimble-data-work-order-quotes-with-keys
- name: data_work_orders_withKeys
  property_count: 36
  slug: trimble-data-work-orders-with-keys
- name: The pset definition.
  property_count: 14
  slug: trimble-definition-response
- name: detail
  property_count: 102
  slug: trimble-detail
- name: DirectionStep
  property_count: 6
  slug: trimble-directionstep
- name: driverDeduction
  property_count: 28
  slug: trimble-driver-deduction
- name: driverPayment
  property_count: 64
  slug: trimble-driver-payment
- name: ErrorResponse
  property_count: 3
  slug: trimble-errorresponse
- name: ExtensionsDto
  property_count: 16
  slug: trimble-extensions-dto
- name: extensions_GET_Connect
  property_count: 16
  slug: trimble-extensions-get-connect
- name: File
  property_count: 13
  slug: trimble-file
- name: FileListResponse
  property_count: 3
  slug: trimble-filelistresponse
- name: GeocodeResponse
  property_count: 8
  slug: trimble-geocoderesponse
- name: GetAvailableRegionsResponse
  property_count: 20
  slug: trimble-get-available-regions-response
- name: GetProjectSettingsResponse
  property_count: 5
  slug: trimble-get-project-settings-response
- name: HierarchyRelationsResponse
  property_count: 5
  slug: trimble-hierarchy-relations-response
- name: intermodal
  property_count: 77
  slug: trimble-intermodal
- name: IssueAccessResponse
  property_count: 3
  slug: trimble-issue-access-response
- name: IssuePermissions
  property_count: 4
  slug: trimble-issue-permissions
- name: IssueRequest
  property_count: 14
  slug: trimble-issue-request
- name: IssueResponse
  property_count: 22
  slug: trimble-issue-response
- name: IssueUpdateRequest
  property_count: 13
  slug: trimble-issue-update-request
- name: The library descriptor
  property_count: 11
  slug: trimble-library-response
- name: ListItemsinaFolderResponseV21
  property_count: 20
  slug: trimble-list-itemsina-folder-response-v21
- name: ListProjectUsersResponse
  property_count: 17
  slug: trimble-list-project-users-response
- name: Member
  property_count: 5
  slug: trimble-member
- name: MemberListResponse
  property_count: 2
  slug: trimble-memberlistresponse
- name: MileageResponse
  property_count: 4
  slug: trimble-mileageresponse
- name: ModelEntity
  property_count: 9
  slug: trimble-model-entity
- name: ModelInfoResponse
  property_count: 12
  slug: trimble-model-info-response
- name: The node of the tree.
  property_count: 16
  slug: trimble-node-response
- name: OrderIntermodalPostBody
  property_count: 77
  slug: trimble-order-intermodal-post-body
- name: OrderIntermodalPutBody
  property_count: 77
  slug: trimble-order-intermodal-put-body
- name: order
  property_count: 152
  slug: trimble-order
- name: PositionStreamSchema
  property_count: 6
  slug: trimble-position-stream-schema
- name: powerUnit
  property_count: 202
  slug: trimble-power-unit
- name: ViewProjectDetailsResponse
  property_count: 24
  slug: trimble-project-details-response
- name: Trimble Connect Project
  property_count: 12
  slug: trimble-project
- name: ProjectCreate
  property_count: 4
  slug: trimble-projectcreate
- name: ProjectListResponse
  property_count: 4
  slug: trimble-projectlistresponse
- name: ProjectUpdate
  property_count: 4
  slug: trimble-projectupdate
- name: PropertySetDefinitionsResponse
  property_count: 5
  slug: trimble-property-set-definitions-response
- name: The pset instance.
  property_count: 12
  slug: trimble-pset-response
- name: PutApInvoice
  property_count: 20
  slug: trimble-put-ap-invoice
- name: QueryEntitiesRequest
  property_count: 3
  slug: trimble-query-entities-request
- name: QueryEntitiesResponse
  property_count: 6
  slug: trimble-query-entities-response
- name: ReceiverInfoSchema
  property_count: 9
  slug: trimble-receiver-info-schema
- name: RefTrailerPutRequest
  property_count: 147
  slug: trimble-ref-trailer-put-request
- name: Trimble PC*MILER Route
  property_count: 10
  slug: trimble-route
- name: RouteLeg
  property_count: 4
  slug: trimble-routeleg
- name: RouteResponse
  property_count: 5
  slug: trimble-routeresponse
- name: StopPoint
  property_count: 2
  slug: trimble-stoppoint
- name: SyncObjectList
  property_count: 4
  slug: trimble-sync-object-list
- name: TmmInfoSchema
  property_count: 13
  slug: trimble-tmm-info-schema
- name: TopicDto
  property_count: 27
  slug: trimble-topic-dto
- name: topic_GET_Connect
  property_count: 25
  slug: trimble-topic-get-connect
- name: Topic
  property_count: 15
  slug: trimble-topic
- name: TopicCreate
  property_count: 8
  slug: trimble-topiccreate
- name: TopicListResponse
  property_count: 2
  slug: trimble-topiclistresponse
- name: TopicUpdate
  property_count: 6
  slug: trimble-topicupdate
- name: trailer
  property_count: 179
  slug: trimble-trailer
- name: The tree descriptor
  property_count: 14
  slug: trimble-tree-response
- name: tripFuelPurchase
  property_count: 39
  slug: trimble-trip-fuel-purchase
- name: UpdateProjectSettingsRequest
  property_count: 5
  slug: trimble-update-project-settings-request
- name: Update2DViewRequest
  property_count: 10
  slug: trimble-update2-dview-request
- name: The library update or create request
  property_count: 6
  slug: trimble-upsert-library-request
- name: The created or updated library descriptor
  property_count: 13
  slug: trimble-upsert-library-response
- name: The node update request. Allow to execute simple set operations on a linkset - set (using 'links' property), add (using 'add' property) and remove (using 'remove' property). Only one linkset operation can be present in the request.
  property_count: 7
  slug: trimble-upsert-node-request
- name: UserInfoSchema
  property_count: 7
  slug: trimble-user-info-schema
- name: ViewDetailsResponse
  property_count: 22
  slug: trimble-view-details-response
json_structures:
- name: Trimble Project Structure
  property_count: 0
  slug: trimble-project-structure
- name: Trimble Route Structure
  property_count: 0
  slug: trimble-route-structure
- name: Trimble Structure
  property_count: 0
  slug: trimble-structure
jsonld:
- class_count: 32
  name: Trimble Context
  property_count: 7
  slug: trimble-context
layout: provider
mcp_servers:
- description: Trimble's first MCP-based connector (launched 2026-04-28) linking SketchUp to Anthropic's Claude. Version 1 builds new .skp files from a conversation; it cannot edit existing models. Requires a Claude
  name: Trimble SketchUp Connector for Claude
  slug: trimble-sketchup-connector-for-claude
modified: '2026-11-11'
name: Trimble
nav: Providers
network: true
overview: 'Trimble publishes 34 API contracts, indexed on the [APIs.io](https://apis.io/) network as 402 APIs, including 2D Views API, Accessorial Charge Codes API, Accidents API, and 399 more. Tagged areas include Construction, Transportation, Geospatial, GPS, and Mapping.


  The Trimble catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Trimble''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, support, engineering blog, and 49 more developer resources.'
plans:
- name: Trimble Plans Pricing
  plan_count: 2
  slug: trimble-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Trimble Rate Limits
  slug: trimble-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Trimble — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: trimble-jsonschema-spectral-rules
- authorship: provider
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Trimble — openapi spectral rules rules
  rule_count: 33
  severity_counts:
    error: 11
    hint: 0
    info: 0
    warn: 22
  slug: trimble-openapi-spectral-rules-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Trimble API Rules
  rule_count: 12
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 8
  slug: trimble-rules
scopes:
- name: Trimble Scopes
  scope_count: 6
  slug: trimble-scopes
  summary_line: 6 scopes · authorizationCode/password
score:
  band: exemplar
  composite: 76.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 67.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.15
  coverage:
    artifact_dirs: 44
    catalog_earned: 87.3
    catalog_earned_first_party: 34.0
    catalog_gap: 27.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 76.5
    contract_quality: 72.6
    developer_ergonomics: 57.6
    discoverability: 73.3
    operational_transparency: 59.5
  previous_composite: 76.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 78.8
      derived: 0
      marker_coverage: 2.3
      total: 396
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/trimble/trimble-2026-06-20T195713.png
security:
- kind: authentication
  name: Trimble Authentication
  slug: trimble-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Trimble Domain Security
  slug: trimble-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Trimble Trust Center
  slug: trimble-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: trimble-connect-bcf-topics
  slug: trimble-connect-bcf-topics
  url: https://artifacts.apis.io/trimble/skills/trimble-connect-bcf-topics.md
- name: trimble-connect-manage-issues
  slug: trimble-connect-manage-issues
  url: https://artifacts.apis.io/trimble/skills/trimble-connect-manage-issues.md
- name: trimble-connect-upload-file
  slug: trimble-connect-upload-file
  url: https://artifacts.apis.io/trimble/skills/trimble-connect-upload-file.md
- name: trimble-truckmate-orders
  slug: trimble-truckmate-orders
  url: https://artifacts.apis.io/trimble/skills/trimble-truckmate-orders.md
slug: trimble
tags:
- Construction
- Transportation
- Geospatial
- GPS
- Mapping
- BIM
- Fleet Management
- Collaboration
- Agriculture
website: https://www.trimble.com
---
