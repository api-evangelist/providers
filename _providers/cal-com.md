---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 236
  human_in_the_loop: 3
  name: Cal.com Agentic Access
  operation_count: 417
  slug: cal-com-agentic-access
  summary_line: 417 operations · 236 acting · 3 human-in-the-loop
api_count: 1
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
artifact_total: 115
asyncapis:
- description: AsyncAPI definition for Cal.com's webhook surface. Cal.com webhooks are HTTP POST deliveries from Cal.com to a developer-defined `subscriberUrl` registered via the Cal.com Webhooks API (`/v2/webhooks`
  name: Cal.com Webhooks
  slug: cal-com-webhooks-asyncapi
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
- group: other
  href: https://artifacts.apis.io/cal-com/capabilities/cal-com-capability-edges.yml
  title: ''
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
created: '2026-05-08'
description: Cal.com is open-source scheduling infrastructure (Calendly alternative) available as a managed cloud service or self-hosted deployment. The Cal.com API v2 exposes bookings, event types, schedules, availability, slots, webhooks, OAuth, teams, organizations, OOO, conferencing, destination calendars, and the Cal.com Atoms (Platform) for embedding scheduling primitives into other apps.
finops:
- has_sources: true
  method: generated
  name: Cal.com Finops
  primary_unit: ''
  service_category: Productivity
  slug: cal-com-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cal-com.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cal.com over HTTP.
  name: Cal.com MCP Server
  slug: cal-com
modified: '2026-05-30'
name: Cal.com
nav: Providers
network: true
overview: 'Cal.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 82 APIs, including Api Keys API, Bookings API, Bookings / Attendees API, and 79 more. Tagged areas include Productivity, Scheduling, Calendar, Open Source, and Booking.


  The Cal.com catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cal.com''s developer surface includes documentation, pricing, GitHub presence, engineering blog, and 11 more developer resources.'
plans:
- name: Cal.com Plans Pricing
  plan_count: 6
  slug: cal-com-plans-pricing
random_paper: 18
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
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 15.1
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 35.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.01
  coverage:
    artifact_dirs: 21
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 54.3
    developer_ergonomics: 26.2
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 77.9
      total: 104
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/cal-com/cal-com-2026-06-20T173857.png
security:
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
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: cal-com
tags:
- Productivity
- Scheduling
- Calendar
- Open Source
- Booking
website: https://cal.com/
---
