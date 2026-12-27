---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - docs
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 0
  name: Lawmatics Agentic Access
  operation_count: 177
  slug: lawmatics-agentic-access
  summary_line: 177 operations · 87 acting
api_count: 1
apis:
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: An Address belongs to a Firm, a Contact, or Company.
  name: Lawmatics Addresses API
  phrasing_intents:
  - id: getAddress
    intent: Get an address
    question: Can I look up one address by its ID?
  - id: updateAddress
    intent: Update an address
    question: Can I change the details of an address?
  - id: deleteAddress
    intent: Delete an address
    question: Can I delete an address?
  - id: getAddresses
    intent: List addresses
    question: Which addresses exist in Lawmatics?
  - id: createAddress
    intent: Create an address
    question: How do I add a new address for a contact or company?
  phrasing_ops: 5
  slug: lawmatics-addresses-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Collections API from Lawmatics — 4 operation(s) for collections.
  name: Lawmatics Collections API
  phrasing_intents:
  - id: getCollections
    intent: List record collections
    question: What record collections exist in my account?
  - id: createCollection
    intent: Create a record collection
    question: How do I group contacts into a collection?
  - id: getCollection
    intent: Get a record collection
    question: What custom fields does a collection have?
  - id: updateCollection
    intent: Update a record collection's custom fields
    question: Can I change the custom fields on an existing collection?
  - id: deleteCollection
    intent: Delete a record collection
    question: How do I remove a collection I no longer use?
  - id: getCollectionItems
    intent: List items in record collections
    question: Which contacts are in my collections?
  - id: createCollectionItem
    intent: Add a contact or matter to a collection
    question: How do I add a contact or matter record to a collection?
  - id: getCollectionItem
    intent: Get a collection item
    question: What custom field values does a collection item have?
  phrasing_ops: 10
  slug: lawmatics-collections-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Companies API from Lawmatics — 5 operation(s) for companies.
  name: Lawmatics Companies API
  phrasing_intents:
  - id: findCompanyByPhoneNumber
    intent: Find a company by phone number
    question: How do I find a company when I only have its phone number?
  - id: findCompanyByEmailAddress
    intent: Find a company by email address
    question: Can I find a company from its email address?
  - id: findCompanyByName
    intent: Find a company by name
    question: How do I find a company when I only know its name?
  - id: getCompany
    intent: Get a company
    question: What details are stored for one company?
  - id: updateCompany
    intent: Update a company
    question: How do I change a company's details?
  - id: deleteCompany
    intent: Delete a company
    question: How do I permanently remove a company?
  - id: getCompanies
    intent: List all companies
    question: Which companies are in my Lawmatics account?
  - id: createCompany
    intent: Create a company
    question: How do I add a new company?
  phrasing_ops: 8
  slug: lawmatics-companies-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: 'A Contact can be thought of as a collection of data about a "Person". A Contact record is the base for all Contactables (Matters, Clients, and Companies). Since Contact data reflects a person, and is '
  name: Lawmatics Contacts API
  phrasing_intents:
  - id: findContactByPhoneNumber
    intent: Find a contact by phone number
    question: How do I find a client contact when I only have their phone number?
  - id: findContactByEmailAddress
    intent: Find a contact by email address
    question: How do I find a contact using their email address?
  - id: findContactByName
    intent: Find a contact by name
    question: How do I find a contact when I only know their first or full name?
  - id: getCustomContactType
    intent: Get a custom contact type
    question: What are the fields defined on a custom contact type?
  - id: deleteCustomContactType
    intent: Delete a custom contact type
    question: How do I remove a custom contact type I no longer use?
  - id: getCustomContactTypes
    intent: List custom contact types
    question: What custom contact types are defined in my Lawmatics account?
  - id: createCustomContactType
    intent: Create a custom contact type
    question: How do I add a new custom contact type for a client type?
  - id: updateCustomContactType
    intent: Update a custom contact type
    question: How do I rename or change the fields of an existing custom contact type?
  phrasing_ops: 13
  slug: lawmatics-contacts-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Custom Emails API from Lawmatics — 2 operation(s) for custom emails.
  name: Lawmatics Custom Emails API
  phrasing_intents:
  - id: getCustomEmail
    intent: Get a custom email and its stats
    question: How many times has a custom email been opened?
  - id: getCustomEmails
    intent: List all custom emails
    question: Which custom emails have I saved?
  phrasing_ops: 2
  slug: lawmatics-custom-emails-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Custom Fields API from Lawmatics — 2 operation(s) for custom fields.
  name: Lawmatics Custom Fields API
  phrasing_intents:
  - id: getCustomField
    intent: Get a custom field
    question: What type and visibility does a custom field have?
  - id: updateCustomField
    intent: Update a custom field
    question: How do I change the type or visibility of an existing custom field?
  - id: deleteCustomField
    intent: Delete a custom field
    question: Can I remove a custom field I no longer use?
  - id: getCustomFields
    intent: List custom fields
    question: Which custom fields exist in my Lawmatics account?
  - id: createCustomField
    intent: Create a custom field
    question: How do I add a custom field to matters or contacts?
  phrasing_ops: 5
  slug: lawmatics-custom-fields-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: 'NOTE: Field IDs for fields that are not considered "Standard", such as General fields, and Custom fields, are referred to by special long-form uuids that are enumerated on the API details page of the '
  name: Lawmatics Custom Forms API
  phrasing_intents:
  - id: getCustomForm
    intent: Get a custom form's metadata
    question: How do I get the metadata for a custom form so I can render it myself?
  - id: getCustomForms
    intent: List all custom forms
    question: Which custom forms exist in my Lawmatics account?
  - id: getCustomFormEntries
    intent: List entries for a custom form
    question: How do I see all the responses people have submitted to a custom form?
  - id: submitCustomFormEntryFormDataBody
    intent: Submit a custom form response
    question: How do I submit a completed custom form without an access token?
  phrasing_ops: 4
  slug: lawmatics-custom-forms-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: A Email Address is contact information that belongs to a Firm, Contact, or Company.
  name: Lawmatics Email Addresses API
  phrasing_intents:
  - id: getEmailAddress
    intent: Get an email address
    question: What is the email address on file for a contact?
  - id: updateEmailAddress
    intent: Update an email address
    question: How do I change an email address on file?
  - id: deleteEmailAddress
    intent: Delete an email address
    question: How do I remove an email address from a contact?
  - id: getEmailAddresses
    intent: List email addresses
    question: Which email addresses are on file for a contact?
  - id: createEmailAddress
    intent: Add an email address
    question: How do I add a new email address to a contact?
  phrasing_ops: 5
  slug: lawmatics-email-addresses-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Email Campaign Stats API from Lawmatics — 1 operation(s) for email campaign stats.
  name: Lawmatics Email Campaign Stats API
  phrasing_intents:
  - id: getEmailCampaignStats
    intent: Get statistics for an email campaign
    question: How do I see open and click stats for a specific email campaign?
  phrasing_ops: 1
  slug: lawmatics-email-campaign-stats-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Email Campaigns API from Lawmatics — 2 operation(s) for email campaigns.
  name: Lawmatics Email Campaigns API
  phrasing_intents:
  - id: getEmailCampaign
    intent: Get an email campaign
    question: How do I look up one email campaign by its id?
  - id: getEmailCampaigns
    intent: List email campaigns
    question: Which email campaigns exist in Lawmatics?
  phrasing_ops: 2
  slug: lawmatics-email-campaigns-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: These are Firm related Locations (for events) that can be configured in Firm settings.
  name: Lawmatics Event Locations API
  phrasing_intents:
  - id: getLocations
    intent: List firm locations
    question: Which office locations does my firm have in Lawmatics?
  phrasing_ops: 1
  slug: lawmatics-event-locations-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: Event Types define Event defaults, and can trigger automations, for common types of Events created in Lawmatics. Configuring Calendar Availability defaults is not currently supported by the API. Go to
  name: Lawmatics Event Types API
  phrasing_intents:
  - id: getEventType
    intent: Get an event type
    question: How long does a given event type last?
  - id: updateEventType
    intent: Update an event type
    question: Can I change the duration of an existing event type?
  - id: deleteEventType
    intent: Delete an event type
    question: Can I remove an event type?
  - id: getEventTypes
    intent: List event types
    question: What event types are available?
  - id: createEventType
    intent: Create an event type
    question: How do I add a new event type?
  phrasing_ops: 5
  slug: lawmatics-event-types-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: Events are also referred to in the app as "Appointments"
  name: Lawmatics Events (Appointments) API
  phrasing_intents:
  - id: getEvent
    intent: Get an appointment
    question: What are the details of a scheduled appointment?
  - id: updateEvent
    intent: Update an appointment
    question: Can I change the time or attendees of an appointment?
  - id: cancelEvent
    intent: Cancel an appointment
    question: How do I cancel a scheduled appointment?
  - id: getEvents
    intent: List appointments
    question: Which appointments are scheduled in my calendar?
  - id: createEvent
    intent: Schedule an appointment
    question: How do I schedule a new appointment with a client?
  phrasing_ops: 5
  slug: lawmatics-events-appointments-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Files API from Lawmatics — 3 operation(s) for files.
  name: Lawmatics Files API
  phrasing_intents:
  - id: getFile
    intent: Get a file's metadata
    question: What does a file's metadata include, like its name and folder?
  - id: updateFileMetadata
    intent: Update a file's metadata
    question: Can I move a file to a different folder?
  - id: deleteFile
    intent: Delete a file
    question: How do I delete a file?
  - id: getFiles
    intent: List file metadata across the firm
    question: Which files exist across my law firm in Lawmatics?
  - id: uploadFile
    intent: Upload a file to a firm, matter, contact or client
    question: How do I upload a file to a matter or client?
  - id: downloadFile
    intent: Download a file
    question: How do I download a file by ID?
  phrasing_ops: 6
  slug: lawmatics-files-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Folders API from Lawmatics — 2 operation(s) for folders.
  name: Lawmatics Folders API
  phrasing_intents:
  - id: getFolder
    intent: Get a folder's metadata
    question: What is the name and type of a specific folder?
  - id: updateFolder
    intent: Rename or move an existing folder
    question: How do I rename a matter or contact folder that already exists?
  - id: deleteFolder
    intent: Delete a folder
    question: How do I delete a folder?
  - id: getFolders
    intent: List all folders
    question: What folders exist in my account?
  - id: createFolder
    intent: Create a folder for a matter or contact
    question: How do I create a folder for a client matter?
  phrasing_ops: 5
  slug: lawmatics-folders-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: 'A Matter is a legal case, and the primary object in Lawmatics. NOTE: You may see Matters referenced as "Prospects" or "PNCs". This is for legacy reasons, and we are working to migrate away from these '
  name: Lawmatics Matters (Prospects) API
  phrasing_intents:
  - id: findMatterByPhoneNumber
    intent: Find a prospect matter by phone number
    question: Can I find a prospect matter by their phone number?
  - id: findMatterByEmailAddress
    intent: Find the matter tied to an email address
    question: Which matter is the contact with a given email address linked to?
  - id: findMatterByName
    intent: Find a prospect matter by name
    question: Can I find a prospect matter by first name only?
  - id: getInteraction
    intent: Get an interaction
    question: How do I read one interaction's details?
  - id: updateInteraction
    intent: Update an interaction
    question: Can I edit an interaction's notes or type?
  - id: deleteInteraction
    intent: Delete an interaction
    question: How do I remove an interaction?
  - id: getInteractions
    intent: List all interactions
    question: What interactions have been recorded across the firm?
  - id: createInteraction
    intent: Record a new interaction
    question: How do I log a phone call or meeting with a prospect?
  phrasing_ops: 40
  slug: lawmatics-matters-prospects-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Notes API from Lawmatics — 2 operation(s) for notes.
  name: Lawmatics Notes API
  phrasing_intents:
  - id: getNote
    intent: Get a note
    question: How do I read a note by its ID?
  - id: updateNote
    intent: Update a note
    question: How do I edit the text of a note?
  - id: deleteNote
    intent: Delete a note
    question: How do I delete a note?
  - id: getNotes
    intent: List notes
    question: Which notes exist in Lawmatics?
  - id: createNote
    intent: Create a note
    question: How do I add a note to a client record?
  phrasing_ops: 5
  slug: lawmatics-notes-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Payment Expenses API from Lawmatics — 2 operation(s) for payment expenses.
  name: Lawmatics Payment Expenses API
  phrasing_intents:
  - id: getExpenses
    intent: List time entry expenses
    question: How do I pull all the time entry expenses from Lawmatics?
  - id: createExpense
    intent: Record a time entry expense
    question: How do I log a time entry expense for a client?
  - id: getExpense
    intent: Get a time entry expense
    question: What are the details of one time entry expense?
  - id: updateExpense
    intent: Update a time entry expense
    question: How do I change the description of a time entry expense?
  - id: deleteExpense
    intent: Delete a time entry expense
    question: How do I remove a time entry expense?
  phrasing_ops: 5
  slug: lawmatics-payment-expenses-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Payment Invoices API from Lawmatics — 2 operation(s) for payment invoices.
  name: Lawmatics Payment Invoices API
  phrasing_intents:
  - id: getInvoice
    intent: Get one payment invoice
    question: How do I look up a single payment invoice by its ID?
  - id: getInvoices
    intent: List payment invoices
    question: Which payment invoices exist in my account?
  phrasing_ops: 2
  slug: lawmatics-payment-invoices-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Payment Time Entries API from Lawmatics — 2 operation(s) for payment time entries.
  name: Lawmatics Payment Time Entries API
  phrasing_intents:
  - id: getTimeEntries
    intent: List time entries
    question: How do I pull all the time entries logged in Lawmatics?
  - id: createTimeEntry
    intent: Log a time entry
    question: How do I record a lawyer's time spent on a client matter?
  - id: getTimeEntry
    intent: Get a time entry
    question: What duration and rate were recorded on one time entry?
  - id: updateTimeEntry
    intent: Update a time entry
    question: Can I mark an existing time entry as billable?
  - id: deleteTimeEntry
    intent: Delete a time entry
    question: How do I remove a time entry I logged by mistake?
  phrasing_ops: 5
  slug: lawmatics-payment-time-entries-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Payment Transactions API from Lawmatics — 2 operation(s) for payment transactions.
  name: Lawmatics Payment Transactions API
  phrasing_intents:
  - id: getTransaction
    intent: Get one payment transaction
    question: How do I look up a single payment transaction by ID?
  - id: getTransactions
    intent: List payment transactions
    question: Which payment transactions have been recorded?
  - id: createTransaction
    intent: Record a payment transaction
    question: How do I record a client payment as a transaction?
  phrasing_ops: 3
  slug: lawmatics-payment-transactions-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: A Phone Number is contact information that belongs to a Firm, Contact, or Company.
  name: Lawmatics Phone Numbers API
  phrasing_intents:
  - id: getPhoneNumber
    intent: Get a phone number
    question: What is the phone number record for a given ID?
  - id: updatePhoneNumber
    intent: Update a phone number
    question: How do I change the number on an existing phone number record?
  - id: deletePhoneNumber
    intent: Delete a phone number
    question: How do I remove a phone number record?
  - id: getPhoneNumbers
    intent: List phone numbers
    question: Which phone numbers are stored in Lawmatics?
  - id: createPhoneNumber
    intent: Add a phone number to a record
    question: How do I add a phone number to a contact or matter?
  phrasing_ops: 5
  slug: lawmatics-phone-numbers-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Tags API from Lawmatics — 4 operation(s) for tags.
  name: Lawmatics Tags API
  phrasing_intents:
  - id: getTag
    intent: Get a tag
    question: What title and color does a given tag have?
  - id: updateTag
    intent: Update a tag
    question: How do I change a tag's color?
  - id: deleteTag
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  - id: getTags
    intent: List tags
    question: What tags exist in Lawmatics?
  - id: createTag
    intent: Create a tag
    question: How do I add a new tag to organize matters?
  - id: attachTag
    intent: Attach tags to an entity
    question: How do I tag a matter or contact with existing tags?
  - id: detachTag
    intent: Detach tags from an entity
    question: How do I remove tags from a matter?
  phrasing_ops: 7
  slug: lawmatics-tags-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Task Statuses API from Lawmatics — 2 operation(s) for task statuses.
  name: Lawmatics Task Statuses API
  phrasing_intents:
  - id: getTaskStatus
    intent: Get a task status
    question: What are the details of one task status?
  - id: updateTaskStatus
    intent: Update a task status
    question: How do I change the name of a task status?
  - id: deleteTaskStatus
    intent: Delete a task status
    question: How do I remove a task status?
  - id: getTaskStatuses
    intent: List task statuses
    question: What task statuses exist in my account?
  - id: createTaskStatus
    intent: Create a task status
    question: How do I add a new task status?
  phrasing_ops: 5
  slug: lawmatics-task-statuses-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Tasks API from Lawmatics — 6 operation(s) for tasks.
  name: Lawmatics Tasks API
  phrasing_intents:
  - id: getTask
    intent: Get a task
    question: What is the due date and assignees of a task?
  - id: updateTask
    intent: Update a task
    question: How do I mark a task done or change its due date?
  - id: deleteTask
    intent: Delete a task
    question: How do I remove a task I no longer need?
  - id: getTasks
    intent: List tasks
    question: Which tasks are assigned to me?
  - id: createTask
    intent: Create a task
    question: How do I create a follow-up task for a client?
  - id: getSubtask
    intent: Get a subtask
    question: What is the status of one subtask on a task?
  - id: updateSubtask
    intent: Update a subtask
    question: How do I mark a subtask done?
  - id: deleteSubtask
    intent: Delete a subtask
    question: How do I remove a subtask from a task?
  phrasing_ops: 15
  slug: lawmatics-tasks-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Timeline Activities API from Lawmatics — 2 operation(s) for timeline activities.
  name: Lawmatics Timeline Activities API
  phrasing_intents:
  - id: getActivity
    intent: Get a single activity
    question: What is recorded on a specific activity?
  - id: getActivities
    intent: List activities
    question: Which activities have been logged for a matter or contact?
  phrasing_ops: 2
  slug: lawmatics-timeline-activities-api
- baseURL: https://api.lawmatics.com
  baseurl_source: declared
  description: The Users API from Lawmatics — 3 operation(s) for users.
  name: Lawmatics Users API
  phrasing_intents:
  - id: getUser
    intent: Get a user by ID
    question: How do I look up a user's profile by their user ID?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's name or email in the firm?
  - id: deleteUser
    intent: Dissociate a user from the firm
    question: How do I remove a user from the firm so they can't log in?
  - id: getUsers
    intent: List all users in the firm
    question: Who are all the users in my law firm?
  - id: createUser
    intent: Create or assign a user to the firm
    question: How do I add a new person to the firm as a user?
  - id: getMe
    intent: Get the authenticated user
    question: Which user am I logged in as?
  phrasing_ops: 6
  slug: lawmatics-users-api
artifact_total: 43
asyncapis:
- description: ''
  name: Lawmatics Webhooks
  slug: lawmatics-webhooks
collections:
- collection_type: postman
  name: Lawmatics OAuth API v1.22.0
  slug: postman-lawmatics-oauth-api
common:
- group: other
  href: https://artifacts.apis.io/lawmatics/capabilities/lawmatics-capability-edges.yml
  title: Lawmatics Business Capability Map
  type: CapabilityMap
  url: capabilities/lawmatics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lawmatics/agentic-access/lawmatics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lawmatics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lawmatics/scopes/lawmatics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lawmatics-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lawmatics/authentication/lawmatics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lawmatics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lawmatics/security/lawmatics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawmatics-domain-security.yml
- group: build
  href: https://artifacts.apis.io/lawmatics/packages/lawmatics-packages.yml
  title: ''
  type: Packages
  url: packages/lawmatics-packages.yml
- group: agent
  href: https://artifacts.apis.io/lawmatics/llms/lawmatics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lawmatics-llms.txt
- group: other
  href: https://artifacts.apis.io/lawmatics/overlays/lawmatics-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lawmatics-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/lawmatics/conformance/lawmatics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lawmatics-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.lawmatics.com/security
- group: design
  href: https://artifacts.apis.io/lawmatics/lifecycle/lawmatics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lawmatics-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lawmatics/changelog/lawmatics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lawmatics-changelog.yml
- group: design
  href: https://artifacts.apis.io/lawmatics/conventions/lawmatics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lawmatics-conventions.yml
- group: design
  href: https://artifacts.apis.io/lawmatics/errors/lawmatics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lawmatics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lawmatics/data-model/lawmatics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lawmatics-data-model.yml
- group: design
  href: https://artifacts.apis.io/lawmatics/asyncapi/lawmatics-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lawmatics-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lawmatics/components/lawmatics-components.yml
  title: ''
  type: Components
  url: components/lawmatics-components.yml
- group: agent
  href: https://artifacts.apis.io/lawmatics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/lawmatics/postman/lawmatics-oauth-api.postman_collection.json
  title: ''
  type: Postman
  url: postman/lawmatics-oauth-api.postman_collection.json
- group: company
  title: ''
  type: Website
  url: https://www.lawmatics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lawmatics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lawmatics.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.lawmatics.com/en/articles/10699983-lawmatics-open-api
- group: operate
  title: ''
  type: Support
  url: https://help.lawmatics.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/boost-legal
- group: start
  title: ''
  type: Login
  url: https://app.lawmatics.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lawmatics.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lawmatics.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.lawmatics.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lawmatics.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lawmatics.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lawmatics
- group: other
  title: ''
  type: X
  url: https://x.com/lawmatics
- group: commercial
  href: https://artifacts.apis.io/lawmatics/plans/lawmatics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lawmatics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lawmatics/rate-limits/lawmatics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lawmatics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lawmatics/finops/lawmatics-finops.yml
  title: ''
  type: FinOps
  url: finops/lawmatics-finops.yml
- group: commercial
  href: https://artifacts.apis.io/lawmatics/terms/lawmatics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lawmatics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lawmatics/privacy/lawmatics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lawmatics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lawmatics/compliance/lawmatics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lawmatics-compliance.yml
- group: other
  href: https://artifacts.apis.io/lawmatics/eligibility/lawmatics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lawmatics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lawmatics/ai-preferences/lawmatics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lawmatics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lawmatics/data-license/lawmatics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lawmatics-data-license.yml
created: '2026-06-13'
description: Lawmatics is a legal CRM, client-intake and marketing-automation platform for law firms, from solo practices to multi-office firms. Its public developer surface is the Lawmatics OAuth API — a REST API of 177 operations across matters (called prospects in the API), contacts, companies, custom intake forms and form entries, custom fields, collections, pipelines, stages, practice areas, marketing sources and campaigns, events, tasks, notes, files, tags, users, time entries, expenses, invoices and transactions — plus a set of signed outbound webhooks. Access is OAuth 2.0 authorization code, gated on a Lawmatics support representative enabling developer settings on the account, and the resulting access token is non-expiring, unscoped and grants full CRUD over the firm.
finops:
- has_sources: true
  method: derived
  name: Lawmatics Finops
  primary_unit: ''
  service_category: ''
  slug: lawmatics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lawmatics.png
jsonld:
- class_count: 5
  name: Lawmatics Context
  property_count: 26
  slug: lawmatics-context
layout: provider
modified: '2026-08-13'
name: Lawmatics
nav: Providers
network: true
overview: 'Lawmatics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Addresses API, Collections API, Companies API, and 24 more. Tagged areas include Legal, CRM, Law Firms, Client Intake, and Marketing Automation.


  The Lawmatics catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lawmatics'' developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 35 more developer resources.'
plans:
- name: Lawmatics Plans Pricing
  plan_count: 3
  slug: lawmatics-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Lawmatics Rate Limits
  slug: lawmatics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Lawmatics API Rules
  rule_count: 68
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 7
  slug: lawmatics-rules
scopes:
- name: Lawmatics Scopes
  scope_count: 0
  slug: lawmatics-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.54
  coverage:
    artifact_dirs: 44
    catalog_earned: 72.5
    catalog_earned_first_party: 20.0
    catalog_gap: 42.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 33.0
    developer_ergonomics: 52.4
    discoverability: 66.1
    operational_transparency: 57.1
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 27
      marker_coverage: 100.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/lawmatics/lawmatics-2026-06-20T184337.png
security:
- kind: authentication
  name: Lawmatics Authentication
  slug: lawmatics-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Lawmatics Domain Security
  slug: lawmatics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Consume and verify Lawmatics outbound webhooks
  slug: lawmatics-consume-webhooks
  url: https://artifacts.apis.io/lawmatics/skills/lawmatics-consume-webhooks.md
- name: Intake a new lead as a Lawmatics matter
  slug: lawmatics-intake-new-matter
  url: https://artifacts.apis.io/lawmatics/skills/lawmatics-intake-new-matter.md
- name: Query and report on Lawmatics matters
  slug: lawmatics-search-and-report
  url: https://artifacts.apis.io/lawmatics/skills/lawmatics-search-and-report.md
- name: Record time, expenses and read billing on a Lawmatics matter
  slug: lawmatics-time-and-billing
  url: https://artifacts.apis.io/lawmatics/skills/lawmatics-time-and-billing.md
- name: Push a website form submission into Lawmatics
  slug: lawmatics-webform-to-matter
  url: https://artifacts.apis.io/lawmatics/skills/lawmatics-webform-to-matter.md
slug: lawmatics
tags:
- Legal
- CRM
- Law Firms
- Client Intake
- Marketing Automation
- Matter Management
- E-Signature
- Workflow Automation
- Legal Tech
- Time and Billing
- Webhook
- OAuth
- Authentication
website: https://www.lawmatics.com/
---
