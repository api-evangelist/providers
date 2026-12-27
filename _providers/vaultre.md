---
access_model:
  confidence: high
  label: Public docs and specs, approval-gated keys
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - documentation
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 214
  human_in_the_loop: 0
  name: VaultRE Agentic Access
  operation_count: 533
  slug: vaultre-agentic-access
  summary_line: 533 operations · 214 acting
api_count: 4
apis:
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to property and agent advertising
  name: VaultRE Advertising API
  phrasing_intents:
  - id: getAdvertisingSuppliers
    intent: List advertising suppliers
    question: Which advertising suppliers are available for my campaigns?
  - id: addAdvertisingSupplier
    intent: Add an advertising supplier
    question: How do I add a new advertising supplier?
  - id: getAdvertisingSupplier
    intent: Get an advertising supplier
    question: What are the details of one advertising supplier?
  - id: updateAdvertisingSupplier
    intent: Update an advertising supplier
    question: Can I rename an existing advertising supplier?
  - id: deleteAdvertisingSupplier
    intent: Delete an advertising supplier
    question: How do I remove an advertising supplier?
  - id: getAdvertisingInvoices
    intent: List advertising invoices
    question: Which advertising invoices have been issued?
  - id: getAdvertisingInvoice
    intent: Get an advertising invoice
    question: What are the details of one advertising invoice?
  - id: getAdvertisingSchedules
    intent: List advertising schedules
    question: What advertising schedules are set up?
  phrasing_ops: 16
  slug: vaultre-advertising-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to AML checks
  name: VaultRE Aml API
  phrasing_intents:
  - id: getAMLChecks
    intent: List AML checks for a contact
    question: Which AML checks have been run on a particular contact?
  - id: addAMLCheck
    intent: Start an AML check for a contact
    question: How do I kick off an AML check on a contact?
  - id: getAMLCheck
    intent: Get one AML check
    question: What is the status of a specific AML check?
  - id: updateAMLCheck
    intent: Update an AML check's status
    question: Can I change the status of an AML check?
  - id: addAMLNote
    intent: Add a note to an AML check
    question: How do I annotate an AML check with a note?
  - id: removeAMLNote
    intent: Remove a file from an AML check
    question: How do I delete an attached file from an AML check?
  - id: addAMLFile
    intent: Attach a file to an AML check
    question: How do I attach a document to an AML check?
  phrasing_ops: 7
  slug: vaultre-aml-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to buildings
  name: VaultRE Buildings API
  phrasing_intents:
  - id: getBuildings
    intent: List buildings
    question: Which buildings are in my Vaultre account?
  - id: addBuilding
    intent: Create a building
    question: How do I add a new building to Vaultre?
  - id: getBuilding
    intent: Get one building
    question: What are the details of a specific building?
  - id: updateBuilding
    intent: Update a building
    question: How do I rename an existing building?
  - id: deleteBuilding
    intent: Delete a building
    question: How do I delete a building I no longer need?
  phrasing_ops: 5
  slug: vaultre-buildings-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Bulk operations
  name: VaultRE Bulk API
  phrasing_intents:
  - id: getBulkContactNotes
    intent: List contact notes in bulk
    question: Can I pull a batch of contact notes modified since a date?
  - id: getBulkInspections
    intent: List property inspections in bulk
    question: Can I pull a batch of property inspections?
  - id: getBulkFeedback
    intent: List feedback items in bulk
    question: Can I pull a batch of feedback items?
  - id: retrieveBulkContactNotesExports
    intent: List past contact note exports
    question: Which past exports of contact notes have I requested?
  - id: retrieveBulkContactNotesExport
    intent: Download a contact note export
    question: How do I download a contact note export I already requested?
  - id: requestBulkContactNotes
    intent: Request a bulk export of contact notes
    question: Can I export contact notes modified between two dates?
  - id: deleteBulkContactNotesExport
    intent: Cancel a pending contact note export
    question: Can I cancel a contact note export that is still processing?
  phrasing_ops: 7
  slug: vaultre-bulk-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to business properties
  name: VaultRE Business Properties API
  phrasing_intents:
  - id: getBusinessProperties
    intent: List business properties for sale
    question: Which commercial properties are currently listed for sale?
  - id: addBusinessProperty
    intent: List a business property for sale
    question: How do I add a commercial property to the for-sale list?
  - id: getBusinessProperty
    intent: Get one business property
    question: What are the details of a specific business property?
  - id: updateBusinessProperty
    intent: Update a business property listing
    question: How do I change the price or status of a listed business property?
  - id: getAvailableBusinessProperties
    intent: List available commercial properties for sale
    question: Which business premises are currently available for sale?
  - id: getBusinessSoldProperties
    intent: List sold business properties
    question: Which business properties have sold recently?
  phrasing_ops: 6
  slug: vaultre-businessproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to calendar events
  name: VaultRE Calendar API
  phrasing_intents:
  - id: getContactEvents
    intent: List a contact's calendar events
    question: What appointments are scheduled for a particular contact?
  - id: getCalendarEvents
    intent: List my calendar events
    question: What events are on my calendar today?
  - id: addCalendarEvent
    intent: Add a calendar event
    question: How do I schedule a new meeting on my calendar?
  - id: getCalendarEvent
    intent: Get a calendar event
    question: What are the details of one calendar event?
  - id: updateCalendarEvent
    intent: Update a calendar event
    question: How do I reschedule an existing event?
  - id: deleteCalendarEvent
    intent: Delete a calendar event
    question: How do I remove an event from my calendar?
  phrasing_ops: 6
  slug: vaultre-calendar-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to marketing campaigns
  name: VaultRE Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List marketing campaigns
    question: What marketing campaigns are set up for my account?
  - id: getCampaign
    intent: Get a marketing campaign
    question: How do I look up one marketing campaign by ID?
  - id: getCampaignTracking
    intent: Get a campaign's tracking data
    question: How do I see the tracking data for a campaign?
  - id: getCampaignTrackingSummary
    intent: Get a campaign's totals
    question: What are the total opens and clicks for a campaign?
  phrasing_ops: 4
  slug: vaultre-campaigns-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to categories
  name: VaultRE Categories API
  phrasing_intents:
  - id: getContactCategoryGroups
    intent: List contact category groups
    question: What contact category groups exist for organizing contacts?
  - id: addContactCategoryGroup
    intent: Create a contact category group
    question: How do I group contact categories together?
  - id: getContactCategoryGroup
    intent: Retrieve a contact category group
    question: What name and details does one contact category group have?
  - id: updateContactCategoryGroup
    intent: Rename a contact category group
    question: How do I rename an existing contact category group?
  - id: getContactCategoryGroupCategories
    intent: List categories in a contact category group
    question: Which categories belong to a particular contact category group?
  - id: addContactCategoryGroupCategory
    intent: Add a category to a contact grouping
    question: How do I put a category into an existing contact category group?
  - id: getContactCategoryGroupCategory
    intent: Retrieve a category in a contact grouping
    question: What is one category inside a contact category group?
  - id: updateContactCategoryGroupCategory
    intent: Update one contact category in a grouping
    question: Can I rename a contact category within a grouping?
  phrasing_ops: 14
  slug: vaultre-categories-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to clearing sales properties
  name: VaultRE Clearing Sales Properties API
  phrasing_intents:
  - id: getClearingSalesSoldProperties
    intent: List properties sold at clearing sales
    question: Which properties have been sold at clearing sales in a suburb?
  - id: getClearingSalesProperties
    intent: List properties on clearing sale
    question: What properties are currently on a clearing sale?
  - id: addClearingSalesProperty
    intent: Add a property to a clearing sale
    question: How do I list a new property on a clearing sale?
  - id: getClearingSalesProperty
    intent: Get one clearing sales property
    question: What are the details of a specific clearing sales property?
  - id: updateClearingSalesProperty
    intent: Update a clearing sales property
    question: How do I change the price opinion on a property already on a clearing sale?
  phrasing_ops: 5
  slug: vaultre-clearingsalesproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to commercial properties
  name: VaultRE Commercial Properties API
  phrasing_intents:
  - id: getCommercialProperties
    intent: List commercial sale or lease properties
    question: What commercial properties are for sale or for lease?
  - id: addCommercialProperty
    intent: Add a commercial property
    question: How do I add a new commercial property to the listing?
  - id: getCommercialProperty
    intent: Get a commercial property
    question: What details are stored for one commercial property?
  - id: updateCommercialProperty
    intent: Update a commercial property
    question: How do I change the price or status of a commercial property?
  - id: getCommercialSaleProperties
    intent: List commercial sale properties
    question: Which commercial properties are currently for sale?
  - id: addCommercialSaleProperty
    intent: Add a commercial sale property
    question: How do I list a commercial property for sale?
  - id: getAvailableCommercialSaleProperties
    intent: List available commercial sale properties
    question: What commercial properties are currently available for sale?
  - id: getCommercialSaleProperty
    intent: Get a commercial sale property
    question: What are the details of one commercial sale property?
  phrasing_ops: 17
  slug: vaultre-commercialproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to conjunctional property deals
  name: VaultRE Conjunctionals API
  phrasing_intents:
  - id: getConjunctionals
    intent: List conjunctional property deals
    question: Which property deals have been set up between two accounts?
  phrasing_ops: 1
  slug: vaultre-conjunctionals-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to contacts
  name: VaultRE Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contacts
    question: How do I get all my contacts?
  - id: addContact
    intent: Create a contact
    question: How do I add a new contact to my Vaultre account?
  - id: getContact
    intent: Get a contact
    question: What details are stored for one contact?
  - id: updateContact
    intent: Update a contact
    question: How do I change a contact's phone number or email?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from my account?
  - id: sendContactSMS
    intent: Send an SMS to a contact
    question: How do I text a single contact from my account?
  - id: sendBulkContactSMS
    intent: Send SMS to many contacts
    question: Can I send the same text to a list of contacts at once?
  - id: getContactContext
    intent: Get contextual info about a contact
    question: What context is available for a given contact?
  phrasing_ops: 70
  slug: vaultre-contacts-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to CoreLogic
  name: VaultRE Corelogic API
  phrasing_intents:
  - id: suggestAddressCoreLogic
    intent: Search an address in CoreLogic
    question: How do I find a property address in CoreLogic by keyword?
  - id: getCoreLogicProperty
    intent: Get a CoreLogic property
    question: How do I look up a property by its CoreLogic ID?
  - id: getCoreLogicAvm
    intent: Get a CoreLogic AVM estimate
    question: How do I get an automated valuation model estimate for a CoreLogic property?
  - id: getCoreLogicRentalAvm
    intent: Get a rental AVM estimate
    question: How do I estimate a rental value for a property in CoreLogic?
  - id: getCoreLogicDisclaimers
    intent: Get CoreLogic disclaimers
    question: What disclaimers apply to CoreLogic data?
  phrasing_ops: 5
  slug: vaultre-corelogic-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to commercial deals
  name: VaultRE Deals API
  phrasing_intents:
  - id: getPropertySaleDeals
    intent: List a property's sale deals
    question: What sale deals have been tracked for a commercial property?
  - id: addCommercialDealSale
    intent: Add a commercial sale deal
    question: How do I record a new sale deal for a commercial property?
  - id: getPropertyLeaseDeals
    intent: List a property's lease deals
    question: What lease deals are on a commercial property?
  - id: addCommercialDealLease
    intent: Add a commercial lease deal
    question: How do I record a new lease deal for a commercial property?
  - id: getCommercialDealSale
    intent: Get a commercial sale deal
    question: What are the details of one commercial sale deal?
  - id: updateCommercialDealSale
    intent: Update a commercial sale deal
    question: How do I change the sale price on an existing commercial sale deal?
  - id: deleteCommercialDealSale
    intent: Delete a commercial sale deal
    question: How do I remove a commercial sale deal?
  - id: getCommercialDealLease
    intent: Get a commercial lease deal
    question: What are the details of one commercial lease deal?
  phrasing_ops: 12
  slug: vaultre-deals-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to email
  name: VaultRE Email API
  phrasing_intents:
  - id: sendContactEmail
    intent: Send an email to one contact
    question: How do I email a single contact from my Vaultre account?
  - id: sendBulkContactEmail
    intent: Send emails to many contacts at once
    question: How do I email a whole list of contacts in one request?
  phrasing_ops: 2
  slug: vaultre-email-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to listing enquiries
  name: VaultRE Enquiries API
  phrasing_intents:
  - id: addEnquiry
    intent: Submit a listing enquiry
    question: How do I submit a buyer's enquiry about a property?
  - id: getEnquiries
    intent: List enquiries in the holding area
    question: Which enquiries are sitting in the holding area waiting to be processed?
  - id: getEnquiry
    intent: Retrieve one enquiry from the holding area
    question: What details are on a specific enquiry in the holding area?
  - id: getHoldingAreaTypes
    intent: List holding area types
    question: What types of items can sit in the holding area?
  phrasing_ops: 4
  slug: vaultre-enquiries-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to the event stream
  name: VaultRE Event Stream API
  phrasing_intents:
  - id: getEventStream
    intent: Poll the event stream for new events
    question: How do I fetch new events from the VaultRE event stream?
  phrasing_ops: 1
  slug: vaultre-eventstream-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to property feedback
  name: VaultRE Feedback API
  phrasing_intents:
  - id: getPropertyFeedbackLife
    intent: List feedback on a property life
    question: What feedback has been left on a property life record?
  - id: attachFeedbackToPropertyLife
    intent: Attach feedback to a property life
    question: How do I record feedback from a contact on a property life?
  - id: getSinglePropertyFeedbackLife
    intent: Get one feedback item on a property life
    question: What does a specific feedback item on a property life say?
  - id: updateFeedback
    intent: Update a feedback item on a property life
    question: Can I correct a mistake in a feedback item on a property life?
  - id: deletePropertyFeedback
    intent: Delete a feedback item from a property life
    question: How do I remove a feedback item from a property life?
  - id: getPropertyFeedbackLifeSummary
    intent: Summarize feedback on a property life
    question: How many times has each contact given feedback on a property life?
  phrasing_ops: 6
  slug: vaultre-feedback-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to FMS leads
  name: VaultRE Fmsleads API
  phrasing_intents:
  - id: getFMSLeads
    intent: List FMS leads
    question: Which FMS leads have been submitted?
  - id: addFMSLead
    intent: Submit an FMS lead
    question: How do I submit a new FMS lead?
  phrasing_ops: 2
  slug: vaultre-fmsleads-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to holiday rental properties
  name: VaultRE Holiday Rental Properties API
  phrasing_intents:
  - id: getHolidayRentalProperties
    intent: List holiday rental properties
    question: Which holiday rental properties are available to lease?
  - id: addHolidayRentalProperty
    intent: Add a holiday rental property
    question: How do I add a holiday rental property?
  - id: getHolidayRentalProperty
    intent: Get a holiday rental property
    question: What are the details of one holiday rental property?
  - id: updateHolidayRentalProperty
    intent: Update a holiday rental property
    question: How do I update a holiday rental property?
  - id: getAvailableHolidayRentalProperties
    intent: List available holiday rental properties
    question: Which holiday rental properties are currently available?
  phrasing_ops: 5
  slug: vaultre-holidayrentalproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to inspections
  name: VaultRE Inspections API
  phrasing_intents:
  - id: getInspections
    intent: List inspections for a tenancy
    question: What inspections have been scheduled or completed for a tenancy?
  - id: addInspection
    intent: Schedule an inspection for a tenancy
    question: How do I schedule a new inspection for a tenant?
  - id: getInspection
    intent: Get one inspection for a tenancy
    question: What are the details of a specific inspection?
  - id: updateInspection
    intent: Update an inspection for a tenancy
    question: Can I reschedule an inspection or change its status?
  - id: deleteInspection
    intent: Delete an inspection for a tenancy
    question: How do I remove an inspection from a tenancy?
  phrasing_ops: 5
  slug: vaultre-inspections-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Special endpoints for access by integrating partners
  name: VaultRE Integrator API
  phrasing_intents:
  - id: getIntegratorAccounts
    intent: List accounts linked to my integrator
    question: Which accounts has my integrator linked to it?
  - id: getIntegratorAccount
    intent: Get one account linked to my integrator
    question: How do I look up a single linked account by ID?
  - id: getIntegratorAccountUsers
    intent: List users on an integrator account
    question: Who are the users on a particular account my integrator manages?
  - id: getIntegratorAccountUser
    intent: Get one user on an integrator account
    question: How do I fetch a single user from an account my integrator manages?
  - id: getIntegratorScopes
    intent: List scopes my API key can use
    question: What scopes does my integrator API key have?
  - id: getIntegratorTokens
    intent: List bearer tokens linked to my integrator
    question: Which bearer tokens are linked to my integrator?
  - id: getTokenScopes
    intent: List the scopes of the bearer token
    question: Which scopes does the current bearer token have?
  - id: validateIntegratorUser
    intent: Validate a user's credentials
    question: How do I check a user's username and password against my integrator?
  phrasing_ops: 12
  slug: vaultre-integrator-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to invoices
  name: VaultRE Invoices API
  phrasing_intents:
  - id: getSaleSummary
    intent: Get a summary of invoice sales
    question: How much have we invoiced in total this month?
  phrasing_ops: 1
  slug: vaultre-invoices-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to property keys
  name: VaultRE Keys API
  phrasing_intents:
  - id: getPropertyKeys
    intent: List keys for a property
    question: What keys are set up for a property?
  - id: addPropertyKey
    intent: Add a key to a property
    question: How do I add a new key to a property?
  - id: getPropertyKey
    intent: Get one key on a property
    question: How do I look up a single key on a property?
  - id: updatePropertyKey
    intent: Update a property key
    question: Can I change the name or colour of an existing property key?
  phrasing_ops: 4
  slug: vaultre-keys-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to land properties
  name: VaultRE Land Properties API
  phrasing_intents:
  - id: getLandProperties
    intent: List land for sale
    question: What land for sale is on the portal right now?
  - id: addLandProperty
    intent: Add a land property
    question: How do I add a vacant land parcel to the listings?
  - id: getLandProperty
    intent: Get one land property
    question: What are the details of a specific land parcel?
  - id: updateLandProperty
    intent: Update a land property
    question: How do I change the price or status of a land listing?
  - id: getAvailableLandProperties
    intent: List available land parcels
    question: Which vacant land parcels are still available?
  - id: getLandSoldProperties
    intent: List sold land parcels
    question: Which vacant land parcels have sold?
  - id: getLandPropertyAndLife
    intent: Get a land property with its life
    question: Can I view a land parcel together with its life record?
  phrasing_ops: 7
  slug: vaultre-landproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to distribution lists
  name: VaultRE Lists API
  phrasing_intents:
  - id: getContactDistributionLists
    intent: List contact distribution lists
    question: Which contact distribution lists exist for my account?
  - id: getContactDistributionList
    intent: Get a contact distribution list
    question: What are the details of one contact distribution list?
  phrasing_ops: 2
  slug: vaultre-lists-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to livestock properties
  name: VaultRE Livestock Properties API
  phrasing_intents:
  - id: getLivestockSoldProperties
    intent: List livestock properties that sold
    question: Which of my livestock properties have sold?
  - id: getLivestockProperties
    intent: List livestock properties for sale
    question: What livestock properties are currently for sale?
  - id: addLivestockProperty
    intent: Add a livestock property
    question: How do I list a new livestock property?
  - id: getLivestockProperty
    intent: Get a livestock property
    question: What details are on a specific livestock property?
  - id: updateLivestockProperty
    intent: Update a livestock property
    question: How do I change the price opinion on a livestock property?
  phrasing_ops: 5
  slug: vaultre-livestockproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to maintenance jobs
  name: VaultRE Maintenance API
  phrasing_intents:
  - id: getAllMaintenance
    intent: List all maintenance jobs for my account
    question: What maintenance jobs have been logged across all my properties?
  - id: getMaintenance
    intent: List maintenance jobs for one property lease
    question: What maintenance jobs are logged against a specific tenancy on a property lease?
  - id: addMaintenance
    intent: Create a maintenance job
    question: How do I log a new maintenance job for a property lease?
  - id: getMaintenanceJob
    intent: Get one maintenance job
    question: What are the details of a single maintenance job?
  - id: updateMaintenance
    intent: Update a maintenance job
    question: How do I change the description of an existing maintenance job?
  - id: deleteMaintenance
    intent: Delete a maintenance job
    question: How do I remove a maintenance job I logged by mistake?
  - id: addMaintenancePhoto
    intent: Add a photo to a maintenance job
    question: How do I attach a photo to a maintenance job?
  - id: getPropertiesByPropertyidLeaseByLifeidMaintenanceByJobidPhotosById
    intent: Get one maintenance photo
    question: What does a specific photo attached to a maintenance job show?
  phrasing_ops: 14
  slug: vaultre-maintenance-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to merge fields for SMS and email templates
  name: VaultRE Merge Fields API
  phrasing_intents:
  - id: getMergeFields
    intent: List merge fields for a template
    question: What merge fields can I use in a buyer match email?
  phrasing_ops: 1
  slug: vaultre-mergefields-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to franchise and user messages
  name: VaultRE Messages API
  phrasing_intents:
  - id: getMessagesReceived
    intent: List messages I've received
    question: What messages have been sent to me?
  - id: getMessagesSent
    intent: List messages I've sent
    question: Which messages have I sent?
  - id: getMessagesThreads
    intent: List my message threads
    question: What message threads do I have?
  - id: addThreadFranchise
    intent: Start a franchise conversation
    question: How do I start a new conversation with a franchise?
  - id: addThreadUser
    intent: Start a user conversation
    question: How do I start a private conversation with a user?
  - id: updateMessageThread
    intent: Rename or change thread recipients
    question: Can I rename an existing message thread?
  - id: getThreadMessages
    intent: List messages in a thread
    question: What has been said in a particular thread?
  - id: addThreadMessage
    intent: Send a message to a thread
    question: How do I reply to a conversation thread?
  phrasing_ops: 12
  slug: vaultre-messages-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to open homes
  name: VaultRE Openhomes API
  phrasing_intents:
  - id: getAccountOpenHomes
    intent: List my open home viewings
    question: Which open homes have I scheduled?
  phrasing_ops: 1
  slug: vaultre-openhomes-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to precincts
  name: VaultRE Precincts API
  phrasing_intents:
  - id: getAccountPrecincts
    intent: List precincts in my account
    question: Which precincts are in my account?
  - id: getPrecinct
    intent: Get one precinct
    question: What are the details of a single precinct?
  phrasing_ops: 2
  slug: vaultre-precincts-api
- baseURL: https://aggregator.api.vaultre.com.au/api/v1.0
  baseurl_source: contract
  description: Operations related to properties
  name: VaultRE Properties API
  slug: vaultre-properties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to property offers
  name: VaultRE Property Offer API
  phrasing_intents:
  - id: getPropertyOffers
    intent: List property offers
    question: What offers have been made on a sale or lease life?
  - id: addPropertyOffer
    intent: Add a property offer
    question: How do I make an offer on a commercial property?
  - id: getPropertyOffer
    intent: Get a property offer
    question: What price and status does a specific offer have?
  - id: updatePropertyOffer
    intent: Update a property offer
    question: Can I change the price on an offer?
  phrasing_ops: 4
  slug: vaultre-propertyoffer-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to property offer conditions
  name: VaultRE Property Offer Conditions API
  phrasing_intents:
  - id: getPropertyLifeOfferConditions
    intent: List offer conditions for a property life
    question: What offer conditions apply to a property's life?
  - id: getPropertyLifeOfferCondition
    intent: Get one offer condition for a property life
    question: How do I read a single offer condition on a property life?
  - id: updatePropertyOfferCondition
    intent: Update an offer condition on a property life
    question: Can I change an offer condition on a property life?
  - id: completePropertyOfferCondition
    intent: Mark a sale offer condition as complete
    question: How do I mark one condition on a property sale offer as complete?
  - id: uncompletePropertyOfferCondition
    intent: Clear a completed offer condition
    question: Can I undo a completed offer condition on a property sale?
  phrasing_ops: 5
  slug: vaultre-propertyofferconditions-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to property portal stats
  name: VaultRE Property Stats API
  phrasing_intents:
  - id: updatePortalStats
    intent: Update a property's portal stats
    question: How do I record a new listing view for a property?
  - id: getPortalStats
    intent: Get a property's portal stats
    question: How many views has a property listing had on a portal?
  - id: updatePortalStatsCumulative
    intent: Update cumulative portal stats
    question: How do I track cumulative views for a property over time?
  - id: updatePortalStatsTotal
    intent: Update a property's total portal stats
    question: How do I set the total number of views for a property?
  phrasing_ops: 4
  slug: vaultre-propertystats-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to REINZ
  name: VaultRE Reinz API
  phrasing_intents:
  - id: getReinzSales
    intent: List sales sent to REINZ
    question: Which sales has my account sent to REINZ?
  phrasing_ops: 1
  slug: vaultre-reinz-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to residential properties
  name: VaultRE Residential Properties API
  phrasing_intents:
  - id: getResidentialSaleProperties
    intent: List residential properties for sale
    question: Which detached houses and townhouses are for sale right now?
  - id: addResidentialSaleProperty
    intent: Add a residential sale property
    question: How do I list a house for sale?
  - id: getResidentialSaleProperty
    intent: Get a residential sale property
    question: What are the details of one residential sale property?
  - id: updateResidentialSaleProperty
    intent: Update a residential sale property
    question: How do I change the price of a house for sale?
  - id: getResidentialLeaseProperties
    intent: List residential properties available to rent
    question: What homes are currently available to rent in my area?
  - id: addResidentialLeaseProperty
    intent: Add a residential lease property
    question: How do I list an apartment for rent?
  - id: getResidentialLeaseProperty
    intent: Get a residential lease property
    question: What are the details of one residential lease property?
  - id: updateResidentialLeaseProperty
    intent: Update a residential lease property
    question: How do I change the rent on an apartment for rent?
  phrasing_ops: 13
  slug: vaultre-residentialproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to rural properties
  name: VaultRE Rural Properties API
  phrasing_intents:
  - id: getRuralProperties
    intent: List rural properties for sale
    question: Which rural properties are currently for sale?
  - id: addRuralProperty
    intent: Add a rural property for sale
    question: How do I list a new rural property?
  - id: getRuralProperty
    intent: Get a rural property
    question: How do I view one rural property?
  - id: updateRuralProperty
    intent: Update a rural property
    question: Can I change the price or description of a rural property?
  - id: getAvailableRuralProperties
    intent: List available rural properties
    question: Which rural properties are still available?
  - id: getRuralSoldProperties
    intent: List sold rural properties
    question: Which rural properties have sold?
  - id: getRuralPropertyAndLife
    intent: Get a rural property with its life
    question: How do I see a rural property along with its life?
  - id: getBusinessPropertyAndLife
    intent: Get a business property with its life
    question: How do I see a business property with its life?
  phrasing_ops: 11
  slug: vaultre-ruralproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to performing searches
  name: VaultRE Search API
  phrasing_intents:
  - id: searchProperties
    intent: Search properties by address
    question: How do I find properties matching an address?
  - id: searchContactsName
    intent: Search contacts by name
    question: How do I find a contact by name?
  - id: searchContactsPhone
    intent: Search contacts by phone number
    question: How do I find a contact by phone number?
  - id: searchContactsEmail
    intent: Search contacts by email address
    question: How do I find a contact by email address?
  - id: searchBuildingsName
    intent: Search buildings by name
    question: How do I find buildings by name?
  - id: searchContactCategoriesName
    intent: Search contact categories by name
    question: How do I find a contact category whose name matches a term?
  - id: getSearchThreadsRecipients
    intent: Find message threads with recipients
    question: How do I find message threads that include certain recipients?
  - id: getSearchThreadsStaffTypes
    intent: Find message threads with staff types
    question: How do I find message threads that involve certain staff types?
  phrasing_ops: 10
  slug: vaultre-search-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to SMS
  name: VaultRE Sms API
  phrasing_intents:
  - id: sendContactSMS
    intent: Send an SMS to a contact
    question: How do I text a single contact from my Vaultre account?
  - id: sendBulkContactSMS
    intent: Send SMS to many contacts at once
    question: Can I send one SMS to a whole list of contacts in a single request?
  phrasing_ops: 2
  slug: vaultre-sms-api
- baseURL: https://aggregator.api.vaultre.com.au/api/v1.0
  baseurl_source: contract
  description: Operations related to staff
  name: VaultRE Staff API
  phrasing_intents:
  - id: addUpdateStaff
    intent: Add or update a staff member
    question: How do I add a new staff member to an office?
  phrasing_ops: 1
  slug: vaultre-staff-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to suburbs
  name: VaultRE Suburbs API
  phrasing_intents:
  - id: getSuburbs
    intent: List suburbs for my country
    question: Which suburbs are available in my country?
  - id: getCustomRegions
    intent: List my custom regions
    question: What custom regions have I defined for my account?
  phrasing_ops: 2
  slug: vaultre-suburbs-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to suggest services
  name: VaultRE Suggest API
  phrasing_intents:
  - id: suggestSuburb
    intent: Search suburbs by postcode or name
    question: How do I find suburbs that match a postcode?
  - id: suggestAddressCoreLogic
    intent: Search addresses in CoreLogic
    question: How do I look up a full address using CoreLogic?
  - id: suggestDistrict
    intent: Search districts by suburb or name
    question: How do I find the district a suburb belongs to?
  phrasing_ops: 3
  slug: vaultre-suggest-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to creditors / suppliers
  name: VaultRE Suppliers API
  phrasing_intents:
  - id: getSuppliers
    intent: List suppliers
    question: Which suppliers have been added or changed recently?
  - id: addSupplier
    intent: Create a supplier
    question: How do I add a new supplier with a partner name and company?
  - id: getSupplier
    intent: Get a supplier
    question: What are the details of one supplier?
  - id: updateSupplier
    intent: Update a supplier
    question: How do I change a supplier's address or phone numbers?
  - id: deleteSupplier
    intent: Delete a supplier
    question: How do I remove a supplier from the database?
  - id: getSupplierInsurance
    intent: Get a supplier's insurance
    question: Does a supplier carry public liability insurance?
  - id: updateSupplierInsurance
    intent: Update a supplier's insurance
    question: How do I record a supplier's public liability insurance?
  - id: getCategoriesSupplier
    intent: List a supplier's categories
    question: Which categories is a supplier assigned to?
  phrasing_ops: 8
  slug: vaultre-suppliers-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to tasks
  name: VaultRE Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List my tasks
    question: What tasks do I have to do?
  - id: addTask
    intent: Add a task
    question: How do I add a new task to my list?
  - id: getTask
    intent: Get a task
    question: What is the subject and description of one task?
  - id: updateTask
    intent: Update a task
    question: How do I change the subject of an existing task?
  - id: deleteTask
    intent: Delete a task
    question: How do I remove a task from my list?
  - id: completeTask
    intent: Mark a task as completed
    question: How do I mark a task as done?
  - id: uncompleteTask
    intent: Mark a task as incomplete
    question: How do I undo marking a task as completed?
  phrasing_ops: 7
  slug: vaultre-tasks-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to SMS and email templates
  name: VaultRE Templates API
  phrasing_intents:
  - id: getEmailTemplates
    intent: List email templates
    question: What email templates are available for my account?
  - id: addEmailTemplate
    intent: Create an email template
    question: How do I create a new email template with a subject and content?
  - id: getSMSTemplates
    intent: List SMS templates
    question: Which SMS templates have I saved?
  - id: addSMSTemplate
    intent: Create an SMS template
    question: How do I create an SMS template for a notification?
  - id: getEmailTemplate
    intent: Get an email template
    question: How do I view one email template by its ID?
  - id: updateEmailTemplate
    intent: Update an email template
    question: Can I change the subject of an existing email template?
  - id: getSMSTemplate
    intent: Get an SMS template
    question: How do I view one SMS template by its ID?
  - id: updateSMSTemplate
    intent: Update an SMS template
    question: Can I edit the text of an existing SMS template?
  phrasing_ops: 12
  slug: vaultre-templates-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: The tenancies API from VaultRE — 1 operation(s) for tenancies.
  name: VaultRE Tenancies API
  phrasing_intents:
  - id: getResidentialLeaseTenancies
    intent: List residential lease tenancies
    question: Which residential tenants are on lease agreements?
  phrasing_ops: 1
  slug: vaultre-tenancies-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to various VaultRE object types
  name: VaultRE Types API
  phrasing_intents:
  - id: getResponseCodes
    intent: List the API's response codes
    question: What HTTP response codes does this API use?
  - id: getPropertyClasses
    intent: List property classes
    question: What property classes can I use for properties?
  - id: getPropertyTypes
    intent: List property types
    question: What property types are available for this account?
  - id: getContactNoteTypes
    intent: List contact note types
    question: What note types can I attach to contacts?
  - id: getContactNoteType
    intent: Get a contact note type
    question: How do I look up one contact note type by ID?
  - id: getPropertyNoteTypes
    intent: List property note types
    question: What note types can I attach to properties?
  - id: getPropertyNoteType
    intent: Get a property note type
    question: How do I look up one property note type by ID?
  - id: getContactInterestTypes
    intent: List contact interest types
    question: What interest types can I set on contacts?
  phrasing_ops: 18
  slug: vaultre-types-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to users
  name: VaultRE User API
  phrasing_intents:
  - id: getUser
    intent: Get my own user profile
    question: How do I see my own name, email and position in Vaultre?
  - id: updateUser
    intent: Update my own user profile
    question: How do I change my own first and last name?
  - id: getUserSubscriptions
    intent: List my active subscriptions
    question: Which subscriptions are active on my own account?
  - id: getUserTeams
    intent: List teams I belong to
    question: Which teams am I a member of?
  - id: getUserSummaryGrossCommission
    intent: Summarize my recent gross commission
    question: How much gross commission have I earned over the last six months?
  - id: getUserUpcomingOfferConditions
    intent: List upcoming offer conditions
    question: What offer conditions are coming up for me?
  - id: getUserUpcomingOpenHomes
    intent: List upcoming open homes
    question: What open homes are coming up for me?
  - id: updateUserCredentials
    intent: Change my own password or username
    question: How do I change the password on my own account?
  phrasing_ops: 39
  slug: vaultre-user-api
artifact_total: 67
asyncapis:
- description: ''
  name: Vaultre Webhooks
  slug: vaultre-webhooks
collections:
- collection_type: open
  name: VaultRE Aggregator
  slug: open-vaultre-aggregator-api-v1-0
- collection_type: open
  name: VaultRE
  slug: open-vaultre-api-v1-1
- collection_type: open
  name: VaultRE
  slug: open-vaultre-api-v1-2
- collection_type: open
  name: VaultRE
  slug: open-vaultre-api-v1-3
common:
- group: commercial
  href: https://artifacts.apis.io/vaultre/plans/vaultre-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vaultre-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vaultre/capabilities/vaultre-capability-edges.yml
  title: VaultRE Business Capability Map
  type: CapabilityMap
  url: capabilities/vaultre-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/vaultre/overlays/vaultre-api-v1-3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vaultre-api-v1-3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vaultre/overlays/vaultre-api-v1-2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vaultre-api-v1-2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vaultre/overlays/vaultre-api-v1-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vaultre-api-v1-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vaultre/overlays/vaultre-aggregator-api-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vaultre-aggregator-api-v1-0-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vaultre/agentic-access/vaultre-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vaultre-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vaultre/security/vaultre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaultre-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vaultre/authentication/vaultre-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vaultre-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.mrisoftware.com/au/products/vault/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api.vaultre.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.vaultre.com.au/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.vaultre.com.au/swagger/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api.vaultre.com.au/basics.html
- group: auth
  title: ''
  type: Authentication
  url: https://docs.api.vaultre.com.au/oauth.html
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.api.vaultre.com.au/guide.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.api.vaultre.com.au/changelog.html
- group: build
  title: ''
  type: CodeExamples
  url: https://docs.api.vaultre.com.au/samples.html
- group: start
  title: ''
  type: SignUp
  url: https://www.mrisoftware.com/au/products/vault/api-integrations/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VaultGroup
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/VaultGroup/api-samples
- group: start
  title: ''
  type: Login
  url: https://login.vaultre.com.au/
- group: operate
  title: ''
  type: Support
  url: https://docs.api.vaultre.com.au/guide.html#assistance
- group: company
  title: ''
  type: Blog
  url: https://www.mrisoftware.com/au/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mrisoftware.com/au/products/vault/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mrisoftware.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mrisoftware.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mrisoftware.com/
- group: design
  href: https://artifacts.apis.io/vaultre/lifecycle/vaultre-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vaultre-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vaultre/changelog/vaultre-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vaultre-changelog.yml
- group: design
  href: https://artifacts.apis.io/vaultre/conventions/vaultre-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vaultre-conventions.yml
- group: design
  href: https://artifacts.apis.io/vaultre/errors/vaultre-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vaultre-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vaultre/conformance/vaultre-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vaultre-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vaultre/scopes/vaultre-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vaultre-scopes.yml
- group: build
  href: https://artifacts.apis.io/vaultre/packages/vaultre-packages.yml
  title: ''
  type: Packages
  url: packages/vaultre-packages.yml
- group: design
  href: https://artifacts.apis.io/vaultre/data-model/vaultre-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vaultre-data-model.yml
- group: design
  href: https://artifacts.apis.io/vaultre/asyncapi/vaultre-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vaultre-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/vaultre/mcp/vaultre-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vaultre-mcp.yml
- group: build
  href: https://artifacts.apis.io/vaultre/mcp/vaultre-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/vaultre-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vaultre/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/vaultre/llms/vaultre-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaultre-llms.txt
created: '2026-07-26'
description: 'VaultRE - now marketed as MRI Vault CRM, after VaultRE''s parent Vault Group / PropTech Group was absorbed into MRI Software - is an Australian cloud real estate CRM and transaction platform used by residential, commercial, rural, land, business and property-management agencies across Australia and New Zealand. It sits in the agency and CRM layer of the value chain rather than the portal or registry layer: it holds the agency''s contacts, appraisals, listings, offers, open homes, feedback, tenancies, maintenance, invoicing and AML records, and feeds listings outward to Australia''s portal duopoly (realestate.com.au and Domain) instead of being a portal, a land registry or a conveyancing rail itself. Unlike most of this sector, VaultRE publishes a genuinely open, versioned, machine-readable contract - a public MkDocs developer site at docs.api.vaultre.com.au carrying downloadable OpenAPI 3.0.1 documents for v1.1, v1.2 and v1.3 of the core API (324 paths and 453 operations in
  v1.3) plus a separate Aggregator API for franchise-group CRM data feeds. The API surface is documented openly but access is not self-serve: anyone can read the docs and download the specs, but API keys are issued only after an integrator-registration request is reviewed and approved (VaultRE states new integrations are generally created within two business days), and each agency must then mint a scoped access token for that integrator from inside its own VaultRE account. RESO plays no part here - Australia has no RESO mandate and no RESO, OData or $metadata reference appears anywhere in VaultRE''s documentation or specifications; the local listing-distribution seam is REAXML and portal-specific feeds instead. Auth is a static X-Api-Key integrator key paired with a per-account Bearer access token, with an OAuth2-style authorisation-code flow available for token minting, scoped tokens readable via GET /scopes, HMAC-SHA512-signed webhooks, and published rate limits of 10 requests per second
  and 10,000 requests per day.'
finops:
- has_sources: true
  method: derived
  name: VaultRE Finops
  primary_unit: ''
  service_category: ''
  slug: vaultre-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vaultre.png
layout: provider
modified: '2026-07-26'
name: VaultRE
nav: Providers
network: true
overview: 'VaultRE publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Advertising API, Aml API, Buildings API, and 47 more. Tagged areas include Real Estate, Australia, New Zealand, PropTech, and CRM.


  The VaultRE catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  VaultRE''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, code examples, signup flow, and 34 more developer resources.'
plans:
- name: VaultRE Plans Pricing
  plan_count: 0
  slug: vaultre-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: VaultRE API Rules
  rule_count: 62
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 17
  slug: vaultre-rules
scopes:
- name: VaultRE Scopes
  scope_count: 0
  slug: vaultre-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.79
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 64.2
    developer_ergonomics: 57.6
    discoverability: 71.4
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.0
      total: 50
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vaultre/vaultre-2026-07-27T125402.png
security:
- kind: authentication
  name: VaultRE Authentication
  slug: vaultre-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: VaultRE Domain Security
  slug: vaultre-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Capture a website enquiry into VaultRE
  slug: vaultre-capture-website-enquiry
  url: https://artifacts.apis.io/vaultre/skills/vaultre-capture-website-enquiry.md
- name: Keep a local copy of a VaultRE account in sync
  slug: vaultre-incremental-sync
  url: https://artifacts.apis.io/vaultre/skills/vaultre-incremental-sync.md
- name: Onboard agencies as a multi-tenant VaultRE integrator
  slug: vaultre-integrator-onboarding
  url: https://artifacts.apis.io/vaultre/skills/vaultre-integrator-onboarding.md
- name: Run open homes and vendor feedback on a VaultRE listing
  slug: vaultre-listing-campaign-feedback
  url: https://artifacts.apis.io/vaultre/skills/vaultre-listing-campaign-feedback.md
- name: Publish VaultRE listings on an agency website
  slug: vaultre-website-listing-feed
  url: https://artifacts.apis.io/vaultre/skills/vaultre-website-listing-feed.md
slug: vaultre
tags:
- Real Estate
- Australia
- New Zealand
- PropTech
- CRM
- Property Listings
- Property Management
- Rentals
- Commercial Real Estate
- Webhook
website: https://www.mrisoftware.com/au/products/vault/
---
