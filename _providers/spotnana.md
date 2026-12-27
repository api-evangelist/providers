---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 112
  human_in_the_loop: 2
  name: Spotnana Agentic Access
  operation_count: 210
  slug: spotnana-agentic-access
  summary_line: 210 operations · 112 acting · 2 human-in-the-loop
api_count: 11
apis:
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to perform search, checkout and book an air pnr
  name: Spotnana Air API
  phrasing_intents:
  - id: airSearch
    intent: Search flights for a trip
    question: What flights are available from London to New York next month?
  - id: airAttributes
    intent: Get flight amenities and fare rules
    question: What amenities and fare rules apply to the flights in a search?
  - id: airSelectedItinerary
    intent: Get the itinerary a traveler selected
    question: Which itinerary did the traveler pick from the air search results?
  - id: getAirlinesInformation
    intent: List airlines with active and inactive status
    question: Which airlines are active in Spotnana, including inactive ones?
  - id: airFlightCheckout
    intent: Get checkout details for a selected itinerary
    question: What does the checkout look like for the itinerary I selected?
  - id: airSeatMap
    intent: Get the seat map for an itinerary
    question: Which seats are still available on the flights in my itinerary?
  - id: airInitiateBooking
    intent: Start an air booking
    question: How do I start a booking for a trip I found?
  - id: airRevalidateItinerary
    intent: Validate an air itinerary
    question: Can I check availability and pricing on an air itinerary with a promotion code?
  phrasing_ops: 18
  slug: spotnana-air-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: Manage airline credits including company credit pools, credit transfers, and credit redemptions.
  name: Spotnana Air Credits API
  phrasing_intents:
  - id: fetchTravelerUnusedCredits
    intent: List a traveler's unused airline credits
    question: Which airline credits does a traveler still have left?
  - id: fetchCompanyUnusedCredits
    intent: List a company's unused airline credits
    question: What airline credits are left in a company's pool?
  - id: fetchCompanyTransferableUnusedCredits
    intent: List transferable company airline credits
    question: Which company airline credits can be transferred to employees?
  - id: migrateUnusedCreditsInCompanyCredits
    intent: Move unused credits to or from company credits
    question: How do I move a traveler's unused credits into the company pool?
  phrasing_ops: 4
  slug: spotnana-air-credits-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: The API User API from Spotnana — 3 operation(s) for api user.
  name: Spotnana API User API
  phrasing_intents:
  - id: createApiUser
    intent: Create an API user
    question: How do I generate a new client ID and secret for my backend services?
  - id: getApiUsers
    intent: List API users for a TMC
    question: Which API users have been created under my TMC?
  - id: deleteApiUser
    intent: Revoke an API user's access
    question: How do I permanently revoke an API user's access?
  - id: rotateClientSecret
    intent: Rotate an API user's client secret
    question: How do I rotate an API user's client secret without deleting it?
  phrasing_ops: 4
  slug: spotnana-api-user-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to manage approvals.
  name: Spotnana Approval API
  phrasing_intents:
  - id: getApprovalUserApprovalDataList
    intent: List an approver's approval data
    question: What approvals are waiting on a specific approver?
  - id: getCompanyApprovalDataList
    intent: List approvals for a company
    question: What approvals are outstanding for a company?
  phrasing_ops: 2
  slug: spotnana-approval-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: Authentication APIs for user login, logout, and token management
  name: Spotnana Authentication API
  phrasing_intents:
  - id: fetchOauth2Token
    intent: Get an OAuth2 token for the API
    question: How do I get an OAuth2 access token for the Spotnana API?
  phrasing_ops: 1
  slug: spotnana-authentication-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: The Autocomplete API from Spotnana — 2 operation(s) for autocomplete.
  name: Spotnana Autocomplete API
  phrasing_intents:
  - id: airAutocomplete
    intent: Autocomplete a flight search
    question: How do I suggest flight destinations as a user types?
  - id: hotelSupplierAutocomplete
    intent: Autocomplete a hotel search
    question: How do I suggest hotels as a user types?
  phrasing_ops: 2
  slug: spotnana-autocomplete-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to onboard and manage company.
  name: Spotnana Companies API
  phrasing_intents:
  - id: createCompany
    intent: Create a company
    question: How do I onboard a new company?
  - id: listCompanies
    intent: List companies
    question: Which companies are onboarded in Spotnana?
  - id: readCompany
    intent: Get a company
    question: Can I look up a company by its ID?
  - id: updateCompany
    intent: Update a company
    question: How do I change a company's billing currency?
  - id: deleteCompany
    intent: Delete a company
    question: How do I delete a company?
  - id: getCompanyFeatures
    intent: Get a company's features
    question: What features are enabled for a company?
  - id: updateCompanyFeaturesPatch
    intent: Update a company's features
    question: How do I turn on a feature for a company?
  - id: getCompanyTravelContentConfig
    intent: Get a company's travel content config
    question: What travel content is configured for a company?
  phrasing_ops: 21
  slug: spotnana-companies-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: The Company Enrollment API from Spotnana — 1 operation(s) for company enrollment.
  name: Spotnana Company Enrollment API
  phrasing_intents:
  - id: updateCompanyEnrollmentConfig
    intent: Update a company's enrollment config
    question: How do I change the terms and conditions a company must accept?
  - id: getCompanyEnrollmentConfig
    intent: Get a company's enrollment config
    question: What terms and conditions does a company need to accept before enrolling?
  phrasing_ops: 2
  slug: spotnana-company-enrollment-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to configure company travel policies.
  name: Spotnana Company Policies API
  phrasing_intents:
  - id: createPolicy
    intent: Create a company travel policy
    question: How do I create a new company travel policy?
  - id: listPolicies
    intent: List company travel policies
    question: Which company travel policies are configured?
  - id: readPolicy
    intent: Get a company policy
    question: What rules does a particular company policy contain?
  - id: updatePolicy
    intent: Update a company policy
    question: How do I change the rules of an existing company policy?
  - id: deletePolicy
    intent: Delete a company policy
    question: How do I remove a company travel policy?
  phrasing_ops: 5
  slug: spotnana-company-policies-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: The Company Tier API from Spotnana — 1 operation(s) for company tier.
  name: Spotnana Company Tier API
  phrasing_intents:
  - id: updateCompanyTierConfig
    intent: Set a company's booking tier config
    question: How do I change the booking tiers for a company?
  - id: getCompanyTierConfig
    intent: Get a company's booking tier config
    question: What booking tiers are set for my company?
  phrasing_ops: 2
  slug: spotnana-company-tier-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage company cost centers.
  name: Spotnana Cost Centers API
  phrasing_intents:
  - id: createCostCenter
    intent: Create a cost center
    question: How do I create a new cost center for a company?
  - id: listCostCenters
    intent: List cost centers
    question: Which cost centers exist in my company?
  - id: getCostCenter
    intent: Get a cost center
    question: What are the details of a specific cost center?
  - id: updateCostCenter
    intent: Update a cost center
    question: How do I rename an existing cost center?
  - id: deleteCostCenter
    intent: Delete a cost center
    question: How do I delete a cost center?
  - id: listCostCentersV3
    intent: Search cost centers (v3)
    question: Can I search cost centers by text and page through them?
  phrasing_ops: 6
  slug: spotnana-cost-centers-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to manage company custom fields.
  name: Spotnana Custom Fields API
  phrasing_intents:
  - id: getCompanyQuestions
    intent: List a company's custom questions
    question: What custom questions are set up for my company?
  - id: createCompanyQuestion
    intent: Add a custom question to a company
    question: How do I ask employees to state the purpose of their trip?
  - id: getCompanyQuestion
    intent: Get one company custom question
    question: What format and options does a specific custom question have?
  - id: updateCompanyQuestion
    intent: Update a company custom question
    question: How do I change the wording of an existing custom question?
  - id: deleteCompanyQuestion
    intent: Delete a company custom question
    question: Can I remove a custom question employees no longer need to answer?
  phrasing_ops: 5
  slug: spotnana-custom-fields-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage departments.
  name: Spotnana Departments API
  phrasing_intents:
  - id: createDepartment
    intent: Create a department
    question: How do I add a new department to a company?
  - id: listDepartments
    intent: List a company's departments (v2)
    question: Which departments exist in my company?
  - id: getDepartment
    intent: Get a department
    question: What is the name of a specific department?
  - id: updateDepartment
    intent: Update a department
    question: How do I rename an existing department?
  - id: deleteDepartment
    intent: Delete a department
    question: How do I remove a department from a company?
  - id: listDepartmentsV3
    intent: Search departments with v3 search
    question: Can I search departments by name with the v3 endpoint?
  phrasing_ops: 6
  slug: spotnana-departments-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: The Documents API from Spotnana — 2 operation(s) for documents.
  name: Spotnana Documents API
  phrasing_intents:
  - id: uploadDocument
    intent: Upload a document for a PNR or other entity
    question: How do I upload a PNR for a specific entity type?
  - id: listDocuments
    intent: List uploaded documents for an entity
    question: Which documents have I uploaded for a given PNR?
  - id: getDocument
    intent: Download a document
    question: Can I download a document I uploaded?
  - id: deleteDocument
    intent: Delete a document
    question: How do I remove a document I uploaded?
  phrasing_ops: 4
  slug: spotnana-documents-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage event templates.
  name: Spotnana Event Templates API
  phrasing_intents:
  - id: createEventTemplate
    intent: Create an event template
    question: How do I create a reusable template for a recurring event?
  - id: toggleHiddenTemplate
    intent: Enable or disable hidden event templates
    question: How do I turn hidden event templates on or off for my company?
  - id: getHiddenTemplateStatus
    intent: Check whether hidden event templates are enabled
    question: Is the hidden event template feature turned on for my company?
  - id: getEventTemplate
    intent: Get an event template
    question: What are the details of a particular event template?
  - id: deleteEventTemplate
    intent: Archive an event template
    question: How do I archive an event template I no longer use?
  - id: updateTemplateBasicInfo
    intent: Update an event template's basic info
    question: Can I rename an existing event template or change its location?
  - id: updateTemplateBookingGuidelines
    intent: Update an event template's booking guidelines
    question: Can I change the allowed booking types on an existing event template?
  - id: updateTemplateCustomFieldResponses
    intent: Update an event template's custom field responses
    question: Can I change the preselected custom field responses on an event template?
  phrasing_ops: 10
  slug: spotnana-event-templates-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage events.
  name: Spotnana Events API
  phrasing_intents:
  - id: createEvent
    intent: Create a draft event
    question: How do I create a draft event for a conference or meeting?
  - id: getEvent
    intent: Get an event's details
    question: What are the details of a specific event?
  - id: deleteEvent
    intent: Delete a draft event
    question: How do I delete a draft event I created?
  - id: getEventByExternalID
    intent: Get an event by its external ID
    question: How do I find an event using an external ID I set?
  - id: addTravelersToEvent
    intent: Invite travelers to an event
    question: How do I invite new travelers to an event?
  - id: removeTravelersFromEvent
    intent: Remove travelers from an event
    question: How do I remove travelers who can't attend an event?
  - id: listEvents
    intent: List events
    question: Which events match a set of filters?
  - id: publishEvent
    intent: Publish a draft event
    question: How do I publish a draft event so travelers can see it?
  phrasing_ops: 24
  slug: spotnana-events-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage grades.
  name: Spotnana Grades API
  phrasing_intents:
  - id: createGrade
    intent: Create a grade for a company
    question: How do I add a new grade to a company?
  - id: getGrade
    intent: Get a company grade
    question: What is the name of a grade on a company?
  - id: updateGrade
    intent: Rename a company grade
    question: Can I rename an existing grade?
  - id: deleteGrade
    intent: Delete a company grade
    question: How do I remove a grade from a company?
  - id: listGrades
    intent: List a company's grades
    question: Which grades are set on a company?
  phrasing_ops: 5
  slug: spotnana-grades-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: These endpoints provide comprehensive functionality for managing hotel bookings. They enable users to search for hotels, check room rates and availability, create and modify bookings, and handle cance
  name: Spotnana Hotel API
  phrasing_intents:
  - id: hotelSearch
    intent: Search hotels for a trip
    question: Which hotels are available for my business trip?
  - id: hotelDetails
    intent: Get details of one hotel
    question: What are the room types and amenities at a specific hotel?
  - id: hotelPriceCheck
    intent: Check if a hotel price changed
    question: Has the price of the hotel I selected changed since I last checked?
  - id: hotelValidateRebooking
    intent: Check if a hotel rebooking saves money
    question: Can I rebook my hotel for a lower price?
  - id: hotelCreatePnr
    intent: Book a hotel room
    question: How do I book a hotel room for my trip?
  - id: hotelCancelPnr
    intent: Cancel a hotel booking
    question: How do I cancel a hotel booking by PNR?
  - id: hotelModifyDetails
    intent: Change dates or room type on a hotel booking
    question: Can I change the dates or room type on my hotel booking?
  - id: hotelModifyBooking
    intent: Confirm changes to a hotel booking
    question: How do I confirm the new dates or room type on my hotel booking?
  phrasing_ops: 9
  slug: spotnana-hotel-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to manage invoicing.
  name: Spotnana Invoicing API
  phrasing_intents:
  - id: getInvoiceData
    intent: Get invoice data for invoice numbers
    question: How do I pull the invoice data for a list of invoice numbers?
  phrasing_ops: 1
  slug: spotnana-invoicing-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage company legal entities.
  name: Spotnana Legal Entities API
  phrasing_intents:
  - id: createLegalEntity
    intent: Create a legal entity
    question: How do I add a new legal entity to a company?
  - id: listLegalEntities
    intent: List a company's legal entities
    question: Which legal entities belong to my company?
  - id: getLegalEntity
    intent: Get a legal entity
    question: What are the details of one legal entity?
  - id: updateLegalEntity
    intent: Update a legal entity
    question: How do I change the billing currency of an existing legal entity?
  - id: deleteLegalEntity
    intent: Delete a legal entity
    question: How do I remove a legal entity from a company?
  phrasing_ops: 5
  slug: spotnana-legal-entities-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: The Loyalty Programs API from Spotnana — 1 operation(s) for loyalty programs.
  name: Spotnana Loyalty Programs API
  phrasing_intents:
  - id: getAirApplicableLoyalties
    intent: List airline loyalty programs
    question: Which airline loyalty programs can a traveler earn on a flight?
  phrasing_ops: 1
  slug: spotnana-loyalty-programs-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage company offices.
  name: Spotnana Offices API
  phrasing_intents:
  - id: createOffice
    intent: Create an office
    question: How do I add a new office for a legal entity?
  - id: listLegalEntityOffices
    intent: List offices of a legal entity
    question: Which offices does a particular legal entity have?
  - id: listOfficesV2
    intent: Search a company's offices
    question: How do I search all offices of a company by name?
  - id: getOffice
    intent: Get an office
    question: How do I look up one office by its ID?
  - id: updateOffice
    intent: Update an office
    question: How do I change an office's address or tax ID?
  - id: deleteOffice
    intent: Delete an office
    question: How do I remove an office?
  phrasing_ops: 6
  slug: spotnana-offices-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to manage partner public keys for token exchange authentication.
  name: Spotnana Partner Public Keys API
  phrasing_intents:
  - id: addPartnerPublicKey
    intent: Add partner public keys for token exchange
    question: How do I register a partner's public key so it can exchange tokens?
  - id: listPartnerPublicKeys
    intent: List partner public keys
    question: Which public keys are registered for token exchange with my partner?
  - id: revokePartnerPublicKey
    intent: Revoke a partner public key
    question: How do I stop a partner from exchanging tokens with a revoked key?
  phrasing_ops: 3
  slug: spotnana-partner-public-keys-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: The Personal Payment Sources API from Spotnana — 2 operation(s) for personal payment sources.
  name: Spotnana Personal Payment Sources API
  phrasing_intents:
  - id: listUserPaymentSources
    intent: List a user's personal payment sources
    question: Which cards and bank accounts does a user have saved for payments?
  - id: createPersonalPaymentSource
    intent: Add a personal payment source
    question: How do I let a traveler save a card or bank account for payments?
  - id: getPersonalPaymentSource
    intent: Fetch a personal payment source
    question: What card or bank account details are stored for one payment source?
  - id: deletePersonalPaymentSource
    intent: Remove a personal payment source
    question: How do I let a traveler remove a saved card or bank account?
  - id: updatePersonalPaymentSource
    intent: Update a personal payment source
    question: Can I change the details of a saved payment source?
  phrasing_ops: 5
  slug: spotnana-personal-payment-sources-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: The Roles API from Spotnana — 1 operation(s) for roles.
  name: Spotnana Roles API
  phrasing_intents:
  - id: getRbacInfo
    intent: Get a user's RBAC permissions
    question: What permissions does a given user have in Spotnana?
  phrasing_ops: 1
  slug: spotnana-roles-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: The Service Charge API from Spotnana — 1 operation(s) for service charge.
  name: Spotnana Service Charge API
  phrasing_intents:
  - id: listServiceCharges
    intent: List service charges for an entity
    question: What service charges have been applied to a trip?
  phrasing_ops: 1
  slug: spotnana-service-charge-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to manage service charge plans.
  name: Spotnana Service Charge Plan API
  phrasing_intents:
  - id: getCompanyPerTripSrvCharge
    intent: Get the company's per-trip service charge
    question: What per-trip service charge does my company have set?
  - id: setCompanyPerTripSrvCharge
    intent: Set the company's per-trip service charge
    question: How do I set a fixed charge per trip for my company?
  phrasing_ops: 2
  slug: spotnana-service-charge-plan-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: The Stealth Config API from Spotnana — 1 operation(s) for stealth config.
  name: Spotnana Stealth Config API
  phrasing_intents:
  - id: updateCompanyStealthConfig
    intent: Update a company's stealth config
    question: How do I change which stealth modes a company uses?
  - id: getCompanyStealthConfig
    intent: Get a company's stealth config
    question: What stealth modes are enabled for my company?
  phrasing_ops: 2
  slug: spotnana-stealth-config-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to enable per-tenant encryption (PTE) for a company.
  name: Spotnana Tenant Encryption API
  phrasing_intents:
  - id: provisionOrRotateTenantKey
    intent: Create or rotate a tenant's CMK
    question: How do I provision a customer-managed key for a tenant?
  phrasing_ops: 1
  slug: spotnana-tenant-encryption-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: The Trip Notes API from Spotnana — 2 operation(s) for trip notes.
  name: Spotnana Trip Notes API
  phrasing_intents:
  - id: createAgentNote
    intent: Add a note for trip agents
    question: How do I tell the agents handling a trip about a booking change?
  - id: listAgentNotes
    intent: Read agent notes on a trip
    question: What notes have agents left on a trip?
  - id: deleteAgentNote
    intent: Delete an agent note
    question: Can I remove an agent note from a trip?
  phrasing_ops: 3
  slug: spotnana-trip-notes-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to manage PNRs within trips.
  name: Spotnana Trip PNRs API
  phrasing_intents:
  - id: createPnrV3
    intent: Create a booking PNR
    question: How do I import a booking made outside Spotnana into a trip?
  - id: getPnrV3
    intent: Get a PNR for a trip
    question: What are the details of a booking PNR on a trip?
  - id: updatePnrV3
    intent: Update a PNR
    question: How do I change the travelers on a booking PNR?
  - id: addRemarkV3
    intent: Add a remark to a PNR
    question: How do I add a third-party remark to a booking PNR?
  - id: finalizePnr
    intent: Finalize a PNR
    question: How do I finalize a booking PNR so suppliers are notified?
  - id: suspendPnr
    intent: Suspend a PNR
    question: How do I suspend a PNR so updates via OBT are restricted?
  - id: cancelPnrV3
    intent: Cancel a PNR
    question: How do I cancel a booking PNR?
  - id: getCancellationDetails
    intent: Get cancellation details for a PNR
    question: What are the cancellation details for a booking PNR?
  phrasing_ops: 12
  slug: spotnana-trip-pnrs-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to manage trips.
  name: Spotnana Trips API
  phrasing_intents:
  - id: createTrip
    intent: Create a trip container
    question: How do I create a container for all PNRs on a trip?
  - id: readTrip
    intent: Get a trip (deprecated v2)
    question: Can I still fetch a trip by ID using the older v2 endpoint?
  - id: updateTrip
    intent: Update a trip (deprecated v2)
    question: Can I still update a trip's name with the older v2 endpoint?
  - id: getTripDetailsV3
    intent: Get a trip's details
    question: What are the details of a trip, including its refund and exchange policies?
  - id: deleteTrip
    intent: Delete a trip
    question: How do I delete a trip?
  - id: updateTripV3
    intent: Update a trip's contacts and preferences
    question: How do I change the contacts or communication preferences on a trip?
  - id: getUserTripSummariesList
    intent: List a user's trip summaries
    question: What trips has a particular user booked?
  - id: getCompanyTripSummariesList
    intent: List a company's trip summaries
    question: What trips has a company booked?
  phrasing_ops: 11
  slug: spotnana-trips-api
- baseURL: https://apis.spotnana.com
  baseurl_source: declared
  description: APIs to onboard and manage users.
  name: Spotnana Users API
  phrasing_intents:
  - id: createUser
    intent: Onboard a new user profile
    question: How do I add a new traveler profile to Spotnana?
  - id: queryUser
    intent: Find a user by email or external ID
    question: How do I find a user in a company by their email address?
  - id: listUsersV3
    intent: List users of a company or TMC
    question: How do I list all users at a company or TMC?
  - id: getUserInfo
    intent: Get a user's profile
    question: What details are stored for a single traveler profile?
  - id: deleteUser
    intent: Delete a user profile
    question: How do I remove a traveler profile from Spotnana?
  - id: updateUser
    intent: Update a user's profile and preferences
    question: How do I update a traveler's personal or business details?
  - id: getBusinessInfo
    intent: Get a user's business details
    question: What department, office and manager is a traveler assigned to?
  - id: updateBusinessInfo
    intent: Update a user's business details
    question: How do I change a traveler's department or manager?
  phrasing_ops: 26
  slug: spotnana-users-api
artifact_total: 77
asyncapis:
- description: ''
  name: Spotnana Webhooks
  slug: spotnana-webhooks
collections:
- collection_type: open
  name: Air API
  slug: open-spotnana-air-api
- collection_type: open
  name: Air Air Credits API
  slug: open-spotnana-air-credits-api
- collection_type: open
  name: Air API User API
  slug: open-spotnana-api-user-api
- collection_type: open
  name: Air Approval API
  slug: open-spotnana-approval-api
- collection_type: open
  name: Air Authentication API
  slug: open-spotnana-authentication-api
- collection_type: open
  name: Air Autocomplete API
  slug: open-spotnana-autocomplete-api
- collection_type: open
  name: Air Companies API
  slug: open-spotnana-companies-api
- collection_type: open
  name: Air Company Enrollment API
  slug: open-spotnana-company-enrollment-api
- collection_type: open
  name: Air Company Policies API
  slug: open-spotnana-company-policies-api
- collection_type: open
  name: Air Company Tier API
  slug: open-spotnana-company-tier-api
- collection_type: open
  name: Air Cost Centers API
  slug: open-spotnana-cost-centers-api
- collection_type: open
  name: Air Custom Fields API
  slug: open-spotnana-custom-fields-api
- collection_type: open
  name: Air Departments API
  slug: open-spotnana-departments-api
- collection_type: open
  name: Air Documents API
  slug: open-spotnana-documents-api
- collection_type: open
  name: Air Event Templates API
  slug: open-spotnana-event-templates-api
- collection_type: open
  name: Air Events API
  slug: open-spotnana-events-api
- collection_type: open
  name: Air Grades API
  slug: open-spotnana-grades-api
- collection_type: open
  name: Air Hotel API
  slug: open-spotnana-hotel-api
- collection_type: open
  name: Air Invoicing API
  slug: open-spotnana-invoicing-api
- collection_type: open
  name: Air Legal Entities API
  slug: open-spotnana-legal-entities-api
- collection_type: open
  name: Air Loyalty Programs API
  slug: open-spotnana-loyalty-programs-api
- collection_type: open
  name: Air Offices API
  slug: open-spotnana-offices-api
- collection_type: open
  name: Air Partner Public Keys API
  slug: open-spotnana-partner-public-keys-api
- collection_type: open
  name: Air Personal Payment Sources API
  slug: open-spotnana-personal-payment-sources-api
- collection_type: open
  name: Air Roles API
  slug: open-spotnana-roles-api
- collection_type: open
  name: Air Service Charge API
  slug: open-spotnana-service-charge-api
- collection_type: open
  name: Air Service Charge Plan API
  slug: open-spotnana-service-charge-plan-api
- collection_type: open
  name: Air Stealth Config API
  slug: open-spotnana-stealth-config-api
- collection_type: open
  name: Air Tenant Encryption API
  slug: open-spotnana-tenant-encryption-api
- collection_type: open
  name: Air Trip Notes API
  slug: open-spotnana-trip-notes-api
- collection_type: open
  name: Air Trip PNRs API
  slug: open-spotnana-trip-pnrs-api
- collection_type: open
  name: Air Trips API
  slug: open-spotnana-trips-api
- collection_type: open
  name: Air Users API
  slug: open-spotnana-users-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.spotnana.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.spotnana.com/newsroom/feed/
- group: other
  href: https://artifacts.apis.io/spotnana/capabilities/spotnana-capability-edges.yml
  title: Spotnana Business Capability Map
  type: CapabilityMap
  url: capabilities/spotnana-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/spotnana/overlays/spotnana-air-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spotnana-air-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://spotnana.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.spotnana.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.spotnana.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.spotnana.com/openapi/authapi
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.spotnana.com/integration/integration-intro
- group: docs
  title: ''
  type: Guides
  url: https://developer.spotnana.com/guides/guides-main
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.spotnana.com/changelog/changelog
- group: operate
  href: https://artifacts.apis.io/spotnana/changelog/spotnana-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spotnana-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spotnana.com
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.spotnana.com/releases/breaking_change_logs
- group: design
  title: ''
  type: Webhooks
  url: https://developer.spotnana.com/webhooks/webhook-main-intro
- group: design
  href: https://artifacts.apis.io/spotnana/asyncapi/spotnana-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spotnana-webhooks.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.spotnana.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Spotnana-Tech
- group: start
  title: ''
  type: Login
  url: https://app.spotnana.com
- group: agent
  href: https://artifacts.apis.io/spotnana/mcp/spotnana-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spotnana-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spotnana/llms/spotnana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spotnana-llms.txt
- group: agent
  href: https://artifacts.apis.io/spotnana/well-known/spotnana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spotnana-well-known.yml
- group: agent
  href: https://artifacts.apis.io/spotnana/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/spotnana/agentic-access/spotnana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spotnana-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spotnana/authentication/spotnana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spotnana-authentication.yml
- group: design
  href: https://artifacts.apis.io/spotnana/conventions/spotnana-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spotnana-conventions.yml
- group: design
  href: https://artifacts.apis.io/spotnana/errors/spotnana-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spotnana-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spotnana/lifecycle/spotnana-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spotnana-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spotnana/conformance/spotnana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spotnana-conformance.yml
- group: design
  href: https://artifacts.apis.io/spotnana/data-model/spotnana-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spotnana-data-model.yml
- group: start
  href: https://artifacts.apis.io/spotnana/sandbox/spotnana-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spotnana-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/spotnana/security/spotnana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotnana-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/spotnana/deprecation/spotnana-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/spotnana-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/spotnana/compliance/spotnana-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spotnana-compliance.yml
created: '2026-07-17'
description: Spotnana is a travel-as-a-service platform that powers corporate travel for travel management companies, enterprises, and partners through a modern, API-first booking and management stack. Its public developer platform exposes 11 REST APIs — Authentication, Users, Company, Policy, Trip, Air, Hotel, Event, Event Template, Payments, and Document — spanning ~211 operations for shopping and booking flights, hotels, and cars, managing trips and PNRs, modeling company structure and travel policy, running group events, and handling payments and documents. APIs use OAuth2 (client-credentials and RFC 8693 token-exchange) Bearer auth, a documented webhook surface for booking-lifecycle events, a dated changelog, an Atlassian status page, and a Redocly-hosted documentation MCP server.
image: https://developer.spotnana.com/img/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at developer.spotnana.com over HTTP; 6 tools listed.
  name: Spotnana MCP Server
  slug: spotnana-developer-docs
modified: '2026-10-06'
name: Spotnana
nav: Providers
network: true
overview: 'Spotnana publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Air API, Air Credits API, API User API, and 30 more. Tagged areas include Company, Travel, Corporate Travel, Travel Management, and Booking.


  The Spotnana catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Spotnana''s developer surface includes engineering blog, documentation, API reference, getting-started guide, changelog, authentication, sandbox, and 27 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Spotnana API Rules
  rule_count: 56
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 15
  slug: spotnana-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 48.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.3
  coverage:
    artifact_dirs: 31
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 64.9
    developer_ergonomics: 59.9
    discoverability: 80.0
    operational_transparency: 52.4
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 51.5
      total: 33
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/spotnana/spotnana-2026-08-17T082033.png
security:
- kind: authentication
  name: Spotnana Authentication
  slug: spotnana-authentication
  summary_line: http/oauth2 · 1 scheme
- kind: domain-security
  name: Spotnana Domain Security
  slug: spotnana-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: Authenticate and obtain a Spotnana API token
  slug: spotnana-authenticate
  url: https://artifacts.apis.io/spotnana/skills/spotnana-authenticate.md
- name: Create a trip and manage its PNRs
  slug: spotnana-manage-trip-pnr
  url: https://artifacts.apis.io/spotnana/skills/spotnana-manage-trip-pnr.md
- name: Onboard a company, its structure, and a traveler
  slug: spotnana-onboard-company
  url: https://artifacts.apis.io/spotnana/skills/spotnana-onboard-company.md
- name: Search and book a flight
  slug: spotnana-search-and-book-air
  url: https://artifacts.apis.io/spotnana/skills/spotnana-search-and-book-air.md
- name: Search and book a hotel
  slug: spotnana-search-and-book-hotel
  url: https://artifacts.apis.io/spotnana/skills/spotnana-search-and-book-hotel.md
slug: spotnana
tags:
- Company
- Travel
- Corporate Travel
- Travel Management
- Booking
- Air
- Hotels
- Payments
- Travel as a Service
website: https://spotnana.com
---
