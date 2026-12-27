---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 529
  human_in_the_loop: 10
  name: Conduyt Agentic Access
  operation_count: 933
  slug: conduyt-com-agentic-access
  summary_line: 933 operations · 529 acting · 10 human-in-the-loop
api_count: 3
apis:
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Account API from Conduyt — 2 operation(s) for account.
  name: Conduyt Account API
  phrasing_intents:
  - id: getAccountReadiness
    intent: Check whether my account is ready
    question: Is my Conduyt account ready to use?
  - id: postAccountCompanyName
    intent: Name the company on my account
    question: How do I name my workspace after signing up?
  phrasing_ops: 2
  slug: conduyt-com-account-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Account Exports API from Conduyt — 2 operation(s) for account exports.
  name: Conduyt Account Exports API
  phrasing_intents:
  - id: getAccountExportsIdFilesEntityDownload
    intent: Download a file from an account export
    question: How do I download a specific file from an account export?
  - id: getAccountExports
    intent: List account exports
    question: What account exports have been run?
  - id: postAccountExports
    intent: Export selected account entities
    question: How do I export specific entities from my account?
  phrasing_ops: 3
  slug: conduyt-com-account-exports-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Accounts API from Conduyt — 1 operation(s) for accounts.
  name: Conduyt Accounts API
  phrasing_intents:
  - id: postAccounts
    intent: Create or invoke an account
    question: How do I create a new account?
  - id: getAccounts
    intent: List accounts
    question: Which accounts exist in my Conduyt organization?
  phrasing_ops: 2
  slug: conduyt-com-accounts-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Activity feed and logging
  name: Conduyt Activities API
  phrasing_intents:
  - id: listActivities
    intent: List activities
    question: What activities have been logged for a contact?
  - id: createActivity
    intent: Log an activity
    question: How do I log a call or email in Conduyt?
  - id: getActivitiesId
    intent: Get an activity
    question: What details are stored on a specific activity?
  - id: getActivitiesAssignmentReasons
    intent: List why activities were assigned
    question: Why was a particular activity assigned to a user?
  phrasing_ops: 4
  slug: conduyt-com-activities-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Super-admin account management and impersonation
  name: Conduyt Admin API
  phrasing_intents:
  - id: adminListAccounts
    intent: List accounts (super-admin)
    question: How do I see all accounts in Conduyt?
  - id: adminToggleComp
    intent: Toggle comp (free) status for an account
    question: How do I make an account free?
  - id: adminImpersonate
    intent: Impersonate a user (super-admin)
    question: How do I act as a user?
  - id: adminStopImpersonate
    intent: Stop impersonating
    question: How do I stop impersonating a user?
  - id: adminCleanTestData
    intent: Clean test data from the system
    question: How do I wipe all test data?
  - id: adminCleanTestAccounts
    intent: Delete test accounts
    question: How do I delete test accounts?
  - id: adminListDeadLetteredExternalDeletions
    intent: List dead-lettered external deletions
    question: Which external deletions failed and are still retrying?
  - id: adminListRecoveryDeadLetters
    intent: List bookings whose side-effect recovery dead-lettered
    question: Which bookings failed to recover their side effects?
  phrasing_ops: 19
  slug: conduyt-com-admin-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: AI-powered features (chat, email compose, contact enrichment)
  name: Conduyt AI API
  phrasing_intents:
  - id: aiChat
    intent: Chat with the AI assistant
    question: How can I send a conversation to the AI assistant and get a reply?
  - id: aiComposeEmail
    intent: Compose an email with AI help
    question: Can AI draft a sales email to a contact with a specific tone?
  - id: aiImproveEmail
    intent: Rewrite an email for clarity
    question: Can AI rewrite an email to make it clearer?
  - id: aiImproveSms
    intent: Rewrite an SMS for deliverability
    question: Can AI rewrite an SMS text to improve deliverability?
  - id: aiSummarizeContact
    intent: Summarize a contact
    question: Can AI generate a summary of a contact's profile?
  - id: aiEnrichContact
    intent: Enrich a contact's data
    question: Can AI fill in missing data for a contact?
  - id: aiDealInsights
    intent: Get AI insights on a deal
    question: What does AI say about a deal I'm working on?
  - id: postAiConversationIntelligence
    intent: Run AI on a call recording
    question: Can AI analyze a phone call and generate insights?
  phrasing_ops: 19
  slug: conduyt-com-ai-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: API key management
  name: Conduyt API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I generated?
  - id: createApiKey
    intent: Generate a new API key
    question: How do I create an API key with limited scopes?
  - id: checkApiKey
    intent: Check the current API key
    question: What scopes and rate limit does my current API key have?
  - id: updateApiKey
    intent: Update an API key
    question: Can I change the scopes of an existing API key?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I permanently disable an API key?
  - id: getApiKeysId
    intent: Get an API key
    question: Can I look up one API key by its ID?
  phrasing_ops: 6
  slug: conduyt-com-api-keys-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Appointment scheduling
  name: Conduyt Appointments API
  phrasing_intents:
  - id: listAppointments
    intent: List appointments
    question: Which appointments are booked on a given calendar?
  - id: createAppointment
    intent: Create an appointment
    question: How do I schedule a meeting with a contact?
  - id: getAppointment
    intent: Get an appointment
    question: What are the details of one appointment?
  - id: updateAppointment
    intent: Update an appointment
    question: Can I reschedule an existing appointment?
  - id: deleteAppointment
    intent: Delete an appointment
    question: How do I cancel a scheduled appointment?
  - id: postAppointmentsIdOutcomeUndo
    intent: Undo an appointment outcome
    question: Can I undo the outcome I recorded on an appointment?
  - id: postAppointmentsIdOutcome
    intent: Record an appointment outcome
    question: How do I mark an appointment as completed or a no-show?
  phrasing_ops: 7
  slug: conduyt-com-appointments-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Authentication, registration, password management
  name: Conduyt Auth API
  phrasing_intents:
  - id: register
    intent: Create a new account
    question: How do I sign up a new user with an email and password?
  - id: startGoogleSignup
    intent: Start a Google one-click sign-up
    question: Can a user sign up with Google in one click?
  - id: startMicrosoftSignup
    intent: Start a Microsoft one-click sign-up
    question: Can a user sign up with Microsoft in one click?
  - id: login
    intent: Log in with email and password
    question: How do I authenticate a user with their email and password?
  - id: logout
    intent: Log out the current user
    question: How do I end the current user's session?
  - id: getMe
    intent: Get the current authenticated user
    question: Who am I logged in as?
  - id: changePassword
    intent: Change the current user's password
    question: How do I change my password?
  - id: forgotPassword
    intent: Request a password reset email
    question: How do I reset a forgotten password?
  phrasing_ops: 27
  slug: conduyt-com-auth-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Automation execution logs and step details
  name: Conduyt Automation Executions API
  phrasing_intents:
  - id: listAutomationExecutions
    intent: List automation execution logs
    question: Which automation runs have failed recently?
  - id: getAutomationExecution
    intent: Get an automation execution
    question: What happened in a specific automation run?
  - id: postAutomationExecutionsIdRecover
    intent: Recover a failed automation run
    question: Can I retry a failed automation execution?
  phrasing_ops: 3
  slug: conduyt-com-automation-executions-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Automation Folders API from Conduyt — 2 operation(s) for automation folders.
  name: Conduyt Automation Folders API
  phrasing_intents:
  - id: deleteAutomationFoldersId
    intent: Delete an automation folder
    question: How do I delete an automation folder?
  - id: patchAutomationFoldersId
    intent: Rename or recolor an automation folder
    question: How do I rename an existing automation folder?
  - id: getAutomationFolders
    intent: List automation folders
    question: What automation folders exist in my account?
  - id: postAutomationFolders
    intent: Create or invoke an automation folder
    question: How do I create a new automation folder?
  phrasing_ops: 4
  slug: conduyt-com-automation-folders-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Workflow automations (native + n8n), publishing, analytics
  name: Conduyt Automations API
  phrasing_intents:
  - id: listAutomations
    intent: List automations
    question: Which automations exist in my instance?
  - id: createAutomation
    intent: Create an automation workflow
    question: How do I create a new automation that runs when a contact is created?
  - id: getAutomation
    intent: Get an automation workflow
    question: How do I view the trigger and actions of one automation?
  - id: updateAutomation
    intent: Update an automation workflow
    question: How do I change the trigger event of an existing automation?
  - id: deleteAutomation
    intent: Delete an automation workflow
    question: How do I delete an automation I no longer use?
  - id: publishAutomation
    intent: Publish an automation's draft
    question: How do I publish the draft version of an automation so it starts running?
  - id: postAutomationsIdVersionsVersionIdRestore
    intent: Restore an automation version
    question: How do I roll back an automation to a previous version?
  - id: dryRunAutomation
    intent: Dry-run an automation without side effects
    question: How do I test an automation against a real contact without it running?
  phrasing_ops: 34
  slug: conduyt-com-automations-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Batch Operations API from Conduyt — 3 operation(s) for batch operations.
  name: Conduyt Batch Operations API
  phrasing_intents:
  - id: postBatchOperationsIdCancel
    intent: Cancel a batch operation
    question: How do I stop a batch operation that is still running?
  - id: getBatchOperationsId
    intent: Get a batch operation
    question: What is the status of a specific batch operation?
  - id: getBatchOperations
    intent: List batch operations
    question: Which batch operations have I run?
  - id: postBatchOperations
    intent: Run a batch operation
    question: How do I run a batch operation on a list of contacts?
  phrasing_ops: 4
  slug: conduyt-com-batch-operations-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Stripe billing, checkout, and subscription status
  name: Conduyt Billing API
  phrasing_intents:
  - id: createCheckoutSession
    intent: Start a Stripe checkout for a plan
    question: How do I send a customer to Stripe checkout to buy a plan?
  - id: createBillingPortal
    intent: Open the Stripe billing portal
    question: How does a customer manage their subscription and payment method?
  - id: getBillingStatus
    intent: Get the subscription status
    question: Is my subscription active or past due?
  - id: webhookStripeBilling
    intent: Handle Stripe billing webhooks
    question: How does the billing webhook react to subscription events?
  - id: deleteBillingAddons
    intent: Remove a billing addon
    question: How do I remove an addon from my subscription?
  - id: getBillingAddons
    intent: List billing addons
    question: What billing addons are available?
  - id: postBillingAddons
    intent: Buy a billing addon
    question: How do I buy an extra addon for my subscription?
  - id: patchBillingAddons
    intent: Change an addon quantity
    question: How do I increase the quantity of an addon on my subscription?
  phrasing_ops: 9
  slug: conduyt-com-billing-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Public booking pages (Calendly-style)
  name: Conduyt Booking Pages API
  phrasing_intents:
  - id: listBookingPages
    intent: List booking pages
    question: Which booking pages do I have set up?
  - id: createBookingPage
    intent: Create a booking page
    question: How do I create a booking page for a meeting?
  - id: getBookingPage
    intent: Get a booking page
    question: What are the settings of one booking page?
  - id: updateBookingPage
    intent: Update a booking page
    question: How do I change the duration of an existing booking page?
  - id: deleteBookingPage
    intent: Delete a booking page
    question: How do I delete a booking page?
  - id: getBookingPageAvailability
    intent: Check a booking page's availability
    question: Is a particular date available on my booking page?
  - id: getAvailability
    intent: Get my availability rules
    question: What are my current availability rules?
  - id: setAvailability
    intent: Set my availability rules
    question: How do I set my availability for the week?
  phrasing_ops: 17
  slug: conduyt-com-booking-pages-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Booking Routing Forms API from Conduyt — 2 operation(s) for booking routing forms.
  name: Conduyt Booking Routing Forms API
  phrasing_intents:
  - id: deleteBookingRoutingFormsId
    intent: Delete a booking routing form
    question: How do I delete a booking routing form?
  - id: getBookingRoutingFormsId
    intent: Get a booking routing form
    question: How do I read one booking routing form by ID?
  - id: patchBookingRoutingFormsId
    intent: Update a booking routing form
    question: How do I rename or deactivate a booking routing form?
  - id: getBookingRoutingForms
    intent: List booking routing forms
    question: Which booking routing forms are active?
  - id: postBookingRoutingForms
    intent: Create a booking routing form
    question: How do I create a new booking routing form?
  phrasing_ops: 5
  slug: conduyt-com-booking-routing-forms-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Bulk API from Conduyt — 3 operation(s) for bulk.
  name: Conduyt Bulk API
  phrasing_intents:
  - id: postBulkContactsDnc
    intent: Add many contacts to the Do Not Call list
    question: How do I bulk add contacts to the Do Not Call list?
  - id: postBulkContactsUntag
    intent: Remove a tag from many contacts
    question: How do I remove a tag from a batch of contacts?
  - id: postBulkContactsDeleteMatching
    intent: Delete contacts matching a filter
    question: How do I delete all contacts matching a filter?
  phrasing_ops: 3
  slug: conduyt-com-bulk-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Bulk update, delete, and tag contacts and deals
  name: Conduyt Bulk Operations API
  phrasing_intents:
  - id: getBulkStatus
    intent: Check the status of bulk operations
    question: How do I check whether my bulk operations have finished?
  - id: bulkDeleteContacts
    intent: Delete contacts in bulk
    question: How do I delete many contacts at once?
  - id: bulkEditContacts
    intent: Edit fields on many contacts at once
    question: How do I change the same field on a large batch of contacts?
  - id: bulkTagContacts
    intent: Add or remove tags on contacts in bulk
    question: How do I tag many contacts with the same tag at once?
  - id: bulkUpdateContacts
    intent: Update contact fields in bulk
    question: How do I update several contact fields in one request?
  - id: bulkEditDeals
    intent: Edit fields on many deals at once
    question: How do I change the same deal field across many deals?
  - id: bulkUpdateDeals
    intent: Update many deals with individual changes
    question: How do I update up to 100 deals in a single request?
  - id: getBulkOperationsUnified
    intent: List bulk operations across all objects
    question: Which bulk operations have run on my account?
  phrasing_ops: 8
  slug: conduyt-com-bulk-operations-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Calendar API from Conduyt — 1 operation(s) for calendar.
  name: Conduyt Calendar API
  phrasing_intents:
  - id: getCalendarHealth
    intent: Check calendar health
    question: Is the calendar service up and responding?
  phrasing_ops: 1
  slug: conduyt-com-calendar-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Google / Microsoft calendar sync
  name: Conduyt Calendar Connections API
  phrasing_intents:
  - id: connectGoogleCalendar
    intent: Connect a Google Calendar
    question: How do I connect my Google Calendar to Conduyt?
  - id: connectMicrosoftCalendar
    intent: Connect a Microsoft Calendar
    question: How do I link my Outlook or Microsoft 365 calendar?
  - id: listCalendarConnections
    intent: List connected calendars
    question: Which calendars are connected to my account?
  - id: getCalendarConnection
    intent: Get a connected calendar
    question: How do I look up one connected calendar by ID?
  - id: deleteCalendarConnection
    intent: Disconnect a calendar
    question: How do I unlink a calendar from my account?
  - id: listCalendarEvents
    intent: List synced calendar events
    question: What events are synced from my connected calendars?
  - id: createCalendarEvent
    intent: Create an event on a connected calendar
    question: How do I add an event to a connected calendar?
  - id: getCalendarEvent
    intent: Get a synced calendar event
    question: How do I look up one synced calendar event?
  phrasing_ops: 13
  slug: conduyt-com-calendar-connections-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Internal calendar and appointment management
  name: Conduyt Calendars API
  phrasing_intents:
  - id: listCalendars
    intent: List my internal calendars
    question: Which internal calendars do I have set up?
  - id: createCalendar
    intent: Create an internal calendar
    question: How do I create a new internal calendar?
  - id: getCalendar
    intent: Get an internal calendar
    question: What timezone and description does one of my calendars have?
  - id: updateCalendar
    intent: Update an internal calendar
    question: Can I rename or change the timezone of an existing calendar?
  - id: listCalendarAppointments
    intent: List appointments in a calendar
    question: What appointments are scheduled in a calendar?
  - id: createCalendarAppointment
    intent: Schedule an appointment in a calendar
    question: How do I book a meeting in one of my calendars?
  - id: getCalendarAppointment
    intent: Get an appointment in a calendar
    question: What are the details of a specific appointment?
  - id: updateCalendarAppointment
    intent: Update an appointment
    question: Can I reschedule an appointment or change its status?
  phrasing_ops: 9
  slug: conduyt-com-calendars-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Call Flows API from Conduyt — 14 operation(s) for call flows.
  name: Conduyt Call Flows API
  phrasing_intents:
  - id: postCallFlowsIdPublish
    intent: Publish a call flow
    question: How do I publish a call flow so it starts answering calls?
  - id: postCallFlowsIdSimulate
    intent: Simulate a call flow
    question: Can I test a call flow by simulating a call through it?
  - id: postCallFlowsIdUnpublish
    intent: Unpublish a call flow
    question: How do I stop a published call flow from answering calls?
  - id: getCallFlowsIdValidate
    intent: Validate a call flow
    question: Is my call flow valid before I publish it?
  - id: getCallFlowsIdWiring
    intent: Get a call flow's wiring
    question: What does the wiring of a call flow look like?
  - id: postCallFlowsIdWiring
    intent: Save a call flow's wiring
    question: How do I save the wiring of a call flow?
  - id: deleteCallFlowsId
    intent: Delete a call flow
    question: How do I delete a call flow I no longer use?
  - id: getCallFlowsId
    intent: Get a call flow
    question: What are the settings of a call flow?
  phrasing_ops: 21
  slug: conduyt-com-call-flows-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Call log management
  name: Conduyt Calls API
  phrasing_intents:
  - id: listCalls
    intent: List call records
    question: How do I see the inbound and outbound calls made on a line?
  - id: createCallRecord
    intent: Record a phone call
    question: How do I log a phone call from a contact's number?
  - id: getCall
    intent: Get a call record
    question: How do I look up one call by its ID?
  - id: updateCall
    intent: Update a call record
    question: How do I add notes to a call I already recorded?
  - id: linkCallToContact
    intent: Link a call to a contact
    question: How do I attach an unknown caller to a contact?
  - id: countUnknownCallers
    intent: Count unknown callers on a line
    question: How many unknown callers has a line received since a given time?
  - id: postCallsVoiceDrop
    intent: Play a voice drop to a contact
    question: How do I play a recorded message to a contact?
  - id: postCallsIdDiagnostics
    intent: Report call diagnostics
    question: How do I report a problem with a call?
  phrasing_ops: 8
  slug: conduyt-com-calls-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Internal team chat channels and messages
  name: Conduyt Chat API
  phrasing_intents:
  - id: listChatChannels
    intent: List chat channels
    question: Which chat channels exist in my workspace?
  - id: createChatChannel
    intent: Create a chat channel
    question: How do I create a new chat channel for a deal or contact?
  - id: listChatMessages
    intent: List messages in a chat channel
    question: What messages have been sent in a chat channel?
  - id: sendChatMessage
    intent: Send a message in a chat channel
    question: How do I post a message in a chat channel?
  - id: searchChatMessages
    intent: Search messages in a chat channel
    question: How do I search a chat channel's messages for a keyword?
  - id: getChatMessage
    intent: Get a chat message
    question: How do I read one message from a chat channel?
  - id: editChatMessage
    intent: Edit a chat message
    question: How do I edit a message I sent in a chat channel?
  - id: deleteChatMessage
    intent: Delete a chat message
    question: How do I delete a message from a chat channel?
  phrasing_ops: 60
  slug: conduyt-com-chat-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Company (organization) management
  name: Conduyt Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: Which companies are in a particular lifecycle stage?
  - id: createCompany
    intent: Create a company
    question: How do I add a new company to the CRM?
  - id: getCompany
    intent: Get a company
    question: What details are stored for one company?
  - id: updateCompany
    intent: Update a company
    question: How do I change a company's website or phone number?
  - id: deleteCompany
    intent: Soft-delete a company
    question: How do I delete a company without permanently removing it?
  - id: getCompaniesIdIntelligence
    intent: Get a company's intelligence
    question: What intelligence is available for a company?
  - id: deleteCompaniesIdTagsTagId
    intent: Remove a tag from a company
    question: How do I remove a single tag from a company?
  - id: deleteCompaniesIdTags
    intent: Remove several tags from a company
    question: How do I remove a set of tags from a company?
  phrasing_ops: 17
  slug: conduyt-com-companies-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Confirm API from Conduyt — 1 operation(s) for confirm.
  name: Conduyt Confirm API
  phrasing_intents:
  - id: postConfirm
    intent: Confirm a Conduit action
    question: How do I confirm an action through Conduit?
  - id: putConfirm
    intent: Confirm a resource
    question: How do I confirm a resource I already created?
  phrasing_ops: 2
  slug: conduyt-com-confirm-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Contact management, tagging, scoring, import/export, merge, duplicates
  name: Conduyt Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: How do I find contacts with a particular email or phone number?
  - id: createContact
    intent: Create a contact
    question: How do I add a new person to my contact list?
  - id: getContactsCount
    intent: Count contacts matching a filter
    question: How many contacts match a given search?
  - id: getContact
    intent: Get a contact
    question: What are the details of one contact?
  - id: updateContact
    intent: Update a contact
    question: How do I change a contact's phone number?
  - id: deleteContact
    intent: Soft-delete a contact
    question: How do I remove a contact from my list?
  - id: addContactTag
    intent: Add tags to a contact
    question: How do I tag a contact with several tags at once?
  - id: deleteContactsIdTags
    intent: Remove several tags from a contact
    question: How do I clear all tags from a contact?
  phrasing_ops: 41
  slug: conduyt-com-contacts-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Threaded conversation view per contact
  name: Conduyt Conversations API
  phrasing_intents:
  - id: listConversations
    intent: List conversation threads
    question: Which conversation threads exist in Conduyt?
  - id: getConversation
    intent: Get a conversation thread
    question: What messages are in a conversation with a contact?
  - id: patchConversationsContactId
    intent: Update a conversation by contact
    question: How do I update the conversation belonging to a particular contact?
  - id: getConversationsContactIdCompliance
    intent: Get a contact's conversation compliance
    question: Is a contact's conversation thread compliant?
  - id: postConversationsContactIdCompliance
    intent: Opt a contact out of conversation compliance
    question: Can I opt a contact out of conversation compliance?
  - id: getConversationsContactIdState
    intent: Get a conversation thread's state
    question: What state is a conversation thread in?
  - id: patchConversationsContactIdState
    intent: Update a conversation thread's state
    question: Can I change a conversation's owner or priority?
  - id: getConversationsExport
    intent: Export conversation threads
    question: Can I export conversation threads for a channel?
  phrasing_ops: 11
  slug: conduyt-com-conversations-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Custom field definitions for contacts and deals
  name: Conduyt Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom field definitions
    question: Which custom fields are defined for contacts and deals?
  - id: createCustomField
    intent: Create a custom field definition
    question: How do I add a custom field to contacts or deals?
  - id: updateCustomField
    intent: Update a custom field definition
    question: Can I rename a custom field or change its section?
  - id: deleteCustomField
    intent: Delete a custom field definition
    question: How do I delete a custom field?
  - id: getCustomFieldsId
    intent: Get a custom field definition
    question: What type and options does a specific custom field have?
  - id: getCustomFieldsIdHistory
    intent: Get a custom field's change history
    question: Who changed a custom field and when?
  - id: getCustomFieldsIdImpact
    intent: Preview a custom field's impact
    question: What would happen if I deleted a custom field?
  - id: deleteCustomFieldsIdOptionsOptionId
    intent: Remove an option from a select field
    question: How do I remove a choice from a select custom field?
  phrasing_ops: 11
  slug: conduyt-com-custom-fields-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Dashboard summary metrics
  name: Conduyt Dashboard API
  phrasing_intents:
  - id: getDashboard
    intent: Get dashboard summary metrics
    question: What are my account's counts and totals right now?
  phrasing_ops: 1
  slug: conduyt-com-dashboard-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Dashboards API from Conduyt — 5 operation(s) for dashboards.
  name: Conduyt Dashboards API
  phrasing_intents:
  - id: postDashboardsIdRun
    intent: Run a saved dashboard
    question: How do I run a saved dashboard with filters?
  - id: deleteDashboardsIdTilesTileId
    intent: Remove a dashboard tile
    question: How do I remove a tile from a dashboard?
  - id: patchDashboardsIdTilesTileId
    intent: Update a dashboard tile
    question: How do I change the size or style of a dashboard tile?
  - id: postDashboardsIdTiles
    intent: Add a tile to a dashboard
    question: How do I add a saved report as a tile on a dashboard?
  - id: deleteDashboardsId
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: getDashboardsId
    intent: Get a dashboard
    question: How do I view the tiles and filters on one dashboard?
  - id: patchDashboardsId
    intent: Update a dashboard
    question: How do I rename a dashboard or change its filters?
  - id: getDashboards
    intent: List dashboards
    question: Which dashboards do I have access to?
  phrasing_ops: 9
  slug: conduyt-com-dashboards-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Data Model API from Conduyt — 1 operation(s) for data model.
  name: Conduyt Data Model API
  phrasing_intents:
  - id: getDataModelQuality
    intent: List data model quality
    question: How is my data model performing in Conduyt?
  phrasing_ops: 1
  slug: conduyt-com-data-model-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Deal/opportunity management within pipelines
  name: Conduyt Deals API
  phrasing_intents:
  - id: listDeals
    intent: List deals on the pipeline
    question: Which deals are stale or need action on my pipeline?
  - id: createDeal
    intent: Create a deal in a pipeline stage
    question: How do I create a new deal in a pipeline stage?
  - id: getDeal
    intent: Get a deal by ID
    question: What are the details of one deal?
  - id: updateDeal
    intent: Update a deal
    question: How do I move a deal to another stage?
  - id: deleteDeal
    intent: Soft-delete a deal
    question: How do I delete a deal without losing its history?
  - id: getDealsIdActivities
    intent: List a deal's activities
    question: What activities have been logged against a deal?
  - id: deleteDealsIdContactsContactId
    intent: Remove a contact from a deal
    question: How do I remove a contact from a deal?
  - id: patchDealsIdContactsContactId
    intent: Change a contact's role on a deal
    question: How do I change a contact's role on a deal?
  phrasing_ops: 34
  slug: conduyt-com-deals-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Click-to-call dialer via Twilio
  name: Conduyt Dialer API
  phrasing_intents:
  - id: getDialerToken
    intent: Get a browser token for click-to-call
    question: How do I get a browser token for click-to-call?
  - id: initiateCall
    intent: Dial a number from the dialer
    question: How do I dial a number from the dialer?
  - id: getDialerHistory
    intent: List recent dialer call history
    question: What calls have been made recently?
  - id: getDialerAgentsStatus
    intent: List dialer agent status
    question: Which dialer agents are online?
  - id: postDialerCallIdAiDisposition
    intent: Set an AI disposition on a call
    question: Can I set an AI disposition on a call?
  - id: postDialerCallIdHangup
    intent: Hang up a dialer call
    question: How do I hang up a call from the dialer?
  - id: postDialerCallIdHold
    intent: Hold or release a dialer call
    question: How do I put a dialer call on hold?
  - id: getDialerCallIdMedia
    intent: Get a dialer call's media
    question: Can I download the recording of a dialer call?
  phrasing_ops: 54
  slug: conduyt-com-dialer-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Dnc API from Conduyt — 3 operation(s) for dnc.
  name: Conduyt Dnc API
  phrasing_intents:
  - id: deleteDncId
    intent: Remove a number from the Do Not Call list
    question: How do I take a phone number off the Do Not Call list?
  - id: postDncImport
    intent: Import a batch of Do Not Call numbers
    question: How do I bulk add phone numbers to the Do Not Call list?
  - id: getDnc
    intent: List Do Not Call numbers
    question: Which phone numbers are on the Do Not Call list?
  - id: postDnc
    intent: Add a number to the Do Not Call list
    question: How do I add a phone number to the Do Not Call list?
  phrasing_ops: 4
  slug: conduyt-com-dnc-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Proposal and contract templates with merge fields
  name: Conduyt Document Templates API
  phrasing_intents:
  - id: listDocumentTemplates
    intent: List document templates
    question: Which document templates do I have in Conduyt?
  - id: createDocumentTemplate
    intent: Create a document template
    question: How do I add a new reusable document template?
  - id: getDocumentTemplate
    intent: Get a document template
    question: What HTML does a specific document template use?
  - id: updateDocumentTemplate
    intent: Update a document template
    question: Can I change the HTML of an existing template?
  - id: deleteDocumentTemplate
    intent: Delete a document template
    question: How do I delete a document template?
  phrasing_ops: 5
  slug: conduyt-com-document-templates-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: SMS drip campaign engine
  name: Conduyt Drip Campaigns API
  phrasing_intents:
  - id: listDripCampaigns
    intent: List SMS drip campaigns
    question: Which SMS drip campaigns are set up for my contacts?
  - id: createDripCampaign
    intent: Create an SMS drip campaign
    question: How do I set up a drip campaign that sends SMS messages over several days?
  - id: updateDripCampaign
    intent: Update a drip campaign
    question: Can I change the send hours of an existing drip campaign?
  - id: deleteDripCampaign
    intent: Delete a drip campaign
    question: How do I delete a drip campaign I no longer use?
  - id: getDripCampaignsId
    intent: Get a drip campaign
    question: What are the settings of one drip campaign?
  - id: seedDripCampaigns
    intent: Create default drip campaigns
    question: How do I set up the default drip campaigns for my account?
  - id: listDripEnrollments
    intent: List drip enrollments
    question: Which contacts are enrolled in a drip campaign?
  phrasing_ops: 7
  slug: conduyt-com-drip-campaigns-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Drip Enrollments API from Conduyt — 5 operation(s) for drip enrollments.
  name: Conduyt Drip Enrollments API
  phrasing_intents:
  - id: getDripEnrollmentsIdTimeline
    intent: Get the timeline of a drip enrollment
    question: What has happened to a drip enrollment over time?
  - id: postDripEnrollmentsBatchPause
    intent: Pause drip enrollments in bulk
    question: Can I pause several drip enrollments at once?
  - id: postDripEnrollmentsBatchResume
    intent: Resume drip enrollments in bulk
    question: Can I resume a batch of drip enrollments?
  - id: postDripEnrollmentsBatchStop
    intent: Stop drip enrollments in bulk
    question: Can I stop several drip enrollments at once?
  - id: postDripEnrollmentsIdCancelBarrier
    intent: Cancel a drip enrollment barrier
    question: Can I remove a barrier from a drip enrollment?
  phrasing_ops: 5
  slug: conduyt-com-drip-enrollments-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Drip Tracks API from Conduyt — 3 operation(s) for drip tracks.
  name: Conduyt Drip Tracks API
  phrasing_intents:
  - id: deleteDripTracksId
    intent: Delete a drip track
    question: How do I delete a drip track?
  - id: getDripTracksId
    intent: Get a drip track
    question: How do I look up one drip track by id?
  - id: patchDripTracksId
    intent: Update a drip track
    question: How do I rename an existing drip track?
  - id: postDripTracksImportSteps
    intent: Import drip track steps
    question: How do I bulk import drip track steps from a list?
  - id: getDripTracks
    intent: List drip tracks
    question: Which drip tracks are configured in my account?
  - id: postDripTracks
    intent: Create a drip track
    question: How do I create a drip track with a set of steps?
  phrasing_ops: 6
  slug: conduyt-com-drip-tracks-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Send individual and bulk emails
  name: Conduyt Email API
  phrasing_intents:
  - id: sendEmail
    intent: Send an email to a contact
    question: How do I send an email to a contact through my Resend domain?
  - id: sendBulkEmail
    intent: Send the same email to many contacts
    question: Can I send one email to a whole list of contacts at once?
  - id: listEmails
    intent: List email messages
    question: What emails have been sent from my account?
  - id: postEmailOptOutListResubscribe
    intent: Resubscribe an address from the opt-out list
    question: How do I resubscribe someone who opted out of emails?
  - id: getEmailOptOutList
    intent: List addresses on the opt-out list
    question: Which email addresses are on the opt-out list?
  - id: postEmailOptOutList
    intent: Add an address to the opt-out list
    question: How do I add an address to the opt-out list?
  - id: postEmailOptOutListCheck
    intent: Check whether an address is on the opt-out list
    question: Is a particular email address on the opt-out list?
  phrasing_ops: 7
  slug: conduyt-com-email-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Custom email domain verification (Resend)
  name: Conduyt Email Domains API
  phrasing_intents:
  - id: getEmailDomain
    intent: Get the email domain configuration
    question: What is my email domain configuration?
  - id: addEmailDomain
    intent: Add a custom email domain
    question: How do I add a custom email domain so I can send from it?
  - id: updateEmailDomain
    intent: Update an email domain's settings
    question: Can I change the from address on an existing email domain?
  - id: removeEmailDomain
    intent: Remove an email domain
    question: How do I remove a custom email domain?
  - id: verifyEmailDomain
    intent: Verify an email domain's DNS
    question: How do I verify that my custom email domain's DNS is set up correctly?
  - id: getEmailDomainsStatus
    intent: List email domain statuses
    question: Which of my email domains are verified and which are pending?
  - id: postEmailDomainsReplyCaptureVerify
    intent: Verify reply capture for email domains
    question: How do I verify reply capture for my email domains?
  - id: deleteEmailDomainsReplyCapture
    intent: Disable reply capture for email domains
    question: How do I turn off reply capture for my email domains?
  phrasing_ops: 10
  slug: conduyt-com-email-domains-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Multi-step email sequences with enrollment
  name: Conduyt Email Sequences API
  phrasing_intents:
  - id: listEmailSequences
    intent: List email and SMS sequences
    question: Which email and SMS sequences are set up in Conduyt?
  - id: createEmailSequence
    intent: Create an email or SMS sequence
    question: How do I send a series of saved email templates to contacts over days?
  - id: getEmailSequence
    intent: Get an email sequence
    question: What steps and settings does a particular email sequence have?
  - id: updateEmailSequence
    intent: Turn a sequence on/off or archive it
    question: How do I pause an email sequence without deleting it?
  - id: enrollInSequence
    intent: Enroll contacts in a sequence
    question: How do I add contacts to an email or SMS sequence?
  - id: unenrollFromSequence
    intent: Remove a contact from a sequence
    question: How do I stop one contact from receiving a sequence?
  - id: listSequenceEnrollments
    intent: List who is enrolled in a sequence
    question: Which contacts are currently enrolled in a sequence?
  - id: getSequenceStats
    intent: Get performance stats for a sequence
    question: How is a sequence performing in terms of opens and replies?
  phrasing_ops: 8
  slug: conduyt-com-email-sequences-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Email Signature API from Conduyt — 2 operation(s) for email signature.
  name: Conduyt Email Signature API
  phrasing_intents:
  - id: getMyEmailSignature
    intent: Get my email signature
    question: What does my saved email signature look like?
  - id: putMyEmailSignature
    intent: Save my email signature
    question: How do I save a custom email signature?
  - id: listEmailSignatureDesigns
    intent: List email signature designs
    question: What email signature designs are available?
  phrasing_ops: 3
  slug: conduyt-com-email-signature-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Reusable email/SMS templates
  name: Conduyt Email Templates API
  phrasing_intents:
  - id: listEmailTemplates
    intent: List email templates
    question: Which email templates are available for a given channel?
  - id: createEmailTemplate
    intent: Save an email template
    question: Can I save a new email template for my communication builder?
  - id: getEmailTemplate
    intent: Get an email template by ID
    question: How do I fetch one email template by its ID?
  - id: updateEmailTemplate
    intent: Update an email template
    question: How do I change the subject or body of an existing email template?
  - id: deleteEmailTemplate
    intent: Delete an email template
    question: How do I delete an email template?
  - id: testSendEmailTemplate
    intent: Send a test email from a template
    question: How do I preview a template by sending a test email?
  phrasing_ops: 6
  slug: conduyt-com-email-templates-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Emails API from Conduyt — 5 operation(s) for emails.
  name: Conduyt Emails API
  phrasing_intents:
  - id: getEmailsHealth
    intent: Check the email sequences health
    question: Is the email sequences service up and responding?
  - id: postEmailsSequencesIdPreflight
    intent: Preview an email sequence send
    question: Can I dry-run an email sequence to see who would get it without sending?
  - id: getEmailsTemplatesIdUsage
    intent: Count how often an email template is used
    question: How many times has a given email template been used?
  - id: postEmailsSequencesIdPickFromList
    intent: Send an email sequence to a smart list
    question: Can I send an email sequence to a smart list of contacts?
  - id: getEmailsSequencesSenders
    intent: List email sequence senders
    question: Which email addresses can send email sequences?
  phrasing_ops: 5
  slug: conduyt-com-emails-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Errors API from Conduyt — 1 operation(s) for errors.
  name: Conduyt Errors API
  phrasing_intents:
  - id: postErrorsLog
    intent: Log an error
    question: How do I send an error log from my app?
  phrasing_ops: 1
  slug: conduyt-com-errors-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Feature Interest API from Conduyt — 1 operation(s) for feature interest.
  name: Conduyt Feature Interest API
  phrasing_intents:
  - id: postFeatureInterest
    intent: Record interest in a feature
    question: How do I tell Conduyt I'm interested in a feature?
  phrasing_ops: 1
  slug: conduyt-com-feature-interest-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: File uploads and attachments
  name: Conduyt Files API
  phrasing_intents:
  - id: listFiles
    intent: List file attachments on an entity
    question: Which files are attached to a customer or case?
  - id: createFileRecord
    intent: Record a file attachment
    question: How do I record a file attachment on an entity?
  - id: deleteFile
    intent: Delete a file attachment
    question: Can I remove a file attachment from an entity?
  - id: uploadFile
    intent: Upload a file for an entity
    question: How do I upload a file to attach to an entity?
  - id: getFilesIdDownload
    intent: Download a file attachment
    question: Can I download a file attachment I recorded?
  - id: postFilesUploadFinalize
    intent: Finalize an uploaded file
    question: How do I finalize an uploaded file so it's usable?
  - id: postFilesUploadIntent
    intent: Request a file upload intent
    question: How do I get a signed upload URL for a file?
  phrasing_ops: 7
  slug: conduyt-com-files-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Lead capture forms and submissions
  name: Conduyt Forms API
  phrasing_intents:
  - id: listForms
    intent: List forms
    question: Which forms have I created?
  - id: createForm
    intent: Create a form
    question: How do I create a new form with fields?
  - id: getForm
    intent: Get a form
    question: What fields and settings does a given form have?
  - id: updateForm
    intent: Update a form
    question: How do I change the fields or redirect URL of an existing form?
  - id: deleteForm
    intent: Archive a form
    question: How do I archive a form I no longer need?
  - id: listFormSubmissions
    intent: List a form's submissions
    question: What submissions have been sent to a form?
  - id: submitForm
    intent: Submit a form
    question: How do I submit a form from a website without logging in?
  - id: optionsFormsIdSubmit
    intent: Check form submission options
    question: What does a form accept when I submit it?
  phrasing_ops: 11
  slug: conduyt-com-forms-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Generated Documents API from Conduyt — 4 operation(s) for generated documents.
  name: Conduyt Generated Documents API
  phrasing_intents:
  - id: getGeneratedDocumentsIdDownload
    intent: Download a generated document
    question: How do I download a generated document by its ID?
  - id: postGeneratedDocumentsIdSend
    intent: Send a generated document to a recipient
    question: How do I email a generated document to a specific recipient?
  - id: deleteGeneratedDocumentsId
    intent: Delete a generated document
    question: How do I delete a generated document?
  - id: getGeneratedDocumentsId
    intent: Get a generated document
    question: What status and metadata does a generated document have?
  - id: patchGeneratedDocumentsId
    intent: Update a generated document
    question: How do I change the status of a generated document?
  - id: getGeneratedDocuments
    intent: List generated documents
    question: Which generated documents exist for a company or deal?
  - id: postGeneratedDocuments
    intent: Generate a document from a template
    question: How do I generate a document from a template for a contact and deal?
  phrasing_ops: 7
  slug: conduyt-com-generated-documents-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Groups API from Conduyt — 2 operation(s) for groups.
  name: Conduyt Groups API
  phrasing_intents:
  - id: deleteGroupsId
    intent: Delete a group
    question: How do I delete a group?
  - id: patchGroupsId
    intent: Update a group
    question: Can I rename a group?
  - id: getGroups
    intent: List groups
    question: Which groups exist in my account?
  - id: postGroups
    intent: Create a group
    question: How do I create a new group?
  phrasing_ops: 4
  slug: conduyt-com-groups-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Health API from Conduyt — 1 operation(s) for health.
  name: Conduyt Health API
  phrasing_intents:
  - id: getHealth
    intent: Check service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: conduyt-com-health-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Help API from Conduyt — 5 operation(s) for help.
  name: Conduyt Help API
  phrasing_intents:
  - id: getHelpGuidesSlugFeedback
    intent: Get feedback on a help guide
    question: What feedback have users left on a help guide?
  - id: postHelpGuidesSlugFeedback
    intent: Rate a help guide as helpful or not
    question: How do I tell Conduyt whether a help guide was helpful?
  - id: postHelpGuidesSlugOpen
    intent: Open a help guide
    question: How do I open a help guide for a user?
  - id: getHelpGuidesSlug
    intent: Get a help guide
    question: What does a specific help guide contain?
  - id: getHelpGuides
    intent: List help guides
    question: Which help guides are available?
  - id: postHelpSuggestions
    intent: Suggest help content
    question: How do I suggest new help content?
  phrasing_ops: 6
  slug: conduyt-com-help-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: CSV import jobs with mapping and deduplication
  name: Conduyt Imports API
  phrasing_intents:
  - id: listImports
    intent: List import jobs
    question: Which import jobs have run for a given object type?
  - id: createImport
    intent: Create an import job
    question: How do I import a CSV of contacts into a smart list?
  - id: uploadImportFile
    intent: Upload a file for import
    question: How do I upload a CSV file to use in an import?
  - id: getImport
    intent: Get an import job's status
    question: Has my import job finished processing?
  - id: processImport
    intent: Start processing an import job
    question: How do I kick off processing for an import job I already created?
  - id: getImportsIdDownload
    intent: Download an import job's results
    question: Where do I download the results of an import job?
  - id: getImportsIdIntegrity
    intent: Check an import job's integrity
    question: Did the imported contacts pass integrity checks?
  - id: getImportsIdLaunchMonitor
    intent: Monitor an import job's launch
    question: How do I watch the launch of an import job for failures?
  phrasing_ops: 25
  slug: conduyt-com-imports-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Third-party integrations (Zapier, etc.)
  name: Conduyt Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List active integrations
    question: Which integrations are connected to my account right now?
  - id: connectIntegration
    intent: Connect an integration
    question: How do I connect a new integration like Mailchimp or Zapier?
  - id: disconnectIntegration
    intent: Disconnect an integration
    question: How do I disconnect an integration I no longer use?
  - id: listFormIntakes
    intent: List WordPress form intake addresses
    question: What WordPress form webhook addresses have I created?
  - id: createFormIntake
    intent: Create a WordPress form intake address
    question: How do I get a webhook URL for a WordPress form?
  - id: getFormIntakeStatus
    intent: Check WordPress forms intake status
    question: Do I have any active WordPress forms intake addresses?
  - id: revokeFormIntake
    intent: Revoke a WordPress form intake address
    question: How do I stop a WordPress form webhook from working?
  - id: listZapierSubscriptions
    intent: List Zapier webhook subscriptions
    question: Which Zapier webhooks are subscribed to my account?
  phrasing_ops: 28
  slug: conduyt-com-integrations-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Invoice creation, sending, payments, PDF generation
  name: Conduyt Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have been issued to a particular contact?
  - id: createInvoice
    intent: Create an invoice
    question: How do I bill a customer for a deal with a list of line items?
  - id: getNextInvoiceNumber
    intent: Get the next invoice number
    question: What is the next auto-incremented invoice number?
  - id: getInvoice
    intent: Get an invoice
    question: How do I view one invoice by its ID?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change the due date or terms on an existing invoice?
  - id: deleteInvoice
    intent: Delete an invoice
    question: How do I delete an invoice I no longer need?
  - id: sendInvoice
    intent: Send an invoice by email
    question: How do I email an invoice to a customer?
  - id: voidInvoice
    intent: Void an invoice
    question: How do I void an invoice that was issued by mistake?
  phrasing_ops: 21
  slug: conduyt-com-invoices-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Knowledge API from Conduyt — 3 operation(s) for knowledge.
  name: Conduyt Knowledge API
  phrasing_intents:
  - id: postKnowledgeSourcesIdReindex
    intent: Reindex a knowledge source
    question: How do I force Conduyt to reindex a knowledge source?
  - id: deleteKnowledgeSourcesId
    intent: Delete a knowledge source
    question: How do I remove a knowledge source?
  - id: getKnowledgeSources
    intent: List knowledge sources
    question: Which knowledge sources exist?
  - id: postKnowledgeSources
    intent: Add a knowledge source
    question: How do I add a document to the knowledge base?
  phrasing_ops: 4
  slug: conduyt-com-knowledge-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Lead Pool API from Conduyt — 2 operation(s) for lead pool.
  name: Conduyt Lead Pool API
  phrasing_intents:
  - id: postLeadPoolContactIdPull
    intent: Pull a contact into the lead pool
    question: How do I add a contact to the lead pool?
  - id: getLeadPool
    intent: List the lead pool
    question: What contacts are in the lead pool?
  phrasing_ops: 2
  slug: conduyt-com-lead-pool-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Lead assignment routing rules and assignment history
  name: Conduyt Lead Routing API
  phrasing_intents:
  - id: listLeadRoutingRules
    intent: List lead routing rules
    question: Which rules decide how leads are routed to reps?
  - id: createLeadRoutingRule
    intent: Create a lead routing rule
    question: How do I route leads from a source to specific reps?
  - id: reorderLeadRoutingRules
    intent: Reorder lead routing rules
    question: How do I change the priority of my lead routing rules?
  - id: testLeadRouting
    intent: Simulate how a lead would be routed
    question: Which rep would a lead from a given source be routed to?
  - id: listLeadAssignmentLog
    intent: List lead assignment history
    question: Who was a lead assigned to over time?
  - id: getLeadRoutingRule
    intent: Get a lead routing rule
    question: What source and tag filters does a specific routing rule use?
  - id: updateLeadRoutingRule
    intent: Update a lead routing rule
    question: How do I change the source filter on an existing routing rule?
  - id: deleteLeadRoutingRule
    intent: Delete a lead routing rule
    question: How do I remove a lead routing rule?
  phrasing_ops: 8
  slug: conduyt-com-lead-routing-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Mailbox API from Conduyt — 4 operation(s) for mailbox.
  name: Conduyt Mailbox API
  phrasing_intents:
  - id: postMailboxConnectMicrosoft
    intent: Connect a Microsoft mailbox
    question: How do I connect my Outlook mailbox to Conduyt?
  - id: deleteMailboxConnectionsId
    intent: Disconnect a mailbox connection
    question: How do I disconnect a mailbox connection?
  - id: getMailboxConnections
    intent: List mailbox connections
    question: Which mailboxes are connected to my account?
  - id: postMailboxConnectGoogle
    intent: Connect a Google mailbox
    question: How do I connect my Gmail account?
  phrasing_ops: 4
  slug: conduyt-com-mailbox-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: SMS and email message history
  name: Conduyt Messages API
  phrasing_intents:
  - id: listMessages
    intent: List messages
    question: How do I see all the messages sent to a contact?
  - id: createMessage
    intent: Create a message record
    question: How do I create a draft message for a contact?
  - id: getSmsMessage
    intent: Get an SMS message
    question: How do I read the body of an SMS message?
  - id: sendSms
    intent: Send an SMS
    question: How do I send an SMS to a contact?
  - id: checkMessage
    intent: Grade a draft message before sending
    question: Can I check a draft text for tone and safety before sending?
  - id: checkMessageLinks
    intent: Check links in a draft before sending
    question: Can I check every link in a draft email before sending?
  - id: getMessagesIdMediaMediaIndex
    intent: Get a media attachment from a message
    question: How do I download an image attached to a message?
  phrasing_ops: 7
  slug: conduyt-com-messages-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Notes attached to contacts or deals
  name: Conduyt Notes API
  phrasing_intents:
  - id: listNotes
    intent: List notes
    question: What notes have I written about a particular contact?
  - id: createNote
    intent: Write a note
    question: How do I jot down a note about a contact or deal?
  - id: getNote
    intent: Get a note by ID
    question: Can I read one note by its ID?
  - id: updateNote
    intent: Edit a note
    question: Can I change the text of an existing note?
  - id: deleteNote
    intent: Delete a note
    question: How do I delete a note?
  phrasing_ops: 5
  slug: conduyt-com-notes-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: In-app notifications
  name: Conduyt Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List my notifications
    question: Which notifications have I read and which are still unread?
  - id: createNotification
    intent: Send a notification to a user
    question: How do I send a push notification to a specific user?
  - id: markNotificationRead
    intent: Mark a notification as read
    question: How do I mark a single notification as read?
  - id: markAllNotificationsRead
    intent: Mark all my notifications as read
    question: Can I clear every unread notification at once?
  - id: getUserNotificationPreferences
    intent: Get a user's notification preferences
    question: What sound settings does a user have for notifications?
  - id: updateUserNotificationPreferences
    intent: Update a user's notification preferences
    question: How do I turn off the sound for a user's notifications?
  - id: listNotificationProfiles
    intent: List notification profiles
    question: What notification profiles are available?
  - id: replaceNotificationProfiles
    intent: Replace notification profiles
    question: Can I overwrite all notification profiles at once?
  phrasing_ops: 11
  slug: conduyt-com-notifications-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Phone Numbers API from Conduyt — 1 operation(s) for phone numbers.
  name: Conduyt Phone Numbers API
  phrasing_intents:
  - id: getPhoneNumbers
    intent: List phone numbers
    question: Which phone numbers are available for my account?
  phrasing_ops: 1
  slug: conduyt-com-phone-numbers-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Sales pipeline and stage management
  name: Conduyt Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List pipelines with their stages
    question: Which pipelines exist in my account, and how many stages does each have?
  - id: createPipeline
    intent: Create a pipeline
    question: How do I create a new pipeline for my sales team?
  - id: reorderPipelines
    intent: Reorder the pipelines on the board
    question: How do I change the order of pipelines on the board?
  - id: getPipeline
    intent: Get a pipeline
    question: What stages and settings does a particular pipeline have?
  - id: updatePipeline
    intent: Update a pipeline
    question: How do I rename a pipeline or change its color?
  - id: deletePipeline
    intent: Delete a pipeline
    question: How do I delete a pipeline?
  - id: listPipelineStages
    intent: List the stages of a pipeline
    question: What stages are in a given pipeline?
  - id: createPipelineStage
    intent: Add a stage to a pipeline
    question: How do I add a new stage to an existing pipeline?
  phrasing_ops: 14
  slug: conduyt-com-pipelines-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Playbook Enrollments API from Conduyt — 2 operation(s) for playbook enrollments.
  name: Conduyt Playbook Enrollments API
  phrasing_intents:
  - id: getPlaybookEnrollmentsId
    intent: Get a playbook enrollment
    question: What is the status of a playbook enrollment?
  - id: postPlaybookEnrollmentsId
    intent: Invoke an action on a playbook enrollment
    question: Can I restart a playbook enrollment?
  - id: getPlaybookEnrollments
    intent: List playbook enrollments
    question: Which playbook enrollments exist for a contact?
  - id: postPlaybookEnrollments
    intent: Enroll a contact in a playbook
    question: How do I enroll a contact in a playbook?
  phrasing_ops: 4
  slug: conduyt-com-playbook-enrollments-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Playbooks API from Conduyt — 2 operation(s) for playbooks.
  name: Conduyt Playbooks API
  phrasing_intents:
  - id: deletePlaybooksId
    intent: Delete a playbook
    question: How do I delete a playbook?
  - id: getPlaybooksId
    intent: Get a playbook
    question: How do I read one playbook's steps and settings?
  - id: patchPlaybooksId
    intent: Update a playbook
    question: How do I rename a playbook or change its steps?
  - id: getPlaybooks
    intent: List playbooks
    question: Which playbooks are available?
  - id: postPlaybooks
    intent: Create or invoke a playbook
    question: How do I create a new playbook?
  phrasing_ops: 5
  slug: conduyt-com-playbooks-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Pool Filter Sets API from Conduyt — 2 operation(s) for pool filter sets.
  name: Conduyt Pool Filter Sets API
  phrasing_intents:
  - id: deletePoolFilterSetsId
    intent: Delete a pool filter set
    question: How do I delete a saved filter set for a pool page?
  - id: patchPoolFilterSetsId
    intent: Update a pool filter set
    question: How do I change the filters in a pool filter set?
  - id: getPoolFilterSets
    intent: List pool filter sets
    question: What filter sets are saved for a pool page?
  - id: postPoolFilterSets
    intent: Create or invoke a pool filter set
    question: How do I save a new filter set for a pool page?
  phrasing_ops: 4
  slug: conduyt-com-pool-filter-sets-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Product catalog for invoices
  name: Conduyt Products API
  phrasing_intents:
  - id: listProducts
    intent: List products
    question: Which products are active in my Conduyt account?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product with a price?
  - id: getProduct
    intent: Get a product
    question: What price and tax settings does a product have?
  - id: updateProduct
    intent: Update a product
    question: Can I change a product's price or tax settings?
  - id: deleteProduct
    intent: Delete a product
    question: How do I remove a product I no longer sell?
  phrasing_ops: 5
  slug: conduyt-com-products-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Unauthenticated public endpoints (booking, form submit)
  name: Conduyt Public API
  phrasing_intents:
  - id: getPublicBookingPage
    intent: Get a public booking page
    question: How do I load the public booking page for a meeting link?
  - id: bookAppointment
    intent: Book an appointment on a public page
    question: How do I book a meeting through a public booking link?
  - id: optionsPublicBookingSlug
    intent: Check CORS for a public booking page
    question: What CORS preflight does a public booking page accept?
  - id: mintPublicBookingDocumentUpload
    intent: Mint a presigned upload for a booking document
    question: How do I upload a document to a booking without logging in?
  - id: optionsPublicBookingDocumentUpload
    intent: Check CORS for a booking document upload mint
    question: What CORS preflight does the booking document upload mint accept?
  - id: bindPublicBookingDocuments
    intent: Bind uploaded documents to a booking
    question: How do I attach uploaded documents to a booking?
  - id: optionsPublicBookingDocuments
    intent: Check CORS for binding booking documents
    question: What CORS preflight does the booking documents bind accept?
  - id: getPublicBookingSlots
    intent: Get available slots on a booking page
    question: Which times are free on a public booking page?
  phrasing_ops: 23
  slug: conduyt-com-public-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Web push subscription management
  name: Conduyt Push Notifications API
  phrasing_intents:
  - id: getPushPublicKey
    intent: Get the web push VAPID public key
    question: Where do I get the VAPID public key for web push notifications?
  - id: subscribePush
    intent: Subscribe a browser to web push
    question: How do I subscribe a browser to web push notifications?
  - id: unsubscribePush
    intent: Unsubscribe a browser from web push
    question: How do I stop a browser from receiving web push notifications?
  phrasing_ops: 3
  slug: conduyt-com-push-notifications-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Quick Connects API from Conduyt — 2 operation(s) for quick connects.
  name: Conduyt Quick Connects API
  phrasing_intents:
  - id: deleteQuickConnectsId
    intent: Delete a quick connect
    question: How do I remove a quick connect I no longer need?
  - id: patchQuickConnectsId
    intent: Update a quick connect
    question: Can I change the phone number on a quick connect?
  - id: getQuickConnects
    intent: List quick connects
    question: What quick connects are set up on my account?
  - id: postQuickConnects
    intent: Create or invoke a quick connect
    question: How do I create a new quick connect for a phone number?
  phrasing_ops: 4
  slug: conduyt-com-quick-connects-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Quick Notes API from Conduyt — 2 operation(s) for quick notes.
  name: Conduyt Quick Notes API
  phrasing_intents:
  - id: deleteQuickNotesId
    intent: Delete a quick note
    question: How do I delete a quick note?
  - id: patchQuickNotesId
    intent: Update a quick note
    question: How do I mark a quick note done?
  - id: getQuickNotes
    intent: List my quick notes
    question: What quick notes have I saved?
  - id: postQuickNotes
    intent: Create a quick note
    question: How do I save a quick note?
  phrasing_ops: 4
  slug: conduyt-com-quick-notes-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Realtime API from Conduyt — 1 operation(s) for realtime.
  name: Conduyt Realtime API
  phrasing_intents:
  - id: getRealtimeToken
    intent: Get a realtime token for a channel
    question: How do I get a realtime token to connect to Conduyt's real-time channel?
  phrasing_ops: 1
  slug: conduyt-com-realtime-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Remote Assist API from Conduyt — 2 operation(s) for remote assist.
  name: Conduyt Remote Assist API
  phrasing_intents:
  - id: postRemoteAssistEnd
    intent: End a remote assist session
    question: How do I end a remote assist session?
  - id: postRemoteAssistStart
    intent: Start a remote assist session
    question: How do I start a remote assist session?
  phrasing_ops: 2
  slug: conduyt-com-remote-assist-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Rep Shifts API from Conduyt — 2 operation(s) for rep shifts.
  name: Conduyt Rep Shifts API
  phrasing_intents:
  - id: deleteRepShiftsId
    intent: Delete a rep shift
    question: Can I delete a rep shift for a sales rep?
  - id: patchRepShiftsId
    intent: Update a rep shift
    question: Can I change the start and end time of a rep shift?
  - id: getRepShifts
    intent: List rep shifts
    question: What shifts are scheduled for a particular rep?
  - id: postRepShifts
    intent: Create a rep shift
    question: How do I schedule a new shift for a sales rep?
  phrasing_ops: 4
  slug: conduyt-com-rep-shifts-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Reporting API from Conduyt — 3 operation(s) for reporting.
  name: Conduyt Reporting API
  phrasing_intents:
  - id: getReportingEmail
    intent: List reporting email addresses
    question: Which email addresses are set up for reporting?
  - id: getReportingPipeline
    intent: List reporting pipelines
    question: What reporting pipelines are configured?
  - id: getReportingSms
    intent: List reporting SMS settings
    question: Which SMS settings are used for reporting?
  phrasing_ops: 3
  slug: conduyt-com-reporting-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Pipeline, revenue, activity, team, and custom reports
  name: Conduyt Reports API
  phrasing_intents:
  - id: getPipelineReport
    intent: Get the pipeline performance report
    question: How is my sales pipeline performing overall?
  - id: getRevenueReport
    intent: Get the revenue report
    question: What revenue did we generate this month?
  - id: getActivityReport
    intent: Get the activity report
    question: What activity has happened in the system recently?
  - id: getTeamReport
    intent: Get the team performance report
    question: How is each team performing?
  - id: listCustomReports
    intent: List saved custom reports
    question: Which custom reports have I saved?
  - id: createCustomReport
    intent: Create a custom report
    question: How do I build a custom report of my own?
  - id: getCustomReport
    intent: Get a custom report
    question: How do I view a custom report I already built?
  - id: updateCustomReport
    intent: Update a custom report
    question: How do I change the filters on a custom report?
  phrasing_ops: 39
  slug: conduyt-com-reports-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Ring Groups API from Conduyt — 3 operation(s) for ring groups.
  name: Conduyt Ring Groups API
  phrasing_intents:
  - id: deleteRingGroupsId
    intent: Delete a ring group
    question: How do I remove a ring group I no longer use?
  - id: getRingGroupsId
    intent: Get a ring group
    question: What members and ring time does a particular ring group have?
  - id: patchRingGroupsId
    intent: Update a ring group
    question: Can I change the members of an existing ring group?
  - id: postRingGroupsReleaseNumber
    intent: Release a ring group number
    question: Can I release a ring group phone number back to the pool?
  - id: getRingGroups
    intent: List ring groups
    question: Which ring groups exist in my account?
  - id: postRingGroups
    intent: Create a ring group
    question: How do I set up a new ring group for my team?
  phrasing_ops: 6
  slug: conduyt-com-ring-groups-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Saved Filters API from Conduyt — 2 operation(s) for saved filters.
  name: Conduyt Saved Filters API
  phrasing_intents:
  - id: deleteSavedFiltersId
    intent: Delete a saved filter
    question: How do I delete a saved filter I no longer use?
  - id: patchSavedFiltersId
    intent: Edit a saved filter
    question: Can I rename or change a saved filter?
  - id: getSavedFilters
    intent: List saved filters
    question: Which saved filters have I saved?
  - id: postSavedFilters
    intent: Create or invoke a saved filter
    question: How do I create a new saved filter?
  phrasing_ops: 4
  slug: conduyt-com-saved-filters-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Schema API from Conduyt — 2 operation(s) for schema.
  name: Conduyt Schema API
  phrasing_intents:
  - id: getSchemaApiCatalog
    intent: List the API catalog of schema definitions
    question: Which Conduyt schema definitions are published in the API catalog?
  - id: getSchemaPublic
    intent: List public schema definitions
    question: What public schema definitions are available?
  phrasing_ops: 2
  slug: conduyt-com-schema-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Scim API from Conduyt — 2 operation(s) for scim.
  name: Conduyt SCIM API
  phrasing_intents:
  - id: deleteScimV2UsersId
    intent: Delete a SCIM v2 user
    question: How do I remove a user from the SCIM v2 directory?
  - id: getScimV2UsersId
    intent: Get a SCIM v2 user
    question: How do I look up a user by SCIM id?
  - id: patchScimV2UsersId
    intent: Patch a SCIM v2 user
    question: How do I deactivate a single user in SCIM v2 without a full replace?
  - id: putScimV2UsersId
    intent: Replace a SCIM v2 user
    question: How do I overwrite a user's SCIM v2 record with a full update?
  - id: getScimV2Users
    intent: List SCIM v2 users
    question: Which users exist in the SCIM v2 directory?
  - id: postScimV2Users
    intent: Create a SCIM v2 user
    question: How do I provision a new user through SCIM v2?
  phrasing_ops: 6
  slug: conduyt-com-scim-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Lead scoring rule management
  name: Conduyt Scoring Rules API
  phrasing_intents:
  - id: listScoringRules
    intent: List lead scoring rules
    question: Which scoring rules are currently active?
  - id: createScoringRule
    intent: Create a lead scoring rule
    question: How do I add a rule that gives points when a contact's field matches a value?
  - id: updateScoringRule
    intent: Update a scoring rule
    question: Can I change the points or condition of an existing scoring rule?
  - id: deleteScoringRule
    intent: Delete a scoring rule
    question: How do I remove a scoring rule I no longer use?
  - id: recalculateScores
    intent: Recalculate all contact scores
    question: How do I recalculate every contact's score from scratch?
  - id: simulateScoringRules
    intent: Simulate scoring rules for a contact
    question: What would a contact's score be under my scoring rules?
  phrasing_ops: 6
  slug: conduyt-com-scoring-rules-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Screen Share API from Conduyt — 3 operation(s) for screen share.
  name: Conduyt Screen Share API
  phrasing_intents:
  - id: getScreenShareSeats
    intent: List screen-share seats
    question: Which users have screen-share seats enabled?
  - id: postScreenShareSeats
    intent: Create or invoke a screen-share seat
    question: How do I give a user a screen-share seat?
  - id: deleteScreenShareSessionCode
    intent: Delete a screen-share session code
    question: How do I revoke a screen-share session code?
  - id: getScreenShareSessionCode
    intent: Get a screen-share session code
    question: How do I look up a screen-share session code?
  - id: postScreenShareSession
    intent: Create or invoke a screen-share session
    question: How do I start a screen-share session?
  phrasing_ops: 5
  slug: conduyt-com-screen-share-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Global search across contacts, companies, deals
  name: Conduyt Search API
  phrasing_intents:
  - id: globalSearch
    intent: Search contacts, companies and deals
    question: How do I find a contact, company or deal by keyword?
  phrasing_ops: 1
  slug: conduyt-com-search-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Account settings, branding, SMS/Twilio configuration
  name: Conduyt Settings API
  phrasing_intents:
  - id: getSettings
    intent: Get account settings
    question: What message grade does my account require for sending?
  - id: updateSettings
    intent: Update account settings
    question: How do I change the company name or timezone?
  - id: getBranding
    intent: Get white-label branding and company details
    question: What logo and colors are set for white-label branding?
  - id: updateBranding
    intent: Update white-label branding or company details
    question: How do I upload a new company logo?
  - id: getSmsSettings
    intent: Get SMS provider settings
    question: Which phone number and credentials are configured for SMS?
  - id: updateSmsSettings
    intent: Update SMS provider settings
    question: How do I change the SMS phone number?
  - id: testSmsSettings
    intent: Send a test SMS
    question: How do I check my SMS settings by sending a test text?
  - id: getTwilioSettings
    intent: Get Twilio configuration
    question: What Twilio account and phone number are configured?
  phrasing_ops: 60
  slug: conduyt-com-settings-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Short Links API from Conduyt — 1 operation(s) for short links.
  name: Conduyt Short Links API
  phrasing_intents:
  - id: postShortLinks
    intent: Create a short link
    question: How do I shorten a long URL?
  phrasing_ops: 1
  slug: conduyt-com-short-links-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Static contact lists
  name: Conduyt Smart Lists API
  phrasing_intents:
  - id: listSmartLists
    intent: List smart lists
    question: What smart lists have I created?
  - id: createSmartList
    intent: Create a smart list
    question: How do I create a smart list from a set of filters?
  - id: updateSmartList
    intent: Update a smart list
    question: How do I change the filters on an existing smart list?
  - id: deleteSmartListsId
    intent: Delete a smart list
    question: How do I delete a smart list?
  - id: getSmartListsId
    intent: Get a smart list
    question: How do I view the filters of one smart list?
  - id: deleteSmartListsIdContacts
    intent: Remove contacts from a smart list
    question: How do I remove contacts from a smart list?
  - id: postSmartListsIdContacts
    intent: Add contacts to a smart list
    question: How do I add contacts to a smart list?
  phrasing_ops: 7
  slug: conduyt-com-smart-lists-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Smart Views API from Conduyt — 5 operation(s) for smart views.
  name: Conduyt Smart Views API
  phrasing_intents:
  - id: postSmartViews
    intent: Create or invoke a smart view
    question: How do I create a smart view that dials members matching certain filters?
  - id: deleteSmartViewsId
    intent: Delete a smart view
    question: How do I delete a smart view?
  - id: patchSmartViewsId
    intent: Update a smart view
    question: How do I change the filters on an existing smart view?
  - id: getSmartViewsId
    intent: Get a smart view
    question: What filters and members does a smart view contain?
  - id: patchSmartViewsReorder
    intent: Reorder smart views
    question: How do I change the order of my smart views?
  - id: getSmartViewsDialOrder
    intent: List smart view dial order
    question: In what order are smart views dialed?
  - id: patchSmartViewsDialOrder
    intent: Set smart view dial order
    question: How do I change the order smart views are dialed?
  - id: getSmartViewsVersion
    intent: Get the smart views API version
    question: Which version of the smart views API am I using?
  phrasing_ops: 8
  slug: conduyt-com-smart-views-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Sms API from Conduyt — 3 operation(s) for sms.
  name: Conduyt Sms API
  phrasing_intents:
  - id: getSmsSendLogs
    intent: List SMS send logs
    question: Which SMS messages have failed to deliver?
  - id: postSmsSendLogs
    intent: Record an SMS send log
    question: How do I log a message that was sent to a contact?
  - id: getSmsTransports
    intent: List SMS transports
    question: Which SMS transports are configured for sending?
  - id: getSmsWhatsappTemplates
    intent: List WhatsApp templates for SMS
    question: Which WhatsApp templates are available for SMS messages?
  phrasing_ops: 4
  slug: conduyt-com-sms-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Sms Providers API from Conduyt — 6 operation(s) for sms providers.
  name: Conduyt Sms Providers API
  phrasing_intents:
  - id: postSmsProvidersIdTest
    intent: Test an SMS provider
    question: How do I test an SMS provider before sending messages?
  - id: deleteSmsProvidersId
    intent: Delete an SMS provider
    question: How do I remove an SMS provider?
  - id: getSmsProvidersId
    intent: Get an SMS provider
    question: What webhook URL and field mapping does an SMS provider use?
  - id: patchSmsProvidersId
    intent: Update an SMS provider
    question: How do I change the webhook URL of an SMS provider?
  - id: getSmsProvidersTemplateOptions
    intent: List SMS providers for templates
    question: Which SMS providers can I bind a template to?
  - id: getSmsProvidersHealth
    intent: Check SMS provider health
    question: How healthy are my SMS providers?
  - id: getSmsProviders
    intent: List SMS providers
    question: Which SMS providers are configured for my account?
  - id: postSmsProviders
    intent: Create an SMS provider
    question: How do I add a new SMS provider?
  phrasing_ops: 9
  slug: conduyt-com-sms-providers-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Sso API from Conduyt — 3 operation(s) for sso.
  name: Conduyt SSO API
  phrasing_intents:
  - id: getSsoConnection
    intent: Check the account's SSO connection
    question: Is single sign-on enabled for my account?
  - id: putSsoConnection
    intent: Configure the account's SSO connection
    question: How do I set up SSO with an identity provider?
  - id: deleteSsoScimTokensId
    intent: Revoke an SCIM token
    question: How do I revoke a leaked SCIM token?
  - id: getSsoScimTokens
    intent: List SCIM tokens
    question: Which SCIM tokens exist for SSO?
  - id: postSsoScimTokens
    intent: Create an SCIM token
    question: How do I generate a new SCIM token for provisioning?
  phrasing_ops: 5
  slug: conduyt-com-sso-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Status Metadata API from Conduyt — 7 operation(s) for status metadata.
  name: Conduyt Status Metadata API
  phrasing_intents:
  - id: deleteStatusMetadataId
    intent: Delete a status metadata record
    question: How do I remove a status metadata record?
  - id: getStatusMetadataId
    intent: Get a status metadata record
    question: What does a single status metadata record contain?
  - id: patchStatusMetadataId
    intent: Update a status metadata record
    question: Can I mark a status metadata record as terminal?
  - id: getStatusMetadataBuckets
    intent: List status metadata buckets
    question: Which buckets hold status metadata?
  - id: getStatusMetadataByStageStageId
    intent: List status metadata for a stage
    question: Which status metadata records belong to a stage?
  - id: getStatusMetadataDecisions
    intent: List status metadata decisions
    question: What decisions have been made on status metadata?
  - id: postStatusMetadataDryRun
    intent: Dry-run a status metadata change
    question: Can I test a status metadata change without saving it?
  - id: postStatusMetadataImport
    intent: Import status metadata
    question: How do I bulk import status metadata records?
  phrasing_ops: 10
  slug: conduyt-com-status-metadata-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Support API from Conduyt — 2 operation(s) for support.
  name: Conduyt Support API
  phrasing_intents:
  - id: postSupportRequests
    intent: Open a support request
    question: How do I open a support request from the Conduyt API?
  - id: postSupportUploadUrl
    intent: Get a URL for a support file upload
    question: How do I get a URL to upload a file for support?
  phrasing_ops: 2
  slug: conduyt-com-support-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Tag management and merging
  name: Conduyt Tags API
  phrasing_intents:
  - id: listTags
    intent: List contact tags
    question: Which tags are defined for my contacts?
  - id: createTag
    intent: Create a contact tag
    question: How do I create a new tag for my contacts?
  - id: updateTag
    intent: Rename or recolor a tag
    question: Can I change the name of an existing tag?
  - id: deleteTag
    intent: Delete a contact tag
    question: How do I delete a tag I no longer use?
  - id: getTagsId
    intent: Get a contact tag
    question: What color is a particular tag?
  - id: mergeTags
    intent: Merge two tags into one
    question: How do I combine two tags so contacts keep the merged tag?
  phrasing_ops: 6
  slug: conduyt-com-tags-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Task management with assignment and due dates
  name: Conduyt Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List tasks
    question: Which tasks are assigned to a given contact?
  - id: createTask
    intent: Create a task
    question: How do I create a task assigned to a contact or deal?
  - id: getTask
    intent: Get a task
    question: What are the details of one task?
  - id: updateTask
    intent: Update a task
    question: How do I change a task's due date or status?
  - id: deleteTask
    intent: Delete a task
    question: How do I delete a task?
  - id: getTasksAssignmentRules
    intent: List task assignment rules
    question: Who gets assigned new tasks by default?
  - id: putTasksAssignmentRules
    intent: Update task assignment rules
    question: How do I change who is assigned new tasks?
  - id: getTasksOpenDealIds
    intent: List open deal IDs with tasks
    question: Which deals still have tasks open?
  phrasing_ops: 15
  slug: conduyt-com-tasks-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Team API from Conduyt — 1 operation(s) for team.
  name: Conduyt Team API
  phrasing_intents:
  - id: getTeamMembers
    intent: List team members
    question: Who are the members of my team?
  phrasing_ops: 1
  slug: conduyt-com-team-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Up For Grabs API from Conduyt — 2 operation(s) for up for grabs.
  name: Conduyt Up For Grabs API
  phrasing_intents:
  - id: postUpForGrabsContactIdClaim
    intent: Claim an up-for-grabs contact
    question: How do I claim an up-for-grabs contact?
  - id: getUpForGrabs
    intent: List up-for-grabs contacts
    question: Which contacts are up for grabs?
  phrasing_ops: 2
  slug: conduyt-com-up-for-grabs-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Team member management and invitations
  name: Conduyt Users API
  phrasing_intents:
  - id: bulkUpdateMemberPipelineVisibility
    intent: Add or remove pipelines on several members
    question: How do I give several team members access to a new pipeline at once?
  - id: listUsers
    intent: List team members
    question: Who are the team members in my account?
  - id: postUsers
    intent: Create a team member with a phone number
    question: How do I add a new team member with a phone number?
  - id: inviteUser
    intent: Invite a team member by email
    question: How do I invite a new person to the team by email?
  - id: getUser
    intent: Get a team member by ID
    question: What role and permissions does a specific team member have?
  - id: updateUser
    intent: Update a team member's role or phone
    question: How do I change a team member's role or phone number?
  - id: removeUser
    intent: Remove a team member
    question: How do I remove a team member from the account?
  - id: deleteUsersIdAvatar
    intent: Remove a team member's avatar
    question: How do I clear a user's profile picture?
  phrasing_ops: 19
  slug: conduyt-com-users-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Warmy Engine API from Conduyt — 3 operation(s) for warmy engine.
  name: Conduyt Warmy Engine API
  phrasing_intents:
  - id: getWarmyEngineHealth
    intent: Check the warmy-engine service health
    question: Is the warmy-engine service up and responding?
  - id: postWarmyEngineSync
    intent: Sync warmy-engine data
    question: How do I sync warmy-engine data?
  - id: postWarmyEngineTemplates
    intent: Create or invoke warmy-engine templates
    question: How do I create a batch of warmy-engine templates?
  phrasing_ops: 3
  slug: conduyt-com-warmy-engine-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Webhook Logs API from Conduyt — 1 operation(s) for webhook logs.
  name: Conduyt Webhook Logs API
  phrasing_intents:
  - id: postWebhookLogsIdCancel
    intent: Cancel a webhook log
    question: How do I cancel a webhook log that failed?
  phrasing_ops: 1
  slug: conduyt-com-webhook-logs-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Outbound webhook management and logs
  name: Conduyt Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List outbound webhooks
    question: Which URLs am I sending contact and deal events to?
  - id: createWebhook
    intent: Create an outbound webhook
    question: How do I get a webhook delivered to my server when a contact is created?
  - id: getWebhook
    intent: Get an outbound webhook
    question: What URL and events does a particular webhook use?
  - id: updateWebhook
    intent: Update an outbound webhook
    question: Can I change the URL or events of an existing webhook?
  - id: deleteWebhook
    intent: Archive an outbound webhook
    question: How do I stop a webhook from sending events without deleting it?
  - id: testWebhook
    intent: Send a test payload to a webhook
    question: Can I send a test delivery to my webhook to check it works?
  - id: listWebhookDeliveries
    intent: List deliveries for a webhook
    question: Which deliveries has a webhook sent, and did they succeed?
  - id: listWebhookReplayDeliveries
    intent: List deliveries for replay review
    question: Which failed deliveries are queued for replay review?
  phrasing_ops: 23
  slug: conduyt-com-webhooks-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: Simple trigger-action workflows
  name: Conduyt Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List workflows
    question: Which workflows are active in my account?
  - id: createWorkflow
    intent: Create a workflow
    question: How do I create a new workflow that starts from a trigger and runs a series of actions?
  - id: getWorkflow
    intent: Get a workflow
    question: What trigger and actions does a particular workflow have?
  - id: updateWorkflow
    intent: Update a workflow
    question: Can I change the trigger or actions of an existing workflow?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I permanently delete a workflow?
  - id: activateWorkflow
    intent: Activate a workflow
    question: How do I turn an inactive workflow back on?
  - id: deactivateWorkflow
    intent: Deactivate a workflow
    question: How do I pause a workflow without deleting it?
  - id: testWorkflow
    intent: Test a workflow with sample data
    question: How do I test a workflow against sample data before activating it?
  phrasing_ops: 10
  slug: conduyt-com-workflows-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Activity API from Conduyt — 1 operation(s) for activity.
  name: Conduyt Activity API
  phrasing_intents:
  - id: getActivityExportCsv
    intent: Export activities as CSV
    question: Can I export all activities as CSV?
  phrasing_ops: 1
  slug: conduyt-com-activity-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Tax Rates API from Conduyt — 2 operation(s) for tax rates.
  name: Conduyt Tax Rates API
  phrasing_intents:
  - id: deleteTaxRatesId
    intent: Delete a tax rate
    question: How do I remove a tax rate I no longer charge?
  - id: patchTaxRatesId
    intent: Update a tax rate
    question: Can I change the percentage of an existing tax rate?
  - id: getTaxRates
    intent: List tax rates
    question: What tax rates are currently active?
  - id: postTaxRates
    intent: Create a tax rate
    question: How do I add a new tax rate for a state or region?
  phrasing_ops: 4
  slug: conduyt-com-tax-rates-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Deal Views API from Conduyt, for deal views.
  name: Conduyt Deal Views API
  slug: conduyt-com-deal-views-api
- baseURL: https://conduyt.app/api/v1
  baseurl_source: declared
  description: The Lead Rings API from Conduyt, for lead rings.
  name: Conduyt Lead Rings API
  slug: conduyt-com-lead-rings-api
artifact_total: 148
common:
- group: other
  href: https://artifacts.apis.io/conduyt-com/capabilities/conduyt-com-capability-edges.yml
  title: Conduyt Business Capability Map
  type: CapabilityMap
  url: capabilities/conduyt-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/conduyt-com/finops/conduyt-com-finops.yml
  title: ''
  type: FinOps
  url: finops/conduyt-com-finops.yml
- group: operate
  href: https://artifacts.apis.io/conduyt-com/rate-limits/conduyt-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/conduyt-com-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/conduyt-com/mcp/conduyt-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/conduyt-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/conduyt-com/overlays/conduyt-com-auth-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/conduyt-com-auth-api-certification-overlay.yaml
- group: build
  href: https://artifacts.apis.io/conduyt-com/integrations/conduyt-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/conduyt-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/conduyt-com/agentic-access/conduyt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/conduyt-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/conduyt-com/plans/conduyt-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conduyt-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/conduyt-com/rules/conduyt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/conduyt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/conduyt-com/json-ld/conduyt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/conduyt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/conduyt-com/vocabulary/conduyt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/conduyt-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/conduyt-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/conduyt-com/data-model/conduyt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conduyt-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://conduyt.com/trust/
- group: design
  href: https://artifacts.apis.io/conduyt-com/errors/conduyt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/conduyt-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/conduyt-com/conformance/conduyt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conduyt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/conduyt-com/llms/conduyt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conduyt-com-llms.txt
- group: other
  href: https://artifacts.apis.io/conduyt-com/hosts/conduyt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conduyt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/conduyt-com/vendors/conduyt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conduyt-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/conduyt-com/packages/conduyt-com-packages.yml
  title: ''
  type: SDKs
  url: packages/conduyt-com-packages.yml
- group: build
  href: https://artifacts.apis.io/conduyt-com/packages/conduyt-com-packages.yml
  title: ''
  type: Packages
  url: packages/conduyt-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://conduyt.com/status/
- group: auth
  title: ''
  type: Security
  url: https://conduyt.com/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://conduyt.com/changelog/
- group: auth
  href: https://artifacts.apis.io/conduyt-com/security/conduyt-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/conduyt-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/conduyt-com/security/conduyt-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/conduyt-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/conduyt-com/security/conduyt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conduyt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conduyt.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://conduyt.com/for/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://conduyt.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://conduyt.app/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://conduyt.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conduyt.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conduyt.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conduyt
- group: commercial
  href: https://artifacts.apis.io/conduyt-com/terms/conduyt-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conduyt-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conduyt-com/privacy/conduyt-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conduyt-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conduyt-com/compliance/conduyt-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/conduyt-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/conduyt-com/eligibility/conduyt-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conduyt-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/conduyt-com/ai-preferences/conduyt-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/conduyt-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/conduyt-com/data-license/conduyt-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conduyt-com-data-license.yml
created: '2026-10-30'
description: Conduyt is an AI-native Customer Relationship Management (CRM) platform with flat-rate pricing and unlimited users, contacts and pipelines. It captures calls, texts, emails and web forms, moves deals through stages via drip campaigns, and includes a built-in dialer, forecasting and duplicate detection. Its REST API at https://conduyt.app/api/v1 mirrors every action in the web app, authenticates with workspace-scoped Bearer API keys prefixed cdy_, and is published as an OpenAPI 3.1 spec; a local stdio MCP server (npx -y conduyt-mcp) exposes the same API to AI agents. Founded in Seattle in 2023.
finops:
- has_sources: true
  method: derived
  name: Conduyt Finops
  primary_unit: subscription
  service_category: ''
  slug: conduyt-com-finops
  template: false
image: https://conduyt.com/wp-content/themes/conduyt-theme/assets/og-default.png
json_schemas:
- name: BookingDocumentMintEnvelope
  property_count: 1
  slug: conduyt-com-booking-document-mint-envelope
- name: BookingDocumentsBindEnvelope
  property_count: 1
  slug: conduyt-com-booking-documents-bind-envelope
- name: BookingPagePatch
  property_count: 53
  slug: conduyt-com-booking-page-patch
- name: CompanyDetailsPatch
  property_count: 8
  slug: conduyt-com-company-details-patch
- name: CompanyDetails
  property_count: 8
  slug: conduyt-com-company-details
- name: ContactRead
  property_count: 63
  slug: conduyt-com-contact-read
- name: ContactUpdate
  property_count: 31
  slug: conduyt-com-contact-update
- name: DataEnvelope
  property_count: 1
  slug: conduyt-com-data-envelope
- name: DealCreate
  property_count: 17
  slug: conduyt-com-deal-create
- name: DealUpdate
  property_count: 23
  slug: conduyt-com-deal-update
- name: DialerCallRecording
  property_count: 6
  slug: conduyt-com-dialer-call-recording
- name: DialerCallsPage
  property_count: 2
  slug: conduyt-com-dialer-calls-page
- name: DialerHistoryPage
  property_count: 3
  slug: conduyt-com-dialer-history-page
- name: DripCampaignCreate
  property_count: 13
  slug: conduyt-com-drip-campaign-create
- name: EmailSignatureInput
  property_count: 4
  slug: conduyt-com-email-signature-input
- name: EmailSignatureResponse
  property_count: 4
  slug: conduyt-com-email-signature-response
- name: EmailTemplateCreate
  property_count: 0
  slug: conduyt-com-email-template-create
- name: EmailTemplateUpdate
  property_count: 9
  slug: conduyt-com-email-template-update
- name: FormIntake
  property_count: 12
  slug: conduyt-com-form-intake
- name: InvoiceCreate
  property_count: 10
  slug: conduyt-com-invoice-create
- name: MessageCreate
  property_count: 21
  slug: conduyt-com-message-create
- name: Message
  property_count: 25
  slug: conduyt-com-message
- name: NoteCreate
  property_count: 4
  slug: conduyt-com-note-create
- name: PaginationMeta
  property_count: 4
  slug: conduyt-com-pagination-meta
- name: ProductCreate
  property_count: 9
  slug: conduyt-com-product-create
- name: SavedReportCreate
  property_count: 17
  slug: conduyt-com-saved-report-create
- name: SignupFunnelAttribution
  property_count: 15
  slug: conduyt-com-signup-funnel-attribution
- name: TaskCreate
  property_count: 10
  slug: conduyt-com-task-create
- name: TaskUpdate
  property_count: 8
  slug: conduyt-com-task-update
jsonld:
- class_count: 86
  name: Conduyt Com Context
  property_count: 432
  slug: conduyt-com-context
layout: provider
mcp_servers:
- description: ''
  name: Conduyt MCP Server
  slug: conduyt-com-mcp-yml
modified: '2026-12-02'
name: Conduyt
nav: Providers
network: true
overview: 'Conduyt publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 107 APIs, including Account API, Account Exports API, Accounts API, and 104 more. Tagged areas include Company, CRM, Artificial Intelligence, Software-as-a-Service, and Sales.


  The Conduyt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Conduyt''s developer surface includes changelog, documentation, API reference, pricing, and 37 more developer resources.'
plans:
- name: Conduyt Plans Pricing
  plan_count: 3
  slug: conduyt-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: Conduyt Rate Limits
  slug: conduyt-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Conduyt API Rules
  rule_count: 66
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 15
  slug: conduyt-com-rules
score:
  band: exemplar
  composite: 71.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 63.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.81
  coverage:
    artifact_dirs: 45
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 38.8
    discoverability: 76.7
    operational_transparency: 76.2
  previous_composite: 71.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 107
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/conduyt-com/conduyt-com-2026-11-03T125047.png
security:
- kind: authentication
  name: Conduyt Authentication
  slug: conduyt-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Conduyt Domain Security
  slug: conduyt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Conduyt Vulnerability Disclosure
  slug: conduyt-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Conduyt Trust Center
  slug: conduyt-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR
skill_count: 1
skills:
- name: login
  slug: conduyt-com-login-skill
  url: https://artifacts.apis.io/conduyt-com/skills/conduyt-com-login-skill.md
slug: conduyt-com
tags:
- Company
- CRM
- Artificial Intelligence
- Software-as-a-Service
- Sales
website: https://conduyt.com
---
