---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 74.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 236
  human_in_the_loop: 3
  name: Cal.com Agentic Access
  operation_count: 417
  slug: cal-com-agentic-access
  summary_line: 417 operations · 236 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Api Keys API from Cal.com — 1 operation(s) for api keys.
  name: Cal.com Api Keys API
  phrasing_intents:
  - id: ApiKeysController_refresh
    intent: Rotate an API key
    question: How do I rotate an API key and get a new one?
  phrasing_ops: 1
  slug: cal-com-api-keys-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Bookings API from Cal.com — 16 operation(s) for bookings.
  name: Cal.com Bookings API
  phrasing_intents:
  - id: BookingsController_2026_02_25_createBooking
    intent: Create a new booking
    question: How do I create a new booking in Cal.com?
  - id: BookingsController_2026_05_01_getBookings
    intent: List bookings with cursor pagination
    question: How do I list all my bookings with cursor pagination?
  - id: BookingsController_2026_02_25_getBookingBySeatUid
    intent: Get a booking by seat UID
    question: How do I look up a booking when I only have the seat UID?
  - id: BookingsController_2026_02_25_getBooking
    intent: Get a booking by UID
    question: How do I fetch a single booking by its UID?
  - id: BookingsController_2026_02_25_getBookingRecordings
    intent: Get recordings of a booking
    question: Where do I get the recording links for a meeting?
  - id: BookingsController_2026_02_25_getBookingTranscripts
    intent: Get transcripts of a booking
    question: Can I download the transcript of a meeting?
  - id: BookingsController_2026_02_25_rescheduleBooking
    intent: Reschedule a booking
    question: How do I move an accepted booking to a new time?
  - id: BookingsController_2026_02_25_cancelBooking
    intent: Cancel a booking
    question: How do I cancel a booking I created?
  phrasing_ops: 19
  slug: cal-com-bookings-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Bookings / Attendees API from Cal.com — 2 operation(s) for bookings / attendees.
  name: Cal.com Bookings / Attendees API
  phrasing_intents:
  - id: BookingAttendeesController_2024_08_13_getBookingAttendees
    intent: List attendees on a booking
    question: Who is on a booking?
  - id: BookingAttendeesController_2024_08_13_addAttendee
    intent: Add an attendee to a booking
    question: How do I add a guest to a booking?
  - id: BookingAttendeesController_2024_08_13_getBookingAttendee
    intent: Get one attendee on a booking
    question: Can I fetch a single attendee from a booking?
  phrasing_ops: 3
  slug: cal-com-bookings-attendees-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Bookings / Guests API from Cal.com — 1 operation(s) for bookings / guests.
  name: Cal.com Bookings / Guests API
  phrasing_intents:
  - id: BookingGuestsController_2024_08_13_addGuests
    intent: Add guests to a booking
    question: How do I add guests to an existing booking?
  phrasing_ops: 1
  slug: cal-com-bookings-guests-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Cal Unified Calendars API from Cal.com — 8 operation(s) for cal unified calendars.
  name: Cal.com Cal Unified Calendars API
  phrasing_intents:
  - id: CalUnifiedCalendarsController_getCalendarEventDetails
    intent: Get a meeting's details from a calendar
    question: How do I pull the details of a meeting from a user's calendar?
  - id: CalUnifiedCalendarsController_updateCalendarEvent
    intent: Update a meeting in a calendar
    question: How do I reschedule a meeting in a user's calendar?
  phrasing_ops: 2
  slug: cal-com-cal-unified-calendars-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Calendars API from Cal.com — 9 operation(s) for calendars.
  name: Cal.com Calendars API
  phrasing_intents:
  - id: CalendarsController_createIcsFeed
    intent: Save an ICS calendar feed
    question: How do I add an ICS feed to my calendar?
  - id: CalendarsController_checkIcsFeed
    intent: Check an ICS feed
    question: Is my ICS feed working?
  - id: CalendarsController_getBusyTimes
    intent: Get busy times from a calendar
    question: When is a calendar busy?
  - id: CalendarsController_getCalendars
    intent: List connected calendars
    question: Which calendars are connected to my account?
  - id: CalendarsController_redirect
    intent: Get a calendar connection URL
    question: How do I connect a Google or Outlook calendar?
  - id: CalendarsController_save
    intent: Save Google or Outlook calendar credentials
    question: How do I save Google or Outlook calendar credentials?
  - id: CalendarsController_syncCredentials
    intent: Save Apple calendar credentials
    question: How do I connect my Apple iCloud calendar?
  - id: CalendarsController_check
    intent: Check a calendar connection
    question: Is my calendar connected?
  phrasing_ops: 9
  slug: cal-com-calendars-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Conferencing API from Cal.com — 7 operation(s) for conferencing.
  name: Cal.com Conferencing API
  phrasing_intents:
  - id: ConferencingController_connect
    intent: Connect Google Meet to Cal.com
    question: How do I connect Google Meet to my Cal.com account?
  - id: ConferencingController_redirect
    intent: Start OAuth for Zoom or Teams
    question: How do I get the OAuth URL for Zoom or Microsoft Teams?
  - id: ConferencingController_save
    intent: Save the OAuth callback for a conferencing app
    question: What happens after the user authorizes Zoom or Teams?
  - id: ConferencingController_listInstalledConferencingApps
    intent: List my conferencing apps
    question: Which conferencing apps are connected to my account?
  - id: ConferencingController_default
    intent: Set my default conferencing app
    question: How do I make Google Meet my default video app?
  - id: ConferencingController_getDefault
    intent: Get my default conferencing app
    question: Which conferencing app is my default?
  - id: ConferencingController_disconnect
    intent: Disconnect a conferencing app
    question: How do I disconnect Google Meet from Cal.com?
  phrasing_ops: 7
  slug: cal-com-conferencing-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: 'The Deprecated: Platform / Managed Users API from Cal.com — 4 operation(s) for deprecated: platform / managed users.'
  name: 'Cal.com Deprecated: Platform / Managed Users API'
  phrasing_intents:
  - id: OAuthClientUsersController_getManagedUsers
    intent: List managed users of an OAuth client
    question: Which managed users does my OAuth client have?
  - id: OAuthClientUsersController_createUser
    intent: Create a managed user
    question: How do I add a new managed user to my OAuth client?
  - id: OAuthClientUsersController_getUserById
    intent: Get a managed user
    question: What are the details of one managed user?
  - id: OAuthClientUsersController_updateUser
    intent: Update a managed user
    question: How do I change a managed user's email or bio?
  - id: OAuthClientUsersController_deleteUser
    intent: Delete a managed user
    question: How do I remove a managed user from my OAuth client?
  - id: OAuthClientUsersController_forceRefresh
    intent: Force refresh a managed user's tokens
    question: My managed user lost their access token; can I get new ones?
  - id: OAuthFlowController_refreshTokens
    intent: Refresh a managed user's tokens
    question: How do I get a new access token when a managed user's token expired?
  phrasing_ops: 7
  slug: cal-com-deprecated-platform-managed-users-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: 'The Deprecated: Platform OAuth Clients API from Cal.com — 2 operation(s) for deprecated: platform oauth clients.'
  name: 'Cal.com Deprecated: Platform OAuth Clients API'
  phrasing_intents:
  - id: OAuthClientsController_createOAuthClient
    intent: Create an OAuth client
    question: How do I register an OAuth client for my app?
  - id: OAuthClientsController_getOAuthClients
    intent: List OAuth clients
    question: Which OAuth clients have I registered?
  - id: OAuthClientsController_getOAuthClientById
    intent: Get an OAuth client
    question: What redirect URIs and permissions does one OAuth client have?
  - id: OAuthClientsController_updateOAuthClient
    intent: Update an OAuth client (deprecated)
    question: How do I change an OAuth client's name or logo in Cal.com?
  - id: OAuthClientsController_deleteOAuthClient
    intent: Delete an OAuth client
    question: How do I revoke an OAuth client I no longer use?
  phrasing_ops: 5
  slug: cal-com-deprecated-platform-oauth-clients-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: 'The Deprecated: Platform / Webhooks API from Cal.com — 2 operation(s) for deprecated: platform / webhooks.'
  name: 'Cal.com Deprecated: Platform / Webhooks API'
  phrasing_intents:
  - id: OAuthClientWebhooksController_createOAuthClientWebhook
    intent: Create a webhook for an OAuth client
    question: How do I send booking events to my own endpoint with an OAuth client?
  - id: OAuthClientWebhooksController_getOAuthClientWebhooks
    intent: List an OAuth client's webhooks
    question: Which webhooks are registered for my OAuth client?
  - id: OAuthClientWebhooksController_deleteAllOAuthClientWebhooks
    intent: Delete all webhooks of an OAuth client
    question: How do I remove every webhook from an OAuth client?
  - id: OAuthClientWebhooksController_updateOAuthClientWebhook
    intent: Update a webhook of an OAuth client
    question: How do I change the URL or triggers of an existing webhook?
  - id: OAuthClientWebhooksController_getOAuthClientWebhook
    intent: Get one webhook of an OAuth client
    question: What triggers and URL does a specific webhook of my OAuth client use?
  - id: OAuthClientWebhooksController_deleteOAuthClientWebhook
    intent: Delete one webhook of an OAuth client
    question: How do I stop a single webhook from firing on my OAuth client?
  phrasing_ops: 6
  slug: cal-com-deprecated-platform-webhooks-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Destination Calendars API from Cal.com — 1 operation(s) for destination calendars.
  name: Cal.com Destination Calendars API
  phrasing_intents:
  - id: DestinationCalendarsController_updateDestinationCalendars
    intent: Update a destination calendar
    question: How do I change which calendar a destination calendar points to?
  phrasing_ops: 1
  slug: cal-com-destination-calendars-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Event Types API from Cal.com — 2 operation(s) for event types.
  name: Cal.com Event Types API
  phrasing_intents:
  - id: EventTypesController_2026_06_12_getEventTypeCalendarInvites
    intent: Get an event type's calendar invite templates
    question: What host and guest calendar invite templates does an event type use?
  - id: EventTypesController_2026_06_12_updateEventTypeCalendarInvites
    intent: Update an event type's calendar invite templates
    question: How do I change the host or guest calendar invite description for an event type?
  - id: EventTypesController_2026_06_12_createEventType
    intent: Create an event type
    question: How do I create a new event type?
  - id: EventTypesController_2026_06_12_getEventTypes
    intent: List event types
    question: Which event types do I have set up?
  - id: EventTypesController_2026_06_12_getEventTypeHistory
    intent: Get an event type's change history
    question: What changes have been made to an event type over time?
  - id: EventTypesController_2026_06_12_getSchedulingConfig
    intent: Get an event type's scheduling configuration
    question: What scheduling configuration does an event type use?
  - id: EventTypesController_2026_06_12_getCrmSyncErrors
    intent: List CRM sync errors for an event type
    question: Which CRM sync errors does an event type have?
  - id: EventTypesController_2026_06_12_getEventTypeById
    intent: Get an event type
    question: What are the settings of a specific event type?
  phrasing_ops: 15
  slug: cal-com-event-types-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Event Types Private Links API from Cal.com — 2 operation(s) for event types private links.
  name: Cal.com Event Types Private Links API
  phrasing_intents:
  - id: EventTypesPrivateLinksController_2024_09_04_createPrivateLink
    intent: Create a private booking link for an event type
    question: How do I generate a private link so people can book an event without seeing the event type?
  - id: EventTypesPrivateLinksController_2024_09_04_getPrivateLinks
    intent: List private links for an event type
    question: What private booking links exist for an event type?
  - id: EventTypesPrivateLinksController_2024_09_04_updatePrivateLink
    intent: Update a private booking link
    question: Can I change the expiry date of an existing private link?
  - id: EventTypesPrivateLinksController_2024_09_04_deletePrivateLink
    intent: Delete a private booking link
    question: How do I revoke a private booking link I no longer want people using?
  phrasing_ops: 4
  slug: cal-com-event-types-private-links-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Event Types / Webhooks API from Cal.com — 2 operation(s) for event types / webhooks.
  name: Cal.com Event Types / Webhooks API
  phrasing_intents:
  - id: EventTypeWebhooksController_createEventTypeWebhook
    intent: Subscribe a webhook to an event type
    question: How do I send event type booking events to my own endpoint?
  - id: EventTypeWebhooksController_getEventTypeWebhooks
    intent: List an event type's webhooks
    question: Which webhooks are subscribed to an event type?
  - id: EventTypeWebhooksController_deleteAllEventTypeWebhooks
    intent: Remove all webhooks from an event type
    question: How do I clear every webhook from an event type?
  - id: EventTypeWebhooksController_updateEventTypeWebhook
    intent: Update a webhook on an event type
    question: How do I change the URL or triggers of an existing event type webhook?
  - id: EventTypeWebhooksController_getEventTypeWebhook
    intent: Get one webhook on an event type
    question: What triggers and URL does a specific event type webhook use?
  - id: EventTypeWebhooksController_deleteEventTypeWebhook
    intent: Remove one webhook from an event type
    question: How do I stop a single webhook on an event type?
  phrasing_ops: 6
  slug: cal-com-event-types-webhooks-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Me API from Cal.com — 1 operation(s) for me.
  name: Cal.com Me API
  phrasing_intents:
  - id: MeController_getMe
    intent: Get my profile
    question: What are my profile settings in Cal.com?
  - id: MeController_updateMe
    intent: Update my profile
    question: How do I change my time format or time zone?
  - id: MeController_getMyBookingLimits
    intent: Get my booking limits
    question: What are my global booking limits?
  - id: MeController_updateMyBookingLimits
    intent: Update my booking limits
    question: How do I cap bookings per day?
  - id: MeController_clearMyBookingLimits
    intent: Clear my booking limits
    question: How do I remove all my global booking limits?
  phrasing_ops: 5
  slug: cal-com-me-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Schedules API from Cal.com — 3 operation(s) for schedules.
  name: Cal.com Schedules API
  phrasing_intents:
  - id: SchedulesController_2024_06_11_createSchedule
    intent: Create a schedule
    question: How do I create a new calendar schedule?
  - id: SchedulesController_2024_06_11_getSchedules
    intent: List all my schedules
    question: Which availability schedules are set up on my Cal.com account?
  - id: SchedulesController_2024_06_11_getDefaultSchedule
    intent: Get my default schedule
    question: What is my default schedule?
  - id: SchedulesController_2024_06_11_getSchedule
    intent: Get a schedule
    question: How do I read one schedule by its ID?
  - id: SchedulesController_2024_06_11_updateSchedule
    intent: Update a schedule
    question: How do I change the hours on an existing schedule?
  - id: SchedulesController_2024_06_11_deleteSchedule
    intent: Delete a schedule
    question: How do I delete a calendar schedule?
  phrasing_ops: 6
  slug: cal-com-schedules-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Selected Calendars API from Cal.com — 1 operation(s) for selected calendars.
  name: Cal.com Selected Calendars API
  phrasing_intents:
  - id: SelectedCalendarsController_addSelectedCalendar
    intent: Add a calendar to the selected list
    question: How do I add a Google Calendar to my selected calendars?
  - id: SelectedCalendarsController_deleteSelectedCalendar
    intent: Remove a calendar from the selected list
    question: How do I stop showing a calendar in my selected calendars?
  phrasing_ops: 2
  slug: cal-com-selected-calendars-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Slots API from Cal.com — 3 operation(s) for slots.
  name: Cal.com Slots API
  phrasing_intents:
  - id: SlotsController_2024_09_04_getAvailableSlots
    intent: Get available slots for an event type
    question: Which time slots are free for a user's event type?
  - id: SlotsController_2024_09_04_reserveSlot
    intent: Reserve an available time slot
    question: How do I hold an available slot so no one else books it?
  - id: SlotsController_2024_09_04_getReservedSlot
    intent: Get a reserved slot
    question: What are the details of a slot I reserved?
  - id: SlotsController_2024_09_04_updateReservedSlot
    intent: Update a reserved slot
    question: Can I change the start time of a slot I reserved?
  - id: SlotsController_2024_09_04_deleteReservedSlot
    intent: Delete a reserved slot
    question: How do I release a slot I reserved so others can book it?
  phrasing_ops: 5
  slug: cal-com-slots-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Stripe API from Cal.com — 3 operation(s) for stripe.
  name: Cal.com Stripe API
  phrasing_intents:
  - id: StripeController_redirect
    intent: Get the Stripe Connect URL
    question: How do I connect my Stripe account to Cal.com?
  - id: StripeController_save
    intent: Save a Stripe connection code
    question: How do I finish connecting Stripe after the redirect?
  - id: StripeController_check
    intent: Check the Stripe connection
    question: Is my Stripe account still connected?
  phrasing_ops: 3
  slug: cal-com-stripe-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Verified Resources API from Cal.com — 8 operation(s) for verified resources.
  name: Cal.com Verified Resources API
  phrasing_intents:
  - id: UserVerifiedResourcesController_requestEmailVerificationCode
    intent: Request a code to verify an email
    question: How do I get a verification code sent to an email address?
  - id: UserVerifiedResourcesController_requestPhoneVerificationCode
    intent: Request a phone verification code
    question: How do I get a code to verify a phone number on Cal.com?
  - id: UserVerifiedResourcesController_verifyEmail
    intent: Verify an email address with its code
    question: How do I confirm an email address using the code I received?
  - id: UserVerifiedResourcesController_verifyPhoneNumber
    intent: Verify a phone number with a code
    question: How do I confirm a phone number with the code I got?
  - id: UserVerifiedResourcesController_getVerifiedEmails
    intent: List verified email addresses
    question: Which email addresses have I verified?
  - id: UserVerifiedResourcesController_getVerifiedPhoneNumbers
    intent: List verified phone numbers
    question: Which phone numbers have I verified?
  - id: UserVerifiedResourcesController_getVerifiedEmailById
    intent: Get one verified email address
    question: What are the details of a specific verified email?
  - id: UserVerifiedResourcesController_getVerifiedPhoneById
    intent: Get one verified phone number
    question: What are the details of a specific verified phone number?
  phrasing_ops: 8
  slug: cal-com-verified-resources-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Webhooks API from Cal.com — 2 operation(s) for webhooks.
  name: Cal.com Webhooks API
  phrasing_intents:
  - id: WebhooksController_createWebhook
    intent: Create a webhook
    question: How do I get notified when a booking is created?
  - id: WebhooksController_getWebhooks
    intent: List my webhooks
    question: Which webhooks have I set up for booking events?
  - id: WebhooksController_updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook sends to?
  - id: WebhooksController_getWebhook
    intent: Get a webhook
    question: What URL and triggers does one of my webhooks use?
  - id: WebhooksController_deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  phrasing_ops: 5
  slug: cal-com-webhooks-api
- description: REST API providing full programmatic control over Cal.com resources including calendars, event types, bookings, schedules, teams, and organizations. Supports OAuth and API key authentication with rate
  name: Cal.com REST API v2
  slug: rest-api-v2
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The OAuth2 API from Cal.com — 2 operation(s) for oauth2.
  name: Cal.com O Auth2 API
  phrasing_intents:
  - id: OAuth2Controller_getClient
    intent: Get an OAuth2 client
    question: What redirect URIs and scopes does an OAuth2 client have?
  - id: OAuth2Controller_token
    intent: Exchange an auth code or refresh token for tokens
    question: How do I turn an authorization code into access and refresh tokens?
  phrasing_ops: 2
  slug: cal-com-oauth2-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Bookings - Email Verification API from Cal.com — 3 operation(s) for bookings - email verification.
  name: Cal.com Bookings - Email Verification API
  phrasing_intents:
  - id: BookingsVerificationController_sendEmailVerificationCode
    intent: Send a one-time email verification code
    question: How do I send a verification code to a user's email before they book?
  - id: BookingsVerificationController_checkEmailVerificationRequired
    intent: Check whether an email needs verification
    question: Is email verification required for a given address?
  - id: BookingsVerificationController_verifyEmailCode
    intent: Verify an email using its one-time code
    question: How do I confirm a user's email with the code they received?
  phrasing_ops: 3
  slug: cal-com-bookings-email-verification-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Bookings / Routing Trace API from Cal.com — 1 operation(s) for bookings / routing trace.
  name: Cal.com Bookings / Routing Trace API
  phrasing_intents:
  - id: BookingRoutingTraceController_2024_08_13_getBookingRoutingTrace
    intent: Trace how a booking was routed
    question: How did a booking end up with a particular host?
  phrasing_ops: 1
  slug: cal-com-bookings-routing-trace-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Credits API from Cal.com — 2 operation(s) for credits.
  name: Cal.com Credits API
  phrasing_intents:
  - id: CreditsController_getAvailableCredits
    intent: Check my available credits
    question: How many credits do I have left on my account?
  - id: CreditsController_chargeCredits
    intent: Charge credits for a service
    question: How do I deduct credits from my account for a paid service?
  phrasing_ops: 2
  slug: cal-com-credits-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Events API from Cal.com — 21 operation(s) for events.
  name: Cal.com Events API
  phrasing_intents:
  - id: EventsController_listCursor
    intent: List events I host
    question: Which events have I hosted or co-hosted?
  - id: EventsController_create
    intent: Create a draft event
    question: How do I create a new event page?
  - id: EventsController_get
    intent: Get an event
    question: What are the details of one event?
  - id: EventsController_update
    intent: Update an event
    question: Can I change an event's time or price?
  - id: EventsController_delete
    intent: Delete an event
    question: How do I delete an event I no longer need?
  - id: EventsController_publish
    intent: Publish an event
    question: How do I make a draft event live?
  - id: EventsController_cancel
    intent: Cancel an event
    question: How do I cancel an event and refund guests?
  - id: EventRegistrationsController_listBookings
    intent: List an event's guests
    question: Who has registered for my event?
  phrasing_ops: 31
  slug: cal-com-events-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Insights API from Cal.com — 11 operation(s) for insights.
  name: Cal.com Insights API
  phrasing_intents:
  - id: InsightsController_getBookingLimitsUsage
    intent: See how close each user is to their booking limits
    question: How much of each user's booking limit has been used this week?
  - id: InsightsController_getBookingKpiStats
    intent: Get booking KPI stats for a user, team or organization
    question: What are the key booking performance metrics for a team?
  - id: InsightsController_getBookingEventTrends
    intent: See how booking event volume trends over time
    question: How have booking event volumes trended for a team over the last quarter?
  - id: InsightsController_getBookingAverageDuration
    intent: Get average booking duration for a team or organization
    question: How long do the bookings hosted by a team usually last?
  - id: InsightsController_getBookingMemberStats
    intent: Summarize a person's booking activity
    question: How many meetings has a team member booked this month?
  - id: InsightsController_getRoutingFormsByStatus
    intent: Count routing form responses by booking status
    question: How many routing form answers ended up as booked or declined?
  - id: InsightsController_getRoutingFormResponses
    intent: List routing form responses for a team or organization
    question: What did people answer on a routing form for a team?
  - id: InsightsController_getRoutingFormFieldOptions
    intent: List routing form fields and options
    question: Which questions are in my routing form and what answer options do they offer?
  phrasing_ops: 11
  slug: cal-com-insights-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Links API from Cal.com — 1 operation(s) for links.
  name: Cal.com Links API
  phrasing_intents:
  - id: LinksController_getLink
    intent: Get a booking link
    question: How do I fetch the details of a booking link by its UID?
  phrasing_ops: 1
  slug: cal-com-links-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Managed Orgs API from Cal.com — 2 operation(s) for managed orgs.
  name: Cal.com Managed Orgs API
  phrasing_intents:
  - id: OrganizationsOrganizationsController_createOrganization
    intent: Create a managed organization
    question: How do I create a child organization under my parent org?
  - id: OrganizationsOrganizationsController_getOrganizations
    intent: List managed organizations
    question: Which child organizations sit under my parent organization?
  - id: OrganizationsOrganizationsController_getOrganization
    intent: Get a managed organization
    question: What are the details of one managed organization?
  - id: OrganizationsOrganizationsController_updateOrganization
    intent: Update a managed organization
    question: Can I rename a managed organization?
  - id: OrganizationsOrganizationsController_deleteOrganization
    intent: Delete a managed organization
    question: How do I remove a child organization from my parent org?
  phrasing_ops: 5
  slug: cal-com-managed-orgs-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Notifications API from Cal.com — 9 operation(s) for notifications.
  name: Cal.com Notifications API
  phrasing_intents:
  - id: NotificationsSubscriptionsController_register
    intent: Register a mobile push subscription
    question: How do I get push notifications on my phone for my calendar?
  - id: NotificationsSubscriptionsController_remove
    intent: Remove a mobile push subscription
    question: How do I stop push notifications on my phone?
  - id: NotificationsChatSubscriptionsController_createSlackLinkIntent
    intent: Create a Slack push linking intent
    question: How do I link my Slack account to push notifications?
  - id: NotificationsChatSubscriptionsController_createTelegramLinkIntent
    intent: Create a Telegram push linking intent
    question: How do I link my Telegram account to push notifications?
  - id: NotificationsChatSubscriptionsController_createImessageLinkIntent
    intent: Create an iMessage push linking intent
    question: How do I link my iMessage account to push notifications?
  - id: NotificationsChatSubscriptionsController_removeSlack
    intent: Remove a Slack push subscription
    question: How do I unlink my Slack workspace from push notifications?
  - id: NotificationsChatSubscriptionsController_removeTelegram
    intent: Remove a Telegram push subscription
    question: How do I unlink my Telegram chat from push notifications?
  - id: NotificationsChatSubscriptionsController_removeImessage
    intent: Remove an iMessage push subscription
    question: How do I unlink my iMessage account from push notifications?
  phrasing_ops: 10
  slug: cal-com-notifications-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Organization Event Types API from Cal.com — 8 operation(s) for organization event types.
  name: Cal.com Organization Event Types API
  phrasing_intents:
  - id: OrganizationsEventTypesController_2026_06_12_createTeamEventType
    intent: Create an organization team event type
    question: How do I add a new event type to a team?
  - id: OrganizationsEventTypesController_2026_06_12_getTeamEventTypes
    intent: List an organization team's event types
    question: Which event types does my organization team offer?
  - id: OrganizationsEventTypesController_2026_06_12_getTeamEventType
    intent: Get an organization team event type
    question: What hosts and length does a team event type use?
  - id: OrganizationsEventTypesController_2026_06_12_updateTeamEventType
    intent: Update an organization team event type
    question: How do I change the length or hosts of a team event type?
  - id: OrganizationsEventTypesController_2026_06_12_deleteTeamEventType
    intent: Delete an organization team event type
    question: How do I remove an event type from a team?
  - id: OrganizationsEventTypesController_2026_06_12_getTeamEventTypeCalendarInvites
    intent: Get an event type's calendar invite templates
    question: What host and guest calendar invite templates does an event type use?
  - id: OrganizationsEventTypesController_2026_06_12_updateTeamEventTypeCalendarInvites
    intent: Update an event type's calendar invite templates
    question: How do I customize the host or guest calendar invite text?
  - id: OrganizationsEventTypesController_2026_06_12_createPhoneCall
    intent: Create a phone call for a team event type
    question: How do I set up a phone call for a team event type?
  phrasing_ops: 15
  slug: cal-com-organization-event-types-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Organization Team Verified Resources API from Cal.com — 8 operation(s) for organization team verified resources.
  name: Cal.com Organization Team Verified Resources API
  phrasing_intents:
  - id: OrgTeamsVerifiedResourcesController_requestEmailVerificationCode
    intent: Request a verification code for a team email
    question: How do I get a code to verify a team email address?
  - id: OrgTeamsVerifiedResourcesController_requestPhoneVerificationCode
    intent: Request a verification code for a team phone number
    question: How do I verify a phone number used by a team?
  - id: OrgTeamsVerifiedResourcesController_verifyEmail
    intent: Verify a team email address
    question: How do I confirm a team email address with its verification code?
  - id: OrgTeamsVerifiedResourcesController_verifyPhoneNumber
    intent: Verify a team phone number
    question: How do I confirm a team phone number with its verification code?
  - id: OrgTeamsVerifiedResourcesController_getVerifiedEmails
    intent: List verified team emails
    question: Which email addresses are verified for a team?
  - id: OrgTeamsVerifiedResourcesController_getVerifiedPhoneNumbers
    intent: List verified team phone numbers
    question: Which phone numbers are verified for a team?
  - id: OrgTeamsVerifiedResourcesController_getVerifiedEmailById
    intent: Get one verified team email
    question: How do I look up a single verified team email by id?
  - id: OrgTeamsVerifiedResourcesController_getVerifiedPhoneById
    intent: Get one verified team phone number
    question: How do I look up a single verified team phone number by id?
  phrasing_ops: 8
  slug: cal-com-organization-team-verified-resources-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Attributes API from Cal.com — 2 operation(s) for orgs / attributes.
  name: Cal.com Orgs / Attributes API
  phrasing_intents:
  - id: OrganizationsAttributesController_getOrganizationAttributes
    intent: List an organization's custom attributes
    question: What custom attributes are defined on my organization?
  - id: OrganizationsAttributesController_createOrganizationAttribute
    intent: Create a custom attribute on an organization
    question: How do I add a custom field to my organization?
  - id: OrganizationsAttributesController_getOrganizationAttribute
    intent: Get an attribute on an organization
    question: How can I read an attribute stored on my organization?
  - id: OrganizationsAttributesController_updateOrganizationAttribute
    intent: Update an organization attribute
    question: Can I rename or disable an existing org attribute?
  - id: OrganizationsAttributesController_deleteOrganizationAttribute
    intent: Delete an attribute from an organization
    question: Can I remove a custom attribute from my organization?
  phrasing_ops: 5
  slug: cal-com-orgs-attributes-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Attributes / Options API from Cal.com — 7 operation(s) for orgs / attributes / options.
  name: Cal.com Orgs / Attributes / Options API
  phrasing_intents:
  - id: OrganizationsAttributesOptionsController_createOrganizationAttributeOption
    intent: Add an option to a custom attribute
    question: How do I add a new value to a custom attribute?
  - id: OrganizationsAttributesOptionsController_getOrganizationAttributeOptions
    intent: List the options of an attribute
    question: What values can I pick for a custom attribute in my organization?
  - id: OrganizationsAttributesOptionsController_deleteOrganizationAttributeOption
    intent: Delete an attribute option
    question: How do I delete an option from a custom organization attribute?
  - id: OrganizationsAttributesOptionsController_updateOrganizationAttributeOption
    intent: Rename or relabel an attribute option
    question: Can I rename an existing option on a custom attribute?
  - id: OrganizationsAttributesOptionsController_getOrganizationAttributeAssignedOptions
    intent: List attribute options assigned to users
    question: Which users have a given attribute option assigned?
  - id: OrganizationsAttributesOptionsController_getOrganizationAttributeAssignedOptionsBySlug
    intent: List an attribute's assigned options
    question: Which users have a particular custom attribute option assigned?
  - id: OrganizationsAttributesOptionsController_assignOrganizationAttributeOptionToUser
    intent: Assign an attribute option to a user
    question: How do I give a user a custom attribute value?
  - id: OrganizationsAttributesOptionsController_getOrganizationAttributeOptionsForUser
    intent: Get a user's assigned attribute options
    question: What custom attribute values has a user been assigned?
  phrasing_ops: 11
  slug: cal-com-orgs-attributes-options-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Attributes / Sync History API from Cal.com — 2 operation(s) for orgs / attributes / sync history.
  name: Cal.com Orgs / Attributes / Sync History API
  phrasing_intents:
  - id: OrganizationAttributeSyncHistoryController_getAttributeSyncHistory
    intent: List attribute sync runs for an org
    question: How do I see every time an integration synced user attributes in my organization?
  - id: OrganizationAttributeSyncHistoryController_getUserSyncHistory
    intent: List a user's attribute sync history
    question: What did the attribute sync do for one specific user?
  phrasing_ops: 2
  slug: cal-com-orgs-attributes-sync-history-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Bookings API from Cal.com — 3 operation(s) for orgs / bookings.
  name: Cal.com Orgs / Bookings API
  phrasing_intents:
  - id: OrganizationsBookingsController_getAllOrgTeamBookingsCursor
    intent: List organization team bookings
    question: How do I list all team bookings in my organization?
  - id: OrganizationsBookingsController_reportOrgBooking
    intent: Report an organization booking
    question: How do I report a bad booking in my organization?
  - id: OrganizationsBookingsController_blockOrgBooking
    intent: Block a booking attendee in an org
    question: How do I block a bad attendee from booking in my organization?
  phrasing_ops: 3
  slug: cal-com-orgs-bookings-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Calendar Invites API from Cal.com — 1 operation(s) for orgs / calendar invites.
  name: Cal.com Orgs / Calendar Invites API
  phrasing_intents:
  - id: OrganizationsCalendarInvitesController_getOrganizationCalendarInvites
    intent: Get an organization's calendar invite defaults
    question: What calendar invite text does my organization use for hosts and guests?
  - id: OrganizationsCalendarInvitesController_updateOrganizationCalendarInvites
    intent: Update an organization's calendar invite defaults
    question: How do I change the calendar invite text my organization sends?
  phrasing_ops: 2
  slug: cal-com-orgs-calendar-invites-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Delegation Credentials API from Cal.com — 3 operation(s) for orgs / delegation credentials.
  name: Cal.com Orgs / Delegation Credentials API
  phrasing_intents:
  - id: OrganizationsDelegationCredentialController_getDelegationCredentials
    intent: List delegation credentials for an org
    question: Which service accounts are configured for delegation in my organization?
  - id: OrganizationsDelegationCredentialController_createDelegationCredential
    intent: Save delegation credentials for an org
    question: How do I add a service account for delegation in my organization?
  - id: OrganizationsDelegationCredentialController_getDelegationCredential
    intent: Get one delegation credential
    question: What service account key is stored for a delegation credential?
  - id: OrganizationsDelegationCredentialController_updateDelegationCredential
    intent: Update delegation credentials
    question: How do I rotate the secret of a delegation credential?
  - id: OrganizationsDelegationCredentialController_deleteDelegationCredential
    intent: Delete delegation credentials
    question: How do I remove a service account configured for delegation?
  - id: OrganizationsDelegationCredentialController_resetDelegationCredentialRotation
    intent: Reset a blocked delegation credential
    question: How do I unblock a delegation credential whose secret rotation failed?
  phrasing_ops: 6
  slug: cal-com-orgs-delegation-credentials-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Memberships API from Cal.com — 2 operation(s) for orgs / memberships.
  name: Cal.com Orgs / Memberships API
  phrasing_intents:
  - id: OrganizationsMembershipsController_getAllMemberships
    intent: List memberships in an organization
    question: Which members belong to my organization?
  - id: OrganizationsMembershipsController_createMembership
    intent: Add a user to an organization
    question: How do I add an existing Cal.com user to my organization?
  - id: OrganizationsMembershipsController_getOrgMembership
    intent: Get one organization membership
    question: What role does a specific member hold in my organization?
  - id: OrganizationsMembershipsController_deleteMembership
    intent: Remove a member from an organization
    question: How do I remove someone from my organization?
  - id: OrganizationsMembershipsController_updateMembership
    intent: Change a member's role or impersonation
    question: How do I promote a member to admin?
  phrasing_ops: 5
  slug: cal-com-orgs-memberships-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Roles API from Cal.com — 2 operation(s) for orgs / roles.
  name: Cal.com Orgs / Roles API
  phrasing_intents:
  - id: OrganizationsRolesController_createRole
    intent: Create an organization role
    question: How do I create a new role for my organization?
  - id: OrganizationsRolesController_getAllRoles
    intent: List organization roles
    question: Which roles exist in my organization?
  - id: OrganizationsRolesController_getRole
    intent: Get an organization role
    question: What permissions does a specific org role have?
  - id: OrganizationsRolesController_updateRole
    intent: Update an organization role
    question: Can I rename an existing org role?
  - id: OrganizationsRolesController_deleteRole
    intent: Delete an organization role
    question: How do I remove a role from my organization?
  phrasing_ops: 5
  slug: cal-com-orgs-roles-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Roles / Permissions API from Cal.com — 2 operation(s) for orgs / roles / permissions.
  name: Cal.com Orgs / Roles / Permissions API
  phrasing_intents:
  - id: OrganizationsRolesPermissionsController_addPermissions
    intent: Add permissions to an org role
    question: How do I grant a role additional permissions?
  - id: OrganizationsRolesPermissionsController_listPermissions
    intent: List the permissions of an org role
    question: Which permissions does a particular organization role have?
  - id: OrganizationsRolesPermissionsController_setPermissions
    intent: Replace all permissions of an org role
    question: How do I overwrite every permission on an organization role?
  - id: OrganizationsRolesPermissionsController_removePermissions
    intent: Remove several permissions from an org role
    question: How do I strip multiple permissions from a role at once?
  - id: OrganizationsRolesPermissionsController_removePermission
    intent: Remove one permission from an org role
    question: How do I take a single permission away from a role?
  phrasing_ops: 5
  slug: cal-com-orgs-roles-permissions-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Routing forms API from Cal.com — 3 operation(s) for orgs / routing forms.
  name: Cal.com Orgs / Routing forms API
  phrasing_intents:
  - id: OrganizationsRoutingFormsController_getOrganizationRoutingForms
    intent: List an organization's routing forms
    question: Which routing forms are set up in my organization?
  - id: OrganizationsRoutingFormsResponsesController_getRoutingFormResponses
    intent: List responses to a routing form
    question: What responses have been submitted to a routing form?
  - id: OrganizationsRoutingFormsResponsesController_createRoutingFormResponse
    intent: Find available slots for a routing form
    question: What time slots are available for a routing form?
  - id: OrganizationsRoutingFormsResponsesController_updateRoutingFormResponse
    intent: Update a routing form response
    question: Can I change an existing routing form response?
  phrasing_ops: 4
  slug: cal-com-orgs-routing-forms-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Schedules API from Cal.com — 1 operation(s) for orgs / schedules.
  name: Cal.com Orgs / Schedules API
  phrasing_intents:
  - id: OrganizationsSchedulesController_getOrganizationSchedules
    intent: List an organization's schedules
    question: What availability schedules does an organization have?
  phrasing_ops: 1
  slug: cal-com-orgs-schedules-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Secondary Domains API from Cal.com — 3 operation(s) for orgs / secondary domains.
  name: Cal.com Orgs / Secondary Domains API
  phrasing_intents:
  - id: OrganizationsSecondaryDomainsController_getSecondaryDomains
    intent: List an organization's secondary domains
    question: Which email domains are secondary domains for my organization?
  - id: OrganizationsSecondaryDomainsController_createSecondaryDomain
    intent: Add a secondary domain to an organization
    question: How do I let people with a new email domain join my organization?
  - id: OrganizationsSecondaryDomainsController_getSecondaryDomain
    intent: Get one secondary domain of an organization
    question: What is the status of a specific secondary domain?
  - id: OrganizationsSecondaryDomainsController_deleteSecondaryDomain
    intent: Remove a secondary domain from an organization
    question: How do I stop new members with a given email domain from joining?
  - id: OrganizationsSecondaryDomainsController_verifySecondaryDomain
    intent: Verify a secondary domain
    question: How do I confirm a secondary domain's DNS record?
  phrasing_ops: 5
  slug: cal-com-orgs-secondary-domains-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams API from Cal.com — 3 operation(s) for orgs / teams.
  name: Cal.com Orgs / Teams API
  phrasing_intents:
  - id: OrganizationsTeamsController_getAllTeams
    intent: List all teams in an organization
    question: Which teams exist in my organization?
  - id: OrganizationsTeamsController_createTeam
    intent: Create a team
    question: How do I create a new team for my organization?
  - id: OrganizationsTeamsController_getMyTeams
    intent: List teams I belong to
    question: Which teams am I a member of?
  - id: OrganizationsTeamsController_getTeam
    intent: Get a team's details
    question: What are the settings of one team?
  - id: OrganizationsTeamsController_deleteTeam
    intent: Delete a team
    question: How do I delete a team from my organization?
  - id: OrganizationsTeamsController_updateTeam
    intent: Update a team
    question: How do I rename a team or change its logo?
  phrasing_ops: 6
  slug: cal-com-orgs-teams-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Bookings API from Cal.com — 2 operation(s) for orgs / teams / bookings.
  name: Cal.com Orgs / Teams / Bookings API
  phrasing_intents:
  - id: OrganizationsTeamsBookingsController_getAllOrgTeamBookings
    intent: List a team's bookings
    question: How do I see all the meetings booked by a team?
  - id: OrganizationsTeamsBookingsController_getBookingReferences
    intent: Get references for a booking
    question: How do I find the reference IDs attached to a booking?
  phrasing_ops: 2
  slug: cal-com-orgs-teams-bookings-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Conferencing API from Cal.com — 11 operation(s) for orgs / teams / conferencing.
  name: Cal.com Orgs / Teams / Conferencing API
  phrasing_intents:
  - id: OrganizationsConferencingController_connectTeamApp
    intent: Connect a conferencing app to a team
    question: How do I connect Google Meet to a team that already has a Google Calendar connection?
  - id: OrganizationsConferencingController_getTeamOAuthUrl
    intent: Get the OAuth link to authorize Zoom or Teams for a team
    question: Where do I send a team admin to authorize Zoom for their team?
  - id: OrganizationsConferencingController_listTeamConferencingApps
    intent: List conferencing apps on a team
    question: Which conferencing apps are installed on a team?
  - id: OrganizationsConferencingController_setTeamDefaultApp
    intent: Set a team's default conferencing app
    question: How do I make Zoom the default video app for a team?
  - id: OrganizationsConferencingController_getTeamDefaultApp
    intent: Get a team's default conferencing app
    question: Which video app is a team using by default?
  - id: OrganizationsConferencingController_disconnectTeamApp
    intent: Disconnect a conferencing app from a team
    question: How do I disconnect Zoom from a team?
  - id: OrganizationsConferencingController_saveTeamOauthCredentials
    intent: Save OAuth credentials for a team's conferencing app
    question: How do I finish the OAuth handshake for a team's Zoom or Teams app?
  - id: OrganizationsConferencingController_getOrgOAuthUrl
    intent: Get the OAuth link to authorize Zoom or Teams for an org
    question: Where do I send an organization admin to authorize Zoom for the whole org?
  phrasing_ops: 11
  slug: cal-com-orgs-teams-conferencing-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Event Types / Private Links API from Cal.com — 2 operation(s) for orgs / teams / event types / private links.
  name: Cal.com Orgs / Teams / Event Types / Private Links API
  phrasing_intents:
  - id: OrganizationsEventTypesPrivateLinksController_2024_09_04_createPrivateLink
    intent: Create a private booking link for an event type
    question: How do I create a private link so people can book an event without seeing the event type?
  - id: OrganizationsEventTypesPrivateLinksController_2024_09_04_getPrivateLinks
    intent: List private booking links for an event type
    question: What private booking links exist for a team event type?
  - id: OrganizationsEventTypesPrivateLinksController_2024_09_04_updatePrivateLink
    intent: Update a private booking link
    question: Can I change the expiry of an existing private link?
  - id: OrganizationsEventTypesPrivateLinksController_2024_09_04_deletePrivateLink
    intent: Delete a private booking link
    question: How do I remove a private booking link?
  phrasing_ops: 4
  slug: cal-com-orgs-teams-event-types-private-links-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Invite API from Cal.com — 1 operation(s) for orgs / teams / invite.
  name: Cal.com Orgs / Teams / Invite API
  phrasing_intents:
  - id: OrganizationsTeamsInviteController_createInvite
    intent: Create a team invite link
    question: How do I generate a shareable invite link for a team?
  phrasing_ops: 1
  slug: cal-com-orgs-teams-invite-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Memberships API from Cal.com — 2 operation(s) for orgs / teams / memberships.
  name: Cal.com Orgs / Teams / Memberships API
  phrasing_intents:
  - id: OrganizationsTeamsMembershipsController_getAllOrgTeamMemberships
    intent: List a team's memberships
    question: Who are the members of a team in my organization?
  - id: OrganizationsTeamsMembershipsController_createOrgTeamMembership
    intent: Invite a user to a team
    question: How do I add a teammate to a team?
  - id: OrganizationsTeamsMembershipsController_getOrgTeamMembership
    intent: Get a team membership
    question: What role does a specific member hold on a team?
  - id: OrganizationsTeamsMembershipsController_deleteOrgTeamMembership
    intent: Remove a member from a team
    question: How do I remove someone from a team?
  - id: OrganizationsTeamsMembershipsController_updateOrgTeamMembership
    intent: Change a team member's role
    question: How do I promote a teammate to admin?
  phrasing_ops: 5
  slug: cal-com-orgs-teams-memberships-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Roles API from Cal.com — 2 operation(s) for orgs / teams / roles.
  name: Cal.com Orgs / Teams / Roles API
  phrasing_intents:
  - id: OrganizationsTeamsRolesController_createRole
    intent: Create a team role
    question: How do I create a role with specific permissions on a team?
  - id: OrganizationsTeamsRolesController_getAllRoles
    intent: List team roles
    question: Which roles are defined on a team?
  - id: OrganizationsTeamsRolesController_getRole
    intent: Get a team role
    question: What permissions does a particular team role have?
  - id: OrganizationsTeamsRolesController_updateRole
    intent: Update a team role
    question: How do I change the permissions of an existing team role?
  - id: OrganizationsTeamsRolesController_deleteRole
    intent: Delete a team role
    question: How do I remove a role from a team?
  phrasing_ops: 5
  slug: cal-com-orgs-teams-roles-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Roles / Permissions API from Cal.com — 2 operation(s) for orgs / teams / roles / permissions.
  name: Cal.com Orgs / Teams / Roles / Permissions API
  phrasing_intents:
  - id: OrganizationsTeamsRolesPermissionsController_addPermissions
    intent: Add permissions to a team role
    question: How do I grant a team role additional permissions?
  - id: OrganizationsTeamsRolesPermissionsController_listPermissions
    intent: List a team role's permissions
    question: Which permissions does a team role have in my organization?
  - id: OrganizationsTeamsRolesPermissionsController_setPermissions
    intent: Replace a team role's permissions
    question: How do I overwrite all the permissions on a team role?
  - id: OrganizationsTeamsRolesPermissionsController_removePermissions
    intent: Remove several permissions from a team role
    question: How do I revoke multiple permissions from a team role at once?
  - id: OrganizationsTeamsRolesPermissionsController_removePermission
    intent: Remove one permission from a team role
    question: How do I take away a single permission from a team role?
  phrasing_ops: 5
  slug: cal-com-orgs-teams-roles-permissions-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Routing forms API from Cal.com — 5 operation(s) for orgs / teams / routing forms.
  name: Cal.com Orgs / Teams / Routing forms API
  phrasing_intents:
  - id: OrganizationsTeamsRoutingFormsController_getTeamRoutingForms
    intent: List a team's routing forms
    question: Which routing forms does my team have set up for booking requests?
  - id: OrganizationsTeamsRoutingFormsController_createTeamRoutingForm
    intent: Create a team routing form
    question: How do I start a routing form for a team?
  - id: OrganizationsTeamsRoutingFormsController_getTeamRoutingForm
    intent: Get a team routing form
    question: What questions and fallback route does a team routing form have?
  - id: OrganizationsTeamsRoutingFormsController_getTeamRoutingFormHistory
    intent: Get a team routing form's change history
    question: Who changed a team routing form and when?
  - id: OrganizationsTeamsRoutingFormsController_editTeamRoutingFormRoutes
    intent: Edit a team routing form's routes
    question: How do I change the routing rules of a team routing form?
  - id: OrganizationsTeamsRoutingFormsController_editTeamRoutingFormFields
    intent: Edit a team routing form's questions
    question: How do I add or remove questions on a team routing form?
  phrasing_ops: 6
  slug: cal-com-orgs-teams-routing-forms-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Routing forms / Responses API from Cal.com — 2 operation(s) for orgs / teams / routing forms / responses.
  name: Cal.com Orgs / Teams / Routing forms / Responses API
  phrasing_intents:
  - id: OrganizationsTeamsRoutingFormsResponsesController_getRoutingFormResponses
    intent: List routing form responses
    question: What responses have been submitted to a team's routing form?
  - id: OrganizationsTeamsRoutingFormsResponsesController_createRoutingFormResponse
    intent: Get available slots for a routing form
    question: Which time slots are available for a routing form?
  - id: OrganizationsTeamsRoutingFormsResponsesController_updateRoutingFormResponse
    intent: Update a routing form response
    question: Can I edit a routing form response?
  phrasing_ops: 3
  slug: cal-com-orgs-teams-routing-forms-responses-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Schedules API from Cal.com — 1 operation(s) for orgs / teams / schedules.
  name: Cal.com Orgs / Teams / Schedules API
  phrasing_intents:
  - id: OrganizationsTeamsSchedulesController_getTeamSchedules
    intent: Get a team's member schedules
    question: How do I see the availability of every member on a team?
  phrasing_ops: 1
  slug: cal-com-orgs-teams-schedules-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Stripe API from Cal.com — 3 operation(s) for orgs / teams / stripe.
  name: Cal.com Orgs / Teams / Stripe API
  phrasing_intents:
  - id: OrganizationsStripeController_getTeamStripeConnectUrl
    intent: Get a team's Stripe Connect URL
    question: How do I connect a team's Stripe account through Connect?
  - id: OrganizationsStripeController_checkTeamStripeConnection
    intent: Check a team's Stripe connection
    question: Is a team's Stripe account connected?
  - id: OrganizationsStripeController_save
    intent: Save Stripe credentials from a Connect code
    question: How do I save the Stripe account details a team got from Connect?
  phrasing_ops: 3
  slug: cal-com-orgs-teams-stripe-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Users / Schedules API from Cal.com — 1 operation(s) for orgs / teams / users / schedules.
  name: Cal.com Orgs / Teams / Users / Schedules API
  phrasing_intents:
  - id: OrganizationsTeamsSchedulesController_getUserSchedules
    intent: Get a team member's schedules
    question: How do I see the availability schedules of a team member?
  phrasing_ops: 1
  slug: cal-com-orgs-teams-users-schedules-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Workflows API from Cal.com — 5 operation(s) for orgs / teams / workflows.
  name: Cal.com Orgs / Teams / Workflows API
  phrasing_intents:
  - id: OrganizationTeamWorkflowsController_getRoutingFormWorkflows
    intent: List a team's routing-form workflows
    question: What routing-form workflows exist for a team?
  - id: OrganizationTeamWorkflowsController_createFormWorkflow
    intent: Create a routing-form workflow
    question: How do I route form submissions to the right person with a workflow?
  - id: OrganizationTeamWorkflowsController_getRoutingFormWorkflowById
    intent: Get a routing-form workflow
    question: What trigger and steps does a routing-form workflow use?
  - id: OrganizationTeamWorkflowsController_updateRoutingFormWorkflow
    intent: Update a routing-form workflow
    question: Can I change the trigger or steps of a routing-form workflow?
  - id: OrganizationTeamWorkflowsController_deleteRoutingFormWorkflow
    intent: Delete a routing-form workflow
    question: How do I remove a routing-form workflow?
  - id: OrganizationTeamWorkflowsController_getWorkflows
    intent: List a team's workflows
    question: What workflows exist for a team?
  - id: OrganizationTeamWorkflowsController_createEventTypeWorkflow
    intent: Create an event-type workflow
    question: How do I send an email to the host after an event?
  - id: OrganizationTeamWorkflowsController_getWorkflowById
    intent: Get a team workflow
    question: What trigger and steps does a workflow use?
  phrasing_ops: 11
  slug: cal-com-orgs-teams-workflows-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Users API from Cal.com — 2 operation(s) for orgs / users.
  name: Cal.com Orgs / Users API
  phrasing_intents:
  - id: OrganizationsUsersController_getOrganizationsUsers
    intent: List users in an organization
    question: Who are the members of my organization?
  - id: OrganizationsUsersController_createOrganizationUser
    intent: Invite a new user to an organization
    question: How do I invite someone to my organization?
  - id: OrganizationsUsersController_updateOrganizationUser
    intent: Update an organization user
    question: Can I change a member's time zone or theme?
  - id: OrganizationsUsersController_deleteOrganizationUser
    intent: Remove a user from an organization
    question: How do I remove a member from my organization?
  phrasing_ops: 4
  slug: cal-com-orgs-users-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Users / Bookings API from Cal.com — 1 operation(s) for orgs / users / bookings.
  name: Cal.com Orgs / Users / Bookings API
  phrasing_intents:
  - id: OrganizationsUsersBookingsController_getOrganizationUserBookings
    intent: List a user's bookings in an organization
    question: What meetings has a user in my organization booked?
  phrasing_ops: 1
  slug: cal-com-orgs-users-bookings-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Users / Conferencing API from Cal.com — 2 operation(s) for orgs / users / conferencing.
  name: Cal.com Orgs / Users / Conferencing API
  phrasing_intents:
  - id: OrganizationsUsersConferencingController_listConferencingApps
    intent: List a user's conferencing apps
    question: Which video conferencing apps are connected to a team member?
  - id: OrganizationsUsersConferencingController_setDefaultConferencingApp
    intent: Set a user's default conferencing app
    question: How do I make one video app the default for a team member?
  phrasing_ops: 2
  slug: cal-com-orgs-users-conferencing-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Users / OOO API from Cal.com — 3 operation(s) for orgs / users / ooo.
  name: Cal.com Orgs / Users / OOO API
  phrasing_intents:
  - id: OrganizationsUsersOOOController_getOrganizationUserOOO
    intent: Get one user's out-of-office entries
    question: What out-of-office entries does a specific user have?
  - id: OrganizationsUsersOOOController_createOrganizationUserOOO
    intent: Set an out-of-office entry for a user
    question: How do I mark a team member as out of office?
  - id: OrganizationsUsersOOOController_updateOrganizationUserOOO
    intent: Update an out-of-office entry
    question: How do I change the dates of an existing out-of-office entry?
  - id: OrganizationsUsersOOOController_deleteOrganizationUserOOO
    intent: Delete an out-of-office entry
    question: How do I remove a single out-of-office entry?
  - id: OrganizationsUsersOOOController_getOrganizationUsersOOO
    intent: List out-of-office entries for all users
    question: Who is out of office across my organization right now?
  phrasing_ops: 5
  slug: cal-com-orgs-users-ooo-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Users / Schedules API from Cal.com — 2 operation(s) for orgs / users / schedules.
  name: Cal.com Orgs / Users / Schedules API
  phrasing_intents:
  - id: OrganizationsSchedulesController_createUserSchedule
    intent: Create a schedule for a user
    question: How do I set a team member's working hours?
  - id: OrganizationsSchedulesController_getUserSchedules
    intent: List a user's schedules
    question: What availability schedules does a team member have?
  - id: OrganizationsSchedulesController_getUserSchedule
    intent: Get one schedule
    question: What are the details of a single schedule?
  - id: OrganizationsSchedulesController_updateUserSchedule
    intent: Update a schedule
    question: How do I change a user's working hours?
  - id: OrganizationsSchedulesController_deleteUserSchedule
    intent: Delete a schedule
    question: How do I remove a schedule from a team member?
  phrasing_ops: 5
  slug: cal-com-orgs-users-schedules-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Webhooks API from Cal.com — 2 operation(s) for orgs / webhooks.
  name: Cal.com Orgs / Webhooks API
  phrasing_intents:
  - id: OrganizationsWebhooksController_getAllOrganizationWebhooks
    intent: List an organization's webhooks
    question: Which webhooks are configured for my organization?
  - id: OrganizationsWebhooksController_createOrganizationWebhook
    intent: Create an organization webhook
    question: How do I get notified at my own URL when events happen in my organization?
  - id: OrganizationsWebhooksController_getOrganizationWebhook
    intent: Get an organization webhook
    question: What triggers and URL does one of my organization's webhooks use?
  - id: OrganizationsWebhooksController_deleteWebhook
    intent: Delete an organization webhook
    question: How do I stop a webhook from firing for my organization?
  - id: OrganizationsWebhooksController_updateOrgWebhook
    intent: Update an organization webhook
    question: Can I change the URL or triggers of an existing organization webhook?
  phrasing_ops: 5
  slug: cal-com-orgs-webhooks-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Out of Office API from Cal.com — 2 operation(s) for out of office.
  name: Cal.com Out of Office API
  phrasing_intents:
  - id: UserOOOController_getMyOOO
    intent: List my out-of-office entries
    question: When am I out of office this week?
  - id: UserOOOController_createMyOOO
    intent: Set an out-of-office period
    question: How do I mark myself out of office for a vacation?
  - id: UserOOOController_updateMyOOO
    intent: Change an out-of-office entry
    question: Can I extend the end date of an existing out-of-office period?
  - id: UserOOOController_deleteMyOOO
    intent: Delete an out-of-office entry
    question: How do I remove an out-of-office entry?
  phrasing_ops: 4
  slug: cal-com-out-of-office-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Routing forms API from Cal.com — 1 operation(s) for routing forms.
  name: Cal.com Routing forms API
  phrasing_intents:
  - id: RoutingFormsController_calculateSlotsBasedOnRoutingFormResponse
    intent: Calculate slots for a routing form
    question: How do I find available slots for a routing form without saving the answers?
  phrasing_ops: 1
  slug: cal-com-routing-forms-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Team Event Types API from Cal.com — 6 operation(s) for team event types.
  name: Cal.com Team Event Types API
  phrasing_intents:
  - id: TeamsEventTypesController_2026_06_12_createTeamEventType
    intent: Create a team event type
    question: How do I create a team event type with a custom length and hosts?
  - id: TeamsEventTypesController_2026_06_12_getTeamEventTypes
    intent: List team event types
    question: Which event types are available on my team?
  - id: TeamsEventTypesController_2026_06_12_getTeamEventType
    intent: Get a team event type
    question: What hosts and length are set on a team event type?
  - id: TeamsEventTypesController_2026_06_12_updateTeamEventType
    intent: Update a team event type
    question: How do I change the hosts on a team event type?
  - id: TeamsEventTypesController_2026_06_12_deleteTeamEventType
    intent: Delete a team event type
    question: How do I remove an event type from my team?
  - id: TeamsEventTypesController_2026_06_12_getTeamEventTypeCalendarInvites
    intent: Get a team event type's calendar invites
    question: What host and guest calendar invite templates does a team event type use?
  - id: TeamsEventTypesController_2026_06_12_updateTeamEventTypeCalendarInvites
    intent: Update a team event type's calendar invites
    question: How do I customize the host calendar invite on a team event type?
  - id: TeamsEventTypesController_2026_06_12_createPhoneCall
    intent: Create a phone call for a team event type
    question: How do I set up a phone call for a team event type?
  phrasing_ops: 13
  slug: cal-com-team-event-types-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Teams API from Cal.com — 2 operation(s) for teams.
  name: Cal.com Teams API
  phrasing_intents:
  - id: TeamsController_getTeam
    intent: Get a team
    question: How do I look up a team's profile by its ID?
  - id: TeamsController_updateTeam
    intent: Update a team's branding and settings
    question: How do I change a team's logo or theme?
  - id: TeamsController_deleteTeam
    intent: Delete a team
    question: How do I delete a team?
  - id: TeamsController_getTeams
    intent: List my teams
    question: Which teams do I have access to?
  phrasing_ops: 4
  slug: cal-com-teams-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Teams / Booking limit pools API from Cal.com — 4 operation(s) for teams / booking limit pools.
  name: Cal.com Teams / Booking limit pools API
  phrasing_intents:
  - id: TeamsBookingLimitPoolsController_list
    intent: List a team's booking limit pools
    question: Which booking limit pools exist for my team?
  - id: TeamsBookingLimitPoolsController_create
    intent: Create a booking limit pool
    question: How do I cap how many bookings each rotating host takes across several event types?
  - id: TeamsBookingLimitPoolsController_update
    intent: Update a booking limit pool
    question: Can I change the name or mode of an existing booking pool?
  - id: TeamsBookingLimitPoolsController_delete
    intent: Delete a booking limit pool
    question: What happens to hosts' limits when I delete a booking pool?
  - id: TeamsBookingLimitPoolsController_listHosts
    intent: List hosts and limits in a booking pool
    question: Which rotating hosts are in a booking limit pool and what limits do they have?
  - id: TeamsBookingLimitPoolsController_updateHost
    intent: Adjust a host's intervals in a booking limit pool
    question: Can I set one host's own limit for only certain intervals in a pool and leave the others alone?
  - id: TeamsBookingLimitPoolsController_setHost
    intent: Replace a host's limit in a pool
    question: How do I give a rotating host a completely new limit for a pool?
  - id: TeamsBookingLimitPoolsController_clearHost
    intent: Clear a host's limit in a pool
    question: How do I make a rotating host go back to the pool's limits?
  phrasing_ops: 8
  slug: cal-com-teams-booking-limit-pools-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Teams / Bookings API from Cal.com — 1 operation(s) for teams / bookings.
  name: Cal.com Teams / Bookings API
  phrasing_intents:
  - id: TeamsBookingsController_getAllTeamBookings
    intent: List team bookings
    question: What meetings have been booked on my team?
  phrasing_ops: 1
  slug: cal-com-teams-bookings-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Teams / Event Types / Webhooks API from Cal.com — 2 operation(s) for teams / event types / webhooks.
  name: Cal.com Teams / Event Types / Webhooks API
  phrasing_intents:
  - id: TeamsEventTypesWebhooksController_createTeamEventTypeWebhook
    intent: Subscribe a webhook to a team event type
    question: How do I get notified when a booking is made on a team event type?
  - id: TeamsEventTypesWebhooksController_getTeamEventTypeWebhooks
    intent: List webhooks for a team event type
    question: Which webhooks are subscribed to a team event type?
  - id: TeamsEventTypesWebhooksController_deleteAllTeamEventTypeWebhooks
    intent: Delete all webhooks for a team event type
    question: How do I remove every webhook from a team event type?
  - id: TeamsEventTypesWebhooksController_updateTeamEventTypeWebhook
    intent: Update a webhook for a team event type
    question: How do I change the URL a team event type webhook sends to?
  - id: TeamsEventTypesWebhooksController_getTeamEventTypeWebhook
    intent: Get one webhook for a team event type
    question: What triggers and URL does a specific team event type webhook use?
  - id: TeamsEventTypesWebhooksController_deleteTeamEventTypeWebhook
    intent: Delete one webhook for a team event type
    question: How do I unsubscribe a single webhook from a team event type?
  phrasing_ops: 6
  slug: cal-com-teams-event-types-webhooks-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Teams / Events API from Cal.com — 1 operation(s) for teams / events.
  name: Cal.com Teams / Events API
  phrasing_intents:
  - id: TeamsEventsController_listCursor
    intent: List a team's events
    question: Which events does a team own, including ones I don't host?
  - id: TeamsEventsController_create
    intent: Create a draft team event
    question: How do I create a draft event owned by a team?
  phrasing_ops: 2
  slug: cal-com-teams-events-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Teams / Invite API from Cal.com — 1 operation(s) for teams / invite.
  name: Cal.com Teams / Invite API
  phrasing_intents:
  - id: TeamsInviteController_createInvite
    intent: Create a team invite link
    question: How do I generate a shareable link to invite people to my team?
  phrasing_ops: 1
  slug: cal-com-teams-invite-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Teams / Memberships API from Cal.com — 2 operation(s) for teams / memberships.
  name: Cal.com Teams / Memberships API
  phrasing_intents:
  - id: TeamsMembershipsController_createTeamMembership
    intent: Add a member to a team
    question: How do I add a user to a team?
  - id: TeamsMembershipsController_getTeamMemberships
    intent: List team memberships
    question: Who are the members of a team and what roles do they hold?
  - id: TeamsMembershipsController_getTeamMembership
    intent: Get a team membership
    question: What role does a specific member have in a team?
  - id: TeamsMembershipsController_updateTeamMembership
    intent: Change a team membership
    question: Can I change a member's role or impersonation permission?
  - id: TeamsMembershipsController_deleteTeamMembership
    intent: Remove a member from a team
    question: How do I remove someone from a team?
  phrasing_ops: 5
  slug: cal-com-teams-memberships-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Teams / Routing forms / Responses API from Cal.com — 1 operation(s) for teams / routing forms / responses.
  name: Cal.com Teams / Routing forms / Responses API
  phrasing_intents:
  - id: TeamsRoutingFormsResponsesController_createRoutingFormResponse
    intent: Submit a routing form and get available slots
    question: How do I submit a routing form and see which slots are still open?
  phrasing_ops: 1
  slug: cal-com-teams-routing-forms-responses-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Teams / Schedules API from Cal.com — 1 operation(s) for teams / schedules.
  name: Cal.com Teams / Schedules API
  phrasing_intents:
  - id: TeamsSchedulesController_getTeamSchedules
    intent: Get all team member schedules
    question: How do I see every team member's availability and schedule?
  phrasing_ops: 1
  slug: cal-com-teams-schedules-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Teams / Users / OOO API from Cal.com — 2 operation(s) for teams / users / ooo.
  name: Cal.com Teams / Users / OOO API
  phrasing_intents:
  - id: TeamsOOOController_getTeamMemberOOO
    intent: Get a team member's out-of-office entries
    question: What out-of-office entries does a team member have?
  - id: TeamsOOOController_createTeamMemberOOO
    intent: Add an out-of-office entry for a team member
    question: How do I mark a team member as out of office?
  - id: TeamsOOOController_updateTeamMemberOOO
    intent: Update a team member's out-of-office entry
    question: Can I change the dates of a team member's out-of-office period?
  - id: TeamsOOOController_deleteTeamMemberOOO
    intent: Delete a team member's out-of-office entry
    question: How do I remove an out-of-office entry from a team member?
  phrasing_ops: 4
  slug: cal-com-teams-users-ooo-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Teams Verified Resources API from Cal.com — 8 operation(s) for teams verified resources.
  name: Cal.com Teams Verified Resources API
  phrasing_intents:
  - id: TeamsVerifiedResourcesController_requestEmailVerificationCode
    intent: Request a verification code for an email
    question: How do I get a code to verify an email address on my team?
  - id: TeamsVerifiedResourcesController_requestPhoneVerificationCode
    intent: Send a phone number verification code
    question: How do I send a verification code to a phone number for my team?
  - id: TeamsVerifiedResourcesController_verifyEmail
    intent: Verify an email address with its code
    question: How do I confirm an email address using the code I received?
  - id: TeamsVerifiedResourcesController_verifyPhoneNumber
    intent: Verify a phone number for a team
    question: How do I verify a phone number using the code I received?
  - id: TeamsVerifiedResourcesController_getVerifiedEmails
    intent: List verified emails on a team
    question: Which email addresses are verified on my team?
  - id: TeamsVerifiedResourcesController_getVerifiedPhoneNumbers
    intent: List verified phone numbers on a team
    question: What phone numbers has my team verified?
  - id: TeamsVerifiedResourcesController_getVerifiedEmailById
    intent: Get one verified email on a team
    question: How do I look up a single verified email by its ID?
  - id: TeamsVerifiedResourcesController_getVerifiedPhoneById
    intent: Get one verified phone number on a team
    question: How do I look up a single verified phone number by its ID?
  phrasing_ops: 8
  slug: cal-com-teams-verified-resources-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Timezones API from Cal.com — 1 operation(s) for timezones.
  name: Cal.com Timezones API
  phrasing_intents:
  - id: TimezonesController_getTimeZones
    intent: List cities and timezones
    question: Which cities and timezones does Cal.com know about?
  phrasing_ops: 1
  slug: cal-com-timezones-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Workflows API from Cal.com — 3 operation(s) for workflows.
  name: Cal.com Workflows API
  phrasing_intents:
  - id: UserWorkflowsController_getWorkflows
    intent: List my event-type workflows
    question: Which event-type workflows have I set up?
  - id: UserWorkflowsController_createWorkflow
    intent: Create an event-type workflow
    question: How do I create a workflow that runs after a booking?
  - id: UserWorkflowsController_getWorkflowById
    intent: Get an event-type workflow
    question: What trigger and steps does one of my workflows use?
  - id: UserWorkflowsController_updateWorkflow
    intent: Update an event-type workflow
    question: Can I change the trigger or steps of an existing workflow?
  - id: UserWorkflowsController_deleteWorkflow
    intent: Delete an event-type workflow
    question: How do I delete a workflow I no longer need?
  - id: UserWorkflowsController_2026_09_22_getWorkflowConditionFields
    intent: List fields a workflow's conditions can read
    question: Which booking questions can I use in a workflow condition?
  phrasing_ops: 6
  slug: cal-com-workflows-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Contacts API from Cal.com, for contacts.
  name: Cal.com Contacts API
  slug: cal-com-contacts-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Discover API from Cal.com, for discover.
  name: Cal.com Discover API
  slug: cal-com-discover-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Event Type Sequences API from Cal.com, for event type sequences.
  name: Cal.com Event Type Sequences API
  slug: cal-com-event-type-sequences-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Feedback API from Cal.com, for feedback.
  name: Cal.com Feedback API
  slug: cal-com-feedback-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Orgs / Teams / Event Type Sequences API from Cal.com, for orgs / teams / event type sequences.
  name: Cal.com Orgs / Teams / Event Type Sequences API
  slug: cal-com-orgs-teams-event-type-sequences-api
- baseURL: https://api.cal.com/v2
  baseurl_source: declared
  description: The Allow Lists API from Cal.com — 2 operation(s) for allow lists.
  name: Cal.com Allow Lists API
  phrasing_intents:
  - id: AllowlistsController_getAllowlists
    intent: Get Cal.com's IP allowlist ranges
    question: Which IP ranges does Cal.com send traffic from?
  - id: AllowlistsController_getAllowlist
    intent: Get the allowlist for one service
    question: What IP ranges does Cal.com use for a single service?
  phrasing_ops: 2
  slug: cal-com-allow-lists-api
artifact_total: 372
asyncapis:
- description: AsyncAPI definition for Cal.com's webhook surface. Cal.com webhooks are HTTP POST deliveries from Cal.com to a developer-defined `subscriberUrl` registered via the Cal.com Webhooks API (`/v2/webhooks`
  name: Cal.com Webhooks
  slug: cal-com-webhooks-asyncapi
- description: ''
  name: Cal Com Webhooks
  slug: cal-com-webhooks
collections:
- collection_type: open
  name: Cal.diy API v2 Api Keys API
  slug: open-cal-com-api-keys-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Bookings API
  slug: open-cal-com-bookings-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Bookings / Attendees API
  slug: open-cal-com-bookings-attendees-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Bookings / Guests API
  slug: open-cal-com-bookings-guests-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Cal Unified Calendars API
  slug: open-cal-com-cal-unified-calendars-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Calendars API
  slug: open-cal-com-calendars-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Conferencing API
  slug: open-cal-com-conferencing-api
- collection_type: open
  name: 'Cal.diy API v2 Api Keys Deprecated: Platform / Managed Users API'
  slug: open-cal-com-deprecated-platform-managed-users-api
- collection_type: open
  name: 'Cal.diy API v2 Api Keys Deprecated: Platform OAuth Clients API'
  slug: open-cal-com-deprecated-platform-oauth-clients-api
- collection_type: open
  name: 'Cal.diy API v2 Api Keys Deprecated: Platform / Webhooks API'
  slug: open-cal-com-deprecated-platform-webhooks-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Destination Calendars API
  slug: open-cal-com-destination-calendars-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Event Types API
  slug: open-cal-com-event-types-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Event Types Private Links API
  slug: open-cal-com-event-types-private-links-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Event Types / Webhooks API
  slug: open-cal-com-event-types-webhooks-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Me API
  slug: open-cal-com-me-api
- collection_type: open
  name: Cal.diy API v2 Api Keys OAuth2 API
  slug: open-cal-com-oauth2-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Schedules API
  slug: open-cal-com-schedules-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Selected Calendars API
  slug: open-cal-com-selected-calendars-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Slots API
  slug: open-cal-com-slots-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Stripe API
  slug: open-cal-com-stripe-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Verified Resources API
  slug: open-cal-com-verified-resources-api
- collection_type: open
  name: Cal.diy API v2 Api Keys Webhooks API
  slug: open-cal-com-webhooks-api
- collection_type: open
  name: Cal.diy API v2
  slug: open-cal-com
common:
- group: design
  href: https://artifacts.apis.io/cal-com/rules/cal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cal-com/rules/cal-com-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cal-com-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cal-com/json-ld/cal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cal-com/vocabulary/cal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cal-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cal-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cal-com/asyncapi/cal-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cal-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cal-com/asyncapi/cal-com-webhooks-asyncapi.yaml
  title: ''
  type: Webhooks
  url: asyncapi/cal-com-webhooks-asyncapi.yaml
- group: design
  href: https://artifacts.apis.io/cal-com/data-model/cal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cal-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cal-com/conventions/cal-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cal-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/cal-com/conventions/cal-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cal-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cal.com/
- group: auth
  href: https://artifacts.apis.io/cal-com/authentication/cal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cal-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cal-com/errors/cal-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cal-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cal-com/conformance/cal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cal-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cal-com/overlays/cal-com-allow-lists-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cal-com-allow-lists-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cal-com/llms/cal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cal-com/a2a/cal-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cal-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cal-com/mcp/cal-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cal-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cal-com/well-known/cal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cal-com/hosts/cal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cal-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cal-com/integrations/cal-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cal-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cal-com/vendors/cal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cal-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/cal-com/packages/cal-com-packages.yml
  title: ''
  type: Packages
  url: packages/cal-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://cal.com/features/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cal.com/terms
- group: operate
  title: ''
  type: Support
  url: https://app.cal.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cal.com
- group: auth
  title: ''
  type: Security
  url: https://cal.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cal.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.cal.com/auth/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://cal.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://cal.com/docs/agent-quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://cal.com/docs/llms.txt
- group: other
  href: https://artifacts.apis.io/cal-com/capabilities/cal-com-capability-edges.yml
  title: Cal.com Business Capability Map
  type: CapabilityMap
  url: capabilities/cal-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cal-com/agentic-access/cal-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cal-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cal-com/security/cal-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cal-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cal-com/security/cal-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cal-com/security/cal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cal-com-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cal-com
- group: company
  title: ''
  type: Website
  url: https://cal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cal.com/docs/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://cal.com/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/calcom/cal.com
- group: commercial
  href: https://artifacts.apis.io/cal-com/plans/cal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cal-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cal-com/rate-limits/cal-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cal-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cal-com/finops/cal-com-finops.yml
  title: ''
  type: FinOps
  url: finops/cal-com-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://cal.com/blog
- group: other
  href: https://artifacts.apis.io/cal-com/compliance/cal-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cal-com-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/calcom/cursor-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cal.com/.well-known/agent-skills/index.json
created: '2026-05-08'
description: Cal.com provides open-source scheduling infrastructure that serves as a flexible alternative to commercial solutions like Calendly. It offers both a managed cloud service and a self‑hosted deployment, enabling organizations of any size to integrate robust booking capabilities directly into their products. The Cal.com API v2 exposes a comprehensive set of resources—including bookings, event types, schedules, availability, slots, webhooks, OAuth, teams, organizations, out‑of‑office settings, conferencing integrations, destination calendars, and the Cal.com Atoms platform for embedding scheduling primitives—allowing developers to build custom workflows and seamless user experiences across a wide range of applications.
finops:
- has_sources: true
  method: generated
  name: Cal.com Finops
  primary_unit: ''
  service_category: Productivity
  slug: cal-com-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cal-com.png
json_schemas:
- name: AddAttendeeInput_2024_08_13
  property_count: 5
  slug: cal-com-add-attendee-input-2024-08-13
- name: AddAttendeeOutput_2024_08_13
  property_count: 2
  slug: cal-com-add-attendee-output-2024-08-13
- name: AddGuestsInput_2024_08_13
  property_count: 1
  slug: cal-com-add-guests-input-2024-08-13
- name: AddGuestsOutput_2024_08_13
  property_count: 2
  slug: cal-com-add-guests-output-2024-08-13
- name: AssignOptionUserOutput
  property_count: 2
  slug: cal-com-assign-option-user-output
- name: AssignOrganizationAttributeOptionToUserInput
  property_count: 4
  slug: cal-com-assign-organization-attribute-option-to-user-input
- name: BlockOrgBookingInput
  property_count: 2
  slug: cal-com-block-org-booking-input
- name: BlockOrgBookingOutput
  property_count: 2
  slug: cal-com-block-org-booking-output
- name: BookingFieldsInput_2026_06_12
  property_count: 1
  slug: cal-com-booking-fields-input-2026-06-12
- name: BookingInsightsInput
  property_count: 4
  slug: cal-com-booking-insights-input
- name: BookingLimitPoolHostResponseOutput
  property_count: 2
  slug: cal-com-booking-limit-pool-host-response-output
- name: BookingLimitPoolHostsOutput
  property_count: 2
  slug: cal-com-booking-limit-pool-hosts-output
- name: BookingLimitsUsageInput
  property_count: 7
  slug: cal-com-booking-limits-usage-input
- name: BookingReferencesOutput_2024_08_13
  property_count: 2
  slug: cal-com-booking-references-output-2024-08-13
- name: CalendarInvitesInput
  property_count: 2
  slug: cal-com-calendar-invites-input
- name: CancelBookingOutput_2024_08_13
  property_count: 2
  slug: cal-com-cancel-booking-output-2024-08-13
- name: ChargeCreditsInput
  property_count: 3
  slug: cal-com-charge-credits-input
- name: ConferencingAppOutputResponseDto
  property_count: 2
  slug: cal-com-conferencing-app-output-response-dto
- name: ConferencingAppsOutputResponseDto
  property_count: 2
  slug: cal-com-conferencing-apps-output-response-dto
- name: ConferencingAppsWithDefaultOutputResponseDto
  property_count: 2
  slug: cal-com-conferencing-apps-with-default-output-response-dto
- name: ConnectedCalendarsOutput
  property_count: 2
  slug: cal-com-connected-calendars-output
- name: CreateBookingInput_2024_08_13
  property_count: 20
  slug: cal-com-create-booking-input-2024-08-13
- name: CreateBookingLimitPoolInput
  property_count: 7
  slug: cal-com-create-booking-limit-pool-input
- name: CreateDelegationCredentialOutput
  property_count: 2
  slug: cal-com-create-delegation-credential-output
- name: CreateEventInput
  property_count: 25
  slug: cal-com-create-event-input
- name: CreateEventTypeInput_2026_06_12
  property_count: 50
  slug: cal-com-create-event-type-input-2026-06-12
- name: CreateEventTypeWorkflowDto_2026_09_22
  property_count: 4
  slug: cal-com-create-event-type-workflow-dto-2026-09-22
- name: CreateFormWorkflowDto
  property_count: 4
  slug: cal-com-create-form-workflow-dto
- name: CreateIcsFeedInputDto
  property_count: 2
  slug: cal-com-create-ics-feed-input-dto
- name: CreateIcsFeedOutputResponseDto
  property_count: 2
  slug: cal-com-create-ics-feed-output-response-dto
- name: CreateInstantBookingInput_2024_08_13
  property_count: 20
  slug: cal-com-create-instant-booking-input-2024-08-13
- name: CreateInviteOutputDto
  property_count: 2
  slug: cal-com-create-invite-output-dto
- name: CreateManagedOrganizationOutput
  property_count: 2
  slug: cal-com-create-managed-organization-output
- name: CreateManagedUserInput
  property_count: 9
  slug: cal-com-create-managed-user-input
- name: CreateManagedUserOutput
  property_count: 2
  slug: cal-com-create-managed-user-output
- name: CreateMicrosoftDelegationCredentialInput
  property_count: 4
  slug: cal-com-create-microsoft-delegation-credential-input
- name: CreateOAuthClientInput
  property_count: 10
  slug: cal-com-create-oauth-client-input
- name: CreateOAuthClientResponseDto
  property_count: 2
  slug: cal-com-create-oauth-client-response-dto
- name: CreateOrgMembershipByEmailDto
  property_count: 2
  slug: cal-com-create-org-membership-by-email-dto
- name: CreateOrgMembershipDto
  property_count: 4
  slug: cal-com-create-org-membership-dto
- name: CreateOrgMembershipOutput
  property_count: 2
  slug: cal-com-create-org-membership-output
- name: CreateOrgRoleInput
  property_count: 4
  slug: cal-com-create-org-role-input
- name: CreateOrgRoleOutput
  property_count: 2
  slug: cal-com-create-org-role-output
- name: CreateOrgRolePermissionsInput
  property_count: 1
  slug: cal-com-create-org-role-permissions-input
- name: CreateOrgTeamDto
  property_count: 20
  slug: cal-com-create-org-team-dto
- name: CreateOrgTeamMembershipDto
  property_count: 4
  slug: cal-com-create-org-team-membership-dto
- name: CreateOrganizationAttributeInput
  property_count: 5
  slug: cal-com-create-organization-attribute-input
- name: CreateOrganizationAttributesOutput
  property_count: 2
  slug: cal-com-create-organization-attributes-output
- name: CreateOrganizationInput
  property_count: 5
  slug: cal-com-create-organization-input
- name: CreateOrganizationSecondaryDomainInput
  property_count: 2
  slug: cal-com-create-organization-secondary-domain-input
- name: CreateOrganizationUserInput
  property_count: 19
  slug: cal-com-create-organization-user-input
- name: CreateOutOfOfficeEntryDto
  property_count: 5
  slug: cal-com-create-out-of-office-entry-dto
- name: CreatePhoneCallInput
  property_count: 11
  slug: cal-com-create-phone-call-input
- name: CreatePrivateLinkInput
  property_count: 2
  slug: cal-com-create-private-link-input
- name: CreatePrivateLinkOutput
  property_count: 2
  slug: cal-com-create-private-link-output
- name: CreateRecurringBookingInput_2024_08_13
  property_count: 20
  slug: cal-com-create-recurring-booking-input-2024-08-13
- name: CreateRoutingFormResponseOutput
  property_count: 2
  slug: cal-com-create-routing-form-response-output
- name: CreateScheduleInput_2024_06_11
  property_count: 5
  slug: cal-com-create-schedule-input-2024-06-11
- name: CreateScheduleOutput_2024_06_11
  property_count: 2
  slug: cal-com-create-schedule-output-2024-06-11
- name: CreateTeamEventTypeInput_2026_06_12
  property_count: 56
  slug: cal-com-create-team-event-type-input-2026-06-12
- name: CreateTeamMembershipInput
  property_count: 4
  slug: cal-com-create-team-membership-input
- name: CreateTeamMembershipOutput
  property_count: 2
  slug: cal-com-create-team-membership-output
- name: CreateTeamRoleInput
  property_count: 4
  slug: cal-com-create-team-role-input
- name: CreateTeamRoleOutput
  property_count: 2
  slug: cal-com-create-team-role-output
- name: CreateTeamRolePermissionsInput
  property_count: 1
  slug: cal-com-create-team-role-permissions-input
- name: CreateTeamRoutingFormInput
  property_count: 2
  slug: cal-com-create-team-routing-form-input
- name: CreateWebhookInputDto
  property_count: 9
  slug: cal-com-create-webhook-input-dto
- name: DeleteCalendarCredentialsInputBodyDto
  property_count: 1
  slug: cal-com-delete-calendar-credentials-input-body-dto
- name: DeleteDelegationCredentialOutput
  property_count: 2
  slug: cal-com-delete-delegation-credential-output
- name: DeleteManyWebhooksOutputResponseDto
  property_count: 2
  slug: cal-com-delete-many-webhooks-output-response-dto
- name: DeleteOrgMembership
  property_count: 2
  slug: cal-com-delete-org-membership
- name: DeleteOrgRoleOutput
  property_count: 2
  slug: cal-com-delete-org-role-output
- name: DeleteOrganizationAttributesOutput
  property_count: 2
  slug: cal-com-delete-organization-attributes-output
- name: DeletePrivateLinkOutput
  property_count: 2
  slug: cal-com-delete-private-link-output
- name: DeleteTeamMembershipOutput
  property_count: 2
  slug: cal-com-delete-team-membership-output
- name: DeleteTeamRoleOutput
  property_count: 2
  slug: cal-com-delete-team-role-output
- name: DeletedCalendarCredentialsOutputResponseDto
  property_count: 2
  slug: cal-com-deleted-calendar-credentials-output-response-dto
- name: DestinationCalendarsInputBodyDto
  property_count: 3
  slug: cal-com-destination-calendars-input-body-dto
- name: DestinationCalendarsOutputResponseDto
  property_count: 2
  slug: cal-com-destination-calendars-output-response-dto
- name: DisconnectConferencingAppOutputResponseDto
  property_count: 1
  slug: cal-com-disconnect-conferencing-app-output-response-dto
- name: DuplicateTeamEventTypeInput
  property_count: 5
  slug: cal-com-duplicate-team-event-type-input
- name: EditTeamRoutingFormFieldsInput
  property_count: 3
  slug: cal-com-edit-team-routing-form-fields-input
- name: EditTeamRoutingFormFieldsOutput
  property_count: 2
  slug: cal-com-edit-team-routing-form-fields-output
- name: EditTeamRoutingFormRoutesInput
  property_count: 3
  slug: cal-com-edit-team-routing-form-routes-input
- name: EventIntegrationLocationInput
  property_count: 7
  slug: cal-com-event-integration-location-input
- name: EventOutputResponseDto
  property_count: 2
  slug: cal-com-event-output-response-dto
- name: EventTypeWebhookOutputResponseDto
  property_count: 2
  slug: cal-com-event-type-webhook-output-response-dto
- name: EventTypeWebhooksOutputResponseDto
  property_count: 2
  slug: cal-com-event-type-webhooks-output-response-dto
- name: EventsCursorOutputResponseDto
  property_count: 3
  slug: cal-com-events-cursor-output-response-dto
- name: GetAllAttributeAssignedOptionOutput
  property_count: 2
  slug: cal-com-get-all-attribute-assigned-option-output
- name: GetAllAttributeOptionOutput
  property_count: 2
  slug: cal-com-get-all-attribute-option-output
- name: GetAllOrgMemberships
  property_count: 2
  slug: cal-com-get-all-org-memberships
- name: GetAllOrgRolesOutput
  property_count: 2
  slug: cal-com-get-all-org-roles-output
- name: GetAllTeamRolesOutput
  property_count: 2
  slug: cal-com-get-all-team-roles-output
- name: GetAttributeAssignmentHistoryOutput
  property_count: 2
  slug: cal-com-get-attribute-assignment-history-output
- name: GetAttributeSyncHistoryOutput
  property_count: 3
  slug: cal-com-get-attribute-sync-history-output
- name: GetBookingAttendeeOutput_2024_08_13
  property_count: 2
  slug: cal-com-get-booking-attendee-output-2024-08-13
- name: GetBookingAttendeesOutput_2024_08_13
  property_count: 2
  slug: cal-com-get-booking-attendees-output-2024-08-13
- name: GetBookingLimitsOutput
  property_count: 2
  slug: cal-com-get-booking-limits-output
- name: GetBookingRoutingTraceOutput_2024_08_13
  property_count: 2
  slug: cal-com-get-booking-routing-trace-output-2024-08-13
- name: GetBookingsOutput_2024_08_13
  property_count: 3
  slug: cal-com-get-bookings-output-2024-08-13
- name: GetBookingsOutput_2026_05_01
  property_count: 3
  slug: cal-com-get-bookings-output-2026-05-01
- name: GetBusyTimesOutput
  property_count: 2
  slug: cal-com-get-busy-times-output
- name: GetConferencingAppsOauthUrlResponseDto
  property_count: 1
  slug: cal-com-get-conferencing-apps-oauth-url-response-dto
- name: GetCrmSyncErrorsOutput_2024_06_14
  property_count: 3
  slug: cal-com-get-crm-sync-errors-output-2024-06-14
- name: GetDefaultConferencingAppOutputResponseDto
  property_count: 2
  slug: cal-com-get-default-conferencing-app-output-response-dto
- name: GetDefaultScheduleOutput_2024_06_11
  property_count: 2
  slug: cal-com-get-default-schedule-output-2024-06-11
- name: GetDelegationCredentialOutput
  property_count: 2
  slug: cal-com-get-delegation-credential-output
- name: GetDelegationCredentialsOutput
  property_count: 2
  slug: cal-com-get-delegation-credentials-output
- name: GetEventTypeHistoryOutput_2024_06_14
  property_count: 3
  slug: cal-com-get-event-type-history-output-2024-06-14
- name: GetEventTypeWorkflowOutput_2026_09_22
  property_count: 2
  slug: cal-com-get-event-type-workflow-output-2026-09-22
- name: GetEventTypeWorkflowsOutput_2026_09_22
  property_count: 2
  slug: cal-com-get-event-type-workflows-output-2026-09-22
- name: GetLinkOutput
  property_count: 2
  slug: cal-com-get-link-output
- name: GetManagedOrganizationOutput
  property_count: 2
  slug: cal-com-get-managed-organization-output
- name: GetManagedOrganizationsOutput
  property_count: 3
  slug: cal-com-get-managed-organizations-output
- name: GetManagedUserOutput
  property_count: 2
  slug: cal-com-get-managed-user-output
- name: GetManagedUsersOutput
  property_count: 2
  slug: cal-com-get-managed-users-output
- name: GetMeOutput
  property_count: 2
  slug: cal-com-get-me-output
- name: GetOAuthClientResponseDto
  property_count: 2
  slug: cal-com-get-oauth-client-response-dto
- name: GetOAuthClientsResponseDto
  property_count: 2
  slug: cal-com-get-oauth-clients-response-dto
- name: GetOptionUserOutput
  property_count: 2
  slug: cal-com-get-option-user-output
- name: GetOrgMembership
  property_count: 2
  slug: cal-com-get-org-membership
- name: GetOrgRoleOutput
  property_count: 2
  slug: cal-com-get-org-role-output
- name: GetOrgRolePermissionsOutput
  property_count: 2
  slug: cal-com-get-org-role-permissions-output
- name: GetOrganizationAttributesOutput
  property_count: 2
  slug: cal-com-get-organization-attributes-output
- name: GetOrganizationUserOutput
  property_count: 2
  slug: cal-com-get-organization-user-output
- name: GetOrganizationUsersResponseDTO
  property_count: 2
  slug: cal-com-get-organization-users-response-dto
- name: GetPrivateLinksOutput
  property_count: 2
  slug: cal-com-get-private-links-output
- name: GetReservedSlotOutput_2024_09_04
  property_count: 2
  slug: cal-com-get-reserved-slot-output-2024-09-04
- name: GetRoutingFormResponsesOutput
  property_count: 2
  slug: cal-com-get-routing-form-responses-output
- name: GetRoutingFormWorkflowOutput
  property_count: 2
  slug: cal-com-get-routing-form-workflow-output
- name: GetRoutingFormWorkflowsOutput
  property_count: 2
  slug: cal-com-get-routing-form-workflows-output
- name: GetRoutingFormsOutput
  property_count: 2
  slug: cal-com-get-routing-forms-output
- name: GetScheduleOutput_2024_06_11
  property_count: 2
  slug: cal-com-get-schedule-output-2024-06-11
- name: GetSchedulesOutput_2024_06_11
  property_count: 2
  slug: cal-com-get-schedules-output-2024-06-11
- name: GetSingleAttributeOutput
  property_count: 2
  slug: cal-com-get-single-attribute-output
- name: GetTeamMembershipOutput
  property_count: 2
  slug: cal-com-get-team-membership-output
- name: GetTeamMembershipsOutput
  property_count: 2
  slug: cal-com-get-team-memberships-output
- name: GetTeamOutput
  property_count: 2
  slug: cal-com-get-team-output
- name: GetTeamRoleOutput
  property_count: 2
  slug: cal-com-get-team-role-output
- name: GetTeamRolePermissionsOutput
  property_count: 2
  slug: cal-com-get-team-role-permissions-output
- name: GetTeamRoutingFormHistoryOutput
  property_count: 3
  slug: cal-com-get-team-routing-form-history-output
- name: GetTeamsOutput
  property_count: 2
  slug: cal-com-get-teams-output
- name: GetTimezonesOutput
  property_count: 2
  slug: cal-com-get-timezones-output
- name: GetUnifiedCalendarEventOutput
  property_count: 2
  slug: cal-com-get-unified-calendar-event-output
- name: KeysResponseDto
  property_count: 2
  slug: cal-com-keys-response-dto
- name: OAuthClientWebhookOutputResponseDto
  property_count: 2
  slug: cal-com-oauth-client-webhook-output-response-dto
- name: OAuthClientWebhooksOutputResponseDto
  property_count: 2
  slug: cal-com-oauth-client-webhooks-output-response-dto
- name: OAuth2ClientResponseDto
  property_count: 2
  slug: cal-com-oauth2-client-response-dto
- name: OAuth2ExchangeConfidentialInput
  property_count: 5
  slug: cal-com-oauth2-exchange-confidential-input
- name: OAuth2ExchangePublicInput
  property_count: 5
  slug: cal-com-oauth2-exchange-public-input
- name: OAuth2RefreshConfidentialInput
  property_count: 4
  slug: cal-com-oauth2-refresh-confidential-input
- name: OAuth2RefreshPublicInput
  property_count: 3
  slug: cal-com-oauth2-refresh-public-input
- name: OAuth2TokensDto
  property_count: 5
  slug: cal-com-oauth2-tokens-dto
- name: OrgMeTeamsOutputResponseDto
  property_count: 2
  slug: cal-com-org-me-teams-output-response-dto
- name: OrgTeamMembershipOutputResponseDto
  property_count: 2
  slug: cal-com-org-team-membership-output-response-dto
- name: OrgTeamMembershipsOutputResponseDto
  property_count: 2
  slug: cal-com-org-team-memberships-output-response-dto
- name: OrgTeamOutputResponseDto
  property_count: 2
  slug: cal-com-org-team-output-response-dto
- name: OrgTeamsOutputResponseDto
  property_count: 2
  slug: cal-com-org-teams-output-response-dto
- name: OrganizationCalendarInvitesInput
  property_count: 2
  slug: cal-com-organization-calendar-invites-input
- name: OrganizationCalendarInvitesOutput
  property_count: 2
  slug: cal-com-organization-calendar-invites-output
- name: OrganizationSecondaryDomainResponseOutput
  property_count: 2
  slug: cal-com-organization-secondary-domain-response-output
- name: OrganizationSecondaryDomainsResponseOutput
  property_count: 2
  slug: cal-com-organization-secondary-domains-response-output
- name: PatchBookingFieldsInput_2026_06_12
  property_count: 1
  slug: cal-com-patch-booking-fields-input-2026-06-12
- name: RefreshApiKeyInput
  property_count: 2
  slug: cal-com-refresh-api-key-input
- name: RefreshApiKeyOutput
  property_count: 2
  slug: cal-com-refresh-api-key-output
- name: RegisterAppPushSubscriptionInput
  property_count: 3
  slug: cal-com-register-app-push-subscription-input
- name: RemoveAppPushSubscriptionResponseDto
  property_count: 2
  slug: cal-com-remove-app-push-subscription-response-dto
- name: RemoveChatSubscriptionInput
  property_count: 3
  slug: cal-com-remove-chat-subscription-input
- name: RemoveImessageSubscriptionResponseDto
  property_count: 2
  slug: cal-com-remove-imessage-subscription-response-dto
- name: RemoveSlackSubscriptionInput
  property_count: 4
  slug: cal-com-remove-slack-subscription-input
- name: RemoveTelegramSubscriptionResponseDto
  property_count: 2
  slug: cal-com-remove-telegram-subscription-response-dto
- name: ReportOrgBookingInput
  property_count: 4
  slug: cal-com-report-org-booking-input
- name: ReportOrgBookingOutput
  property_count: 2
  slug: cal-com-report-org-booking-output
- name: RescheduleBookingInput_2024_08_13
  property_count: 9
  slug: cal-com-reschedule-booking-input-2024-08-13
- name: RescheduleSeatedBookingInput_2024_08_13
  property_count: 7
  slug: cal-com-reschedule-seated-booking-input-2024-08-13
- name: ReserveSlotInput_2024_09_04
  property_count: 4
  slug: cal-com-reserve-slot-input-2024-09-04
- name: ReserveSlotOutputResponse_2024_09_04
  property_count: 2
  slug: cal-com-reserve-slot-output-response-2024-09-04
- name: ResponseSlotsOutput
  property_count: 2
  slug: cal-com-response-slots-output
- name: RoutedToPerPeriodInput
  property_count: 8
  slug: cal-com-routed-to-per-period-input
- name: RoutingFormFieldsInput
  property_count: 3
  slug: cal-com-routing-form-fields-input
- name: RoutingInsightsBaseInput
  property_count: 5
  slug: cal-com-routing-insights-base-input
- name: RoutingInsightsPaginatedInput
  property_count: 8
  slug: cal-com-routing-insights-paginated-input
- name: SelectedCalendarOutputResponseDto
  property_count: 2
  slug: cal-com-selected-calendar-output-response-dto
- name: SelectedCalendarsInputDto
  property_count: 4
  slug: cal-com-selected-calendars-input-dto
- name: SendVerificationEmailInput
  property_count: 5
  slug: cal-com-send-verification-email-input
- name: SendVerificationEmailOutput
  property_count: 2
  slug: cal-com-send-verification-email-output
- name: SetBookingLimitPoolHostInput
  property_count: 1
  slug: cal-com-set-booking-limit-pool-host-input
- name: SetDefaultConferencingAppInput
  property_count: 1
  slug: cal-com-set-default-conferencing-app-input
- name: SetDefaultConferencingAppOutputResponseDto
  property_count: 1
  slug: cal-com-set-default-conferencing-app-output-response-dto
- name: StripConnectOutputResponseDto
  property_count: 2
  slug: cal-com-strip-connect-output-response-dto
- name: StripCredentialsCheckOutputResponseDto
  property_count: 1
  slug: cal-com-strip-credentials-check-output-response-dto
- name: StripCredentialsSaveOutputResponseDto
  property_count: 1
  slug: cal-com-strip-credentials-save-output-response-dto
- name: TeamVerifiedEmailOutput
  property_count: 2
  slug: cal-com-team-verified-email-output
- name: TeamVerifiedEmailsOutput
  property_count: 2
  slug: cal-com-team-verified-emails-output
- name: TeamVerifiedPhoneOutput
  property_count: 2
  slug: cal-com-team-verified-phone-output
- name: TeamVerifiedPhonesOutput
  property_count: 2
  slug: cal-com-team-verified-phones-output
- name: TeamWebhookOutputResponseDto
  property_count: 2
  slug: cal-com-team-webhook-output-response-dto
- name: TeamWebhooksOutputResponseDto
  property_count: 2
  slug: cal-com-team-webhooks-output-response-dto
- name: UpdateBookingLimitPoolHostInput
  property_count: 1
  slug: cal-com-update-booking-limit-pool-host-input
- name: UpdateBookingLimitPoolInput
  property_count: 7
  slug: cal-com-update-booking-limit-pool-input
- name: UpdateBookingLimitsInput
  property_count: 4
  slug: cal-com-update-booking-limits-input
- name: UpdateBookingLimitsOutput
  property_count: 2
  slug: cal-com-update-booking-limits-output
- name: UpdateContactInput
  property_count: 3
  slug: cal-com-update-contact-input
- name: UpdateDelegationCredentialInput
  property_count: 3
  slug: cal-com-update-delegation-credential-input
- name: UpdateEventAddressLocationInput
  property_count: 6
  slug: cal-com-update-event-address-location-input
- name: UpdateEventInput
  property_count: 24
  slug: cal-com-update-event-input
- name: UpdateEventIntegrationLocationInput
  property_count: 7
  slug: cal-com-update-event-integration-location-input
- name: UpdateEventLinkLocationInput
  property_count: 6
  slug: cal-com-update-event-link-location-input
- name: UpdateEventTypeInput_2026_06_12
  property_count: 52
  slug: cal-com-update-event-type-input-2026-06-12
- name: UpdateEventTypeWorkflowDto_2026_09_22
  property_count: 4
  slug: cal-com-update-event-type-workflow-dto-2026-09-22
- name: UpdateFormWorkflowDto
  property_count: 4
  slug: cal-com-update-form-workflow-dto
- name: UpdateManagedUserInput
  property_count: 10
  slug: cal-com-update-managed-user-input
- name: UpdateMeOutput
  property_count: 2
  slug: cal-com-update-me-output
- name: UpdateOAuthClientInput
  property_count: 9
  slug: cal-com-update-oauth-client-input
- name: UpdateOrgRoleInput
  property_count: 4
  slug: cal-com-update-org-role-input
- name: UpdateOrgTeamDto
  property_count: 20
  slug: cal-com-update-org-team-dto
- name: UpdateOrgTeamMembershipDto
  property_count: 3
  slug: cal-com-update-org-team-membership-dto
- name: UpdateOrganizationAttributeInput
  property_count: 4
  slug: cal-com-update-organization-attribute-input
- name: UpdateOrganizationInput
  property_count: 2
  slug: cal-com-update-organization-input
- name: UpdateOrganizationUserInput
  property_count: 16
  slug: cal-com-update-organization-user-input
- name: UpdateOutOfOfficeEntryDto
  property_count: 5
  slug: cal-com-update-out-of-office-entry-dto
- name: UpdatePrivateLinkBody
  property_count: 2
  slug: cal-com-update-private-link-body
- name: UpdatePrivateLinkOutput
  property_count: 2
  slug: cal-com-update-private-link-output
- name: UpdateRoutingFormResponseInput
  property_count: 1
  slug: cal-com-update-routing-form-response-input
- name: UpdateRoutingFormResponseOutput
  property_count: 2
  slug: cal-com-update-routing-form-response-output
- name: UpdateScheduleInput_2024_06_11
  property_count: 5
  slug: cal-com-update-schedule-input-2024-06-11
- name: UpdateScheduleOutput_2024_06_11
  property_count: 2
  slug: cal-com-update-schedule-output-2024-06-11
- name: UpdateTeamEventTypeInput_2026_06_12
  property_count: 58
  slug: cal-com-update-team-event-type-input-2026-06-12
- name: UpdateTeamMembershipOutput
  property_count: 2
  slug: cal-com-update-team-membership-output
- name: UpdateTeamOutput
  property_count: 2
  slug: cal-com-update-team-output
- name: UpdateTeamRoleInput
  property_count: 4
  slug: cal-com-update-team-role-input
- name: UpdateUnifiedCalendarEventInput
  property_count: 6
  slug: cal-com-update-unified-calendar-event-input
- name: UpdateWebhookInputDto
  property_count: 9
  slug: cal-com-update-webhook-input-dto
- name: UserOooOutputResponseDto
  property_count: 2
  slug: cal-com-user-ooo-output-response-dto
- name: UserOoosOutputResponseDto
  property_count: 2
  slug: cal-com-user-ooos-output-response-dto
- name: UserVerifiedEmailOutput
  property_count: 2
  slug: cal-com-user-verified-email-output
- name: UserVerifiedEmailsOutput
  property_count: 2
  slug: cal-com-user-verified-emails-output
- name: UserVerifiedPhoneOutput
  property_count: 2
  slug: cal-com-user-verified-phone-output
- name: UserVerifiedPhonesOutput
  property_count: 2
  slug: cal-com-user-verified-phones-output
- name: UserWebhookOutputResponseDto
  property_count: 2
  slug: cal-com-user-webhook-output-response-dto
- name: UserWebhooksOutputResponseDto
  property_count: 2
  slug: cal-com-user-webhooks-output-response-dto
- name: VerifyEmailCodeInput
  property_count: 2
  slug: cal-com-verify-email-code-input
- name: VerifyEmailCodeOutput
  property_count: 2
  slug: cal-com-verify-email-code-output
- name: VerifyEmailInput
  property_count: 2
  slug: cal-com-verify-email-input
- name: VerifyPhoneInput
  property_count: 2
  slug: cal-com-verify-phone-input
- name: WorkflowConditionFieldsOutput
  property_count: 2
  slug: cal-com-workflow-condition-fields-output
jsonld:
- class_count: 120
  name: Cal Com Context
  property_count: 147
  slug: cal-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cal.com over HTTP.
  name: Cal.com MCP Server
  slug: cal-com
modified: '2026-05-30'
name: Cal.com
nav: Providers
network: true
overview: 'Cal.com publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 87 APIs, including Api Keys API, Bookings API, Bookings / Attendees API, and 84 more. Tagged areas include Productivity, Scheduling, Calendar, Open Source, and Booking.


  The Cal.com catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Cal.com''s developer surface includes authentication, support, changelog, getting-started guide, API reference, documentation, pricing, and 43 more developer resources.'
plans:
- name: Cal.com Plans Pricing
  plan_count: 6
  slug: cal-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Cal.com Rate Limits
  slug: cal-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Cal.com — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: cal-com-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Cal.com API Rules
  rule_count: 43
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 10
  slug: cal-com-rules
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 59.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.61
  coverage:
    artifact_dirs: 36
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 59.8
    discoverability: 80.0
    operational_transparency: 57.1
  previous_composite: 65.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 86.0
      total: 86
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/cal-com/cal-com-2026-06-20T173857.png
security:
- kind: authentication
  name: Cal.com Authentication
  slug: cal-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cal.com Domain Security
  slug: cal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cal.com Vulnerability Disclosure
  slug: cal-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cal.com Trust Center
  slug: cal-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
skill_count: 1
skills:
- name: cal-com-scheduling
  slug: cal-com-scheduling
  url: https://artifacts.apis.io/cal-com/skills/cal-com-scheduling.md
slug: cal-com
tags:
- Productivity
- Scheduling
- Calendar
- Open Source
- Booking
website: https://cal.com/
---
