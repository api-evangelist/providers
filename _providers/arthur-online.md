---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 136
  human_in_the_loop: 0
  name: Arthur Online Agentic Access
  operation_count: 316
  slug: arthur-online-agentic-access
  summary_line: 316 operations · 136 acting
api_count: 32
apis:
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Applicant API from Arthur Online — 5 operation(s) for applicant.
  name: Arthur Online Applicant API
  phrasing_intents:
  - id: applicantTypes
    intent: List applicant types
    question: What types of applicants can I set up for a tenancy?
  - id: citizenTypes
    intent: List citizen types
    question: What citizenship types can I record for an applicant?
  - id: applicantStatuses
    intent: List applicant statuses
    question: What statuses can an applicant have during a tenancy application?
  - id: visaTypes
    intent: List visa types
    question: What visa types can I record for an applicant?
  - id: studentStatuses
    intent: List student statuses
    question: What student statuses can I set on an applicant?
  phrasing_ops: 5
  slug: arthur-online-applicant-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Contractor Invoices API from Arthur Online — 2 operation(s) for contractor invoices.
  name: Arthur Online Contractor Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List contractor invoices
    question: Which contractor invoices have I received for a work order?
  - id: viewInvoices
    intent: View a contractor invoice
    question: What are the details of a specific contractor invoice?
  phrasing_ops: 2
  slug: arthur-online-contractor-invoices-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Credit Checks API from Arthur Online — 1 operation(s) for credit checks.
  name: Arthur Online Credit Checks API
  phrasing_intents:
  - id: listCreditChecksOnApplicant
    intent: List an applicant's credit checks
    question: What credit checks have been run on a tenant applicant?
  phrasing_ops: 1
  slug: arthur-online-credit-checks-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Entities API from Arthur Online — 2 operation(s) for entities.
  name: Arthur Online Entities API
  phrasing_intents:
  - id: listEntities
    intent: List entities
    question: Which landlords and agents are set up in Arthur?
  - id: createEntity
    intent: Create a landlord or agent entity
    question: How do I add a new landlord or agent to Arthur?
  - id: viewEntity
    intent: View an entity
    question: What details are stored for a landlord or agent?
  - id: updateEntity
    intent: Update an entity
    question: How do I change a landlord's phone number?
  - id: deleteEntity
    intent: Delete an entity
    question: How do I remove a landlord or agent from Arthur?
  phrasing_ops: 5
  slug: arthur-online-entities-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Invite API from Arthur Online — 1 operation(s) for invite.
  name: Arthur Online Invite API
  phrasing_intents:
  - id: inviteTenant
    intent: Invite a new tenant to Arthur
    question: How do I invite a new tenant to a property?
  phrasing_ops: 1
  slug: arthur-online-invite-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Messages API from Arthur Online — 2 operation(s) for messages.
  name: Arthur Online Messages API
  phrasing_intents:
  - id: listMessagesRelatedToConversation
    intent: List messages in a conversation
    question: What messages have been sent in a lettings conversation?
  - id: addMessagesRelatedToConversation
    intent: Send a message to a conversation
    question: How do I reply to a lettings agent in a conversation?
  - id: viewMessageRelatedToConversation
    intent: View one message in a conversation
    question: What does a specific message in a conversation say?
  phrasing_ops: 3
  slug: arthur-online-messages-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Offers API from Arthur Online — 1 operation(s) for offers.
  name: Arthur Online Offers API
  phrasing_intents:
  - id: submitOfferOnViewing
    intent: Submit an offer on a viewing
    question: How do I make an offer on a viewing?
  phrasing_ops: 1
  slug: arthur-online-offers-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Properties API from Arthur Online — 2 operation(s) for properties.
  name: Arthur Online Properties API
  phrasing_intents:
  - id: listProperties
    intent: List properties
    question: Which properties are let to tenants in a given area?
  - id: addProperty
    intent: Add a property
    question: How do I add a new lettable property to Arthur?
  - id: viewProperty
    intent: View a property
    question: What are the details of a specific property?
  - id: updateProperty
    intent: Update a property
    question: How do I change the address or letting agent of an existing property?
  phrasing_ops: 4
  slug: arthur-online-properties-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Property API from Arthur Online — 1 operation(s) for property.
  name: Arthur Online Property API
  phrasing_intents:
  - id: viewParentProperty
    intent: Get the property a unit belongs to
    question: Which property does a given unit sit in?
  phrasing_ops: 1
  slug: arthur-online-property-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Quotes API from Arthur Online — 2 operation(s) for quotes.
  name: Arthur Online Quotes API
  phrasing_intents:
  - id: listQuotes
    intent: List quotes
    question: Which quotes have been issued for my properties?
  - id: viewQuote
    intent: View a quote
    question: How do I see the details of one quote?
  phrasing_ops: 2
  slug: arthur-online-quotes-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Readings API from Arthur Online — 2 operation(s) for readings.
  name: Arthur Online Readings API
  phrasing_intents:
  - id: listReadings
    intent: List utility readings
    question: What readings have been taken for a gas or electric meter?
  - id: createReading
    intent: Record a utility reading
    question: How do I record a gas or electric meter reading?
  - id: viewReading
    intent: View a utility reading
    question: What value and date are on a specific meter reading?
  - id: updateReading
    intent: Update a utility reading
    question: Can I correct a meter reading I already recorded?
  - id: deleteReading
    intent: Delete a utility reading
    question: How do I remove a meter reading I recorded by mistake?
  phrasing_ops: 5
  slug: arthur-online-readings-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Register Deposit API from Arthur Online — 1 operation(s) for register deposit.
  name: Arthur Online Register Deposit API
  phrasing_intents:
  - id: registerDepositOnTenancy
    intent: Get a tenancy's registered deposit
    question: Has this tenancy already had its deposit registered?
  - id: updateDepositOnTenancy
    intent: Register or update a tenancy's deposit
    question: How do I register a deposit on a tenancy?
  phrasing_ops: 2
  slug: arthur-online-register-deposit-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Subtasks API from Arthur Online — 2 operation(s) for subtasks.
  name: Arthur Online Subtasks API
  phrasing_intents:
  - id: listSubtasks
    intent: List maintenance subtasks
    question: What maintenance tasks are set up for a property?
  - id: viewSubtask
    intent: View a maintenance subtask
    question: What is the due date and status of a maintenance subtask?
  - id: updateSubtask
    intent: Update a maintenance subtask
    question: How do I mark a maintenance task as done?
  - id: deleteSubtask
    intent: Delete a maintenance subtask
    question: Can I remove a maintenance task I added by mistake?
  phrasing_ops: 4
  slug: arthur-online-subtasks-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Task API from Arthur Online — 3 operation(s) for task.
  name: Arthur Online Task API
  phrasing_intents:
  - id: taskTypes
    intent: List task types
    question: What task types can I create tasks from?
  - id: subtaskTemplates
    intent: List subtask templates
    question: What subtask templates can I reuse for recurring tasks?
  - id: taskStatuses
    intent: List task statuses
    question: What statuses can a task have?
  phrasing_ops: 3
  slug: arthur-online-task-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Types API from Arthur Online — 31 operation(s) for types.
  name: Arthur Online Types API
  phrasing_intents:
  - id: professionTypes
    intent: List profession types
    question: What professions can I record for a person in Arthur?
  - id: accessDetailsTypes
    intent: List access details types
    question: What kinds of access details can I record for a person?
  - id: areaTypes
    intent: List area types
    question: What area types can I use for a property?
  - id: certificateTypes
    intent: List certificate types
    question: What certificate types can I record for a property?
  - id: contractTypes
    intent: List contract types
    question: What contract types can I use for a tenancy?
  - id: countries
    intent: List countries
    question: Which countries can I record for a person?
  - id: faqTypes
    intent: List FAQ types
    question: What FAQ types can I use for a property?
  - id: featureTypes
    intent: List feature types
    question: What feature types can I record for a property?
  phrasing_ops: 31
  slug: arthur-online-types-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Applicants API from Arthur Online — 4 operation(s) for applicants.
  name: Arthur Online Applicants API
  phrasing_intents:
  - id: listApplicants
    intent: List applicants
    question: Which applicants have I received for a property?
  - id: addApplicant
    intent: Add an applicant
    question: How do I add a new applicant to Arthur?
  - id: viewApplicant
    intent: View an applicant
    question: What details are on file for a specific applicant?
  - id: updateApplicant
    intent: Update an applicant
    question: How do I change an applicant's email or address?
  - id: updateApplicantStatus
    intent: Change an applicant's status
    question: How do I mark an applicant as a tenant?
  - id: listApplicantsOnViewing
    intent: List applicants on a viewing
    question: Which applicants attended a viewing?
  phrasing_ops: 6
  slug: arthur-online-applicants-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Assets API from Arthur Online — 7 operation(s) for assets.
  name: Arthur Online Assets API
  phrasing_intents:
  - id: listAssetsOnApplicant
    intent: List assets attached to an applicant
    question: Which documents has a particular applicant uploaded?
  - id: createAssetOnApplicant
    intent: Add an asset to an applicant
    question: How do I upload a document to an applicant's profile?
  - id: listAssets
    intent: List all assets
    question: What documents are stored in Arthur across all applicants?
  - id: createAsset
    intent: Add a general asset
    question: Can I upload a document that is not attached to any applicant?
  - id: viewAsset
    intent: View an asset
    question: What are the details of a specific asset?
  - id: updateAsset
    intent: Update an asset
    question: Can I change the name or MIME type of an existing asset?
  - id: deleteAsset
    intent: Delete an asset
    question: How do I remove an asset?
  - id: listAssetsOnConversation
    intent: List assets on a conversation
    question: Which documents were shared in a conversation?
  phrasing_ops: 14
  slug: arthur-online-assets-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Assigned Managers API from Arthur Online — 4 operation(s) for assigned managers.
  name: Arthur Online Assigned Managers API
  phrasing_intents:
  - id: listManagersOnApplicant
    intent: List managers assigned to an applicant
    question: Which managers are assigned to a specific applicant?
  - id: deleteManagerOnApplicant
    intent: Remove a manager from an applicant
    question: How do I take a manager off an applicant?
  - id: addManagerOnApplicant
    intent: Assign a manager to an applicant
    question: How do I assign a person as a manager on an applicant?
  - id: listManagersOnViewing
    intent: List managers assigned to a viewing
    question: Which managers are assigned to a viewing?
  - id: addManagerOnViewing
    intent: Assign a manager to a viewing
    question: How do I assign a person as a manager on a viewing?
  - id: viewManagerOnViewing
    intent: View one manager on a viewing
    question: What details are stored for a manager on a viewing?
  - id: deleteManagerOnViewing
    intent: Remove a manager from a viewing
    question: How do I take a manager off a viewing?
  phrasing_ops: 7
  slug: arthur-online-assigned-managers-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Certificates API from Arthur Online — 5 operation(s) for certificates.
  name: Arthur Online Certificates API
  phrasing_intents:
  - id: listCertificates
    intent: List all certificates
    question: Which certificates have been added across my account?
  - id: viewCertificate
    intent: View a certificate
    question: What type and expiry date does a certificate have?
  - id: updateCertificate
    intent: Update a certificate
    question: How do I change the expiry date of a certificate?
  - id: deleteCertificate
    intent: Delete a certificate
    question: How do I remove a certificate record?
  - id: listCertificatesOnProperty
    intent: List certificates on a property
    question: Which certificates are attached to a property?
  - id: addCertificateOnProperty
    intent: Add a certificate to a property
    question: How do I add a boiler service certificate to a property?
  - id: listCertificatesOnTenancy
    intent: List certificates on a tenancy
    question: Which certificates are linked to a tenancy?
  - id: addCertificateOnTenancy
    intent: Add a certificate to a tenancy
    question: How do I add a gas safety certificate to a tenancy?
  phrasing_ops: 10
  slug: arthur-online-certificates-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Conversations API from Arthur Online — 11 operation(s) for conversations.
  name: Arthur Online Conversations API
  phrasing_intents:
  - id: getRecipientsForApplicant
    intent: List conversation recipients for an applicant
    question: Who is on the conversation thread for an applicant?
  - id: listConversationsOnApplicant
    intent: List conversations on an applicant
    question: What conversations have been had with an applicant?
  - id: createConversationOnApplicant
    intent: Start a conversation on an applicant
    question: How do I start a conversation with an applicant?
  - id: listConversations
    intent: List a conversation
    question: Can I look up a single conversation by its ID?
  - id: getRecipientsForProperty
    intent: List conversation recipients on a property
    question: Who is on the conversation thread for a property?
  - id: listConversationsOnProperty
    intent: List conversations on a property
    question: What conversations have been had on a property?
  - id: createConversationOnProperty
    intent: Start a conversation on a property
    question: How do I start a conversation on a property?
  - id: getRecipientsForTenancy
    intent: List conversation recipients on a tenancy
    question: Who is on the conversation thread for a tenancy?
  phrasing_ops: 15
  slug: arthur-online-conversations-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The General Information API from Arthur Online — 2 operation(s) for general information.
  name: Arthur Online General Information API
  phrasing_intents:
  - id: listGeneralInfoForProperty
    intent: List a property's general information
    question: What general information is stored for a lettings property?
  - id: addGeneralInfoForProperty
    intent: Add general information to a property
    question: How do I add a maintenance FAQ to a lettings property?
  - id: listGeneralInfoForUnit
    intent: List a unit's general information
    question: What general information is stored for a lettings unit?
  - id: addGeneralInfoForUnit
    intent: Add general information to a unit
    question: How do I add a maintenance FAQ to a lettings unit?
  phrasing_ops: 4
  slug: arthur-online-general-information-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Notes API from Arthur Online — 12 operation(s) for notes.
  name: Arthur Online Notes API
  phrasing_intents:
  - id: listNotesOnApplicant
    intent: List notes on an applicant
    question: What notes have been added to a specific applicant?
  - id: addNoteOnApplicant
    intent: Add a note to an applicant
    question: How do I record a note against a job applicant?
  - id: viewNoteOnApplicant
    intent: View one note on an applicant
    question: What does a particular note on an applicant say?
  - id: updateNoteOnApplicant
    intent: Edit a note on an applicant
    question: How do I change a note on an applicant?
  - id: deleteNoteOnApplicant
    intent: Delete a note on an applicant
    question: How do I remove a note from an applicant?
  - id: listNotes
    intent: List all notes across the account
    question: What notes exist across my whole account?
  - id: viewNote
    intent: View one note
    question: What does a particular note say?
  - id: updateNote
    intent: Edit a note across properties
    question: How do I edit a note without knowing which property it belongs to?
  phrasing_ops: 29
  slug: arthur-online-notes-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Recurrings API from Arthur Online — 2 operation(s) for recurrings.
  name: Arthur Online Recurrings API
  phrasing_intents:
  - id: viewRecurring
    intent: Get one recurring charge
    question: How do I see the details of a single recurring charge?
  - id: listRecurrings
    intent: List recurring charges on a tenancy
    question: Which recurring charges are set up for a tenancy?
  phrasing_ops: 2
  slug: arthur-online-recurrings-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Tags API from Arthur Online — 21 operation(s) for tags.
  name: Arthur Online Tags API
  phrasing_intents:
  - id: listTagsOnApplicant
    intent: List tags on an applicant
    question: Which tags are attached to a specific applicant?
  - id: tagApplicant
    intent: Tag an applicant
    question: How do I tag an applicant with a tag name?
  - id: untagApplicant
    intent: Untag an applicant
    question: How do I remove a tag from an applicant?
  - id: untagAllApplicantTags
    intent: Remove all tags from an applicant
    question: How do I clear every tag off an applicant?
  - id: listTagsOnNote
    intent: List tags on a note
    question: Which tags are on a particular note?
  - id: tagNote
    intent: Tag a note
    question: How do I tag a note with a tag name?
  - id: untagNote
    intent: Untag a note
    question: How do I remove a tag from a note?
  - id: untagAllNoteTags
    intent: Remove all tags from a note
    question: How do I clear every tag off a note?
  phrasing_ops: 28
  slug: arthur-online-tags-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Tasks API from Arthur Online — 26 operation(s) for tasks.
  name: Arthur Online Tasks API
  phrasing_intents:
  - id: listSubtasksOnTask
    intent: List the subtasks on a maintenance task
    question: What subtasks are attached to a maintenance task?
  - id: createSubtaskOnTask
    intent: Add a subtask to a maintenance task
    question: How do I add a to-do subtask to a maintenance task?
  - id: viewSubtaskOnTask
    intent: View one subtask on a maintenance task
    question: What is the due date and completion status of a specific subtask?
  - id: updateSubtaskOnTask
    intent: Update a subtask on a maintenance task
    question: Can I mark a task subtask as completed?
  - id: deleteSubtaskOnTask
    intent: Delete a subtask from a maintenance task
    question: How do I remove a subtask from a maintenance task?
  - id: listWorkordersOnTask
    intent: List the work orders on a maintenance task
    question: Which contractors' work orders are attached to a maintenance task?
  - id: createWorkorderOnTask
    intent: Create a work order on a maintenance task
    question: How do I invite contractors to a maintenance task?
  - id: viewWorkorderOnTask
    intent: View one work order on a maintenance task
    question: What contractors and budget are on a specific work order?
  phrasing_ops: 46
  slug: arthur-online-tasks-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Tenancies API from Arthur Online — 5 operation(s) for tenancies.
  name: Arthur Online Tenancies API
  phrasing_intents:
  - id: listTenanciesOnProperty
    intent: List tenancies on a property
    question: Which tenancies are on a given property?
  - id: viewTenancy
    intent: Get a tenancy
    question: What are the details of one tenancy?
  - id: updateTenancy
    intent: Update a tenancy
    question: Can I change the rent amount on an existing tenancy?
  - id: listTenancies
    intent: List all tenancies
    question: Which tenancies are on a particular property?
  - id: addTenancy
    intent: Add a tenancy to a unit
    question: How do I add a new tenancy to a unit?
  - id: listTenanciesOnUnit
    intent: List tenancies on a unit
    question: Which tenancies are on a specific unit?
  - id: addTenancyOnUnit
    intent: Add a tenancy to a unit
    question: How do I start a new tenancy on a lettings unit?
  - id: listTenanciesOnViewing
    intent: List tenancies from a viewing
    question: Which tenancies came from a particular viewing?
  phrasing_ops: 9
  slug: arthur-online-tenancies-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Tenants API from Arthur Online — 3 operation(s) for tenants.
  name: Arthur Online Tenants API
  phrasing_intents:
  - id: listTenantsOnTenancy
    intent: List tenants on a tenancy
    question: Who are the tenants on a specific tenancy?
  - id: addTenantOnTenancy
    intent: Add a tenant to a tenancy
    question: How do I add a new tenant to a tenancy?
  - id: listTenants
    intent: List tenants across all tenancies
    question: Which tenants live in a particular property?
  - id: addTenant
    intent: Create a new tenant record
    question: How do I create a new tenant record without a tenancy yet?
  - id: viewTenant
    intent: View a tenant's details
    question: What are the full details of a specific tenant?
  - id: updateTenant
    intent: Update a tenant's details
    question: How do I change a tenant's move-out date?
  phrasing_ops: 6
  slug: arthur-online-tenants-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Transactions API from Arthur Online — 6 operation(s) for transactions.
  name: Arthur Online Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions across the entity
    question: How do I see all the transactions on my account?
  - id: viewTransaction
    intent: View a transaction
    question: What are the details of one transaction?
  - id: payoffTransaction
    intent: Pay off a transaction
    question: How do I pay off a tenant's outstanding charge?
  - id: listTransactionsOnProperty
    intent: List transactions for a property
    question: How do I see the transactions for one property?
  - id: listTransactionsOnTenancy
    intent: List transactions for a tenancy
    question: How do I see the transactions for a specific tenancy?
  - id: listTransactionsOnUnit
    intent: List transactions for a unit
    question: How do I see the transactions for one unit?
  phrasing_ops: 6
  slug: arthur-online-transactions-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Units API from Arthur Online — 3 operation(s) for units.
  name: Arthur Online Units API
  phrasing_intents:
  - id: listUnitsOnProperty
    intent: List the units on a property
    question: Which units are on a specific property?
  - id: listUnits
    intent: List lettable units
    question: What lettable units does Arthur manage?
  - id: addUnit
    intent: Add a new unit
    question: How do I add a new lettable unit to a property?
  - id: viewUnit
    intent: View a unit's details
    question: What are the details of one unit?
  - id: updateUnit
    intent: Update a unit
    question: How do I change a unit's rent or status?
  phrasing_ops: 5
  slug: arthur-online-units-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Utilities API from Arthur Online — 4 operation(s) for utilities.
  name: Arthur Online Utilities API
  phrasing_intents:
  - id: listUtilitiesOnProperty
    intent: List utilities on a property
    question: Which utilities are set up on a let property?
  - id: createUtilityOnProperty
    intent: Add a utility to a property
    question: How do I add a gas meter to a property?
  - id: listUtilitiesOnUnit
    intent: List utilities on a unit
    question: Which utilities have been assigned to a let unit?
  - id: createUtilityOnUnit
    intent: Add a utility to a unit
    question: How do I add a meter to a unit?
  - id: listUtilities
    intent: List all utilities
    question: What utilities are recorded across my properties?
  - id: viewUtility
    intent: View a utility
    question: What are the details of a utility?
  - id: updateUtility
    intent: Update a utility
    question: How do I change a meter's account number?
  - id: deleteUtility
    intent: Delete a utility
    question: How do I remove a meter record?
  phrasing_ops: 8
  slug: arthur-online-utilities-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Viewings API from Arthur Online — 5 operation(s) for viewings.
  name: Arthur Online Viewings API
  phrasing_intents:
  - id: listViewingsOnApplicant
    intent: List viewings booked by an applicant
    question: Which viewings has a particular applicant booked?
  - id: addViewingOnApplicant
    intent: Book a viewing for an applicant
    question: How do I book a viewing for an applicant?
  - id: listViewingsOnUnit
    intent: List viewings booked for a unit
    question: What viewings are scheduled for a specific unit?
  - id: addViewingOnUnit
    intent: Book a viewing for an applicant at a unit
    question: How do I book an applicant into a viewing at a unit?
  - id: listViewings
    intent: List all viewings
    question: Which viewings are scheduled across all units?
  - id: addViewing
    intent: Record an applicant's viewing of a unit
    question: How do I schedule a viewing for an applicant at a unit?
  - id: viewViewing
    intent: View a viewing
    question: What are the details of a specific viewing?
  - id: updateViewing
    intent: Update a viewing
    question: How do I change the date or time of an existing viewing?
  phrasing_ops: 10
  slug: arthur-online-viewings-api
- baseURL: https://api.arthuronline.co.uk/v2
  baseurl_source: declared
  description: The Work Orders API from Arthur Online — 29 operation(s) for work orders.
  name: Arthur Online Work Orders API
  phrasing_intents:
  - id: listTransactionsOnWorkorder
    intent: List transactions on a work order
    question: Which payments and charges are on a maintenance work order?
  - id: listCertificatesOnWorkorder
    intent: List certificates on a work order
    question: What certificates are attached to a maintenance work order?
  - id: listQuotesOnWorkorder
    intent: List quotes on a work order
    question: Which quotes have been raised against a maintenance work order?
  - id: viewQuoteOnWorkorder
    intent: View one quote on a work order
    question: What are the details of a specific quote on a work order?
  - id: listInvoicesOnWorkorder
    intent: List contractor invoices on a work order
    question: Which contractor invoices are attached to a maintenance work order?
  - id: viewInvoiceOnWorkorder
    intent: View one contractor invoice on a work order
    question: What are the details of a specific contractor invoice on a work order?
  - id: listAssetsOnWorkorder
    intent: List assets on a work order
    question: Which assets are linked to a maintenance work order?
  - id: createAssetOnWorkorder
    intent: Add an asset to a work order
    question: How do I attach a document or image as an asset to a maintenance work order?
  phrasing_ops: 41
  slug: arthur-online-work-orders-api
arazzos:
- description: 'The UK lettings funnel in Arthur Online: confirm the entity, create an applicant, book a viewing on a unit, record the offer, convert the viewing into a tenancy, add the tenant and register the deposi'
  name: Arthur Online - applicant to tenancy
  slug: arthur-online-applicant-to-tenancy
- description: Raise a maintenance task against a property, break it into subtasks, dispatch it to a contractor as a work order, open the conversation and read back quotes and invoices. Approval steps (manager appro
  name: Arthur Online - maintenance dispatch
  slug: arthur-online-maintenance-dispatch
- description: 'Bring a new building into Arthur Online: create the property, add a lettable unit, file the compliance certificate, publish the information shared with occupants and attach the document. Every operati'
  name: Arthur Online - onboard a property
  slug: arthur-online-onboard-property
artifact_total: 86
asyncapis:
- description: The Arthur Online webhook event surface. A property manager subscribes a webhook URL to one or more of the 125 published triggers on the Arthur webhook page; Arthur then POSTs a form-encoded payload t
  name: Arthur Online Webhooks
  slug: arthur-online-webhooks-asyncapi
- description: ''
  name: Arthur Online Webhooks
  slug: arthur-online-webhooks
collections:
- collection_type: postman
  name: Arthur Applicants API
  slug: postman-arthur-online-applicants
- collection_type: postman
  name: Arthur Assets API
  slug: postman-arthur-online-assets
- collection_type: postman
  name: Arthur Certificates API
  slug: postman-arthur-online-certificates
- collection_type: postman
  name: Arthur Conversations API
  slug: postman-arthur-online-conversations
- collection_type: postman
  name: Arthur Entities API
  slug: postman-arthur-online-entities
- collection_type: postman
  name: Arthur Financials API
  slug: postman-arthur-online-financials
- collection_type: postman
  name: Arthur Maintenance API
  slug: postman-arthur-online-maintenance
- collection_type: postman
  name: Arthur Notes API
  slug: postman-arthur-online-notes
- collection_type: postman
  name: Arthur Properties API
  slug: postman-arthur-online-properties
- collection_type: postman
  name: Arthur Tags API
  slug: postman-arthur-online-tags
- collection_type: postman
  name: Arthur Tenancies API
  slug: postman-arthur-online-tenancies
- collection_type: postman
  name: Arthur Tenants API
  slug: postman-arthur-online-tenants
- collection_type: postman
  name: Arthur Types API
  slug: postman-arthur-online-types
- collection_type: postman
  name: Arthur Units API
  slug: postman-arthur-online-units
- collection_type: postman
  name: Arthur Utilities API
  slug: postman-arthur-online-utilities
- collection_type: postman
  name: Arthur Viewings API
  slug: postman-arthur-online-viewings
- collection_type: open
  name: Arthur Applicants API
  slug: open-arthur-online-applicants
- collection_type: open
  name: Arthur Assets API
  slug: open-arthur-online-assets
- collection_type: open
  name: Arthur Certificates API
  slug: open-arthur-online-certificates
- collection_type: open
  name: Arthur Conversations API
  slug: open-arthur-online-conversations
- collection_type: open
  name: Arthur Entities API
  slug: open-arthur-online-entities
- collection_type: open
  name: Arthur Financials API
  slug: open-arthur-online-financials
- collection_type: open
  name: Arthur Maintenance API
  slug: open-arthur-online-maintenance
- collection_type: open
  name: Arthur Notes API
  slug: open-arthur-online-notes
- collection_type: open
  name: Arthur Properties API
  slug: open-arthur-online-properties
- collection_type: open
  name: Arthur Tags API
  slug: open-arthur-online-tags
- collection_type: open
  name: Arthur Tenancies API
  slug: open-arthur-online-tenancies
- collection_type: open
  name: Arthur Tenants API
  slug: open-arthur-online-tenants
- collection_type: open
  name: Arthur Types API
  slug: open-arthur-online-types
- collection_type: open
  name: Arthur Units API
  slug: open-arthur-online-units
- collection_type: open
  name: Arthur Utilities API
  slug: open-arthur-online-utilities
- collection_type: open
  name: Arthur Viewings API
  slug: open-arthur-online-viewings
common:
- group: commercial
  href: https://artifacts.apis.io/arthur-online/finops/arthur-online-finops.yml
  title: ''
  type: FinOps
  url: finops/arthur-online-finops.yml
- group: commercial
  href: https://artifacts.apis.io/arthur-online/plans/arthur-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arthur-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arthur-online/rules/arthur-online-rules.yml
  title: ''
  type: Spectral
  url: rules/arthur-online-rules.yml
- group: design
  href: https://artifacts.apis.io/arthur-online/json-ld/arthur-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arthur-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/arthur-online/asyncapi/arthur-online-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/arthur-online-webhooks-asyncapi.yml
- group: other
  href: https://artifacts.apis.io/arthur-online/hosts/arthur-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arthur-online-hosts.yml
- group: build
  href: https://artifacts.apis.io/arthur-online/integrations/arthur-online-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arthur-online-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arthur-online/vendors/arthur-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arthur-online-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.arthuronline.co.uk/leadership/team
- group: company
  title: ''
  type: BlogRSS
  url: https://www.arthuronline.co.uk/arthur-insight/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-properties-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-properties-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-units-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-units-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-tenancies-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-tenancies-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-tenants-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-tenants-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-applicants-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-applicants-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-viewings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-viewings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-maintenance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-maintenance-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-financials-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-financials-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-assets-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-assets-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-utilities-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-utilities-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-certificates-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-certificates-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-entities-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-entities-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-conversations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-conversations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-tags-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-tags-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-notes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-notes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/arthur-online/overlays/arthur-online-types-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arthur-online-types-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/arthur-online/overview
- group: agent
  href: https://artifacts.apis.io/arthur-online/agentic-access/arthur-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arthur-online-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arthur-online/security/arthur-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arthur-online-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/arthur-online/authentication/arthur-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arthur-online-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.arthuronline.co.uk/
- group: start
  title: ''
  type: Portal
  url: https://developer.arthuronline.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.arthuronline.co.uk/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.arthuronline.co.uk/
- group: build
  href: https://artifacts.apis.io/arthur-online/collections/arthur-online.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/arthur-online.postman_collection.json
- group: start
  title: ''
  type: Signup
  url: https://www.arthuronline.co.uk/connect/arthur-api
- group: operate
  title: ''
  type: Support
  url: https://support.arthuronline.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://www.arthuronline.co.uk/arthur-insight/blog
- group: build
  title: ''
  type: Integrations
  url: https://www.arthuronline.co.uk/connect/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arthuronline.co.uk/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arthuronline.co.uk/legal/terms-and-conditions
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.arthuronline.co.uk/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.arthuronline.co.uk/connect/arthur-api
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/22554870/2s93sZ5YeM
- group: start
  title: ''
  type: SignUp
  url: https://www.arthuronline.co.uk/connect/arthur-api
- group: start
  title: ''
  type: Login
  url: https://login.arthuronline.co.uk/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.arthuronline.co.uk/support/solutions
- group: commercial
  title: ''
  type: Pricing
  url: https://www.arthuronline.co.uk/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arthur-crm
- group: design
  href: https://artifacts.apis.io/arthur-online/conventions/arthur-online-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arthur-online-conventions.yml
- group: design
  href: https://artifacts.apis.io/arthur-online/errors/arthur-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arthur-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arthur-online/lifecycle/arthur-online-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arthur-online-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/arthur-online/conformance/arthur-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arthur-online-conformance.yml
- group: operate
  href: https://artifacts.apis.io/arthur-online/rate-limits/arthur-online-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arthur-online-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arthur-online/plans/arthur-online-plans.yml
  title: ''
  type: Plans
  url: plans/arthur-online-plans.yml
- group: design
  href: https://artifacts.apis.io/arthur-online/data-model/arthur-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arthur-online-data-model.yml
- group: design
  href: https://artifacts.apis.io/arthur-online/vocabulary/arthur-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arthur-online-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arthur-online/mcp/arthur-online-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/arthur-online-mcp.yml
- group: agent
  href: https://artifacts.apis.io/arthur-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arthur-online/arazzo/_index.yml
  title: ''
  type: Arazzo
  url: arazzo/_index.yml
- group: build
  href: https://artifacts.apis.io/arthur-online/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: design
  href: https://artifacts.apis.io/arthur-online/asyncapi/arthur-online-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/arthur-online-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/arthur-online/asyncapi/arthur-online-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/arthur-online-webhooks-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/arthur-online/terms/arthur-online-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arthur-online-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arthur-online/privacy/arthur-online-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arthur-online-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arthur-online/eligibility/arthur-online-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arthur-online-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arthur-online/ai-preferences/arthur-online-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arthur-online-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arthur-online/data-license/arthur-online-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arthur-online-data-license.yml
created: '2026-07-26'
description: 'Arthur Online is a London-headquartered UK property management software platform, founded in 2008 and acquired by Aareon in January 2021, that gives letting agents, self-managing landlords, block and social housing managers, and student accommodation operators a cloud system of record for properties, units, tenancies, tenants, applicants, viewings, maintenance work orders, certificates, utilities and rental financials, with companion mobile apps for managers, tenants, contractors and owners. It sits in the middle of the UK residential lettings value chain: it is the agency-side operational system that pushes stock out to the Rightmove and Zoopla portals and pulls accounting into Xero and QuickBooks, rather than a listings marketplace or a data cooperative. Its API posture is unusually open for the sector but is not open data: the full Arthur API v2 reference is published without a login as a public Postman collection at developer.arthuronline.co.uk covering 324 documented requests
  across 16 resource areas, yet every call is tenant-scoped OAuth 2.0 Authorization Code plus an X-EntityID header, credentials are issued only from inside a paying Arthur account after contacting Arthur support, and no data is readable anonymously. There is no RESO posture at all — the United Kingdom has no MLS, no NAR, and no RESO Data Dictionary or Web API certification regime, so listings interoperability here is portal-to-CRM feeds rather than a certified machine-readable standard.'
finops:
- has_sources: true
  method: derived
  name: Arthur Online Finops
  primary_unit: unit
  service_category: ''
  slug: arthur-online-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arthur-online.png
json_schemas:
- name: Pagination
  property_count: 5
  slug: arthur-online-pagination
jsonld:
- class_count: 2
  name: Arthur Online Context
  property_count: 8
  slug: arthur-online-context
layout: provider
modified: '2026-10-06'
name: Arthur Online
nav: Providers
network: true
overview: 'Arthur Online is listed with 32 APIs on the [APIs.io](https://apis.io/) network, including Applicant API, Contractor Invoices API, Credit Checks API, and 29 more. Tagged areas include Real Estate, United Kingdom, Property Management, PropTech, and Rentals.


  The Arthur Online catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Arthur Online''s developer surface includes authentication, developer portal, documentation, API reference, signup flow, support, engineering blog, and 61 more developer resources.'
plans:
- name: Arthur Online Plans Pricing
  plan_count: 3
  slug: arthur-online-plans-pricing
- name: Arthur Online Plans
  plan_count: 3
  slug: arthur-online-plans
- name: Arthur Online Price Estimates
  plan_count: 0
  slug: arthur-online-price-estimates
random_paper: 32
rate_limits:
- limit_count: 1
  name: Arthur Online Rate Limits
  slug: arthur-online-rate-limits
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: Arthur Online API Rules
  rule_count: 76
  severity_counts:
    error: 67
    hint: 0
    info: 3
    warn: 6
  slug: arthur-online-rules
scopes:
- name: Arthur Online Scopes
  scope_count: 0
  slug: arthur-online-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 18.4
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.75
  coverage:
    artifact_dirs: 47
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 36.4
    developer_ergonomics: 62.2
    discoverability: 80.4
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 53.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 48
      marker_coverage: 100.0
      total: 48
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arthur-online/arthur-online-2026-08-07T161741.png
security:
- kind: authentication
  name: Arthur Online Authentication
  slug: arthur-online-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Arthur Online Domain Security
  slug: arthur-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: take-an-applicant-from-enquiry-to-tenancy-in-arthur
  slug: arthur-online-applicant-to-tenancy
  url: https://artifacts.apis.io/arthur-online/skills/arthur-online-applicant-to-tenancy.md
- name: authorize-an-arthur-integration-and-keep-it-in-sync
  slug: arthur-online-authorize-and-sync
  url: https://artifacts.apis.io/arthur-online/skills/arthur-online-authorize-and-sync.md
- name: track-certificate-compliance-and-utility-readings-in-arthur
  slug: arthur-online-compliance-and-utilities
  url: https://artifacts.apis.io/arthur-online/skills/arthur-online-compliance-and-utilities.md
- name: list-a-property-and-onboard-its-units-in-arthur
  slug: arthur-online-list-and-onboard-property
  url: https://artifacts.apis.io/arthur-online/skills/arthur-online-list-and-onboard-property.md
- name: turn-a-maintenance-issue-into-a-completed-work-order-in-arthur
  slug: arthur-online-maintenance-to-workorder
  url: https://artifacts.apis.io/arthur-online/skills/arthur-online-maintenance-to-workorder.md
slug: arthur-online
tags:
- Real Estate
- United Kingdom
- Property Management
- PropTech
- Rentals
- Lettings
- Tenancy
- Maintenance
- Property Listings
- Social Housing
- Student Housing
- Block Management
website: https://www.arthuronline.co.uk/
---
