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
  - rate-limits
  - security
  - sandbox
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
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: false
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 170
  human_in_the_loop: 15
  name: Avetta Agentic Access
  operation_count: 483
  slug: avetta-agentic-access
  summary_line: 483 operations · 170 acting · 15 human-in-the-loop
api_count: 6
apis:
- description: 'Avetta''s Open API surface, documented through the Avetta Developer Portal, lets client organizations select contractor and supplier endpoints and customize data synchronization between the Avetta One '
  name: Avetta Developer API
  slug: avetta-developer-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: The Account API from Avetta — 9 operation(s) for account.
  name: Avetta Account API
  phrasing_intents:
  - id: getConnectV1CorporateHierarchySites
    intent: List sites in a corporate hierarchy connection
    question: Which sites does a supplier connect to in the corporate hierarchy?
  - id: register-supplier
    intent: Register a new supplier
    question: How do I register a new supplier with Avetta?
  - id: put-v1-clients-clientId-suppliers-supplierId
    intent: Add external IDs to a supplier
    question: How do I add external IDs to an existing supplier account?
  - id: getSupplierProfile
    intent: Get a supplier's profile
    question: What profile information is stored for a supplier?
  - id: getConnectedSupplierProfile
    intent: List connected suppliers
    question: Which suppliers are connected to my account?
  - id: getContractors
    intent: List a supplier's sub- and prime contractors
    question: Who are the sub- and prime contractors linked to a supplier?
  - id: getFullHierarchy
    intent: Get the full corporate hierarchy
    question: What is the full hierarchy of sites under my corporate account?
  - id: getExternalIds
    intent: List a client's supplier external IDs
    question: Which external IDs are linked to suppliers at my client level?
  phrasing_ops: 9
  slug: avetta-account-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: The Accounts API allows you to retrieve account information.
  name: Avetta Accounts API
  phrasing_intents:
  - id: accounts
    intent: List accounts
    question: How do I find an account by its ID?
  phrasing_ops: 1
  slug: avetta-accounts-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Admin API provides administrative endpoints for system overview and management data. Access requires appropriate security permissions.
  name: Avetta Admin API
  phrasing_intents:
  - id: getAdminOverview
    intent: Get the admin overview
    question: How many users, vendors and documents does the admin see in the overview?
  phrasing_ops: 1
  slug: avetta-admin-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Auth API allows you to authenticate into Worker Management. Handles multi-factor authentication, password reset, and single sign-on.
  name: Avetta Auth API
  phrasing_intents:
  - id: authenticate
    intent: Get a deprecated user token (deprecated)
    question: How do I get a security token for a user with the old deprecated login?
  - id: token
    intent: Generate or refresh a security token
    question: How do I get an access and refresh token for a user in Connect or Worker Management?
  - id: isSSO
    intent: Check if a user is a single sign-on user
    question: Is this user a single sign-on user?
  - id: logout
    intent: Log out a user
    question: How do I log out a user and invalidate their access token?
  - id: requestPassword
    intent: Request a password reset email
    question: How do I send a password reset email to a user?
  - id: switchUser
    intent: Switch to another user
    question: How do I switch my session to another user?
  - id: updatePassword
    intent: Set a new password using an emailed token
    question: How do I change my password using the token from the email?
  - id: ValidateEmail
    intent: Confirm an email address change
    question: How do I confirm the change to my email address?
  phrasing_ops: 11
  slug: avetta-auth-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: '## How to authenticate Every request to the Avetta APIs must include an `Authorization` header. You can fill it in using **one** of two methods. Pick the one that fits your integration; you do not nee'
  name: Avetta Authentication API
  phrasing_intents:
  - id: postAuthV1Token
    intent: Get an access token for the API
    question: How do I get a bearer token to call the Avetta API?
  phrasing_ops: 1
  slug: avetta-authentication-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: The Compliance API from Avetta — 20 operation(s) for compliance.
  name: Avetta Compliance API
  phrasing_intents:
  - id: getApiV1SuppliersCount
    intent: Count suppliers
    question: How many suppliers are in my account?
  - id: getApiV1SuppliersBySupplierId
    intent: Get a supplier's data
    question: What is the compliance status of one supplier?
  - id: getApiV2SuppliersCount
    intent: Count suppliers (v2)
    question: How many suppliers does the v2 endpoint return?
  - id: getApiV2Suppliers
    intent: List suppliers (v2)
    question: Which suppliers are connected to my clients?
  - id: getApiV2SuppliersBySupplierId
    intent: Get a supplier's data (v2)
    question: What does the v2 endpoint return for one supplier?
  - id: getApiV1Flags
    intent: List flags
    question: Which flags are set on my suppliers?
  - id: getApiV1FlagsCount
    intent: Count flags
    question: How many flags are set on my suppliers?
  - id: getApiV1FilesBySupplierIdByFileNameId
    intent: Download a supplier file
    question: How do I download a file a supplier submitted?
  phrasing_ops: 20
  slug: avetta-compliance-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Countries API allows you to retrieve country information. Get country data, dialing codes, and more.
  name: Avetta Countries API
  phrasing_intents:
  - id: getCountries
    intent: List countries
    question: Which countries are available for worker profiles?
  - id: getCountry
    intent: Look up a country by id or code
    question: How do I get a country record when I only know its id?
  phrasing_ops: 2
  slug: avetta-countries-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: The endpoints to credit events.
  name: Avetta Credit API
  phrasing_intents:
  - id: getCreditForm
    intent: Get the credit form for an event
    question: What fields are needed to credit an event?
  - id: creditEvent
    intent: Credit a user for an event requirement
    question: How do I credit a user for a requirement on an event?
  - id: uploadCreditFiles
    intent: Upload a file to an event credit
    question: How do I upload a file to an event credit?
  - id: getCreditFiles
    intent: List files attached to an event credit
    question: Which files are attached to a credit for an event?
  - id: deleteCreditFiles
    intent: Delete a file from an event credit
    question: How do I remove a file from an event credit?
  phrasing_ops: 5
  slug: avetta-credit-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: Endpoints that are deprecated and will be removed in future versions.
  name: Avetta Deprecated Endpoints API
  phrasing_intents:
  - id: postV1FormsActions
    intent: Approve or reject a form
    question: How do I approve a supplier's form submission?
  - id: getV1FormsActivities
    intent: List comments on a form
    question: What comments have been left on a supplier's form?
  - id: getV1FormsCount
    intent: Count forms matching criteria
    question: How many supplier forms exist for a client?
  - id: getV1FormsStatuses
    intent: List statuses a form can move to
    question: Which statuses can a form be moved to next?
  - id: getV2Insurance
    intent: List contractors' insurance
    question: Which contractors have insurance that expires within 90 days?
  - id: getV2InsuranceCount
    intent: Count contractors' insurance records
    question: How many contractors have insurance?
  - id: getV1Audits
    intent: List supplier audits
    question: What audits have been run on a supplier?
  - id: getV1AuditsCount
    intent: Count supplier audits
    question: How many audits exist for a contractor?
  phrasing_ops: 12
  slug: avetta-deprecated-endpoints-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Event API allows you to retrieve event / requirement information.
  name: Avetta Event API
  phrasing_intents:
  - id: getEvent
    intent: List events
    question: What events are available in Avetta?
  - id: clearEventBookmark
    intent: Clear SCORM bookmarks for an event
    question: How do I clear the SCORM bookmarks for an event?
  - id: viewDocumentID
    intent: Mark an event document as viewed or downloaded
    question: How do I mark a requirement file as viewed or downloaded?
  - id: uploadDocumentID
    intent: Upload a document for an event
    question: How do I upload a document for an event's documents review?
  - id: deleteDocument
    intent: Delete an event document
    question: How do I delete an uploaded document from an event?
  - id: getDocument
    intent: Download an event document (base64)
    question: How do I download an uploaded document for an event?
  - id: reviewEvent
    intent: Submit an event for credit review
    question: How do I submit an event for credit review?
  phrasing_ops: 7
  slug: avetta-event-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Events API allows you to list events.
  name: Avetta Events API
  phrasing_intents:
  - id: getEvents
    intent: List events a user can see
    question: Which events are visible to me as a worker?
  - id: getEventsID
    intent: Get one event
    question: What details are in a single event?
  - id: getEventsVariances
    intent: List events for variances
    question: Which events are available to the variances team?
  - id: getEventsVariancesID
    intent: Get one variance event
    question: What does a single variance event contain?
  - id: getEventsCredits
    intent: List events for credit
    question: Which events can the credit team see?
  - id: getEventsCreditsID
    intent: Get one credit event
    question: What does a single credit event look like?
  - id: getEventsElectives
    intent: List elective events
    question: What elective events are available to me?
  - id: getEventsElectivesID
    intent: Get one elective event
    question: What does a single elective event return?
  phrasing_ops: 8
  slug: avetta-events-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: The Languages API allows you to retrieve language information.
  name: Avetta Languages API
  phrasing_intents:
  - id: getLanguage
    intent: Get a language by code
    question: What are the details of a language with a given language code?
  - id: getLanguageStrings
    intent: Get language strings for a language code
    question: How do I get the translated strings for a language?
  phrasing_ops: 2
  slug: avetta-languages-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_activity-controller API from Avetta — 1 operation(s) for pegasuslogpoint_activity-controller.
  name: Avetta Pegasus Logpoint Activity Controller API
  phrasing_intents:
  - id: getActivity
    intent: Get activity for a logpoint
    question: What has happened on a given logpoint?
  phrasing_ops: 1
  slug: avetta-pegasuslogpoint-activity-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_activity-type-controller API from Avetta — 1 operation(s) for pegasuslogpoint_activity-type-controller.
  name: Avetta Pegasus Logpoint Activity Type Controller API
  phrasing_intents:
  - id: getActivityTypes
    intent: List activity types for a logpoint
    question: What activity types can be logged at a logpoint?
  phrasing_ops: 1
  slug: avetta-pegasuslogpoint-activity-type-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_induction-controller API from Avetta — 2 operation(s) for pegasuslogpoint_induction-controller.
  name: Avetta Pegasus Logpoint Induction Controller API
  phrasing_intents:
  - id: logInductionComplete
    intent: Log that induction is complete
    question: How do I mark an induction as complete at a logpoint?
  - id: getFlashInduction
    intent: Get a flash induction record
    question: What does a flash induction record contain?
  phrasing_ops: 2
  slug: avetta-pegasuslogpoint-induction-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_logpoint-access-controller API from Avetta — 1 operation(s) for pegasuslogpoint_logpoint-access-controller.
  name: Avetta Pegasus Logpoint Logpoint Access Controller API
  phrasing_intents:
  - id: getUpdatedSitePeople_1
    intent: Get people whose site access changed
    question: Which people at a site had their access changed since my last sync?
  phrasing_ops: 1
  slug: avetta-pegasuslogpoint-logpoint-access-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_logpoint-connectivity-controller API from Avetta — 1 operation(s) for pegasuslogpoint_logpoint-connectivity-controller.
  name: Avetta Pegasus Logpoint Logpoint Connectivity Controller API
  phrasing_intents:
  - id: uploadConnectivityRecords_1
    intent: Upload connectivity records for a Logpoint
    question: How do I send connectivity data from a Logpoint to Pegasus?
  phrasing_ops: 1
  slug: avetta-pegasuslogpoint-logpoint-connectivity-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_logpoint-connectivity-controller-v-2 API from Avetta — 1 operation(s) for pegasuslogpoint_logpoint-connectivity-controller-v-2.
  name: Avetta Pegasus Logpoint Logpoint Connectivity Controller V 2 API
  phrasing_intents:
  - id: uploadConnectivityRecords
    intent: Upload connectivity records for a Logpoint
    question: How do I send connectivity data from a Logpoint to Pegasus?
  phrasing_ops: 1
  slug: avetta-pegasuslogpoint-logpoint-connectivity-controller-v-2-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_logpoint-controller API from Avetta — 10 operation(s) for pegasuslogpoint_logpoint-controller.
  name: Avetta Pegasus Logpoint Logpoint Controller API
  phrasing_intents:
  - id: checkIn
    intent: Check a worker into a logpoint
    question: How do I check a worker into a logpoint?
  - id: multiCheckIn
    intent: Check many workers into logpoints at once
    question: Can I check in several workers into logpoints in one request?
  - id: logEvent
    intent: Log an event at a logpoint
    question: How do I record an event like a site visit at a logpoint?
  - id: logAlcolizerResult
    intent: Log a breathalyzer result at a logpoint
    question: How do I record a breathalyzer result at a logpoint?
  - id: logAction
    intent: Log an action taken at a logpoint
    question: How do I record an action taken at a logpoint?
  - id: getSiteLogpoints
    intent: List logpoints at a site
    question: Which logpoints are set up at a site?
  - id: getLicense
    intent: Get a logpoint's license
    question: What license is a logpoint running?
  - id: get
    intent: Get a logpoint
    question: How do I look up one logpoint?
  phrasing_ops: 10
  slug: avetta-pegasuslogpoint-logpoint-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_logpoint-hardware-controller API from Avetta — 1 operation(s) for pegasuslogpoint_logpoint-hardware-controller.
  name: Avetta Pegasus Logpoint Logpoint Hardware Controller API
  phrasing_intents:
  - id: uploadHardwareInfo
    intent: Upload hardware information for a Logpoint
    question: How do I report hardware details for a Logpoint device?
  phrasing_ops: 1
  slug: avetta-pegasuslogpoint-logpoint-hardware-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_logpoint-licence-controller API from Avetta — 2 operation(s) for pegasuslogpoint_logpoint-licence-controller.
  name: Avetta Pegasus Logpoint Logpoint Licence Controller API
  phrasing_intents:
  - id: verifyLicence
    intent: Verify a Logpoint license
    question: How do I check that a Logpoint license is valid?
  - id: registerLicence
    intent: Register a Logpoint license
    question: How do I register a new Logpoint license?
  phrasing_ops: 2
  slug: avetta-pegasuslogpoint-logpoint-licence-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_logpoint-message-controller API from Avetta — 3 operation(s) for pegasuslogpoint_logpoint-message-controller.
  name: Avetta Pegasus Logpoint Logpoint Message Controller API
  phrasing_intents:
  - id: getSiteMessages
    intent: Get messages for a site
    question: What messages are posted for a site?
  - id: getCardholderMessages
    intent: Get messages for a cardholder
    question: What messages are sent to a cardholder?
  - id: getCompanyMessages
    intent: Get messages for a company
    question: What messages are posted for a company?
  phrasing_ops: 3
  slug: avetta-pegasuslogpoint-logpoint-message-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_logpoint-person-controller API from Avetta — 16 operation(s) for pegasuslogpoint_logpoint-person-controller.
  name: Avetta Pegasus Logpoint Logpoint Person Controller API
  phrasing_intents:
  - id: createPendingAlcolizerResult
    intent: Record a pending alcohol test result
    question: How do I log a pending alcohol test result for a visitor?
  - id: createVisitor
    intent: Add a visitor to a logpoint site
    question: How do I add a visitor to a site's logpoint?
  - id: searchIndividuals
    intent: Search people at a logpoint site
    question: Which people have been logged in at a site?
  - id: getIndividual
    intent: Get a person's profile at a logpoint site
    question: What details are stored for a person at a site?
  - id: getWatermark
    intent: Get a person's watermark
    question: Where is a person's watermark stored?
  - id: getRolesForIndividual
    intent: List a person's roles at a logpoint site
    question: What roles does a person hold at a site?
  - id: getPhoto
    intent: Get a person's photo
    question: Where do I get a person's photo for a site?
  - id: getLastOnsiteLogEntryForLogpointSite
    intent: Get a person's last onsite log entry
    question: When did a person last enter a site?
  phrasing_ops: 16
  slug: avetta-pegasuslogpoint-logpoint-person-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusLogpoint_safety-selection-controller API from Avetta — 3 operation(s) for pegasuslogpoint_safety-selection-controller.
  name: Avetta Pegasus Logpoint Safety Selection Controller API
  phrasing_intents:
  - id: getSafetySelections
    intent: List safety selections for a logpoint
    question: Which safety selections are configured for a logpoint?
  - id: getSafetySelection
    intent: Get one safety selection
    question: How do I view a single safety selection on a logpoint?
  - id: getSafetySelectionMap
    intent: Get the location map of a safety selection
    question: Can I see the map of a safety selection's locations?
  phrasing_ops: 3
  slug: avetta-pegasuslogpoint-safety-selection-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_external-company-subscription-controller API from Avetta — 3 operation(s) for pegasusscope_external-company-subscription-controller.
  name: Avetta Pegasus Scope External Company Subscription Controller API
  phrasing_intents:
  - id: updateSubscription_1
    intent: Update a company's subscription (legacy endpoint)
    question: Can I change a company's subscription expiry with the older v1 endpoint?
  - id: updateSubscription
    intent: Change a company's scope subscription expiry
    question: Can I extend the expiry date of a company's subscription in Pegasus Scope?
  - id: suspend
    intent: Suspend a company's Pegasus Scope subscription
    question: How do I suspend a company's subscription in Pegasus Scope?
  - id: unsuspend
    intent: Unsuspend a company in a scope
    question: Can I undo a suspension of a company's subscription?
  phrasing_ops: 4
  slug: avetta-pegasusscope-external-company-subscription-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_login-controller API from Avetta — 1 operation(s) for pegasusscope_login-controller.
  name: Avetta Pegasus Scope Login Controller API
  phrasing_intents:
  - id: login_1
    intent: Log in to Pegasus Scope
    question: How do I authenticate to Pegasus Scope with a username and password?
  phrasing_ops: 1
  slug: avetta-pegasusscope-login-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_rto-employee-controller API from Avetta — 2 operation(s) for pegasusscope_rto-employee-controller.
  name: Avetta Pegasus Scope Rto Employee Controller API
  phrasing_intents:
  - id: getEmployees_1
    intent: List employees in an RTO company
    question: Which employees are on an RTO company's roster?
  - id: getEmployees_2
    intent: Get one employee in an RTO company
    question: Can I look up a single employee by person ID?
  phrasing_ops: 2
  slug: avetta-pegasusscope-rto-employee-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-access-key-controller API from Avetta — 1 operation(s) for pegasusscope_scope-access-key-controller.
  name: Avetta Pegasus Scope Scope Access Key Controller API
  phrasing_intents:
  - id: getKeyCompetencies
    intent: Get a scope access key's key competencies
    question: What key competencies are attached to a Pegasus Scope access key?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-access-key-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-card-design-controller API from Avetta — 2 operation(s) for pegasusscope_scope-card-design-controller.
  name: Avetta Pegasus Scope Scope Card Design Controller API
  phrasing_intents:
  - id: getCardDesigns
    intent: List card designs for a scope
    question: What card designs are available for a scope?
  - id: getDesign
    intent: Get one card design
    question: How do I fetch a single card design?
  phrasing_ops: 2
  slug: avetta-pegasusscope-scope-card-design-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-cert-controller API from Avetta — 1 operation(s) for pegasusscope_scope-cert-controller.
  name: Avetta Pegasus Scope Scope Cert Controller API
  phrasing_intents:
  - id: getCerts
    intent: List scope certificates
    question: What certificates are issued for a scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-cert-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-company-cert-controller API from Avetta — 2 operation(s) for pegasusscope_scope-company-cert-controller.
  name: Avetta Pegasus Scope Scope Company Cert Controller API
  phrasing_intents:
  - id: getCompanyCerts
    intent: List a company's scope certificates
    question: What certificates are assigned to a company in a scope?
  - id: getCertAssignmentVerifiedDoc
    intent: Get a verified document for a cert assignment
    question: How do I download the verified document behind a certificate assignment?
  phrasing_ops: 2
  slug: avetta-pegasusscope-scope-company-cert-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-company-controller API from Avetta — 13 operation(s) for pegasusscope_scope-company-controller.
  name: Avetta Pegasus Scope Scope Company Controller API
  phrasing_intents:
  - id: updateCompany
    intent: Update a company's details
    question: How do I change a company's contact email or phone number?
  - id: patchCompany
    intent: Patch a company's fields
    question: Can I partially update a company with a patch map?
  - id: getCompany
    intent: Get a company's details
    question: What are the details of a company in a scope?
  - id: createScopeCompanyAssociation
    intent: Associate a company with a scope
    question: How do I link a company to a scope?
  - id: deleteScopeCompanyAssociation
    intent: Remove a company from a scope
    question: How do I unlink a company from a scope?
  - id: integrateScopeCompanyAssociation
    intent: Integrate a company into a scope
    question: How do I integrate a company into a scope?
  - id: registerCompany
    intent: Register a company in a scope
    question: How do I register a new company in a scope?
  - id: registerCompany_1
    intent: Register a company by client external key
    question: Can I register a company using its external system key?
  phrasing_ops: 16
  slug: avetta-pegasusscope-scope-company-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-company-relationship-controller API from Avetta — 8 operation(s) for pegasusscope_scope-company-relationship-controller.
  name: Avetta Pegasus Scope Scope Company Relationship Controller API
  phrasing_intents:
  - id: createCompanyRelationship
    intent: Create a sub-contractor relationship
    question: How do I make a company a sub-contractor of another in a scope?
  - id: registerCompanyAndCreateRelationship
    intent: Register a new company and link it as a sub-contractor
    question: How do I register a new company and make it a sub-contractor at the same time?
  - id: getCompanySubContractorRelationships
    intent: List a company's sub-contractor relationships
    question: Which companies is a given company a sub-contractor for?
  - id: searchPotentialCompanySubContractors
    intent: Search companies that could be sub-contractors
    question: Which companies could I add as sub-contractors?
  - id: searchCompaniesForRelationship
    intent: Search companies to link as a sub-contractor
    question: How do I find a company to make a sub-contractor?
  - id: getCompanyPrimaryContractorRelationships
    intent: List a company's primary contractor relationships
    question: Which companies is a given company a primary contractor for?
  - id: searchPotentialPrimaryContractors
    intent: Search companies that could be primary contractors
    question: Which companies could I add as primary contractors?
  - id: removeCompanyRelationship
    intent: Remove a company relationship
    question: How do I end a sub-contractor relationship between two companies?
  phrasing_ops: 8
  slug: avetta-pegasusscope-scope-company-relationship-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-company-site-controller API from Avetta — 1 operation(s) for pegasusscope_scope-company-site-controller.
  name: Avetta Pegasus Scope Scope Company Site Controller API
  phrasing_intents:
  - id: getSiteAssociations
    intent: List sites associated with a company
    question: Which sites are linked to a company in a scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-company-site-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-company-sms-review-controller API from Avetta — 1 operation(s) for pegasusscope_scope-company-sms-review-controller.
  name: Avetta Pegasus Scope Scope Company Sms Review Controller API
  phrasing_intents:
  - id: getCurrentSMSReview
    intent: Get the current SMS review for a company
    question: What is the current SMS review status for a company in a scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-company-sms-review-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-company-subscription-controller API from Avetta — 2 operation(s) for pegasusscope_scope-company-subscription-controller.
  name: Avetta Pegasus Scope Scope Company Subscription Controller API
  phrasing_intents:
  - id: getCurrentAndFutureSubscriptions
    intent: List a company's current and future subscriptions
    question: What subscriptions does a company have now and in the future?
  - id: getLatestSubscription
    intent: Get a company's latest subscription
    question: What is the most recent subscription for a company?
  phrasing_ops: 2
  slug: avetta-pegasusscope-scope-company-subscription-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-competency-assignment-controller API from Avetta — 2 operation(s) for pegasusscope_scope-competency-assignment-controller.
  name: Avetta Pegasus Scope Scope Competency Assignment Controller API
  phrasing_intents:
  - id: getCompetencyAssignmentsForScope
    intent: Get competency assignments for a scope
    question: Which workers have been assigned a given competency within a scope?
  - id: getChanges
    intent: List competency assignment changes in a scope
    question: What competency assignments changed in a scope between two dates?
  phrasing_ops: 2
  slug: avetta-pegasusscope-scope-competency-assignment-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-competency-controller API from Avetta — 7 operation(s) for pegasusscope_scope-competency-controller.
  name: Avetta Pegasus Scope Scope Competency Controller API
  phrasing_intents:
  - id: integrateSingleCompetency_1
    intent: Integrate a competency into a scope
    question: How do I add a competency to a Pegasus Scope that expires after a set duration?
  - id: integrateSingleCompetency
    intent: Integrate a single competency into a scope
    question: How do I integrate one global competency into a scope with its own document and expiry rules?
  - id: searchCompetencies
    intent: Search a scope's competencies
    question: Which competencies exist in a scope?
  - id: getCompetency_1
    intent: Get a competency (GET version)
    question: How do I fetch a competency with the GET endpoint?
  - id: getCompetencyFileDefinition
    intent: Get a competency's file definition
    question: Which documents does a competency require?
  - id: getCompetencyGlobals
    intent: Get competency globals for a scope
    question: What competency globals are defined for a scope?
  - id: getCompetencyByClientKey
    intent: Find a competency by client key
    question: How do I find a competency using its external system key?
  - id: getCompetencies
    intent: Get several competencies by ID
    question: How do I fetch multiple competencies at once?
  phrasing_ops: 8
  slug: avetta-pegasusscope-scope-competency-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-controller API from Avetta — 5 operation(s) for pegasusscope_scope-controller.
  name: Avetta Pegasus Scope Scope Controller API
  phrasing_intents:
  - id: getScope
    intent: Get a scope
    question: What is the status of a scope?
  - id: getScopeValidationSummary
    intent: Get a scope's validation summary
    question: Is a scope valid?
  - id: getScopePortal
    intent: Get a scope's portal URL
    question: Where is the portal for a scope?
  - id: getScopeDetails
    intent: Get a scope's details
    question: What details are stored for a scope?
  - id: getScopeJasperCredentials
    intent: Get a scope's Jasper credentials
    question: What Jasper credentials are stored for a scope?
  phrasing_ops: 5
  slug: avetta-pegasusscope-scope-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-crew-controller API from Avetta — 10 operation(s) for pegasusscope_scope-crew-controller.
  name: Avetta Pegasus Scope Scope Crew Controller API
  phrasing_intents:
  - id: getCrew
    intent: Get a crew
    question: What are the details of a specific crew?
  - id: editCrew
    intent: Edit a crew
    question: Can I rename a crew or change its minimum member count?
  - id: searchCrews
    intent: Search crews in a scope
    question: Which crews exist in a given scope?
  - id: addCrew
    intent: Add a crew
    question: How do I create a new crew in a scope?
  - id: addCrewMembers
    intent: Add members to a crew
    question: How do I add workers to an existing crew?
  - id: searchPossibleCrewMembers
    intent: Find workers who could join a crew
    question: Which workers are eligible to be added to a crew?
  - id: searchCrewMembers
    intent: List a crew's members
    question: Who are the members of a crew?
  - id: searchCrewMembersByOnsiteStatus
    intent: List crew onsite logs
    question: Which workers on a crew are onsite right now?
  phrasing_ops: 12
  slug: avetta-pegasusscope-scope-crew-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-employee-competency-controller API from Avetta — 2 operation(s) for pegasusscope_scope-employee-competency-controller.
  name: Avetta Pegasus Scope Scope Employee Competency Controller API
  phrasing_intents:
  - id: assignCompetency_1
    intent: Assign a competency to an employee
    question: How do I record a training competency for a contractor in Pegasus Scope?
  - id: assignCompetencyDetailed_1
    intent: Assign a detailed competency to an employee
    question: How do I add a competency with steps and verification to an employee in a scope?
  phrasing_ops: 2
  slug: avetta-pegasusscope-scope-employee-competency-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-employee-controller API from Avetta — 6 operation(s) for pegasusscope_scope-employee-controller.
  name: Avetta Pegasus Scope Scope Employee Controller API
  phrasing_intents:
  - id: integrateEmployee_1
    intent: Integrate an employee (PUT)
    question: How do I push an employee into a scope with a PUT request?
  - id: integrateEmployee
    intent: Integrate an employee (POST)
    question: How do I create an employee record in a scope with a POST request?
  - id: integratePartialEmployee_1
    intent: Update an employee's profile via v1 (PUT)
    question: How do I partially update an employee record using the v1 API with a PUT request?
  - id: integratePartialEmployee
    intent: Update an employee's profile via v1 (POST)
    question: How do I update an employee's details through the v1 POST endpoint?
  - id: getEmployees
    intent: Search employees in a scope
    question: How do I find employees in a scope by name or date of birth?
  - id: getEmployees_3
    intent: Get an employee by person ID
    question: How do I look up one employee in a scope by their person ID?
  - id: getEmployeeByIdKey
    intent: Find an employee by external and ID key
    question: How do I find an employee using the external system key and ID key?
  - id: getEmployee_1
    intent: Get an employee by external and ID key in a company
    question: How do I find an employee by its external and ID key within one company?
  phrasing_ops: 8
  slug: avetta-pegasusscope-scope-employee-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-enrolment-controller API from Avetta — 1 operation(s) for pegasusscope_scope-enrolment-controller.
  name: Avetta Pegasus Scope Scope Enrolment Controller API
  phrasing_intents:
  - id: getCardmakerExport
    intent: Get a Scope enrolment cardmaker export
    question: How do I download the cardmaker design for a Scope enrolment course?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-enrolment-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-evacuation-controller API from Avetta — 3 operation(s) for pegasusscope_scope-evacuation-controller.
  name: Avetta Pegasus Scope Scope Evacuation Controller API
  phrasing_intents:
  - id: getEvacuationDetails
    intent: Get evacuation details for a scope
    question: What are the current evacuation details for a Pegasus Scope?
  - id: getUnProcessedSafetySelectees
    intent: List safety selectees not yet processed
    question: Which safety selectees in a scope have not been processed yet?
  - id: getEvacuationEventHistory
    intent: Get evacuation event history
    question: What happened during an evacuation in a scope over a date range?
  phrasing_ops: 3
  slug: avetta-pegasusscope-scope-evacuation-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-hierarchy-controller API from Avetta — 2 operation(s) for pegasusscope_scope-hierarchy-controller.
  name: Avetta Pegasus Scope Scope Hierarchy Controller API
  phrasing_intents:
  - id: getHierarchyTree
    intent: Get a scope's hierarchy tree
    question: What does the hierarchy tree look like for a given scope?
  - id: saveHierarchyTree
    intent: Save a scope's hierarchy tree
    question: How do I save a new account or site hierarchy under a scope?
  - id: moveHierarchyTree
    intent: Move a hierarchy tree
    question: Can I move an account or site within a scope's hierarchy?
  phrasing_ops: 3
  slug: avetta-pegasusscope-scope-hierarchy-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-logpoint-controller API from Avetta — 1 operation(s) for pegasusscope_scope-logpoint-controller.
  name: Avetta Pegasus Scope Scope Logpoint Controller API
  phrasing_intents:
  - id: getLogpointsForScope
    intent: List log points for a scope
    question: Which log points are configured for a scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-logpoint-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-onsite-log-controller API from Avetta — 5 operation(s) for pegasusscope_scope-onsite-log-controller.
  name: Avetta Pegasus Scope Scope Onsite Log Controller API
  phrasing_intents:
  - id: forceLogout
    intent: Force a worker off-site log out
    question: How do I kick a worker off-site who is still logged in?
  - id: login
    intent: Log a worker on-site
    question: How do I record a worker's on-site login at a log point?
  - id: getOnsiteNow
    intent: List workers currently on-site
    question: Who is on-site right now at a scope?
  - id: getUpdatedLogs
    intent: Get on-site logs updated since a time
    question: Which on-site log records have changed since a given date?
  - id: getOnsiteLogs
    intent: List on-site worker logins for a date range
    question: Which workers logged on-site between two dates?
  phrasing_ops: 5
  slug: avetta-pegasusscope-scope-onsite-log-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-access-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-access-controller.
  name: Avetta Pegasus Scope Scope Person Access Controller API
  phrasing_intents:
  - id: checkScopeAccessForAllLogpoints
    intent: Check a person's access across all logpoints in a scope
    question: Does a person have access to every logpoint in a scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-person-access-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-access-key-controller API from Avetta — 4 operation(s) for pegasusscope_scope-person-access-key-controller.
  name: Avetta Pegasus Scope Scope Person Access Key Controller API
  phrasing_intents:
  - id: addKey
    intent: Add an access key to a person
    question: How do I give a person an access key to a site?
  - id: removeAccessKeys
    intent: Remove an access key from a person
    question: How do I take away a person's access key?
  - id: getAccessKeys
    intent: List a person's access keys
    question: Which access keys does a person have?
  - id: searchAccessKeyStatus
    intent: Search a person's access key status
    question: Is a person's access key active or expired?
  - id: getAccessKeysForScope
    intent: List access keys assigned in a scope
    question: Which access keys are assigned within a scope?
  phrasing_ops: 5
  slug: avetta-pegasusscope-scope-person-access-key-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-assignable-role-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-assignable-role-controller.
  name: Avetta Pegasus Scope Scope Person Assignable Role Controller API
  phrasing_intents:
  - id: findRolesAvailableForAssignment
    intent: List roles a person can be assigned
    question: Which roles can I assign to a person in a scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-person-assignable-role-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-block-controller API from Avetta — 3 operation(s) for pegasusscope_scope-person-block-controller.
  name: Avetta Pegasus Scope Scope Person Block Controller API
  phrasing_intents:
  - id: createBlock
    intent: Block a person in a scope
    question: How do I block a person from a scope?
  - id: getPossibleBlockAssignmentScopes
    intent: List scopes a person can be blocked in
    question: Which scopes can I assign a block on a person to?
  - id: removeBlock
    intent: Remove a block on a person
    question: How do I lift a block on a person?
  phrasing_ops: 3
  slug: avetta-pegasusscope-scope-person-block-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-by-other-id-site-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-by-other-id-site-controller.
  name: Avetta Pegasus Scope Scope Person By Other ID Site Controller API
  phrasing_intents:
  - id: addSiteAssociation_1
    intent: Associate a person with a site by other ID
    question: How do I link a person's other ID value to a site in a scope?
  - id: removeSiteAssociation_1
    intent: Remove a person-site association by other ID
    question: How do I unlink a person's other ID value from a site?
  phrasing_ops: 2
  slug: avetta-pegasusscope-scope-person-by-other-id-site-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-card-print-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-card-print-controller.
  name: Avetta Pegasus Scope Scope Person Card Print Controller API
  phrasing_intents:
  - id: getCardholderCards
    intent: List cards ready to print for cardholders
    question: Which cards are waiting to be printed for a scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-person-card-print-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-company-client-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-company-client-controller.
  name: Avetta Pegasus Scope Scope Person Company Client Controller API
  phrasing_intents:
  - id: addEmployee_1
    intent: Add an employee to a scope
    question: How do I add a person to a scope using their external person and company keys?
  - id: removeEmployee_1
    intent: Remove an employee from a scope
    question: How do I remove a person from a scope using their external keys?
  phrasing_ops: 2
  slug: avetta-pegasusscope-scope-person-company-client-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-company-controller API from Avetta — 2 operation(s) for pegasusscope_scope-person-company-controller.
  name: Avetta Pegasus Scope Scope Person Company Controller API
  phrasing_intents:
  - id: getEmployee
    intent: Get an employee's company assignment
    question: Which company is a person assigned to in a scope?
  - id: editEmployee
    intent: Edit an employee's company assignment
    question: Can I change an employee's employment status or department?
  - id: addEmployee
    intent: Add an employee to a company
    question: How do I add a new person to a company?
  - id: removeEmployee
    intent: Remove an employee from a company
    question: Can I remove a person from a company?
  - id: updateDefaultCompany
    intent: Make a company the default for an employee
    question: How do I set a default company for a person?
  phrasing_ops: 5
  slug: avetta-pegasusscope-scope-person-company-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-company-realm-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-company-realm-controller.
  name: Avetta Pegasus Scope Scope Person Company Realm Controller API
  phrasing_intents:
  - id: addRealmAssociation
    intent: Add a realm association to a person
    question: How do I give a person access to a realm through their company?
  - id: removeRealmAssociation
    intent: Remove a realm association
    question: How do I take a person out of a realm?
  phrasing_ops: 2
  slug: avetta-pegasusscope-scope-person-company-realm-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-company-site-client-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-company-site-client-controller.
  name: Avetta Pegasus Scope Scope Person Company Site Client Controller API
  phrasing_intents:
  - id: addSiteAssociation_2
    intent: Add a contractor site association
    question: How do I associate a contractor with a site in Pegasus Scope?
  - id: removeSiteAssociation_2
    intent: Remove a contractor site association
    question: How do I remove a contractor's site association?
  phrasing_ops: 2
  slug: avetta-pegasusscope-scope-person-company-site-client-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-company-site-controller API from Avetta — 4 operation(s) for pegasusscope_scope-person-company-site-controller.
  name: Avetta Pegasus Scope Scope Person Company Site Controller API
  phrasing_intents:
  - id: addSiteAssociation
    intent: Add a site to a person's company association
    question: How do I associate a site with a person at a company?
  - id: removeSiteAssociation
    intent: Remove a site from a person's company association
    question: How do I disassociate a site from a person at a company?
  - id: getPossibleSites
    intent: List sites a person could be added to
    question: Which sites could a person be added to at a company?
  - id: getPossibleSitesForPotentialEmployeeAndRealm
    intent: List sites for a potential employee
    question: Which sites could a potential employee be added to?
  - id: getPossibleSitesForEmployeeAndRealm
    intent: Find sites an employee can be booked to
    question: Which sites are possible for an employee to be booked to at a company?
  phrasing_ops: 5
  slug: avetta-pegasusscope-scope-person-company-site-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-competency-client-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-competency-client-controller.
  name: Avetta Pegasus Scope Scope Person Competency Client Controller API
  phrasing_intents:
  - id: getPersonCompetencies_1
    intent: Get a person's competencies in a scope
    question: What competencies does a person hold in a given scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-person-competency-client-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-competency-controller API from Avetta — 24 operation(s) for pegasusscope_scope-person-competency-controller.
  name: Avetta Pegasus Scope Scope Person Competency Controller API
  phrasing_intents:
  - id: updatePersonCompetencyUploadFileReviewStatus
    intent: Review a competency document upload
    question: How do I approve or reject a worker's uploaded document for a competency?
  - id: updateUploadFileReviewStatusWithGroupSupport
    intent: Review a competency document with group support
    question: Can I review a competency document upload using the group competency endpoint?
  - id: updateCompetency
    intent: Update a competency assignment
    question: How do I change the cost or expiry date of a competency assignment?
  - id: uploadFile
    intent: Upload a document to a competency assignment
    question: How do I upload a certificate to a worker's competency assignment?
  - id: patchCompetency
    intent: Patch a competency assignment
    question: Can I partially update a competency assignment with a JSON patch?
  - id: updatePendingVerifiedDocOnsite
    intent: Update a pending verified document assignment
    question: How do I edit a pending verified document assignment before it is approved?
  - id: uploadFileForPendingVerifiedDocOnsite
    intent: Upload a document to a pending verified document
    question: How do I upload a document to a pending verified document assignment?
  - id: updateCompetencyDetailed
    intent: Update a competency assignment with detailed fields
    question: Can I assign a competency with a detailed command including verification method and steps?
  phrasing_ops: 28
  slug: avetta-pegasusscope-scope-person-competency-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-competency-permission-controller API from Avetta — 4 operation(s) for pegasusscope_scope-person-competency-permission-controller.
  name: Avetta Pegasus Scope Scope Person Competency Permission Controller API
  phrasing_intents:
  - id: canUpdateCardholderCompetency
    intent: Check if I can edit a cardholder's competency
    question: Can I update a cardholder's competency assignment in a scope?
  - id: canUpdatePendingVerifiedDocOnsite
    intent: Check if I can edit a pending onsite doc
    question: Can I edit a pending verified onsite document for a person?
  - id: canAssignCompetency
    intent: Check if I can assign a competency to a person
    question: Can I assign a competency to a person in a scope?
  - id: getCompetencyAssignmentPermission
    intent: Get a competency assignment permission summary
    question: What permission does a person have to assign a competency in a scope?
  phrasing_ops: 4
  slug: avetta-pegasusscope-scope-person-competency-permission-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-controller API from Avetta — 20 operation(s) for pegasusscope_scope-person-controller.
  name: Avetta Pegasus Scope Scope Person Controller API
  phrasing_intents:
  - id: getPerson
    intent: Get a worker by Onsite id
    question: How do I look up a worker's profile by their Onsite id?
  - id: editWorker
    intent: Replace a worker's profile
    question: How do I overwrite a worker's date of birth and driver's licence?
  - id: patchWorker
    intent: Patch a worker's profile
    question: How do I change just a worker's email address without resending everything?
  - id: findScopeMatch
    intent: Search for a worker by name
    question: How do I find a worker by first and last name in Pegasus Scope?
  - id: getPersons
    intent: Look up workers by id (deprecated)
    question: Is the old GET worker list by id still supported?
  - id: getPersonsPost
    intent: Look up workers by id
    question: How do I fetch several workers by their Onsite ids in one request?
  - id: getGlobalSearchWorkerPermissions
    intent: Check global worker search permissions
    question: What can I search for when global worker search is enabled?
  - id: findPeopleByCompany
    intent: List workers at a company
    question: How do I list all workers at a company in Pegasus Scope?
  phrasing_ops: 24
  slug: avetta-pegasusscope-scope-person-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-crew-controller API from Avetta — 4 operation(s) for pegasusscope_scope-person-crew-controller.
  name: Avetta Pegasus Scope Scope Person Crew Controller API
  phrasing_intents:
  - id: updateCrewMember
    intent: Add or change a person's crew
    question: How do I make a person the leader of a crew?
  - id: removeCrewMember
    intent: Remove a person from a crew
    question: How do I take a person off a crew?
  - id: getPersonCrews
    intent: List a person's crews
    question: Which crews is a person assigned to?
  - id: searchCrewsToAssign
    intent: Search crews a person can be assigned to
    question: Which crews can I assign a person to?
  - id: getDefaultCrew
    intent: Get a person's default crew
    question: What is a person's default crew?
  phrasing_ops: 5
  slug: avetta-pegasusscope-scope-person-crew-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-external-id-controller API from Avetta — 3 operation(s) for pegasusscope_scope-person-external-id-controller.
  name: Avetta Pegasus Scope Scope Person External ID Controller API
  phrasing_intents:
  - id: getPersonByExternalId
    intent: Look up one person by external ID
    question: How do I find a single person in a scope using their external ID?
  - id: getPersonsByExternalId
    intent: Find all people with an external ID
    question: How do I find every person in a scope who shares an external ID?
  - id: getExternalIdTypes
    intent: List external ID types for a scope
    question: Which external ID types are available for a scope?
  phrasing_ops: 3
  slug: avetta-pegasusscope-scope-person-external-id-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-file-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-file-controller.
  name: Avetta Pegasus Scope Scope Person File Controller API
  phrasing_intents:
  - id: downloadFile
    intent: Download a person file from a scope
    question: How do I download a file uploaded for a person in a scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-person-file-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-message-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-message-controller.
  name: Avetta Pegasus Scope Scope Person Message Controller API
  phrasing_intents:
  - id: getPersonMessages
    intent: List a person's messages in a scope
    question: What messages have been sent to a person in a Pegasus scope?
  - id: editMessage
    intent: Edit a person's message in a scope
    question: How do I change the text of a message already sent to a person?
  - id: addMessage
    intent: Send a message to a person in a scope
    question: How do I send a new message to a person in a Pegasus scope?
  phrasing_ops: 3
  slug: avetta-pegasusscope-scope-person-message-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-onsite-log-controller API from Avetta — 5 operation(s) for pegasusscope_scope-person-onsite-log-controller.
  name: Avetta Pegasus Scope Scope Person Onsite Log Controller API
  phrasing_intents:
  - id: getOnsiteNowWithVisitor
    intent: List visitors currently onsite
    question: Which visitors are onsite right now at a scope?
  - id: getOnsiteNowWithVisitorStatusCounts
    intent: Count visitors currently onsite by status
    question: How many visitors are currently onsite at a scope, by status?
  - id: getOnsiteNowIncludingVisitorPersonTypeCounts
    intent: Count visitors currently onsite by person type
    question: How many visitors are currently onsite at a scope, broken down by person type?
  - id: getOnsiteNowWithVisitorLocationStatusCounts
    intent: Count visitors currently onsite by location
    question: How many visitors are currently onsite at each location at a scope?
  - id: getOnsiteNowByPersonType
    intent: List people currently onsite by person type
    question: Which people are currently onsite at a scope, grouped by person type?
  phrasing_ops: 5
  slug: avetta-pegasusscope-scope-person-onsite-log-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-photo-bulk-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-photo-bulk-controller.
  name: Avetta Pegasus Scope Scope Person Photo Bulk Controller API
  phrasing_intents:
  - id: bulkGetFullSizeLink
    intent: Get full-size links for person photos in a scope
    question: How do I get full-size links for the people photos in a Pegasus scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-person-photo-bulk-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-photo-controller API from Avetta — 4 operation(s) for pegasusscope_scope-person-photo-controller.
  name: Avetta Pegasus Scope Scope Person Photo Controller API
  phrasing_intents:
  - id: uploadCroppedPhoto
    intent: Upload a cropped photo for a person
    question: How do I upload a cropped photo of a person in a scope?
  - id: getThumbnail
    intent: Get a thumbnail of a person's photo
    question: Can I get a small thumbnail of a person's profile photo?
  - id: getFullSizeLink
    intent: Get a link to a person's full-size photo
    question: Where do I get a download link for a person's full-size photo?
  - id: getFullSize
    intent: Download a person's full-size photo
    question: Can I download the full-size version of a person's photo?
  phrasing_ops: 4
  slug: avetta-pegasusscope-scope-person-photo-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-role-controller API from Avetta — 3 operation(s) for pegasusscope_scope-person-role-controller.
  name: Avetta Pegasus Scope Scope Person Role Controller API
  phrasing_intents:
  - id: updateRoleAssignment
    intent: Update a person's role assignment
    question: How do I change the status of a role assignment I already made?
  - id: patchRole
    intent: Patch a role assignment
    question: Can I change just one field on a role assignment without resending the rest?
  - id: getRoles
    intent: List a person's roles in a scope
    question: Which roles does a person hold in a given scope?
  - id: assignRole
    intent: Assign a role to a person
    question: How do I give a person a new role in a scope?
  - id: getPossibleRoleAssignmentScopes
    intent: List scopes a role can be assigned to
    question: In which scopes can a role be assigned to a person?
  phrasing_ops: 5
  slug: avetta-pegasusscope-scope-person-role-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-site-controller API from Avetta — 4 operation(s) for pegasusscope_scope-person-site-controller.
  name: Avetta Pegasus Scope Scope Person Site Controller API
  phrasing_intents:
  - id: getSiteContactAvailability
    intent: Check a person's site contact availability
    question: Is a person available to be a site contact for a site?
  - id: updateSiteContactAvailability
    intent: Set a person's site contact availability
    question: Can I set a person's site contact availability for a site?
  - id: toggleSiteContactActiveStatus
    intent: Activate or deactivate a site contact
    question: Can I activate or deactivate a person as a site contact?
  - id: addSiteContact
    intent: Add a person as a site contact
    question: Can I add a person as a site contact for a site?
  - id: removeSiteContact
    intent: Remove a person as a site contact
    question: Can I remove a person as a site contact?
  - id: removeSiteAssociations
    intent: Remove a person from a site
    question: Can I remove a person from a site entirely?
  phrasing_ops: 6
  slug: avetta-pegasusscope-scope-person-site-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-person-subscription-controller API from Avetta — 1 operation(s) for pegasusscope_scope-person-subscription-controller.
  name: Avetta Pegasus Scope Scope Person Subscription Controller API
  phrasing_intents:
  - id: getSubscriptions
    intent: List a person's subscriptions
    question: Which subscriptions does a person have in a scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-person-subscription-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-role-controller API from Avetta — 8 operation(s) for pegasusscope_scope-role-controller.
  name: Avetta Pegasus Scope Scope Role Controller API
  phrasing_intents:
  - id: searchPortalRoles
    intent: Search roles in a scope
    question: Which roles exist in a given scope?
  - id: getRole
    intent: Get a role
    question: How do I look up one role by ID?
  - id: getRoleTrainingCompetencies
    intent: Get a role's training competencies
    question: What training competencies does a role require?
  - id: getRoleComposition
    intent: Get a role's composition
    question: What does a role's composition include?
  - id: getRoleCompetencies
    intent: Get a role's core competencies
    question: What core competencies does a role need?
  - id: getRoleChangesBetween
    intent: List roles changed between dates
    question: Which roles changed between two dates?
  - id: getMultipleRoleTrainingCompetencies
    intent: Get training competencies for several roles
    question: Can I fetch training competencies for many roles at once?
  - id: searchRoles
    intent: Search roles within a scope
    question: How do I find a role by name within a Pegasus scope?
  phrasing_ops: 8
  slug: avetta-pegasusscope-scope-role-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-subscription-definition-controller API from Avetta — 1 operation(s) for pegasusscope_scope-subscription-definition-controller.
  name: Avetta Pegasus Scope Scope Subscription Definition Controller API
  phrasing_intents:
  - id: getComplianceCategories
    intent: List compliance categories for a scope subscription
    question: Which compliance categories are defined for a scope subscription?
  phrasing_ops: 1
  slug: avetta-pegasusscope-scope-subscription-definition-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_scope-user-controller API from Avetta — 2 operation(s) for pegasusscope_scope-user-controller.
  name: Avetta Pegasus Scope Scope User Controller API
  phrasing_intents:
  - id: createUser
    intent: Create a user in a scope
    question: How do I create a new user in a Pegasus scope?
  - id: createUserForExistingPerson
    intent: Create a user for an existing employee
    question: How do I create a user for an employee who already exists in Pegasus?
  phrasing_ops: 2
  slug: avetta-pegasusscope-scope-user-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_user-controller API from Avetta — 1 operation(s) for pegasusscope_user-controller.
  name: Avetta Pegasus Scope User Controller API
  phrasing_intents:
  - id: getChildScopes
    intent: List child scopes of a scope
    question: What child scopes sit under a given scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope-user-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope_user-scope-controller API from Avetta — 7 operation(s) for pegasusscope_user-scope-controller.
  name: Avetta Pegasus Scope User Scope Controller API
  phrasing_intents:
  - id: getCurrentUserScopes
    intent: List the scopes my user can access
    question: Which scopes does the signed-in user have access to?
  - id: getUserPermissions
    intent: List permissions for a scope
    question: What permissions does a particular scope grant?
  - id: getCurrentUserScopes_1
    intent: List scopes within a scope
    question: What scopes sit under a given scope?
  - id: userCanViewScope
    intent: Check if I can view a scope
    question: Do I have permission to view a particular scope?
  - id: getCurrentUserTopLevelScopes
    intent: List my user's top-level scopes
    question: Which top-level scopes does my user have?
  - id: getViewableTopLevelScopesForUser
    intent: List top-level scopes I can view
    question: Which top-level scopes can I see?
  - id: getUserPermissions_1
    intent: List all permissions for my user
    question: What permissions does my user have across all scopes?
  phrasing_ops: 7
  slug: avetta-pegasusscope-user-scope-controller-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope2_scope-competency-controller-v-2 API from Avetta — 1 operation(s) for pegasusscope2_scope-competency-controller-v-2.
  name: Avetta Pegasus Scope2 Scope Competency Controller V 2 API
  phrasing_intents:
  - id: searchCompetenciesv2
    intent: Search competency records in a scope
    question: Which competency records exist in a Pegasus Scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope2-scope-competency-controller-v-2-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope2_scope-controller-v-2 API from Avetta — 1 operation(s) for pegasusscope2_scope-controller-v-2.
  name: Avetta Pegasus Scope2 Scope Controller V 2 API
  phrasing_intents:
  - id: getScopeDetailsv2
    intent: Get a scope's details
    question: What are the details of a scope in Pegasus Scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope2-scope-controller-v-2-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope2_scope-employee-controller-v-2 API from Avetta — 1 operation(s) for pegasusscope2_scope-employee-controller-v-2.
  name: Avetta Pegasus Scope2 Scope Employee Controller V 2 API
  phrasing_intents:
  - id: integrateEmployee_1v2
    intent: Integrate an employee into a scope (v1)
    question: How do I add a person to a scope using the v1 endpoint?
  - id: integrateEmployeev2
    intent: Integrate an employee into a scope (v2)
    question: Can I add a new employee to a scope with the v2 endpoint?
  phrasing_ops: 2
  slug: avetta-pegasusscope2-scope-employee-controller-v-2-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope2_scope-person-competency-controller-v-2 API from Avetta — 1 operation(s) for pegasusscope2_scope-person-competency-controller-v-2.
  name: Avetta Pegasus Scope2 Scope Person Competency Controller V 2 API
  phrasing_intents:
  - id: uploadFilev2
    intent: Upload a file for a competency assignment
    question: How do I attach a document to a cardholder's competency assignment?
  phrasing_ops: 1
  slug: avetta-pegasusscope2-scope-person-competency-controller-v-2-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope2_scope-person-controller-v-2 API from Avetta — 5 operation(s) for pegasusscope2_scope-person-controller-v-2.
  name: Avetta Pegasus Scope2 Scope Person Controller V 2 API
  phrasing_intents:
  - id: integrateWorker_1v2
    intent: Integrate a worker into a scope (v2)
    question: How do I add a new worker to a scope using the v2 endpoint?
  - id: integrateWorkerv2
    intent: Integrate a contractor into a scope
    question: How do I add a new contractor to a Pegasus scope?
  - id: editWorkerv2
    intent: Edit a worker's data by person id
    question: How do I update an existing worker's record by their Onsite id?
  - id: addWorkerv2
    intent: Add a new worker to a company
    question: How do I add a new worker to a company after confirming they don't exist?
  - id: findUpdatedPeoplev2
    intent: Find people updated in a scope
    question: Which people in a scope were updated between two dates?
  - id: getWorkerByClientKeyv2
    intent: Look up a worker by client key
    question: How do I find a worker using their client system key?
  phrasing_ops: 6
  slug: avetta-pegasusscope2-scope-person-controller-v-2-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope2_scope-person-role-controller-v-2 API from Avetta — 1 operation(s) for pegasusscope2_scope-person-role-controller-v-2.
  name: Avetta Pegasus Scope2 Scope Person Role Controller V 2 API
  phrasing_intents:
  - id: getRolesv2
    intent: Get a person's roles in a scope
    question: Which roles does a person hold in a scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope2-scope-person-role-controller-v-2-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope2_scope-person-verified-document-controller-v-2 API from Avetta — 1 operation(s) for pegasusscope2_scope-person-verified-document-controller-v-2.
  name: Avetta Pegasus Scope2 Scope Person Verified Document Controller V 2 API
  phrasing_intents:
  - id: getIncompletePendingVerifiedDocumentUploadsv2
    intent: List missing verified documents for a person
    question: Which verified documents are still missing for a person in my scope?
  phrasing_ops: 1
  slug: avetta-pegasusscope2-scope-person-verified-document-controller-v-2-api
- baseURL: https://epe-onsitetrackeasy.com.au/onsite-rest
  baseurl_source: contract
  description: The pegasusScope2_scope-role-controller-v-2 API from Avetta — 3 operation(s) for pegasusscope2_scope-role-controller-v-2.
  name: Avetta Pegasus Scope2 Scope Role Controller V 2 API
  phrasing_intents:
  - id: getRolev2
    intent: Get a role in a scope
    question: How do I look up one role's details in a Pegasus scope?
  - id: getRoleCompositionv2
    intent: Get a role's composition
    question: What roles and permissions make up a given role?
  - id: getRoleChangesBetweenv2
    intent: List roles changed between two dates
    question: Which roles were added, changed or removed between two dates?
  phrasing_ops: 3
  slug: avetta-pegasusscope2-scope-role-controller-v-2-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Registration API allows you to register a new account or user.
  name: Avetta Registration API
  phrasing_intents:
  - id: pending-requests
    intent: List pending worker registration requests
    question: Which workers have pending registration requests?
  - id: pending-requests/count
    intent: Count pending registration requests
    question: How many workers are waiting on registration approval?
  - id: pending-requests/Details
    intent: Get a pending registration request
    question: What user, sites and roles are on a pending registration request?
  - id: pendingRequestsApprove
    intent: Approve a pending registration request
    question: How do I approve a worker's pending registration request?
  - id: pendingRequestsDeny
    intent: Deny a pending registration request
    question: How do I reject a worker's pending registration request?
  - id: registrationUser
    intent: Register a new worker
    question: How do I register a new worker with an invite code?
  - id: registrationAccount
    intent: Look up the company behind an invite code
    question: Which company is an invite code associated with?
  phrasing_ops: 7
  slug: avetta-registration-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Reviews API allows admins to perform document reviews for the workers
  name: Avetta Reviews API
  phrasing_intents:
  - id: ListReviews
    intent: List pending reviews
    question: Which worker reviews are still pending?
  - id: getCountOfReviews
    intent: Count pending reviews
    question: How many reviews are still pending?
  - id: EditReview
    intent: Review a pending review
    question: How do I open a pending review to review its documents?
  - id: AddDocument
    intent: Upload a document to a review
    question: How do I upload a document to a pending review?
  - id: RemoveDocument
    intent: Remove a document from a review
    question: How do I remove a document from a review?
  - id: submittedDocumentCount
    intent: Count documents submitted to a review
    question: How many documents have been submitted to a review?
  - id: approvedDocumentCount
    intent: Count documents approved in a review
    question: How many documents in a review have been approved?
  - id: viewDocuments
    intent: Mark a document in a review as viewed
    question: How do I mark a document in a review as reviewed?
  phrasing_ops: 10
  slug: avetta-reviews-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Roles API allows you to retrieve role information.
  name: Avetta Roles API
  phrasing_intents:
  - id: getRoles
    intent: List roles
    question: What roles are available to assign to users?
  - id: getRole
    intent: Get a role
    question: What are the details of one role?
  - id: insertRole
    intent: Assign a role to a user
    question: How do I give a user a new role?
  - id: deleteRole
    intent: Remove a role from a user
    question: How do I take a role away from a user?
  - id: bulkRolesUsers
    intent: Assign or unassign roles to many users
    question: Can I assign several roles to a batch of users at once?
  phrasing_ops: 5
  slug: avetta-roles-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Sites API allows you to retrieve site information and assign users to sites.
  name: Avetta Sites API
  phrasing_intents:
  - id: getSites
    intent: List sites I can report on
    question: Which sites can I report on, including client sites connected to my nodes?
  - id: getSitesAssign
    intent: List sites I can assign users to
    question: Which sites can I assign a user to?
  - id: getSitesAssignById
    intent: Get one site I can assign users to
    question: Can I look up a single site by ID that I can assign users to?
  - id: getSitesVariances
    intent: List sites I can manage variances for
    question: Which sites can I manage variances on?
  - id: getSitesVariancesById
    intent: Get one site I can manage variances for
    question: Can I fetch a single variance management site by ID?
  - id: getSitesRegister
    intent: List sites I can self-register to
    question: Which sites can I self-register to?
  - id: getSitesRegisterById
    intent: Get one site I can self-register to
    question: Can I fetch a single self-registerable site by ID?
  - id: registerUserToSite
    intent: Self-register to a site
    question: How do I self-register to a site myself?
  phrasing_ops: 12
  slug: avetta-sites-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: The Status API allows you to retrieve status information.
  name: Avetta Status API
  phrasing_intents:
  - id: getStatusConnections
    intent: Count users by status per connection
    question: How many users are in each connection by status?
  - id: getStatusConnectionID
    intent: Count users by status for a connection
    question: How many users are in each status for a connection?
  - id: getStatusRoles
    intent: Count users by status per role
    question: How many users are in each role by status?
  - id: getStatusRoleID
    intent: Count users by status for a role across an account
    question: How many users are in each status for a role across an account?
  - id: getStatusSites
    intent: Count users by status for each site
    question: How many users are in each status at every site?
  - id: getStatusSiteID
    intent: Get user status counts for one site by ID
    question: What is the user status breakdown for one particular site ID?
  - id: getStatusUsers
    intent: Summarize users by status
    question: What is the total number of users grouped by status?
  phrasing_ops: 7
  slug: avetta-status-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: The User API allows you to retrieve user detail information.
  name: Avetta User API
  phrasing_intents:
  - id: getUser
    intent: Get a user's profile and connections
    question: Can I see one worker's profile and connections by ID?
  - id: postUser
    intent: Save a user's profile
    question: How do I update a worker's name and phone number?
  - id: getProfile
    intent: Get a user's profile form
    question: What does the profile form show for the logged-in user?
  - id: postProfile
    intent: Save a user's profile form
    question: How do I save changes to a worker's profile form?
  - id: getPhoto
    intent: Get a user's photo
    question: Can I retrieve a worker's profile photo?
  - id: postPhoto
    intent: Upload a user's photo
    question: How do I upload a new profile photo for a worker?
  - id: deletePhoto
    intent: Delete a user's photo
    question: Can I remove a worker's profile photo?
  - id: getUserListCheckInOut
    intent: List check-in and check-out for a user at a site
    question: Can I see a user's check-in and check-out history at one site?
  phrasing_ops: 27
  slug: avetta-user-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: The Users API allows you to retrieve all users information.
  name: Avetta Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: How do I list all workers in a company?
  - id: postUsers
    intent: Insert or update a user
    question: How do I add a new worker to the system?
  - id: getUsersFields
    intent: List fields for a new user
    question: What fields do I need to create a new worker?
  - id: getUsersFieldsID
    intent: List fields for editing a user
    question: What fields can I edit on an existing worker?
  - id: getUsersCredit
    intent: List users who can be credited for a requirement
    question: Which workers can I credit for a training requirement?
  - id: getUsersManage
    intent: List users I can manage
    question: Which workers can I manage in the system?
  - id: getUsersManageID
    intent: Get a user I can manage
    question: How do I look up one worker I have permission to manage?
  - id: getUsersVariance
    intent: List users who can be given a variance
    question: Which workers are eligible for a variance?
  phrasing_ops: 13
  slug: avetta-users-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: The Variances API allows you to retrieve variance information or create a variance.
  name: Avetta Variances API
  phrasing_intents:
  - id: getVariances
    intent: List training variances
    question: Which employees have training variances?
  - id: insertVariance
    intent: Create a training variance
    question: How do I record that an employee is on a training variance?
  - id: getVarianceID
    intent: Get a training variance
    question: What are the details of one training variance?
  - id: postVariancesID
    intent: Update a training variance
    question: Can I change the end date on an existing variance?
  - id: getVariancesCount
    intent: Count training variances
    question: How many training variances are there?
  - id: getVariancesFields
    intent: List variance field names
    question: What fields does a training variance have?
  - id: getVarianceFieldsID
    intent: Get field values for a variance
    question: What values are stored on a specific training variance?
  - id: postVariancesDocs
    intent: Store a temporary file for a new variance
    question: How do I upload a temporary file for a new safety variance?
  phrasing_ops: 9
  slug: avetta-variances-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: Worksite safety management operations including work requests and project management
  name: Avetta Worksite Safety API
  phrasing_intents:
  - id: getProjectTemplates
    intent: List project templates
    question: What project templates are available for a client?
  - id: getProjects
    intent: List a client's projects
    question: Which projects does a client have?
  - id: createProject
    intent: Create a project from a template
    question: How do I create a new project from a template?
  - id: putArchiveProject
    intent: Archive a closed project
    question: Can I archive a project that is still open?
  - id: putCloseProject
    intent: Close a project
    question: How do I close a project once all work requests are done?
  - id: deleteProject
    intent: Delete a project
    question: Can I delete a project?
  - id: getWorkRequests
    intent: List a project's work requests
    question: What work requests are open on a project?
  - id: getWorkRequestQuestions
    intent: List questions on a work request
    question: What questions does a work request ask?
  phrasing_ops: 24
  slug: avetta-worksite-safety-api
- baseURL: https://api.avetta.com
  baseurl_source: declared
  description: The TimeCard API allows you to retrieve a list of workers on site.
  name: Avetta Time Card API
  phrasing_intents:
  - id: listTimeCard
    intent: List workers checked in but not checked out
    question: Which workers are currently checked in but not checked out?
  - id: listTimeCardCount
    intent: Count checked-in workers not checked out
    question: How many workers are checked in but still at work right now?
  phrasing_ops: 2
  slug: avetta-time-card-api
artifact_total: 185
common:
- group: other
  href: https://artifacts.apis.io/avetta/capabilities/avetta-capability-edges.yml
  title: Avetta Business Capability Map
  type: CapabilityMap
  url: capabilities/avetta-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/avetta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/avetta/overlays/avetta-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avetta-connect-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/avetta/agentic-access/avetta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/avetta-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/avetta/rate-limits/avetta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avetta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/avetta/plans/avetta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avetta-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/avetta/rules/avetta-rules.yml
  title: ''
  type: Spectral
  url: rules/avetta-rules.yml
- group: design
  href: https://artifacts.apis.io/avetta/json-ld/avetta-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/avetta-context.jsonld
- group: design
  href: https://artifacts.apis.io/avetta/vocabulary/avetta-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/avetta-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/avetta/data-model/avetta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/avetta-data-model.yml
- group: operate
  href: https://artifacts.apis.io/avetta/changelog/avetta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/avetta-changelog.yml
- group: design
  href: https://artifacts.apis.io/avetta/conventions/avetta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/avetta-conventions.yml
- group: start
  href: https://artifacts.apis.io/avetta/sandbox/avetta-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/avetta-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.avetta.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.connect.avetta.com/
- group: design
  href: https://artifacts.apis.io/avetta/lifecycle/avetta-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avetta-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/avetta/errors/avetta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/avetta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/avetta/conformance/avetta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avetta-conformance.yml
- group: other
  href: https://artifacts.apis.io/avetta/hosts/avetta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avetta-hosts.yml
- group: other
  href: https://artifacts.apis.io/avetta/vendors/avetta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avetta-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.avetta.com/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/avetta
- group: auth
  href: https://artifacts.apis.io/avetta/scopes/avetta-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/avetta-scopes.yml
- group: auth
  href: https://artifacts.apis.io/avetta/authentication/avetta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avetta-authentication.yml
- group: auth
  href: https://artifacts.apis.io/avetta/security/avetta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/avetta-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/avetta/security/avetta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avetta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://avetta.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api.avetta.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.avetta.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.avetta.com
- group: build
  title: ''
  type: Integrations
  url: https://www.avetta.com/clients/solutions/platform/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.avetta.com/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.avetta.com
- group: start
  title: ''
  type: Login
  url: https://app.avetta.com/login
- group: operate
  title: ''
  type: Support
  url: https://help.avetta.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avetta.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avetta.com/legal/master-subscription-agreement
- group: commercial
  title: ''
  type: Pricing
  url: https://www.avetta.com/plans
- group: operate
  title: ''
  type: StatusPage
  url: https://status.avetta.com/
- group: agent
  href: https://artifacts.apis.io/avetta/well-known/avetta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avetta-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.avetta.com
- group: commercial
  href: https://artifacts.apis.io/avetta/terms/avetta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avetta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avetta/privacy/avetta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avetta-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/avetta/deprecation/avetta-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/avetta-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/avetta/eligibility/avetta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avetta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/avetta/ai-preferences/avetta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/avetta-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/avetta/data-license/avetta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avetta-data-license.yml
created: '2026-07-17'
description: Avetta operates a cloud-based supply chain risk management (SCRM) and contractor compliance platform, Avetta One, used by more than 360,000 businesses across 120+ countries to prequalify, audit, and continuously monitor contractors and suppliers. The platform spans health and safety compliance, prequalification, worker management, sustainability and ESG (GHG reporting, supplier diversity, supplier ESG due diligence), and business risk (financial, cybersecurity, and insurance verification). Avetta exposes an Open API and ERP connectors through a developer portal (docs.api.avetta.com) so client organizations can synchronize contractor and supplier data into Salesforce, Oracle, Workday, ServiceNow, and internal systems. Avetta is a portfolio company of Norwest Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Avetta Finops
  primary_unit: ''
  service_category: ''
  slug: avetta-finops
  template: true
image: https://cdn.prod.website-files.com/696fddc24f2e82c416e23640/697ba15528499b3ced513224_hero-opg.png
json_schemas:
- name: 1.0.0_controllers.v1.messages.CreateVarianceResponse
  property_count: 1
  slug: avetta-1-0-0-controllers-v1-messages-create-variance-response
- name: 1.0.0_controllers.v1.messages.GetSupplierFlagsResponse
  property_count: 2
  slug: avetta-1-0-0-controllers-v1-messages-get-supplier-flags-response
- name: 1.0.0_controllers.v2.messages.GetSupplierFormsAndAnswersResponse
  property_count: 1
  slug: avetta-1-0-0-controllers-v2-messages-get-supplier-forms-and-answers-response
- name: 1.0.0_CreateWorkRequestRequest
  property_count: 4
  slug: avetta-1-0-0-create-work-request-request
- name: 1.0.0_GetWorkRequestQuestionsResponse
  property_count: 5
  slug: avetta-1-0-0-get-work-request-questions-response
- name: 1.0.0_GetWorkflowResponse
  property_count: 7
  slug: avetta-1-0-0-get-workflow-response
- name: 1.0.0_SupplierProfile
  property_count: 19
  slug: avetta-1-0-0-supplier-profile
- name: 1.0.0_SupplierProfiles
  property_count: 2
  slug: avetta-1-0-0-supplier-profiles
- name: 1.0.0_WorkerOpenWorkRequestsSummary
  property_count: 4
  slug: avetta-1-0-0-worker-open-work-requests-summary
- name: 3.29.14_ActivityResource
  property_count: 12
  slug: avetta-3-29-14-activity-resource
- name: 3.29.14_ActivityTypeResource
  property_count: 2
  slug: avetta-3-29-14-activity-type-resource
- name: 3.29.14_AlcolizerResultResource
  property_count: 4
  slug: avetta-3-29-14-alcolizer-result-resource
- name: 3.29.14_CardDesignResource
  property_count: 11
  slug: avetta-3-29-14-card-design-resource
- name: 3.29.14_CardholderMessageResource
  property_count: 7
  slug: avetta-3-29-14-cardholder-message-resource
- name: 3.29.14_ClientCompanyRegistrationResource
  property_count: 30
  slug: avetta-3-29-14-client-company-registration-resource
- name: 3.29.14_CompanyCertAssignmentSummaryResource
  property_count: 5
  slug: avetta-3-29-14-company-cert-assignment-summary-resource
- name: 3.29.14_CompanyComplianceSubscriptionExternalResource
  property_count: 5
  slug: avetta-3-29-14-company-compliance-subscription-external-resource
- name: 3.29.14_CompanyMessageResource
  property_count: 6
  slug: avetta-3-29-14-company-message-resource
- name: 3.29.14_CompanyRelationshipResource
  property_count: 7
  slug: avetta-3-29-14-company-relationship-resource
- name: 3.29.14_CompanySMSReviewResource
  property_count: 6
  slug: avetta-3-29-14-company-smsreview-resource
- name: 3.29.14_CompanySubscriptionDetailedResource
  property_count: 9
  slug: avetta-3-29-14-company-subscription-detailed-resource
- name: 3.29.14_CompetencyAssignmentSummaryResource
  property_count: 9
  slug: avetta-3-29-14-competency-assignment-summary-resource
- name: 3.29.14_CompetencyDefinitionResource
  property_count: 23
  slug: avetta-3-29-14-competency-definition-resource
- name: 3.29.14_CompetencyResource
  property_count: 31
  slug: avetta-3-29-14-competency-resource
- name: 3.29.14_CreateCompanyAndCompanyRelationshipResource
  property_count: 2
  slug: avetta-3-29-14-create-company-and-company-relationship-resource
- name: 3.29.14_CreateCompanyRelationshipResource
  property_count: 2
  slug: avetta-3-29-14-create-company-relationship-resource
- name: 3.29.14_CrewMemberWorkerResource
  property_count: 4
  slug: avetta-3-29-14-crew-member-worker-resource
- name: 3.29.14_CrewResource
  property_count: 6
  slug: avetta-3-29-14-crew-resource
- name: 3.29.14_EmployeeResource
  property_count: 39
  slug: avetta-3-29-14-employee-resource
- name: 3.29.14_InductionCompleteResource
  property_count: 2
  slug: avetta-3-29-14-induction-complete-resource
- name: 3.29.14_IntegrateEmployeeResource
  property_count: 38
  slug: avetta-3-29-14-integrate-employee-resource
- name: 3.29.14_KeyedIntegerResource
  property_count: 2
  slug: avetta-3-29-14-keyed-integer-resource
- name: 3.29.14_LicenceRegistrationRequest
  property_count: 3
  slug: avetta-3-29-14-licence-registration-request
- name: 3.29.14_LicenceRegistrationResponse
  property_count: 1
  slug: avetta-3-29-14-licence-registration-response
- name: 3.29.14_LicenceVerificationRequest
  property_count: 3
  slug: avetta-3-29-14-licence-verification-request
- name: 3.29.14_LicenceVerificationResponse
  property_count: 4
  slug: avetta-3-29-14-licence-verification-response
- name: 3.29.14_LogpointActionResource
  property_count: 9
  slug: avetta-3-29-14-logpoint-action-resource
- name: 3.29.14_LogpointConnectivityRecord
  property_count: 3
  slug: avetta-3-29-14-logpoint-connectivity-record
- name: 3.29.14_LogpointConnectivityResult
  property_count: 3
  slug: avetta-3-29-14-logpoint-connectivity-result
- name: 3.29.14_LogpointEventResource
  property_count: 4
  slug: avetta-3-29-14-logpoint-event-resource
- name: 3.29.14_LogpointHardwareInfoResource
  property_count: 1
  slug: avetta-3-29-14-logpoint-hardware-info-resource
- name: 3.29.14_LogpointLicenseResource
  property_count: 5
  slug: avetta-3-29-14-logpoint-license-resource
- name: 3.29.14_LogpointPersonResource
  property_count: 28
  slug: avetta-3-29-14-logpoint-person-resource
- name: 3.29.14_LogpointPersonSummaryResource
  property_count: 11
  slug: avetta-3-29-14-logpoint-person-summary-resource
- name: 3.29.14_LogpointResource
  property_count: 2
  slug: avetta-3-29-14-logpoint-resource
- name: 3.29.14_LogpointSummaryResource
  property_count: 3
  slug: avetta-3-29-14-logpoint-summary-resource
- name: 3.29.14_MultiLogpointConnectivityResult
  property_count: 2
  slug: avetta-3-29-14-multi-logpoint-connectivity-result
- name: 3.29.14_OnsiteCrewMemberWorkerResource
  property_count: 6
  slug: avetta-3-29-14-onsite-crew-member-worker-resource
- name: 3.29.14_OnsiteLogResource
  property_count: 11
  slug: avetta-3-29-14-onsite-log-resource
- name: 3.29.14_PagePersonCompetencyResource
  property_count: 10
  slug: avetta-3-29-14-page-person-competency-resource
- name: 3.29.14_PersonBasicResource
  property_count: 11
  slug: avetta-3-29-14-person-basic-resource
- name: 3.29.14_PersonCompetencyResource
  property_count: 28
  slug: avetta-3-29-14-person-competency-resource
- name: 3.29.14_PortalResource
  property_count: 17
  slug: avetta-3-29-14-portal-resource
- name: 3.29.14_RegisterCompanyAndCreateRelationshipResultResource
  property_count: 3
  slug: avetta-3-29-14-register-company-and-create-relationship-result-resource
- name: 3.29.14_RelatedCompanyResource
  property_count: 2
  slug: avetta-3-29-14-related-company-resource
- name: 3.29.14_ReportProviderUserResource
  property_count: 2
  slug: avetta-3-29-14-report-provider-user-resource
- name: 3.29.14_SafetySelectionResource
  property_count: 15
  slug: avetta-3-29-14-safety-selection-resource
- name: 3.29.14_ScopeExtraDetailResource
  property_count: 26
  slug: avetta-3-29-14-scope-extra-detail-resource
- name: 3.29.14_ScopePermissionResource
  property_count: 2
  slug: avetta-3-29-14-scope-permission-resource
- name: 3.29.14_ScopeResource
  property_count: 13
  slug: avetta-3-29-14-scope-resource
- name: 3.29.14_ScopeValidationSummaryResource
  property_count: 4
  slug: avetta-3-29-14-scope-validation-summary-resource
- name: 3.29.14_SiteAssociationCompanyResource
  property_count: 2
  slug: avetta-3-29-14-site-association-company-resource
- name: 3.29.14_SiteContactResource
  property_count: 6
  slug: avetta-3-29-14-site-contact-resource
- name: 3.29.14_SiteMessageResource
  property_count: 6
  slug: avetta-3-29-14-site-message-resource
- name: 3.29.14_StreamingResponseBody
  property_count: 0
  slug: avetta-3-29-14-streaming-response-body
- name: 3.29.14_TokenResource
  property_count: 4
  slug: avetta-3-29-14-token-resource
- name: 3.29.14_UpdateCrewResource
  property_count: 5
  slug: avetta-3-29-14-update-crew-resource
- name: 3.29.14_UpdateExternalCompanySubscriptionResource
  property_count: 5
  slug: avetta-3-29-14-update-external-company-subscription-resource
- name: 3.29.14_UserCredentialResource
  property_count: 2
  slug: avetta-3-29-14-user-credential-resource
- name: 3.29.14_VisitorCreateResource
  property_count: 4
  slug: avetta-3-29-14-visitor-create-resource
- name: 3.29.14_WorkerResource
  property_count: 38
  slug: avetta-3-29-14-worker-resource
- name: 3.29.14_WorkerSummaryResource
  property_count: 25
  slug: avetta-3-29-14-worker-summary-resource
- name: requestStructurePassword
  property_count: 4
  slug: avetta-request-structure-password
- name: requestStructureRefresh
  property_count: 5
  slug: avetta-request-structure-refresh
- name: requestWMConnect
  property_count: 2
  slug: avetta-request-wmconnect
- name: sitesMessageResponse
  property_count: 2
  slug: avetta-sites-message-response
- name: statsSchema
  property_count: 10
  slug: avetta-stats-schema
jsonld:
- class_count: 120
  name: Avetta Context
  property_count: 364
  slug: avetta-context
layout: provider
modified: '2026-10-20'
name: Avetta
nav: Providers
network: true
overview: 'Avetta publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 96 APIs, including Account API, Accounts API, Admin API, and 93 more. Tagged areas include Company, Supply Chain, Risk Management, Compliance, and Contractor Management.


  The Avetta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Avetta''s developer surface includes changelog, sandbox, authentication, documentation, engineering blog, support, pricing, and 40 more developer resources.'
plans:
- name: Avetta Plans Pricing
  plan_count: 5
  slug: avetta-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Avetta Rate Limits
  slug: avetta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Avetta API Rules
  rule_count: 13
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 5
  slug: avetta-rules
scopes:
- name: Avetta Scopes
  scope_count: 1
  slug: avetta-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.17
  coverage:
    artifact_dirs: 42
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 45.9
    discoverability: 80.4
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 95
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/avetta/avetta-2026-07-25T201923.png
security:
- kind: authentication
  name: Avetta Authentication
  slug: avetta-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Avetta Domain Security
  slug: avetta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Avetta Trust Center
  slug: avetta-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
skill_count: 2
skills:
- name: avetta-register-supplier
  slug: avetta-register-supplier
  url: https://artifacts.apis.io/avetta/skills/avetta-register-supplier.md
- name: avetta-supplier-compliance-review
  slug: avetta-supplier-compliance-review
  url: https://artifacts.apis.io/avetta/skills/avetta-supplier-compliance-review.md
slug: avetta
tags:
- Company
- Supply Chain
- Risk Management
- Compliance
- Contractor Management
- Safety
- ESG
- Supplier Management
website: https://avetta.com
---
