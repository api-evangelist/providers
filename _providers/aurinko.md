---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 1
  name: Yoxel Agentic Access
  operation_count: 134
  slug: aurinko-agentic-access
  summary_line: 134 operations · 70 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: An account corresponds to an email address, mailbox, and/or calendar. When connecting to the Aurinko API, a specific access token gives you access to a specific account’s data.
  name: Yoxel Account API
  phrasing_intents:
  - id: getMyAccount
    intent: Check my connected account status
    question: Is my connected mailbox account still valid?
  - id: deleteAccount
    intent: Delete my connected account
    question: How do I disconnect my mailbox account?
  - id: deleteToken
    intent: Revoke all provider authentication data
    question: How do I revoke all provider tokens for my account?
  phrasing_ops: 3
  slug: aurinko-account-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: These endpoints allow for account management outside the developer console interface. You can list, cancel, update, and delete accounts associated with your application.
  name: Yoxel Accounts API
  phrasing_intents:
  - id: upsertPersonal
    intent: Connect or update an account
    question: How do I connect a new email account?
  - id: getAccounts
    intent: List connected accounts
    question: Which email accounts are connected to Aurinko?
  - id: getAccount
    intent: Get an account
    question: What are the details of one connected account?
  - id: amAccountDelete
    intent: Disconnect an account
    question: How do I disconnect an email account?
  phrasing_ops: 4
  slug: aurinko-accounts-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Aurinko's Unified OAuth Flows are backed by providers’ OAuth2 flows (i.e. Google, Office 365, Salesforce, HubSpot,...) or by secure password-based authentications (i.e. MS Exchange, IMAP accounts). Th
  name: Yoxel Auth API
  phrasing_intents:
  - id: prepareAuth
    intent: Validate an Exchange identity token for a session
    question: How does an Office 365 add-in validate an identity token before starting an Aurinko session?
  - id: authorize
    intent: Start an account authorization flow
    question: How do I start authorizing a new mailbox account through Aurinko?
  - id: authorizeDaemon
    intent: Start a service account authorization flow
    question: How do I authorize a service or daemon account?
  - id: authorizeUser
    intent: Start authorizing a mailbox account
    question: How do I connect a Gmail or Office 365 mailbox to my app?
  - id: authCodeExchange
    intent: Exchange an auth code for an access token
    question: How do I exchange an authorization code for an access token?
  - id: getAccessTokenByCode
    intent: Exchange an auth code for a token (deprecated)
    question: Is the deprecated GET endpoint still available for exchanging an auth code for a token?
  phrasing_ops: 6
  slug: aurinko-auth-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: See meeting time availability according to the group booking profile configuration. Book a meeting for an account or one of users in a group.
  name: Yoxel Availability API
  phrasing_intents:
  - id: bookingAccountCreateMeeting
    intent: Create a meeting on a booking profile
    question: How do I book a meeting on a single account?
  - id: bookingAccountMeetingTimes
    intent: Get available meeting times for a profile
    question: Which times are free on a booking profile?
  - id: bookingGroupAvailability
    intent: Check group booking availability
    question: Is there a time slot free for a group of profiles?
  - id: bookingGroupCreateMeeting
    intent: Create a meeting on a group booking
    question: How do I book a meeting on a group of profiles?
  - id: bookingGroupMeetingTimes
    intent: Get available meeting times for a group
    question: Which times are free for a group booking?
  - id: createMeeting
    intent: Create a meeting on a profile
    question: How do I book a meeting on a profile?
  - id: getMeetingTimes
    intent: Get available meeting times for a profile
    question: Which times are free for a booking profile?
  phrasing_ops: 7
  slug: aurinko-availability-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Booking profiles allow you to build calendar availability and meeting scheduling apps. List, create, update, and delete booking profiles associated with a calendar (Aurinko account). Gather availabili
  name: Yoxel Booking API
  phrasing_intents:
  - id: workHours
    intent: Get my work hours for booking
    question: What hours am I booked to take meetings?
  - id: create
    intent: Create a booking profile
    question: How do I create a profile so people can book meetings with me?
  - id: getAccBookings
    intent: List my booking profiles
    question: Which booking profiles have I set up?
  - id: updateBooking
    intent: Update a booking profile
    question: How do I change the duration of meetings on an existing booking profile?
  - id: getBooking
    intent: Get a booking profile
    question: What are the settings of one booking profile?
  - id: deleteBooking
    intent: Delete a booking profile
    question: Can I delete a booking profile I no longer use?
  - id: bookingAccountCreateMeeting
    intent: Book a meeting through a profile
    question: How do I book a meeting using one of my booking profiles?
  - id: bookingAccountMeetingTimes
    intent: Get available meeting times for a profile
    question: When are the next available meeting times for a booking profile?
  phrasing_ops: 10
  slug: aurinko-booking-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Each account connected to Aurino can have zero or more calendars, and each calendar has a collection of individual events.
  name: Yoxel Calendars API
  phrasing_intents:
  - id: createCalendar
    intent: Create a calendar
    question: How do I create a new calendar?
  - id: calendars
    intent: List calendars
    question: Which calendars do I have access to?
  - id: updateCalendar
    intent: Update a calendar
    question: How do I rename an existing calendar?
  - id: calendarById
    intent: Get a calendar
    question: How do I look up one calendar by id?
  phrasing_ops: 4
  slug: aurinko-calendars-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Sync/delta methods.
  name: Yoxel Cal Sync API
  phrasing_intents:
  - id: calSyncStart
    intent: Start a calendar sync
    question: How do I kick off a calendar sync for a calendar?
  - id: calSyncUpdated
    intent: Get changed events since the last sync
    question: What events changed since my last calendar sync?
  - id: calSyncDeleted
    intent: Get deleted events since the last sync
    question: Which events were deleted since my last calendar sync?
  phrasing_ops: 3
  slug: aurinko-calsync-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Contacts are objects within an address book, containing several pieces of information, such as email addresses, phone numbers, postal addresses, work place details.
  name: Yoxel Contacts API
  phrasing_intents:
  - id: updateContact
    intent: Update a contact
    question: How do I change a contact's phone number?
  - id: contact
    intent: Get a contact
    question: How do I look up one contact by id?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a contact from the address book?
  - id: createContact
    intent: Create a contact
    question: How do I add a new person to my contacts?
  phrasing_ops: 4
  slug: aurinko-contacts-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Sync/delta methods.
  name: Yoxel Cont Sync API
  phrasing_intents:
  - id: contSyncStart
    intent: Start a contacts sync
    question: How do I kick off a contact sync for an account?
  - id: contSyncUpdated
    intent: Get changed contacts since the last sync
    question: What contacts have changed since my last sync?
  - id: contSyncDeleted
    intent: Get deleted contacts since the last sync
    question: Which contacts were deleted since my last sync?
  phrasing_ops: 3
  slug: aurinko-contsync-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: A draft message is a message which has not been sent yet. The drafts endpoints let you create new drafts, read existing drafts, and send drafts.
  name: Yoxel Drafts API
  phrasing_intents:
  - id: createDraft
    intent: Create a draft email
    question: How do I create a draft email without sending it?
  - id: getDraft
    intent: Get a draft email
    question: How do I fetch the content of a draft I created?
  - id: sendDraft
    intent: Send a draft email
    question: How do I send a draft I saved earlier?
  phrasing_ops: 3
  slug: aurinko-drafts-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: List email folders, their attributes, and messages.
  name: Yoxel Email Folders API
  phrasing_intents:
  - id: createFolder
    intent: Create an email folder
    question: How do I create a new folder in my mailbox?
  - id: folders
    intent: List email folders
    question: What folders exist in my mailbox?
  - id: updateWellKnownFolders
    intent: Set the Archive folder
    question: How do I set which folder is my Archive?
  - id: wellKnownFolders
    intent: List well-known email folders
    question: Which folders like Inbox and Sent are well-known in my mailbox?
  - id: folder
    intent: Get an email folder
    question: What are the details of a specific email folder?
  - id: folderEmails
    intent: List messages in an email folder
    question: How do I read the emails inside a folder?
  phrasing_ops: 6
  slug: aurinko-emailfolders-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Sync/delta methods.
  name: Yoxel Email Sync API
  phrasing_intents:
  - id: emailSyncStart
    intent: Start an email sync
    question: How do I kick off a new email sync for my mailbox?
  - id: emailSyncUpdated
    intent: Get changed emails since the last sync
    question: Which emails have changed since my last sync?
  - id: emailSyncDeleted
    intent: Get deleted emails since the last sync
    question: Which emails were deleted since my last sync?
  phrasing_ops: 3
  slug: aurinko-emailsync-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Track email opens.
  name: Yoxel Email Tracking API
  phrasing_intents:
  - id: createDraftTracking
    intent: Track opens and clicks on a draft
    question: How do I start tracking when a draft is opened or clicked?
  - id: convertDraftTracking
    intent: Mark a draft's tracking as sent
    question: How do I record that a tracked draft was actually sent?
  - id: updateDraftTracking
    intent: Modify a draft's tracking
    question: Can I change the tracking context on a draft after it was created?
  - id: getTracking
    intent: List email tracking data
    question: Which tracked emails have been opened or clicked?
  - id: purgeMyTracking
    intent: Purge recent tracking activity
    question: How do I clear my own recent email tracking activity?
  - id: switchOpenClicks
    intent: Ignore open and click tracking for a message
    question: Can I stop tracking opens and clicks on a message?
  - id: getTrackingEvents
    intent: List email tracking events
    question: What happened to a tracked email over time?
  - id: trackingById
    intent: Get email tracking data by id
    question: How do I look up one tracked email by its tracking id?
  phrasing_ops: 10
  slug: aurinko-emailtracking-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Events are objects within a calendar, generally supporting all features of modern scheduling apps. Using the calendar APIs, your application can schedule events, send meeting invitations, RSVP, and mo
  name: Yoxel Events API
  phrasing_intents:
  - id: range
    intent: List events in a time range
    question: How do I get all events in a calendar between two dates?
  - id: eventsByICalUIds
    intent: Find events by iCalUid
    question: How do I find the event in a calendar that matches an iCalUid?
  - id: updateEvent
    intent: Update a calendar event
    question: How do I change the time or location of an existing event?
  - id: event
    intent: Get a calendar event
    question: How do I read one event from a calendar?
  - id: deleteEvent
    intent: Delete a calendar event
    question: How do I delete an event from a calendar?
  - id: seriesInfo
    intent: Get a recurring event series
    question: How do I get the series description of a recurring event?
  - id: occurrenceByOrigStart
    intent: Get a recurring event occurrence
    question: How do I fetch one occurrence of a recurring event by its original start time?
  - id: createEvent
    intent: Create a calendar event
    question: How do I add a new event to a calendar?
  phrasing_ops: 10
  slug: aurinko-events-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: 'Follow-up rules allow you to define automatic email follow-up (drip) sequences and email templates. List, create, update, and delete follow-up rules associated with a mailbox account. Check status of '
  name: Yoxel Follow Up Robot API
  phrasing_intents:
  - id: getConfig
    intent: Get the follow up configuration
    question: What timezone and email aliases are set on my follow up robot?
  - id: updateConfig
    intent: Update the follow up configuration
    question: How do I change the timezone my follow up robot uses?
  - id: createRule
    intent: Add a follow up rule
    question: How do I set up a follow up rule that replies to a thread?
  - id: getRules
    intent: List follow up rules
    question: Which follow up rules are configured?
  - id: deleteRule
    intent: Delete a follow up rule
    question: How do I remove a follow up rule?
  - id: updateRule
    intent: Update a follow up rule
    question: How do I change the subject of an existing follow up rule?
  - id: getConversationsDripStatus
    intent: List conversations touched by follow up
    question: Which conversations has the follow up robot touched?
  - id: getConversationDripStatus
    intent: Check a conversation's follow up status
    question: Has the follow up robot already sent a message on this conversation?
  phrasing_ops: 9
  slug: aurinko-followuprobot-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Check free/busy status for a calendar or available time slots for a meeting in multiple calendars.
  name: Yoxel Free Busy Schedule API
  phrasing_intents:
  - id: freeBusy
    intent: Get free and busy times for users
    question: Can I check when a group of people are free for a meeting?
  - id: calendarWorkhours
    intent: Get working hours for users or resources
    question: What are the working hours of a set of users?
  - id: suggestMeetingTimes
    intent: Suggest meeting times for attendees
    question: Can Aurinko suggest meeting times that work for everyone?
  phrasing_ops: 3
  slug: aurinko-freebusyschedule-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Group Booking profiles allow you to build calendar availability and meeting scheduling for a group of accounts. List, create, update, and delete booking profiles associated with a group. Gather availa
  name: Yoxel Group Booking API
  phrasing_intents:
  - id: bookingGroupAvailability
    intent: Check availability for group profiles over a time range
    question: How do I find which conference rooms or group profiles are free between two dates?
  - id: bookingGroupCreateMeeting
    intent: Book a meeting on a group profile
    question: How do I book a meeting on a group booking profile?
  - id: bookingGroupMeetingTimes
    intent: Get meeting times for a group profile
    question: Which meeting times are available for a group booking profile?
  - id: createGroupBooking
    intent: Create a group booking profile
    question: How do I create a group booking profile for my team?
  - id: getGroupBookings
    intent: List group booking profiles
    question: What group booking profiles do I have?
  - id: updateGroupBooking
    intent: Update a group booking profile
    question: Can I change the duration or work hours of a group booking profile?
  - id: getGroupBooking
    intent: Get a group booking profile
    question: What are the settings of one group booking profile?
  - id: deleteGroupBooking
    intent: Delete a group booking profile
    question: How do I delete a group booking profile?
  phrasing_ops: 16
  slug: aurinko-groupbooking-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Manage accounts rely on service accounts for their connections. List, cancel, update, and delete managed accounts associated with service accounts.
  name: Yoxel Managed accounts API
  phrasing_intents:
  - id: upsertManagedAccount
    intent: Add or update a managed mailbox account
    question: How do I connect a user's mailbox to Aurinko so it can sync email and calendar?
  phrasing_ops: 1
  slug: aurinko-managed-accounts-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Messages contain several pieces of information, such as when a message was sent, the sender's address, to whom it was sent, and the message body. They can also contain files (attachments), calendar ev
  name: Yoxel Messages API
  phrasing_intents:
  - id: send
    intent: Send an email
    question: How do I send an email from a connected mailbox?
  - id: messages
    intent: List email messages
    question: How do I list all the emails in a mailbox?
  - id: message
    intent: Get an email message
    question: How do I read the full body of one email?
  - id: messageRaw
    intent: Get a raw email message
    question: Can I fetch the raw MIME of an email?
  - id: updateMessageStatus
    intent: Mark an email read or archived
    question: How do I mark an email as read or unread?
  - id: conversation
    intent: Get all messages in a conversation
    question: How do I see every message in one email thread?
  - id: reply
    intent: Reply to an email
    question: How do I reply to a message from my app?
  - id: emailAttachment
    intent: Download an email attachment
    question: How do I download an attachment from an email?
  phrasing_ops: 8
  slug: aurinko-messages-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Service accounts represent admin/service/organization level connections. List, cancel, update, and delete service accounts associated with your application.
  name: Yoxel Services API
  phrasing_intents:
  - id: upsertServiceAccount
    intent: Create or update a service account
    question: How do I add a new service account for a mailbox provider?
  - id: getSvcAccounts
    intent: List service accounts
    question: Which service accounts are configured for my organization?
  phrasing_ops: 2
  slug: aurinko-services-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: TaskLists a container objects for tasks.
  name: Yoxel Task Lists API
  phrasing_intents:
  - id: createTaskList
    intent: Create a task list
    question: How do I create a new task list?
  - id: taskListsList
    intent: List task lists
    question: Which task lists exist in my mailbox?
  - id: updateTaskList
    intent: Update a task list
    question: How do I rename an existing task list?
  - id: taskList
    intent: Get a task list
    question: What are the details of one task list?
  - id: deleteTaskList
    intent: Delete a task list
    question: How do I delete a task list?
  phrasing_ops: 5
  slug: aurinko-tasklists-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Tasks a work to be done.
  name: Yoxel Tasks API
  phrasing_intents:
  - id: createTask
    intent: Create a task in a task list
    question: How do I add a new task to a task list?
  - id: tasksList
    intent: List tasks in a task list
    question: What tasks are in a given task list?
  - id: updateTask
    intent: Update a task in a task list
    question: How do I mark a task as done or change its due date?
  - id: task
    intent: Get a task from a task list
    question: How do I read one task from a task list?
  - id: deleteTask
    intent: Delete a task from a task list
    question: How do I remove a task from a task list?
  phrasing_ops: 5
  slug: aurinko-tasks-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Sync/delta methods.
  name: Yoxel Task Sync API
  phrasing_intents:
  - id: taskSyncStart
    intent: Start a task list sync
    question: How do I sync a task list for the first time?
  - id: taskSyncUpdated
    intent: Get changed tasks since the last sync
    question: Which tasks have changed since my last sync?
  - id: taskSyncDeleted
    intent: Get deleted tasks since the last sync
    question: Which tasks were deleted since my last sync?
  phrasing_ops: 3
  slug: aurinko-tasksync-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: '`User` is an Aurinko managed entity that your app can leverage to implement user session management. Multiple regular Aurinko accounts can be linked to a `User` however there is always one primary acc'
  name: Yoxel User API
  phrasing_intents:
  - id: getUserInfo
    intent: Get my Aurinko user info
    question: What user info does Aurinko return for the signed-in user?
  - id: updateSettings
    intent: Change my work hours
    question: How do I set my work hours in Aurinko?
  - id: getEndUserAccounts
    intent: List my connected accounts
    question: Which email accounts are connected to my Aurinko user?
  - id: getEndUserAccount
    intent: Get one of my connected accounts
    question: What are the details of a specific account I have connected?
  - id: logoutAccount
    intent: Disconnect and log out of an account
    question: How do I disconnect one of my connected accounts?
  - id: copyAsManaged
    intent: Make an account managed by my organization
    question: How do I hand over an account to my organization?
  - id: logout
    intent: Log out the signed-in user
    question: How do I log out of my Aurinko session?
  phrasing_ops: 7
  slug: aurinko-user-api
- baseURL: https://api.aurinko.io
  baseurl_source: declared
  description: Webhooks allow your application to receive simple notifications when certain events occur. They essentially tell your application that it can run incremental syncs to obtain the changed records (updat
  name: Yoxel Webhooks API
  phrasing_intents:
  - id: subscribe
    intent: Subscribe to push events
    question: How do I get notified when my mailbox changes?
  - id: getSubscriptions
    intent: List push event subscriptions
    question: Which push event subscriptions are set up on my account?
  - id: getSubscription
    intent: Check a push event subscription
    question: Is a particular webhook subscription active?
  - id: unsubscribe
    intent: Remove a push event subscription
    question: How do I stop push notifications for a resource?
  phrasing_ops: 4
  slug: aurinko-webhooks-api
artifact_total: 102
common:
- group: other
  href: https://artifacts.apis.io/aurinko/capabilities/aurinko-capability-edges.yml
  title: Yoxel Business Capability Map
  type: CapabilityMap
  url: capabilities/aurinko-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aurinko/agentic-access/aurinko-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aurinko-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/aurinko/plans/aurinko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aurinko-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aurinko/rules/aurinko-rules.yml
  title: ''
  type: Spectral
  url: rules/aurinko-rules.yml
- group: design
  href: https://artifacts.apis.io/aurinko/json-ld/aurinko-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aurinko-context.jsonld
- group: design
  href: https://artifacts.apis.io/aurinko/vocabulary/aurinko-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aurinko-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aurinko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aurinko/data-model/aurinko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aurinko-data-model.yml
- group: auth
  href: https://artifacts.apis.io/aurinko/authentication/aurinko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aurinko-authentication.yml
- group: design
  href: https://artifacts.apis.io/aurinko/errors/aurinko-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aurinko-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aurinko/conformance/aurinko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aurinko-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aurinko/llms/aurinko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aurinko-llms.txt
- group: agent
  href: https://artifacts.apis.io/aurinko/well-known/aurinko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aurinko-well-known.yml
- group: other
  href: https://artifacts.apis.io/aurinko/hosts/aurinko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aurinko-hosts.yml
- group: other
  href: https://artifacts.apis.io/aurinko/vendors/aurinko-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aurinko-vendors.yml
- group: build
  href: https://artifacts.apis.io/aurinko/packages/aurinko-packages.yml
  title: ''
  type: SDKs
  url: packages/aurinko-packages.yml
- group: build
  href: https://artifacts.apis.io/aurinko/packages/aurinko-packages.yml
  title: ''
  type: Packages
  url: packages/aurinko-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aurinko.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aurinko.io/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://apirefs.aurinko.io/
- group: auth
  href: https://artifacts.apis.io/aurinko/security/aurinko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aurinko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aurinko.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aurinko.io/
- group: company
  title: ''
  type: Blog
  url: https://www.aurinko.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aurinko.io/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aurinko.io/unified-api/
- group: commercial
  href: https://artifacts.apis.io/aurinko/terms/aurinko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aurinko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aurinko/privacy/aurinko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aurinko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aurinko/eligibility/aurinko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aurinko-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aurinko/ai-preferences/aurinko-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aurinko-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aurinko/data-license/aurinko-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aurinko-data-license.yml
created: '2026-10-19'
description: Aurinko provides a unified API platform that integrates email, calendar, contacts, and tasks across major services. Their solution enables developers to streamline inbox integration, automate workflows, and enhance productivity for enterprises. With a free trial and trusted by leading companies, Aurinko aims to simplify communication management through a single, consistent API layer, reducing development overhead and improving user experience.
finops:
- has_sources: true
  method: derived
  name: Yoxel Finops
  primary_unit: seat
  service_category: ''
  slug: aurinko-finops
  template: false
image: https://www.aurinko.io/images/image-logo.png
json_schemas:
- name: AccountSaveResult
  property_count: 4
  slug: aurinko-account-save-result
- name: AccountsPage
  property_count: 4
  slug: aurinko-accounts-page
- name: ApiAccountInDto
  property_count: 18
  slug: aurinko-api-account-in-dto
- name: ApiAccountOutDto
  property_count: 25
  slug: aurinko-api-account-out-dto
- name: BookingAvailableProfilesInDto
  property_count: 5
  slug: aurinko-booking-available-profiles-in-dto
- name: BookingAvailableProfilesOutDto
  property_count: 1
  slug: aurinko-booking-available-profiles-out-dto
- name: BookingInDto
  property_count: 14
  slug: aurinko-booking-in-dto
- name: BookingOutDto
  property_count: 15
  slug: aurinko-booking-out-dto
- name: BookingTimesOutDto
  property_count: 12
  slug: aurinko-booking-times-out-dto
- name: CalendarCreate
  property_count: 3
  slug: aurinko-calendar-create
- name: Calendar
  property_count: 6
  slug: aurinko-calendar
- name: CalendarUpdate
  property_count: 2
  slug: aurinko-calendar-update
- name: CalendarsPage
  property_count: 3
  slug: aurinko-calendars-page
- name: ContactOrId
  property_count: 3
  slug: aurinko-contact-or-id
- name: Contact
  property_count: 19
  slug: aurinko-contact
- name: ContactsPage
  property_count: 4
  slug: aurinko-contacts-page
- name: ConversationDripStatus
  property_count: 11
  slug: aurinko-conversation-drip-status
- name: ConvertDraft
  property_count: 3
  slug: aurinko-convert-draft
- name: CreateMeetingDto
  property_count: 6
  slug: aurinko-create-meeting-dto
- name: CreateMeetingResponse
  property_count: 4
  slug: aurinko-create-meeting-response
- name: DeletedPage
  property_count: 4
  slug: aurinko-deleted-page
- name: DripRequestDTO
  property_count: 5
  slug: aurinko-drip-request-dto
- name: EmailAttachmentContent
  property_count: 1
  slug: aurinko-email-attachment-content
- name: EmailDraftCreateTrackingResponse
  property_count: 6
  slug: aurinko-email-draft-create-tracking-response
- name: EmailMessage
  property_count: 30
  slug: aurinko-email-message
- name: EmailTrackingEventPageNext
  property_count: 4
  slug: aurinko-email-tracking-event-page-next
- name: EmailTrackingEvent
  property_count: 16
  slug: aurinko-email-tracking-event
- name: EmailTrackingPageNext
  property_count: 4
  slug: aurinko-email-tracking-page-next
- name: EndUserAccountDto
  property_count: 26
  slug: aurinko-end-user-account-dto
- name: EndUserAccountsPage
  property_count: 3
  slug: aurinko-end-user-accounts-page
- name: EndUserDto
  property_count: 10
  slug: aurinko-end-user-dto
- name: EndUserSettingsDto
  property_count: 1
  slug: aurinko-end-user-settings-dto
- name: EventOrId
  property_count: 7
  slug: aurinko-event-or-id
- name: Event
  property_count: 24
  slug: aurinko-event
- name: EventsPageNext
  property_count: 3
  slug: aurinko-events-page-next
- name: EventsPage
  property_count: 4
  slug: aurinko-events-page
- name: FollowupConfig
  property_count: 2
  slug: aurinko-followup-config
- name: FollowupRuleAggregateIn
  property_count: 5
  slug: aurinko-followup-rule-aggregate-in
- name: FollowupRuleAggregateOut
  property_count: 6
  slug: aurinko-followup-rule-aggregate-out
- name: FreeBusyRequest
  property_count: 3
  slug: aurinko-free-busy-request
- name: FreeBusySchedulePage
  property_count: 1
  slug: aurinko-free-busy-schedule-page
- name: GroupBookingInDto
  property_count: 15
  slug: aurinko-group-booking-in-dto
- name: GroupBookingOutDto
  property_count: 16
  slug: aurinko-group-booking-out-dto
- name: GroupBookingUpdateDto
  property_count: 15
  slug: aurinko-group-booking-update-dto
- name: MeetingResponse
  property_count: 2
  slug: aurinko-meeting-response
- name: OkResponse
  property_count: 1
  slug: aurinko-ok-response
- name: PreparedAuthToken
  property_count: 1
  slug: aurinko-prepared-auth-token
- name: SeriesInfo
  property_count: 5
  slug: aurinko-series-info
- name: SubscriptionResponse
  property_count: 8
  slug: aurinko-subscription-response
- name: SuggestMeetingTimesRequest
  property_count: 9
  slug: aurinko-suggest-meeting-times-request
- name: SuggestMeetingTimesResponse
  property_count: 2
  slug: aurinko-suggest-meeting-times-response
- name: SyncStatus
  property_count: 3
  slug: aurinko-sync-status
- name: SyncTasksPage
  property_count: 4
  slug: aurinko-sync-tasks-page
- name: TaskCreateResponse
  property_count: 3
  slug: aurinko-task-create-response
- name: TaskCreate
  property_count: 9
  slug: aurinko-task-create
- name: TaskListCreate
  property_count: 1
  slug: aurinko-task-list-create
- name: TaskListPage
  property_count: 3
  slug: aurinko-task-list-page
- name: TaskList
  property_count: 8
  slug: aurinko-task-list
- name: TaskListUpdate
  property_count: 1
  slug: aurinko-task-list-update
- name: Task
  property_count: 16
  slug: aurinko-task
- name: TaskUpdateResponse
  property_count: 3
  slug: aurinko-task-update-response
- name: TaskUpdate
  property_count: 9
  slug: aurinko-task-update
- name: TasksPage
  property_count: 3
  slug: aurinko-tasks-page
- name: TrackingData
  property_count: 16
  slug: aurinko-tracking-data
- name: WorkHoursRequest
  property_count: 1
  slug: aurinko-work-hours-request
- name: WorkHoursResponse
  property_count: 1
  slug: aurinko-work-hours-response
jsonld:
- class_count: 120
  name: Aurinko Context
  property_count: 272
  slug: aurinko-context
layout: provider
modified: '2026-10-19'
name: Yoxel
nav: Providers
network: true
overview: 'Yoxel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Accounts API, Auth API, and 22 more. Tagged areas include Company, Integration, Email, Calendar, and Contacts.


  The Yoxel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Yoxel''s developer surface includes authentication, API reference, documentation, engineering blog, pricing, getting-started guide, and 25 more developer resources.'
plans:
- name: Yoxel Plans Pricing
  plan_count: 6
  slug: aurinko-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Yoxel API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: aurinko-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 53.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.18
  coverage:
    artifact_dirs: 36
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/aurinko/aurinko-2026-11-03T121329.png
security:
- kind: authentication
  name: Yoxel Authentication
  slug: aurinko-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Yoxel Domain Security
  slug: aurinko-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: aurinko-create-meeting
  slug: aurinko-create-meeting
  url: https://artifacts.apis.io/aurinko/skills/aurinko-create-meeting.md
- name: aurinko-manage-contact
  slug: aurinko-manage-contact
  url: https://artifacts.apis.io/aurinko/skills/aurinko-manage-contact.md
- name: aurinko-manage-webhook-subscriptions
  slug: aurinko-manage-webhook-subscriptions
  url: https://artifacts.apis.io/aurinko/skills/aurinko-manage-webhook-subscriptions.md
- name: aurinko-upsert-and-get-account
  slug: aurinko-upsert-and-get-account
  url: https://artifacts.apis.io/aurinko/skills/aurinko-upsert-and-get-account.md
slug: aurinko
tags:
- Company
- Integration
- Email
- Calendar
- Contacts
- Task
website: https://www.aurinko.io/
---
