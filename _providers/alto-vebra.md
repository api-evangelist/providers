---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Alto Agentic Access
  operation_count: 121
  slug: alto-vebra-agentic-access
  summary_line: 121 operations · 48 acting
api_count: 4
apis:
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Appointments API from Alto (Vebra / Zoopla) — 7 operation(s) for appointments.
  name: Alto (Vebra / Zoopla) Appointments API
  phrasing_intents:
  - id: getAppointmentsByAppointmentIdByInstanceId
    intent: Get a general appointment by instance
    question: How do I look up a specific instance of a general appointment?
  - id: postAppointmentsGeneral
    intent: Create a general appointment
    question: How do I book a general appointment for a negotiator?
  - id: patchAppointmentsGeneralByAppointmentId
    intent: Update a general appointment
    question: How do I reschedule a general appointment?
  - id: getAppointmentsNegotiators
    intent: List a negotiator's appointments
    question: What appointments does a negotiator have in a given date range?
  - id: getAppointmentsValuations
    intent: List valuation appointments
    question: Which valuations were created in a date range?
  - id: postAppointmentsViewings
    intent: Create a viewing appointment
    question: How do I book a viewing for an applicant at a property?
  - id: patchAppointmentsViewingsByAppointmentId
    intent: Update a viewing appointment
    question: Can I reschedule or cancel a viewing appointment?
  phrasing_ops: 7
  slug: alto-vebra-appointments-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Appraisals API from Alto (Vebra / Zoopla) — 2 operation(s) for appraisals.
  name: Alto (Vebra / Zoopla) Appraisals API
  phrasing_intents:
  - id: CreateAppraisal
    intent: Create an appraisal for a property
    question: How do I schedule an appraisal for a property?
  - id: PatchAppraisal
    intent: Update an appraisal on a property
    question: Can I change an appraisal already on a property?
  phrasing_ops: 2
  slug: alto-vebra-appraisals-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Branches API from Alto (Vebra / Zoopla) — 2 operation(s) for branches.
  name: Alto (Vebra / Zoopla) Branches API
  phrasing_intents:
  - id: getBranches
    intent: List branches
    question: Which branches does a given agency have?
  - id: getBranchesByBranchId
    intent: Get a branch
    question: How do I look up one branch by its ID?
  phrasing_ops: 2
  slug: alto-vebra-branches-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Charges API from Alto (Vebra / Zoopla) — 2 operation(s) for charges.
  name: Alto (Vebra / Zoopla) Charges API
  phrasing_intents:
  - id: postInventoryByPropertyIdCharges
    intent: Create a charge on a property
    question: How do I add a charge to a property's inventory?
  - id: postTenanciesByTenancyIdCharges
    intent: Create a charge on a tenancy
    question: How do I add a charge to a tenancy?
  phrasing_ops: 2
  slug: alto-vebra-charges-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Clients API from Alto (Vebra / Zoopla) — 1 operation(s) for clients.
  name: Alto (Vebra / Zoopla) Clients API
  phrasing_intents:
  - id: getClients
    intent: Get a client by ID (legacy)
    question: How do I look up a client by ID with the older clients endpoint?
  phrasing_ops: 1
  slug: alto-vebra-clients-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Contacts API from Alto (Vebra / Zoopla) — 13 operation(s) for contacts.
  name: Alto (Vebra / Zoopla) Contacts API
  phrasing_intents:
  - id: GetContactsById
    intent: Look up contacts by ID
    question: Can I fetch several contacts by their IDs at once?
  - id: CreateContact
    intent: Create a contact with people
    question: How do I add a new client contact with their people?
  - id: GetContact
    intent: Get a contact and its people
    question: What people are on a contact?
  - id: UpdateContact
    intent: Update a contact
    question: Can I change a contact's address or notes?
  - id: CreateApplicantRequirement
    intent: Add a rental requirement for a contact
    question: How do I record a tenant's rental preference for a contact?
  - id: UpdateApplicantRequirement
    intent: Update an applicant requirement
    question: Can I update a missing document requirement for an applicant?
  - id: ListBankAccounts
    intent: List a contact's bank accounts
    question: Which bank accounts are linked to a contact?
  - id: CreateForwardingAddress
    intent: Add a forwarding address to a contact
    question: How do I set up a forwarding address for a contact?
  phrasing_ops: 18
  slug: alto-vebra-contacts-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Documents API from Alto (Vebra / Zoopla) — 5 operation(s) for documents.
  name: Alto (Vebra / Zoopla) Documents API
  phrasing_intents:
  - id: GetDocumentsByType
    intent: List documents by type
    question: How do I list all documents of a given type for an agency?
  - id: getDocumentsByDocumentIdContent
    intent: Download a document's content
    question: How do I download the actual file behind a document id?
  - id: postDocumentsPost
    intent: Upload a document
    question: How do I upload a new document for a property, contact or tenancy?
  - id: getInventoryByInventoryIdDocuments
    intent: List a property's documents
    question: How do I list all documents attached to a property?
  - id: getWorkOrdersByWorkOrderIdDocuments
    intent: List a work order's documents
    question: How do I list documents attached to a work order?
  phrasing_ops: 5
  slug: alto-vebra-documents-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Inventory API from Alto (Vebra / Zoopla) — 10 operation(s) for inventory.
  name: Alto (Vebra / Zoopla) Inventory API
  phrasing_intents:
  - id: getInventory
    intent: Search property inventory
    question: How do I find property listings for a given address?
  - id: getInventoryByInventoryId
    intent: Get one inventory item
    question: How do I look up a single property by its id?
  - id: patchInventoryByInventoryId
    intent: Update an inventory item
    question: Can I edit an existing property record?
  - id: postInventoryByInventoryIdKeyset
    intent: Create a key set for an inventory item
    question: How do I generate a set of keys for a property?
  - id: patchInventoryByInventoryIdKeysetByKeySetId
    intent: Update a key set on an inventory item
    question: Can I change the status of an existing key set?
  - id: deleteInventoryByInventoryIdKeysetByKeySetId
    intent: Delete a key set from an inventory item
    question: Can I remove a key set from a property?
  - id: getInventoryByInventoryIdKeysets
    intent: List key sets for an inventory item
    question: Which key sets exist for a property?
  - id: postInventoryByInventoryIdOwner
    intent: Set an owner on an inventory item
    question: How do I assign a contact as the owner of a property?
  phrasing_ops: 12
  slug: alto-vebra-inventory-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Landlords API from Alto (Vebra / Zoopla) — 2 operation(s) for landlords.
  name: Alto (Vebra / Zoopla) Landlords API
  phrasing_intents:
  - id: getInventoryByInventoryIdLandlords
    intent: List landlords for an inventory
    question: Which landlords are assigned to a given property inventory?
  - id: getLandlords
    intent: List landlord contacts
    question: Who are the landlord contacts in my agency?
  phrasing_ops: 2
  slug: alto-vebra-landlords-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Leads API from Alto (Vebra / Zoopla) — 2 operation(s) for leads.
  name: Alto (Vebra / Zoopla) Leads API
  phrasing_intents:
  - id: getLeads
    intent: List leads processed by an agency
    question: Which leads has my agency processed in a date range?
  - id: postLeads
    intent: Create a lead
    question: How do I add a new lead from an enquiry?
  - id: GetById
    intent: Get a lead by id
    question: What details are stored for a single lead?
  - id: UpdateLead
    intent: Accept or reject a processed lead
    question: How do I accept or reject a lead that has already been processed?
  phrasing_ops: 4
  slug: alto-vebra-leads-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The LettingsProgression API from Alto (Vebra / Zoopla) — 1 operation(s) for lettingsprogression.
  name: Alto (Vebra / Zoopla) Lettings Progression API
  phrasing_intents:
  - id: getGuarantorIds
    intent: Get guarantor IDs for a tenant
    question: Which guarantor IDs are on file for a tenant?
  phrasing_ops: 1
  slug: alto-vebra-lettingsprogression-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Listing API from Alto (Vebra / Zoopla) — 7 operation(s) for listing.
  name: Alto (Vebra / Zoopla) Listing API
  phrasing_intents:
  - id: getListingFilter
    intent: Filter property listings
    question: Which property listings are for sale or auction?
  - id: getListingPropertyByPropertyId
    intent: Get a property listing
    question: What details are on a property listing?
  - id: getListingPropertyByPropertyIdImages
    intent: Get image metadata for a listing
    question: What images are attached to a property listing?
  - id: getListingPropertyByPropertyIdImagesByImageId
    intent: Get one listing image
    question: Can I fetch a single image from a property listing?
  - id: PatchListingRooms
    intent: Update a property's rooms
    question: Can I change the rooms description on a listing?
  - id: PatchListingSummary
    intent: Update a property's summary and bullets
    question: Can I edit the summary and bullet points of a listing?
  - id: getListingPropertyItems
    intent: Get several property listings
    question: Can I fetch multiple property listings at once?
  phrasing_ops: 7
  slug: alto-vebra-listing-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The ManagementEvents API from Alto (Vebra / Zoopla) — 3 operation(s) for managementevents.
  name: Alto (Vebra / Zoopla) Management Events API
  phrasing_intents:
  - id: getInventoryByInventoryIdManagementEvents
    intent: List management events for an inventory item
    question: What management events have been recorded for a specific property or inventory item?
  - id: getManagementEvents
    intent: List management events across all inventory
    question: What management events exist across all properties and inventory items for my agency?
  - id: postManagementEvents
    intent: Create a management event
    question: How do I log a new management event against a property or other entity in Alto?
  - id: getManagementEventsByEventId
    intent: Get one management event
    question: What are the details of a single management event?
  - id: patchManagementEventsByEventId
    intent: Update a management event
    question: How do I update an existing management event?
  phrasing_ops: 5
  slug: alto-vebra-managementevents-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Media API from Alto (Vebra / Zoopla) — 3 operation(s) for media.
  name: Alto (Vebra / Zoopla) Media API
  phrasing_intents:
  - id: postInventoryByInventoryIdMediaLink
    intent: Add a Virtual Tour or Web Link to an inventory
    question: How do I add a Virtual Tour link to a property listing?
  - id: postMediaItem
    intent: Create a media item
    question: How do I upload a new photo or video for a listing?
  - id: deleteMediaItemByMediaItemId
    intent: Delete a media item
    question: How do I remove a photo or video from a listing?
  phrasing_ops: 3
  slug: alto-vebra-media-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Negotiators API from Alto (Vebra / Zoopla) — 2 operation(s) for negotiators.
  name: Alto (Vebra / Zoopla) Negotiators API
  phrasing_intents:
  - id: getNegotiators
    intent: List negotiators
    question: Which negotiators are available to an agency?
  - id: getNegotiatorsByNegotiatorId
    intent: Get a negotiator
    question: Can I look up one negotiator by ID?
  phrasing_ops: 2
  slug: alto-vebra-negotiators-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Offers API from Alto (Vebra / Zoopla) — 1 operation(s) for offers.
  name: Alto (Vebra / Zoopla) Offers API
  phrasing_intents:
  - id: getOffersSalesOfferByOfferId
    intent: Get a sales offer
    question: What does a particular sales offer contain?
  phrasing_ops: 1
  slug: alto-vebra-offers-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Owners API from Alto (Vebra / Zoopla) — 1 operation(s) for owners.
  name: Alto (Vebra / Zoopla) Owners API
  phrasing_intents:
  - id: GetOwners
    intent: List property owners
    question: Who are the owners of a property?
  phrasing_ops: 1
  slug: alto-vebra-owners-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Parameters API from Alto (Vebra / Zoopla) — 6 operation(s) for parameters.
  name: Alto (Vebra / Zoopla) Parameters API
  phrasing_intents:
  - id: getParametersAppointmentSubtypes
    intent: List appointment sub-types
    question: What sub-types can I use for appointments?
  - id: GetClientDisposalStatuses
    intent: List client disposal statuses
    question: What disposal statuses can I set on a client?
  - id: GetIntentions
    intent: List client intentions
    question: What intentions can I record for a client?
  - id: GetPositions
    intent: List client positions
    question: What positions can I assign to a client?
  - id: GetLeadSources
    intent: List lead sources
    question: Where do leads come from?
  - id: GetPropertyTypes
    intent: List property types
    question: What property types can I use for applicant requirements?
  phrasing_ops: 6
  slug: alto-vebra-parameters-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Partners API from Alto (Vebra / Zoopla) — 3 operation(s) for partners.
  name: Alto (Vebra / Zoopla) Partners API
  phrasing_intents:
  - id: GetIntegrationOptOutStatus
    intent: Check whether a linked entity is opt-out
    question: Is a property opted out of the integration?
  - id: getPartnersIntegration
    intent: Check the integration activation state
    question: Is our integration with the agency still activated?
  - id: postPartnersIntegrationStatus
    intent: Update the partner integration status
    question: How do I update the partner integration status for my branches?
  phrasing_ops: 3
  slug: alto-vebra-partners-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The ReferenceChecks API from Alto (Vebra / Zoopla) — 2 operation(s) for referencechecks.
  name: Alto (Vebra / Zoopla) Reference Checks API
  phrasing_intents:
  - id: getReferenceChecks
    intent: List reference checks
    question: Which reference checks have been run for an agency?
  - id: patchReferenceChecksByReferenceCheckId
    intent: Update a reference check
    question: How do I change the status of a reference check?
  phrasing_ops: 2
  slug: alto-vebra-referencechecks-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Referral API from Alto (Vebra / Zoopla) — 1 operation(s) for referral.
  name: Alto (Vebra / Zoopla) Referral API
  phrasing_intents:
  - id: patchVoidswitchingReferralsByReferralId
    intent: Void a switching referral
    question: How do I void a switching referral?
  phrasing_ops: 1
  slug: alto-vebra-referral-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Referrals API from Alto (Vebra / Zoopla) — 1 operation(s) for referrals.
  name: Alto (Vebra / Zoopla) Referrals API
  phrasing_intents:
  - id: getReferralsByReferralId
    intent: Get a referral
    question: What is the status of a referral I sent?
  - id: patchReferralsByReferralId
    intent: Update a referral with JSON Patch
    question: Can I change a referral's status with a JSON Patch?
  phrasing_ops: 2
  slug: alto-vebra-referrals-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The REST Endpoints API from Alto (Vebra / Zoopla) — 2 operation(s) for rest endpoints.
  name: Alto (Vebra / Zoopla) REST Endpoints API
  phrasing_intents:
  - id: getApplicantLeads
    intent: List applicant leads
    question: Which applicants have submitted leads in a branch?
  - id: getAppraisalLeads
    intent: List appraisal leads
    question: Which property valuations have been requested?
  phrasing_ops: 2
  slug: alto-vebra-rest-endpoints-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The SalesProgression API from Alto (Vebra / Zoopla) — 2 operation(s) for salesprogression.
  name: Alto (Vebra / Zoopla) Sales Progression API
  phrasing_intents:
  - id: getSalesProgressions
    intent: List sales progressions
    question: What is the progression of a sale through its stages?
  - id: getSalesProgressionsByOfferId
    intent: Get a sale progression by offer
    question: How do I see the progression of a sale for one offer?
  phrasing_ops: 2
  slug: alto-vebra-salesprogression-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Suppliers API from Alto (Vebra / Zoopla) — 3 operation(s) for suppliers.
  name: Alto (Vebra / Zoopla) Suppliers API
  phrasing_intents:
  - id: getInventoryByInventoryIdSuppliers
    intent: List suppliers carrying an inventory item
    question: Which suppliers carry a particular inventory item?
  - id: getSuppliers
    intent: List suppliers
    question: Who are the suppliers in the inventory system?
  - id: getSuppliersBySupplierId
    intent: Get a supplier
    question: What details are stored for one supplier?
  phrasing_ops: 3
  slug: alto-vebra-suppliers-api
- baseURL: https://api.alto.zoopla.co.uk
  baseurl_source: declared
  description: The Tenancies API from Alto (Vebra / Zoopla) — 6 operation(s) for tenancies.
  name: Alto (Vebra / Zoopla) Tenancies API
  phrasing_intents:
  - id: getInventoryByInventoryIdTenancies
    intent: List tenancies for a property
    question: Which tenancies are on a particular property?
  - id: postInventoryByInventoryIdTenancies
    intent: Propose a new tenancy on a property
    question: How do I propose a new tenancy for a property?
  - id: getTenancies
    intent: List all tenancies
    question: What tenancies exist across my properties?
  - id: getTenanciesByTenancyId
    intent: Get a tenancy
    question: What are the details of one tenancy?
  - id: patchTenanciesByTenancyId
    intent: Update a tenancy with a JSON patch
    question: Can I change a tenancy's details with a JSON patch?
  - id: getTenanciesByTenancyIdMeterReadings
    intent: Get meter readings for a tenancy
    question: What were the gas and electric meter readings for a tenancy?
  - id: postTenanciesByTenancyIdMeterReadings
    intent: Record a tenancy's meter reading
    question: How do I record the gas meter reading for a tenancy?
  - id: patchTenanciesByTenancyIdMeterReadingsByUtilityType
    intent: Update one utility's meter reading
    question: Can I update just the electricity reading for a tenancy?
  phrasing_ops: 9
  slug: alto-vebra-tenancies-api
- baseURL: https://api.alto.zoopladev.co.uk
  baseurl_source: declared
  description: The File Notes API from Alto, for file notes.
  name: Alto File Notes API
  phrasing_intents:
  - id: CreateFileNote
    intent: Add a note to a property or contact
    question: How do I add a note to a property or a contact?
  - id: GetFileNote
    intent: Get a file note
    question: What does a specific file note say?
  - id: PatchFileNote
    intent: Edit a file note
    question: Can I change the title of a note on a file?
  - id: SearchFileNotes
    intent: Search file notes by contact
    question: Which file notes were made about a particular contact?
  - id: GetFileNotesByProperty
    intent: List file notes for a property
    question: What notes have been added to a property?
  phrasing_ops: 5
  slug: alto-vebra-file-notes-api
- baseURL: https://services.zoopla.co.uk
  baseurl_source: declared
  description: The Products API from Alto, for products.
  name: Alto Products API
  phrasing_intents:
  - id: getProductsPremiumListingsByUuid
    intent: Get a premium listing by UUID
    question: Is a particular listing currently premium?
  - id: patchProductsPremiumListingsByUuid
    intent: Update highlights on a premium listing
    question: Can I change the highlights on a premium listing that is already active?
  - id: getProductsPremiumListings
    intent: List premium listing activations
    question: Which listings have been upgraded to premium?
  - id: postProductsPremiumListings
    intent: Activate a listing as premium
    question: How do I upgrade a listing to premium?
  - id: getProductsWeeklyFeaturedPropertiesByUuid
    intent: Get a weekly featured property by UUID
    question: Is a particular listing currently a weekly featured property?
  - id: getProductsWeeklyFeaturedProperties
    intent: List weekly featured property upgrades
    question: Which weekly featured property upgrades has my account requested?
  - id: postProductsWeeklyFeaturedProperties
    intent: Activate a listing as a weekly featured property
    question: How do I feature a listing as a weekly featured property?
  phrasing_ops: 7
  slug: alto-vebra-products-api
- baseURL: https://api.alto.zoopladev.co.uk
  baseurl_source: declared
  description: The Work Orders API from Alto, for work orders.
  name: Alto Work Orders API
  phrasing_intents:
  - id: getInventoryByInventoryIdWorkOrders
    intent: List work orders for a property
    question: Which repair work orders are open for a given property?
  - id: postWorkOrders
    intent: Create a work order for a property
    question: How do I log a new repair request for a property?
  - id: getWorkOrdersById
    intent: Get a work order
    question: What are the details of one work order?
  - id: patchWorkOrdersById
    intent: Update a work order
    question: How do I change the priority of an existing work order?
  phrasing_ops: 4
  slug: alto-vebra-work-orders-api
artifact_total: 132
asyncapis:
- description: 'Event notifications Alto delivers to a partner-hosted HTTPS endpoint when data changes in an Alto agency tenancy. Faithfully transcribed by API Evangelist from the webhook catalogue Alto publishes at '
  name: Alto Webhooks
  slug: alto-vebra-alto-webhooks-asyncapi
- description: ''
  name: Alto Vebra Webhooks
  slug: alto-vebra-webhooks
- description: Real-time delivery of Zoopla portal leads to a partner-hosted endpoint. Faithfully transcribed by API Evangelist from the push-service documentation Zoopla publishes at https://developers.zoopla.co.uk
  name: Zoopla Lead Push Service
  slug: alto-vebra-zoopla-leads-push-asyncapi
collections:
- collection_type: open
  name: Alto API
  slug: open-alto-api
- collection_type: open
  name: Leads API
  slug: open-zoopla-leads-api
- collection_type: open
  name: Premium Listing activations
  slug: open-zoopla-premium-listing-activations
- collection_type: open
  name: Weekly Featured Property (WFP) Activations
  slug: open-zoopla-weekly-featured-property
common:
- group: design
  href: https://artifacts.apis.io/alto-vebra/asyncapi/alto-vebra-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alto-vebra-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/alto-vebra/well-known/alto-vebra-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alto-vebra-security.txt
- group: design
  href: https://artifacts.apis.io/alto-vebra/rules/alto-vebra-rules.yml
  title: ''
  type: Spectral
  url: rules/alto-vebra-rules.yml
- group: design
  href: https://artifacts.apis.io/alto-vebra/json-ld/alto-vebra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alto-vebra-context.jsonld
- group: design
  href: https://artifacts.apis.io/alto-vebra/vocabulary/alto-vebra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alto-vebra-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/alto-vebra/lifecycle/alto-vebra-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/alto-vebra-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/alto-vebra/hosts/alto-vebra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alto-vebra-hosts.yml
- group: other
  href: https://artifacts.apis.io/alto-vebra/vendors/alto-vebra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alto-vebra-vendors.yml
- group: other
  href: https://artifacts.apis.io/alto-vebra/capabilities/alto-vebra-capability-edges.yml
  title: Alto (Vebra / Zoopla) Business Capability Map
  type: CapabilityMap
  url: capabilities/alto-vebra-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/alto-vebra/overlays/alto-vebra-alto-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alto-vebra-alto-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/alto-vebra/overlays/alto-vebra-zoopla-leads-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alto-vebra-zoopla-leads-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/alto-vebra/overlays/alto-vebra-zoopla-premium-listing-activations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alto-vebra-zoopla-premium-listing-activations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/alto-vebra/overlays/alto-vebra-zoopla-weekly-featured-property-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alto-vebra-zoopla-weekly-featured-property-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/alto-vebra/agentic-access/alto-vebra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alto-vebra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alto-vebra/security/alto-vebra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alto-vebra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/alto-vebra/scopes/alto-vebra-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alto-vebra-scopes.yml
- group: auth
  href: https://artifacts.apis.io/alto-vebra/authentication/alto-vebra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alto-vebra-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.altosoftware.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.vebraalto.com/
- group: start
  title: ''
  type: Portal
  url: https://connect.vebraalto.com/connect
- group: company
  title: ''
  type: Blog
  url: https://www.altosoftware.co.uk/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.altosoftware.co.uk/feed/
- group: build
  title: ''
  type: Integrations
  url: https://www.altosoftware.co.uk/integrations/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.vebraalto.com/api-terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://partnerfeedback.vebraalto.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AltoSoftware
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoopla-eng
- group: agent
  href: https://artifacts.apis.io/alto-vebra/well-known/alto-vebra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alto-vebra-well-known.yml
- group: other
  href: https://artifacts.apis.io/alto-vebra/well-known/alto-vebra-openid-configuration.json
  title: Alto Connect identity provider discovery
  type: OpenIDConnect
  url: well-known/alto-vebra-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/alto-vebra/security/alto-vebra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alto-vebra-vulnerability-disclosure.yml
- group: auth
  title: Zoopla vulnerability disclosure
  type: Security
  url: https://www.zoopla.co.uk/vulnerability-disclosure/
- group: agent
  href: https://artifacts.apis.io/alto-vebra/mcp/alto-vebra-mcp.yml
  title: Candidate MCP tool surface derived from the OpenAPIs
  type: X-MCPServerCandidate
  url: mcp/alto-vebra-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alto-vebra/llms/alto-vebra-llms.txt
  title: Provider-published llms.txt
  type: LLMsTxt
  url: llms/alto-vebra-llms.txt
- group: agent
  href: https://artifacts.apis.io/alto-vebra/llms/alto-vebra-api-llms.txt
  title: API-surface llms.txt
  type: LLMsTxt
  url: llms/alto-vebra-api-llms.txt
- group: design
  href: https://artifacts.apis.io/alto-vebra/conformance/alto-vebra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alto-vebra-conformance.yml
- group: design
  href: https://artifacts.apis.io/alto-vebra/errors/alto-vebra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alto-vebra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alto-vebra/errors/alto-vebra-error-codes.yml
  title: Zoopla numeric error code register
  type: ErrorCatalog
  url: errors/alto-vebra-error-codes.yml
- group: design
  href: https://artifacts.apis.io/alto-vebra/lifecycle/alto-vebra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alto-vebra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alto-vebra/conventions/alto-vebra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alto-vebra-conventions.yml
- group: operate
  href: https://artifacts.apis.io/alto-vebra/changelog/alto-vebra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alto-vebra-changelog.yml
- group: start
  href: https://artifacts.apis.io/alto-vebra/sandbox/alto-vebra-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alto-vebra-sandbox.yml
- group: design
  href: https://artifacts.apis.io/alto-vebra/data-model/alto-vebra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alto-vebra-data-model.yml
- group: agent
  href: https://artifacts.apis.io/alto-vebra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/alto-vebra/asyncapi/alto-vebra-alto-webhooks-asyncapi.yml
  title: Alto webhooks
  type: AsyncAPI
  url: asyncapi/alto-vebra-alto-webhooks-asyncapi.yml
- group: design
  title: Alto webhooks (26 CloudEvents 1.0 event types)
  type: Webhooks
  url: https://developers.vebraalto.com/guides/webhooks/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.vebraalto.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.vebraalto.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.vebraalto.com/guides/authenticating-your-requests/
- group: start
  title: Become an Alto integration partner
  type: SignUp
  url: https://www.altosoftware.co.uk/become-a-partner/
- group: start
  title: Alto Connect
  type: Login
  url: https://connect.vebraalto.com/connect
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.altosoftware.co.uk/privacy-notice/
- group: commercial
  title: Alto customer terms
  type: TermsOfService
  url: https://www.altosoftware.co.uk/alto-terms/
- group: operate
  title: Contact Alto
  type: Support
  url: https://www.altosoftware.co.uk/contact-us/
- group: operate
  title: Zoopla support (Leads onboarding)
  type: HelpCenter
  url: https://support.zoopla.co.uk/hc/en-gb
- group: commercial
  href: https://artifacts.apis.io/alto-vebra/terms/alto-vebra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alto-vebra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alto-vebra/privacy/alto-vebra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alto-vebra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alto-vebra/eligibility/alto-vebra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alto-vebra-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/alto-vebra/data-license/alto-vebra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alto-vebra-data-license.yml
coverage:
  detail: OpenAPI spec at api-docs.vebraalto.com/openapi.yaml returns 403 Access Denied, indicating authentication required.
  evidence:
  - status: 403
    url: https://api-docs.vebraalto.com/openapi.yaml
  reason: auth-required
  state: gated
created: '2026-07-26'
description: 'Alto — formerly Vebra Alto, and still trading through vebra.com — is the United Kingdom''s most widely deployed estate agency CRM, used by more than 6,000 sales and lettings agency branches to run valuations, listings, applicant matching, offers, sales and lettings progression, tenancies, property management, work orders and client accounting. It is owned by Houseful Limited, the parent of the Zoopla portal, which places Alto at the exact chokepoint of the UK residential market — the country has no MLS, so listings reach Rightmove and Zoopla through agency CRM software rather than a shared cooperative database, and Alto is the largest of those pipes. Its API posture is genuinely strong on the contract side and closed on the access side: Alto publishes an open, unauthenticated developer portal at developers.vebraalto.com carrying a complete OpenAPI 3.0.4 document (95 paths, 112 operations across 27 resource families) served verbatim from api-docs.vebraalto.com, alongside 26
  documented CloudEvents 1.0 webhook event types and 101 published OAuth scope strings. But credentials are partner-only — a developer must register an integration in Alto Connect, be bound by an existing contract with Vebra Solutions, and then wait for an individual agency to activate the integration and issue an AgencyRef before a single call can be made. Sibling Zoopla portal product APIs (Leads, Premium Listing Activations, Weekly Featured Property) are documented publicly at developers.zoopla.co.uk with downloadable specs but are likewise restricted to contracted Zoopla agency customers. There is no SDK, CLI, Postman collection, MCP server or status page anywhere in the estate, and no RESO Web API or Data Dictionary certification exists — RESO is a North American NAR-driven standard with no UK counterpart. Alto publishes no open data; the UK''s open property layer sits with HM Land Registry and Ordnance Survey, not with the private CRM duopoly feeders.'
json_schemas:
- name: AgreedOfferPagedResults
  property_count: 2
  slug: alto-vebra-agreed-offer-paged-results
- name: AgreedOfferWithMilestones
  property_count: 15
  slug: alto-vebra-agreed-offer-with-milestones
- name: Alto.Appraisal.Api.Models.Requests.CreateAppraisalRequest
  property_count: 9
  slug: alto-vebra-alto-appraisal-api-models-requests-create-appraisal-request
- name: Alto.Contacts.Api.Models.Requests.PostApplicantRequirementRequest
  property_count: 10
  slug: alto-vebra-alto-contacts-api-models-requests-post-applicant-requirement-request
- name: Alto.Contacts.Api.Models.Requests.PostContactRequest
  property_count: 13
  slug: alto-vebra-alto-contacts-api-models-requests-post-contact-request
- name: Alto.Contacts.Api.Models.Responses.Contact
  property_count: 17
  slug: alto-vebra-alto-contacts-api-models-responses-contact
- name: Alto.Contacts.Api.Models.Responses.ParameterValue
  property_count: 2
  slug: alto-vebra-alto-contacts-api-models-responses-parameter-value
- name: Alto.Contacts.Api.Models.Responses.PatchApplicantRequirement
  property_count: 11
  slug: alto-vebra-alto-contacts-api-models-responses-patch-applicant-requirement
- name: Alto.Contacts.Api.Models.Responses.PatchPersonResponse
  property_count: 7
  slug: alto-vebra-alto-contacts-api-models-responses-patch-person-response
- name: Alto.Contacts.Api.Models.Responses.PersonSingle
  property_count: 8
  slug: alto-vebra-alto-contacts-api-models-responses-person-single
- name: Alto.Inventory.Api.Domain.AltoKeySet
  property_count: 12
  slug: alto-vebra-alto-inventory-api-domain-alto-key-set
- name: Alto.Inventory.Api.Models.Requests.AddInventory
  property_count: 6
  slug: alto-vebra-alto-inventory-api-models-requests-add-inventory
- name: Alto.Inventory.Api.Models.Requests.AddKeySetRequest
  property_count: 8
  slug: alto-vebra-alto-inventory-api-models-requests-add-key-set-request
- name: Alto.Inventory.Api.Models.Responses.InventoryDetailItem
  property_count: 74
  slug: alto-vebra-alto-inventory-api-models-responses-inventory-detail-item
- name: Alto.Inventory.Api.Models.Responses.InventoryPagedResults
  property_count: 2
  slug: alto-vebra-alto-inventory-api-models-responses-inventory-paged-results
- name: Alto.Inventory.Api.Models.Responses.Search.InventorySearchResults
  property_count: 2
  slug: alto-vebra-alto-inventory-api-models-responses-search-inventory-search-results
- name: Alto.PropertyManagement.Api.Models.DTOs.ItemCollection1_Alto.PropertyManagement.Api.Models.Responses.Landlord
  property_count: 2
  slug: alto-vebra-alto-property-management-api-models-dtos-item-collection1-alto-property-management-api-models-responses-landlord
- name: Alto.PropertyManagement.Api.Models.Requests.CreateManagementEventRequest
  property_count: 6
  slug: alto-vebra-alto-property-management-api-models-requests-create-management-event-request
- name: Alto.PropertyManagement.Api.Models.Requests.CreateProposedTenancyRequest
  property_count: 6
  slug: alto-vebra-alto-property-management-api-models-requests-create-proposed-tenancy-request
- name: Alto.PropertyManagement.Api.Models.Requests.CreateWorkOrderRequest
  property_count: 13
  slug: alto-vebra-alto-property-management-api-models-requests-create-work-order-request
- name: Alto.PropertyManagement.Api.Models.Requests.PostTenancyMeterReadingRequest
  property_count: 8
  slug: alto-vebra-alto-property-management-api-models-requests-post-tenancy-meter-reading-request
- name: Alto.PropertyManagement.Api.Models.Responses.ManagementEvent
  property_count: 16
  slug: alto-vebra-alto-property-management-api-models-responses-management-event
- name: Alto.PropertyManagement.Api.Models.Responses.PagedResults1_Alto.PropertyManagement.Api.Models.Responses.LandlordListItem
  property_count: 2
  slug: alto-vebra-alto-property-management-api-models-responses-paged-results1-alto-property-management-api-models-responses-landlord-list-item
- name: Alto.PropertyManagement.Api.Models.Responses.PagedResults1_Alto.PropertyManagement.Api.Models.Responses.ManagementEvent
  property_count: 2
  slug: alto-vebra-alto-property-management-api-models-responses-paged-results1-alto-property-management-api-models-responses-management-event
- name: Alto.PropertyManagement.Api.Models.Responses.PagedResults1_Alto.PropertyManagement.Api.Models.Responses.Supplier
  property_count: 2
  slug: alto-vebra-alto-property-management-api-models-responses-paged-results1-alto-property-management-api-models-responses-supplier
- name: Alto.PropertyManagement.Api.Models.Responses.PagedResults1_Alto.PropertyManagement.Api.Models.Responses.TenancyListItem
  property_count: 2
  slug: alto-vebra-alto-property-management-api-models-responses-paged-results1-alto-property-management-api-models-responses-tenancy-list-item
- name: Alto.PropertyManagement.Api.Models.Responses.PagedResults1_Alto.PropertyManagement.Api.Models.Responses.Tenancy
  property_count: 2
  slug: alto-vebra-alto-property-management-api-models-responses-paged-results1-alto-property-management-api-models-responses-tenancy
- name: Alto.PropertyManagement.Api.Models.Responses.PropertyCharge
  property_count: 12
  slug: alto-vebra-alto-property-management-api-models-responses-property-charge
- name: Alto.PropertyManagement.Api.Models.Responses.Supplier
  property_count: 7
  slug: alto-vebra-alto-property-management-api-models-responses-supplier
- name: Alto.PropertyManagement.Api.Models.Responses.TenancyCharge
  property_count: 21
  slug: alto-vebra-alto-property-management-api-models-responses-tenancy-charge
- name: Alto.PropertyManagement.Api.Models.Responses.TenancyLight
  property_count: 20
  slug: alto-vebra-alto-property-management-api-models-responses-tenancy-light
- name: Alto.PropertyManagement.Api.Models.Responses.TenancyUtilityReading
  property_count: 8
  slug: alto-vebra-alto-property-management-api-models-responses-tenancy-utility-reading
- name: Alto.PropertyManagement.Api.Models.Responses.WorkOrder
  property_count: 16
  slug: alto-vebra-alto-property-management-api-models-responses-work-order
- name: Alto.Services.SDK.Pagination.PagedResponse1_Alto.Contacts.Api.Models.Responses.Owner
  property_count: 2
  slug: alto-vebra-alto-services-sdk-pagination-paged-response1-alto-contacts-api-models-responses-owner
- name: ApplicantList
  property_count: 1
  slug: alto-vebra-applicant-list
- name: AppraisalList
  property_count: 1
  slug: alto-vebra-appraisal-list
- name: BranchPagedResponse
  property_count: 2
  slug: alto-vebra-branch-paged-response
- name: Branch
  property_count: 7
  slug: alto-vebra-branch
- name: ClientDataItemCollection
  property_count: 1
  slug: alto-vebra-client-data-item-collection
- name: CreateAppointmentData
  property_count: 1
  slug: alto-vebra-create-appointment-data
- name: CreateDocumentResponse
  property_count: 1
  slug: alto-vebra-create-document-response
- name: CreateFileNoteRequest
  property_count: 9
  slug: alto-vebra-create-file-note-request
- name: DiaryEventSubType
  property_count: 2
  slug: alto-vebra-diary-event-sub-type
- name: DocumentPagedResults
  property_count: 2
  slug: alto-vebra-document-paged-results
- name: ExternalPartnerAppointmentPagedResponse
  property_count: 2
  slug: alto-vebra-external-partner-appointment-paged-response
- name: ExternalPartnerAppointment
  property_count: 14
  slug: alto-vebra-external-partner-appointment
- name: ExternalPartnerUserAppointmentsPagedResponse
  property_count: 2
  slug: alto-vebra-external-partner-user-appointments-paged-response
- name: FileNotePatchJsonPatchDocument
  property_count: 0
  slug: alto-vebra-file-note-patch-json-patch-document
- name: FilterListingResponsePagedResponse
  property_count: 2
  slug: alto-vebra-filter-listing-response-paged-response
- name: GeneralAppointmentRequest
  property_count: 10
  slug: alto-vebra-general-appointment-request
- name: GetFileNoteResponse
  property_count: 9
  slug: alto-vebra-get-file-note-response
- name: GetReferralResponse
  property_count: 6
  slug: alto-vebra-get-referral-response
- name: IntegrationStateResponse
  property_count: 6
  slug: alto-vebra-integration-state-response
- name: LeadPagedResponse
  property_count: 2
  slug: alto-vebra-lead-paged-response
- name: LeadPatchJsonPatchDocument
  property_count: 0
  slug: alto-vebra-lead-patch-json-patch-document
- name: Lead
  property_count: 12
  slug: alto-vebra-lead
- name: ListingImagesResponse
  property_count: 6
  slug: alto-vebra-listing-images-response
- name: ListingResponseItemCollection
  property_count: 2
  slug: alto-vebra-listing-response-item-collection
- name: ListingResponse
  property_count: 37
  slug: alto-vebra-listing-response
- name: NegotiatorPagedResponse
  property_count: 2
  slug: alto-vebra-negotiator-paged-response
- name: Negotiator
  property_count: 8
  slug: alto-vebra-negotiator
- name: Offer
  property_count: 13
  slug: alto-vebra-offer
- name: OptOutResponse
  property_count: 5
  slug: alto-vebra-opt-out-response
- name: PatchListingRoomsRequestJsonPatchDocument
  property_count: 1
  slug: alto-vebra-patch-listing-rooms-request-json-patch-document
- name: PatchReferenceCheckRequest
  property_count: 1
  slug: alto-vebra-patch-reference-check-request
- name: PatchReferralRequest
  property_count: 2
  slug: alto-vebra-patch-referral-request
- name: PostLeadRequest
  property_count: 9
  slug: alto-vebra-post-lead-request
- name: PostLinkMediaItemRequest
  property_count: 3
  slug: alto-vebra-post-link-media-item-request
- name: PostLinkMediaItemResponse
  property_count: 1
  slug: alto-vebra-post-link-media-item-response
- name: PostMediaItemRequest
  property_count: 5
  slug: alto-vebra-post-media-item-request
- name: PostMediaItemResponse
  property_count: 1
  slug: alto-vebra-post-media-item-response
- name: PremiumListing
  property_count: 9
  slug: alto-vebra-premium-listing
- name: PutListingSummaryJsonPatchDocument
  property_count: 1
  slug: alto-vebra-put-listing-summary-json-patch-document
- name: ReferenceCheckPagedResultsDto
  property_count: 2
  slug: alto-vebra-reference-check-paged-results-dto
- name: ReferralPatchJsonPatchDocument
  property_count: 0
  slug: alto-vebra-referral-patch-json-patch-document
- name: SystemTextJsonPatch.JsonPatchDocument1_Alto.Appraisal.Api.Models.Requests.PatchAppraisalRequest
  property_count: 0
  slug: alto-vebra-system-text-json-patch-json-patch-document1-alto-appraisal-api-models-requests-patch-appraisal-request
- name: SystemTextJsonPatch.JsonPatchDocument1_Alto.PropertyManagement.Api.Models.ManagementEventPatch
  property_count: 0
  slug: alto-vebra-system-text-json-patch-json-patch-document1-alto-property-management-api-models-management-event-patch
- name: SystemTextJsonPatch.JsonPatchDocument1_Alto.PropertyManagement.Api.Models.WorkOrderPatch
  property_count: 0
  slug: alto-vebra-system-text-json-patch-json-patch-document1-alto-property-management-api-models-work-order-patch
- name: TenantGuarantorDataItemCollection
  property_count: 1
  slug: alto-vebra-tenant-guarantor-data-item-collection
- name: UpdateIntegrationStatusRequest
  property_count: 2
  slug: alto-vebra-update-integration-status-request
- name: UpdateIntegrationStatusResponse
  property_count: 5
  slug: alto-vebra-update-integration-status-response
- name: ViewingRequest
  property_count: 9
  slug: alto-vebra-viewing-request
- name: WeeklyFeaturedProperty
  property_count: 10
  slug: alto-vebra-weekly-featured-property
jsonld:
- class_count: 120
  name: Alto Vebra Context
  property_count: 256
  slug: alto-vebra-context
layout: provider
modified: '2026-07-26'
name: Alto
nav: Providers
network: true
overview: 'Alto publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including (Vebra / Zoopla) Appointments API, (Vebra / Zoopla) Appraisals API, (Vebra / Zoopla) Branches API, and 26 more. Tagged areas include Real Estate, United Kingdom, PropTech, Property Listings, and CRM.


  The Alto catalog on APIs.io includes 3 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Alto''s developer surface includes authentication, documentation, developer portal, engineering blog, support, changelog, sandbox, and 51 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Alto API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 14
  slug: alto-vebra-rules
scopes:
- name: Alto Scopes
  scope_count: 104
  slug: alto-vebra-scopes
  summary_line: 104 scopes · clientCredentials
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.96
  coverage:
    artifact_dirs: 42
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 93.1
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alto-vebra/alto-vebra-2026-08-07T161256.png
security:
- kind: authentication
  name: Alto Authentication
  slug: alto-vebra-authentication
  summary_line: apiKey/oauth2 · 5 schemes
- kind: domain-security
  name: Alto Domain Security
  slug: alto-vebra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alto Vulnerability Disclosure
  slug: alto-vebra-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: authenticate-to-alto-and-scope-a-call-to-one-agency
  slug: alto-vebra-authenticate-and-scope
  url: https://artifacts.apis.io/alto-vebra/skills/alto-vebra-authenticate-and-scope.md
- name: register-a-contact-and-record-what-they-are-looking-for
  slug: alto-vebra-contact-and-applicant-intake
  url: https://artifacts.apis.io/alto-vebra/skills/alto-vebra-contact-and-applicant-intake.md
- name: turn-a-lead-into-a-booked-viewing-or-valuation
  slug: alto-vebra-lead-to-viewing
  url: https://artifacts.apis.io/alto-vebra/skills/alto-vebra-lead-to-viewing.md
- name: take-a-property-from-inventory-record-to-marketed-listing
  slug: alto-vebra-property-to-listing
  url: https://artifacts.apis.io/alto-vebra/skills/alto-vebra-property-to-listing.md
- name: run-a-tenancy-and-raise-property-management-work-orders
  slug: alto-vebra-tenancy-and-work-orders
  url: https://artifacts.apis.io/alto-vebra/skills/alto-vebra-tenancy-and-work-orders.md
- name: activate-a-zoopla-premium-listing-or-weekly-featured-property
  slug: alto-vebra-zoopla-product-activation
  url: https://artifacts.apis.io/alto-vebra/skills/alto-vebra-zoopla-product-activation.md
slug: alto-vebra
tags:
- Real Estate
- United Kingdom
- PropTech
- Property Listings
- CRM
- Property Management
- Rentals
- Conveyancing
- Estate Agency
- Tenancy
- Webhook
- Event
- Lettings
- Sales Progression
- Property Data
- Real Estate Software
website: https://www.altosoftware.co.uk/
---
