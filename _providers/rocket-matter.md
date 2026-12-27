---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 170
  human_in_the_loop: 3
  name: Rocket Matter Agentic Access
  operation_count: 341
  slug: rocket-matter-agentic-access
  summary_line: 341 operations · 170 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: How to authenticate against Rocket Matter API
  name: Rocket Matter Authentication API
  phrasing_intents:
  - id: GrantToken
    intent: Get an access token for the API
    question: How do I get an access token using my username and password?
  - id: RefreshToken
    intent: Exchange a refresh token for a new access token
    question: How do I get a fresh access token when my current one expires?
  - id: LogOut
    intent: Revoke a user's tokens
    question: How do I log a user out and revoke their tokens?
  - id: GetNewRefreshToken
    intent: Get a new refresh token from an access token
    question: Can I get a new refresh token from an existing access token?
  - id: RevokeToken
    intent: Revoke a specific access token
    question: How do I revoke a single access token?
  - id: GetMobileAuthenticationCode
    intent: Get a code to authenticate a mobile device
    question: How do I get a temporary code to authenticate my mobile device?
  phrasing_ops: 6
  slug: rocket-matter-authentication-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The Badges API from Rocket Matter — 3 operation(s) for badges.
  name: Rocket Matter Badges API
  phrasing_intents:
  - id: GetCurrentBadge
    intent: Get my current and upcoming badges
    question: What badge am I currently on and which ones come next?
  - id: UserViewBadge
    intent: View a badge by name
    question: How do I look up a badge by its name?
  - id: GetUserBadgeHistory
    intent: Get my badge history
    question: What badges have I earned over time?
  phrasing_ops: 3
  slug: rocket-matter-badges-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: View, add, edit, and delete billable activities.
  name: Rocket Matter Billable Activity API
  phrasing_intents:
  - id: GetBillableActivities
    intent: List a user's billable activities
    question: How do I see the billable time and expenses a user has logged?
  - id: GetFirmBalances
    intent: Get the firm's pending billable balances
    question: What is the firm's total pending billable activity balance?
  - id: SaveBillableTime
    intent: Record a billable time activity
    question: How do I log a new billable time entry for a matter?
  - id: SaveExpense
    intent: Record a billable expense
    question: How do I log a billable expense for a matter?
  - id: GetUnitsBilledForPeriod
    intent: Get a user's billable units for a period
    question: How many billable units has a user earned in a given time period?
  - id: GetUnitsBilledForFirm
    intent: Get the firm's billable units for a period
    question: What is the firm's total billable unit count for a time period?
  - id: GetTimeExpense
    intent: Get a time or expense activity
    question: How do I look up one billable time or expense activity by ID?
  - id: GetActivityTypeId
    intent: Look up an activity's type
    question: How do I tell whether a billable activity is time or an expense?
  phrasing_ops: 11
  slug: rocket-matter-billableactivity-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The BillingTiers API from Rocket Matter — 2 operation(s) for billingtiers.
  name: Rocket Matter Billing Tiers API
  phrasing_intents:
  - id: SaveBillingFeatureInterest
    intent: Save interest in a billing feature
    question: How do I record my interest in a new billing feature?
  - id: GetDefaultBillingTiers
    intent: Get the default billing tiers
    question: What are the default billing tiers for my install?
  phrasing_ops: 2
  slug: rocket-matter-billingtiers-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: View, create, and delete calendar events.
  name: Rocket Matter Calendar Entries API
  phrasing_intents:
  - id: GetUpcomingEventsForMatter
    intent: List upcoming events for a matter
    question: What appointments are coming up for a specific matter?
  - id: SyncEvents
    intent: Sync calendar events with Outlook
    question: How do I sync calendar events with the Rocket Matter Outlook plugin?
  - id: GetUpcomingEventsForUser
    intent: List upcoming events for the current user
    question: What appointments are on my calendar this week?
  - id: SaveCalendarEntry
    intent: Create a calendar event
    question: How do I add a new appointment to the calendar?
  - id: CheckContactAvailability
    intent: Check a contact's calendar availability
    question: Is a contact free for a meeting between two dates?
  - id: GetCalendarEntry
    intent: Get a calendar event
    question: What are the details of a specific appointment?
  - id: DeleteCalendarEntry
    intent: Delete a calendar event
    question: How do I delete an appointment?
  - id: GetCalendarEntriesForDateRange
    intent: List calendar events for a date range
    question: Which appointments are scheduled for a given date range?
  phrasing_ops: 9
  slug: rocket-matter-calendarentries-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: View, create, and delete clients.
  name: Rocket Matter Clients API
  phrasing_intents:
  - id: Save
    intent: Create a new client
    question: How do I add a new client with all their details?
  - id: CreateClientFromString
    intent: Create a client from a name
    question: Can I create a client from just a name?
  - id: GetCountries
    intent: List countries for new clients
    question: Which countries can I set as a client's country?
  - id: GetAllClients
    intent: List all clients
    question: Who are all the clients in the system?
  - id: Search
    intent: Search existing clients
    question: How do I find an existing client by keyword?
  - id: SearchClientAndPotentialClients
    intent: Search clients and potential clients
    question: Can I search both current and potential clients together?
  - id: SearchClientIncludePendingClients
    intent: Search clients and pending clients
    question: How do I search existing clients along with pending ones?
  - id: GetClientByCode
    intent: Find a client by name
    question: How do I look up a client by name?
  phrasing_ops: 10
  slug: rocket-matter-clients-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The Communicator API from Rocket Matter — 18 operation(s) for communicator.
  name: Rocket Matter Communicator API
  phrasing_intents:
  - id: DeleteChannel
    intent: Delete a communicator channel
    question: How do I delete a channel I created in Communicator?
  - id: SetEmailAlertReminder
    intent: Set email alert reminders (obsolete)
    question: Can I still turn on email alert reminders for new messages?
  - id: DeleteMessage
    intent: Delete a direct or channel message
    question: How do I delete a message I sent in a channel?
  - id: EditMessage
    intent: Edit a message I sent
    question: How do I correct a typo in a message I already sent?
  - id: MatterChannelSubscription
    intent: Subscribe or unsubscribe from matter channels
    question: How do I subscribe to a matter channel?
  - id: GeFileUploadUrl
    intent: Get file upload URLs for a matter
    question: How do I get upload URLs to attach files to a matter?
  - id: GetChannelInfo
    intent: Get info about a communicator channel
    question: What is the summary info for a specific channel?
  - id: GetChannelsIBelongTo
    intent: List channels I belong to
    question: Which channels am I a member of?
  phrasing_ops: 18
  slug: rocket-matter-communicator-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: View, edit, create, and delete contacts.
  name: Rocket Matter Contacts API
  phrasing_intents:
  - id: DeleteContactCustomField
    intent: Delete a contact's custom fields
    question: How do I remove custom fields from a contact?
  - id: SaveContactCustomFields
    intent: Create or update a contact's custom fields
    question: How do I add a custom field to a contact?
  - id: GetContactCustomFields
    intent: View a contact's custom fields
    question: What custom fields are set on a contact?
  - id: GetClientByCode
    intent: Find a client by client code
    question: How do I look up a client using their client code?
  - id: IsReceivingInvoicesBySpecifiedEmailType
    intent: Check where a contact receives invoices
    question: Does a contact get invoices at home or work email?
  - id: UpdateShareInvoiceSettingsToOtherEmail
    intent: Change a contact's invoice email preference
    question: How do I make a contact receive invoices at a different email?
  - id: GetContactByID
    intent: Get a contact by ID
    question: How do I fetch a contact's details from their ID?
  - id: GetPersonContacts
    intent: List all person contacts
    question: Which contacts are people rather than firms?
  phrasing_ops: 20
  slug: rocket-matter-contacts-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The CourtRules API from Rocket Matter — 12 operation(s) for courtrules.
  name: Rocket Matter Court Rules API
  phrasing_intents:
  - id: TriggerMockDeadlineUpdate
    intent: Simulate a court rule event change
    question: Can I trigger a mock deadline update to test email notifications?
  - id: GetMatterCourtRuleEvents
    intent: List a matter's remaining court rule events
    question: What court rule events are left on a matter?
  - id: GetCourtRule
    intent: Get a jurisdiction's court rule
    question: What are the deadlines for a specific jurisdiction?
  - id: DeleteMatterCourtRule
    intent: Remove a matter's court rule
    question: Can I disassociate a court rule from a matter?
  - id: GetMatterCourtRules
    intent: List a matter's court rules
    question: Which calculated deadlines are attached to a matter?
  - id: AddMatterCourtRule
    intent: Attach a court rule to a matter
    question: Can I bind a calculated court rule to a matter?
  - id: CalculateDeadlines
    intent: Calculate recommended deadlines for a matter
    question: What deadlines would a jurisdiction recommend for a matter?
  - id: GetTriggerEvents
    intent: List trigger events for a tool set
    question: What trigger events exist for a tool set?
  phrasing_ops: 12
  slug: rocket-matter-courtrules-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Attorney matter discounts.
  name: Rocket Matter Discounts API
  phrasing_intents:
  - id: Save
    intent: Create or update a discount configuration
    question: How do I set up a discount for a matter?
  - id: GetAll
    intent: List all discount configurations
    question: Which discount configurations are set up?
  phrasing_ops: 2
  slug: rocket-matter-discounts-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The Documents API from Rocket Matter — 22 operation(s) for documents.
  name: Rocket Matter Documents API
  phrasing_intents:
  - id: UploadDocument
    intent: Upload a document to a matter
    question: How do I upload a file into a matter's document folder?
  - id: GetDocumentsInPath
    intent: List documents in a folder path
    question: Which documents are in a particular folder of a matter?
  - id: Save
    intent: Save a document to a matter directory
    question: How do I save a document to a directory on a matter?
  - id: GetDocument
    intent: Get a document by ID
    question: How do I fetch a document by its ID?
  - id: GetDirectories
    intent: List a matter's document folders
    question: What folders exist in a matter's document storage?
  - id: MoveDocumentsToFolder
    intent: Move documents to a folder
    question: How do I move several documents into a folder?
  - id: RenameFolder
    intent: Rename a folder
    question: How do I rename a document folder?
  - id: GetInvoicedDocuments
    intent: List documents invoiced with a given document
    question: Which documents were invoiced together with a particular document?
  phrasing_ops: 22
  slug: rocket-matter-documents-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Document template operations.
  name: Rocket Matter Document Templates API
  phrasing_intents:
  - id: GetDocumentTemplates
    intent: Find document templates by name or tags
    question: How do I find a document template by name or tag?
  - id: DeleteDocumentTemplate
    intent: Delete a document template
    question: How do I delete a document template?
  phrasing_ops: 2
  slug: rocket-matter-documenttemplates-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The DropBox API from Rocket Matter — 1 operation(s) for dropbox.
  name: Rocket Matter Drop Box API
  phrasing_intents:
  - id: GetDropBoxUri
    intent: Get a Dropbox authorization link
    question: How do I connect my Dropbox account to Rocket Matter?
  phrasing_ops: 1
  slug: rocket-matter-dropbox-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The Features API from Rocket Matter — 2 operation(s) for features.
  name: Rocket Matter Features API
  phrasing_intents:
  - id: GetFirmFeatures
    intent: Check which features are enabled for my firm
    question: Which features are turned on for my law firm?
  - id: SetDocumentVersions
    intent: Enable or disable document versions
    question: How do I turn on document versioning?
  phrasing_ops: 2
  slug: rocket-matter-features-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The FirmRoles API from Rocket Matter — 7 operation(s) for firmroles.
  name: Rocket Matter Firm Roles API
  phrasing_intents:
  - id: GetFirmRoles
    intent: List user roles in the firm
    question: Which user roles exist in our firm?
  - id: SaveFirmRoles
    intent: Save a batch of user roles
    question: How do I bulk-save roles for several users at once?
  - id: SaveFirmRole
    intent: Save a single user role
    question: Can I add one new role for a user?
  - id: DeleteFirmRole
    intent: Delete a user role
    question: How do I remove a user role?
  - id: FirmRolesRatesCanEdit
    intent: Check if a user can edit rates
    question: Can this user edit firm role rates?
  - id: GetClientRoleRates
    intent: Get rates for client roles
    question: What rates are set for client roles?
  - id: SaveClientRoleRates
    intent: Save client role rates
    question: How do I save rates for client roles?
  phrasing_ops: 7
  slug: rocket-matter-firmroles-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The Google API from Rocket Matter — 2 operation(s) for google.
  name: Rocket Matter Google API
  phrasing_intents:
  - id: Connected
    intent: Check whether Google Calendar is connected
    question: Is Google Calendar connected for my account?
  - id: SyncCalendar
    intent: Sync Google Calendar
    question: How do I sync my Google Calendar with Rocket Matter?
  phrasing_ops: 2
  slug: rocket-matter-google-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The Interests API from Rocket Matter — 3 operation(s) for interests.
  name: Rocket Matter Interests API
  phrasing_intents:
  - id: Save
    intent: Save interest rate settings
    question: How do I set the interest rate configuration for my firm?
  - id: GetAll
    intent: List interest rate configurations
    question: What interest rate configurations are set up for my firm?
  - id: ChargeInterestFees
    intent: Charge interest on matters up to a date
    question: How do I apply interest charges to all matters up to a given date?
  phrasing_ops: 3
  slug: rocket-matter-interests-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The Invoices API from Rocket Matter — 28 operation(s) for invoices.
  name: Rocket Matter Invoices API
  phrasing_intents:
  - id: SaveRetainerRequest
    intent: Send a retainer request email
    question: How do I ask a client to pay a retainer?
  - id: DestoryPaymentPlanChargetoken
    intent: Destroy a payment plan charge token
    question: How do I remove a charge token from a payment plan?
  - id: GetCustomPaymentPlanReceiptEmail
    intent: Get the custom payment plan receipt email
    question: What custom receipt email does the firm use for payment plans?
  - id: SetCustomPaymentPlanReceiptEmail
    intent: Set the custom payment plan receipt email
    question: How do I change where payment plan receipts are sent?
  - id: GetRequestRetainerPaymentEmail
    intent: Get the request retainer payment email
    question: What email does the firm use to request retainer payments?
  - id: GetCustomRefundEmail
    intent: Get the custom refund email
    question: Where does the firm send refund confirmation emails?
  - id: SetCustomRefundEmail
    intent: Set the custom refund email
    question: How do I change where refund confirmations go?
  - id: ProcessRefund
    intent: Process a refund
    question: How do I refund a transaction?
  phrasing_ops: 28
  slug: rocket-matter-invoices-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The Matters API from Rocket Matter — 22 operation(s) for matters.
  name: Rocket Matter Matters API
  phrasing_intents:
  - id: DeleteMatterCustomField
    intent: Delete matter custom fields
    question: How do I remove custom fields from a matter?
  - id: SaveMatterCustomFields
    intent: Add or update matter custom fields
    question: How do I add a custom field to a matter?
  - id: GetMatterCustomFields
    intent: Get a matter's custom fields
    question: What custom fields are set on a matter?
  - id: SaveMatterSharedInvoiceSettings
    intent: Set who gets a matter's invoices
    question: How do I share a matter's invoices with a contact?
  - id: GetMatterSharedInvoiceSettings
    intent: Get a matter's invoice sharing settings
    question: Who is set to receive a matter's invoices?
  - id: GetMatterNextTemplateByStatusSelection
    intent: Suggest the next matter template
    question: What template should a matter move to next?
  - id: Get
    intent: Get a matter's custom fields
    question: How do I pull all custom fields stored against a matter?
  - id: Save
    intent: Create or update a matter
    question: How do I create a new matter?
  phrasing_ops: 22
  slug: rocket-matter-matters-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Manages the date options for a matter template.
  name: Rocket Matter Matter Template Date Options API
  phrasing_intents:
  - id: GetAll
    intent: List all matter template date options
    question: What date options are available for matter templates?
  - id: GetByGroup
    intent: List date options for an event, task or matter detail
    question: What date options exist for a matter event?
  - id: GetMatterTemplateDateOptionDetails
    intent: List date options grouped by action type
    question: How are matter template date options grouped by action type?
  - id: Get
    intent: Get a matter template date option by ID
    question: How do I fetch one matter template date option by its ID?
  phrasing_ops: 4
  slug: rocket-matter-mattertemplatedateoptions-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Handles cascading milestone dependencies with tasks and events created from matter templates.
  name: Rocket Matter Matter Template Milestone Actions API
  phrasing_intents:
  - id: GetActionForItem
    intent: Get a milestone's dependency
    question: What does a given event or task depend on in a matter template?
  - id: DetachMilestoneAction
    intent: Remove a milestone dependency
    question: How do I unlink a task from the event it depends on?
  - id: CheckMilestoneUpdateStatus
    intent: Check if a milestone can be updated
    question: Can I change a milestone's date if it depends on another task?
  - id: RemoveChildMilestoneActionItems
    intent: Remove all child dependencies
    question: How do I disassociate every child dependency from a milestone?
  - id: UpdateChildMilestoneDates
    intent: Cascade a milestone date to its children
    question: Can I push a milestone date change down to every dependent task?
  phrasing_ops: 5
  slug: rocket-matter-mattertemplatemilestoneactions-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Manage creating, editing and deleting matter templates.
  name: Rocket Matter Matter Templates API
  phrasing_intents:
  - id: Exists
    intent: Check whether a matter template name exists
    question: Is a matter template with a given name already in use?
  - id: GetFutureDate
    intent: Calculate a future date from a template
    question: How do I calculate a date in the future for a matter template?
  - id: GetAll
    intent: Get matter templates with tasks and events
    question: How do I see every matter template with its tasks and events?
  - id: GetAllBase
    intent: List matter templates with basic info only
    question: Can I get just the names and task counts of matter templates?
  - id: Save
    intent: Save or update a matter template
    question: How do I save a new matter template?
  - id: GetNewMatterFromTemplate
    intent: Build a blank matter from a template
    question: Can I build a new matter from a template without saving it?
  - id: Get
    intent: Get one matter template
    question: How do I fetch a single matter template by ID?
  - id: Delete
    intent: Delete a matter template
    question: How do I delete a matter template?
  phrasing_ops: 11
  slug: rocket-matter-mattertemplates-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The MatterTypes API from Rocket Matter — 1 operation(s) for mattertypes.
  name: Rocket Matter Matter Types API
  phrasing_intents:
  - id: Get
    intent: Get a matter type
    question: What type is a given matter?
  phrasing_ops: 1
  slug: rocket-matter-mattertypes-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Phone message operations.
  name: Rocket Matter Messages API
  phrasing_intents:
  - id: SavePhoneMessage
    intent: Save a phone message activity
    question: How do I record a phone call with a client as an activity?
  - id: GetPhoneMessage
    intent: View a phone message activity
    question: How do I look up a phone message I saved?
  phrasing_ops: 2
  slug: rocket-matter-messages-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Manage mobile device-specific actions.
  name: Rocket Matter Mobile API
  phrasing_intents:
  - id: SaveUserToken
    intent: Save a mobile device token
    question: How do I register a mobile device's push token so it can receive notifications?
  - id: GetUserNotifications
    intent: Get push notifications for a device
    question: What push notifications are waiting on a mobile device?
  - id: DeleteUserNotification
    intent: Delete a push notification
    question: How do I remove a specific push notification from a user's device?
  - id: ReadUserNotification
    intent: Mark a push notification as read
    question: How do I mark a push notification as read?
  - id: SetUserMobilePin
    intent: Set a mobile PIN for a device
    question: How do I set a PIN for a mobile device?
  - id: GetAuthenticationToken
    intent: Generate a mobile authentication token
    question: How do I get a device authentication token that never expires?
  - id: ClearAuthenticationToken
    intent: Remove a mobile authentication token
    question: How do I clear the authentication token from a mobile device?
  phrasing_ops: 7
  slug: rocket-matter-mobile-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Manages Office 365 integration.
  name: Rocket Matter Office API
  phrasing_intents:
  - id: OfficeConfigured
    intent: Check whether Office 365 sync is configured
    question: Is my Office 365 integration set up and enabled?
  - id: SyncOutlookEmail
    intent: Save an Outlook email into Rocket Matter
    question: How do I bring an email from Outlook into the system?
  - id: GetOutlookEmail
    intent: Get an Outlook email by its ID
    question: How do I fetch an email from Office 365 by its ID?
  - id: CanSyncEmail
    intent: Check whether an email can be synced from Outlook
    question: Can I sync a particular email from Office 365 before saving it?
  - id: UpdateOfficeUserSetting
    intent: Update Office 365 sync settings
    question: How do I turn off calendar sync for Office 365?
  - id: GetOfficeUrl
    intent: Get the Office 365 OAuth URL
    question: Where do I get the OAuth URL for connecting Office 365?
  - id: DisconnectOffice
    intent: Disconnect the Office 365 account
    question: How do I unlink the user's Office 365 account?
  phrasing_ops: 7
  slug: rocket-matter-office-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The OriginSystem API from Rocket Matter — 23 operation(s) for originsystem.
  name: Rocket Matter Origin System API
  phrasing_intents:
  - id: GetUserOperations
    intent: Get the user's permissions
    question: Which permissions does the current user have?
  - id: DeleteRole
    intent: Delete a permission role
    question: How do I remove a permission role?
  - id: GetRoles
    intent: List permission roles
    question: What permission roles are configured?
  - id: GetRole
    intent: Get a permission role
    question: What permissions does a specific role grant?
  - id: GetRoleUsersForPermissions
    intent: List users assigned to a role
    question: Which users have a given permission role?
  - id: GetRolePermissions
    intent: List permissions of a role
    question: What permissions are included in a role?
  - id: GetUsersForPermissions
    intent: List users for permission configuration
    question: Which users can be assigned permissions?
  - id: GetPermissions
    intent: List all system permissions
    question: What system permissions are available?
  phrasing_ops: 23
  slug: rocket-matter-originsystem-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Manages the Quickbooks Online integration.
  name: Rocket Matter Quickbooks API
  phrasing_intents:
  - id: Connect
    intent: Reconnect to QuickBooks Online
    question: How do I reconnect Rocket Matter to the QuickBooks Online account I disconnected?
  - id: Prepared
    intent: Check if QuickBooks sync is prepared
    question: Is the QuickBooks Online integration ready to sync?
  - id: GetBuckets
    intent: List QuickBooks buckets available for sync
    question: Which QuickBooks Online buckets can I sync matters and expenses into?
  - id: Disconnect
    intent: Disconnect from QuickBooks Online
    question: How do I disconnect Rocket Matter from QuickBooks Online?
  - id: Configure
    intent: Set up the QuickBooks Online integration
    question: What do I call to connect Rocket Matter to QuickBooks Online?
  - id: Connected
    intent: Check the QuickBooks connection status
    question: Is the QuickBooks Online integration currently connected?
  - id: Sync
    intent: Start a QuickBooks sync
    question: How do I sync matters and expenses to QuickBooks Online?
  - id: RevertLastSync
    intent: Undo the last QuickBooks sync
    question: How do I undo the most recent QuickBooks sync?
  phrasing_ops: 13
  slug: rocket-matter-quickbooks-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Operations for user hourly rates.
  name: Rocket Matter Rates API
  phrasing_intents:
  - id: GetMatterCustomRates
    intent: Get hourly rates for matters
    question: What hourly rates are set for a matter?
  - id: SaveCustomRateConfig
    intent: Set or update hourly rates for matters
    question: How do I set hourly rates for a matter?
  - id: DeleteMatterRates
    intent: Delete hourly rates for matters
    question: How do I remove hourly rates from a matter?
  phrasing_ops: 3
  slug: rocket-matter-rates-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The RecurringBilling API from Rocket Matter — 6 operation(s) for recurringbilling.
  name: Rocket Matter Recurring Billing API
  phrasing_intents:
  - id: cancelPaymentPlan
    intent: Cancel a matter's payment plan
    question: How do I stop a client's recurring payment plan?
  - id: updatePaymentPlanChargeToken
    intent: Update a payment plan's charge token
    question: How do I replace the card on a recurring payment plan?
  - id: getMatterPaymentPlan
    intent: Get a matter's active payment plan
    question: What are the payment terms set up for a matter?
  - id: CommitPlan
    intent: Activate a payment plan
    question: How do I turn a draft payment plan into an active one?
  - id: GeneratePaymentPlan
    intent: Generate a payment plan schedule
    question: How do I build a payment schedule from a plan configuration?
  - id: UpdatePlanNotification
    intent: Update payment failure notifications for a plan
    question: How do I change who gets notified when a payment fails?
  phrasing_ops: 6
  slug: rocket-matter-recurringbilling-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Operations for running reports.
  name: Rocket Matter Reports API
  phrasing_intents:
  - id: RunReport
    intent: Run a report by name
    question: How do I run a report by its name?
  - id: GetReportSummary
    intent: View a report's summary
    question: What summary does a report show?
  - id: GetUserReportPreference
    intent: Get a user's saved report filters
    question: What report filters has a user saved?
  - id: SaveUserReportPreference
    intent: Save or update a user's report filters
    question: How do I save a user's report filter preferences?
  - id: GetReportMetaData
    intent: View a report's metadata
    question: What metadata is available for a report?
  phrasing_ops: 5
  slug: rocket-matter-reports-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Search for Contacts, Clients, Matters, Activities, Tags, ContactCustomFields, and MatterCustomFields.
  name: Rocket Matter Search API
  phrasing_intents:
  - id: SearchOccurenceForType
    intent: Search records of a given type
    question: How do I find a specific record type in Rocket Matter?
  - id: GlobalSearch
    intent: Search the account for a keyword
    question: Can I search my whole account for a keyword regardless of record type?
  phrasing_ops: 2
  slug: rocket-matter-search-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Operations to create new Rocket Matter accounts.
  name: Rocket Matter Signup API
  phrasing_intents:
  - id: CreateAccount
    intent: Create a new account with a credit card
    question: How do I sign up for a new Rocket Matter account and pay with a credit card?
  - id: RespondToAgreement
    intent: Accept the terms of use agreement
    question: What do I need to do before I can access my new account?
  - id: FirstTimeUserInfo
    intent: Submit first-time user information
    question: What user information is required to create a new account?
  phrasing_ops: 3
  slug: rocket-matter-signup-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The SurchargeRates API from Rocket Matter — 5 operation(s) for surchargerates.
  name: Rocket Matter Surcharge Rates API
  phrasing_intents:
  - id: GetAll
    intent: List all surcharge rates
    question: What surcharge rates are set up in Rocket Matter?
  - id: Save
    intent: Create a surcharge rate
    question: How do I add a new surcharge rate?
  - id: Delete
    intent: Delete a surcharge rate
    question: How do I remove a surcharge rate?
  - id: Search
    intent: Search surcharge rates by name
    question: Which surcharge rates match a name?
  - id: Get
    intent: Get a surcharge rate by ID
    question: How do I look up one surcharge rate by its ID?
  phrasing_ops: 5
  slug: rocket-matter-surchargerates-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Tags can be attached to contacts, documents, matters and events in order to group, sort, and find related items.
  name: Rocket Matter Tags API
  phrasing_intents:
  - id: Search
    intent: Search items by tag
    question: How do I find all items tagged with a certain keyword?
  - id: AddTag
    intent: Add a tag to an item
    question: How do I tag a client or matter with a new label?
  - id: RemoveTag
    intent: Remove a tag from an item
    question: How do I untag a client or matter?
  phrasing_ops: 3
  slug: rocket-matter-tags-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Operations for user tasks. All tasks must be assigned to a user but are not required to be attached to a matter.
  name: Rocket Matter Tasks API
  phrasing_intents:
  - id: GetTasksForMatter
    intent: List a matter's tasks
    question: What tasks are assigned to a specific matter?
  - id: GetTasksByFilter
    intent: Search tasks by filter
    question: How do I find tasks matching a status and due date?
  - id: GetTaskByActivityId
    intent: Get a task by ID
    question: How do I fetch one task by its activity ID?
  - id: Save
    intent: Create or update a task
    question: How do I create a new task?
  - id: Delete
    intent: Delete a task
    question: How do I delete a task?
  - id: GetCommonTags
    intent: List tasks by tag
    question: Which tasks share a particular tag?
  phrasing_ops: 6
  slug: rocket-matter-tasks-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Operations for managing tax rates.
  name: Rocket Matter Tax Rates API
  phrasing_intents:
  - id: GetAll
    intent: List all tax rates
    question: What tax rates are configured in Rocket Matter?
  - id: Save
    intent: Create or update a tax rate
    question: How do I add a new tax rate?
  - id: Delete
    intent: Delete a tax rate
    question: How do I remove a tax rate?
  - id: Search
    intent: Find tax rates by description
    question: Which tax rates have a description matching a word?
  - id: Get
    intent: Get a tax rate by ID or description
    question: How do I look up a tax rate by its ID?
  phrasing_ops: 5
  slug: rocket-matter-taxrates-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The TimeOptions API from Rocket Matter — 2 operation(s) for timeoptions.
  name: Rocket Matter Time Options API
  phrasing_intents:
  - id: GetAll
    intent: List available time slots
    question: What time slots are available for booking?
  - id: GetNextTimes
    intent: Get the next available time slot
    question: What time slot comes next after a given time?
  phrasing_ops: 2
  slug: rocket-matter-timeoptions-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Operations for timer activities to track billable time worked.
  name: Rocket Matter Timer API
  phrasing_intents:
  - id: Start
    intent: Start a time tracking timer
    question: How do I start a new time tracking timer?
  - id: Pause
    intent: Pause an active timer
    question: How do I pause a timer that is already running?
  - id: Bill
    intent: Bill and delete a timer
    question: How do I bill a client for time tracked on a timer?
  - id: Get
    intent: View a timer activity
    question: Can I look up one timer activity by its ID?
  - id: GetAllNonBilledForUser
    intent: List a user's unbillable timers
    question: Which timers have I started but not yet billed?
  - id: Save
    intent: Save a timer's details
    question: How do I save changes to a timer I'm editing?
  - id: Delete
    intent: Delete a timer activity
    question: How do I delete a timer activity I no longer need?
  - id: GetEvenIfDeleted
    intent: Retrieve a deleted timer
    question: Can I still look up a timer after it was deleted?
  phrasing_ops: 8
  slug: rocket-matter-timer-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Client trust accounts to hold retainer funds.
  name: Rocket Matter Trust API
  phrasing_intents:
  - id: TrustDetailsForMatter
    intent: Get trust account details for a matter
    question: How much money is in a client's trust account for a matter?
  phrasing_ops: 1
  slug: rocket-matter-trust-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Operations to configure and manage SMS two-factor authentication for user login security.
  name: Rocket Matter Two Factor Authentication API
  phrasing_intents:
  - id: EnableTwoFactorAuthentication
    intent: Turn on two-factor authentication
    question: How do I turn on two-factor authentication for my account?
  - id: GenerateTwoFactorAuthenticationQRCode
    intent: Generate a QR code for two-factor
    question: How do I generate a QR code for two-factor authentication?
  - id: GetTwoFactorAuthenticationSecretKey
    intent: Get the 2FA secret key
    question: Where do I get the secret key for two-factor authentication?
  - id: GetTwoFactorAuthenticationCode
    intent: Get a two-factor code from a secret key
    question: How do I get a two-factor code using my secret key?
  - id: VerifyAndEnableTwoFactorAuthentication
    intent: Verify and enable two-factor authentication
    question: How do I verify a two-factor code and finish enabling 2FA?
  - id: VerifyTwoFactorAuthentication
    intent: Verify a two-factor code
    question: How do I verify a two-factor code without enabling 2FA?
  - id: VerifyTwoFactorSmsCode
    intent: Verify an SMS two-factor code
    question: How do I verify the SMS code sent to my phone?
  - id: GetTwoFactorAuthenticationSetupStatus
    intent: Check two-factor setup status
    question: Is two-factor authentication fully set up yet?
  phrasing_ops: 20
  slug: rocket-matter-twofactorauthentication-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: Operations to manage Rocket Matter users.
  name: Rocket Matter Users API
  phrasing_intents:
  - id: Search
    intent: Search users by name
    question: How do I find a user by typing part of their name?
  - id: Get
    intent: Get a user by ID
    question: How do I look up a single user when I have their ID?
  - id: GetCurrentUser
    intent: Get the logged-in user
    question: How do I get the user details of the person who is currently signed in?
  - id: GetByFullName
    intent: Find a user by full name
    question: How do I find a user when I know their full name?
  - id: GetByInitials
    intent: Find a user by initials
    question: How do I find a user when I only know their initials?
  - id: SetUserPreference
    intent: Set a user preference
    question: How do I change a user's preference setting?
  - id: GetUserPreference
    intent: Get a user's preference settings
    question: What preference settings does a user have?
  - id: GetActiveUsers
    intent: List active users
    question: Who are the active users in the system?
  phrasing_ops: 12
  slug: rocket-matter-users-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The Validations API from Rocket Matter — 1 operation(s) for validations.
  name: Rocket Matter Validations API
  phrasing_intents:
  - id: GetAll
    intent: List validations rules and mappings
    question: What validation rules and mappings are configured?
  phrasing_ops: 1
  slug: rocket-matter-validations-api
- baseURL: https://developer.rocketmatter.com/API_V2
  baseurl_source: declared
  description: The WorkFlow API from Rocket Matter — 4 operation(s) for workflow.
  name: Rocket Matter Work Flow API
  phrasing_intents:
  - id: AddEditWorkflowStatus
    intent: Add or edit a workflow status
    question: How do I create a new workflow status for matters?
  - id: ApplyNewMatterWorkFlowStatus
    intent: Apply a workflow status to a matter
    question: How do I move a matter to a new workflow status?
  - id: GetMatterCurrentWorkFlowStatus
    intent: Get a matter's current workflow status
    question: What workflow status is a matter currently in?
  - id: GetMatterWorkFLowStatuses
    intent: List workflow statuses for matters
    question: Which workflow statuses are configured for matters?
  phrasing_ops: 4
  slug: rocket-matter-workflow-api
artifact_total: 50
common:
- group: other
  href: https://artifacts.apis.io/rocket-matter/capabilities/rocket-matter-capability-edges.yml
  title: Rocket Matter Business Capability Map
  type: CapabilityMap
  url: capabilities/rocket-matter-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rocketmatter.com/terms-and-conditions/
- group: agent
  href: https://artifacts.apis.io/rocket-matter/agentic-access/rocket-matter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rocket-matter-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rocket-matter/plans/rocket-matter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rocket-matter-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rocket-matter/rules/rocket-matter-rules.yml
  title: ''
  type: Spectral
  url: rules/rocket-matter-rules.yml
- group: design
  href: https://artifacts.apis.io/rocket-matter/vocabulary/rocket-matter-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rocket-matter-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rocket-matter/data-model/rocket-matter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rocket-matter-data-model.yml
- group: design
  href: https://artifacts.apis.io/rocket-matter/errors/rocket-matter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rocket-matter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rocket-matter/conformance/rocket-matter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rocket-matter-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rocket-matter/well-known/rocket-matter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rocket-matter-well-known.yml
- group: other
  href: https://artifacts.apis.io/rocket-matter/hosts/rocket-matter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rocket-matter-hosts.yml
- group: other
  href: https://artifacts.apis.io/rocket-matter/vendors/rocket-matter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rocket-matter-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.rocketmatter.com/features/security/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.rocketmatter.com/
- group: auth
  href: https://artifacts.apis.io/rocket-matter/security/rocket-matter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocket-matter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rocketmatter.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rocketmatter.com/free-trial/
- group: operate
  title: ''
  type: Support
  url: https://support.rocketmatter.com/
- group: company
  title: ''
  type: Blog
  url: https://www.rocketmatter.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rocketmatter.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.rocketmatter.com/free-trial/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rocketmatter.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/rocket-matter/privacy/rocket-matter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rocket-matter-privacy-policy.yml
created: '2026-09-23'
description: Rocket Matter provides cloud‑based legal practice management software for law firms of all sizes. The platform combines case management, time tracking, billing, document automation, and client collaboration tools into a single, secure solution. Founded in 2008, Rocket Matter helps firms streamline workflows, improve client service, and increase profitability through an intuitive, modern interface and robust integrations.
finops:
- has_sources: true
  method: derived
  name: Rocket Matter Finops
  primary_unit: user
  service_category: ''
  slug: rocket-matter-finops
  template: false
image: https://www.rocketmatter.com/wp-content/uploads/2025/03/ABA.png
layout: provider
modified: '2026-09-23'
name: Rocket Matter
nav: Providers
network: true
overview: 'Rocket Matter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Authentication API, Badges API, Billable Activity API, and 41 more. Tagged areas include Company, Legal Tech, Software-as-a-Service, Practice Management, and Cloud.


  The Rocket Matter catalog on APIs.io includes 1 Spectral governance ruleset.


  Rocket Matter''s developer surface includes API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Rocket Matter Plans Pricing
  plan_count: 12
  slug: rocket-matter-plans-pricing
- name: Rocket Matter Price Estimates
  plan_count: 0
  slug: rocket-matter-price-estimates
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Rocket Matter API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: rocket-matter-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.65
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 48.6
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 44
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rocket-matter/rocket-matter-2026-10-11T125407.png
security:
- kind: domain-security
  name: Rocket Matter Domain Security
  slug: rocket-matter-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rocket-matter
tags:
- Company
- Legal Tech
- Software-as-a-Service
- Practice Management
- Cloud
website: https://www.rocketmatter.com/
---
