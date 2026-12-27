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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 396
  human_in_the_loop: 16
  name: Reclaim.ai Agentic Access
  operation_count: 726
  slug: reclaim-ai-agentic-access
  summary_line: 726 operations · 396 acting · 16 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The account-time-schemes API from Reclaim.ai — 2 operation(s) for account-time-schemes.
  name: Reclaim.ai Account Time Schemes API
  phrasing_intents:
  - id: fetchAccountTimeSchemes
    intent: List account time schemes
    question: Which time schemes are set up for my account?
  - id: createAccountTimeScheme
    intent: Create an account time scheme
    question: How do I define a new time scheme for my account?
  - id: patchAccountTimeScheme
    intent: Update an account time scheme
    question: Can I rename an existing time scheme?
  phrasing_ops: 3
  slug: reclaim-ai-account-time-schemes-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The accounts API from Reclaim.ai — 9 operation(s) for accounts.
  name: Reclaim.ai Accounts API
  phrasing_intents:
  - id: list
    intent: List all accounts
    question: Which accounts are connected to Reclaim?
  - id: getAllCalendars
    intent: List all calendars across accounts
    question: What calendars exist across all my accounts?
  - id: validateAll
    intent: Validate all accounts
    question: How do I validate every account at once?
  - id: getCalendars
    intent: List calendars for an account
    question: Which calendars are connected to a specific account?
  - id: setAvailability
    intent: Set the connected calendar for an account
    question: How do I set which calendar an account uses for availability?
  - id: postConnectedCalendar
    intent: Connect a calendar to an account
    question: How do I connect a new calendar to an account?
  - id: getConnectedCalendar
    intent: Get a connected calendar
    question: What type and status is a specific connected calendar?
  - id: putConnectedCalendar
    intent: Update a connected calendar
    question: How do I change the settings of a connected calendar?
  phrasing_ops: 12
  slug: reclaim-ai-accounts-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The action-items API from Reclaim.ai — 1 operation(s) for action-items.
  name: Reclaim.ai Action Items API
  phrasing_intents:
  - id: actionItems_create
    intent: Create action items from tasks
    question: How do I turn tasks from my calendar into action items?
  phrasing_ops: 1
  slug: reclaim-ai-action-items-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The actions API from Reclaim.ai — 41 operation(s) for actions.
  name: Reclaim.ai Actions API
  phrasing_intents:
  - id: addTime
    intent: Add time to a task
    question: How do I add time to a task in Reclaim?
  - id: clearHabitTimePolicyExceptions
    intent: Clear habit time policy exceptions
    question: How do I clear the time policy exceptions on a habit?
  - id: clearOneOnOneTimePolicyExceptions
    intent: Clear one-on-one time policy exceptions
    question: How do I clear the time policy exceptions on a one-on-one?
  - id: clearTaskTimePolicyExceptions
    intent: Clear task time policy exceptions
    question: How do I clear the time policy exceptions on a task?
  - id: doneHabit
    intent: Mark a habit as done
    question: How do I mark a habit as done?
  - id: doneTask
    intent: Mark a task as done
    question: How do I mark a task as done?
  - id: changeCategory
    intent: Change an event's category
    question: How do I change the category of an event?
  - id: moveEvent
    intent: Move an event to a new time
    question: How do I move an event to a different start and end time?
  phrasing_ops: 41
  slug: reclaim-ai-actions-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Admin API from Reclaim.ai — 7 operation(s) for admin.
  name: Reclaim.ai Admin API
  phrasing_intents:
  - id: admin_createUser
    intent: Create a user account
    question: How do I create a new user account through the admin API?
  - id: admin_deleteUser
    intent: Delete a user account
    question: How do I delete a user account?
  - id: admin_listAccounts
    intent: List a user's accounts
    question: Which accounts does a user have?
  - id: admin_createAccount
    intent: Create an account for a user
    question: How do I create an account for an existing user?
  - id: admin_switchMainAccount
    intent: Make an account the main account
    question: How do I make a specific account the main account for a user?
  - id: admin_getCalendarSyncs
    intent: Get a user's calendar syncs
    question: Which calendar syncs does a user have?
  - id: admin_createCalendarSync
    intent: Create a calendar sync
    question: How do I sync a calendar from one account to another?
  - id: admin_deleteSync
    intent: Delete a calendar sync
    question: How do I stop a calendar sync between two accounts?
  phrasing_ops: 10
  slug: reclaim-ai-admin-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The analytics API from Reclaim.ai — 10 operation(s) for analytics.
  name: Reclaim.ai Analytics API
  phrasing_intents:
  - id: analytics_focusInsights_v3
    intent: Get focus insights for a date range
    question: How much time did my team spend in focus mode last week?
  - id: analytics_focusInsights_v4
    intent: Get focus insights with the V4 report
    question: What does the V4 focus insights report show for a date range?
  - id: analytics_teamAnalytics
    intent: Get team analytics for a date range
    question: How is my team performing on a given metric?
  - id: analytics_teamAnalyticsV3
    intent: Get a team's productivity metrics
    question: How productive was my team over a given period?
  - id: analytics_teamAnalyticsV4
    intent: Get team analytics with a request body
    question: Can I filter team analytics with a request body?
  - id: analytics_teamAnalyticsV4Export
    intent: Export team analytics as a file
    question: Can I export team analytics to a file?
  - id: analytics_teamAnalyticsV4Filters
    intent: List team analytics filters
    question: What filters can I apply to team analytics?
  - id: analytics_teamAnalyticsV4Permissions
    intent: Check team analytics permissions
    question: Do I have permission to view team analytics?
  phrasing_ops: 10
  slug: reclaim-ai-analytics-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Anonymous API from Reclaim.ai — 1 operation(s) for anonymous.
  name: Reclaim.ai Anonymous API
  phrasing_intents:
  - id: ok
    intent: Check the anonymous API flag
    question: Is the anonymous API enabled?
  phrasing_ops: 1
  slug: reclaim-ai-anonymous-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The api-management API from Reclaim.ai — 4 operation(s) for api-management.
  name: Reclaim.ai API Management API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my app?
  - id: updateApiKey
    intent: Update an API key
    question: Can I rotate the token on an existing API key?
  - id: reissueApiKey
    intent: Reissue an API key
    question: How do I get a new token for an API key I lost?
  - id: listApiKey
    intent: Get one API key
    question: What are the details of a specific API key?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key?
  - id: listApiKey_1
    intent: List all API keys
    question: Which API keys have I created?
  phrasing_ops: 6
  slug: reclaim-ai-api-management-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The asana API from Reclaim.ai — 6 operation(s) for asana.
  name: Reclaim.ai Asana API
  phrasing_intents:
  - id: integrations
    intent: List Asana integrations
    question: Which Asana workspace is my Reclaim integration connected to?
  - id: deleteIntegration
    intent: Disconnect the Asana integration
    question: How do I unlink Reclaim from my Asana workspace?
  - id: integrations_1
    intent: Update the Asana integration
    question: Can I rename the Asana integration?
  - id: fieldChangeCallback
    intent: Handle an Asana form field change
    question: What happens when a form field on an Asana task changes?
  - id: fieldChangeCallbackPreflight
    intent: Preflight for Asana form field changes
    question: What does the preflight for the Asana form field change endpoint return?
  - id: formCallback
    intent: Handle submission of the schedule widget
    question: What happens when a user submits the schedule via Reclaim widget?
  - id: formCallbackPreflight
    intent: Preflight for the schedule widget form
    question: What does the preflight for the schedule widget form endpoint return?
  - id: syncForm
    intent: Show the schedule widget on an existing task
    question: How does the schedule widget appear on a task already scheduled in Reclaim?
  phrasing_ops: 13
  slug: reclaim-ai-asana-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The assist API from Reclaim.ai — 7 operation(s) for assist.
  name: Reclaim.ai Assist API
  phrasing_intents:
  - id: getDailyHabits
    intent: List daily habits
    question: What daily habits are set up for my schedule?
  - id: create
    intent: Create a daily habit
    question: How do I add a recurring daily habit with a time policy?
  - id: getDailyHabit
    intent: Get a daily habit
    question: What time and recurrence does one daily habit have?
  - id: update
    intent: Replace a daily habit
    question: How do I fully replace a daily habit's time policy and invitees?
  - id: delete_1
    intent: Delete a daily habit
    question: How do I remove a daily habit I no longer need?
  - id: patch
    intent: Edit fields of a daily habit
    question: Can I change just the description and priority of a daily habit?
  - id: migrateToSmartSeries
    intent: Migrate a habit to a smart series
    question: How do I turn a daily habit into a smart series?
  - id: getHabitTemplate
    intent: Get a habit template
    question: What does a habit template look like?
  phrasing_ops: 11
  slug: reclaim-ai-assist-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Assistant API from Reclaim.ai — 1 operation(s) for assistant.
  name: Reclaim.ai Assistant API
  phrasing_intents:
  - id: fakeEndpoint1
    intent: Call the fake assistant endpoint
    question: Can I call the fake assistant endpoint?
  phrasing_ops: 1
  slug: reclaim-ai-assistant-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Avatar API from Reclaim.ai — 6 operation(s) for avatar.
  name: Reclaim.ai Avatar API
  phrasing_intents:
  - id: credential
    intent: Get an avatar credential
    question: How do I fetch the details of an existing avatar credential?
  - id: avatar
    intent: Look up an avatar by email
    question: How do I get a user's avatar from their email?
  - id: me
    intent: Get my own avatar
    question: How do I get my own avatar?
  - id: streamedCredential
    intent: Stream an avatar credential
    question: How do I stream an avatar credential for a user?
  - id: streamedByUserId
    intent: Stream any user's avatar
    question: How do I stream a user's avatar without logging in?
  - id: streamedMe
    intent: Stream my own avatar
    question: How do I stream my own avatar?
  phrasing_ops: 6
  slug: reclaim-ai-avatar-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The aws-ses API from Reclaim.ai — 1 operation(s) for aws-ses.
  name: Reclaim.ai Aws Ses API
  phrasing_intents:
  - id: sesEvent
    intent: Handle an AWS SNS event for SES
    question: How do I process an SES event delivered over SNS?
  phrasing_ops: 1
  slug: reclaim-ai-aws-ses-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The buildings API from Reclaim.ai — 10 operation(s) for buildings.
  name: Reclaim.ai Buildings API
  phrasing_intents:
  - id: getBuildings
    intent: List buildings for a user
    question: Which buildings are linked to my Reclaim account?
  - id: getRooms
    intent: List rooms for a user
    question: What rooms are available to me?
  - id: getRoomsV2
    intent: Search rooms for a user
    question: Can I search a user's rooms by keyword?
  - id: refreshBuilding
    intent: Refresh a user's buildings
    question: How do I sync my buildings with Reclaim?
  - id: listBuildingsV2
    intent: List buildings for a credential
    question: Which buildings are linked to a credential?
  - id: getRoomsBuildingsWithPageToken
    intent: Search rooms for a credential
    question: Can I search rooms for a credential by keyword?
  - id: getTopRooms
    intent: List a credential's top rooms
    question: What are the top rooms for a credential?
  - id: getBuildingRooms
    intent: List rooms in a building
    question: Which rooms are in a particular building?
  phrasing_ops: 10
  slug: reclaim-ai-buildings-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The calendars API from Reclaim.ai — 20 operation(s) for calendars.
  name: Reclaim.ai Calendars API
  phrasing_intents:
  - id: syncPermissions
    intent: Sync calendar permissions
    question: How do I sync the permissions on my calendars?
  - id: getAllPersonal
    intent: List my personal calendars
    question: Which personal calendars do I have set up?
  - id: getPersonalCandidates
    intent: List personal calendars I can connect
    question: Which personal calendars can I add to Reclaim?
  - id: getPersonal
    intent: Get a personal calendar
    question: What are the details of one personal calendar?
  - id: deletePersonal
    intent: Delete a personal calendar
    question: How do I remove a personal calendar?
  - id: getPrimary
    intent: Get my primary calendar
    question: Which calendar is my primary?
  - id: share
    intent: Share a calendar
    question: How do I share a calendar with someone?
  - id: getAllSync
    intent: List calendar syncs
    question: Which calendar syncs are active?
  phrasing_ops: 23
  slug: reclaim-ai-calendars-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The calendarSyncPolicy API from Reclaim.ai — 4 operation(s) for calendarsyncpolicy.
  name: Reclaim.ai Calendar Sync Policy API
  phrasing_intents:
  - id: getSyncPolicies
    intent: List calendar sync policies
    question: Which calendar sync policies are configured for my account?
  - id: createSyncPolicy
    intent: Create a calendar sync policy
    question: How do I set up a calendar sync policy that copies events between a client's calendar and Reclaim?
  - id: testSyncPolicy
    intent: Test a calendar sync policy
    question: Can I test a sync policy before saving it?
  - id: getSyncPolicy
    intent: Get a calendar sync policy
    question: Is there a sync policy between two specific calendars?
  - id: deleteSyncPolicy
    intent: Delete a calendar sync policy
    question: How do I stop syncing one calendar to another?
  - id: patchSyncPolicy
    intent: Update a calendar sync policy
    question: Can I change the color of an existing sync policy?
  - id: repairSync
    intent: Repair a calendar sync policy
    question: My calendar sync is broken; can I repair it?
  phrasing_ops: 7
  slug: reclaim-ai-calendarsyncpolicy-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The changelog API from Reclaim.ai — 6 operation(s) for changelog.
  name: Reclaim.ai Changelog API
  phrasing_intents:
  - id: getChangeLog
    intent: Read the product changelog
    question: What's new in Reclaim this week?
  - id: events
    intent: Get events by ID
    question: Can I fetch specific events by their IDs?
  - id: schedulingLinks
    intent: Get scheduling links by ID
    question: Can I look up scheduling links by their IDs?
  - id: habits
    intent: Get smart habits by lineage ID
    question: Can I fetch smart habits by lineage ID?
  - id: meetings
    intent: Get smart meetings by lineage ID
    question: Can I fetch smart meetings by lineage ID?
  - id: tasks
    intent: Get tasks by ID
    question: Can I fetch tasks by their IDs?
  phrasing_ops: 6
  slug: reclaim-ai-changelog-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The clickup API from Reclaim.ai — 5 operation(s) for clickup.
  name: Reclaim.ai Clickup API
  phrasing_intents:
  - id: integrations_2
    intent: List ClickUp integrations
    question: Which ClickUp workspace is my Reclaim account connected to?
  - id: deleteIntegration_1
    intent: Disconnect a ClickUp integration
    question: How do I unlink a ClickUp workspace from Reclaim?
  - id: clickUpIntegrationsDetails
    intent: Get details of ClickUp integrations
    question: What are the details of each ClickUp integration?
  - id: patchIntegration
    intent: Update a ClickUp integration's settings
    question: Can I change how tasks are synced from ClickUp to Reclaim?
  - id: patchIntegration_1
    intent: Select spaces and tags for a ClickUp integration
    question: Can I choose which ClickUp spaces a Reclaim integration syncs?
  - id: taskDetails_1
    intent: Get a ClickUp task's details
    question: What are the details of a specific ClickUp task?
  phrasing_ops: 6
  slug: reclaim-ai-clickup-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The clockwise API from Reclaim.ai — 6 operation(s) for clockwise.
  name: Reclaim.ai Clockwise API
  phrasing_intents:
  - id: cleanupClockwiseEvents
    intent: Clean up Clockwise events
    question: How do I remove events that Clockwise imported by mistake?
  - id: clearSchedulerSuppression
    intent: Clear scheduler suppression
    question: How do I stop Clockwise from suppressing my schedule?
  - id: detectClockwiseEvents
    intent: Detect Clockwise events
    question: Can Clockwise detect events I already imported?
  - id: importClockwiseData
    intent: Import Clockwise data
    question: How do I import my calendar data into Clockwise?
  - id: getImportJobStatus
    intent: Check a Clockwise import job
    question: Has my Clockwise import finished?
  - id: retryImport
    intent: Retry a Clockwise import
    question: How do I retry a Clockwise import that failed?
  phrasing_ops: 6
  slug: reclaim-ai-clockwise-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The contacts API from Reclaim.ai — 7 operation(s) for contacts.
  name: Reclaim.ai Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List my contacts
    question: Which contacts are on my Reclaim account?
  - id: inviteContacts
    intent: Invite contacts to Reclaim
    question: How do I invite someone to my Reclaim account?
  - id: inviteContactsV2
    intent: Invite contacts (v2)
    question: Is there a v2 endpoint for inviting contacts?
  - id: getContactsV2
    intent: List my contacts (v2)
    question: Can I include pending invites when listing contacts?
  - id: getContactsV3
    intent: Search my contacts (v3)
    question: How do I search my contacts by name?
  - id: getContactsV4ForCalendar
    intent: List contacts in a calendar directory
    question: How do I see who is in my calendar directory?
  - id: getContactsV4ForCalendar_1
    intent: List top contacts for a calendar
    question: Which contacts are my top contacts in a calendar?
  phrasing_ops: 7
  slug: reclaim-ai-contacts-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The credentials API from Reclaim.ai — 4 operation(s) for credentials.
  name: Reclaim.ai Credentials API
  phrasing_intents:
  - id: list_1
    intent: List a user's credentials
    question: Which credentials are stored for a user?
  - id: listPersonal
    intent: List a user's personal credentials
    question: What personal credentials does a user have?
  - id: getPrimary_1
    intent: Get a user's primary credential
    question: What is the primary credential for a user?
  - id: get
    intent: Get a credential
    question: How do I fetch one credential by id?
  - id: delete_2
    intent: Delete a credential
    question: How do I delete a credential?
  phrasing_ops: 5
  slug: reclaim-ai-credentials-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The delegated-access API from Reclaim.ai — 4 operation(s) for delegated-access.
  name: Reclaim.ai Delegated Access API
  phrasing_intents:
  - id: getAllConfigsForGrantor
    intent: List delegated access configs
    question: Which users have delegated access to my calendar?
  - id: create_1
    intent: Authorize a user for delegated access
    question: How do I let someone else manage my calendar?
  - id: getAllowed
    intent: Check whether delegated access is allowed
    question: Is delegated access enabled for this integration?
  - id: toggle
    intent: Enable or disable delegated access
    question: How do I turn delegated access on or off for a user?
  - id: delete_3
    intent: Revoke delegated access
    question: How do I revoke someone's delegated access?
  phrasing_ops: 5
  slug: reclaim-ai-delegated-access-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The effective-time-policy API from Reclaim.ai — 1 operation(s) for effective-time-policy.
  name: Reclaim.ai Effective Time Policy API
  phrasing_intents:
  - id: effectiveTimePolicy
    intent: Get effective time policy for a participant
    question: What time policy applies to a participant right now?
  phrasing_ops: 1
  slug: reclaim-ai-effective-time-policy-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Embed API from Reclaim.ai — 2 operation(s) for embed.
  name: Reclaim.ai Embed API
  phrasing_intents:
  - id: issue
    intent: Issue a Dropbox embed code
    question: Where do I get a code to embed a Dropbox folder?
  - id: redeem
    intent: Redeem a Dropbox embed code
    question: How do I turn a Dropbox embed code into a session?
  phrasing_ops: 2
  slug: reclaim-ai-embed-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Enum Registry API from Reclaim.ai — 1 operation(s) for enum registry.
  name: Reclaim.ai Enum Registry API
  phrasing_intents:
  - id: list_2
    intent: List the enum registry
    question: What enums are registered in Reclaim?
  phrasing_ops: 1
  slug: reclaim-ai-enum-registry-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The events API from Reclaim.ai — 18 operation(s) for events.
  name: Reclaim.ai Events API
  phrasing_intents:
  - id: query
    intent: Search calendar events
    question: How do I find events on a calendar between two dates?
  - id: fetchInstancesEventRaw
    intent: Get raw instances of a calendar event
    question: How do I fetch every instance of a recurring event as raw calendar data?
  - id: fetchInstancesGoogleRaw
    intent: Get a recurring event's instances
    question: Can I pull all occurrences of a recurring event on a calendar?
  - id: getPersonal_1
    intent: List my personal events
    question: How do I see my personal events for a time range?
  - id: fetchEventRaw
    intent: Get raw details of one calendar event
    question: How do I fetch the raw details of a single event on a calendar?
  - id: patchEventRaw
    intent: Update an event on a calendar
    question: How do I edit the details of an event I already sent to a calendar?
  - id: queryEventsRaw
    intent: Search raw events on a calendar
    question: How do I search raw events on a calendar with a query?
  - id: queryGoogleRaw
    intent: Search raw events on a calendar
    question: Which events on a calendar match a search query?
  phrasing_ops: 19
  slug: reclaim-ai-events-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The extra-types API from Reclaim.ai — 7 operation(s) for extra-types.
  name: Reclaim.ai Extra Types API
  phrasing_intents:
  - id: assistantInteractionUpdate
    intent: Get assistant interaction updates
    question: How do I see what my AI assistant has updated?
  - id: calendarEvent
    intent: Describe a calendar event extra type
    question: What does the calendarEvent extra type look like?
  - id: lockChangedMetadataView
    intent: Get lock changed metadata
    question: What changed on a calendar when a lock was toggled?
  - id: periodSkippedDueToReservedWordMetadataView
    intent: Get periods skipped due to reserved words
    question: Why were some periods skipped because they used reserved words?
  - id: periodSkippedMetadataView
    intent: Get periods skipped metadata
    question: What metadata is recorded when a period is skipped?
  - id: smartMeetingDeclinedMetadataView
    intent: Get smart meeting declined metadata
    question: Why was a smart meeting declined, and what metadata is recorded?
  - id: smartSeriesEventMovedView
    intent: Get smart series event moved metadata
    question: What metadata is recorded when a smart series event is moved?
  phrasing_ops: 7
  slug: reclaim-ai-extra-types-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The focus-planner-actions API from Reclaim.ai — 4 operation(s) for focus-planner-actions.
  name: Reclaim.ai Focus Planner Actions API
  phrasing_intents:
  - id: lockFocusInstance
    intent: Lock a focus session
    question: How do I lock a focus session so it can't be moved?
  - id: moveFocusInstance
    intent: Move a focus session
    question: How do I move a focus session to a different time?
  - id: rescheduleFocusInstance
    intent: Snooze a focus session
    question: How do I snooze a focus session for a set time?
  - id: unlockFocusInstance
    intent: Unlock a focus session
    question: How do I unlock a locked focus session?
  phrasing_ops: 4
  slug: reclaim-ai-focus-planner-actions-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The focus-settings API from Reclaim.ai — 7 operation(s) for focus-settings.
  name: Reclaim.ai Focus Settings API
  phrasing_intents:
  - id: clearFocusTimeEvents
    intent: Clear focus time events
    question: How do I wipe all focus time events from a user's calendar?
  - id: removeDuplicatedFocusTimeEvents
    intent: Remove duplicate focus time events
    question: How do I deduplicate focus time events?
  - id: findAllForTeam
    intent: List a team's focus settings
    question: What focus settings does my team have?
  - id: createTeamFocusSettings
    intent: Create a team focus settings record
    question: How do I create a team focus settings record?
  - id: findTeamFocusSettings
    intent: Get a team focus settings record
    question: How do I look up one team focus settings record?
  - id: patchTeamFocusSettings
    intent: Update a team focus settings record
    question: How do I change a team's focus settings?
  - id: findAll
    intent: List a user's focus settings
    question: What focus settings does a user have?
  - id: createUserFocusSettings
    intent: Create a user focus settings record
    question: How do I create a user focus settings record?
  phrasing_ops: 10
  slug: reclaim-ai-focus-settings-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The google-add-on API from Reclaim.ai — 2 operation(s) for google-add-on.
  name: Reclaim.ai Google Add On API
  phrasing_intents:
  - id: addHtmlToEmail
    intent: Insert HTML into a Gmail draft
    question: How do I add a button to a Gmail draft from the add-on?
  - id: integrations_3
    intent: List add-on integrations
    question: Which integrations does the Google add-on support?
  phrasing_ops: 2
  slug: reclaim-ai-google-add-on-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The google-groups API from Reclaim.ai — 1 operation(s) for google-groups.
  name: Reclaim.ai Google Groups API
  phrasing_intents:
  - id: expand
    intent: Expand a Google group for a user
    question: How do I expand a Google group to see its members for a user?
  phrasing_ops: 1
  slug: reclaim-ai-google-groups-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The integration API from Reclaim.ai — 42 operation(s) for integration.
  name: Reclaim.ai Integration API
  phrasing_intents:
  - id: integrations
    intent: List Asana integrations
    question: Which Asana workspace is connected to Reclaim?
  - id: deleteIntegration
    intent: Disconnect the Asana integration
    question: How do I unlink my Asana workspace?
  - id: integrations_1
    intent: Rename the Asana integration
    question: Can I change the name of my Asana integration?
  - id: integrations_2
    intent: List ClickUp integrations
    question: Which ClickUp workspace is connected to Reclaim?
  - id: deleteIntegration_1
    intent: Disconnect the ClickUp integration
    question: How do I unlink my ClickUp workspace?
  - id: clickUpIntegrationsDetails
    intent: Get ClickUp integration details
    question: What are the current settings of my ClickUp integration?
  - id: patchIntegration
    intent: Change ClickUp integration settings
    question: How do I stop time tracking on a ClickUp workspace?
  - id: patchIntegration_1
    intent: Restrict ClickUp integration to spaces
    question: Can I limit the ClickUp integration to certain spaces?
  phrasing_ops: 54
  slug: reclaim-ai-integration-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Integrations API from Reclaim.ai — 6 operation(s) for integrations.
  name: Reclaim.ai Integrations API
  phrasing_intents:
  - id: getZoomIntegration
    intent: Get the Zoom integration
    question: Is Zoom connected to Reclaim for a given user?
  - id: createRecurringZoomMeeting
    intent: Create a recurring Zoom meeting
    question: How do I schedule a recurring Zoom meeting through Reclaim?
  - id: deleteZoomToken
    intent: Disconnect Zoom from a user
    question: How do I disconnect Zoom from a user's account?
  - id: backfill
    intent: Backfill Zoom meeting assets
    question: How do I backfill Zoom meeting assets for a date range?
  - id: fetch
    intent: Fetch a Zoom meeting's assets
    question: How do I fetch the assets of a Zoom meeting by its ID?
  - id: lookupZoomMeetingAssets
    intent: Look up Zoom meeting assets by UUID
    question: How do I look up Zoom meeting assets by meeting UUID?
  - id: get_2
    intent: Get a Zoom meeting asset by UUID
    question: How do I fetch one Zoom meeting asset by its UUID?
  - id: deleteZoomUser
    intent: Remove a Zoom user from Reclaim
    question: How do I remove a Zoom user from Reclaim?
  phrasing_ops: 8
  slug: reclaim-ai-integrations-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The interactions API from Reclaim.ai — 25 operation(s) for interactions.
  name: Reclaim.ai Interactions API
  phrasing_intents:
  - id: listSessions
    intent: List interactions
    question: What interactions have I had?
  - id: interact
    intent: Send an interaction request
    question: How do I send a request to an interaction?
  - id: apply
    intent: Apply action hashes to a session
    question: How do I apply action hashes to a session?
  - id: chat
    intent: Chat with an agent
    question: How do I chat with an agent?
  - id: chatSuggestions
    intent: Get chat suggestions
    question: What chat suggestions does Reclaim offer?
  - id: chatSuggestionsCatalog
    intent: List the chat suggestions catalog
    question: What chat suggestions are in the catalog?
  - id: close
    intent: Close a session with final interactions
    question: How do I close a session with final interactions?
  - id: currentEvents
    intent: Send current events to a session
    question: How do I send current events to a session?
  phrasing_ops: 26
  slug: reclaim-ai-interactions-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Interpreter API from Reclaim.ai — 2 operation(s) for interpreter.
  name: Reclaim.ai Interpreter API
  phrasing_intents:
  - id: message
    intent: Send a message to the interpreter
    question: How do I send a message to the Reclaim AI interpreter?
  - id: fetchMessage
    intent: Get a pending interpreter plan
    question: What does the interpreter plan pending for a user look like?
  phrasing_ops: 2
  slug: reclaim-ai-interpreter-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The invite API from Reclaim.ai — 1 operation(s) for invite.
  name: Reclaim.ai Invite API
  phrasing_intents:
  - id: resolve
    intent: Look up an invite tracking code
    question: How do I find out which invite a tracking code belongs to?
  phrasing_ops: 1
  slug: reclaim-ai-invite-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The jira API from Reclaim.ai — 3 operation(s) for jira.
  name: Reclaim.ai Jira API
  phrasing_intents:
  - id: integrations_4
    intent: List Jira integrations
    question: Which Jira integrations are connected to Reclaim?
  - id: deleteIntegration_2
    intent: Disconnect a Jira integration
    question: How do I disconnect a Jira integration?
  - id: patchIntegration_2
    intent: Update a Jira integration
    question: Can I change which Jira projects a connected integration watches?
  - id: taskDetails_2
    intent: Get a Jira issue's details
    question: How do I see the details of a Jira issue from Reclaim?
  phrasing_ops: 4
  slug: reclaim-ai-jira-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The jira-v2 API from Reclaim.ai — 2 operation(s) for jira-v2.
  name: Reclaim.ai Jira V2 API
  phrasing_intents:
  - id: sites
    intent: List Jira sites
    question: Which Jira sites are connected to Reclaim?
  - id: deleteSite
    intent: Delete a Jira site
    question: How do I disconnect a Jira site from Reclaim?
  phrasing_ops: 2
  slug: reclaim-ai-jira-v2-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The linear API from Reclaim.ai — 4 operation(s) for linear.
  name: Reclaim.ai Linear API
  phrasing_intents:
  - id: integrations_5
    intent: List Linear integrations
    question: Which integrations are connected to Linear?
  - id: deleteIntegration_3
    intent: Delete a Linear integration
    question: How do I disconnect a webhook or bot from Linear?
  - id: patchIntegration_3
    intent: Update a Linear integration
    question: How do I require labels on issues from a Linear integration?
  - id: issueDetails
    intent: Get a Linear issue
    question: How do I see the details of a Linear issue?
  - id: taskDetails_3
    intent: Get a Linear task
    question: How do I open a Linear task in the browser?
  phrasing_ops: 5
  slug: reclaim-ai-linear-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The LLM Tool Approvals API from Reclaim.ai — 2 operation(s) for llm tool approvals.
  name: Reclaim.ai LLM Tool Approvals API
  phrasing_intents:
  - id: listApprovals
    intent: List MCP tools approved by a user
    question: Which MCP tools have I approved for automatic execution?
  - id: approveToolCall
    intent: Approve an MCP tool for automatic execution
    question: How do I let my agent run an MCP tool automatically?
  - id: revokeApproval
    intent: Revoke approval for an MCP tool
    question: How do I stop my agent from running a tool automatically?
  phrasing_ops: 3
  slug: reclaim-ai-llm-tool-approvals-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The matcher API from Reclaim.ai — 2 operation(s) for matcher.
  name: Reclaim.ai Matcher API
  phrasing_intents:
  - id: generateEventMatcher
    intent: Generate an event matcher
    question: How do I create a matcher that turns a message into an event?
  - id: knownTaggedEventMatchers
    intent: List known tagged event matchers
    question: Which event matchers are already tagged for my account?
  phrasing_ops: 2
  slug: reclaim-ai-matcher-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Mcp API from Reclaim.ai — 9 operation(s) for mcp.
  name: Reclaim.ai Mcp API
  phrasing_intents:
  - id: handleGet
    intent: Read the MCP endpoint
    question: What does the MCP endpoint return?
  - id: handlePost
    intent: Send a request to the MCP endpoint
    question: How do I post to the MCP endpoint?
  - id: handleDelete
    intent: Delete the MCP endpoint
    question: How do I delete the MCP endpoint?
  - id: mcpOauth2Metadata
    intent: Get the MCP OAuth 2.0 authorization server metadata
    question: Where is the MCP OAuth 2.0 authorization server metadata?
  - id: mcpOpenidConfiguration
    intent: Get the MCP OpenID configuration
    question: Where is the MCP OpenID configuration?
  - id: handleGetTyped
    intent: Read an MCP resource of a given type
    question: How do I read an MCP resource of a specific type?
  - id: handlePostTyped
    intent: Add meta content profile (MCP) of a type
    question: Can I create a new meta content profile with a type and session?
  - id: handleDeleteTyped
    intent: Remove a meta content profile
    question: Can I remove a meta content profile of a given type?
  phrasing_ops: 13
  slug: reclaim-ai-mcp-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The memories API from Reclaim.ai — 2 operation(s) for memories.
  name: Reclaim.ai Memories API
  phrasing_intents:
  - id: listMemories
    intent: List memories
    question: What memories have I saved?
  - id: deleteAllMemories
    intent: Delete all memories
    question: Can I clear every memory I've saved?
  - id: deleteMemory
    intent: Delete a memory
    question: How do I delete one saved memory?
  phrasing_ops: 3
  slug: reclaim-ai-memories-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The moment API from Reclaim.ai — 2 operation(s) for moment.
  name: Reclaim.ai Moment API
  phrasing_intents:
  - id: get_3
    intent: Get the next three moments
    question: What are my next three moments?
  - id: next
    intent: Get the next moment
    question: What is my next moment?
  phrasing_ops: 2
  slug: reclaim-ai-moment-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The notion API from Reclaim.ai — 2 operation(s) for notion.
  name: Reclaim.ai Notion API
  phrasing_intents:
  - id: notionIntegrations
    intent: List Notion workspaces connected to Reclaim
    question: Which Notion workspaces are connected to my Reclaim account?
  - id: deleteNotionWorkspace
    intent: Disconnect a Notion workspace
    question: How do I disconnect a Notion workspace from Reclaim?
  phrasing_ops: 2
  slug: reclaim-ai-notion-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The OAuth 2.0 API from Reclaim.ai — 5 operation(s) for oauth 2.0.
  name: Reclaim.ai OAuth 2.0 API
  phrasing_intents:
  - id: authorize
    intent: Start the OAuth 2.0 authorization flow
    question: How do I send a user to the Reclaim consent screen?
  - id: approveAuthorization
    intent: Approve an OAuth authorization request
    question: How do I approve an OAuth request from a user?
  - id: denyAuthorization
    intent: Deny an OAuth authorization request
    question: How do I reject an OAuth request from a user?
  - id: revoke
    intent: Revoke an OAuth token
    question: How do I revoke a user's access token?
  - id: token
    intent: Exchange an authorization code for a token
    question: How do I get an access token from an authorization code?
  phrasing_ops: 5
  slug: reclaim-ai-oauth-2-0-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The OAuth 2.0 Client Management API from Reclaim.ai — 3 operation(s) for oauth 2.0 client management.
  name: Reclaim.ai OAuth 2.0 Client Management API
  phrasing_intents:
  - id: listClients
    intent: List OAuth2 clients
    question: Which OAuth2 clients have I registered?
  - id: createClient
    intent: Register an OAuth2 client
    question: How do I register a new OAuth2 client?
  - id: getClient
    intent: Get an OAuth2 client
    question: What redirect URIs and scopes does a given OAuth2 client have?
  - id: updateClient
    intent: Update an OAuth2 client
    question: Can I change the redirect URIs or scopes of an existing OAuth2 client?
  - id: deleteClient
    intent: Delete an OAuth2 client
    question: How do I delete an OAuth2 client I no longer use?
  - id: resetSecret
    intent: Reset an OAuth2 client's secret
    question: How do I rotate the secret of an OAuth2 client?
  phrasing_ops: 6
  slug: reclaim-ai-oauth-2-0-client-management-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Ok API from Reclaim.ai — 2 operation(s) for ok.
  name: Reclaim.ai Ok API
  phrasing_intents:
  - id: apiOk
    intent: Check the API is up
    question: Is the Reclaim API up right now?
  - id: ok_1
    intent: Ping the simple /ok endpoint
    question: Can I ping the basic /ok endpoint to test connectivity?
  phrasing_ops: 2
  slug: reclaim-ai-ok-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The oneOnOnes API from Reclaim.ai — 13 operation(s) for oneonones.
  name: Reclaim.ai One On Ones API
  phrasing_intents:
  - id: getOneOnOnes
    intent: List one-on-one meetings
    question: Which one-on-one meetings have been scheduled?
  - id: createOnOnOne
    intent: Schedule a one-on-one meeting
    question: How do I schedule a one-on-one with a teammate?
  - id: convertPendingToAuto
    intent: Convert a pending one-on-one to auto
    question: Can I turn a pending one-on-one into an auto-scheduled meeting?
  - id: getDetected
    intent: List detected one-on-ones
    question: Which one-on-one meetings has the system detected?
  - id: respond
    intent: Respond to a one-on-one invite
    question: How do I accept or decline a one-on-one invite?
  - id: respondAnonymously
    intent: Respond anonymously to a one-on-one invite
    question: Can I accept a one-on-one invite without revealing my identity?
  - id: getInviteeEligibility
    intent: Check one-on-one eligibility for an email
    question: Is a given email eligible to receive one-on-one meetings?
  - id: getMeetingInvites
    intent: List one-on-one meeting invites
    question: Which one-on-one invites have been sent?
  phrasing_ops: 16
  slug: reclaim-ai-oneonones-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The ooo-calendars API from Reclaim.ai — 5 operation(s) for ooo-calendars.
  name: Reclaim.ai Ooo Calendars API
  phrasing_intents:
  - id: listOOOCalendars
    intent: List OOO calendars
    question: Which out-of-office calendars exist for my team?
  - id: createOOOCalendar
    intent: Create an OOO calendar
    question: How do I create a new out-of-office calendar for my team?
  - id: getAvailableOOOCalendars
    intent: List OOO calendars available to link
    question: Which OOO calendars can I still link to a team?
  - id: getOOOCalendar
    intent: Get an OOO calendar
    question: How do I look up one OOO calendar by ID?
  - id: deleteOOOCalendar
    intent: Delete an OOO calendar
    question: How do I delete an out-of-office calendar?
  - id: updateOOOCalendar
    intent: Update an OOO calendar
    question: How do I rename an existing OOO calendar?
  - id: linkCalendar
    intent: Link a calendar to an OOO calendar
    question: How do I attach a real calendar to an OOO calendar?
  - id: reconcileOOOCalendar
    intent: Reconcile an OOO calendar
    question: How do I sync an OOO calendar with its real calendar?
  phrasing_ops: 8
  slug: reclaim-ai-ooo-calendars-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The participant-resolution API from Reclaim.ai — 2 operation(s) for participant-resolution.
  name: Reclaim.ai Participant Resolution API
  phrasing_intents:
  - id: resolveParticipantsForSmartSeries
    intent: Resolve participants for a smart series
    question: How do I resolve the participants for a smart series from their emails?
  - id: resolveParticipantsForSchedulingLink
    intent: Resolve participants for a scheduling link
    question: How do I resolve participants for a scheduling link?
  phrasing_ops: 2
  slug: reclaim-ai-participant-resolution-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The partnerstack API from Reclaim.ai — 1 operation(s) for partnerstack.
  name: Reclaim.ai Partnerstack API
  phrasing_intents:
  - id: repairCustomers
    intent: Re-sync PartnerStack customers
    question: How do I fix customers that were missed when syncing from PartnerStack?
  phrasing_ops: 1
  slug: reclaim-ai-partnerstack-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The people API from Reclaim.ai — 3 operation(s) for people.
  name: Reclaim.ai People API
  phrasing_intents:
  - id: search
    intent: Search people by name or email
    question: How do I find a person in Reclaim by name or email?
  - id: unsubscribe
    intent: Unsubscribe an email from a list
    question: How do I unsubscribe someone from a list?
  - id: refreshContacts
    intent: Refresh the contact list
    question: How do I pull the latest contacts into Reclaim?
  phrasing_ops: 3
  slug: reclaim-ai-people-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The private API from Reclaim.ai — 45 operation(s) for private.
  name: Reclaim.ai Private API
  phrasing_intents:
  - id: integrations
    intent: List Asana integration settings
    question: What Asana integration settings are configured for my account?
  - id: deleteIntegration
    intent: Disconnect the Asana integration
    question: How do I disconnect my Asana account from Reclaim?
  - id: integrations_1
    intent: Update Asana integration settings
    question: How do I change the Asana integration settings?
  - id: cleanCalendar
    intent: Clean events from an external calendar
    question: How do I clean events from an external calendar?
  - id: integrations_2
    intent: List ClickUp integration settings
    question: What ClickUp integration settings are configured?
  - id: deleteIntegration_1
    intent: Disconnect the ClickUp integration
    question: How do I disconnect my ClickUp account?
  - id: clickUpIntegrationsDetails
    intent: Get ClickUp integration details
    question: What are the details of my ClickUp integration?
  - id: patchIntegration
    intent: Update ClickUp integration settings
    question: How do I change the ClickUp integration settings?
  phrasing_ops: 57
  slug: reclaim-ai-private-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The quest API from Reclaim.ai — 1 operation(s) for quest.
  name: Reclaim.ai Quest API
  phrasing_intents:
  - id: getCompletedQuests
    intent: List my completed quests
    question: Which quests have I finished so far?
  - id: completeQuest
    intent: Mark a quest as complete
    question: How do I mark a quest as complete?
  phrasing_ops: 2
  slug: reclaim-ai-quest-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The reclaim-tasks API from Reclaim.ai — 3 operation(s) for reclaim-tasks.
  name: Reclaim.ai Reclaim Tasks API
  phrasing_intents:
  - id: listReclaimTasks
    intent: List reclaim tasks
    question: Which reclaim tasks are on my schedule?
  - id: createReclaimTask
    intent: Create a reclaim task
    question: How do I add a reclaim task to my schedule?
  - id: listReclaimTaskPage
    intent: List reclaim tasks in a paginated page
    question: Can I page through reclaim tasks with a cursor?
  - id: getReclaimTask
    intent: Get a reclaim task
    question: What are the details of one reclaim task?
  - id: deleteReclaimTask
    intent: Delete a reclaim task
    question: How do I remove a reclaim task?
  - id: updateReclaimTask
    intent: Update a reclaim task
    question: Can I change the due date of an existing reclaim task?
  phrasing_ops: 6
  slug: reclaim-ai-reclaim-tasks-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The recommended-tasks API from Reclaim.ai — 4 operation(s) for recommended-tasks.
  name: Reclaim.ai Recommended Tasks API
  phrasing_intents:
  - id: listRecommendedTasks
    intent: List recommended tasks
    question: What tasks does Reclaim recommend for me?
  - id: countRecommendedTasks
    intent: Count recommended tasks
    question: How many tasks does Reclaim recommend?
  - id: listGroups
    intent: List recommended task groups
    question: What groups are my recommended tasks in?
  - id: updateStatus
    intent: Update a recommended task's status
    question: How do I mark a recommended task as done?
  phrasing_ops: 4
  slug: reclaim-ai-recommended-tasks-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The resources API from Reclaim.ai — 1 operation(s) for resources.
  name: Reclaim.ai Resources API
  phrasing_intents:
  - id: getResources
    intent: List resources for a user
    question: Which resources are available to a user?
  phrasing_ops: 1
  slug: reclaim-ai-resources-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The schedule-actions API from Reclaim.ai — 12 operation(s) for schedule-actions.
  name: Reclaim.ai Schedule Actions API
  phrasing_intents:
  - id: actions
    intent: Apply a batch of schedule actions
    question: How do I apply a list of schedule actions to a window?
  - id: applyActions
    intent: Apply previously collected schedule actions
    question: How do I commit actions I collected earlier?
  - id: disableBackgroundAutomation
    intent: Disable background automation
    question: How do I turn off background automation?
  - id: enable
    intent: Enable schedule actions
    question: How do I turn on schedule actions for my Reclaim user?
  - id: enableCalendarUI
    intent: Enable the calendar UI
    question: How do I turn on the calendar UI?
  - id: enableExperimentalFeatures
    intent: Enable experimental features
    question: How do I turn on experimental features?
  - id: enableOrgRelationships
    intent: Enable org relationships
    question: How do I turn on org relationships?
  - id: actionsForEvents
    intent: Apply actions to specific events
    question: How do I apply actions to a set of events?
  phrasing_ops: 13
  slug: reclaim-ai-schedule-actions-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The schedule-availability API from Reclaim.ai — 4 operation(s) for schedule-availability.
  name: Reclaim.ai Schedule Availability API
  phrasing_intents:
  - id: enableRedisCache
    intent: Turn on Redis caching for availability
    question: How do I enable Redis caching for availability lookups?
  - id: idealTimeAvailability
    intent: Find ideal times for attendees
    question: What are the best times for everyone on a call?
  - id: suggestedTimes
    intent: Suggest meeting times for attendees
    question: What times work for a meeting of these people?
  - id: warmCache
    intent: Warm the availability cache
    question: How do I pre-load the availability cache?
  phrasing_ops: 4
  slug: reclaim-ai-schedule-availability-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The schedule-policy API from Reclaim.ai — 12 operation(s) for schedule-policy.
  name: Reclaim.ai Schedule Policy API
  phrasing_intents:
  - id: listPolicies
    intent: List smart meeting policies
    question: What smart meeting policies are configured?
  - id: availablePolicyTypes
    intent: List schedule policy types
    question: Which schedule policy types are available for my Reclaim account?
  - id: createDefaultPolicies
    intent: Create default smart meeting policies
    question: How do I set up the default smart meeting policies?
  - id: getEventMatcherTags
    intent: List tags used in event matchers
    question: What tags can I use in event matchers?
  - id: findMatchingEvents
    intent: Find events matching a matcher
    question: Which events match a given matcher within a schedule window?
  - id: recommendedPolicies
    intent: Get recommended smart meeting policies
    question: What smart meeting policies are recommended for a schedule window?
  - id: findSmartMeetingCandidates
    intent: Find smart meeting candidates
    question: Which events are good smart meeting candidates?
  - id: findTemplates
    intent: List smart meeting policy templates
    question: What smart meeting policy templates are available?
  phrasing_ops: 12
  slug: reclaim-ai-schedule-policy-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Scim API from Reclaim.ai — 6 operation(s) for scim.
  name: Reclaim.ai Scim API
  phrasing_intents:
  - id: getGroups
    intent: List SCIM groups
    question: Which groups are defined in my SCIM directory?
  - id: getResourceTypes
    intent: List SCIM resource types
    question: What resource types does SCIM support?
  - id: getSchemas
    intent: List SCIM schemas
    question: What schemas does SCIM use?
  - id: getServiceProvider
    intent: Get SCIM service provider info
    question: What service provider is my SCIM directory using?
  - id: getUsers
    intent: List SCIM users
    question: How do I list all users in my SCIM directory?
  - id: putUser
    intent: Update or create an enterprise user
    question: How do I provision or update an employee's enterprise account?
  - id: createUser
    intent: Create a user via SCIM
    question: How can I provision a new user through SCIM?
  - id: getUser
    intent: Get a SCIM user
    question: How do I read one SCIM user by ID?
  phrasing_ops: 11
  slug: reclaim-ai-scim-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The scoring API from Reclaim.ai — 1 operation(s) for scoring.
  name: Reclaim.ai Scoring API
  phrasing_intents:
  - id: rescore
    intent: Rescore a contact
    question: Can I recalculate a contact's score after new data?
  phrasing_ops: 1
  slug: reclaim-ai-scoring-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The slack API from Reclaim.ai — 10 operation(s) for slack.
  name: Reclaim.ai Slack API
  phrasing_intents:
  - id: actionEndpoint
    intent: Handle a Slack action
    question: How do I handle a button click or menu action from a Slack app?
  - id: slackRedirect
    intent: Start the Slack app installation
    question: How do I send a user to the Slack app installation page?
  - id: command
    intent: Handle a Slack command
    question: How do I handle a slash command from a Slack user?
  - id: connect
    intent: Complete the Slack installation callback
    question: What happens after a user installs my Slack app?
  - id: get_4
    intent: List Slack integrations
    question: Which Slack workspaces are connected to my account?
  - id: put
    intent: Update Slack calendar settings
    question: How do I change the calendar settings for a Slack workspace?
  - id: interactiveEndpoint
    intent: Handle interactive messages
    question: How do I handle a modal or dialog submission from Slack?
  - id: link
    intent: Link a Slack user to a Reclaim user
    question: How do I connect a Slack user to my Reclaim account?
  phrasing_ops: 11
  slug: reclaim-ai-slack-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The smart-habit-custom-templates API from Reclaim.ai — 4 operation(s) for smart-habit-custom-templates.
  name: Reclaim.ai Smart Habit Custom Templates API
  phrasing_intents:
  - id: findAllHabitTemplates
    intent: List smart habit templates
    question: What smart habit templates are available?
  - id: createHabitTemplate
    intent: Create a smart habit template
    question: How do I save a new smart habit template?
  - id: findHabitTemplateById
    intent: Get a smart habit template
    question: How do I look up one habit template by id?
  - id: deleteHabitTemplate
    intent: Delete a smart habit template
    question: How do I permanently delete a habit template?
  - id: updateHabitTemplate
    intent: Update a smart habit template
    question: Can I change the recurrence of an existing habit template?
  - id: disableHabitTemplate
    intent: Disable a habit template
    question: How do I temporarily stop a habit template from being used?
  - id: enableHabitTemplate
    intent: Re-enable a habit template
    question: How do I turn a disabled habit template back on?
  phrasing_ops: 7
  slug: reclaim-ai-smart-habit-custom-templates-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The smart-habits API from Reclaim.ai — 29 operation(s) for smart-habits.
  name: Reclaim.ai Smart Habits API
  phrasing_intents:
  - id: findAllSmartHabits
    intent: List smart habits
    question: What smart habits have I set up?
  - id: createSmartHabit
    intent: Create a smart habit
    question: How do I turn a recurring meeting into a smart habit?
  - id: convertToSmartHabits
    intent: Convert an event to a smart habit
    question: Can I convert an existing calendar event into a smart habit?
  - id: detectSmartHabits
    intent: Detect smart habits from my calendar
    question: Can Reclaim detect smart habits from my calendar automatically?
  - id: markAsDone
    intent: Mark a smart habit instance as done
    question: How do I mark a smart habit instance as done?
  - id: lockHabitInstance
    intent: Lock a smart habit instance
    question: Can I lock a smart habit instance so it can't be skipped?
  - id: moveMeetingInstance
    intent: Move a smart habit instance
    question: Can I move a smart habit instance to a different time?
  - id: rescheduleMeetingInstance
    intent: Reschedule a smart habit instance
    question: Can I snooze a smart habit instance?
  phrasing_ops: 32
  slug: reclaim-ai-smart-habits-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The smart-meetings API from Reclaim.ai — 22 operation(s) for smart-meetings.
  name: Reclaim.ai Smart Meetings API
  phrasing_intents:
  - id: findAllSmartMeetings
    intent: List smart meetings
    question: Which recurring smart meetings are set up in my calendar?
  - id: createSmartMeeting
    intent: Create a smart meeting
    question: How do I create a smart meeting that defends my calendar time?
  - id: findAllAttendeeDeclinedSmartMeetings
    intent: List smart meetings declined by attendees
    question: Which smart meetings did attendees decline?
  - id: availabilityReport
    intent: Get smart meeting availability for a date range
    question: What time slots are free for a smart meeting series in a given period?
  - id: convertToSmartMeetings
    intent: Convert an event to a smart meeting
    question: Can Reclaim turn an existing calendar event into a smart meeting?
  - id: detectSmartMeetings
    intent: Detect smart meetings in a calendar
    question: Which meetings in my calendar are already smart meetings?
  - id: inviteOrganizer
    intent: Invite the organizer of a smart meeting
    question: How do I invite the organizer of a smart meeting to an event?
  - id: lockMeetingInstance
    intent: Lock a smart meeting instance
    question: How do I lock a smart meeting instance so it can't be moved?
  phrasing_ops: 25
  slug: reclaim-ai-smart-meetings-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The SmartSeriesMigration API from Reclaim.ai — 2 operation(s) for smartseriesmigration.
  name: Reclaim.ai SmartSeriesMigration API
  phrasing_intents:
  - id: migrateToGen3SmartSeries
    intent: Trigger a dev migration check for smart series
    question: How do I simulate the nightly smart series migration check in dev?
  - id: migrateAllToSmartSeries
    intent: Migrate all to smart series
    question: How do I migrate every user to smart series?
  phrasing_ops: 2
  slug: reclaim-ai-smartseriesmigration-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The tasks API from Reclaim.ai — 11 operation(s) for tasks.
  name: Reclaim.ai Tasks API
  phrasing_intents:
  - id: query_1
    intent: List a user's tasks
    question: What tasks does a particular user have?
  - id: create_2
    intent: Create a task
    question: How do I create a new Reclaim task with its time chunks and priority?
  - id: createTaskAtTime
    intent: Create a task at a specific time
    question: Can I schedule a new task to start at a given time?
  - id: deleteBatch
    intent: Delete several tasks at once
    question: Can I delete a batch of tasks in one call?
  - id: patchBatch
    intent: Update several tasks at once
    question: Can I update a batch of tasks in one call?
  - id: archiveBatch
    intent: Archive several tasks at once
    question: Can I archive a batch of tasks in one call?
  - id: completeBatch
    intent: Mark several tasks as complete
    question: Can I mark a batch of tasks as complete in one call?
  - id: interest_1
    intent: Record a user's task interest
    question: How do I tell Reclaim which tasks a user is interested in?
  phrasing_ops: 15
  slug: reclaim-ai-tasks-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The time-scheme API from Reclaim.ai — 4 operation(s) for time-scheme.
  name: Reclaim.ai Time Scheme API
  phrasing_intents:
  - id: listTimePolicySchemes
    intent: List time policy schemes
    question: What time schemes are available for a task category?
  - id: createTimeScheme
    intent: Create a time scheme
    question: How do I create a time scheme for a task category?
  - id: queryTimePolicySchemesByUserIdAndFeature
    intent: Find time schemes a user's feature uses
    question: Which time schemes does a given feature use for a user?
  - id: listTimePolicySchemesByUserIdAndFeature
    intent: List a user's time schemes for a feature
    question: What time schemes does a user have for a particular feature?
  - id: updateTimeScheme
    intent: Update a time scheme (GET)
    question: How do I update a time scheme with a GET request?
  - id: deleteTimeScheme
    intent: Delete a time scheme
    question: How do I delete a time scheme?
  - id: updateTimeScheme_1
    intent: Update a time scheme (PATCH)
    question: How do I patch a time scheme's policy?
  phrasing_ops: 7
  slug: reclaim-ai-time-scheme-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The time-scheme-rules API from Reclaim.ai — 3 operation(s) for time-scheme-rules.
  name: Reclaim.ai Time Scheme Rules API
  phrasing_intents:
  - id: listRules
    intent: List time scheme rules
    question: What rules are set up for a time scheme?
  - id: createRule
    intent: Create a time scheme rule
    question: How do I create a rule that moves tasks to a project when they're due?
  - id: deleteRule
    intent: Delete a time scheme rule
    question: Can I remove a rule from a time scheme?
  - id: updateRule
    intent: Update a time scheme rule
    question: Can I change the action of an existing time scheme rule?
  - id: reindex_1
    intent: Reindex a time scheme rule
    question: Can I move a time scheme rule to a different index?
  phrasing_ops: 5
  slug: reclaim-ai-time-scheme-rules-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Time Window Overrides API from Reclaim.ai — 3 operation(s) for time window overrides.
  name: Reclaim.ai Time Window Overrides API
  phrasing_intents:
  - id: fetch_1
    intent: List time window overrides
    question: Which time window overrides have I set?
  - id: create_3
    intent: Override a time window
    question: How do I block a time window for a meeting?
  - id: delete_5
    intent: Delete a time window override
    question: How do I remove a custom time window override?
  phrasing_ops: 3
  slug: reclaim-ai-time-window-overrides-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The timePolicies API from Reclaim.ai — 1 operation(s) for timepolicies.
  name: Reclaim.ai Time Policies API
  phrasing_intents:
  - id: get_5
    intent: Get my time policies
    question: What time policies are set on my account?
  - id: patch_3
    intent: Update my time policies
    question: How do I change the time policy on my account?
  phrasing_ops: 2
  slug: reclaim-ai-timepolicies-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The todoist API from Reclaim.ai — 6 operation(s) for todoist.
  name: Reclaim.ai Todoist API
  phrasing_intents:
  - id: integrations_6
    intent: List Todoist integrations
    question: Which Todoist integrations are connected to Reclaim?
  - id: integrationsDetails
    intent: Get details of a Todoist integration
    question: What settings does my Todoist integration have?
  - id: patchIntegrationSettings
    intent: Change Todoist integration settings
    question: Can I cap the number of tasks Reclaim pulls from Todoist?
  - id: deleteIntegration_4
    intent: Disconnect a Todoist integration
    question: How do I disconnect my Todoist integration?
  - id: patchIntegration_4
    intent: Update a Todoist integration
    question: Can I rename a Todoist integration?
  - id: syncTasks
    intent: Start a Todoist sync
    question: How do I force a Todoist sync for debugging?
  - id: taskDetails_4
    intent: Get a Todoist task
    question: How do I fetch a single Todoist task by item ID?
  phrasing_ops: 7
  slug: reclaim-ai-todoist-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The user-notification-settings API from Reclaim.ai — 1 operation(s) for user-notification-settings.
  name: Reclaim.ai User Notification Settings API
  phrasing_intents:
  - id: getUserSettings
    intent: Get my notification settings
    question: What notification settings are currently saved for my Reclaim account?
  - id: update_2
    intent: Update notification settings
    question: How do I change my notification settings?
  phrasing_ops: 2
  slug: reclaim-ai-user-notification-settings-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The user-notifications API from Reclaim.ai — 1 operation(s) for user-notifications.
  name: Reclaim.ai User Notifications API
  phrasing_intents:
  - id: getUserNotifications
    intent: Get a user's notifications
    question: How do I read one user's notifications?
  phrasing_ops: 1
  slug: reclaim-ai-user-notifications-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The users API from Reclaim.ai — 45 operation(s) for users.
  name: Reclaim.ai Users API
  phrasing_intents:
  - id: current
    intent: Get my own user profile
    question: What are my own user details in Reclaim?
  - id: delete_6
    intent: Delete my own user account
    question: How do I delete my own user account?
  - id: patch_2
    intent: Update my own user profile
    question: How do I change my own user details?
  - id: access
    intent: Check my own access to a resource
    question: What access do I have to a given resource?
  - id: accessByEntityType
    intent: Check my own access by entity type
    question: Do I have access to a resource of a particular entity type?
  - id: getAdventures
    intent: List my own adventures
    question: What adventures have I created?
  - id: getAdventure
    intent: Get one of my own adventures
    question: How do I view a single adventure I created?
  - id: updateAdventure
    intent: Mark one of my own adventures complete
    question: How do I mark an adventure as complete?
  phrasing_ops: 49
  slug: reclaim-ai-users-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The webhooks API from Reclaim.ai — 7 operation(s) for webhooks.
  name: Reclaim.ai Webhooks API
  phrasing_intents:
  - id: queryWebhookConfigs
    intent: List webhook configurations
    question: Which webhook endpoints are configured for my team?
  - id: createWebhookConfig
    intent: Create a webhook configuration
    question: How do I register a new webhook URL for my team?
  - id: getMessages
    intent: List delivered webhook messages
    question: Which webhook messages has Reclaim delivered to my URL?
  - id: retry
    intent: Retry failed webhook messages
    question: How do I resend webhook messages that failed to deliver?
  - id: getWebhookVersions
    intent: List webhook API versions
    question: What webhook API versions are available?
  - id: getWebhookConfig
    intent: Get a webhook configuration
    question: What URL and status does a specific webhook config have?
  - id: updateWebhookConfig
    intent: Update a webhook configuration
    question: How do I change the URL of an existing webhook?
  - id: deleteWebhookConfig
    intent: Delete a webhook configuration
    question: How do I remove a webhook config I no longer use?
  phrasing_ops: 10
  slug: reclaim-ai-webhooks-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The websocket API from Reclaim.ai — 7 operation(s) for websocket.
  name: Reclaim.ai Websocket API
  phrasing_intents:
  - id: relay
    intent: Send a websocket relay message
    question: How do I send a message to a websocket connection by its connection ID?
  - id: swaggerHelper
    intent: Send a websocket envelope
    question: How do I send a websocket envelope to a client?
  - id: connect_1
    intent: Connect a websocket client
    question: How do I connect a websocket client to Reclaim?
  - id: defaultHandler
    intent: Handle an unhandled websocket message
    question: What happens when a websocket client sends a message that doesn't match any route?
  - id: disconnect
    intent: Disconnect a websocket client
    question: How do I disconnect a websocket client?
  - id: subscribe
    intent: Subscribe a websocket client to a topic
    question: How do I subscribe a websocket client to a topic?
  - id: unsubscribe_2
    intent: Unsubscribe a websocket client from a topic
    question: How do I unsubscribe a websocket client from a topic?
  phrasing_ops: 7
  slug: reclaim-ai-websocket-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The weekly-report API from Reclaim.ai — 4 operation(s) for weekly-report.
  name: Reclaim.ai Weekly Report API
  phrasing_intents:
  - id: social
    intent: Get a weekly report's social summary
    question: How do I pull the social summary for a weekly report?
  - id: socialImage
    intent: Get a weekly report's social image
    question: Where do I get the image for a weekly report's social summary?
  - id: socialImageAlt
    intent: Get a weekly report social image by tracking code
    question: Can I fetch a weekly report social image using its tracking code?
  - id: unsubscribe_1
    intent: Unsubscribe a weekly report recipient
    question: How do I unsubscribe someone from their weekly report?
  phrasing_ops: 4
  slug: reclaim-ai-weekly-report-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The .well Known API from Reclaim.ai — 13 operation(s) for .well known.
  name: Reclaim.ai .well Known API
  phrasing_intents:
  - id: oauth2Metadata
    intent: Get OAuth 2.0 authorization server metadata
    question: Where is the OAuth 2.0 authorization server endpoint for Reclaim?
  - id: oauth2MetadataMcpSuffix
    intent: Get OAuth 2.0 server metadata for the MCP API
    question: Where is the OAuth 2.0 server endpoint for the MCP API?
  - id: oauth2MetadataMcpSuffix2
    intent: Get OAuth 2.0 server metadata for an MCP subpath
    question: Where is the OAuth 2.0 server endpoint for an MCP subpath?
  - id: oauth2MetadataMcpSuffix1
    intent: Fetch OAuth server metadata
    question: Where is the OAuth authorization server for a given subpath?
  - id: protectedResourceMetadata
    intent: Get protected resource server metadata
    question: Where is the protected resource server endpoint?
  - id: protectedResourceMcpSuffix
    intent: Get protected resource server metadata for the MCP API
    question: Where is the protected resource server endpoint for the MCP API?
  - id: protectedResourceMcpSuffix2
    intent: Get protected resource server metadata for an MCP subpath
    question: Where is the protected resource server endpoint for an MCP subpath?
  - id: protectedResourceMcpSuffix1
    intent: Read the protected resource descriptor
    question: What does the protected resource descriptor for a path suffix contain?
  phrasing_ops: 13
  slug: reclaim-ai-well-known-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Oauth API from Reclaim.ai — 4 operation(s) for oauth.
  name: Reclaim.ai OAUTH API
  phrasing_intents:
  - id: accountInit
    intent: Start the Zoom OAuth account init
    question: How do I begin the Zoom OAuth flow for a user's account?
  - id: developmentInit
    intent: Start the Zoom OAuth development init
    question: How do I start the Zoom OAuth flow in development?
  - id: expandCapabilitiesRedirect
    intent: Request expanded Zoom OAuth scopes
    question: How do I ask a user to grant additional Zoom scopes?
  - id: initZoom
    intent: Start the Zoom OAuth flow
    question: How do I start the Zoom OAuth flow for a user?
  phrasing_ops: 4
  slug: reclaim-ai-oauth-api
- baseURL: https://api.app.reclaim.ai
  baseurl_source: declared
  description: The Oauth2 API from Reclaim.ai — 1 operation(s) for oauth2.
  name: Reclaim.ai Oauth2 API
  phrasing_intents:
  - id: register
    intent: Register an OAuth client
    question: How do I register a new OAuth client for Reclaim?
  phrasing_ops: 1
  slug: reclaim-ai-oauth2-api
artifact_total: 422
asyncapis:
- description: ''
  name: Reclaim Ai Webhooks
  slug: reclaim-ai-webhooks
collections:
- collection_type: open
  name: Reclaim account-time-schemes API
  slug: open-reclaim-ai-account-time-schemes-api
- collection_type: open
  name: Reclaim account-time-schemes accounts API
  slug: open-reclaim-ai-accounts-api
- collection_type: open
  name: Reclaim account-time-schemes action-items API
  slug: open-reclaim-ai-action-items-api
- collection_type: open
  name: Reclaim account-time-schemes actions API
  slug: open-reclaim-ai-actions-api
- collection_type: open
  name: Reclaim account-time-schemes Admin API
  slug: open-reclaim-ai-admin-api
- collection_type: open
  name: Reclaim account-time-schemes analytics API
  slug: open-reclaim-ai-analytics-api
- collection_type: open
  name: Reclaim account-time-schemes Anonymous API
  slug: open-reclaim-ai-anonymous-api
- collection_type: open
  name: Reclaim account-time-schemes api-management API
  slug: open-reclaim-ai-api-management-api
- collection_type: open
  name: Reclaim account-time-schemes asana API
  slug: open-reclaim-ai-asana-api
- collection_type: open
  name: Reclaim account-time-schemes assist API
  slug: open-reclaim-ai-assist-api
- collection_type: open
  name: Reclaim account-time-schemes Assistant API
  slug: open-reclaim-ai-assistant-api
- collection_type: open
  name: Reclaim account-time-schemes Avatar API
  slug: open-reclaim-ai-avatar-api
- collection_type: open
  name: Reclaim account-time-schemes aws-ses API
  slug: open-reclaim-ai-aws-ses-api
- collection_type: open
  name: Reclaim account-time-schemes buildings API
  slug: open-reclaim-ai-buildings-api
- collection_type: open
  name: Reclaim account-time-schemes calendars API
  slug: open-reclaim-ai-calendars-api
- collection_type: open
  name: Reclaim account-time-schemes calendarSyncPolicy API
  slug: open-reclaim-ai-calendarsyncpolicy-api
- collection_type: open
  name: Reclaim account-time-schemes changelog API
  slug: open-reclaim-ai-changelog-api
- collection_type: open
  name: Reclaim account-time-schemes clickup API
  slug: open-reclaim-ai-clickup-api
- collection_type: open
  name: Reclaim account-time-schemes clockwise API
  slug: open-reclaim-ai-clockwise-api
- collection_type: open
  name: Reclaim account-time-schemes contacts API
  slug: open-reclaim-ai-contacts-api
- collection_type: open
  name: Reclaim account-time-schemes credentials API
  slug: open-reclaim-ai-credentials-api
- collection_type: open
  name: Reclaim account-time-schemes delegated-access API
  slug: open-reclaim-ai-delegated-access-api
- collection_type: open
  name: Reclaim account-time-schemes effective-time-policy API
  slug: open-reclaim-ai-effective-time-policy-api
- collection_type: open
  name: Reclaim account-time-schemes Embed API
  slug: open-reclaim-ai-embed-api
- collection_type: open
  name: Reclaim account-time-schemes Enum Registry API
  slug: open-reclaim-ai-enum-registry-api
- collection_type: open
  name: Reclaim account-time-schemes events API
  slug: open-reclaim-ai-events-api
- collection_type: open
  name: Reclaim account-time-schemes extra-types API
  slug: open-reclaim-ai-extra-types-api
- collection_type: open
  name: Reclaim account-time-schemes focus-planner-actions API
  slug: open-reclaim-ai-focus-planner-actions-api
- collection_type: open
  name: Reclaim account-time-schemes focus-settings API
  slug: open-reclaim-ai-focus-settings-api
- collection_type: open
  name: Reclaim account-time-schemes google-add-on API
  slug: open-reclaim-ai-google-add-on-api
- collection_type: open
  name: Reclaim account-time-schemes google-groups API
  slug: open-reclaim-ai-google-groups-api
- collection_type: open
  name: Reclaim account-time-schemes integration API
  slug: open-reclaim-ai-integration-api
- collection_type: open
  name: Reclaim account-time-schemes Integrations API
  slug: open-reclaim-ai-integrations-api
- collection_type: open
  name: Reclaim account-time-schemes interactions API
  slug: open-reclaim-ai-interactions-api
- collection_type: open
  name: Reclaim account-time-schemes Interpreter API
  slug: open-reclaim-ai-interpreter-api
- collection_type: open
  name: Reclaim account-time-schemes invite API
  slug: open-reclaim-ai-invite-api
- collection_type: open
  name: Reclaim account-time-schemes jira API
  slug: open-reclaim-ai-jira-api
- collection_type: open
  name: Reclaim account-time-schemes jira-v2 API
  slug: open-reclaim-ai-jira-v2-api
- collection_type: open
  name: Reclaim account-time-schemes linear API
  slug: open-reclaim-ai-linear-api
- collection_type: open
  name: Reclaim account-time-schemes LLM Tool Approvals API
  slug: open-reclaim-ai-llm-tool-approvals-api
- collection_type: open
  name: Reclaim account-time-schemes matcher API
  slug: open-reclaim-ai-matcher-api
- collection_type: open
  name: Reclaim account-time-schemes Mcp API
  slug: open-reclaim-ai-mcp-api
- collection_type: open
  name: Reclaim account-time-schemes memories API
  slug: open-reclaim-ai-memories-api
- collection_type: open
  name: Reclaim account-time-schemes moment API
  slug: open-reclaim-ai-moment-api
- collection_type: open
  name: Reclaim account-time-schemes notion API
  slug: open-reclaim-ai-notion-api
- collection_type: open
  name: Reclaim account-time-schemes OAuth 2.0 API
  slug: open-reclaim-ai-oauth-2-0-api
- collection_type: open
  name: Reclaim account-time-schemes OAuth 2.0 Client Management API
  slug: open-reclaim-ai-oauth-2-0-client-management-api
- collection_type: open
  name: Reclaim account-time-schemes Oauth API
  slug: open-reclaim-ai-oauth-api
- collection_type: open
  name: Reclaim account-time-schemes Oauth2 API
  slug: open-reclaim-ai-oauth2-api
- collection_type: open
  name: Reclaim account-time-schemes Ok API
  slug: open-reclaim-ai-ok-api
- collection_type: open
  name: Reclaim account-time-schemes oneOnOnes API
  slug: open-reclaim-ai-oneonones-api
- collection_type: open
  name: Reclaim account-time-schemes ooo-calendars API
  slug: open-reclaim-ai-ooo-calendars-api
- collection_type: open
  name: Reclaim account-time-schemes participant-resolution API
  slug: open-reclaim-ai-participant-resolution-api
- collection_type: open
  name: Reclaim account-time-schemes partnerstack API
  slug: open-reclaim-ai-partnerstack-api
- collection_type: open
  name: Reclaim account-time-schemes people API
  slug: open-reclaim-ai-people-api
- collection_type: open
  name: Reclaim account-time-schemes private API
  slug: open-reclaim-ai-private-api
- collection_type: open
  name: Reclaim account-time-schemes quest API
  slug: open-reclaim-ai-quest-api
- collection_type: open
  name: Reclaim account-time-schemes reclaim-tasks API
  slug: open-reclaim-ai-reclaim-tasks-api
- collection_type: open
  name: Reclaim account-time-schemes recommended-tasks API
  slug: open-reclaim-ai-recommended-tasks-api
- collection_type: open
  name: Reclaim account-time-schemes resources API
  slug: open-reclaim-ai-resources-api
- collection_type: open
  name: Reclaim account-time-schemes schedule-actions API
  slug: open-reclaim-ai-schedule-actions-api
- collection_type: open
  name: Reclaim account-time-schemes schedule-availability API
  slug: open-reclaim-ai-schedule-availability-api
- collection_type: open
  name: Reclaim account-time-schemes schedule-policy API
  slug: open-reclaim-ai-schedule-policy-api
- collection_type: open
  name: Reclaim account-time-schemes Scim API
  slug: open-reclaim-ai-scim-api
- collection_type: open
  name: Reclaim account-time-schemes scoring API
  slug: open-reclaim-ai-scoring-api
- collection_type: open
  name: Reclaim account-time-schemes slack API
  slug: open-reclaim-ai-slack-api
- collection_type: open
  name: Reclaim account-time-schemes smart-habit-custom-templates API
  slug: open-reclaim-ai-smart-habit-custom-templates-api
- collection_type: open
  name: Reclaim account-time-schemes smart-habits API
  slug: open-reclaim-ai-smart-habits-api
- collection_type: open
  name: Reclaim account-time-schemes smart-meetings API
  slug: open-reclaim-ai-smart-meetings-api
- collection_type: open
  name: Reclaim account-time-schemes SmartSeriesMigration API
  slug: open-reclaim-ai-smartseriesmigration-api
- collection_type: open
  name: Reclaim account-time-schemes tasks API
  slug: open-reclaim-ai-tasks-api
- collection_type: open
  name: Reclaim account-time-schemes time-scheme API
  slug: open-reclaim-ai-time-scheme-api
- collection_type: open
  name: Reclaim account-time-schemes time-scheme-rules API
  slug: open-reclaim-ai-time-scheme-rules-api
- collection_type: open
  name: Reclaim account-time-schemes Time Window Overrides API
  slug: open-reclaim-ai-time-window-overrides-api
- collection_type: open
  name: Reclaim account-time-schemes timePolicies API
  slug: open-reclaim-ai-timepolicies-api
- collection_type: open
  name: Reclaim account-time-schemes todoist API
  slug: open-reclaim-ai-todoist-api
- collection_type: open
  name: Reclaim account-time-schemes user-notification-settings API
  slug: open-reclaim-ai-user-notification-settings-api
- collection_type: open
  name: Reclaim account-time-schemes user-notifications API
  slug: open-reclaim-ai-user-notifications-api
- collection_type: open
  name: Reclaim account-time-schemes users API
  slug: open-reclaim-ai-users-api
- collection_type: open
  name: Reclaim account-time-schemes webhooks API
  slug: open-reclaim-ai-webhooks-api
- collection_type: open
  name: Reclaim account-time-schemes websocket API
  slug: open-reclaim-ai-websocket-api
- collection_type: open
  name: Reclaim account-time-schemes weekly-report API
  slug: open-reclaim-ai-weekly-report-api
- collection_type: open
  name: Reclaim account-time-schemes .well Known API
  slug: open-reclaim-ai-well-known-api
common:
- group: design
  href: https://artifacts.apis.io/reclaim-ai/rules/reclaim-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/reclaim-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/reclaim-ai/rules/reclaim-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/reclaim-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/reclaim-ai/json-ld/reclaim-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reclaim-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/reclaim-ai/vocabulary/reclaim-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reclaim-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reclaim-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reclaim-ai/asyncapi/reclaim-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reclaim-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/reclaim-ai/data-model/reclaim-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reclaim-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.reclaim.ai/
- group: design
  href: https://artifacts.apis.io/reclaim-ai/conformance/reclaim-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reclaim-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/reclaim-ai/overlays/reclaim-ai-account-time-schemes-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reclaim-ai-account-time-schemes-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/reclaim-ai/llms/reclaim-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reclaim-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/reclaim-ai/well-known/reclaim-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reclaim-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/reclaim-ai/well-known/reclaim-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reclaim-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/reclaim-ai/hosts/reclaim-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reclaim-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/reclaim-ai/integrations/reclaim-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/reclaim-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/reclaim-ai/vendors/reclaim-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reclaim-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/reclaim-ai/packages/reclaim-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/reclaim-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/reclaim-ai/packages/reclaim-ai-packages.yml
  title: ''
  type: Packages
  url: packages/reclaim-ai-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://reclaim.ai/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reclaim.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://help.reclaim.ai/
- group: auth
  title: ''
  type: Security
  url: https://reclaim.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reclaim.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.reclaim.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.reclaim.ai/en/articles/7830342-okta-sso-setup-guide-app-catalog
- group: other
  href: https://artifacts.apis.io/reclaim-ai/capabilities/reclaim-ai-capability-edges.yml
  title: Reclaim.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/reclaim-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reclaim-ai/agentic-access/reclaim-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reclaim-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reclaim-ai/security/reclaim-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/reclaim-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/reclaim-ai/security/reclaim-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reclaim-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reclaim-ai/security/reclaim-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reclaim-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reclaim-ai/authentication/reclaim-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reclaim-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reclaim-ai/scopes/reclaim-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/reclaim-ai-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://reclaim.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.reclaim.ai/en
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/reclaim-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reclaim-ai/
- group: company
  title: ''
  type: Blog
  url: https://reclaim.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://reclaim.ai/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reclaim.ai/
- group: other
  title: ''
  type: X
  url: https://twitter.com/reclaimai
- group: commercial
  href: https://artifacts.apis.io/reclaim-ai/plans/reclaim-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reclaim-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reclaim-ai/rate-limits/reclaim-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reclaim-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reclaim-ai/finops/reclaim-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/reclaim-ai-finops.yml
created: '2026-06-13'
description: Reclaim.ai is an AI‑powered scheduling platform that helps organizations move from reactive scheduling to proactive time optimization. It automates task, habit, and meeting‑buffer management while intelligently protecting focus time and improving meeting quality. The platform integrates with Google Calendar and Outlook, offering a REST API for programmatic control of scheduling, focus‑time protection, and detailed time‑use analytics. Reclaim’s AI surfaces recommendations, enables safe preview and approval of changes, and automates policy enforcement at scale, turning hidden time costs into measurable advantages for teams and enterprises.o protect focus time, improve meeting quality, and provide workforce scheduling analytics.
examples:
- key_count: 10
  name: Reclaim.ai Calendar Example
  slug: reclaim-ai-calendar-example
- key_count: 9
  name: Reclaim.ai Credential Example
  slug: reclaim-ai-credential-example
- key_count: 9
  name: Reclaim.ai Event Example
  slug: reclaim-ai-event-example
- key_count: 2
  name: Reclaim.ai Focussettings Example
  slug: reclaim-ai-focussettings-example
- key_count: 6
  name: Reclaim.ai Notification Example
  slug: reclaim-ai-notification-example
- key_count: 9
  name: Reclaim.ai Task Example
  slug: reclaim-ai-task-example
- key_count: 3
  name: Reclaim.ai Timepolicy Example
  slug: reclaim-ai-timepolicy-example
- key_count: 10
  name: Reclaim.ai User Example
  slug: reclaim-ai-user-example
finops:
- has_sources: true
  method: derived
  name: Reclaim.ai Finops
  primary_unit: seat
  service_category: ''
  slug: reclaim-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reclaim-ai.png
json_schemas:
- name: AccountTimeSchemeCreateRequest
  property_count: 4
  slug: reclaim-ai-account-time-scheme-create-request
- name: AccountTimeSchemePatchRequest
  property_count: 3
  slug: reclaim-ai-account-time-scheme-patch-request
- name: AccountTimeSchemeView
  property_count: 7
  slug: reclaim-ai-account-time-scheme-view
- name: ActionItemCreationRequest
  property_count: 2
  slug: reclaim-ai-action-item-creation-request
- name: AddOnInsertableState
  property_count: 3
  slug: reclaim-ai-add-on-insertable-state
- name: AnalyticsResultView
  property_count: 2
  slug: reclaim-ai-analytics-result-view
- name: AnalyticsResults
  property_count: 2
  slug: reclaim-ai-analytics-results
- name: AnonymousFlags
  property_count: 1
  slug: reclaim-ai-anonymous-flags
- name: AnonymousPartner
  property_count: 1
  slug: reclaim-ai-anonymous-partner
- name: ApiKey
  property_count: 6
  slug: reclaim-ai-api-key
- name: ApplyScheduleActionsRequest
  property_count: 3
  slug: reclaim-ai-apply-schedule-actions-request
- name: ApplyScheduleActionsResponse
  property_count: 3
  slug: reclaim-ai-apply-schedule-actions-response
- name: AsanaAttachedResource
  property_count: 9
  slug: reclaim-ai-asana-attached-resource
- name: AsanaFormMetadata
  property_count: 7
  slug: reclaim-ai-asana-form-metadata
- name: AsanaIntegrationPatch
  property_count: 5
  slug: reclaim-ai-asana-integration-patch
- name: AsanaIntegration
  property_count: 11
  slug: reclaim-ai-asana-integration
- name: AsanaSyncFormSubmission
  property_count: 5
  slug: reclaim-ai-asana-sync-form-submission
- name: AsanaWidgetMetadata
  property_count: 7
  slug: reclaim-ai-asana-widget-metadata
- name: AssistController.AvailabilityDiagnostics
  property_count: 3
  slug: reclaim-ai-assist-controller-availability-diagnostics
- name: AssistantInteractionUpdate
  property_count: 0
  slug: reclaim-ai-assistant-interaction-update
- name: AttendeeResolutionView
  property_count: 5
  slug: reclaim-ai-attendee-resolution-view
- name: AuthorizedDelegatedAccessView
  property_count: 2
  slug: reclaim-ai-authorized-delegated-access-view
- name: AvailablePolicyTypesResponse
  property_count: 1
  slug: reclaim-ai-available-policy-types-response
- name: BasicTimeSchemeView
  property_count: 6
  slug: reclaim-ai-basic-time-scheme-view
- name: BogusRequest
  property_count: 3
  slug: reclaim-ai-bogus-request
- name: BuildingView
  property_count: 6
  slug: reclaim-ai-building-view
- name: BuildingsPage
  property_count: 4
  slug: reclaim-ai-buildings-page
- name: CalendarEntryView
  property_count: 18
  slug: reclaim-ai-calendar-entry-view
- name: CalendarEventV2
  property_count: 33
  slug: reclaim-ai-calendar-event-v2
- name: CalendarRequest
  property_count: 1
  slug: reclaim-ai-calendar-request
- name: Calendar
  property_count: 39
  slug: reclaim-ai-calendar
- name: CalendarSyncPolicyRequest
  property_count: 1
  slug: reclaim-ai-calendar-sync-policy-request
- name: CalendarSyncPolicy
  property_count: 15
  slug: reclaim-ai-calendar-sync-policy
- name: CalendarSyncPolicyWithCalendars
  property_count: 17
  slug: reclaim-ai-calendar-sync-policy-with-calendars
- name: CalendarSync
  property_count: 9
  slug: reclaim-ai-calendar-sync
- name: CalendarView
  property_count: 16
  slug: reclaim-ai-calendar-view
- name: Calendar
  property_count: 39
  slug: reclaim-ai-calendar
- name: CalendarView
  property_count: 16
  slug: reclaim-ai-calendarview
- name: ChangeLogEntryView
  property_count: 13
  slug: reclaim-ai-change-log-entry-view
- name: CleanRequest
  property_count: 5
  slug: reclaim-ai-clean-request
- name: ClickUpIntegrationDetails
  property_count: 6
  slug: reclaim-ai-click-up-integration-details
- name: ClickUpIntegrationPatch
  property_count: 7
  slug: reclaim-ai-click-up-integration-patch
- name: ClickUpIntegration
  property_count: 11
  slug: reclaim-ai-click-up-integration
- name: ClockwiseEventCleanupService.CleanupResult
  property_count: 3
  slug: reclaim-ai-clockwise-event-cleanup-service-cleanup-result
- name: ClockwiseEventCleanupService.DetectionResult
  property_count: 2
  slug: reclaim-ai-clockwise-event-cleanup-service-detection-result
- name: ClockwiseImportDto
  property_count: 7
  slug: reclaim-ai-clockwise-import-dto
- name: CompleteQuestRequest
  property_count: 2
  slug: reclaim-ai-complete-quest-request
- name: ConnectedAccount
  property_count: 63
  slug: reclaim-ai-connected-account
- name: ConnectedCalendarCreateRequest
  property_count: 2
  slug: reclaim-ai-connected-calendar-create-request
- name: ConnectedCalendarUpdateRequest
  property_count: 1
  slug: reclaim-ai-connected-calendar-update-request
- name: ContactView
  property_count: 10
  slug: reclaim-ai-contact-view
- name: CreateCalendarSyncRequest
  property_count: 9
  slug: reclaim-ai-create-calendar-sync-request
- name: CreateDelegateAccessRequest
  property_count: 1
  slug: reclaim-ai-create-delegate-access-request
- name: CreateReclaimTaskRequest
  property_count: 5
  slug: reclaim-ai-create-reclaim-task-request
- name: CreateSmartHabitCustomTemplateRequest
  property_count: 18
  slug: reclaim-ai-create-smart-habit-custom-template-request
- name: CreateSmartHabitRequest
  property_count: 37
  slug: reclaim-ai-create-smart-habit-request
- name: CreateSmartMeetingRequest
  property_count: 37
  slug: reclaim-ai-create-smart-meeting-request
- name: CreateTaskAtTimeView
  property_count: 2
  slug: reclaim-ai-create-task-at-time-view
- name: CreateZoomMeetingRequest
  property_count: 4
  slug: reclaim-ai-create-zoom-meeting-request
- name: CreateZoomMeetingResponse
  property_count: 2
  slug: reclaim-ai-create-zoom-meeting-response
- name: Credential
  property_count: 22
  slug: reclaim-ai-credential
- name: Credential
  property_count: 22
  slug: reclaim-ai-credential
- name: CustomTimePolicy
  property_count: 4
  slug: reclaim-ai-custom-time-policy
- name: DailyHabit_1
  property_count: 42
  slug: reclaim-ai-daily-habit-1
- name: DailyHabit_2
  property_count: 42
  slug: reclaim-ai-daily-habit-2
- name: DailyHabit
  property_count: 34
  slug: reclaim-ai-daily-habit
- name: DailyHabitTemplate
  property_count: 13
  slug: reclaim-ai-daily-habit-template
- name: DelegatedAccessToggleRequest
  property_count: 1
  slug: reclaim-ai-delegated-access-toggle-request
- name: DelegatedAccessView
  property_count: 4
  slug: reclaim-ai-delegated-access-view
- name: DeprecatedClickUpIntegrationPatch
  property_count: 7
  slug: reclaim-ai-deprecated-click-up-integration-patch
- name: DropboxEmbedSessionController.IssueCodeRequest
  property_count: 3
  slug: reclaim-ai-dropbox-embed-session-controller-issue-code-request
- name: DropboxEmbedSessionController.IssueCodeResponse
  property_count: 1
  slug: reclaim-ai-dropbox-embed-session-controller-issue-code-response
- name: DropboxEmbedSessionController.RedeemSessionRequest
  property_count: 3
  slug: reclaim-ai-dropbox-embed-session-controller-redeem-session-request
- name: EffectiveTimePolicyRequest
  property_count: 5
  slug: reclaim-ai-effective-time-policy-request
- name: EffectiveTimePolicyView
  property_count: 2
  slug: reclaim-ai-effective-time-policy-view
- name: EnumsController.EnumsForFrontend
  property_count: 1
  slug: reclaim-ai-enums-controller-enums-for-frontend
- name: EventKey
  property_count: 2
  slug: reclaim-ai-event-key
- name: EventList
  property_count: 1
  slug: reclaim-ai-event-list
- name: EventMatcherTag
  property_count: 0
  slug: reclaim-ai-event-matcher-tag
- name: Event
  property_count: 58
  slug: reclaim-ai-event
- name: EventWithData
  property_count: 59
  slug: reclaim-ai-event-with-data
- name: Event
  property_count: 58
  slug: reclaim-ai-event
- name: FocusInsightsViewV3
  property_count: 1
  slug: reclaim-ai-focus-insights-view-v3
- name: FocusPlannerActionResult
  property_count: 3
  slug: reclaim-ai-focus-planner-action-result
- name: FocusSettings
  property_count: 2
  slug: reclaim-ai-focussettings
- name: GenerateEventMatcherRequest
  property_count: 2
  slug: reclaim-ai-generate-event-matcher-request
- name: GenerateEventMatcherResponse
  property_count: 2
  slug: reclaim-ai-generate-event-matcher-response
- name: GoogleAddOnSettings
  property_count: 1
  slug: reclaim-ai-google-add-on-settings
- name: GroupExpansionView
  property_count: 3
  slug: reclaim-ai-group-expansion-view
- name: GtdTask
  property_count: 0
  slug: reclaim-ai-gtd-task
- name: HabitTemplateKey
  property_count: 0
  slug: reclaim-ai-habit-template-key
- name: IdealTimeAvailabilityView
  property_count: 1
  slug: reclaim-ai-ideal-time-availability-view
- name: InteractionRecordView
  property_count: 9
  slug: reclaim-ai-interaction-record-view
- name: InteractionSessionView
  property_count: 7
  slug: reclaim-ai-interaction-session-view
- name: Interaction
  property_count: 0
  slug: reclaim-ai-interaction
- name: InterpretedPlanGet
  property_count: 3
  slug: reclaim-ai-interpreted-plan-get
- name: InterpretedPlansGet
  property_count: 1
  slug: reclaim-ai-interpreted-plans-get
- name: InviteeEligibility
  property_count: 4
  slug: reclaim-ai-invitee-eligibility
- name: JiraIntegrationPatch
  property_count: 9
  slug: reclaim-ai-jira-integration-patch
- name: JiraIntegration
  property_count: 13
  slug: reclaim-ai-jira-integration
- name: JiraV2IntegrationView
  property_count: 3
  slug: reclaim-ai-jira-v2-integration-view
- name: KnownTaggedEventMatchersResponse
  property_count: 1
  slug: reclaim-ai-known-tagged-event-matchers-response
- name: LinearIntegrationPatch
  property_count: 9
  slug: reclaim-ai-linear-integration-patch
- name: LinearIntegration
  property_count: 13
  slug: reclaim-ai-linear-integration
- name: LinearTaskDetails
  property_count: 9
  slug: reclaim-ai-linear-task-details
- name: LlmChatToolApproval
  property_count: 4
  slug: reclaim-ai-llm-chat-tool-approval
- name: LlmToolApprovalController.ApproveToolRequest
  property_count: 2
  slug: reclaim-ai-llm-tool-approval-controller-approve-tool-request
- name: LockChangedMetadataView
  property_count: 4
  slug: reclaim-ai-lock-changed-metadata-view
- name: MatchingEventsRequest
  property_count: 4
  slug: reclaim-ai-matching-events-request
- name: MessagePost
  property_count: 3
  slug: reclaim-ai-message-post
- name: MigrateUserAssistResponse
  property_count: 0
  slug: reclaim-ai-migrate-user-assist-response
- name: Moment
  property_count: 3
  slug: reclaim-ai-moment
- name: NotificationKeyRequest
  property_count: 1
  slug: reclaim-ai-notification-key-request
- name: NotificationSettingsRequest
  property_count: 2
  slug: reclaim-ai-notification-settings-request
- name: NotificationSettingsView
  property_count: 2
  slug: reclaim-ai-notification-settings-view
- name: NotificationWithMessages
  property_count: 2
  slug: reclaim-ai-notification-with-messages
- name: Notification
  property_count: 6
  slug: reclaim-ai-notification
- name: NotionIntegrationView
  property_count: 3
  slug: reclaim-ai-notion-integration-view
- name: OAuthClient
  property_count: 10
  slug: reclaim-ai-oauth-client
- name: OAuth2ClientController.CreateClientRequest
  property_count: 5
  slug: reclaim-ai-oauth2-client-controller-create-client-request
- name: OAuth2ClientController.UpdateClientRequest
  property_count: 4
  slug: reclaim-ai-oauth2-client-controller-update-client-request
- name: OAuth2RegistrationController.RegistrationRequest
  property_count: 3
  slug: reclaim-ai-oauth2-registration-controller-registration-request
- name: OnboardedState
  property_count: 11
  slug: reclaim-ai-onboarded-state
- name: OnboardingChecklist
  property_count: 3
  slug: reclaim-ai-onboarding-checklist
- name: OptionsLoadEndpointRequest
  property_count: 2
  slug: reclaim-ai-options-load-endpoint-request
- name: OrgMetadata
  property_count: 7
  slug: reclaim-ai-org-metadata
- name: Page_ReclaimTaskView_
  property_count: 7
  slug: reclaim-ai-page-reclaim-task-view
- name: Page_RecurringSeriesView_
  property_count: 7
  slug: reclaim-ai-page-recurring-series-view
- name: Page_UserMemoryView_
  property_count: 7
  slug: reclaim-ai-page-user-memory-view
- name: PatchSmartHabitCustomTemplateRequest
  property_count: 18
  slug: reclaim-ai-patch-smart-habit-custom-template-request
- name: PatchSmartHabitRequest
  property_count: 32
  slug: reclaim-ai-patch-smart-habit-request
- name: PatchSmartMeetingRequest
  property_count: 32
  slug: reclaim-ai-patch-smart-meeting-request
- name: PeriodSkippedDueToReservedWordMetadataView
  property_count: 5
  slug: reclaim-ai-period-skipped-due-to-reserved-word-metadata-view
- name: PeriodSkippedMetadataView
  property_count: 2
  slug: reclaim-ai-period-skipped-metadata-view
- name: PersonContactView
  property_count: 11
  slug: reclaim-ai-person-contact-view
- name: PlannerActionIntermediateResult
  property_count: 4
  slug: reclaim-ai-planner-action-intermediate-result
- name: ProductUsageReport
  property_count: 7
  slug: reclaim-ai-product-usage-report
- name: ReclaimTask
  property_count: 12
  slug: reclaim-ai-reclaim-task
- name: RecommendedPoliciesResponse
  property_count: 1
  slug: reclaim-ai-recommended-policies-response
- name: RecommendedTaskGroup
  property_count: 4
  slug: reclaim-ai-recommended-task-group
- name: RecommendedTask
  property_count: 10
  slug: reclaim-ai-recommended-task
- name: RecurringAssignmentInstance
  property_count: 8
  slug: reclaim-ai-recurring-assignment-instance
- name: RecurringOneOnOne_1
  property_count: 42
  slug: reclaim-ai-recurring-one-on-one-1
- name: RecurringOneOnOne_2
  property_count: 42
  slug: reclaim-ai-recurring-one-on-one-2
- name: RecurringOneOnOneRespondRequest
  property_count: 1
  slug: reclaim-ai-recurring-one-on-one-respond-request
- name: RecurringOneOnOne
  property_count: 37
  slug: reclaim-ai-recurring-one-on-one
- name: Reindex
  property_count: 2
  slug: reclaim-ai-reindex
- name: RepairCustomersRequest
  property_count: 1
  slug: reclaim-ai-repair-customers-request
- name: Resources
  property_count: 6
  slug: reclaim-ai-resources
- name: RoomView
  property_count: 12
  slug: reclaim-ai-room-view
- name: RsvpResponseBody
  property_count: 4
  slug: reclaim-ai-rsvp-response-body
- name: ScheduleActionRequest
  property_count: 3
  slug: reclaim-ai-schedule-action-request
- name: ScheduleActionResponse
  property_count: 5
  slug: reclaim-ai-schedule-action-response
- name: SchedulePolicy
  property_count: 0
  slug: reclaim-ai-schedulepolicy
- name: ScimPatch
  property_count: 2
  slug: reclaim-ai-scim-patch
- name: ScimUser
  property_count: 14
  slug: reclaim-ai-scim-user
- name: SessionAwareIdealTimeAvailabilityRequest
  property_count: 5
  slug: reclaim-ai-session-aware-ideal-time-availability-request
- name: SessionInteractionRequest
  property_count: 4
  slug: reclaim-ai-session-interaction-request
- name: SessionInteractionResponse
  property_count: 7
  slug: reclaim-ai-session-interaction-response
- name: SharedSmartHabit
  property_count: 8
  slug: reclaim-ai-shared-smart-habit
- name: SlackSettingsView
  property_count: 1
  slug: reclaim-ai-slack-settings-view
- name: SlackSettings
  property_count: 19
  slug: reclaim-ai-slacksettings
- name: SmartHabitCustomTemplateView
  property_count: 21
  slug: reclaim-ai-smart-habit-custom-template-view
- name: SmartHabitTemplate
  property_count: 14
  slug: reclaim-ai-smart-habit-template
- name: SmartMeetingCandidatesResponse
  property_count: 1
  slug: reclaim-ai-smart-meeting-candidates-response
- name: SmartSeriesActionPlannedResult
  property_count: 4
  slug: reclaim-ai-smart-series-action-planned-result
- name: SmartSeriesAttendeeRequest
  property_count: 9
  slug: reclaim-ai-smart-series-attendee-request
- name: SmartSeriesEventMovedView
  property_count: 9
  slug: reclaim-ai-smart-series-event-moved-view
- name: SmartSeriesLineageView
  property_count: 10
  slug: reclaim-ai-smart-series-lineage-view
- name: SmartSeriesPeriodView
  property_count: 15
  slug: reclaim-ai-smart-series-period-view
- name: SubscribeAction
  property_count: 2
  slug: reclaim-ai-subscribe-action
- name: SuggestedTimesRequest
  property_count: 7
  slug: reclaim-ai-suggested-times-request
- name: SuggestedTimesView
  property_count: 1
  slug: reclaim-ai-suggested-times-view
- name: TaskPatch
  property_count: 3
  slug: reclaim-ai-task-patch
- name: Task
  property_count: 32
  slug: reclaim-ai-task
- name: Task
  property_count: 32
  slug: reclaim-ai-task
- name: TeamAnalyticsV4Request
  property_count: 4
  slug: reclaim-ai-team-analytics-v4-request
- name: TeamAnalyticsV4View
  property_count: 4
  slug: reclaim-ai-team-analytics-v4-view
- name: TeamFocusSettingsCreateRequest
  property_count: 8
  slug: reclaim-ai-team-focus-settings-create-request
- name: TeamFocusSettingsPatchRequest
  property_count: 9
  slug: reclaim-ai-team-focus-settings-patch-request
- name: TeamFocusSettingsView
  property_count: 10
  slug: reclaim-ai-team-focus-settings-view
- name: TeamMetadataFilterView
  property_count: 2
  slug: reclaim-ai-team-metadata-filter-view
- name: TeamOOOCalendarCreateRequest
  property_count: 2
  slug: reclaim-ai-team-ooocalendar-create-request
- name: TeamOOOCalendarDetailedView
  property_count: 14
  slug: reclaim-ai-team-ooocalendar-detailed-view
- name: TeamOOOCalendarLinkRequest
  property_count: 1
  slug: reclaim-ai-team-ooocalendar-link-request
- name: TeamOOOCalendarView
  property_count: 13
  slug: reclaim-ai-team-ooocalendar-view
- name: TeamOOOCalendarViewUpdateRequest
  property_count: 11
  slug: reclaim-ai-team-ooocalendar-view-update-request
- name: TentativeSlot
  property_count: 24
  slug: reclaim-ai-tentative-slot
- name: ThinPerson
  property_count: 7
  slug: reclaim-ai-thin-person
- name: TimeSchemeCreateRequest
  property_count: 7
  slug: reclaim-ai-time-scheme-create-request
- name: TimeSchemeIntegrationRuleCreateRequest
  property_count: 8
  slug: reclaim-ai-time-scheme-integration-rule-create-request
- name: TimeSchemeIntegrationRuleReindexRequest
  property_count: 4
  slug: reclaim-ai-time-scheme-integration-rule-reindex-request
- name: TimeSchemeIntegrationRule
  property_count: 11
  slug: reclaim-ai-time-scheme-integration-rule
- name: TimeSchemeIntegrationRuleUpdateRequest
  property_count: 5
  slug: reclaim-ai-time-scheme-integration-rule-update-request
- name: TimeScheme
  property_count: 10
  slug: reclaim-ai-time-scheme
- name: TimeSchemeUpdateRequest
  property_count: 7
  slug: reclaim-ai-time-scheme-update-request
- name: TimeWindowOverrideRequest
  property_count: 3
  slug: reclaim-ai-time-window-override-request
- name: TimeWindowOverridesView
  property_count: 2
  slug: reclaim-ai-time-window-overrides-view
- name: TimePolicy
  property_count: 3
  slug: reclaim-ai-timepolicy
- name: TodoistIntegrationDetails
  property_count: 15
  slug: reclaim-ai-todoist-integration-details
- name: TodoistIntegrationPatch
  property_count: 9
  slug: reclaim-ai-todoist-integration-patch
- name: TodoistIntegration
  property_count: 15
  slug: reclaim-ai-todoist-integration
- name: TokenPage_RoomAvailabilityView_
  property_count: 3
  slug: reclaim-ai-token-page-room-availability-view
- name: TokenPage_RoomView_
  property_count: 3
  slug: reclaim-ai-token-page-room-view
- name: UnsubscribeAction
  property_count: 1
  slug: reclaim-ai-unsubscribe-action
- name: UpcomingPolicyEventsResponse
  property_count: 0
  slug: reclaim-ai-upcoming-policy-events-response
- name: UpdateReclaimTaskRequest
  property_count: 6
  slug: reclaim-ai-update-reclaim-task-request
- name: UpdateRecommendedTaskStatusRequest
  property_count: 1
  slug: reclaim-ai-update-recommended-task-status-request
- name: UserAdventures
  property_count: 1
  slug: reclaim-ai-user-adventures
- name: UserAssistMigrationLogView
  property_count: 7
  slug: reclaim-ai-user-assist-migration-log-view
- name: UserFocusSettingsCreateRequest
  property_count: 9
  slug: reclaim-ai-user-focus-settings-create-request
- name: UserFocusSettingsPatchRequest
  property_count: 10
  slug: reclaim-ai-user-focus-settings-patch-request
- name: UserFocusSettingsView
  property_count: 12
  slug: reclaim-ai-user-focus-settings-view
- name: UserPayload
  property_count: 6
  slug: reclaim-ai-user-payload
- name: UserPostOnboardPatchRequest
  property_count: 15
  slug: reclaim-ai-user-post-onboard-patch-request
- name: UserQuests
  property_count: 1
  slug: reclaim-ai-user-quests
- name: User
  property_count: 46
  slug: reclaim-ai-user
- name: UserWithIntercomHash
  property_count: 47
  slug: reclaim-ai-user-with-intercom-hash
- name: User
  property_count: 46
  slug: reclaim-ai-user
- name: UserView
  property_count: 3
  slug: reclaim-ai-userview
- name: WebSocketResponseEnvelope
  property_count: 6
  slug: reclaim-ai-web-socket-response-envelope
- name: WebhookConfigRequest
  property_count: 5
  slug: reclaim-ai-webhook-config-request
- name: WebhookConfig
  property_count: 6
  slug: reclaim-ai-webhook-config
- name: WebhookMessageView
  property_count: 12
  slug: reclaim-ai-webhook-message-view
- name: WebhookRetryRequest
  property_count: 1
  slug: reclaim-ai-webhook-retry-request
- name: WebhookSecret
  property_count: 1
  slug: reclaim-ai-webhook-secret
- name: WeeklyReportTemplateData
  property_count: 18
  slug: reclaim-ai-weekly-report-template-data
- name: WeeklyReportUnsubscribeRequest
  property_count: 2
  slug: reclaim-ai-weekly-report-unsubscribe-request
- name: ZoomMeetingAssets
  property_count: 19
  slug: reclaim-ai-zoom-meeting-assets
- name: ZoomUser
  property_count: 5
  slug: reclaim-ai-zoom-user
jsonld:
- class_count: 19
  name: Reclaim Ai Context
  property_count: 80
  slug: reclaim-ai-context
layout: provider
modified: '2026-06-13'
name: Reclaim.ai
nav: Providers
network: true
overview: 'Reclaim.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 83 APIs, including Account Time Schemes API, Accounts API, Action Items API, and 80 more. Tagged areas include Artificial Intelligence, Scheduling, Calendar, Productivity, and Task.


  The Reclaim.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Reclaim.ai''s developer surface includes support, getting-started guide, authentication, documentation, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Reclaim.ai Plans Pricing
  plan_count: 9
  slug: reclaim-ai-plans-pricing
- name: Reclaim.ai Price Estimates
  plan_count: 0
  slug: reclaim-ai-price-estimates
random_paper: 20
rate_limits:
- limit_count: 0
  name: Reclaim.ai Rate Limits
  slug: reclaim-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Reclaim.ai — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: reclaim-ai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Reclaim.ai API Rules
  rule_count: 52
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 12
  slug: reclaim-ai-rules
scopes:
- name: Reclaim.ai Scopes
  scope_count: 3
  slug: reclaim-ai-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.46
  coverage:
    artifact_dirs: 38
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 45.5
    contract_quality: 58.7
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 62.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 83
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reclaim-ai/reclaim-ai-2026-06-20T192710.png
security:
- kind: authentication
  name: Reclaim.ai Authentication
  slug: reclaim-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Reclaim.ai Domain Security
  slug: reclaim-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Reclaim.ai Vulnerability Disclosure
  slug: reclaim-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Reclaim.ai Trust Center
  slug: reclaim-ai-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: reclaim-ai-create-task
  slug: reclaim-ai-create-task
  url: https://artifacts.apis.io/reclaim-ai/skills/reclaim-ai-create-task.md
- name: reclaim-ai-create-webhook
  slug: reclaim-ai-create-webhook
  url: https://artifacts.apis.io/reclaim-ai/skills/reclaim-ai-create-webhook.md
- name: reclaim-ai-delete-integration
  slug: reclaim-ai-delete-integration
  url: https://artifacts.apis.io/reclaim-ai/skills/reclaim-ai-delete-integration.md
- name: reclaim-ai-update-app-notifications
  slug: reclaim-ai-update-app-notifications
  url: https://artifacts.apis.io/reclaim-ai/skills/reclaim-ai-update-app-notifications.md
slug: reclaim-ai
tags:
- Artificial Intelligence
- Scheduling
- Calendar
- Productivity
- Task
- Habits
- Time Management
- Meetings
- Focus Time
website: https://reclaim.ai/
---
