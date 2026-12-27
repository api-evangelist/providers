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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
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
    pagination_ratio: paginated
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 329
  human_in_the_loop: 1
  name: Oracle Eloqua Agentic Access
  operation_count: 760
  slug: eloqua-agentic-access
  summary_line: 760 operations · 329 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://secure.p01.eloqua.com/API/Bulk/2.0
  baseurl_source: contract
  description: Export account data in bulk
  name: Oracle Eloqua Account Exports API
  phrasing_intents:
  - id: listAccountExports
    intent: List account export definitions
    question: Which account export definitions have I set up?
  - id: createAccountExport
    intent: Create an account export definition
    question: How do I export a list of accounts to a file?
  - id: getAccountExport
    intent: Get an account export definition
    question: What fields and filter does a specific account export use?
  - id: deleteAccountExport
    intent: Delete an account export definition
    question: How do I delete an account export definition?
  phrasing_ops: 4
  slug: eloqua-account-exports-api
- baseURL: https://secure.p01.eloqua.com/API/Bulk/2.0
  baseurl_source: contract
  description: Retrieve available account fields for mapping
  name: Oracle Eloqua Account Fields API
  phrasing_intents:
  - id: listAccountFields
    intent: List account fields for import/export
    question: Which fields can I map when importing or exporting accounts?
  phrasing_ops: 1
  slug: eloqua-account-fields-api
- baseURL: https://secure.p01.eloqua.com/API/Bulk/2.0
  baseurl_source: contract
  description: Import account data in bulk
  name: Oracle Eloqua Account Imports API
  phrasing_intents:
  - id: listAccountImports
    intent: List account import definitions
    question: Which account import definitions exist in Eloqua?
  - id: createAccountImport
    intent: Create an account import definition
    question: How do I import accounts from a file into Eloqua?
  - id: getAccountImport
    intent: Get an account import definition
    question: What fields and settings does a given account import definition use?
  - id: deleteAccountImport
    intent: Delete an account import definition
    question: How do I remove an account import definition?
  - id: pushAccountImportData
    intent: Push data to an account import
    question: How do I load account data into an existing import definition?
  phrasing_ops: 5
  slug: eloqua-account-imports-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Manage account records and groups
  name: Oracle Eloqua Accounts API
  phrasing_intents:
  - id: searchAccounts
    intent: Search accounts
    question: How do I find accounts matching a search term?
  - id: getAccount
    intent: Get an account
    question: How do I look up one account by its ID?
  - id: getAccountGroupMembership
    intent: List an account's groups
    question: Which account groups does a given account belong to?
  phrasing_ops: 3
  slug: eloqua-accounts-api
- baseURL: https://secure.p01.eloqua.com/API/Bulk/2.0
  baseurl_source: contract
  description: Export activity data in bulk
  name: Oracle Eloqua Activity Exports API
  phrasing_intents:
  - id: listActivityExports
    intent: List activity export definitions
    question: Which activity exports have I defined for email opens and clicks?
  - id: createActivityExport
    intent: Export activity data to a file
    question: How do I export email opens and clicks to a file?
  - id: getActivityExport
    intent: Get an activity export definition
    question: What fields and filter does a specific activity export use?
  - id: deleteActivityExport
    intent: Delete an activity export definition
    question: Can I delete an activity export definition I no longer need?
  phrasing_ops: 4
  slug: eloqua-activity-exports-api
- baseURL: https://secure.p01.eloqua.com/API/Bulk/2.0
  baseurl_source: contract
  description: Import activity data in bulk
  name: Oracle Eloqua Activity Imports API
  phrasing_intents:
  - id: createActivityImport
    intent: Create an external activity import definition
    question: How do I import external activity data into Eloqua?
  - id: pushActivityImportData
    intent: Push data to an activity import
    question: How do I send activity data to an import definition I already created?
  phrasing_ops: 2
  slug: eloqua-activity-imports-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Create and manage marketing campaigns
  name: Oracle Eloqua Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List marketing campaigns
    question: Which campaigns are set up in my Eloqua instance?
  - id: createCampaign
    intent: Create a marketing campaign
    question: How do I create a new email campaign?
  - id: getCampaign
    intent: Get a marketing campaign
    question: What are the details of one campaign?
  - id: updateCampaign
    intent: Update a marketing campaign
    question: How do I change a campaign's status or dates?
  - id: deleteCampaign
    intent: Delete a marketing campaign
    question: How do I delete a campaign I no longer need?
  - id: activateCampaign
    intent: Activate a draft campaign
    question: How do I turn a draft campaign into an active one?
  - id: deactivateCampaign
    intent: Deactivate an active campaign
    question: How do I pause an active campaign and return it to draft?
  phrasing_ops: 7
  slug: eloqua-campaigns-api
- baseURL: https://secure.p01.eloqua.com/API/Bulk/2.0
  baseurl_source: contract
  description: Export contact data in bulk
  name: Oracle Eloqua Contact Exports API
  phrasing_intents:
  - id: listContactExports
    intent: List contact export definitions
    question: Which contact export definitions have I set up?
  - id: createContactExport
    intent: Create a contact export definition
    question: How do I export a list of contacts to a file?
  - id: getContactExport
    intent: Get a contact export definition
    question: What fields and filter does a contact export definition use?
  - id: updateContactExport
    intent: Update a contact export definition
    question: Can I change the fields in an existing contact export?
  - id: deleteContactExport
    intent: Delete a contact export definition
    question: How do I delete a contact export definition?
  - id: getContactExportData
    intent: Download the data from a completed contact export
    question: Where do I download the actual rows from a completed contact export?
  phrasing_ops: 6
  slug: eloqua-contact-exports-api
- baseURL: https://secure.p01.eloqua.com/API/Bulk/2.0
  baseurl_source: contract
  description: Retrieve available contact fields for mapping
  name: Oracle Eloqua Contact Fields API
  phrasing_intents:
  - id: listContactFields
    intent: List contact fields for import/export
    question: Which contact fields can I map when importing or exporting contacts?
  phrasing_ops: 1
  slug: eloqua-contact-fields-api
- baseURL: https://secure.p01.eloqua.com/API/Bulk/2.0
  baseurl_source: contract
  description: Import contact data in bulk
  name: Oracle Eloqua Contact Imports API
  phrasing_intents:
  - id: listContactImports
    intent: List contact import definitions
    question: Which contact import definitions have I set up for importing email lists?
  - id: createContactImport
    intent: Create a contact import definition
    question: How do I set up a new import definition for a list of contacts?
  - id: getContactImport
    intent: Get a contact import definition
    question: What fields and match key does a specific contact import definition use?
  - id: updateContactImport
    intent: Update a contact import definition
    question: Can I change the fields or match key of an existing contact import?
  - id: deleteContactImport
    intent: Delete a contact import definition
    question: How do I remove a contact import definition I no longer use?
  - id: pushContactImportData
    intent: Push data to a contact import
    question: How do I send the actual contact records to an import definition?
  - id: deleteContactImportData
    intent: Delete staged contact import data
    question: Can I clear data that was staged for a contact import but not synced yet?
  - id: createContactSyncAction
    intent: Create a contact sync action
    question: How do I set a contact's subscription status when they sync?
  phrasing_ops: 8
  slug: eloqua-contact-imports-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Create and manage contact lists
  name: Oracle Eloqua Contact Lists API
  phrasing_intents:
  - id: listContactLists
    intent: List contact lists
    question: Which contact lists exist in Eloqua?
  - id: createContactList
    intent: Create a contact list
    question: How do I create a static list of contacts?
  - id: getContactList
    intent: Look up a contact list
    question: How do I fetch one contact list by its ID?
  - id: updateContactList
    intent: Update a contact list
    question: Can I rename an existing contact list?
  - id: deleteContactList
    intent: Delete a contact list
    question: How do I delete a contact list?
  phrasing_ops: 5
  slug: eloqua-contact-lists-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Create and manage contact segments
  name: Oracle Eloqua Contact Segments API
  phrasing_intents:
  - id: listContactSegments
    intent: List contact segments
    question: Which contact segments exist in Eloqua?
  - id: createContactSegment
    intent: Create a contact segment
    question: How do I create a segment of contacts who haven't opened an email?
  - id: getContactSegment
    intent: Get a contact segment
    question: How many contacts are in a given segment?
  - id: updateContactSegment
    intent: Update a contact segment
    question: Can I change the filter on an existing segment?
  - id: deleteContactSegment
    intent: Delete a contact segment
    question: How do I delete a segment I no longer use?
  phrasing_ops: 5
  slug: eloqua-contact-segments-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Manage contact records and data
  name: Oracle Eloqua Contacts API
  phrasing_intents:
  - id: searchContacts
    intent: Search contacts
    question: How do I find contacts matching a search criteria?
  - id: getContact
    intent: Retrieve a contact
    question: How do I get a contact's profile by ID?
  - id: updateContact
    intent: Update a contact
    question: How do I change a contact's email address?
  - id: deleteContact
    intent: Delete a contact
    question: How do I permanently remove a contact?
  - id: getContactListMembership
    intent: Get a contact's list membership
    question: Which contact lists does a given contact belong to?
  phrasing_ops: 5
  slug: eloqua-contacts-api
- baseURL: https://secure.p01.eloqua.com/API/Bulk/2.0
  baseurl_source: contract
  description: Export custom object data in bulk
  name: Oracle Eloqua Custom Object Exports API
  phrasing_intents:
  - id: listCustomObjectExports
    intent: List export definitions for a custom object
    question: Which export definitions exist for a custom object?
  - id: createCustomObjectExport
    intent: Create an export definition for a custom object
    question: How do I export a custom object's records to a file?
  - id: listBulkCustomObjects
    intent: List custom objects available for bulk operations
    question: What custom objects can I export or import in bulk?
  phrasing_ops: 3
  slug: eloqua-custom-object-exports-api
- baseURL: https://secure.p01.eloqua.com/API/Bulk/2.0
  baseurl_source: contract
  description: Import custom object data in bulk
  name: Oracle Eloqua Custom Object Imports API
  phrasing_intents:
  - id: listCustomObjectImports
    intent: List custom object import definitions
    question: What import definitions exist for a custom object?
  - id: createCustomObjectImport
    intent: Create a custom object import definition
    question: How do I import data into a custom object?
  - id: pushCustomObjectImportData
    intent: Push data to a custom object import
    question: How do I send rows to be processed by a custom object import?
  phrasing_ops: 3
  slug: eloqua-custom-object-imports-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Manage custom object definitions and data
  name: Oracle Eloqua Custom Objects API
  phrasing_intents:
  - id: listCustomObjects
    intent: List custom object definitions
    question: Which custom object definitions exist in my Eloqua account?
  - id: createCustomObject
    intent: Create a custom object definition
    question: How do I define a new custom object type for tracking leads?
  - id: getCustomObject
    intent: Get a custom object definition
    question: What fields does a particular custom object definition include?
  - id: updateCustomObject
    intent: Update a custom object definition
    question: How do I rename an existing custom object definition?
  - id: deleteCustomObject
    intent: Delete a custom object definition
    question: How do I delete a custom object definition I no longer use?
  - id: listCustomObjectData
    intent: List data instances of a custom object
    question: What data instances exist for a given custom object?
  - id: createCustomObjectData
    intent: Create a data instance of a custom object
    question: How do I add a new record to a custom object?
  - id: getCustomObjectData
    intent: Get a custom object data instance
    question: What values does one specific custom object record hold?
  phrasing_ops: 10
  slug: eloqua-custom-objects-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Create and manage email assets
  name: Oracle Eloqua Emails API
  phrasing_intents:
  - id: listEmails
    intent: List email assets
    question: Which email templates are available in Eloqua?
  - id: createEmail
    intent: Create an email asset
    question: How do I create a new email template?
  - id: getEmail
    intent: Get an email asset
    question: What are the details of one email template?
  - id: updateEmail
    intent: Update an email asset
    question: How do I change the subject line of an existing email?
  - id: deleteEmail
    intent: Delete an email asset
    question: How do I delete an email template?
  - id: createEmailDeployment
    intent: Send an email to a contact list
    question: How do I send an email to a segment of contacts?
  - id: getEmailDeployment
    intent: Get an email deployment
    question: What is the status of an email deployment?
  phrasing_ops: 7
  slug: eloqua-emails-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Create and manage forms and form data
  name: Oracle Eloqua Forms API
  phrasing_intents:
  - id: listForms
    intent: List forms
    question: Which web forms are set up in Eloqua?
  - id: createForm
    intent: Create a form
    question: How do I create a new web form?
  - id: getForm
    intent: Get a form
    question: What fields and processing steps does a form have?
  - id: updateForm
    intent: Update a form
    question: How do I change the fields on an existing form?
  - id: deleteForm
    intent: Delete a form
    question: How do I delete a form?
  - id: getFormData
    intent: List submissions to a form
    question: What submissions have been sent to a form?
  - id: createFormData
    intent: Submit a form
    question: How do I submit form data through the API?
  phrasing_ops: 7
  slug: eloqua-forms-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Create and manage landing pages
  name: Oracle Eloqua Landing Pages API
  phrasing_intents:
  - id: listLandingPages
    intent: List landing pages
    question: Which landing pages do we have in Eloqua?
  - id: createLandingPage
    intent: Create a landing page
    question: How do I create a new landing page?
  - id: getLandingPage
    intent: Get a landing page
    question: What is the HTML content of one landing page?
  - id: updateLandingPage
    intent: Update a landing page
    question: How do I change the HTML content of an existing landing page?
  - id: deleteLandingPage
    intent: Delete a landing page
    question: How do I delete a landing page?
  phrasing_ops: 5
  slug: eloqua-landing-pages-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Create and manage automation programs
  name: Oracle Eloqua Programs API
  phrasing_intents:
  - id: listPrograms
    intent: List automation programs
    question: Which automation programs exist in Eloqua?
  - id: createProgram
    intent: Create an automation program
    question: How do I create a new automation program?
  - id: getProgram
    intent: Get an automation program
    question: What are the steps of a specific program?
  - id: updateProgram
    intent: Update an automation program
    question: Can I change the steps of an existing program?
  - id: deleteProgram
    intent: Delete an automation program
    question: How do I delete a program?
  - id: activateProgram
    intent: Activate an automation program
    question: How do I turn an automation program on?
  - id: deactivateProgram
    intent: Deactivate an automation program
    question: How do I pause an automation program?
  - id: pauseProgram
    intent: Pause an automation program
    question: How do I temporarily stop an active program?
  phrasing_ops: 8
  slug: eloqua-programs-api
- baseURL: https://secure.p01.eloqua.com/API/Bulk/2.0
  baseurl_source: contract
  description: Manage data synchronization operations
  name: Oracle Eloqua Syncs API
  phrasing_intents:
  - id: listSyncs
    intent: List bulk sync operations
    question: Which bulk syncs have run in Eloqua?
  - id: createSync
    intent: Run a bulk sync
    question: How do I trigger an import or export definition as a sync?
  - id: getSync
    intent: Check a sync's status
    question: Has my bulk sync finished yet?
  - id: getSyncData
    intent: Download a sync's data
    question: Where do I download the data from a completed sync?
  - id: deleteSyncData
    intent: Delete a sync's data
    question: Can I remove the data from a sync I no longer need?
  - id: getSyncLogs
    intent: Read a sync's logs
    question: Did my bulk sync fail, and where are the error logs?
  - id: getSyncRejects
    intent: List records a sync rejected
    question: Which records failed to import in my bulk sync?
  phrasing_ops: 7
  slug: eloqua-syncs-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Manage system users
  name: Oracle Eloqua Users API
  phrasing_intents:
  - id: listUsers
    intent: List system users
    question: Which Eloqua system users exist?
  - id: getUser
    intent: Get a system user
    question: How do I look up one system user by id?
  - id: updateUser
    intent: Update a system user
    question: How do I change a user's email address?
  - id: deleteUser
    intent: Delete a system user
    question: How do I remove a system user?
  - id: getCurrentUser
    intent: Get the current user
    question: Who am I logged in as?
  phrasing_ops: 5
  slug: eloqua-users-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: An Oracle Eloqua Account provides group contact information. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Accounts'>Learn more about accounts</a>.
  name: Oracle Eloqua Application/1.0/Accounts API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create an account
    question: How do I create a new account record in Eloqua?
  - id: ReadIndividualGETRest10
    intent: Retrieve an account
    question: What are the details of a specific account?
  - id: UpdateIndividualPUTRest10
    intent: Update an account
    question: How do I change an existing account's address or phone?
  - id: DeleteIndividualDELETERest10
    intent: Delete an account
    question: How do I delete an account?
  - id: SearchGETRest10
    intent: Search accounts
    question: Which accounts match a search term?
  phrasing_ops: 5
  slug: eloqua-application-1-0-accounts-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Activities are tracked for individual contacts.
  name: Oracle Eloqua Application/1.0/Activities API
  phrasing_intents:
  - id: GetActivitiesGETRest10
    intent: List a contact's email activities
    question: What emails did a contact open or click on in a date range?
  phrasing_ops: 1
  slug: eloqua-application-1-0-activities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Contact fields are the fields associated with a specific contact asset. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=ContactFields'>Learn more about contact fiel
  name: Oracle Eloqua Application/1.0/Contact fields API
  phrasing_intents:
  - id: ReadIndividualGETRest10
    intent: Get a contact field
    question: How do I look up one custom contact field by its ID?
  - id: UpdateIndividualPUTRest10
    intent: Update a contact field
    question: How do I change the description or default value of an existing contact field?
  - id: DeleteIndividualDELETERest10
    intent: Delete a contact field
    question: How do I remove a custom contact field I no longer use?
  - id: CreateIndividualPOSTRest10
    intent: Create a contact field
    question: How do I add a new custom field to the contact model?
  - id: SearchGETRest10
    intent: List contact fields
    question: Which contact fields were changed after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-1-0-contact-fields-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Customized lists of contacts.
  name: Oracle Eloqua Application/1.0/Contact list API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create a contact list
    question: How do I create a static list of contacts for a campaign?
  - id: ReadIndividualGETRest10
    intent: Get a contact list
    question: How many contacts are in a particular contact list?
  - id: UpdateIndividualPUTRest10
    intent: Update a contact list
    question: How do I rename an existing contact list?
  - id: DeleteIndividualDELETERest10
    intent: Delete a contact list
    question: How do I delete a contact list I no longer use?
  - id: SearchGETRest10
    intent: List contact lists
    question: Which contact lists were updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-1-0-contact-list-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Segments API endpoints. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Segments'>Learn more about segments</a>.
  name: Oracle Eloqua Application/1.0/Contact segments API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create a contact segment
    question: How do I build a segment of contacts that match certain criteria?
  - id: ReadIndividualGETRest10
    intent: Get a contact segment
    question: How many contacts are in a particular segment?
  - id: UpdateIndividualPUTRest10
    intent: Update a contact segment
    question: How do I change the criteria of an existing segment?
  - id: DeleteIndividualDELETERest10
    intent: Delete a contact segment
    question: How do I delete a segment I no longer use?
  - id: SearchGETRest10
    intent: List contact segments
    question: Which segments were changed after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-1-0-contact-segments-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: A contact is a data entity that contains the explicit data around an individual person in the database. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Contacts'>Le
  name: Oracle Eloqua Application/1.0/Contacts API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create a contact
    question: How do I add a new person to my Eloqua contact list?
  - id: ReadIndividualGETRest10
    intent: Get a contact
    question: What are the details of one contact in my list?
  - id: UpdateIndividualPUTRest10
    intent: Update a contact
    question: How do I change a contact's email address or phone number?
  - id: DeleteIndividualDELETERest10
    intent: Delete a contact
    question: How do I remove a contact from my list?
  - id: SearchGETRest10
    intent: Search contacts
    question: Which contacts were added or updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-1-0-contacts-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Content sections allow you to create shared content to use inside assets such as emails and landing pages. <a href='https://docs.oracle.com/en/cloud/saas/marketing/eloqua-user/index.html#CSHID=SharedC
  name: Oracle Eloqua Application/1.0/Content sections API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create a content section
    question: How do I add a reusable block of HTML to my Eloqua content?
  - id: ReadIndividualGETRest10
    intent: Get a content section
    question: What HTML and text does a content section contain?
  - id: UpdateIndividualPUTRest10
    intent: Update a content section
    question: How do I change the HTML of a content section I already created?
  - id: DeleteIndividualDELETERest10
    intent: Delete a content section
    question: How do I remove a content section I no longer use?
  - id: SearchGETRest10
    intent: List content sections
    question: Which content sections were updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-1-0-content-sections-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Custom object data are the records of custom object instances. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=CustomObjects'>Learn more about custom objects</a>.
  name: Oracle Eloqua Application/1.0/Custom object data API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create a custom object record
    question: How do I add a new record to a custom object?
  - id: SearchGETRest10
    intent: Search a custom object's data
    question: How do I find records in a custom object matching a search?
  phrasing_ops: 2
  slug: eloqua-application-1-0-custom-object-data-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: 'Custom objects are a complement to the standard Data Entities (i.e. Contacts, Companies). Essentially, custom objects are used for two main functions: linking directly to a Contact and performing acti'
  name: Oracle Eloqua Application/1.0/Custom objects API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create a custom object
    question: How do I create a custom object type to store my own data?
  - id: ReadIndividualGETRest10
    intent: Retrieve a custom object
    question: What fields does a custom object have?
  - id: UpdateIndividualPUTRest10
    intent: Update a custom object
    question: How do I change the fields of an existing custom object?
  - id: DeleteIndividualDELETERest10
    intent: Delete a custom object
    question: How do I delete a custom object?
  - id: SearchGETRest10
    intent: List custom objects
    question: Which custom object types exist in my account?
  phrasing_ops: 5
  slug: eloqua-application-1-0-custom-objects-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Email folders organize your email assets. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Emails'>Learn more about emails</a>.
  name: Oracle Eloqua Application/1.0/Email folders API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create an email folder
    question: How do I create a new folder for storing email templates?
  - id: ReadIndividualGETRest10
    intent: Get an email folder
    question: What are the details of a specific email folder?
  - id: UpdateIndividualPUTRest10
    intent: Update an email folder
    question: How do I rename an existing email folder?
  - id: DeleteIndividualDELETERest10
    intent: Delete an email folder
    question: How do I delete an email folder?
  - id: SearchGETRest10
    intent: List email folders
    question: Which email folders exist in my account?
  phrasing_ops: 5
  slug: eloqua-application-1-0-email-folders-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Email footers are used to customize the look and feel of the bottom of your email. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=EmailFooters'>Learn more about em
  name: Oracle Eloqua Application/1.0/Email footers API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create an email footer
    question: How do I add a new email footer to my Eloqua account?
  - id: ReadIndividualGETRest10
    intent: Get an email footer
    question: What HTML body and text does a particular email footer contain?
  - id: UpdateIndividualPUTRest10
    intent: Update an email footer
    question: How do I change the HTML body of an existing email footer?
  - id: DeleteIndividualDELETERest10
    intent: Delete an email footer
    question: How do I remove an email footer I no longer need?
  - id: SearchGETRest10
    intent: List email footers
    question: Which email footers exist in my account?
  phrasing_ops: 5
  slug: eloqua-application-1-0-email-footers-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Email Groups are used to control default settings for similar types of emails. For instance, you can set the default header, footer, subscription landing page, and unsubscribe landing page for a set o
  name: Oracle Eloqua Application/1.0/Email groups API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create an email group
    question: How do I create a new email group for a newsletter?
  - id: ReadIndividualGETRest10
    intent: Get an email group
    question: What subscription list and landing pages does an email group use?
  - id: UpdateIndividualPUTRest10
    intent: Update an email group
    question: How do I change the subscription list on an existing email group?
  - id: DeleteIndividualDELETERest10
    intent: Delete an email group
    question: How do I delete an email group?
  - id: SearchGETRest10
    intent: List email groups
    question: Which email groups were updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-1-0-email-groups-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Email headers are used to customize the look and feel of the top of your email. Headers can be used in your emails for branding purposes (your company's logo), to provide links to other (external) res
  name: Oracle Eloqua Application/1.0/Email headers API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create an email header
    question: How do I add a reusable email header to my templates?
  - id: ReadIndividualGETRest10
    intent: Get an email header
    question: What is the HTML body of a specific email header?
  - id: UpdateIndividualPUTRest10
    intent: Update an email header
    question: How do I change the HTML body of an existing email header?
  - id: DeleteIndividualDELETERest10
    intent: Delete an email header
    question: How do I remove an email header I no longer use?
  - id: SearchGETRest10
    intent: List email headers
    question: Which email headers have been updated recently?
  phrasing_ops: 5
  slug: eloqua-application-1-0-email-headers-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Despite vast innovations and improvements to other channels of communication with prospects, emails are still central to many marketing campaigns. You can reach a large number of existing and potentia
  name: Oracle Eloqua Application/1.0/Emails API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create an email
    question: How do I create a new email with HTML content?
  - id: UpdateIndividualPUTRest10
    intent: Update an email
    question: How do I change the subject line of an existing email?
  - id: DeleteIndividualDELETERest10
    intent: Delete an email
    question: How do I delete an email I no longer use?
  - id: ReadIndividualGETRest10
    intent: Get an email
    question: What subject and sender does a given email have?
  - id: SearchGETRest10
    intent: List emails
    question: Which emails were created or updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-1-0-emails-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Form data are the submissions for a form. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Forms'>Learn more about forms</a>.
  name: Oracle Eloqua Application/1.0/Form data API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Submit form data for a form
    question: How do I submit form data for a form through the API?
  - id: SearchGETRest10
    intent: Get processed data for a form
    question: How do I pull the processed form submissions for one form?
  - id: GetAsyncFormSubmissionGETRest10
    intent: Get one async form submission job
    question: How do I fetch the data from a single asynchronous form submission?
  - id: SearchAsyncFormSubmissionGETRest10
    intent: List async form submission jobs for a form
    question: How do I list all asynchronous form submissions for a form?
  phrasing_ops: 4
  slug: eloqua-application-1-0-form-data-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Form data are the submissions for a form. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Forms'>Learn more about Forms</a>.
  name: Oracle Eloqua Application/1.0/Forms API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create a form
    question: How do I create a new web form for capturing leads?
  - id: ReadIndividualGETRest10
    intent: Get a form
    question: What HTML and processing steps does a specific form contain?
  - id: UpdateIndividualPUTRest10
    intent: Update a form
    question: How do I change an existing form's HTML or processing steps?
  - id: DeleteIndividualDELETERest10
    intent: Delete a form
    question: How do I permanently remove a form?
  - id: SearchGETRest10
    intent: List forms
    question: Which forms were updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-1-0-forms-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Image assets to be used in places such as emails or landing pages. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Images'>Learn more about images</a>.
  name: Oracle Eloqua Application/1.0/Images API
  phrasing_intents:
  - id: ReadIndividualGETRest10
    intent: Get an image asset
    question: How do I download a stored image asset by its ID?
  - id: UpdateIndividualPUTRest10
    intent: Update an image asset
    question: How do I rename or relabel an image asset?
  - id: DeleteIndividualDELETERest10
    intent: Delete an image asset
    question: How do I remove an image asset I no longer need?
  - id: CreateUploadImagePOSTRest10
    intent: Upload an image asset
    question: How do I upload a new image to Eloqua?
  - id: SearchGETRest10
    intent: List image assets
    question: Which images were uploaded after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-1-0-images-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Landing pages are often the first significant part of a campaign that a contact will see. A contact may be directed to your landing page from a link in an email or from an ad on the web. The landing p
  name: Oracle Eloqua Application/1.0/Landing pages API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create a landing page
    question: How do I create a landing page from raw HTML?
  - id: ReadIndividualGETRest10
    intent: Get a landing page
    question: How do I view the HTML and layout of one landing page?
  - id: UpdateIndividualPUTRest10
    intent: Update a landing page
    question: How do I change the HTML content of an existing landing page?
  - id: DeleteIndividualDELETERest10
    intent: Delete a landing page
    question: What happens to a landing page I delete?
  - id: SearchGETRest10
    intent: List landing pages
    question: Which landing pages were updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-1-0-landing-pages-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: 'A microsite is a miniature website, often dedicated to a specific campaign, product, or keyword. The purpose is to give a visitor (whether channeled through your website, social media assets, emails, '
  name: Oracle Eloqua Application/1.0/Microsites API
  phrasing_intents:
  - id: CreateIndividualPOSTRest10
    intent: Create a microsite
    question: How do I create a new microsite with its own domain?
  - id: ReadIndividualGETRest10
    intent: Get a microsite
    question: How do I look up one microsite by id?
  - id: UpdateIndividualPUTRest10
    intent: Update a microsite
    question: How do I change the domains or landing page of an existing microsite?
  - id: DeleteIndividualDELETERest10
    intent: Delete a microsite
    question: How do I delete a microsite?
  - id: SearchGETRest10
    intent: List microsites
    question: Which microsites were last updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-1-0-microsites-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Option lists are usually referred to on the marketers' side as select lists or pick lists. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=PickLists'>Learn more abo
  name: Oracle Eloqua Application/1.0/Option lists API
  phrasing_intents:
  - id: ReadIndividualGETRest10
    intent: Get an option list
    question: Can I read one option list by its ID?
  - id: UpdateIndividualPUTRest10
    intent: Update an option list
    question: Can I change the elements of an existing option list?
  - id: DeleteIndividualDELETERest10
    intent: Delete an option list
    question: Can I delete an option list I no longer use?
  - id: SearchGETRest10
    intent: Search option lists
    question: Which option lists were updated after a certain date?
  - id: CreateIndividualPOSTRest10
    intent: Create an option list
    question: How do I create a new option list of choices?
  phrasing_ops: 5
  slug: eloqua-application-1-0-option-lists-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Users API endpoints. The API allows you to modify such things as a user's time preference. <a href='https://docs.oracle.com/en/cloud/saas/marketing/eloqua-user/Help/UserManagement/UserManagement.htm'>
  name: Oracle Eloqua Application/1.0/Users API
  phrasing_intents:
  - id: ReadIndividualGETRest10
    intent: Get a user's profile
    question: How do I look up one user's profile by ID?
  - id: UpdateIndividualPUTRest10
    intent: Update a user's profile
    question: How do I change a user's email address?
  - id: SearchGETRest10
    intent: Find users by criteria
    question: How do I find users whose email matches a name?
  phrasing_ops: 3
  slug: eloqua-application-1-0-users-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: An Oracle Eloqua Account Group provides the ability to group multiple companies into an Account Group. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Accounts'>Lea
  name: Oracle Eloqua Application/2.0/Account groups API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create an account group
    question: How do I create a group of accounts that match a set of criteria?
  - id: ReadIndividualGETRest20
    intent: Get an account group
    question: What criteria and status does a particular account group have?
  - id: UpdateIndividualPUTRest20
    intent: Update an account group
    question: How do I change the criteria of an existing account group?
  - id: DeleteIndividualDELETERest20
    intent: Delete an account group
    question: How do I delete an account group?
  - id: SearchGETRest20
    intent: List account groups
    question: Which account groups match a search term?
  phrasing_ops: 5
  slug: eloqua-application-2-0-account-groups-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: An Oracle Eloqua Account provides group contact information. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Accounts'>Learn more about accounts</a>.
  name: Oracle Eloqua Application/2.0/Accounts API
  phrasing_intents:
  - id: ListGroupMembershipGETRest20
    intent: List the account groups an account belongs to
    question: Which account groups is a given account a member of?
  - id: SearchAccountsSEARCHRest20
    intent: Look up accounts by id
    question: Can I fetch account information for up to 200 account ids at once?
  phrasing_ops: 2
  slug: eloqua-application-2-0-accounts-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Activities API endpoint.
  name: Oracle Eloqua Application/2.0/Activities API
  phrasing_intents:
  - id: GetActivitiesGETRest20
    intent: List a contact's activities
    question: What emails did a contact open or click?
  phrasing_ops: 1
  slug: eloqua-application-2-0-activities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The Audit Log API endpoint enables initiating a request for <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=EloquaAuditing'>Eloqua audit log</a> exports using the A
  name: Oracle Eloqua Application/2.0/Audit logs API
  phrasing_intents:
  - id: QueueReportExportPOSTRest20
    intent: Export audit log data
    question: How do I export the audit log for a date range?
  phrasing_ops: 1
  slug: eloqua-application-2-0-audit-logs-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Campaign fields are the fields associated with a specific campaign asset. <a href='https://docs.oracle.com/en/cloud/saas/marketing/eloqua-user/Help/Administration/Tasks/ConfiguringCustomCampaignFields
  name: Oracle Eloqua Application/2.0/Campaign fields API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a campaign field
    question: How do I add a custom field to a campaign?
  - id: ReadIndividualGETRest20
    intent: Get a campaign field
    question: What type and data type is a given campaign field?
  - id: UpdateIndividualPUTRest20
    intent: Update a campaign field
    question: How do I change the data type of an existing campaign field?
  - id: DeleteIndividualDELETERest20
    intent: Delete a campaign field
    question: How do I remove a campaign field?
  - id: SearchGETRest20
    intent: List campaign fields
    question: Which campaign fields were changed recently?
  phrasing_ops: 5
  slug: eloqua-application-2-0-campaign-fields-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Campaign folders organize your campaign assets.
  name: Oracle Eloqua Application/2.0/Campaign folders API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a campaign folder
    question: How do I create a folder to organize my campaigns?
  - id: ReadIndividualGETRest20
    intent: Get a campaign folder
    question: What are the details of a specific campaign folder?
  - id: UpdateIndividualPUTRest20
    intent: Rename or move a campaign folder
    question: How do I rename an existing campaign folder?
  - id: DeleteIndividualDELETERest20
    intent: Delete a campaign folder
    question: How do I delete a folder I no longer use?
  - id: SearchGETRest20
    intent: List campaign folders
    question: Which folders exist in my campaign library?
  - id: SearchContentsGETRest20
    intent: List the contents of a campaign folder
    question: What campaigns and assets are inside a given folder?
  - id: BatchMovePATCHRest20
    intent: Move content into a campaign folder
    question: How do I move several campaigns into one folder at once?
  - id: SearchRootContentsGETRest20
    intent: Search campaign folders at the root level
    question: How do I find campaign folders in the top-level folder?
  phrasing_ops: 11
  slug: eloqua-application-2-0-campaign-folders-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Marketing campaigns are at the center of the Eloqua application, campaigns are comprised of different elements (such as segments, emails, landing pages, etc.) that are used to perform a variety of fun
  name: Oracle Eloqua Application/2.0/Campaigns API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a campaign
    question: How do I create a new campaign in Eloqua?
  - id: ReadIndividualGETRest20
    intent: Get a campaign
    question: How do I look up one campaign by its ID?
  - id: UpdateIndividualPUTRest20
    intent: Update a campaign
    question: How do I change a campaign's name or status?
  - id: DeleteIndividualDELETERest20
    intent: Delete a campaign
    question: How do I delete a campaign I no longer need?
  - id: ActivateIndividualPOSTRest20
    intent: Activate a campaign
    question: How do I turn a draft campaign live?
  - id: DeactivateIndividualPOSTRest20
    intent: Deactivate a campaign
    question: How do I pause a campaign and put it back in draft?
  - id: SearchGETRest20
    intent: List campaigns
    question: Which campaigns exist in my account?
  phrasing_ops: 7
  slug: eloqua-application-2-0-campaigns-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Contact filter folders organize your contact filters.
  name: Oracle Eloqua Application/2.0/Contact filter folders API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a contact filter folder
    question: How do I create a folder to organize contact filters?
  - id: ReadIndividualGETRest20
    intent: Get a contact filter folder
    question: What folder contains a given contact filter?
  - id: UpdateIndividualPUTRest20
    intent: Rename or move a contact filter folder
    question: How do I rename a folder that holds contact filters?
  - id: DeleteIndividualDELETERest20
    intent: Delete a contact filter folder
    question: How do I delete a folder of contact filters?
  - id: SearchGETRest20
    intent: List contact filter folders
    question: Which folders contain my contact filters?
  - id: SearchContentsGETRest20
    intent: List the contents of a filter folder
    question: What filters are inside a particular filter folder?
  - id: BatchMovePATCHRest20
    intent: Move filters into a folder
    question: How do I move several contact filters into one folder?
  - id: SearchRootContentsGETRest20
    intent: List filters in the root folder
    question: What filters sit in the root folder?
  phrasing_ops: 9
  slug: eloqua-application-2-0-contact-filter-folders-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Contact list folders organize your contact lists.
  name: Oracle Eloqua Application/2.0/Contact list folders API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a contact list folder
    question: How do I create a folder to organize contact lists?
  - id: ReadIndividualGETRest20
    intent: Get a contact list folder
    question: What are the details of one contact list folder?
  - id: UpdateIndividualPUTRest20
    intent: Rename or move a contact list folder
    question: How do I rename a folder that holds contact lists?
  - id: DeleteIndividualDELETERest20
    intent: Delete a contact list folder
    question: How do I delete a folder of contact lists?
  - id: SearchGETRest20
    intent: List contact list folders
    question: Which folders contain my contact lists?
  - id: SearchContentsGETRest20
    intent: List the contents of a list folder
    question: What's inside a particular contact list folder?
  - id: BatchMovePATCHRest20
    intent: Add content to a list folder
    question: How do I move several contact lists into a folder at once?
  - id: SearchRootContentsGETRest20
    intent: List items in the root list folder
    question: What's in the top-level folder of contact lists?
  phrasing_ops: 9
  slug: eloqua-application-2-0-contact-list-folders-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Contact segment folders to organize your segments.
  name: Oracle Eloqua Application/2.0/Contact segment folders API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a contact segment folder
    question: How do I create a folder to organize my contact segments?
  - id: ReadIndividualGETRest20
    intent: Get a contact segment folder
    question: What are the details of one segment folder?
  - id: UpdateIndividualPUTRest20
    intent: Update a contact segment folder
    question: How do I rename an existing segment folder?
  - id: DeleteIndividualDELETERest20
    intent: Delete a contact segment folder
    question: How do I delete a segment folder?
  - id: SearchGETRest20
    intent: List contact segment folders
    question: Which folders contain my contact segments?
  - id: ReadRootFolderGETRest20
    intent: Get the root segment folder
    question: What is the root folder for my contact segments?
  - id: SearchRootContentsGETRest20
    intent: List contents of the root segment folder
    question: What is in the root folder of my contact segments?
  - id: SearchContentsGETRest20
    intent: List segments inside a segment folder
    question: Which contact segments are in a particular segment folder?
  phrasing_ops: 9
  slug: eloqua-application-2-0-contact-segment-folders-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Contact segments are groups of contacts generated based on filter criteria and contact lists. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Segments'>Learn more a
  name: Oracle Eloqua Application/2.0/Contact segments API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a contact segment
    question: How do I build a new segment of contacts matching certain criteria?
  - id: CreateCopyPOSTRest20
    intent: Copy a contact segment
    question: Can I duplicate an existing contact segment?
  - id: ReadIndividualGETRest20
    intent: Get a contact segment
    question: What elements make up a particular contact segment?
  - id: UpdateIndividualPUTRest20
    intent: Update a contact segment
    question: Can I change the elements of an existing segment?
  - id: DeleteIndividualDELETERest20
    intent: Delete a contact segment
    question: Can I delete a segment I no longer use?
  - id: SearchGETRest20
    intent: List contact segments
    question: Which segments were changed after a certain date?
  phrasing_ops: 6
  slug: eloqua-application-2-0-contact-segments-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: A contact is a data entity that contains the explicit data around an individual person in the database. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Contacts'>Le
  name: Oracle Eloqua Application/2.0/Contacts API
  phrasing_intents:
  - id: ReadIndividualGETRest20
    intent: Get a contact by ID
    question: How do I look up one contact's details by its ID?
  - id: UpdateIndividualPUTRest20
    intent: Update a contact's details
    question: How do I change a contact's email address or phone number?
  - id: ListGroupMembershipGETRest20
    intent: List the lists a contact belongs to
    question: Which contact lists is a given contact a member of?
  - id: SearchContactsSEARCHRest20
    intent: Look up several contacts by ID
    question: How do I fetch up to 200 contacts' records in one request?
  phrasing_ops: 4
  slug: eloqua-application-2-0-contacts-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Countries API endpoints.
  name: Oracle Eloqua Application/2.0/Countries API
  phrasing_intents:
  - id: GetCountriesGETRest20
    intent: List countries
    question: Which countries are available for addresses and phone numbers?
  phrasing_ops: 1
  slug: eloqua-application-2-0-countries-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Custom object data are the records of custom object instances. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=CustomObjects'>Learn more about custom objects</a>.
  name: Oracle Eloqua Application/2.0/Custom object data API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create custom object data
    question: How do I add a new record to a custom object?
  - id: ReadIndividualGETRest20
    intent: Get custom object data
    question: How do I look up one record of a custom object?
  - id: UpdateIndividualPUTRest20
    intent: Update custom object data
    question: How do I change the status of a custom object record?
  - id: DeleteIndividualDELETERest20
    intent: Delete custom object data
    question: How do I remove a custom object record?
  - id: SearchGETRest20
    intent: List custom object data
    question: Which records exist in a custom object?
  phrasing_ops: 5
  slug: eloqua-application-2-0-custom-object-data-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: 'Custom objects are a complement to the standard Data Entities (i.e. Contacts, Companies). Essentially, custom objects are used for two main functions: linking directly to a Contact and performing acti'
  name: Oracle Eloqua Application/2.0/Custom objects API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a custom object
    question: How do I create a custom object to store account data?
  - id: ReadIndividualGETRest20
    intent: Retrieve a custom object
    question: What fields does a custom object have?
  - id: UpdateIndividualPUTRest20
    intent: Update a custom object
    question: How do I change the fields of an existing custom object?
  - id: DeleteIndividualDELETERest20
    intent: Delete a custom object
    question: How do I delete a custom object?
  - id: SearchGETRest20
    intent: List custom objects
    question: Which custom objects were created after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-2-0-custom-objects-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Dedupe Rule endpoints
  name: Oracle Eloqua Application/2.0/Dedupe Rules API
  phrasing_intents:
  - id: SearchGETRest20
    intent: Search dedupe and match rules
    question: How do I find dedupe rules that match a search term?
  - id: GetHandlerSetsGETRest20
    intent: List handler sets of a dedupe rule
    question: What handler sets are attached to a dedupe rule?
  - id: GetHandlerSetGETRest20
    intent: Get one handler set of a dedupe rule
    question: How do I read a single handler set on a dedupe rule?
  - id: GetDedupeRuleByIdGETRest20
    intent: Get a dedupe or match rule
    question: How do I look up a dedupe rule by its ID?
  phrasing_ops: 4
  slug: eloqua-application-2-0-dedupe-rules-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: 'The email deployment API is used to send and retrieve email deployments. There are two methods for creating and sending email deployments: to a single contact, or to a low volume of contacts (up to 10'
  name: Oracle Eloqua Application/2.0/Email deployment API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Send a single email deployment
    question: How do I send an email to one contact through the API?
  - id: ReadIndividualGETRest20
    intent: Get an email deployment
    question: What status is a particular email deployment in?
  phrasing_ops: 2
  slug: eloqua-application-2-0-email-deployment-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Email folders organize your email assets.
  name: Oracle Eloqua Application/2.0/Email folders API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create an email folder
    question: How do I create a new folder to organize my email assets?
  - id: ReadIndividualGETRest20
    intent: Get an email folder
    question: What are the details of a specific email folder?
  - id: UpdateIndividualPUTRest20
    intent: Rename or move an email folder
    question: How do I rename an existing email folder?
  - id: DeleteIndividualDELETERest20
    intent: Delete an email folder
    question: How do I delete an email folder?
  - id: SearchGETRest20
    intent: List email folders
    question: What email folders exist in my account?
  - id: SearchContentsGETRest20
    intent: List the contents of an email folder
    question: What emails and assets are inside a particular email folder?
  - id: BatchMovePATCHRest20
    intent: Move content into an email folder
    question: How do I move emails into a folder at once?
  - id: SearchRootContentsGETRest20
    intent: Search the root email folder
    question: What email campaigns are in the root folder?
  phrasing_ops: 11
  slug: eloqua-application-2-0-email-folders-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Emails API Endpoints. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Emails'>Learn more about emails</a>. Creating and updating emails with the type <code>Responsi
  name: Oracle Eloqua Application/2.0/Emails API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create an email
    question: How do I create a new email in Eloqua?
  - id: UpdateIndividualPUTRest20
    intent: Update an email
    question: How do I change the subject or sender of an existing email?
  - id: DeleteIndividualDELETERest20
    intent: Delete an email
    question: How do I permanently delete an email?
  - id: ReadIndividualGETRest20
    intent: Retrieve an email
    question: How do I view the HTML and sender of one email?
  - id: SearchGETRest20
    intent: List emails
    question: Which emails were created after a certain date?
  - id: ArchiveIndividualPOSTRest20
    intent: Archive an email
    question: How do I archive an email?
  - id: UnarchiveIndividualPOSTRest20
    intent: Unarchive an email
    question: How do I restore an archived email?
  phrasing_ops: 7
  slug: eloqua-application-2-0-emails-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The event registration API is used to manage event registrants. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=EventManagement'>Learn more about Event Management</
  name: Oracle Eloqua Application/2.0/Event registrants API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Register a contact for an event
    question: How do I register a contact for a webinar or event?
  - id: ReadIndividualGETRest20
    intent: Get one event registrant
    question: What status is a specific event registrant in?
  - id: UpdateIndividualPUTRest20
    intent: Update an event registrant
    question: How do I change the status of an event registrant?
  - id: DeleteIndividualDELETERest20
    intent: Delete an event registrant
    question: How do I remove a registrant from an event?
  - id: SearchGETRest20
    intent: List event registrants
    question: Who has registered for a particular event?
  phrasing_ops: 5
  slug: eloqua-application-2-0-event-registrants-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The events API is used to manage events. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=EventManagement'>Learn more about Event Management</a>.
  name: Oracle Eloqua Application/2.0/Events API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create an event
    question: How do I create a new event registration in Eloqua?
  - id: ReadIndividualGETRest20
    intent: Get an event
    question: How do I look up one event by id?
  - id: UpdateIndividualPUTRest20
    intent: Update an event
    question: How do I rename an existing event?
  - id: DeleteIndividualDELETERest20
    intent: Delete an event
    question: How do I delete an event?
  - id: SearchGETRest20
    intent: List events
    question: Which events were updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-2-0-events-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: External activities are non-Eloqua (that is, offline) activities performed by your contacts or prospects. These assets can be imported for use in Eloqua campaign reporting. External asset types is the
  name: Oracle Eloqua Application/2.0/External activities API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create an external activity
    question: How do I record an external activity like a webinar attendance?
  - id: ReadIndividualGETRest20
    intent: Retrieve an external activity
    question: What type and date does a given external activity have?
  phrasing_ops: 2
  slug: eloqua-application-2-0-external-activities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: External activities are non-Eloqua (that is, offline) activities performed by your contacts or prospects. These assets can be imported for use in Eloqua campaign reporting. External asset types is the
  name: Oracle Eloqua Application/2.0/External asset types API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create an external asset type
    question: How do I register a new type of external asset for my marketing app?
  - id: ReadIndividualGETRest20
    intent: Get an external asset type
    question: What is the description and status of a given external asset type?
  - id: UpdateIndividualPUTRest20
    intent: Update an external asset type
    question: How do I change the description of an external asset type?
  - id: DeleteIndividualDELETERest20
    intent: Delete an external asset type
    question: How do I remove an external asset type I no longer use?
  - id: SearchGETRest20
    intent: List external asset types
    question: Which external asset types were last updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-2-0-external-asset-types-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: External assets are non-Eloqua (that is, offline) activities performed by your contacts or prospects. These assets can be imported for use in Eloqua campaign reporting. <a href='https://docs.oracle.co
  name: Oracle Eloqua Application/2.0/External assets API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create an external asset
    question: How do I register a new external asset, like a template, in Eloqua?
  - id: ReadIndividualGETRest20
    intent: Get an external asset
    question: How do I look up one external asset by id?
  - id: UpdateIndividualPUTRest20
    intent: Update an external asset
    question: How do I rename an external asset?
  - id: DeleteIndividualDELETERest20
    intent: Delete an external asset
    question: How do I delete an external asset?
  - id: SearchGETRest20
    intent: Search external assets
    question: Which external assets were last updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-2-0-external-assets-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Form data are the submissions for a form. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Forms'>Learn more about Forms</a>.
  name: Oracle Eloqua Application/2.0/Form data API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Submit form data for a form
    question: How do I submit a single form submission for a form?
  - id: SearchGETRest20
    intent: Get processed data for a form
    question: How do I read the processed submissions for one form?
  - id: DeleteIndividualDELETERest20
    intent: Delete a form submission
    question: How do I delete a single form submission?
  - id: GetAsyncFormSubmissionGETRest20
    intent: Get an asynchronous form submit job
    question: How do I check the status of one asynchronous form submission?
  - id: SearchAsyncFormSubmissionGETRest20
    intent: List asynchronous form submissions for a form
    question: How do I list all the asynchronous form submissions for a form?
  - id: SearchFormSpamSubmissionGETRest20
    intent: List spam form submissions for a form
    question: How do I find spam submissions for a form?
  - id: CreateBatchRequestPOSTRest20
    intent: Submit form data in batch for a form
    question: How do I submit many form submissions for a form at once?
  - id: GetAsyncFormSubmissionBatchByBatchIdGETRest20
    intent: Get a batch of form submissions by batch ID
    question: How do I check the status of a batch of form submissions by its batch ID?
  phrasing_ops: 9
  slug: eloqua-application-2-0-form-data-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Form folders organize your form assets.
  name: Oracle Eloqua Application/2.0/Form folders API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a form folder
    question: How do I create a folder to organize my web forms?
  - id: ReadIndividualGETRest20
    intent: Get a form folder
    question: How do I look up one form folder by its ID?
  - id: UpdateIndividualPUTRest20
    intent: Rename or move a form folder
    question: How do I rename a folder that holds my forms?
  - id: DeleteIndividualDELETERest20
    intent: Delete a form folder
    question: How do I delete a folder that contains forms?
  - id: SearchGETRest20
    intent: List form folders
    question: Which folders contain my web forms?
  - id: SearchContentsGETRest20
    intent: List the contents of a form folder
    question: What forms and folders are inside a given folder?
  - id: BatchMovePATCHRest20
    intent: Add content to a form folder
    question: How do I move several forms into a folder at once?
  - id: SearchRootContentsGETRest20
    intent: List content in the root form folder
    question: What forms are in the top-level form folder?
  phrasing_ops: 11
  slug: eloqua-application-2-0-form-folders-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Forms API endpoints. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=Forms'>Learn more about Forms</a>.
  name: Oracle Eloqua Application/2.0/Forms API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a form
    question: How do I create a new form in Eloqua?
  - id: ReadIndividualGETRest20
    intent: Get a form
    question: What elements and processing steps does a form have?
  - id: UpdateIndividualPUTRest20
    intent: Replace a form's full definition
    question: Do I need to resend all form fields when replacing a form?
  - id: PatchContentPATCHRest20
    intent: Partially update a form
    question: Can I change just a form's description without resending everything?
  - id: DeleteIndividualDELETERest20
    intent: Delete a form
    question: How do I permanently delete a form?
  - id: ArchiveIndividualPOSTRest20
    intent: Archive a form
    question: How do I archive a form?
  - id: UnarchiveIndividualPOSTRest20
    intent: Unarchive a form
    question: How do I restore an archived form?
  - id: SearchGETRest20
    intent: List forms
    question: Which forms were updated after a certain date?
  phrasing_ops: 8
  slug: eloqua-application-2-0-forms-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Hyperlink folders organize your hyperlinks.
  name: Oracle Eloqua Application/2.0/Hyperlink folders API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a hyperlink folder
    question: How do I create a folder to organize my hyperlinks?
  - id: ReadIndividualGETRest20
    intent: Get a hyperlink folder
    question: What are the details of one hyperlink folder?
  - id: UpdateIndividualPUTRest20
    intent: Update a hyperlink folder
    question: How do I rename an existing hyperlink folder?
  - id: DeleteIndividualDELETERest20
    intent: Delete a hyperlink folder
    question: How do I delete a hyperlink folder?
  - id: SearchGETRest20
    intent: List hyperlink folders
    question: Which hyperlink folders exist in my library?
  - id: SearchContentsGETRest20
    intent: List contents of a hyperlink folder
    question: What hyperlinks are inside a particular folder?
  - id: BatchMovePATCHRest20
    intent: Move hyperlinks into a folder
    question: How do I move a batch of hyperlinks into a folder?
  - id: SearchRootContentsGETRest20
    intent: List hyperlinks in the root folder
    question: What hyperlinks sit in the root folder?
  phrasing_ops: 11
  slug: eloqua-application-2-0-hyperlink-folders-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Image folders organize your image assets.
  name: Oracle Eloqua Application/2.0/Image folders API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create an image folder
    question: How do I create a folder to organize my image assets?
  - id: ReadIndividualGETRest20
    intent: Get an image folder
    question: What are the details of a specific image folder?
  - id: UpdateIndividualPUTRest20
    intent: Update an image folder
    question: How do I rename an existing image folder?
  - id: DeleteIndividualDELETERest20
    intent: Delete an image folder
    question: How do I delete an image folder I no longer need?
  - id: SearchGETRest20
    intent: List image folders
    question: Which image folders exist in my library?
  - id: SearchContentsGETRest20
    intent: List the contents of an image folder
    question: What images and files are inside a particular folder?
  - id: BatchMovePATCHRest20
    intent: Move content into an image folder
    question: How do I move images into a folder at once?
  - id: SearchRootContentsGETRest20
    intent: List files and folders in the root image folder
    question: What files and subfolders are sitting at the very top of my image library?
  phrasing_ops: 11
  slug: eloqua-application-2-0-image-folders-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Landing Pages API endpoints. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=LandingPages'>Learn more about landing pages</a>.
  name: Oracle Eloqua Application/2.0/Landing pages API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a landing page
    question: How do I create a landing page from raw HTML?
  - id: ReadIndividualGETRest20
    intent: Get a landing page
    question: What HTML and forms does a landing page contain?
  - id: UpdateIndividualPUTRest20
    intent: Update a landing page
    question: How do I change the HTML of an existing landing page?
  - id: DeleteIndividualDELETERest20
    intent: Delete a landing page
    question: How do I delete a landing page?
  - id: SearchGETRest20
    intent: List landing pages
    question: Which landing pages were updated after a certain date?
  phrasing_ops: 5
  slug: eloqua-application-2-0-landing-pages-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Lookup table endpoints
  name: Oracle Eloqua Application/2.0/Lookup tables API
  phrasing_intents:
  - id: ReadIndividualGETRest20
    intent: Get a lookup table
    question: How do I look up a single lookup table by its ID?
  - id: SearchGETRest20
    intent: Find lookup tables by name
    question: How do I find a lookup table by its name?
  - id: SearchEntriesGETRest20
    intent: Search entries in a lookup table
    question: How do I find the entry in a lookup table that maps a given key?
  - id: DeleteElementIndividualDELETERest20
    intent: Delete a lookup table entry
    question: How do I remove an entry from a lookup table?
  - id: UpdateElementIndividualPUTRest20
    intent: Update a lookup table entry
    question: How do I change the value of an existing lookup table entry?
  - id: AddEntryPOSTRest20
    intent: Add an entry to a lookup table
    question: How do I add a new key-value pair to a lookup table?
  phrasing_ops: 6
  slug: eloqua-application-2-0-lookup-tables-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Programs API endpoints. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=ProgramCanvas'>Learn more about Programs</a>.
  name: Oracle Eloqua Application/2.0/Programs API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a program
    question: How do I create a new program to track a campaign?
  - id: ReadIndividualGETRest20
    intent: Get a program
    question: What status and scheduled date does a program have?
  - id: UpdateIndividualPUTRest20
    intent: Update a program
    question: How do I change a program's status or scheduled date?
  - id: DeleteIndividualDELETERest20
    intent: Delete a program
    question: How do I delete a program I no longer need?
  - id: ActivateIndividualPOSTRest20
    intent: Activate a program
    question: How do I activate a program so it starts running?
  - id: DeactivateIndividualPOSTRest20
    intent: Deactivate a program
    question: How do I pause a program and return it to draft?
  - id: PauseIndividualPOSTRest20
    intent: Pause a program
    question: How do I pause a program without deleting it?
  - id: SearchGETRest20
    intent: List programs
    question: Which programs exist in my account?
  phrasing_ops: 8
  slug: eloqua-application-2-0-programs-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Security group API endpoints.
  name: Oracle Eloqua Application/2.0/Security groups API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a security group
    question: How do I create a new security group for a team?
  - id: ReadIndividualGETRest20
    intent: Get a security group
    question: What is the description of a given security group?
  - id: UpdateIndividualPUTRest20
    intent: Update a security group
    question: How do I rename an existing security group?
  - id: DeleteIndividualDELETERest20
    intent: Delete a security group
    question: How do I delete a security group?
  - id: SearchGETRest20
    intent: List security groups
    question: Which security groups exist in the system?
  - id: GetUsersGETRest20
    intent: List users in a security group
    question: Who are the members of a security group?
  - id: PatchUsersPATCHRest20
    intent: Add or remove users from a security group
    question: How do I add a user to a security group?
  phrasing_ops: 7
  slug: eloqua-application-2-0-security-groups-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Signature rule mappings API endpoints.
  name: Oracle Eloqua Application/2.0/Signature Rule Mappings API
  phrasing_intents:
  - id: SearchGETRest20
    intent: List signature rule mappings
    question: Which email signature rule mappings exist for a given rule?
  - id: CreateIndividualPOSTRest20
    intent: Add signature rule mappings
    question: How do I add new signature rule mappings to a rule?
  - id: UpdateIndividualPUTRest20
    intent: Replace all signature rule mappings
    question: How do I overwrite every signature rule mapping for a rule?
  - id: DeleteIndividualDELETERest20
    intent: Remove signature rule mappings
    question: How do I delete signature rule mappings from a rule?
  phrasing_ops: 4
  slug: eloqua-application-2-0-signature-rule-mappings-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Signature rules API endpoints.
  name: Oracle Eloqua Application/2.0/Signature Rules API
  phrasing_intents:
  - id: ReadIndividualGETRest20
    intent: Get an email signature rule
    question: What sender and contact field does a given email signature rule use?
  - id: UpdateIndividualPUTRest20
    intent: Update an email signature rule
    question: How do I change which sender a signature rule defaults to?
  - id: DeleteIndividualDELETERest20
    intent: Delete an email signature rule
    question: How do I remove an email signature rule?
  - id: SearchGETRest20
    intent: List email signature rules
    question: Which email signature rules exist in the account?
  - id: CreateIndividualPOSTRest20
    intent: Create an email signature rule
    question: How do I create a signature rule that uses a custom object field?
  phrasing_ops: 5
  slug: eloqua-application-2-0-signature-rules-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: SMS API endpoints.
  name: Oracle Eloqua Application/2.0/SMS API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create an SMS message
    question: How do I create a new SMS message for a campaign?
  - id: SearchGETRest20
    intent: Search SMS messages
    question: How do I find SMS messages sent to a particular phone number?
  - id: UpdateIndividualPUTRest20
    intent: Update an SMS message
    question: How do I change the content of an existing SMS?
  - id: ReadIndividualGETRest20
    intent: Get an SMS message
    question: What content and sender code does a specific SMS have?
  - id: DeleteIndividualDELETERest20
    intent: Delete an SMS message
    question: How do I permanently remove an SMS?
  phrasing_ops: 5
  slug: eloqua-application-2-0-sms-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: SMS sender codes API endpoints.
  name: Oracle Eloqua Application/2.0/SMS codes API
  phrasing_intents:
  - id: SearchGETRest20
    intent: List SMS sender codes
    question: Which sender IDs can I use for SMS messages?
  phrasing_ops: 1
  slug: eloqua-application-2-0-sms-codes-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: SMS folders organize your SMS assets.
  name: Oracle Eloqua Application/2.0/SMS folders API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create an SMS folder
    question: How do I create a folder to organize my SMS templates?
  - id: ReadIndividualGETRest20
    intent: Get an SMS folder
    question: What are the details of a specific SMS folder?
  - id: UpdateIndividualPUTRest20
    intent: Rename or move an SMS folder
    question: How do I rename an existing SMS folder?
  - id: DeleteIndividualDELETERest20
    intent: Delete an SMS folder
    question: How do I delete an SMS folder?
  - id: BatchMovePATCHRest20
    intent: Add SMS templates to a folder
    question: How do I add several SMS templates to a folder at once?
  - id: SearchContentsGETRest20
    intent: List contents of an SMS folder
    question: What SMS templates are in a particular folder?
  - id: ReadRootFolderGETRest20
    intent: Get the root SMS folder
    question: What is the root folder for SMS templates?
  - id: SearchRootContentsGETRest20
    intent: List SMS templates in the root folder
    question: Which SMS templates sit in the root folder?
  phrasing_ops: 11
  slug: eloqua-application-2-0-sms-folders-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: SMS invalid keyword response message API endpoints.
  name: Oracle Eloqua Application/2.0/SMS invalid keyword messages API
  phrasing_intents:
  - id: SearchGETRest20
    intent: List SMS invalid response messages
    question: Which SMS messages triggered invalid responses from recipients?
  - id: ReadIndividualGETRest20
    intent: Get an SMS invalid response message
    question: What does one invalid response message say?
  - id: UpdateIndividualPUTRest20
    intent: Update an SMS invalid response message
    question: Can I change the text of an existing SMS invalid response message?
  - id: DeleteIndividualDELETERest20
    intent: Delete an SMS invalid response message
    question: Can I remove an SMS invalid response message?
  - id: CreateIndividualPOSTRest20
    intent: Create an SMS invalid response message
    question: How do I add a new SMS invalid response message?
  phrasing_ops: 5
  slug: eloqua-application-2-0-sms-invalid-keyword-messages-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: SMS keywords API endpoints.
  name: Oracle Eloqua Application/2.0/SMS keywords API
  phrasing_intents:
  - id: SearchGETRest20
    intent: Search SMS keywords
    question: Which SMS keywords are set up for text messaging?
  - id: ReadIndividualGETRest20
    intent: Get an SMS keyword
    question: What type and sender code does a particular keyword have?
  - id: DeleteIndividualDELETERest20
    intent: Delete an SMS keyword
    question: How do I remove a keyword that is no longer used?
  - id: CreateIndividualPOSTRest20
    intent: Create an SMS keyword
    question: How do I add a keyword for a sender code?
  phrasing_ops: 4
  slug: eloqua-application-2-0-sms-keywords-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The SMS subscription API is used to manage phone number consent.
  name: Oracle Eloqua Application/2.0/SMS subscription API
  phrasing_intents:
  - id: UpdateSubscriptionPUTRest20
    intent: Update a phone number's SMS consent
    question: How do I turn off SMS consent for a phone number?
  - id: SearchSEARCHRest20
    intent: Check SMS consent for several phone numbers
    question: Which of these phone numbers have SMS consent?
  phrasing_ops: 2
  slug: eloqua-application-2-0-sms-subscription-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: Users API endpoints.
  name: Oracle Eloqua Application/2.0/Users API
  phrasing_intents:
  - id: CreateIndividualPOSTRest20
    intent: Create a user
    question: How do I add a new user to Eloqua?
  - id: ReadIndividualGETRest20
    intent: Get a user
    question: What are the details of a specific user?
  - id: UpdateIndividualPUTRest20
    intent: Update a user
    question: How do I change a user's email address?
  - id: DeleteIndividualDELETERest20
    intent: Delete a user
    question: How do I remove a user from Eloqua?
  - id: GetCurrentUserGETRest20
    intent: Get the current user
    question: Who am I logged in as in Eloqua?
  - id: UpdatePasswordPUTRest20
    intent: Change a user's password
    question: How do I reset a user's password?
  - id: UpdateEnabledPUTRest20
    intent: Enable or disable a user
    question: How do I disable a user's account?
  - id: SearchGETRest20
    intent: List users
    question: Which users exist in the system?
  phrasing_ops: 8
  slug: eloqua-application-2-0-users-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: A visitor profile field are the fields associated to a website visitor. <a href='https://docs.oracle.com/cloud/latest/marketingcs_gs/OMCAA/index.html#CSHID=VisitorProfileFields'>Learn more about Visit
  name: Oracle Eloqua Application/2.0/Visitor profile fields API
  phrasing_intents:
  - id: GetVisitorProfileFieldsGETRest20
    intent: List visitor profile fields
    question: What fields are available for visitor profiles?
  phrasing_ops: 1
  slug: eloqua-application-2-0-visitor-profile-fields-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: A visitor is a data entity that represents a unique cookie. The tracked activity data from that cookie is associated with the Visitor. There can be multiple visitors linked to a single contact.
  name: Oracle Eloqua Application/2.0/Visitors API
  phrasing_intents:
  - id: SearchGETRest20
    intent: Search visitor data
    question: How do I find the visitor records that match a search criteria?
  - id: SearchPostSEARCHRest20
    intent: Look up visitors by GUID
    question: How do I fetch visitor data for a list of external IDs?
  phrasing_ops: 2
  slug: eloqua-application-2-0-visitors-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/accounts category.
  name: Oracle Eloqua Bulk/2.0/accounts API
  phrasing_intents:
  - id: GetAccountExportSearch
    intent: List account export definitions
    question: Which account export definitions are set up for bulk account exports?
  - id: PostAccountExportIndividual
    intent: Create an account export definition
    question: How do I export account records to a file for a data warehouse?
  - id: GetAccountExportIndividual
    intent: Get an account export definition
    question: What fields and filter does a particular account export definition use?
  - id: PutAccountExportIndividual
    intent: Update an account export definition
    question: How do I change the fields included in an existing account export?
  - id: DeleteAccountExportIndividual
    intent: Delete an account export definition
    question: How do I remove an account export definition I no longer use?
  - id: GetAccountExportDataQuery
    intent: Download synced account export data
    question: How do I download the account records an export definition synced?
  - id: DeleteAccountExportDataQuery
    intent: Delete an account export's synced data
    question: How do I clear the account records an export definition synced?
  - id: GetAccountFieldIndividual
    intent: Get an account field definition
    question: What type and length is a specific account field?
  phrasing_ops: 25
  slug: eloqua-bulk-2-0-accounts-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/activities category.
  name: Oracle Eloqua Bulk/2.0/activities API
  phrasing_intents:
  - id: GetActivityExportSearch
    intent: List activity export definitions
    question: Which activity export definitions are set up to export activity data?
  - id: PostActivityExportIndividual
    intent: Create an activity export definition
    question: How do I export activity data to an external system?
  - id: GetActivityExportIndividual
    intent: Get an activity export definition
    question: What fields and filter does a specific activity export use?
  - id: PutActivityExportIndividual
    intent: Update an activity export definition
    question: Can I change the fields in an existing activity export?
  - id: DeleteActivityExportIndividual
    intent: Delete an activity export definition
    question: How do I delete an activity export definition?
  - id: GetActivityExportDataQuery
    intent: Get synced data from an activity export
    question: What activity data has been synced to an export?
  - id: DeleteActivityExportDataQuery
    intent: Delete an activity export's synced data
    question: How do I clear the synced data from an activity export?
  - id: GetActivityFieldIndividual
    intent: Get an activity field definition
    question: What type and length does a specific activity field have?
  phrasing_ops: 16
  slug: eloqua-bulk-2-0-activities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/campaignResponses category.
  name: Oracle Eloqua Bulk/2.0/campaign Responses API
  phrasing_intents:
  - id: GetCampaignResponseExportSearch
    intent: List campaign response export definitions
    question: Which campaign response exports have I defined?
  - id: PostCampaignResponseExportIndividual
    intent: Create a campaign response export definition
    question: How do I export campaign response data to a file?
  - id: GetCampaignResponseExportIndividual
    intent: Get a campaign response export definition
    question: What fields and filter does a campaign response export use?
  - id: PutCampaignResponseExportIndividual
    intent: Update a campaign response export definition
    question: How do I change the fields in an existing campaign response export?
  - id: DeleteCampaignResponseExportIndividual
    intent: Delete a campaign response export definition
    question: How do I delete a campaign response export I no longer need?
  - id: GetCampaignResponseExportDataQuery
    intent: Get synced campaign response export data
    question: What campaign response data was synced to an export?
  - id: DeleteCampaignResponseExportDataQuery
    intent: Delete synced campaign response export data
    question: How do I clear the synced data from a campaign response export?
  - id: GetCampaignResponseFieldIndividual
    intent: Get a campaign response field definition
    question: What is the definition of a single campaign response field?
  phrasing_ops: 16
  slug: eloqua-bulk-2-0-campaignresponses-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/campaigns category.
  name: Oracle Eloqua Bulk/2.0/campaigns API
  phrasing_intents:
  - id: GetCampaignFieldIndividual
    intent: Get one campaign field definition
    question: What does a single campaign field definition contain?
  - id: GetCampaignFieldSearch
    intent: List campaign fields
    question: Which campaign fields are available?
  phrasing_ops: 2
  slug: eloqua-bulk-2-0-campaigns-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/contacts category.
  name: Oracle Eloqua Bulk/2.0/contacts API
  phrasing_intents:
  - id: GetContactExportSearch
    intent: List contact export definitions
    question: Which contact export definitions exist in my account?
  - id: PostContactExportIndividual
    intent: Create a contact export definition
    question: How do I export contacts to a file for my CRM?
  - id: GetContactExportIndividual
    intent: Get a contact export definition
    question: What fields and filter does a specific contact export use?
  - id: PutContactExportIndividual
    intent: Update a contact export definition
    question: Can I change the fields in an existing contact export?
  - id: DeleteContactExportIndividual
    intent: Delete a contact export definition
    question: How do I delete a contact export definition?
  - id: GetContactExportDataQuery
    intent: Get synced data from a contact export
    question: What contacts were synced by a contact export?
  - id: DeleteContactExportDataQuery
    intent: Delete a contact export's synced data
    question: How do I clear the data a contact export produced?
  - id: GetContactFieldIndividual
    intent: Get a contact field definition
    question: What type and length is a specific contact field?
  phrasing_ops: 31
  slug: eloqua-bulk-2-0-contacts-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/customObjects category.
  name: Oracle Eloqua Bulk/2.0/custom Objects API
  phrasing_intents:
  - id: GetCustomObjectIndividual
    intent: Get a custom object
    question: How do I fetch one custom object by its ID?
  - id: GetCustomObjectExportSearch
    intent: List export definitions for a custom object
    question: Which export definitions exist for a custom object?
  - id: PostCustomObjectExportIndividual
    intent: Export a custom object
    question: How do I export all data from a custom object?
  - id: GetCustomObjectFieldSearch
    intent: List fields of a custom object
    question: What fields does a custom object have?
  - id: GetCustomObjectImportSearch
    intent: List import definitions for a custom object
    question: Which import definitions exist for a custom object?
  - id: PostCustomObjectImportIndividual
    intent: Create an import definition for a custom object
    question: How do I import data into a custom object?
  - id: GetCustomObjectSyncActionOperationSearch
    intent: List sync action definitions for a custom object
    question: Which sync actions are defined for a custom object?
  - id: PostCustomObjectSyncActionOperationIndividual
    intent: Create a sync action definition for a custom object
    question: How do I define a sync action that runs when a custom object is imported?
  phrasing_ops: 25
  slug: eloqua-bulk-2-0-customobjects-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/emailAddresses category.
  name: Oracle Eloqua Bulk/2.0/email Addresses API
  phrasing_intents:
  - id: GetEmailAddressImportSearch
    intent: List email address import definitions
    question: Which email address import definitions exist in Eloqua?
  - id: PostEmailAddressImportIndividual
    intent: Create an email address import definition
    question: How do I create an import definition that unsubscribes email addresses?
  - id: GetEmailAddressImportIndividual
    intent: Get an email address import definition
    question: What fields and settings does a given email address import definition use?
  - id: PutEmailAddressImportIndividual
    intent: Update an email address import definition
    question: How do I change the fields on an existing email address import definition?
  - id: DeleteEmailAddressImportIndividual
    intent: Delete an email address import definition
    question: How do I delete an email address import definition?
  - id: PostEmailAddressImportData
    intent: Submit data to an email address import
    question: How do I submit email addresses to an existing email address import definition?
  - id: DeleteEmailAddressImportData
    intent: Clear synced data from an email address import
    question: How do I clear the synced data from an email address import definition?
  phrasing_ops: 7
  slug: eloqua-bulk-2-0-emailaddresses-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/emailGroups category.
  name: Oracle Eloqua Bulk/2.0/email Groups API
  phrasing_intents:
  - id: GetEmailGroupIndividual
    intent: Get one email group
    question: How do I look up a single email group by ID?
  - id: GetEmailGroupSearch
    intent: List email groups
    question: Which email groups exist in my account?
  phrasing_ops: 2
  slug: eloqua-bulk-2-0-emailgroups-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/events category.
  name: Oracle Eloqua Bulk/2.0/events API
  phrasing_intents:
  - id: GetEventIndividual
    intent: Get a bulk event
    question: How do I look up one bulk event by id?
  - id: GetEventExportSearch
    intent: List an event's export definitions
    question: Which export definitions exist for a bulk event?
  - id: GetEventFieldSearch
    intent: List an event's fields
    question: What fields does a bulk event have?
  - id: GetEventImportSearch
    intent: List an event's import definitions
    question: Which import definitions exist for a bulk event?
  - id: PostEventExportIndividual
    intent: Create an export definition for an event
    question: How do I set up a bulk export for an event?
  - id: GetEventExportIndividual
    intent: Get an event export definition
    question: How do I retrieve a file export definition I set up for an event?
  - id: PutEventExportIndividual
    intent: Update an event's export definition
    question: How do I change the fields or filter of an event export?
  - id: DeleteEventExportIndividual
    intent: Delete an event's export definition
    question: How do I remove an export definition from a bulk event?
  phrasing_ops: 18
  slug: eloqua-bulk-2-0-events-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/exports category.
  name: Oracle Eloqua Bulk/2.0/exports API
  phrasing_intents:
  - id: GetExportStorage
    intent: Check space used by exports
    question: How much database space are my bulk exports using?
  - id: GetExportSearch
    intent: List bulk export jobs
    question: Which bulk export jobs have I run?
  phrasing_ops: 2
  slug: eloqua-bulk-2-0-exports-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/imports category.
  name: Oracle Eloqua Bulk/2.0/imports API
  phrasing_intents:
  - id: GetImportStorage
    intent: Check how much space imports use
    question: How much database space are my bulk imports taking up?
  - id: GetImportPriorityIndividual
    intent: Get one import priority
    question: What is the order in which data sources are evaluated for a given import priority?
  - id: GetImportPrioritySearch
    intent: List data import priorities
    question: Which data import priorities exist and in what order are sources evaluated?
  - id: GetImportSearch
    intent: List bulk data imports
    question: Which bulk data imports have I run?
  phrasing_ops: 4
  slug: eloqua-bulk-2-0-imports-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/opportunities category.
  name: Oracle Eloqua Bulk/2.0/opportunities API
  phrasing_intents:
  - id: GetOpportunityContactLinkageImportSearch
    intent: List opportunity contact linkage import definitions
    question: Which opportunity contact linkage import definitions exist in Eloqua?
  - id: PostOpportunityContactLinkageImportIndividual
    intent: Create an opportunity contact linkage import
    question: How do I link external opportunities to contacts in bulk?
  - id: GetOpportunityContactLinkageImportIndividual
    intent: Get an opportunity contact linkage import
    question: What fields and match rules does a contact-to-opportunity linkage import use?
  - id: PutOpportunityContactLinkageImportIndividual
    intent: Update an opportunity contact linkage import
    question: Can I change the fields included in an existing opportunity contact linkage import?
  - id: DeleteOpportunityContactLinkageImportIndividual
    intent: Delete an opportunity contact linkage import
    question: How do I remove an opportunity contact linkage import?
  - id: PostOpportunityContactLinkageImportData
    intent: Upload data to an opportunity contact linkage import
    question: How do I sync external opportunities to contacts using a linkage import?
  - id: DeleteOpportunityContactLinkageImportData
    intent: Delete synced data for a contact import
    question: Can I clear the imported contact data from an opportunity contact linkage import?
  - id: GetOpportunityFieldIndividual
    intent: Get an opportunity field definition
    question: What is the definition of a specific opportunity field?
  phrasing_ops: 16
  slug: eloqua-bulk-2-0-opportunities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/phoneNumbers category.
  name: Oracle Eloqua Bulk/2.0/phone Numbers API
  phrasing_intents:
  - id: GetPhoneNumberImportSearch
    intent: List phone number import definitions
    question: Which phone number import definitions exist in my account?
  - id: PostPhoneNumberImportIndividual
    intent: Create a phone number import definition
    question: How do I import phone numbers from an external system?
  - id: GetPhoneNumberImportIndividual
    intent: Get a phone number import definition
    question: What fields and settings does a specific phone number import definition use?
  - id: PutPhoneNumberImportIndividual
    intent: Update a phone number import definition
    question: Can I change the fields included in an existing phone number import?
  - id: DeletePhoneNumberImportIndividual
    intent: Delete a phone number import definition
    question: How do I remove a phone number import definition I no longer use?
  - id: PostPhoneNumberImportData
    intent: Upload phone number data for an import
    question: How do I upload phone number data to an existing import definition?
  - id: DeletePhoneNumberImportData
    intent: Delete the data of a phone number import
    question: Can I clear the phone number data stored for an import?
  phrasing_ops: 7
  slug: eloqua-bulk-2-0-phonenumbers-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/syncActions category.
  name: Oracle Eloqua Bulk/2.0/sync Actions API
  phrasing_intents:
  - id: GetSyncActionOperationSearch
    intent: List sync action definitions
    question: Which sync actions are defined for data syncs?
  phrasing_ops: 1
  slug: eloqua-bulk-2-0-syncactions-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Bulk/2.0/syncs category.
  name: Oracle Eloqua Bulk/2.0/syncs API
  phrasing_intents:
  - id: GetSyncSearch
    intent: List import and export syncs
    question: Which import and export syncs have run in my Eloqua account?
  - id: PostSyncIndividual
    intent: Create an import or export sync
    question: How do I import a file into Eloqua by creating a sync?
  - id: GetSyncIndividual
    intent: Get a bulk sync
    question: What status is a particular import or export sync in?
  - id: GetSyncDataQuery
    intent: Download an export sync's data
    question: How do I download the data from an export sync?
  - id: DeleteSyncDataQuery
    intent: Delete an export sync's data
    question: Can I clear the data stored for an export sync?
  - id: GetSyncLogSearch
    intent: Get the logs of a bulk sync
    question: Where can I see the log entries for an import or export sync?
  - id: GetSyncRejectSearch
    intent: Get records rejected in an import sync
    question: Which records failed to import in a bulk import sync?
  phrasing_ops: 7
  slug: eloqua-bulk-2-0-syncs-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/AccountActivity/1.0/Account category.
  name: Oracle Eloqua Reporting/Account Activity/1.0/Account API
  phrasing_intents:
  - id: Account_Get
    intent: List all account activity accounts
    question: Which Eloqua account activity accounts exist?
  - id: Account_Get_By_ID
    intent: Get an account activity account
    question: What details are stored for one account activity account?
  - id: Account_AccountIDByAccountName
    intent: Look up an account activity account ID
    question: How do I find the account activity account ID from its name?
  - id: Account_AccountIDByCompanyName
    intent: Look up an account ID by company name
    question: How do I find the account ID for a given company name?
  phrasing_ops: 4
  slug: eloqua-reporting-accountactivity-1-0-account-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/AccountActivity/1.0/AccountEngagement category.
  name: Oracle Eloqua Reporting/Account Activity/1.0/Account Engagement API
  phrasing_intents:
  - id: AccountEngagement_Get
    intent: List account engagement activity
    question: How do I see account engagement activity across my whole account?
  - id: AccountEngagement_Get_By_ID
    intent: Get one account engagement record
    question: How do I look up a single account engagement record by key?
  phrasing_ops: 2
  slug: eloqua-reporting-accountactivity-1-0-accountengagement-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/Campaign category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Campaign API
  phrasing_intents:
  - id: Campaign_Get
    intent: List all campaigns
    question: Which campaigns exist in Eloqua?
  - id: Campaign_Get_By_ID
    intent: Get a single campaign
    question: How do I look up one campaign by its ID?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-campaign-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/CampaignResponse category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Campaign Response API
  phrasing_intents:
  - id: CampaignResponse_Get
    intent: List campaign responses
    question: Which contacts responded to a campaign?
  - id: CampaignResponse_Get_By_ID
    intent: Get a campaign response
    question: What did a specific contact respond to a campaign?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-campaignresponse-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/Contact category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Contact API
  phrasing_intents:
  - id: Contact_Get
    intent: List contacts from the activity details feed
    question: Which contacts appear in the Eloqua activity details feed?
  - id: Contact_Get_By_ID
    intent: Get one contact from the activity details feed
    question: How do I look up a single contact's activity details?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-contact-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/ContactIntegrationFields category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Contact Integration Fields API
  phrasing_intents:
  - id: ContactIntegrationFields_Get
    intent: List contact integration fields
    question: What integration fields are stored for all contacts?
  - id: ContactIntegrationFields_Get_By_ID
    intent: Get a contact's integration fields
    question: What integration fields does a specific contact have?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-contactintegrationfields-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/Device category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Device API
  phrasing_intents:
  - id: Device_Get
    intent: List devices that tracked activity
    question: Which devices have tracked activity in Eloqua?
  - id: Device_Get_By_ID
    intent: Get one tracked device
    question: How do I look up a single device by its ID?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-device-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/EloquaLinkedAccount category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Eloqua Linked Account API
  phrasing_intents:
  - id: EloquaLinkedAccount_Get
    intent: List Eloqua linked accounts
    question: Which Eloqua accounts are linked to my activity details?
  - id: EloquaLinkedAccount_Get_By_ID
    intent: Get one Eloqua linked account
    question: How do I look up a single linked account by ID?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-eloqualinkedaccount-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/EmailAsset category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Email Asset API
  phrasing_intents:
  - id: EmailAsset_Get
    intent: List email assets
    question: Which email assets have been sent in Eloqua?
  - id: EmailAsset_Get_By_ID
    intent: Get an email asset
    question: How do I look up one email asset by its ID?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-emailasset-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/EmailAutoClick category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Email Auto Click API
  phrasing_intents:
  - id: EmailAutoClick_Get
    intent: List email auto-click activity
    question: Which contacts clicked on links in my emails automatically?
  - id: EmailAutoClick_Get_By_ID
    intent: Get one email auto-click
    question: What happened when a specific contact auto-clicked an email link?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-emailautoclick-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/EmailAutoOpen category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Email Auto Open API
  phrasing_intents:
  - id: EmailAutoOpen_Get
    intent: List email auto-open activity
    question: Which contacts opened an email automatically without clicking?
  - id: EmailAutoOpen_Get_By_ID
    intent: Get one email auto-open
    question: What details are recorded for a single email auto-open?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-emailautoopen-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/EmailBounceback category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Email Bounceback API
  phrasing_intents:
  - id: EmailBounceback_Get
    intent: List email bouncebacks
    question: Which of my email sends bounced?
  - id: EmailBounceback_Get_By_ID
    intent: Get one email bounceback
    question: What happened to a specific bounced email?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-emailbounceback-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/EmailClickthrough category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Email Clickthrough API
  phrasing_intents:
  - id: EmailClickthrough_Get
    intent: List email clickthroughs
    question: Which links in my emails did recipients click?
  - id: EmailClickthrough_Get_By_ID
    intent: Get one email clickthrough
    question: Who clicked a particular link in my email?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-emailclickthrough-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/EmailGroup category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Email Group API
  phrasing_intents:
  - id: EmailGroup_Get
    intent: List email groups
    question: Which email groups exist in Eloqua?
  - id: EmailGroup_Get_By_ID
    intent: Get an email group
    question: How do I look up one email group by its ID?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-emailgroup-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/EmailGroupSubscriptionStatus category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Email Group Subscription Status API
  phrasing_intents:
  - id: EmailGroupSubscriptionStatus_Get
    intent: Get email group subscription status
    question: How do I see which subscribers have opted in to an email group?
  phrasing_ops: 1
  slug: eloqua-reporting-activitydetails-1-0-emailgroupsubscriptionstatus-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/EmailOpen category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Email Open API
  phrasing_intents:
  - id: EmailOpen_Get
    intent: List email open activities
    question: Which contacts opened my email?
  - id: EmailOpen_Get_By_ID
    intent: Get one email open activity
    question: What details are recorded for a single email open?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-emailopen-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/EmailSend category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Email Send API
  phrasing_intents:
  - id: EmailSend_Get
    intent: List email sends
    question: Which emails have been sent to contacts?
  - id: EmailSend_Get_By_ID
    intent: Get one email send
    question: What happened with a specific email send?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-emailsend-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/EmailUnsubscribe category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Email Unsubscribe API
  phrasing_intents:
  - id: EmailUnsubscribe_Get
    intent: List email unsubscribe events
    question: Which contacts have unsubscribed from our emails?
  - id: EmailUnsubscribe_Get_By_ID
    intent: Get one email unsubscribe event
    question: What details are recorded for a single email unsubscribe?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-emailunsubscribe-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/FormSubmission category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Form Submission API
  phrasing_intents:
  - id: FormSubmission_Get
    intent: List form submissions
    question: Which forms have been submitted in Eloqua?
  - id: FormSubmission_Get_By_ID
    intent: Get a form submission
    question: What were the answers on a specific form submission?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-formsubmission-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/LandingPageVisit category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Landing Page Visit API
  phrasing_intents:
  - id: LandingPageVisit_Get
    intent: List landing page visits
    question: Which contacts visited our landing pages?
  - id: LandingPageActivity_Get_By_ID
    intent: Get a landing page visit
    question: What details are recorded for one landing page visit?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-landingpagevisit-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/Referrer category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Referrer API
  phrasing_intents:
  - id: Referrer_Get
    intent: List referrer activity details
    question: Which websites are sending traffic to our Eloqua forms?
  - id: Referrer_Get_By_ID
    intent: Get a referrer activity detail
    question: What details are recorded for one referrer?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-referrer-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/Segment category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Segment API
  phrasing_intents:
  - id: Segment_Get
    intent: List segments
    question: What segments exist in Eloqua?
  - id: Segment_Get_By_ID
    intent: Get a segment
    question: How do I look up one segment by its ID?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-segment-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/SpamUnsubscribesByEmail category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/Spam Unsubscribes By Email API
  phrasing_intents:
  - id: SpamUnsubscribesByEmail_Get
    intent: List spam unsubscribe emails
    question: Which emails have been unsubscribed from spam?
  - id: SpamUnsubscribesByEmail_Get_By_ID
    intent: Get one spam unsubscribe email
    question: What happened when a specific email unsubscribed from spam?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-spamunsubscribesbyemail-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/ActivityDetails/1.0/User category.
  name: Oracle Eloqua Reporting/Activity Details/1.0/User API
  phrasing_intents:
  - id: User_Get
    intent: List users
    question: Who are the users in Eloqua?
  - id: User_Get_By_ID
    intent: Get a user
    question: How do I look up one user by ID?
  phrasing_ops: 2
  slug: eloqua-reporting-activitydetails-1-0-user-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/Calendar category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/Calendar API
  phrasing_intents:
  - id: Calendar_Get
    intent: List campaign analysis calendars
    question: What campaign analysis calendars are available for reporting?
  phrasing_ops: 1
  slug: eloqua-reporting-campaignanalysis-1-0-calendar-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/Campaign category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/Campaign API
  phrasing_intents:
  - id: Campaign_Get
    intent: List campaign analysis campaigns
    question: Which campaigns are available for campaign analysis?
  - id: Campaign_Get_By_ID
    intent: Get one campaign
    question: How do I look up a single campaign by its ID?
  - id: Campaign_GetWebActivities
    intent: Get web activities for a campaign
    question: How many website visits did a campaign drive?
  - id: Campaign_GetFormActivities
    intent: Get form submissions for a campaign
    question: Which form submissions came from a campaign?
  - id: Campaign_GetLeadActivities
    intent: Get lead activities for a campaign
    question: How many leads did a campaign generate?
  - id: Campaign_GetEmailActivities
    intent: Get email activity for a campaign
    question: How many emails did a campaign send and how many were opened?
  - id: Campaign_GetLandingPageActivities
    intent: Get landing page visits for a campaign
    question: How many landing page visits did a campaign get?
  phrasing_ops: 7
  slug: eloqua-reporting-campaignanalysis-1-0-campaign-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/EmailActivities category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/Email Activities API
  phrasing_intents:
  - id: EmailActivities_Get
    intent: List email activity across campaigns
    question: Which emails were sent across my campaigns in the last 25 months?
  - id: EmailActivities_Get_By_ID
    intent: Get one campaign email activity
    question: Can I look up a single email activity by its ID?
  phrasing_ops: 2
  slug: eloqua-reporting-campaignanalysis-1-0-emailactivities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/EmailAsset category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/Email Asset API
  phrasing_intents:
  - id: EmailAsset_Get
    intent: List email assets
    question: Which email assets have been sent in my campaigns?
  - id: EmailAsset_Get_By_ID
    intent: Get an email asset
    question: How do I look up one email asset by its ID?
  - id: EmailAsset_GetEmailActivities
    intent: List email activities for an asset
    question: What opens and clicks happened on a particular email asset?
  phrasing_ops: 3
  slug: eloqua-reporting-campaignanalysis-1-0-emailasset-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/ExternalActivityTotals category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/External Activity Totals API
  phrasing_intents:
  - id: ExternalActivityTotals_Get
    intent: Get external activity totals
    question: How do I get totals for external activity across my campaigns?
  phrasing_ops: 1
  slug: eloqua-reporting-campaignanalysis-1-0-externalactivitytotals-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/FormActivities category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/Form Activities API
  phrasing_intents:
  - id: FormActivities_Get
    intent: List form activities
    question: Which forms have been submitted in my campaigns?
  - id: FormActivitiest_Get_By_ID
    intent: Get a form activity
    question: What are the details of one submitted form?
  phrasing_ops: 2
  slug: eloqua-reporting-campaignanalysis-1-0-formactivities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/LandingPageActivities category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/Landing Page Activities API
  phrasing_intents:
  - id: LandingPageActivities_Get
    intent: List landing page activities
    question: How do I see every landing page activity in Campaign Analysis?
  - id: LandingPageActivities_Get_By_ID
    intent: Get one landing page activity
    question: How do I look up a single landing page activity by its ID?
  phrasing_ops: 2
  slug: eloqua-reporting-campaignanalysis-1-0-landingpageactivities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/LandingPageAsset category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/Landing Page Asset API
  phrasing_intents:
  - id: LandingPageAsset_Get
    intent: List landing page assets
    question: Which landing pages have been created in Campaign Analysis?
  - id: LandingPageAsset_Get_By_ID
    intent: Get a landing page asset
    question: What are the details of one landing page asset?
  - id: LandingPageAsset_GetLandingPageActivities
    intent: List activities for a landing page
    question: What visits and interactions happened on a landing page?
  phrasing_ops: 3
  slug: eloqua-reporting-campaignanalysis-1-0-landingpageasset-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/LeadActivities category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/Lead Activities API
  phrasing_intents:
  - id: LeadActivities_Get
    intent: List lead activities
    question: What activities have been logged against my leads?
  phrasing_ops: 1
  slug: eloqua-reporting-campaignanalysis-1-0-leadactivities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/MarketingActivities category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/Marketing Activities API
  phrasing_intents:
  - id: MarketingActivities_Get
    intent: List campaign analysis marketing activities
    question: Which marketing activities were run in Eloqua Campaign Analysis?
  - id: MarketingActivities_Get_By_ID
    intent: Get one marketing activity
    question: What are the details of a single marketing activity?
  phrasing_ops: 2
  slug: eloqua-reporting-campaignanalysis-1-0-marketingactivities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/Segment category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/Segment API
  phrasing_intents:
  - id: Segment_Get
    intent: List campaign analysis segments
    question: Which segments are available for campaign analysis?
  - id: Segment_Get_By_ID
    intent: Get one campaign analysis segment
    question: How do I look up a single segment by its ID?
  - id: Segment_GetFormActivities
    intent: List form activities for a segment
    question: Which forms did contacts in a segment fill out?
  - id: Segment_GetEmailActivities
    intent: List email activities for a segment
    question: Which emails did contacts in a segment open or click?
  phrasing_ops: 4
  slug: eloqua-reporting-campaignanalysis-1-0-segment-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/User category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/User API
  phrasing_intents:
  - id: User_Get
    intent: List users in campaign analysis
    question: Which users have been analyzed in campaign analysis?
  - id: User_Get_By_ID
    intent: Get one campaign analysis user
    question: How do I look up a single user from campaign analysis?
  - id: User_GetSegments
    intent: List a user's segments in campaign analysis
    question: Which segments has a given user been assigned to in campaign analysis?
  - id: User_GetCampaigns
    intent: List a user's campaigns in campaign analysis
    question: Which campaigns has a given user been part of in campaign analysis?
  - id: User_GetEmailAssets
    intent: List a user's email assets in campaign analysis
    question: Which email assets has a given user created in campaign analysis?
  phrasing_ops: 5
  slug: eloqua-reporting-campaignanalysis-1-0-user-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignAnalysis/1.0/WebActivities category.
  name: Oracle Eloqua Reporting/Campaign Analysis/1.0/Web Activities API
  phrasing_intents:
  - id: WebActivities_Get
    intent: List web activity records
    question: How do I pull the web activity records from Eloqua Campaign Analysis?
  - id: WebActivities_Get_By_ID
    intent: Get one web activity record
    question: How do I look up a single web activity record by its ID?
  phrasing_ops: 2
  slug: eloqua-reporting-campaignanalysis-1-0-webactivities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignExternalActivity/1.0/ExternalActivities category.
  name: Oracle Eloqua Reporting/Campaign External Activity/1.0/External Activities API
  phrasing_intents:
  - id: ExternalActivities_Get
    intent: List campaign external activities
    question: How do I pull all external activities from a campaign?
  - id: ExternalActivities_Get_By_ID
    intent: Get a campaign external activity
    question: How do I look up one external activity by its ID?
  phrasing_ops: 2
  slug: eloqua-reporting-campaignexternalactivity-1-0-externalactivities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/CampaignExternalActivity/1.0/ExternalActivityAttributes category.
  name: Oracle Eloqua Reporting/Campaign External Activity/1.0/External Activity Attributes API
  phrasing_intents:
  - id: ExternalActivityAttributes_Get
    intent: List external activity attributes
    question: What external activity attributes are defined in Eloqua?
  - id: ExternalActivityAttributes_Get_By_ID
    intent: Get an external activity attribute
    question: What is a specific external activity attribute?
  phrasing_ops: 2
  slug: eloqua-reporting-campaignexternalactivity-1-0-externalactivityattributes-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/FormSubmission/1.0/Calendar category.
  name: Oracle Eloqua Reporting/Form Submission/1.0/Calendar API
  phrasing_intents:
  - id: Calendar_Get
    intent: List form submission calendar records
    question: Which form submissions were submitted on a given date?
  phrasing_ops: 1
  slug: eloqua-reporting-formsubmission-1-0-calendar-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/FormSubmission/1.0/Campaign category.
  name: Oracle Eloqua Reporting/Form Submission/1.0/Campaign API
  phrasing_intents:
  - id: Campaign_Get
    intent: List form submission campaigns
    question: Which campaigns have form submission data I can report on?
  - id: Campaign_Get_By_ID
    intent: Get a form submission campaign
    question: How do I look up one form submission campaign by its ID?
  - id: Campaign_GetFormSubmissionActivities
    intent: List form submissions for a campaign
    question: Which form submissions were sent to a particular campaign?
  phrasing_ops: 3
  slug: eloqua-reporting-formsubmission-1-0-campaign-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/FormSubmission/1.0/EmailAsset category.
  name: Oracle Eloqua Reporting/Form Submission/1.0/Email Asset API
  phrasing_intents:
  - id: EmailAsset_Get
    intent: List email assets
    question: Which email assets have been used in form submissions?
  - id: EmailAsset_Get_By_ID
    intent: Get an email asset
    question: How do I look up one email asset by ID?
  - id: EmailAsset_GetFormSubmissionActivities
    intent: List form submission activities for an email asset
    question: Which form submissions were sent to a particular email asset?
  phrasing_ops: 3
  slug: eloqua-reporting-formsubmission-1-0-emailasset-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/FormSubmission/1.0/FormAsset category.
  name: Oracle Eloqua Reporting/Form Submission/1.0/Form Asset API
  phrasing_intents:
  - id: FormAsset_Get
    intent: List form assets
    question: Which forms are available to track form submissions?
  - id: FormAsset_Get_By_ID
    intent: Get one form asset
    question: How do I look up a single form asset by its ID?
  phrasing_ops: 2
  slug: eloqua-reporting-formsubmission-1-0-formasset-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/FormSubmission/1.0/FormSubmissionActivities category.
  name: Oracle Eloqua Reporting/Form Submission/1.0/Form Submission Activities API
  phrasing_intents:
  - id: FormSubmissionActivities_Get
    intent: List form submission activities
    question: What form submissions have been recorded in Eloqua?
  phrasing_ops: 1
  slug: eloqua-reporting-formsubmission-1-0-formsubmissionactivities-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/FormSubmission/1.0/LandingPageAsset category.
  name: Oracle Eloqua Reporting/Form Submission/1.0/Landing Page Asset API
  phrasing_intents:
  - id: LandingPageAsset_Get
    intent: List landing page assets
    question: Which landing pages have been created in my form submission app?
  - id: LandingPageAsset_Get_By_ID
    intent: Get a landing page asset
    question: What are the details of one landing page asset?
  - id: LandingPageAsset_GetFormSubmissionActivities
    intent: List form submissions to a landing page
    question: How many form submissions did a landing page receive?
  phrasing_ops: 3
  slug: eloqua-reporting-formsubmission-1-0-landingpageasset-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/FormSubmission/1.0/User category.
  name: Oracle Eloqua Reporting/Form Submission/1.0/User API
  phrasing_intents:
  - id: User_Get
    intent: List form submission users
    question: Which users have submitted forms in Eloqua?
  - id: User_Get_By_ID
    intent: Get a form submission user
    question: How do I look up one form submission user by ID?
  - id: User_GetCampaigns
    intent: List campaigns a form submission user sent
    question: Which campaigns has a given form submission user sent?
  - id: User_GetEmailAssets
    intent: List email assets a form submission user sent
    question: Which email assets has a form submission user sent?
  phrasing_ops: 4
  slug: eloqua-reporting-formsubmission-1-0-user-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/FormSubmission/1.0/WebPage category.
  name: Oracle Eloqua Reporting/Form Submission/1.0/Web Page API
  phrasing_intents:
  - id: WebPage_Get
    intent: List web pages
    question: Which web pages exist in my Eloqua account?
  - id: WebPage_Get_By_ID
    intent: Get a web page
    question: How do I look up one web page by its ID?
  - id: WebPage_GetFormSubmissionActivities
    intent: List form submissions on a web page
    question: How do I see every form submission that came in on a web page?
  phrasing_ops: 3
  slug: eloqua-reporting-formsubmission-1-0-webpage-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/LandingPageAnalysis/1.0/Calendar category.
  name: Oracle Eloqua Reporting/Landing Page Analysis/1.0/Calendar API
  phrasing_intents:
  - id: Calendar_Get
    intent: List landing page analysis calendars
    question: What landing page analysis calendars are available?
  phrasing_ops: 1
  slug: eloqua-reporting-landingpageanalysis-1-0-calendar-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/LandingPageAnalysis/1.0/LandingPageActivity category.
  name: Oracle Eloqua Reporting/Landing Page Analysis/1.0/Landing Page Activity API
  phrasing_intents:
  - id: LandingPageActivity_Get
    intent: Get landing page activity
    question: How do I see every visit to a landing page?
  phrasing_ops: 1
  slug: eloqua-reporting-landingpageanalysis-1-0-landingpageactivity-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/LandingPageAnalysis/1.0/LandingPageAsset category.
  name: Oracle Eloqua Reporting/Landing Page Analysis/1.0/Landing Page Asset API
  phrasing_intents:
  - id: LandingPageAsset_Get
    intent: List landing page assets
    question: Which landing pages are tracked in landing page analysis?
  - id: LandingPageAsset_Get_By_ID
    intent: Get a landing page asset
    question: How do I look up one landing page asset by key?
  phrasing_ops: 2
  slug: eloqua-reporting-landingpageanalysis-1-0-landingpageasset-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/OpportunityAnalysis/1.0/Account category.
  name: Oracle Eloqua Reporting/Opportunity Analysis/1.0/Account API
  phrasing_intents:
  - id: Account_Get
    intent: List accounts for opportunity analysis
    question: Which accounts are available for opportunity analysis?
  - id: Account_Get_By_ID
    intent: Get an account for opportunity analysis
    question: How do I look up one account by ID?
  phrasing_ops: 2
  slug: eloqua-reporting-opportunityanalysis-1-0-account-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/OpportunityAnalysis/1.0/AccountCampaignScore category.
  name: Oracle Eloqua Reporting/Opportunity Analysis/1.0/Account Campaign Score API
  phrasing_intents:
  - id: AccountCampaignScore_Get
    intent: List account campaign scores
    question: Which accounts have the highest campaign scores?
  - id: AccountCampaignScore_Get_By_ID
    intent: Get an account campaign score
    question: What is the campaign score for one account?
  phrasing_ops: 2
  slug: eloqua-reporting-opportunityanalysis-1-0-accountcampaignscore-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/OpportunityAnalysis/1.0/AccountEngagement category.
  name: Oracle Eloqua Reporting/Opportunity Analysis/1.0/Account Engagement API
  phrasing_intents:
  - id: AccountEngagement_Get
    intent: List account engagement data
    question: Which accounts have engaged with our content most recently?
  - id: AccountEngagement_Get_By_ID
    intent: Get one account engagement record
    question: What is the engagement score for a specific account?
  phrasing_ops: 2
  slug: eloqua-reporting-opportunityanalysis-1-0-accountengagement-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/OpportunityAnalysis/1.0/Contact category.
  name: Oracle Eloqua Reporting/Opportunity Analysis/1.0/Contact API
  phrasing_intents:
  - id: Contact_Get
    intent: List contacts for opportunity analysis
    question: Which contacts have been analyzed for opportunity scoring?
  - id: Contact_Get_By_ID
    intent: Get one contact for opportunity analysis
    question: What opportunity analysis score does a specific contact have?
  - id: Contact_GetOpportunities
    intent: List a contact's opportunities
    question: Which opportunities are linked to a contact?
  phrasing_ops: 3
  slug: eloqua-reporting-opportunityanalysis-1-0-contact-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/OpportunityAnalysis/1.0/Opportunity category.
  name: Oracle Eloqua Reporting/Opportunity Analysis/1.0/Opportunity API
  phrasing_intents:
  - id: Opportunity_Get
    intent: List all opportunities
    question: Which opportunities exist in my Eloqua account?
  - id: Opportunity_Get_By_ID
    intent: Get one opportunity
    question: What are the details of a specific opportunity?
  - id: Opportunity_GetOpportunityRevenues
    intent: List an opportunity's revenues
    question: What revenue has been recorded for an opportunity?
  phrasing_ops: 3
  slug: eloqua-reporting-opportunityanalysis-1-0-opportunity-api
- baseURL: https://secure.p01.eloqua.com/API/REST/2.0/
  baseurl_source: declared
  description: The operations from the Reporting/OpportunityAnalysis/1.0/OpportunityRevenue category.
  name: Oracle Eloqua Reporting/Opportunity Analysis/1.0/Opportunity Revenue API
  phrasing_intents:
  - id: OpportunityRevenue_Get
    intent: Get opportunity revenue data
    question: What revenue has been recorded for each opportunity?
  phrasing_ops: 1
  slug: eloqua-reporting-opportunityanalysis-1-0-opportunityrevenue-api
artifact_total: 405
collections:
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports API
  slug: open-eloqua-account-exports-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Account Fields API
  slug: open-eloqua-account-fields-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Account Imports API
  slug: open-eloqua-account-imports-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Accounts API
  slug: open-eloqua-accounts-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Activity Exports API
  slug: open-eloqua-activity-exports-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Activity Imports API
  slug: open-eloqua-activity-imports-api
- collection_type: open
  name: Oracle Eloqua Bulk API
  slug: open-eloqua-bulk
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Campaigns API
  slug: open-eloqua-campaigns-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Contact Exports API
  slug: open-eloqua-contact-exports-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Contact Fields API
  slug: open-eloqua-contact-fields-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Contact Imports API
  slug: open-eloqua-contact-imports-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Contact Lists API
  slug: open-eloqua-contact-lists-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Contact Segments API
  slug: open-eloqua-contact-segments-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Contacts API
  slug: open-eloqua-contacts-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Custom Object Exports API
  slug: open-eloqua-custom-object-exports-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Custom Object Imports API
  slug: open-eloqua-custom-object-imports-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Custom Objects API
  slug: open-eloqua-custom-objects-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Emails API
  slug: open-eloqua-emails-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Forms API
  slug: open-eloqua-forms-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Landing Pages API
  slug: open-eloqua-landing-pages-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Programs API
  slug: open-eloqua-programs-api
- collection_type: open
  name: Oracle Eloqua REST API
  slug: open-eloqua-rest
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Syncs API
  slug: open-eloqua-syncs-api
- collection_type: open
  name: Oracle Eloqua Bulk Account Exports Users API
  slug: open-eloqua-users-api
common:
- group: design
  href: https://artifacts.apis.io/eloqua/rules/eloqua-rules.yml
  title: ''
  type: Spectral
  url: rules/eloqua-rules.yml
- group: design
  href: https://artifacts.apis.io/eloqua/rules/eloqua-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/eloqua-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/eloqua/json-ld/eloqua-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eloqua-context.jsonld
- group: design
  href: https://artifacts.apis.io/eloqua/vocabulary/eloqua-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eloqua-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/eloqua/lifecycle/eloqua-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/eloqua-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/eloqua/hosts/eloqua-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eloqua-hosts.yml
- group: build
  href: https://artifacts.apis.io/eloqua/integrations/eloqua-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/eloqua-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/eloqua/vendors/eloqua-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eloqua-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/pricing/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/oracle-eloqua/overview
- group: commercial
  href: https://artifacts.apis.io/eloqua/finops/eloqua-finops.yml
  title: ''
  type: FinOps
  url: finops/eloqua-finops.yml
- group: other
  href: https://artifacts.apis.io/eloqua/capabilities/eloqua-capability-edges.yml
  title: Oracle Eloqua Business Capability Map
  type: CapabilityMap
  url: capabilities/eloqua-capability-edges.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/cx/marketing/automation/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/cloud/saas/marketing/eloqua-develop/
- group: start
  title: ''
  type: SignUp
  url: https://login.eloqua.com/
- group: agent
  href: https://artifacts.apis.io/eloqua/agentic-access/eloqua-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eloqua-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eloqua/security/eloqua-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eloqua-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eloqua/authentication/eloqua-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eloqua-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eloqua/scopes/eloqua-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eloqua-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eloqua
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/cloud/saas/marketing/eloqua-rest-api/Getting_Started_Application.html
- group: auth
  title: ''
  type: Authentication
  url: https://docs.oracle.com/en/cloud/saas/marketing/eloqua-rest-api/Authentication.html
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oracle.com/en/cloud/saas/marketing/eloqua-rest-api/rest-endpoints.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.oracle.com/en/cloud/saas/marketing/eloqua-develop/
- group: other
  href: https://artifacts.apis.io/eloqua/overlays/eloqua-published-swagger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eloqua-published-swagger-overlay.yaml
- group: design
  href: https://artifacts.apis.io/eloqua/conformance/eloqua-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eloqua-conformance.yml
- group: design
  href: https://artifacts.apis.io/eloqua/errors/eloqua-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eloqua-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eloqua/lifecycle/eloqua-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eloqua-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://community.oracle.com/customerconnect/categories/cx-eloqua-system-status/
- group: design
  href: https://artifacts.apis.io/eloqua/conventions/eloqua-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eloqua-conventions.yml
- group: operate
  href: https://artifacts.apis.io/eloqua/changelog/eloqua-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eloqua-changelog.yml
- group: design
  href: https://artifacts.apis.io/eloqua/data-model/eloqua-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eloqua-data-model.yml
- group: agent
  href: https://artifacts.apis.io/eloqua/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/eloqua/plans/eloqua-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eloqua-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eloqua/rate-limits/eloqua-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eloqua-rate-limits.yml
created: '2025-01-01'
description: Oracle Eloqua is a marketing automation platform that provides tools for lead management, email marketing, and marketing campaign management through comprehensive REST APIs. It enables marketing teams to create, execute, and measure the effectiveness of marketing programs and campaigns.
finops:
- has_sources: true
  method: derived
  name: Oracle Eloqua Finops
  primary_unit: ''
  service_category: ''
  slug: eloqua-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eloqua.png
json_schemas:
- name: AccountCampaignScore
  property_count: 6
  slug: eloqua-account-campaign-score
- name: AccountEngagement
  property_count: 8
  slug: eloqua-account-engagement
- name: AccountField
  property_count: 13
  slug: eloqua-account-field
- name: AccountGroup
  property_count: 18
  slug: eloqua-account-group-rest20
- name: AccountList
  property_count: 8
  slug: eloqua-account-list
- name: Account
  property_count: 21
  slug: eloqua-account-rest10
- name: Account
  property_count: 26
  slug: eloqua-account-rest20
- name: Account
  property_count: 14
  slug: eloqua-account
- name: ActivityField
  property_count: 14
  slug: eloqua-activity-field
- name: ActivityFilterType
  property_count: 0
  slug: eloqua-activity-filter-type
- name: Activity
  property_count: 9
  slug: eloqua-activity-rest10
- name: ArchiveParameter
  property_count: 2
  slug: eloqua-archive-parameter-rest20
- name: AsyncFormSubmissionBatch
  property_count: 9
  slug: eloqua-async-form-submission-batch-rest20
- name: AuditLogReportRequest
  property_count: 11
  slug: eloqua-audit-log-report-request-rest20
- name: BulkDataResult
  property_count: 5
  slug: eloqua-bulk-data-result
- name: Calendar
  property_count: 19
  slug: eloqua-calendar
- name: CampaignField
  property_count: 23
  slug: eloqua-campaign-field-rest20
- name: CampaignField
  property_count: 13
  slug: eloqua-campaign-field
- name: CampaignResponseField
  property_count: 13
  slug: eloqua-campaign-response-field
- name: CampaignResponse
  property_count: 6
  slug: eloqua-campaign-response
- name: Campaign
  property_count: 44
  slug: eloqua-campaign-rest20
- name: Eloqua Campaign
  property_count: 20
  slug: eloqua-campaign
- name: ContactField
  property_count: 25
  slug: eloqua-contact-field-rest10
- name: ContactField
  property_count: 13
  slug: eloqua-contact-field
- name: ContactFilter
  property_count: 9
  slug: eloqua-contact-filter
- name: ContactIntegrationFields
  property_count: 22
  slug: eloqua-contact-integration-fields
- name: ContactList
  property_count: 16
  slug: eloqua-contact-list-rest10
- name: ContactList
  property_count: 21
  slug: eloqua-contact-list-rest20
- name: ContactList
  property_count: 11
  slug: eloqua-contact-list
- name: Contact
  property_count: 35
  slug: eloqua-contact-rest10
- name: Contact
  property_count: 45
  slug: eloqua-contact-rest20
- name: Eloqua Contact
  property_count: 36
  slug: eloqua-contact
- name: ContactSegment
  property_count: 14
  slug: eloqua-contact-segment-rest10
- name: ContactSegment
  property_count: 21
  slug: eloqua-contact-segment-rest20
- name: ContactSegment
  property_count: 11
  slug: eloqua-contact-segment
- name: ContentSection
  property_count: 18
  slug: eloqua-content-section-rest10
- name: CustomObjectData
  property_count: 5
  slug: eloqua-custom-object-data-rest10
- name: CustomObjectData
  property_count: 22
  slug: eloqua-custom-object-data-rest20
- name: CustomObjectData
  property_count: 8
  slug: eloqua-custom-object-data
- name: CustomObjectField
  property_count: 13
  slug: eloqua-custom-object-field
- name: CustomObject
  property_count: 15
  slug: eloqua-custom-object-rest10
- name: CustomObject
  property_count: 21
  slug: eloqua-custom-object-rest20
- name: CustomObject
  property_count: 10
  slug: eloqua-custom-object
- name: DataType
  property_count: 0
  slug: eloqua-data-type
- name: DedupeRuleHandlerSet
  property_count: 18
  slug: eloqua-dedupe-rule-handler-set-rest20
- name: DedupeRule
  property_count: 20
  slug: eloqua-dedupe-rule-rest20
- name: Device
  property_count: 12
  slug: eloqua-device
- name: EloquaLinkedAccount
  property_count: 12
  slug: eloqua-eloqua-linked-account
- name: EmailActivities
  property_count: 27
  slug: eloqua-email-activities
- name: EmailAsset
  property_count: 11
  slug: eloqua-email-asset
- name: EmailAutoClick
  property_count: 12
  slug: eloqua-email-auto-click
- name: EmailAutoOpen
  property_count: 12
  slug: eloqua-email-auto-open
- name: EmailBounceback
  property_count: 17
  slug: eloqua-email-bounceback
- name: EmailClickthrough
  property_count: 14
  slug: eloqua-email-clickthrough
- name: EmailDeployment
  property_count: 23
  slug: eloqua-email-deployment-rest20
- name: EmailDeployment
  property_count: 6
  slug: eloqua-email-deployment
- name: EmailFooter
  property_count: 15
  slug: eloqua-email-footer-rest10
- name: EmailGroup
  property_count: 23
  slug: eloqua-email-group-rest10
- name: EmailGroup
  property_count: 7
  slug: eloqua-email-group
- name: EmailGroupSubscriptionStatus
  property_count: 5
  slug: eloqua-email-group-subscription-status
- name: EmailGrp
  property_count: 5
  slug: eloqua-email-grp
- name: EmailHeader
  property_count: 15
  slug: eloqua-email-header-rest10
- name: EmailOpen
  property_count: 12
  slug: eloqua-email-open
- name: Email
  property_count: 38
  slug: eloqua-email-rest10
- name: Email
  property_count: 50
  slug: eloqua-email-rest20
- name: Eloqua Email
  property_count: 39
  slug: eloqua-email
- name: EmailSend
  property_count: 8
  slug: eloqua-email-send
- name: EmailSignatureRuleMapping
  property_count: 3
  slug: eloqua-email-signature-rule-mapping-rest20
- name: EmailSignatureRule
  property_count: 19
  slug: eloqua-email-signature-rule-rest20
- name: EmailUnsubscribe
  property_count: 10
  slug: eloqua-email-unsubscribe
- name: EntitySearchByExternalIds
  property_count: 3
  slug: eloqua-entity-search-by-external-ids-rest20
- name: EntitySearchByIds
  property_count: 3
  slug: eloqua-entity-search-by-ids-rest20
- name: EventField
  property_count: 13
  slug: eloqua-event-field
- name: EventRegistrationData
  property_count: 22
  slug: eloqua-event-registration-data-rest20
- name: EventRegistration
  property_count: 23
  slug: eloqua-event-registration-rest20
- name: Event
  property_count: 9
  slug: eloqua-event
- name: ExportDefinition
  property_count: 12
  slug: eloqua-export-definition
- name: ExportList
  property_count: 5
  slug: eloqua-export-list
- name: Export
  property_count: 17
  slug: eloqua-export
- name: ExternalActivities
  property_count: 23
  slug: eloqua-external-activities-rest20
- name: ExternalActivities
  property_count: 9
  slug: eloqua-external-activities
- name: ExternalActivityAttributes
  property_count: 5
  slug: eloqua-external-activity-attributes
- name: ExternalActivityTotals
  property_count: 7
  slug: eloqua-external-activity-totals
- name: ExternalAsset
  property_count: 17
  slug: eloqua-external-asset-rest20
- name: ExternalAssetType
  property_count: 18
  slug: eloqua-external-asset-type-rest20
- name: FieldList
  property_count: 5
  slug: eloqua-field-list
- name: Folder
  property_count: 12
  slug: eloqua-folder-rest10
- name: Folder
  property_count: 18
  slug: eloqua-folder-rest20
- name: FormActivities
  property_count: 9
  slug: eloqua-form-activities
- name: FormAsset
  property_count: 7
  slug: eloqua-form-asset
- name: FormData
  property_count: 10
  slug: eloqua-form-data-rest10
- name: FormData
  property_count: 11
  slug: eloqua-form-data-rest20
- name: FormData
  property_count: 4
  slug: eloqua-form-data
- name: Form
  property_count: 21
  slug: eloqua-form-rest10
- name: Form
  property_count: 32
  slug: eloqua-form-rest20
- name: Form
  property_count: 13
  slug: eloqua-form
- name: FormSubmissionActivities
  property_count: 16
  slug: eloqua-form-submission-activities
- name: FormSubmission
  property_count: 12
  slug: eloqua-form-submission
- name: ImageFile
  property_count: 14
  slug: eloqua-image-file-rest10
- name: ImportDefinition
  property_count: 13
  slug: eloqua-import-definition
- name: ImportList
  property_count: 5
  slug: eloqua-import-list
- name: ImportPriority
  property_count: 7
  slug: eloqua-import-priority
- name: ImportRuleType
  property_count: 0
  slug: eloqua-import-rule-type
- name: Import
  property_count: 20
  slug: eloqua-import
- name: InvalidResponseMessage
  property_count: 19
  slug: eloqua-invalid-response-message-rest20
- name: Keyword
  property_count: 21
  slug: eloqua-keyword-rest20
- name: LandingPageActivities
  property_count: 10
  slug: eloqua-landing-page-activities
- name: LandingPageActivity
  property_count: 9
  slug: eloqua-landing-page-activity
- name: LandingPageAsset
  property_count: 8
  slug: eloqua-landing-page-asset
- name: LandingPage
  property_count: 27
  slug: eloqua-landing-page-rest10
- name: LandingPage
  property_count: 41
  slug: eloqua-landing-page-rest20
- name: LandingPage
  property_count: 13
  slug: eloqua-landing-page
- name: LandingPageVisit
  property_count: 12
  slug: eloqua-landing-page-visit
- name: LeadActivities
  property_count: 6
  slug: eloqua-lead-activities
- name: LookupTableEntry
  property_count: 5
  slug: eloqua-lookup-table-entry-rest20
- name: LookupTable
  property_count: 19
  slug: eloqua-lookup-table-rest20
- name: MarketingActivities
  property_count: 6
  slug: eloqua-marketing-activities
- name: Microsite
  property_count: 14
  slug: eloqua-microsite-rest10
- name: Minimal
  property_count: 16
  slug: eloqua-minimal-rest20
- name: OpportunityField
  property_count: 13
  slug: eloqua-opportunity-field
- name: OpportunityRevenue
  property_count: 6
  slug: eloqua-opportunity-revenue
- name: Opportunity
  property_count: 13
  slug: eloqua-opportunity
- name: OptionList
  property_count: 12
  slug: eloqua-option-list-rest10
- name: PhoneNumberSubscriptionDetails
  property_count: 6
  slug: eloqua-phone-number-subscription-details-rest20
- name: PhoneNumberSubscription
  property_count: 6
  slug: eloqua-phone-number-subscription-rest20
- name: PhoneNumberSubscriptionSearch
  property_count: 3
  slug: eloqua-phone-number-subscription-search-rest20
- name: Program
  property_count: 24
  slug: eloqua-program-rest20
- name: Program
  property_count: 11
  slug: eloqua-program
- name: QueryResultAccountGroup
  property_count: 5
  slug: eloqua-query-result-account-group-rest20
- name: QueryResultAccount
  property_count: 5
  slug: eloqua-query-result-account-rest10
- name: QueryResultAccount
  property_count: 4
  slug: eloqua-query-result-account
- name: QueryResultActivity
  property_count: 5
  slug: eloqua-query-result-activity-rest20
- name: QueryResultCampaignField
  property_count: 5
  slug: eloqua-query-result-campaign-field-rest20
- name: QueryResultCampaign
  property_count: 5
  slug: eloqua-query-result-campaign-rest20
- name: QueryResultCampaign
  property_count: 4
  slug: eloqua-query-result-campaign
- name: QueryResultContactField
  property_count: 5
  slug: eloqua-query-result-contact-field-rest10
- name: QueryResultContact
  property_count: 5
  slug: eloqua-query-result-contact-rest10
- name: QueryResultContact
  property_count: 4
  slug: eloqua-query-result-contact
- name: QueryResultContactSegment
  property_count: 4
  slug: eloqua-query-result-contact-segment
- name: QueryResultContentSection
  property_count: 5
  slug: eloqua-query-result-content-section-rest10
- name: QueryResultContractObject
  property_count: 5
  slug: eloqua-query-result-contract-object-rest20
- name: QueryResultCustomObjectData
  property_count: 5
  slug: eloqua-query-result-custom-object-data-rest10
- name: QueryResultCustomObjectData
  property_count: 5
  slug: eloqua-query-result-custom-object-data-rest20
- name: QueryResultCustomObject
  property_count: 5
  slug: eloqua-query-result-custom-object-rest10
- name: QueryResultCustomObject
  property_count: 5
  slug: eloqua-query-result-custom-object-rest20
- name: QueryResultCustomObject
  property_count: 4
  slug: eloqua-query-result-custom-object
- name: QueryResultDedupeRuleHandlerSet
  property_count: 5
  slug: eloqua-query-result-dedupe-rule-handler-set-rest20
- name: QueryResultDedupeRule
  property_count: 5
  slug: eloqua-query-result-dedupe-rule-rest20
- name: QueryResultEmail
  property_count: 5
  slug: eloqua-query-result-email-rest10
- name: QueryResultEmail
  property_count: 5
  slug: eloqua-query-result-email-rest20
- name: QueryResultEmail
  property_count: 4
  slug: eloqua-query-result-email
- name: QueryResultEventRegistrationData
  property_count: 5
  slug: eloqua-query-result-event-registration-data-rest20
- name: QueryResultEventRegistration
  property_count: 5
  slug: eloqua-query-result-event-registration-rest20
- name: QueryResultExternalAsset
  property_count: 5
  slug: eloqua-query-result-external-asset-rest20
- name: QueryResultExternalAssetType
  property_count: 5
  slug: eloqua-query-result-external-asset-type-rest20
- name: QueryResultFolder
  property_count: 5
  slug: eloqua-query-result-folder-rest10
- name: QueryResultFolder
  property_count: 5
  slug: eloqua-query-result-folder-rest20
- name: QueryResultFooter
  property_count: 5
  slug: eloqua-query-result-footer-rest10
- name: QueryResultForm
  property_count: 5
  slug: eloqua-query-result-form-rest10
- name: QueryResultForm
  property_count: 5
  slug: eloqua-query-result-form-rest20
- name: QueryResultForm
  property_count: 4
  slug: eloqua-query-result-form
- name: QueryResultFormSubmission
  property_count: 5
  slug: eloqua-query-result-form-submission-rest10
- name: QueryResultFormSubmission
  property_count: 5
  slug: eloqua-query-result-form-submission-rest20
- name: QueryResultGroup
  property_count: 5
  slug: eloqua-query-result-group-rest10
- name: QueryResultHeader
  property_count: 5
  slug: eloqua-query-result-header-rest10
- name: QueryResultImage
  property_count: 5
  slug: eloqua-query-result-image-rest10
- name: QueryResultInvalidResponseMessage
  property_count: 5
  slug: eloqua-query-result-invalid-response-message-rest20
- name: QueryResultKeyword
  property_count: 5
  slug: eloqua-query-result-keyword-rest20
- name: QueryResultLandingPage
  property_count: 5
  slug: eloqua-query-result-landing-page-rest10
- name: QueryResultLandingPage
  property_count: 5
  slug: eloqua-query-result-landing-page-rest20
- name: QueryResultLandingPage
  property_count: 4
  slug: eloqua-query-result-landing-page
- name: QueryResultList
  property_count: 5
  slug: eloqua-query-result-list-rest10
- name: QueryResultLookupTableEntry
  property_count: 5
  slug: eloqua-query-result-lookup-table-entry-rest20
- name: QueryResultLookupTable
  property_count: 5
  slug: eloqua-query-result-lookup-table-rest20
- name: QueryResultMicrosite
  property_count: 5
  slug: eloqua-query-result-microsite-rest10
- name: QueryResultOptionList
  property_count: 5
  slug: eloqua-query-result-option-list-rest10
- name: QueryResultProfileField
  property_count: 5
  slug: eloqua-query-result-profile-field-rest20
- name: QueryResultProgram
  property_count: 5
  slug: eloqua-query-result-program-rest20
- name: QueryResultProgram
  property_count: 4
  slug: eloqua-query-result-program
- name: QueryResultRuleMapping
  property_count: 5
  slug: eloqua-query-result-rule-mapping-rest20
- name: QueryResultRule
  property_count: 5
  slug: eloqua-query-result-rule-rest20
- name: QueryResultSecurityGroup
  property_count: 5
  slug: eloqua-query-result-security-group-rest20
- name: QueryResultSecurityGroupUser
  property_count: 5
  slug: eloqua-query-result-security-group-user-rest20
- name: QueryResultSegment
  property_count: 5
  slug: eloqua-query-result-segment-rest10
- name: QueryResultSegment
  property_count: 5
  slug: eloqua-query-result-segment-rest20
- name: QueryResultSenderCode
  property_count: 5
  slug: eloqua-query-result-sender-code-rest20
- name: QueryResultSms
  property_count: 5
  slug: eloqua-query-result-sms-rest20
- name: QueryResultUser
  property_count: 5
  slug: eloqua-query-result-user-rest10
- name: QueryResultUser
  property_count: 5
  slug: eloqua-query-result-user-rest20
- name: QueryResultVisitorViewData
  property_count: 5
  slug: eloqua-query-result-visitor-view-data-rest20
- name: Referrer
  property_count: 6
  slug: eloqua-referrer
- name: RuleType
  property_count: 0
  slug: eloqua-rule-type
- name: SecurityGroup
  property_count: 14
  slug: eloqua-security-group-rest20
- name: SecurityGroupUser
  property_count: 3
  slug: eloqua-security-group-user-rest20
- name: Segment
  property_count: 5
  slug: eloqua-segment
- name: Sms
  property_count: 25
  slug: eloqua-sms-rest20
- name: SpamUnsubscribesByEmail
  property_count: 10
  slug: eloqua-spam-unsubscribes-by-email
- name: SyncActionOperation
  property_count: 12
  slug: eloqua-sync-action-operation
- name: SyncAction
  property_count: 3
  slug: eloqua-sync-action
- name: SyncList
  property_count: 5
  slug: eloqua-sync-list
- name: SyncLogList
  property_count: 5
  slug: eloqua-sync-log-list
- name: Sync
  property_count: 7
  slug: eloqua-sync
- name: SyncStatusType
  property_count: 0
  slug: eloqua-sync-status-type
- name: UserEnabled
  property_count: 2
  slug: eloqua-user-enabled-rest20
- name: UserPassword
  property_count: 3
  slug: eloqua-user-password-rest20
- name: User
  property_count: 17
  slug: eloqua-user-rest10
- name: User
  property_count: 60
  slug: eloqua-user-rest20
- name: User
  property_count: 9
  slug: eloqua-user
- name: WebActivities
  property_count: 8
  slug: eloqua-web-activities
- name: WebPage
  property_count: 5
  slug: eloqua-web-page
jsonld:
- class_count: 0
  name: Eloqua Context
  property_count: 10
  slug: eloqua-context
layout: provider
modified: '2026-08-21'
name: Oracle Eloqua
nav: Providers
network: true
overview: 'Oracle Eloqua publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 158 APIs, including Account Exports API, Account Fields API, Account Imports API, and 155 more. Tagged areas include CRM, Email Marketing, Lead Management, Marketing Automation, and Campaign Management.


  The Oracle Eloqua catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Oracle Eloqua''s developer surface includes pricing, documentation, signup flow, authentication, getting-started guide, support, API reference, and 35 more developer resources.'
plans:
- name: Oracle Eloqua Plans Pricing
  plan_count: 0
  slug: eloqua-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: Oracle Eloqua Rate Limits
  slug: eloqua-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Oracle Eloqua — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: eloqua-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Oracle Eloqua API Rules
  rule_count: 64
  severity_counts:
    error: 46
    hint: 0
    info: 7
    warn: 11
  slug: eloqua-rules
scopes:
- name: Oracle Eloqua Scopes
  scope_count: 1
  slug: eloqua-scopes
  summary_line: 1 scope · authorizationCode/implicit/password
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.04
  coverage:
    artifact_dirs: 40
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 56.4
    discoverability: 71.4
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 13.9
      derived: 0
      marker_coverage: 86.1
      total: 158
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eloqua/eloqua-2026-06-20T180617.png
security:
- kind: authentication
  name: Oracle Eloqua Authentication
  slug: eloqua-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Oracle Eloqua Domain Security
  slug: eloqua-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: eloqua-bulk-contact-export
  slug: eloqua-bulk-contact-export
  url: https://artifacts.apis.io/eloqua/skills/eloqua-bulk-contact-export.md
- name: eloqua-bulk-contact-import
  slug: eloqua-bulk-contact-import
  url: https://artifacts.apis.io/eloqua/skills/eloqua-bulk-contact-import.md
- name: eloqua-campaign-and-email-authoring
  slug: eloqua-campaign-and-email-authoring
  url: https://artifacts.apis.io/eloqua/skills/eloqua-campaign-and-email-authoring.md
slug: eloqua
tags:
- CRM
- Email Marketing
- Lead Management
- Marketing Automation
- Campaign Management
- Bulk Data
- Landing Pages
- Forms
- Reporting
- B2B Marketing
website: https://www.oracle.com/cx/marketing/automation/
---
