---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    delegated_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 637
  human_in_the_loop: 13
  name: TUI Group Agentic Access
  operation_count: 1259
  slug: tui-group-agentic-access
  summary_line: 1259 operations · 637 acting · 13 human-in-the-loop
api_count: 21
apis:
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The account API from TUI Group — 5 operation(s) for account.
  name: TUI Group Account API
  phrasing_intents:
  - id: nsk_v1_account_password_challenge_post
    intent: Start a password reset by sending a challenge code
    question: How do I start a password reset for an agent by sending a challenge code?
  - id: nsk_v1_account_password_challenge_reset_put
    intent: Reset an agent's password with a challenge code
    question: How do I finish a password reset after the user enters the challenge code?
  - id: nsk_v1_account_password_challenge_verify_post
    intent: Verify a challenge code for a password reset
    question: Can I check a challenge code before resetting the password?
  - id: nsk_v3_account_password_change_post
    intent: Change an expired password as an anonymous user
    question: How does a user change an expired password without logging in?
  - id: nsk_v1_account_password_reset_post
    intent: Start a forgot-password reset for an account
    question: How do I trigger a forgot-password reset for a user?
  phrasing_ops: 5
  slug: tui-group-account-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The AirlineProfile API from TUI Group — 2 operation(s) for airlineprofile.
  name: TUI Group Airline Profile API
  phrasing_intents:
  - id: GETAirlineProfileRQV21.3
    intent: Get an airline profile (v21.3)
    question: Can I pull an airline profile for a seller organization using the v21.3 endpoint?
  - id: POSTAirlineProfileRQV21.3
    intent: Request an airline profile (v21.3)
    question: How do I send an airline profile request to the v21.3 endpoint?
  - id: GETAirlineProfileRQV21.3DAPI
    intent: Get an airline profile (v2 DAPI)
    question: Can I fetch an airline profile through the v2 DAPI endpoint?
  - id: POSTAirlineProfileRQV21.3DAPI
    intent: Request an airline profile (v2 DAPI)
    question: How do I post an airline profile request to the v2 DAPI endpoint?
  phrasing_ops: 4
  slug: tui-group-airlineprofile-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The apisMessage API from TUI Group — 1 operation(s) for apismessage.
  name: TUI Group APIS Message API
  phrasing_intents:
  - id: nsk_v1_apisMessage_post
    intent: Queue an APIS message for a passenger
    question: How do I queue an APIS message for a passenger's arrival?
  phrasing_ops: 1
  slug: tui-group-apismessage-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The apo API from TUI Group — 2 operation(s) for apo.
  name: TUI Group Apo API
  phrasing_intents:
  - id: nsk_v1_apo_get
    intent: Get saved ancillary pricing options
    question: What ancillary pricing options are currently saved?
  - id: nsk_v1_apo_post
    intent: Add new ancillary pricing options
    question: How do I add new entries to the saved ancillary pricing options?
  - id: nsk_v1_apo_put
    intent: Replace all ancillary pricing options
    question: How do I overwrite every saved ancillary pricing option at once?
  - id: nsk_v1_apo_delete
    intent: Delete all ancillary pricing options
    question: How do I clear every saved ancillary pricing option?
  - id: nsk_v1_apo_inputParameterKey_put
    intent: Update one ancillary pricing option
    question: How do I change a single saved ancillary pricing option?
  - id: nsk_v1_apo_inputParameterKey_delete
    intent: Delete one ancillary pricing option
    question: How do I remove a single saved ancillary pricing option?
  phrasing_ops: 6
  slug: tui-group-apo-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Auth API from TUI Group — 2 operation(s) for auth.
  name: TUI Group Auth API
  phrasing_intents:
  - id: Auth
    intent: Authenticate to the NDC gateway
    question: How do I get a session token for the NDC gateway?
  - id: DAPIAuth
    intent: Authenticate to the v2 NDC selling API
    question: How do I authenticate against the v2 NDC selling API?
  phrasing_ops: 2
  slug: tui-group-auth-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The availability API from TUI Group — 6 operation(s) for availability.
  name: TUI Group Availability API
  phrasing_intents:
  - id: nsk_v3_availability_lowfare_post
    intent: Search low fare availability with full criteria
    question: Can I search low fare availability with a full request including all details?
  - id: nsk_v1_availability_lowfare_estimate_get
    intent: Estimate low fare prices over a date range
    question: Can I get an estimated low fare price for a date range without a full search?
  - id: nsk_v3_availability_lowfare_simple_post
    intent: Search low fare availability with simple request
    question: Can I search low fare availability with just origin, destination and dates?
  - id: nsk_v4_availability_search_post
    intent: Search full availability with full request
    question: Can I search full availability with a full request including passenger counts and fare validations?
  - id: nsk_v4_availability_search_simple_post
    intent: Search availability with simple request
    question: Can I search availability with a simple request by origin, destination and dates?
  - id: nsk_v2_availability_search_ssr_post
    intent: Search availability for passengers with SSR pricing
    question: How do I find seat selection and special service charges on flights for a passenger group?
  phrasing_ops: 6
  slug: tui-group-availability-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The bagTag API from TUI Group — 1 operation(s) for bagtag.
  name: TUI Group Bag Tag API
  phrasing_intents:
  - id: dcs_v1_bagTag_printers_get
    intent: List bag tag printers
    question: Which bag tag printers are available for my location?
  phrasing_ops: 1
  slug: tui-group-bagtag-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The boarding API from TUI Group — 5 operation(s) for boarding.
  name: TUI Group Boarding API
  phrasing_intents:
  - id: dcs_v2_boarding_recordLocator_legs_legKey_passengers_passengerKey_post
    intent: Board a passenger on a leg
    question: How do I board a passenger on one leg of a multi-leg flight?
  - id: dcs_v1_boarding_recordLocator_legs_legKey_passengers_passengerKey_delete
    intent: Unboard a passenger on one leg
    question: How can I unboard a passenger from a specific flight leg?
  - id: dcs_v2_boarding_recordLocator_segments_segmentKey_passengers_passengerKey_post
    intent: Board a passenger on a segment
    question: How do I board a passenger on a segment that includes a change of gauge?
  - id: dcs_v1_boarding_legs_legKey_passengers_delete
    intent: Unboard all passengers from a leg
    question: How do I unboard every passenger from a single leg?
  - id: dcs_v2_boarding_legs_legKey_passengers_post
    intent: Board all passengers on one leg
    question: How do I board every passenger on a segment leg?
  phrasing_ops: 5
  slug: tui-group-boarding-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The boardingDevices API from TUI Group — 1 operation(s) for boardingdevices.
  name: TUI Group Boarding Devices API
  phrasing_intents:
  - id: dcs_v1_boardingDevices_bgrCommands_get
    intent: Generate boarding group response commands
    question: How do I get the commands a boarding group reader should display after boarding?
  phrasing_ops: 1
  slug: tui-group-boardingdevices-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/addons API from TUI Group — 3 operation(s) for booking/addons.
  name: TUI Group Booking/addons API
  phrasing_intents:
  - id: nsk_v1_booking_addons_addOnKey_payments_get
    intent: List allowed payment methods for an add-on
    question: Which payment methods are allowed for a specific add-on?
  - id: nsk_v1_booking_addons_addOnKey_payments_post
    intent: Pay for an add-on on the booking
    question: How do I pay for an add-on on a booking?
  - id: nsk_v1_booking_addons_payments_get
    intent: List payment methods available for add-ons
    question: Which payment methods can I offer for add-ons on a booking?
  - id: nsk_v1_booking_addons_sync_put
    intent: Sync add-on prices before payment
    question: Should I sync addon prices before collecting payment?
  phrasing_ops: 4
  slug: tui-group-booking-addons-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking API from TUI Group — 53 operation(s) for booking.
  name: TUI Group Booking API
  phrasing_intents:
  - id: nsk_v1_booking_get
    intent: Get the booking in state
    question: What is the current booking in state right now?
  - id: nsk_v3_booking_post
    intent: Create and commit a booking
    question: How do I create a new booking and commit it in one call?
  - id: nsk_v3_booking_put
    intent: Commit stateful changes to the booking
    question: How do I commit the changes I made to the booking?
  - id: nsk_v1_booking_baggageAllowances_get
    intent: Get baggage allowances for the booking
    question: How much baggage allowance does the booking have?
  - id: nsk_v1_booking_baggageAllowances_external_post
    intent: Get third-party baggage allowance calculations
    question: How do I get baggage allowance calculations from a third-party system?
  - id: nsk_v1_booking_bundle_availability_post
    intent: Check bundle and SSR availability
    question: Is a bundle available for the passengers on my booking?
  - id: nsk_v1_booking_comments_get
    intent: List comments on the booking
    question: What comments have been added to the booking?
  - id: nsk_v2_booking_comments_commentKey_delete
    intent: Delete a booking comment
    question: How do I remove a comment from the booking?
  phrasing_ops: 69
  slug: tui-group-booking-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/boardingpasses API from TUI Group — 4 operation(s) for booking/boardingpasses.
  name: TUI Group Booking/boardingpasses API
  phrasing_intents:
  - id: nsk_v3_booking_boardingpasses_journey_journeyKey_post
    intent: Get boarding passes for a journey (v3)
    question: Can I get the v3 boarding passes for a journey by journey key?
  - id: nsk_v1_booking_boardingpasses_m2d_journey_journeyKey_post
    intent: Get M2D barcode boarding passes for a journey
    question: Can I print journey boarding passes as M2D barcodes?
  - id: nsk_v1_booking_boardingpasses_s2d_journey_journeyKey_post
    intent: Get S2D boarding passes for a journey
    question: Can I get S2D barcode boarding passes for a journey?
  - id: nsk_v3_booking_boardingpasses_segment_segmentKey_post
    intent: Get boarding passes for a segment (v3)
    question: Can I get the v3 boarding passes for a single segment?
  phrasing_ops: 4
  slug: tui-group-booking-boardingpasses-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/checkin API from TUI Group — 10 operation(s) for booking/checkin.
  name: TUI Group Booking/checkin API
  phrasing_intents:
  - id: nsk_v1_booking_checkin_journey_journeyKey_delete
    intent: Remove check-in for a journey
    question: How do I undo check-in for a whole journey?
  - id: nsk_v3_booking_checkin_journey_journeyKey_post
    intent: Check in passengers to a journey
    question: How do I check in a group of passengers onto a journey?
  - id: nsk_v2_booking_checkin_journey_journeyKey_requirements_get
    intent: Get check-in requirements for a journey (v2)
    question: What do I need to check in a journey, v2?
  - id: nsk_v1_booking_checkin_journey_journeyKey_requirements_get
    intent: Get check-in requirements for a journey (v1)
    question: What does the v1 check-in pre-validation return for a journey?
  - id: nsk_v1_booking_checkin_journey_journeyKey_status_get
    intent: Get check-in status for a journey
    question: Which passengers on a journey have been checked in?
  - id: nsk_v1_booking_checkin_segment_segmentKey_delete
    intent: Remove check-in for a segment
    question: How do I undo check-in for one segment of a journey?
  - id: nsk_v3_booking_checkin_segment_segmentKey_post
    intent: Check in passengers to a segment
    question: How do I check in passengers onto a single segment of a journey?
  - id: nsk_v2_booking_checkin_segment_segmentKey_requirements_get
    intent: Get check-in requirements for a segment (v2)
    question: What do I need to check in a segment, v2?
  phrasing_ops: 10
  slug: tui-group-booking-checkin-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/contacts API from TUI Group — 5 operation(s) for booking/contacts.
  name: TUI Group Booking/contacts API
  phrasing_intents:
  - id: nsk_v1_booking_contacts_get
    intent: List all contacts on a booking
    question: Which contact types are stored on a booking?
  - id: nsk_v1_booking_contacts_post
    intent: Add a contact to a booking
    question: How do I add a passenger's email to a booking?
  - id: nsk_v1_booking_contacts_contactTypeCode_get
    intent: Get one contact on a booking
    question: What email is on file for a specific contact type?
  - id: nsk_v1_booking_contacts_contactTypeCode_put
    intent: Replace a contact on a booking
    question: How do I overwrite an existing contact's email?
  - id: nsk_v1_booking_contacts_contactTypeCode_patch
    intent: Patch a contact on a booking
    question: How do I change just one phone number on a contact?
  - id: nsk_v1_booking_contacts_contactTypeCode_delete
    intent: Delete a contact from a booking
    question: How do I remove a contact from a booking?
  - id: nsk_v1_booking_contacts_contactTypeCode_phoneNumbers_get
    intent: List a contact's phone numbers
    question: Which phone numbers are on a contact?
  - id: nsk_v1_booking_contacts_contactTypeCode_phoneNumbers_post
    intent: Add a phone number to a contact
    question: How do I add a mobile number to a contact?
  phrasing_ops: 16
  slug: tui-group-booking-contacts-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/history API from TUI Group — 9 operation(s) for booking/history.
  name: TUI Group Booking/history API
  phrasing_intents:
  - id: nsk_v1_booking_history_get
    intent: List a booking's history events
    question: What has happened to a passenger's booking over time?
  - id: nsk_v1_booking_history_bagTagPrint_get
    intent: List bag tag print history
    question: Has a passenger's bag tag been printed?
  - id: nsk_v1_booking_history_bagTagPrint_post
    intent: Record a bag tag print
    question: How do I log that a passenger printed their own bag tag?
  - id: nsk_v1_booking_history_flightMove_get
    intent: List flight move history
    question: Has a passenger's flight been moved?
  - id: nsk_v1_booking_history_holdDateChange_get
    intent: List hold date change history
    question: Has a passenger's booking hold date changed?
  - id: nsk_v1_booking_history_itinerarySent_get
    intent: Get the itinerary email history
    question: Which emails has the airline sent to my booking?
  - id: nsk_v1_booking_history_message_get
    intent: List message history
    question: What messages have been sent to a passenger?
  - id: nsk_v1_booking_history_notification_get
    intent: List notification history
    question: Has a passenger been notified of a change?
  phrasing_ops: 10
  slug: tui-group-booking-history-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/journeys API from TUI Group — 18 operation(s) for booking/journeys.
  name: TUI Group Booking/journeys API
  phrasing_intents:
  - id: nsk_v1_booking_journeys_get
    intent: List journeys on a booking
    question: What journeys are on a passenger's booking?
  - id: nsk_v1_booking_journeys_delete
    intent: Cancel all journeys on a booking
    question: How do I cancel every journey on a booking at once?
  - id: nsk_v1_booking_journeys_journeyKey_get
    intent: Get a journey on a booking
    question: What are the details of one journey on a booking?
  - id: nsk_v1_booking_journeys_journeyKey_delete
    intent: Cancel a journey on a booking
    question: How do I cancel just one journey on a booking?
  - id: nsk_v1_booking_journeys_journeyKey_bundles_delete
    intent: Remove add-on bundles from a journey
    question: How do I remove add-on service bundles from a journey?
  - id: nsk_v2_booking_journeys_journeyKey_bundles_post
    intent: Sell a service bundle on a journey
    question: How do I sell an add-on bundle to passengers on a journey?
  - id: nsk_v1_booking_journeys_journeyKey_fees_penalty_delete
    intent: Waive a journey's penalty fee
    question: Can I remove the penalty fee from one journey?
  - id: nsk_v1_booking_journeys_journeyKey_passengers_passengerKey_address_requirements_get
    intent: Check a passenger's destination address needs
    question: Does a passenger need a destination address for a journey?
  phrasing_ops: 24
  slug: tui-group-booking-journeys-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/passengers API from TUI Group — 50 operation(s) for booking/passengers.
  name: TUI Group Booking/passengers API
  phrasing_intents:
  - id: nsk_v1_booking_passengers_get
    intent: List passengers on a booking
    question: Who are the passengers on a booking?
  - id: nsk_v1_booking_passengers_passengerAlternateKey_travelNotifications_get
    intent: List a passenger's travel notifications
    question: Which travel notifications are set up for a passenger?
  - id: nsk_v1_booking_passengers_passengerAlternateKey_travelNotifications_post
    intent: Add a travel notification for a passenger
    question: How do I get a passenger's flight changes sent to their phone?
  - id: nsk_v1_booking_passengers_passengerAlternateKey_travelNotifications_travelNotificationKey_get
    intent: Get a passenger's travel notification
    question: What does a travel notification say for a passenger on my booking?
  - id: nsk_v1_booking_passengers_passengerAlternateKey_travelNotifications_travelNotificationKey_put
    intent: Replace a passenger travel notification
    question: How do I overwrite a passenger's travel notification settings?
  - id: nsk_v1_booking_passengers_passengerAlternateKey_travelNotifications_travelNotificationKey_patch
    intent: Update a passenger travel notification
    question: Can I change just the device name on a passenger notification?
  - id: nsk_v1_booking_passengers_passengerAlternateKey_travelNotifications_travelNotificationKey_delete
    intent: Delete a passenger travel notification
    question: How do I stop a passenger from getting travel notifications?
  - id: nsk_v1_booking_passengers_passengerAlternateKey_travelNotifications_travelNotificationKey_events_get
    intent: List events on a passenger notification
    question: Which departure and arrival delays are on a passenger's notification?
  phrasing_ops: 71
  slug: tui-group-booking-passengers-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/retrieve API from TUI Group — 5 operation(s) for booking/retrieve.
  name: TUI Group Booking/retrieve API
  phrasing_intents:
  - id: nsk_v2_booking_retrieve_get
    intent: Find a booking by record locator or passenger
    question: How do I find a booking using the record locator and departure date?
  - id: nsk_v1_booking_retrieve_bookingKey_get
    intent: Get a booking by key
    question: How do I fetch a booking when I have its booking key?
  - id: nsk_v1_booking_retrieve_byBookingId_bookingId_get
    intent: Get a booking by booking ID
    question: How do I fetch a booking using its booking ID?
  - id: nsk_v1_booking_retrieve_byRecordLocator_recordLocator_get
    intent: Get a booking by record locator
    question: How do I fetch a booking using its record locator?
  - id: nsk_v1_booking_retrieve_byThirdPartyRecordLocator_get
    intent: Get a booking by third-party record locator
    question: How do I find a booking using a third-party record locator?
  phrasing_ops: 5
  slug: tui-group-booking-retrieve-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/seatmaps API from TUI Group — 3 operation(s) for booking/seatmaps.
  name: TUI Group Booking/seatmaps API
  phrasing_intents:
  - id: nsk_v3_booking_seatmaps_get
    intent: List seat maps for all journeys
    question: What seat maps are available for every journey in my booking?
  - id: nsk_v4_booking_seatmaps_journey_journeyKey_get
    intent: Get seat maps for one journey
    question: Which seats are still available on a particular journey?
  - id: nsk_v3_booking_seatmaps_segment_segmentKey_get
    intent: Get seat maps for one segment
    question: What seat maps exist for a single segment of a journey?
  phrasing_ops: 3
  slug: tui-group-booking-seatmaps-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/seats API from TUI Group — 8 operation(s) for booking/seats.
  name: TUI Group Booking/seats API
  phrasing_intents:
  - id: nsk_v1_booking_seats_auto_post
    intent: Auto assign seats to all passengers
    question: How do I auto assign seats to every passenger on a booking?
  - id: nsk_v1_booking_seats_auto_primaryPassengerKey_post
    intent: Auto assign seats for one passenger
    question: How do I auto assign seats to the passengers on a booking for one primary passenger?
  - id: nsk_v1_booking_seats_auto_primaryPassengerKey_journey_journeyKey_post
    intent: Auto assign seats on one journey
    question: How do I auto assign seats for a primary passenger on a specific journey?
  - id: nsk_v1_booking_seats_auto_primaryPassengerKey_journey_journeyKey_quote_post
    intent: Quote seat fees for a journey
    question: How much would it cost to auto assign seats for a passenger on a journey?
  - id: nsk_v1_booking_seats_auto_primaryPassengerKey_segment_segmentKey_post
    intent: Auto assign seats on one segment
    question: How do I auto assign seats for a primary passenger on a single segment?
  - id: nsk_v1_booking_seats_auto_primaryPassengerKey_segment_segmentKey_quote_post
    intent: Quote seat fees for a segment
    question: How much would it cost to auto assign seats for a passenger on one segment?
  - id: nsk_v1_booking_seats_auto_journey_journeyKey_post
    intent: Auto-assign seats on a journey
    question: Can I sit everyone on a journey who doesn't have a seat yet?
  - id: nsk_v1_booking_seats_auto_segment_segmentKey_post
    intent: Auto-assign seats on a segment
    question: Can I assign seats to passengers on one flight segment?
  phrasing_ops: 8
  slug: tui-group-booking-seats-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/segments API from TUI Group — 7 operation(s) for booking/segments.
  name: TUI Group Booking/segments API
  phrasing_intents:
  - id: nsk_v1_booking_segments_segmentKey_delete
    intent: Cancel a segment from a booking
    question: How do I remove one segment from a passenger's booking?
  - id: nsk_v1_booking_segments_segmentKey_classOfService_delete
    intent: Revert a segment's class of service
    question: How do I undo the class of service change on a booking segment?
  - id: nsk_v1_booking_segments_segmentKey_passengers_passengerKey_get
    intent: Get a passenger's segment
    question: What class of service and details does one passenger have on a segment?
  - id: nsk_v1_booking_segments_segmentKey_passengers_passengerKey_infant_post
    intent: Add an infant to a passenger segment
    question: How do I add an infant to a passenger on a segment?
  - id: nsk_v1_booking_segments_segmentKey_passengers_passengerKey_infant_delete
    intent: Remove an infant from a passenger segment
    question: How do I remove an infant from a passenger on a segment?
  - id: nsk_v1_booking_segments_segmentKey_passengers_passengerKey_tickets_post
    intent: Create a ticket on a passenger segment
    question: How do I add a ticket to a passenger on a segment?
  - id: nsk_v1_booking_segments_segmentKey_passengers_passengerKey_tickets_put
    intent: Update a passenger's ticket on a segment
    question: How do I change an existing ticket number on a passenger segment?
  - id: nsk_v1_booking_segments_classOfService_classModifyKey_put
    intent: Upgrade or downgrade a segment's class of service
    question: How do I upgrade a passenger's class of service on a segment?
  phrasing_ops: 9
  slug: tui-group-booking-segments-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/ssrs API from TUI Group — 12 operation(s) for booking/ssrs.
  name: TUI Group Booking/ssrs API
  phrasing_intents:
  - id: nsk_v1_booking_ssrs_get
    intent: List SSRs on the booking
    question: What special service requests have been added to my booking?
  - id: nsk_v3_booking_ssrs_post
    intent: Add SSRs to the booking
    question: How do I add several special service requests to a booking at once?
  - id: nsk_v1_booking_ssrs_ssrKey_get
    intent: Get an SSR by key
    question: What are the details of one special service request on the booking?
  - id: nsk_v1_booking_ssrs_ssrKey_put
    intent: Change an SSR's note
    question: How do I edit the note on an existing SSR?
  - id: nsk_v1_booking_ssrs_ssrKey_delete
    intent: Delete an SSR by key
    question: How do I remove a special service request from a passenger's booking?
  - id: nsk_v3_booking_ssrs_ssrKey_post
    intent: Add an SSR to the booking
    question: How do I add one special service request to a booking?
  - id: nsk_v2_booking_ssrs_ssrKey_delete
    intent: Delete an SSR by key (v2)
    question: Is there a v2 endpoint for deleting an SSR by passenger key?
  - id: nsk_v3_booking_ssrs_availability_post
    intent: Check SSR availability on the booking
    question: Which special service requests can I add to my booking?
  phrasing_ops: 14
  slug: tui-group-booking-ssrs-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The bundles API from TUI Group — 3 operation(s) for bundles.
  name: TUI Group Bundles API
  phrasing_intents:
  - id: nsk_v1_bundles_applications_bundleApplicationKey_details_get
    intent: Get a bundle application's details
    question: What does a particular bundle application cover?
  - id: nsk_v1_bundles_rules_bundleRuleCode_details_get
    intent: List bundle applications for a bundle rule
    question: Which bundle applications use a given bundle rule?
  - id: nsk_v1_bundles_sets_bundleSetCode_details_get
    intent: List bundle codes in a bundle set
    question: What bundle codes make up a bundle set?
  phrasing_ops: 3
  slug: tui-group-bundles-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The CheckInHandler API from TUI Group — 2 operation(s) for checkinhandler.
  name: TUI Group Check In Handler API
  phrasing_intents:
  - id: getRecordlocator
    intent: Get a booking's record locator
    question: What is the record locator for a booking?
  - id: getCheckinavailability
    intent: Check a booking's check-in status
    question: Is a passenger able to check in for their booking?
  phrasing_ops: 2
  slug: tui-group-checkinhandler-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The collection API from TUI Group — 3 operation(s) for collection.
  name: TUI Group Collection API
  phrasing_intents:
  - id: nsk_v1_collection_accountCollectionKey_expirationDate_put
    intent: Set an account collection's expiration date
    question: How do I extend the expiration date of a customer's account collection?
  - id: nsk_v1_collection_accountCollectionKey_transactions_get
    intent: List credit transactions (v1)
    question: What credit transactions are on a customer's account collection?
  - id: nsk_v2_collection_accountCollectionKey_transactions_get
    intent: List credit transactions (v2)
    question: Which v2 API returns credit transactions for a collection?
  phrasing_ops: 3
  slug: tui-group-collection-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The configuration API from TUI Group — 1 operation(s) for configuration.
  name: TUI Group Configuration API
  phrasing_intents:
  - id: v1_configuration_get
    intent: Get the Digital API configuration
    question: What configuration is the Digital API running with?
  phrasing_ops: 1
  slug: tui-group-configuration-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The contacts API from TUI Group — 1 operation(s) for contacts.
  name: TUI Group Contacts API
  phrasing_intents:
  - id: nsk_v1_contacts_searchByPhoneNumber_get
    intent: Find a contact by phone number
    question: Which passenger contact is booked under a given phone number?
  phrasing_ops: 1
  slug: tui-group-contacts-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The contents API from TUI Group — 1 operation(s) for contents.
  name: TUI Group Contents API
  phrasing_intents:
  - id: nsk_v1_contents_news_get
    intent: List news content for agents
    question: What alert or daily news is set for my role?
  - id: nsk_v1_contents_news_post
    intent: Add a news content item
    question: How do I post a new alert for agents?
  phrasing_ops: 2
  slug: tui-group-contents-api
- baseURL: https://prod.api.tui/cruisepriceresults
  baseurl_source: contract
  description: The Cruise Add a stay API from TUI Group — 1 operation(s) for cruise add a stay.
  name: TUI Group Cruise Add a stay API
  phrasing_intents:
  - id: addAStay
    intent: Cross-sell stays for cruise packages
    question: Can I offer a stay to a guest booking a cruise package?
  phrasing_ops: 1
  slug: tui-group-cruise-add-a-stay-api
- baseURL: https://prod.api.tui/cruisepriceresults
  baseurl_source: contract
  description: The Cruise Alternate Cabin and Board Search API from TUI Group — 1 operation(s) for cruise alternate cabin and board search.
  name: TUI Group Cruise Alternate Cabin and Board Search API
  phrasing_intents:
  - id: getAlternateCabinAndBoards
    intent: Get alternate cabins and boardings for an offer
    question: Can I see alternate cabins and boardings for a cruise offer?
  phrasing_ops: 1
  slug: tui-group-cruise-alternate-cabin-and-board-search-api
- baseURL: https://prod.api.tui/cruisepriceresults
  baseurl_source: contract
  description: The Cruise Alternate Flight Variant Search API from TUI Group — 1 operation(s) for cruise alternate flight variant search.
  name: TUI Group Cruise Alternate Flight Variant Search API
  phrasing_intents:
  - id: getAlternateFlightVariants
    intent: Get alternate flight variants for a cruise package
    question: What alternative flights are available for the cruise package I selected?
  phrasing_ops: 1
  slug: tui-group-cruise-alternate-flight-variant-search-api
- baseURL: https://prod.api.tui/cruisepriceresults
  baseurl_source: contract
  description: The Cruise Alternate Stay Variant Search API from TUI Group — 1 operation(s) for cruise alternate stay variant search.
  name: TUI Group Cruise Alternate Stay Variant Search API
  phrasing_intents:
  - id: getAlternateStayVariants
    intent: Get alternate stay variants for a cruise package
    question: Can I see alternative stay packages for a cruise package I already selected?
  phrasing_ops: 1
  slug: tui-group-cruise-alternate-stay-variant-search-api
- baseURL: https://prod.api.tui/v2/cruises/cabinsavailability
  baseurl_source: contract
  description: The Cruise Cabin availability API from TUI Group — 1 operation(s) for cruise cabin availability.
  name: TUI Group Cruise Cabin availability API
  phrasing_intents:
  - id: getCabinSelection
    intent: Get available cabins and prices
    question: Which cabins are available on a cruise and what do they cost?
  phrasing_ops: 1
  slug: tui-group-cruise-cabin-availability-api
- baseURL: https://prod.api.tui/cruisepriceresults
  baseurl_source: contract
  description: The Cruise Search API from TUI Group — 1 operation(s) for cruise search.
  name: TUI Group Cruise Search API
  phrasing_intents:
  - id: getCruisePackagePrices
    intent: Get cruise prices and availability
    question: What cabins are available on a cruise of a given duration?
  phrasing_ops: 1
  slug: tui-group-cruise-search-api
- baseURL: https://prod.api.tui/cruisepriceresults
  baseurl_source: contract
  description: The Cruise Unique Search API from TUI Group — 1 operation(s) for cruise unique search.
  name: TUI Group Cruise Unique Search API
  phrasing_intents:
  - id: getUniqueCruisePackagePrices
    intent: Get price and availability for a unique cruise package
    question: Can I check the price and availability of a single cruise package with sailing, flight and stay?
  phrasing_ops: 1
  slug: tui-group-cruise-unique-search-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The currency API from TUI Group — 1 operation(s) for currency.
  name: TUI Group Currency API
  phrasing_intents:
  - id: nsk_v1_currency_converter_get
    intent: Convert an amount between currencies
    question: How many euros is 100 US dollars?
  phrasing_ops: 1
  slug: tui-group-currency-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The deviceManagers API from TUI Group — 1 operation(s) for devicemanagers.
  name: TUI Group Device Managers API
  phrasing_intents:
  - id: dcs_v1_deviceManagers_deviceManagerKey_get
    intent: Get a device manager's info
    question: How do I look up a device manager by its key?
  phrasing_ops: 1
  slug: tui-group-devicemanagers-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The disruption API from TUI Group — 5 operation(s) for disruption.
  name: TUI Group Disruption API
  phrasing_intents:
  - id: dcs_v1_disruption_combineSegments_post
    intent: Combine disruption segments into a journey
    question: How do I turn a list of disrupted segments into one journey?
  - id: dcs_v1_disruption_fromLegs_get
    intent: Find disruption legs for a flight
    question: Which legs can I move passengers from after a disruption?
  - id: dcs_v1_disruption_fromLegs_legKey_finalDestinations_get
    intent: List final destinations for a disruption leg
    question: Where can passengers on a disrupted leg be moved to?
  - id: dcs_v1_disruption_move_post
    intent: Move passengers to another journey
    question: How do I move a group of passengers to another flight after a disruption?
  - id: dcs_v1_disruption_toJourneys_get
    intent: Find disruption destination journeys
    question: Which flights can I move disrupted passengers to?
  phrasing_ops: 5
  slug: tui-group-disruption-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The documents API from TUI Group — 2 operation(s) for documents.
  name: TUI Group Documents API
  phrasing_intents:
  - id: dcs_v1_documents_travelDocumentKey_scannedData_put
    intent: Update a passenger's travel document from a scan
    question: How do I update an existing passport or visa with scanned data?
  - id: dcs_v1_documents_scannedData_post
    intent: Create a travel document from scanned data
    question: Can I create a new passport record from scanned data?
  phrasing_ops: 2
  slug: tui-group-documents-api
- baseURL: https://playground.api.tui/flight/newskies/pricefile
  baseurl_source: contract
  description: The download API from TUI Group — 2 operation(s) for download.
  name: TUI Group Download API
  phrasing_intents:
  - id: get-download-filename
    intent: Download a price file by name
    question: How do I download a price file by its filename?
  - id: getpricefiledelta
    intent: Download the delta price file
    question: How do I get the delta price file mapped to my credentials?
  phrasing_ops: 2
  slug: tui-group-download-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The equipment API from TUI Group — 2 operation(s) for equipment.
  name: TUI Group Equipment API
  phrasing_intents:
  - id: dcs_v1_equipment_swap_post
    intent: Swap equipment on a flight
    question: How do I swap one aircraft type for another on a flight leg?
  - id: dcs_v1_equipment_tailNumber_post
    intent: Assign a tail number to a flight leg
    question: How do I assign a tail number to a flight leg?
  phrasing_ops: 2
  slug: tui-group-equipment-api
- baseURL: https://prod.api.tui/sales/pip-package/partner
  baseurl_source: contract
  description: The Flights API from TUI Group — 1 operation(s) for flights.
  name: TUI Group Flights API
  phrasing_intents:
  - id: GetFlights
    intent: Search available flights between airports
    question: Are there flights from Copenhagen to Palma available next month?
  phrasing_ops: 1
  slug: tui-group-flights-api
- baseURL: https://prod.api.tui/sales-ota-content
  baseurl_source: contract
  description: The G7 content API from TUI Group — 1 operation(s) for g7 content.
  name: TUI Group G7 content API
  phrasing_intents:
  - id: getV2AccommodationsByAccommodationCode
    intent: Get hotel accommodation content
    question: How do I get the web content for a hotel by its accommodation code?
  phrasing_ops: 1
  slug: tui-group-g7-content-api
- baseURL: https://prod.api.tui/search-holiday-offers
  baseurl_source: contract
  description: The HolidayOffersController USL API API from TUI Group — 1 operation(s) for holidayofferscontroller usl api.
  name: TUI Group HolidayOffersController USL API
  phrasing_intents:
  - id: postSearchHolidayOffersSearchPackageV1Offers
    intent: Search package holiday offers
    question: Which package holidays are available for my dates and travellers?
  phrasing_ops: 1
  slug: tui-group-holidayofferscontroller-usl-api-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: Operations around hotel availability details
  name: TUI Group Hotel Availability API
  phrasing_intents:
  - id: getHotelAvailability
    intent: Check hotel availability for dates
    question: Can I check which of my hotels have rooms available for a date range?
  phrasing_ops: 1
  slug: tui-group-hotel-availability-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: Operations to manage hotel inventory related information
  name: TUI Group Hotel Inventory API
  phrasing_intents:
  - id: getHotelInventory
    intent: List hotels in the portfolio
    question: Which hotels are in the portfolio?
  - id: sendHotelInventory
    intent: Send the hotel portfolio to SFTP
    question: How do I push the hotel portfolio to the SFTP server?
  phrasing_ops: 2
  slug: tui-group-hotel-inventory-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The inventory API from TUI Group — 7 operation(s) for inventory.
  name: TUI Group Inventory API
  phrasing_intents:
  - id: dcs_v2_inventory_legs_legKey_get
    intent: Get a leg's inventory state
    question: What is the adjusted capacity of a flight leg?
  - id: dcs_v2_inventory_legs_legKey_patch
    intent: Change a leg's capacity or status
    question: How do I adjust the capacity of a flight leg?
  - id: dcs_v1_inventory_legs_legKey_nests_legNestKey_get
    intent: Get a nest on a flight leg
    question: What is the capacity of a nest on a flight leg?
  - id: dcs_v1_inventory_legs_legKey_nests_legNestKey_patch
    intent: Change a nest on a flight leg
    question: How do I change the capacity of a nest on a flight leg?
  - id: dcs_v1_inventory_legs_legKey_nests_legNestKey_classes_legClassKey_get
    intent: Get a class on a nest of a flight leg
    question: What is the authorized unit count of a class on a nest?
  - id: dcs_v1_inventory_legs_legKey_nests_legNestKey_classes_legClassKey_patch
    intent: Change a class on a nest of a flight leg
    question: How do I change the authorized units of a class on a nest?
  - id: dcs_v1_inventory_legs_ssrs_lids_post
    intent: Look up SSR nest codes for legs
    question: What SSR nest codes are used on a set of legs?
  - id: dcs_v1_inventory_legs_ssrs_lids_patch
    intent: Set SSR lids on several legs
    question: How do I set the SSR lid on a batch of legs?
  phrasing_ops: 11
  slug: tui-group-inventory-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The legs API from TUI Group — 4 operation(s) for legs.
  name: TUI Group Legs API
  phrasing_intents:
  - id: dcs_v1_legs_get
    intent: Search inventory legs
    question: What flights are available from a city on a given date?
  - id: gss_v1_legs_legKey_close_requirements_get
    intent: Get security requirements to close a leg
    question: What government security checks are needed before I close a leg?
  - id: dcs_v1_legs_legKey_operationsInfo_get
    intent: Get flight following info for a leg
    question: Is a particular leg currently in flight?
  - id: dcs_v1_legs_legKey_thruLegs_get
    intent: List connecting legs for a flight
    question: Which flights connect to this leg?
  phrasing_ops: 4
  slug: tui-group-legs-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The logs API from TUI Group — 2 operation(s) for logs.
  name: TUI Group Logs API
  phrasing_intents:
  - id: dcs_v1_logs_post
    intent: Send a client-side log entry
    question: How do I push a client-side log entry to the server?
  - id: dcs_v1_logs_file_post
    intent: Upload a log file
    question: How do I upload a log file to the server?
  phrasing_ops: 2
  slug: tui-group-logs-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The manifest API from TUI Group — 11 operation(s) for manifest.
  name: TUI Group Manifest API
  phrasing_intents:
  - id: nsk_v2_manifest_get
    intent: Search manifest trip information
    question: What manifest trip details exist for a flight from London to Paris?
  - id: nsk_v1_manifest_legKey_get
    intent: Get a manifest leg
    question: What does the manifest look like for one leg of a flight?
  - id: nsk_v1_manifest_legKey_bags_get
    intent: Get passenger bags for a leg
    question: How much baggage is on a given flight leg?
  - id: nsk_v1_manifest_legKey_bookings_get
    intent: Get booking data for a leg
    question: Which passengers are booked on a flight leg?
  - id: nsk_v1_manifest_legKey_governmentSecurityInfo_get
    intent: Get government security info for a leg
    question: What government security information is on a flight leg?
  - id: nsk_v2_manifest_legKey_governmentSecurityInfo_get
    intent: Get government security for all passengers on a leg
    question: What government security requirements apply to every passenger on a flight?
  - id: nsk_v2_manifest_legKey_passengerDetails_get
    intent: Get passenger details for a leg
    question: What passenger details are on a flight leg?
  - id: dcs_v1_manifest_legKey_passengerDetails_weightBalance_get
    intent: Get passenger weight balance for a leg
    question: What is the passenger weight balance for a flight leg?
  phrasing_ops: 11
  slug: tui-group-manifest-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The messages API from TUI Group — 5 operation(s) for messages.
  name: TUI Group Messages API
  phrasing_intents:
  - id: nsk_v1_messages_post
    intent: Add a message to the message queue
    question: How do I add a new message to the message queue?
  - id: nsk_v1_messages_delete
    intent: Delete several message items
    question: Can I bulk delete message items from the queue?
  - id: nsk_v2_messages_get
    intent: Search teletype messages
    question: How do I search teletype messages by type code?
  - id: nsk_v1_messages_messageKey_get
    intent: Get a message item
    question: How do I retrieve one message by its key?
  - id: nsk_v1_messages_messageKey_delete
    intent: Delete a message item
    question: How do I delete one message item?
  - id: nsk_v1_messages_teletype_post
    intent: Send a generic teletype message
    question: How do I send a teletype message to a recipient?
  - id: nsk_v1_messages_teletype_tcp_recordLocator_post
    intent: Push a PNR as a TCP teletype message
    question: How do I push a PNR to Amadeus using TCP?
  phrasing_ops: 7
  slug: tui-group-messages-api
- baseURL: https://prod.api.tui/flight/newskies/payment
  baseurl_source: contract
  description: The Ndc API from TUI Group — 1 operation(s) for ndc.
  name: TUI Group Ndc API
  phrasing_intents:
  - id: ndcPaymentGet
    intent: Check the NDC payment endpoint
    question: Is the NDC payment endpoint implemented yet?
  - id: ndcPaymentPost
    intent: Post to the NDC payment endpoint
    question: Can I post to the NDC payment endpoint?
  - id: ndcPaymentPut
    intent: Update the NDC payment endpoint
    question: Can I update the NDC payment endpoint?
  - id: ndcPaymentDelete
    intent: Delete the NDC payment endpoint
    question: Can I delete the NDC payment endpoint?
  phrasing_ops: 4
  slug: tui-group-ndc-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The OfferPrice API from TUI Group — 2 operation(s) for offerprice.
  name: TUI Group Offer Price API
  phrasing_intents:
  - id: POSTOfferPriceRQV21.3
    intent: Request offer prices over NDC v21.3
    question: How do I get offer prices for a flight using the v21.3 NDC API?
  - id: POSTOfferPriceRQV21.3DAPI
    intent: Request offer prices over DAPI
    question: Can I request offer prices through the DAPI endpoint?
  phrasing_ops: 2
  slug: tui-group-offerprice-api
- baseURL: https://prod.api.tui/search-walldy
  baseurl_source: contract
  description: Operations for retrieving holiday offers and availability
  name: TUI Group Offers API
  phrasing_intents:
  - id: checkAvailabilityRange
    intent: Search holiday offers by date and criteria
    question: Which holiday offers are available for a family of four between two dates?
  phrasing_ops: 1
  slug: tui-group-offers-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The oneTimeTravelNotifications API from TUI Group — 4 operation(s) for onetimetravelnotifications.
  name: TUI Group One Time Travel Notifications API
  phrasing_intents:
  - id: nsk_v1_oneTimeTravelNotifications_post
    intent: Send a one-time travel notification
    question: How do I send a one-time push notification for a flight event?
  - id: nsk_v2_oneTimeTravelNotifications_post
    intent: Send a one-time travel notification (v2)
    question: Can I add timed events to a one-time travel notification with the v2 endpoint?
  - id: nsk_v1_oneTimeTravelNotifications_oneTimeTravelNotificationKey_get
    intent: Get a one-time travel notification
    question: How do I look up a one-time travel notification by its key?
  - id: nsk_v1_oneTimeTravelNotifications_oneTimeTravelNotificationKey_delete
    intent: Delete a one-time travel notification
    question: How do I remove a one-time travel notification?
  - id: nsk_v2_oneTimeTravelNotifications_subscriptionNumber_get
    intent: Get a one-time notification by subscription number
    question: Can I fetch a one-time travel notification using a subscription number?
  - id: nsk_v2_oneTimeTravelNotifications_subscriptionNumber_delete
    intent: Delete a one-time notification by subscription number
    question: How do I cancel a one-time travel notification using a subscription number?
  phrasing_ops: 6
  slug: tui-group-onetimetravelnotifications-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The OrderCreate API from TUI Group — 2 operation(s) for ordercreate.
  name: TUI Group Order Create API
  phrasing_intents:
  - id: POSTOrderCreateRQV21.3
    intent: Create an order with the v21.3 NDC API
    question: How do I create a booking order through the v21.3 NDC API?
  - id: POSTOrderCreateRQV21.3DAPI
    intent: Create an order with the v2.1 DAPI
    question: How do I create an order through the v2.1 DAPI?
  phrasing_ops: 2
  slug: tui-group-ordercreate-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The OrderQuote API from TUI Group — 2 operation(s) for orderquote.
  name: TUI Group Order Quote API
  phrasing_intents:
  - id: OrderQuoteRQ
    intent: Request an order quote over v21.3
    question: How do I request an order quote for a booking using the v21.3 API?
  - id: POSTOrderQuoteRQV21.3DAPI
    intent: Request an order quote over v2/OrderQuote
    question: Can I request an order quote through the v2/OrderQuote endpoint?
  phrasing_ops: 2
  slug: tui-group-orderquote-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The OrderReshop API from TUI Group — 2 operation(s) for orderreshop.
  name: TUI Group Order Reshop API
  phrasing_intents:
  - id: OrderReshopRQ
    intent: Reshop an order (v21.3)
    question: How do I reshop a booking with the v21.3 API?
  - id: POSTOrderReshopRQV21.3DAPI
    intent: Reshop an order (v2)
    question: Can I reshop a booking with the v2 API?
  phrasing_ops: 2
  slug: tui-group-orderreshop-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The OrderRetrieve API from TUI Group — 2 operation(s) for orderretrieve.
  name: TUI Group Order Retrieve API
  phrasing_intents:
  - id: OrderRetrieveRQ
    intent: Retrieve an order by its request
    question: How do I fetch an order using the v21.3 servicing endpoint?
  - id: POSTOrderRetrieveRQV21.3DAPI
    intent: Retrieve an order via the v2 DAPI
    question: Can I use the v2 DAPI to retrieve an order?
  phrasing_ops: 2
  slug: tui-group-orderretrieve-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The organizationGroup API from TUI Group — 1 operation(s) for organizationgroup.
  name: TUI Group Organization Group API
  phrasing_intents:
  - id: nsk_v2_organizationGroup_post
    intent: Create an organization group with one organization
    question: How do I group several organizations together?
  phrasing_ops: 1
  slug: tui-group-organizationgroup-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The organizations API from TUI Group — 2 operation(s) for organizations.
  name: TUI Group Organizations API
  phrasing_intents:
  - id: nsk_v1_organizations_groups_get
    intent: List organization groups
    question: What organization groups exist in NewSkies?
  - id: nsk_v1_organizations_groups_organizationGroupCode_get
    intent: Get an organization group
    question: How do I look up one organization group by its code?
  phrasing_ops: 2
  slug: tui-group-organizations-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The organizations2 API from TUI Group — 35 operation(s) for organizations2.
  name: TUI Group Organizations2 API
  phrasing_intents:
  - id: nsk_v1_organizations2_post
    intent: Create an organization
    question: How do I create a new carrier or travel agency organization?
  - id: nsk_v2_organizations2_get
    intent: Search organizations
    question: Which organizations are carriers or travel agencies?
  - id: nsk_v1_organizations2_organizationCode_get
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: nsk_v1_organizations2_organizationCode_put
    intent: Replace an organization
    question: How do I overwrite an organization's details entirely?
  - id: nsk_v1_organizations2_organizationCode_patch
    intent: Update an organization
    question: How do I change an organization's company details or contact?
  - id: nsk_v1_organizations2_organizationCode_account_get
    intent: Get an organization's account
    question: What is the account and collections balance for an organization?
  - id: nsk_v1_organizations2_organizationCode_account_post
    intent: Create an organization account
    question: How do I open a new account for an organization?
  - id: nsk_v1_organizations2_organizationCode_account_childAccountTransactions_post
    intent: Adjust a child account's available amount
    question: How do I top up the available amount on a child account?
  phrasing_ops: 51
  slug: tui-group-organizations2-api
- baseURL: https://prod.api.tui
  baseurl_source: contract
  description: The Ota API from TUI Group — 12 operation(s) for ota.
  name: TUI Group Ota API
  phrasing_intents:
  - id: getflights
    intent: List available flight routes and keys
    question: What flight routes and flight keys are available?
  - id: flightavailablity
    intent: Check flight availability and pricing
    question: Is there seat availability and pricing for a route on a date?
  - id: includdedluggage
    intent: List luggage included on a flight
    question: What luggage is included on a flight for my passengers?
  - id: luggage
    intent: List checked luggage options and pricing
    question: What checked luggage options and prices are available for a flight?
  - id: pricecalculcation
    intent: Calculate total price including ancillaries
    question: How much will a flight cost including checked luggage and sports equipment?
  - id: pay
    intent: Pay for a reservation with a card
    question: How do I pay for an existing reservation with a card number?
  - id: post_pay
    intent: Submit a credit card payment for a reservation
    question: Can I submit a credit card payment for a reservation over POST?
  - id: bookinfo
    intent: Get information about a reservation
    question: What details are stored for a specific reservation?
  phrasing_ops: 13
  slug: tui-group-ota-api
- baseURL: https://prod.api.tui/sales/pip-package/partner
  baseurl_source: contract
  description: The Packages API from TUI Group — 1 operation(s) for packages.
  name: TUI Group Packages API
  phrasing_intents:
  - id: GetPackages
    intent: List travel packages for a market
    question: What travel packages are available for two adults in Sweden?
  phrasing_ops: 1
  slug: tui-group-packages-api
- baseURL: https://prod.api.tui/sales/pip-package/content/v1-beta
  baseurl_source: contract
  description: The Partner Content Api (Beta) API from TUI Group — 2 operation(s) for partner content api (beta).
  name: TUI Group Partner Content Api (Beta) API
  phrasing_intents:
  - id: GetAccommodationImages
    intent: Get images of an accommodation
    question: What photos are available for a partner accommodation?
  - id: GetAccommodationContent
    intent: Get content for an accommodation
    question: What description and details are available for a partner accommodation?
  phrasing_ops: 2
  slug: tui-group-partner-content-api-beta-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The passengers API from TUI Group — 1 operation(s) for passengers.
  name: TUI Group Passengers API
  phrasing_intents:
  - id: dcs_v1_passengers_get
    intent: Search passengers by flight or record locator
    question: Can I find a passenger by their record locator?
  phrasing_ops: 1
  slug: tui-group-passengers-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The payments API from TUI Group — 1 operation(s) for payments.
  name: TUI Group Payments API
  phrasing_intents:
  - id: nsk_v1_payments_get
    intent: Search payments by bank identification number
    question: Can I find payments made with a card starting with a given BIN?
  phrasing_ops: 1
  slug: tui-group-payments-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The persons API from TUI Group — 41 operation(s) for persons.
  name: TUI Group Persons API
  phrasing_intents:
  - id: nsk_v1_persons_post
    intent: Create a person record
    question: How do I add a new customer or agent record in NewSkies?
  - id: nsk_v2_persons_get
    intent: Search person records
    question: How do I find a customer by email address?
  - id: nsk_v1_persons_personKey_get
    intent: Get a person record
    question: How do I look up a person's details by their key?
  - id: nsk_v1_persons_personKey_put
    intent: Replace a person's basic information
    question: How do I overwrite a person's name and status in full?
  - id: nsk_v1_persons_personKey_patch
    intent: Patch a person's basic information
    question: How do I change just a person's notification preference?
  - id: nsk_v1_persons_personKey_delete
    intent: Terminate a person record
    question: How do I deactivate a customer record?
  - id: nsk_v1_persons_personKey_account_get
    intent: Get a person's account and credits
    question: How do I check a customer's account balance and credits?
  - id: nsk_v1_persons_personKey_account_post
    intent: Create a person's account
    question: How do I open a new account for a person?
  phrasing_ops: 96
  slug: tui-group-persons-api
- baseURL: https://prod.api.tui/search-holiday-offers
  baseurl_source: contract
  description: The Price calendar search API from TUI Group — 1 operation(s) for price calendar search.
  name: TUI Group Price calendar search API
  phrasing_intents:
  - id: getPriceCalendarUSL
    intent: Get package prices for a stay
    question: How do I get package prices for a stay based on a date range and travellers?
  phrasing_ops: 1
  slug: tui-group-price-calendar-search-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The pricing API from TUI Group — 2 operation(s) for pricing.
  name: TUI Group Pricing API
  phrasing_intents:
  - id: apo_v1_pricing_post
    intent: Create an ancillary pricing offer
    question: How do I add a new ancillary pricing offer for a passenger type?
  - id: apo_v1_pricing_configuration_get
    intent: Get ancillary pricing configuration
    question: What pricing configuration is set up for the ancillary pricing options service?
  phrasing_ops: 2
  slug: tui-group-pricing-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The printers API from TUI Group — 13 operation(s) for printers.
  name: TUI Group Printers API
  phrasing_intents:
  - id: dcs_v1_printers_get
    intent: List the printers at my location
    question: Which printers are available to me at my airport location?
  - id: dcs_v1_printers_bagTags_passenger_print_post
    intent: Print bag tags for a booking
    question: How do I print baggage tags for a passenger's bags at check-in?
  - id: dcs_v1_printers_bagTags_passenger_printStreams_post
    intent: Generate bag tag print streams
    question: Can I generate bag tag print streams before printing them?
  - id: dcs_v1_printers_boardingPasses_print_post
    intent: Print boarding passes
    question: How do I print boarding passes for a passenger at the gate?
  - id: dcs_v1_printers_boardingPasses_printStreams_post
    intent: Generate boarding pass print streams
    question: Can I generate boarding pass print streams before printing?
  - id: dcs_v1_printers_initializationStreams_post
    intent: Get a printer's initialization streams
    question: What initialization streams does a printer need before it is set up?
  - id: dcs_v1_printers_initialize_post
    intent: Initialize a printer
    question: How do I initialize a printer at my station?
  - id: dcs_v1_printers_receipts_booking_print_post
    intent: Print a booking receipt
    question: How do I print a receipt for a passenger's entire booking?
  phrasing_ops: 13
  slug: tui-group-printers-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The printers/reports API from TUI Group — 41 operation(s) for printers/reports.
  name: TUI Group Printers/reports API
  phrasing_intents:
  - id: dcs_v1_printers_reports_availabilityReport_printPreview_get
    intent: Preview an availability report
    question: Can I see what an availability report will look like before printing it?
  - id: dcs_v1_printers_reports_availabilityReport_printStreams_post
    intent: Print an availability report
    question: How do I send an availability report to a printer?
  - id: dcs_v1_printers_reports_bagTagTrackingReport_printPreview_get
    intent: Preview a bag tag tracking report
    question: Can I preview a bag tag tracking report before printing?
  - id: dcs_v1_printers_reports_bagTagTrackingReport_printStreams_post
    intent: Print a bag tag tracking report
    question: How do I print a bag tag tracking report?
  - id: dcs_v1_printers_reports_bagWeightByLegReport_printPreview_get
    intent: Preview a bag weight by leg report
    question: Can I preview the bag weight by leg report for one flight?
  - id: dcs_v1_printers_reports_bagWeightByLegReport_printStreams_post
    intent: Print a bag weight by leg report
    question: How do I print the bag weight by leg report for a flight?
  - id: dcs_v1_printers_reports_checkedBaggageReport_printPreview_get
    intent: Preview a checked baggage report
    question: Can I preview the checked baggage report before printing?
  - id: dcs_v1_printers_reports_checkedBaggageReport_printStreams_post
    intent: Print a checked baggage report
    question: How do I print the checked baggage report?
  phrasing_ops: 41
  slug: tui-group-printers-reports-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The promotions API from TUI Group — 3 operation(s) for promotions.
  name: TUI Group Promotions API
  phrasing_intents:
  - id: nsk_v1_promotions_get
    intent: Find active promotions
    question: Which promotions are currently active for my organization?
  - id: nsk_v1_promotions_promotionCode_get
    intent: Get a promotion by code
    question: What are the details of one promotion code?
  - id: nsk_v1_promotions_promotionCode_validate_get
    intent: Check a promotion code is valid
    question: Is this promotion code valid for the logged-in user?
  phrasing_ops: 3
  slug: tui-group-promotions-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The queues API from TUI Group — 9 operation(s) for queues.
  name: TUI Group Queues API
  phrasing_intents:
  - id: nsk_v2_queues_bookings_get
    intent: List booking queues
    question: Which booking queues are available in NewSkies?
  - id: nsk_v1_queues_bookings_bookingQueueCode_items_delete
    intent: Empty a booking queue
    question: How do I clear all items out of a booking queue?
  - id: nsk_v1_queues_bookings_bookingQueueCode_items_bookingQueueItemKey_put
    intent: Move a booking queue item to another queue
    question: How do I move a booking item to a different queue?
  - id: nsk_v1_queues_bookings_bookingQueueCode_items_bookingQueueItemKey_delete
    intent: Remove a booking queue item
    question: How do I remove a booking item from a queue?
  - id: nsk_v2_queues_bookings_bookingQueueCode_next_get
    intent: Look at the next booking queue item
    question: What is the next item waiting in a booking queue?
  - id: nsk_v1_queues_bookings_items_bookingQueueItemKey_post
    intent: Return a dequeued booking item to its queue
    question: How do I put a booking item back on the queue after dequeuing it?
  - id: nsk_v2_queues_bookings_items_bookingQueueItemKey_post
    intent: Requeue a dequeued booking queue item
    question: What do I do to requeue a booking queue item that was already dequeued with the v2 queues API?
  - id: nsk_v1_queues_bookings_queueEvents_queueEventType_get
    intent: List booking queues by event type
    question: Which booking queues are set up for a particular event type?
  phrasing_ops: 10
  slug: tui-group-queues-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The redis API from TUI Group — 2 operation(s) for redis.
  name: TUI Group Redis API
  phrasing_intents:
  - id: v1_redis_get
    intent: List all Redis cache items
    question: Which cache items are currently stored in Redis?
  - id: v1_redis_delete
    intent: Clear all Redis cache items
    question: How do I clear every cached item from Redis at once?
  - id: v1_redis_name_delete
    intent: Delete one Redis cache item
    question: How do I remove a single cached item by name?
  phrasing_ops: 3
  slug: tui-group-redis-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The resources API from TUI Group — 159 operation(s) for resources.
  name: TUI Group Resources API
  slug: tui-group-resources-api
- baseURL: https://prod.api.tui/sales/pip-package/partner
  baseurl_source: contract
  description: The Route Feed API from TUI Group — 1 operation(s) for route feed.
  name: TUI Group Route Feed API
  phrasing_intents:
  - id: GetFlightsRouteFeed
    intent: Get the flights route feed
    question: What flights route feed is available for my agent?
  phrasing_ops: 1
  slug: tui-group-route-feed-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The scanners API from TUI Group — 1 operation(s) for scanners.
  name: TUI Group Scanners API
  phrasing_intents:
  - id: dcs_v3_scanners_parse_post
    intent: Parse scanned card data into fields
    question: How do I turn a swiped card track into separate data fields?
  phrasing_ops: 1
  slug: tui-group-scanners-api
- baseURL: https://prod.api.tui/flight/newskies/availability/v2
  baseurl_source: contract
  description: The Search API from TUI Group — 1 operation(s) for search.
  name: TUI Group Search API
  phrasing_intents:
  - id: SearchAvailability
    intent: Search flight availability with pricing
    question: What flights are available from London to Barcelona in June?
  phrasing_ops: 1
  slug: tui-group-search-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The SeatAvailability API from TUI Group — 4 operation(s) for seatavailability.
  name: TUI Group Seat Availability API
  phrasing_intents:
  - id: POSTSeatAvailabilityRQV21.3
    intent: Check seat availability for a flight
    question: Are seats still available on a flight I'm interested in?
  - id: POSTSeatAvailabilityRQV21.3DAPI
    intent: Check seat availability via the DAPI endpoint
    question: Is there a DAPI version of the seat availability call?
  - id: seatAvailabilityRQ
    intent: Check seat availability for servicing
    question: Can I check seat availability for servicing purposes?
  - id: POSTSeatAvailabilityRQV21.3DAPI1
    intent: Check seat availability for servicing via DAPI1
    question: Is there a DAPI1 endpoint for servicing seat availability?
  phrasing_ops: 4
  slug: tui-group-seatavailability-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The seats API from TUI Group — 3 operation(s) for seats.
  name: TUI Group Seats API
  phrasing_intents:
  - id: dcs_v2_seats_block_post
    intent: Block seats on equipment (v2)
    question: How do I block seats on a piece of equipment with the v2 endpoint?
  - id: dcs_v1_seats_block_post
    intent: Block seats on equipment
    question: How do I block seats on a piece of equipment so passengers can't be assigned to them?
  - id: dcs_v1_seats_unblock_delete
    intent: Unblock seats on equipment
    question: Can I unblock seats on equipment so they are available again?
  phrasing_ops: 3
  slug: tui-group-seats-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The segments API from TUI Group — 1 operation(s) for segments.
  name: TUI Group Segments API
  phrasing_intents:
  - id: dcs_v1_segments_downline_post
    intent: Get downline segments for passengers
    question: How do I get the downline segments for a passenger?
  phrasing_ops: 1
  slug: tui-group-segments-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The ServiceList API from TUI Group — 4 operation(s) for servicelist.
  name: TUI Group Service List API
  phrasing_intents:
  - id: POSTServiceListRQV21.3
    intent: Request a service list for selling
    question: How do I request a list of services for selling a flight?
  - id: POSTServiceListRQV21.3DAPI
    intent: Get a passenger's service list
    question: What services has a passenger been booked on?
  - id: ServiceListRQ
    intent: Request a service list for servicing
    question: How do I request a list of services for servicing a flight?
  - id: POSTServiceListRQV21.3DAPI1
    intent: Look up available NDC ancillary services
    question: Which ancillary services can I look up through the v2 NDC servicing ServiceList endpoint?
  phrasing_ops: 4
  slug: tui-group-servicelist-api
- baseURL: https://prod.api.tui/flight/newskies/payment
  baseurl_source: contract
  description: The Soap API from TUI Group — 1 operation(s) for soap.
  name: TUI Group Soap API
  phrasing_intents:
  - id: addPaymentToBooking
    intent: Pay for a booking over SOAP
    question: How do I pay for a booking through the SOAP API?
  phrasing_ops: 1
  slug: tui-group-soap-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: contract
  description: The ssrs API from TUI Group — 1 operation(s) for ssrs.
  name: TUI Group Ssrs API
  phrasing_intents:
  - id: dcs_v1_ssrs_paired_comments_post
    intent: Generate paired SSR confirmation comments
    question: How do I generate paired comments for an SSR confirmation?
  phrasing_ops: 1
  slug: tui-group-ssrs-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Supply API from TUI Group — 1 operation(s) for supply.
  name: TUI Group Supply API
  phrasing_intents:
  - id: getSupply
    intent: Download the supply file
    question: Where is the XML file with supply data for each accommodation?
  phrasing_ops: 1
  slug: tui-group-supply-api
- baseURL: https://playground.api.tui/flight/newskies/pricefile
  baseurl_source: contract
  description: The timestamp API from TUI Group — 2 operation(s) for timestamp.
  name: TUI Group Timestamp API
  phrasing_intents:
  - id: get-download-filename-timestamp
    intent: Get when a pricefile was last changed
    question: When was a specific pricefile, like prices_all.zip, last updated?
  - id: getpricefiledeltatimestamp
    intent: Get the pricefile delta timestamp
    question: When was the pricefile delta last updated?
  phrasing_ops: 2
  slug: tui-group-timestamp-api
- baseURL: https://prod.api.tui
  baseurl_source: contract
  description: The TravelMessage API from TUI Group — 10 operation(s) for travelmessage.
  name: TUI Group Travel Message API
  phrasing_intents:
  - id: postTravelmessageV31Availabilityrequest
    intent: Check package availability
    question: Is a package still available for the dates and departure I want?
  - id: postTravelmessageV31Receiptrequest
    intent: Get a price breakdown for a package
    question: What does each passenger pay for a chosen package?
  - id: postTravelmessageV31Sellrequest
    intent: Select package parts for booking
    question: How do I select the transport and accommodation parts for a booking?
  - id: postTravelmessageV31Assignrequest
    intent: Assign passengers to package parts
    question: How do I assign passengers to the package parts I selected?
  - id: postTravelmessageV31Bookrequest
    intent: Book a package
    question: How do I confirm a booking with the package parts I assigned?
  - id: postTravelmessageV31Breakrequest
    intent: End a session between agent and operator
    question: Can an OTA end a travel agent's session with the tour operator?
  - id: postTravelmessageV31Addproavailabilityrequest
    intent: Get summary info for additional products
    question: What additional products are available for a package?
  - id: postTravelmessageV31Addprodetailsrequest
    intent: Get detailed info on additional products
    question: Can I get detailed information about an extra product?
  phrasing_ops: 10
  slug: tui-group-travelmessage-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The trip API from TUI Group — 38 operation(s) for trip.
  name: TUI Group Trip API
  phrasing_intents:
  - id: nsk_v5_trip_post
    intent: Sell a booking with journeys and passengers (v5)
    question: How do I sell a booking for a customer's journeys and passengers with the v5 endpoint?
  - id: nsk_v4_trip_post
    intent: Sell a booking with journeys and passengers (v4)
    question: Can I sell a booking for a customer's journeys and passengers with the v4 endpoint?
  - id: nsk_v1_trip_legKey_seats_unitKey_properties_get
    intent: Get seat properties for one seat (v1)
    question: What properties are set on a single seat on a flight leg?
  - id: nsk_v1_trip_legKey_seats_unitKey_properties_post
    intent: Add a seat property to one seat (v1)
    question: How do I add a new property to a single seat?
  - id: nsk_v1_trip_legKey_seats_unitKey_properties_put
    intent: Update a single seat property (v1)
    question: How do I change one property on a single seat?
  - id: nsk_v1_trip_legKey_seats_unitKey_properties_delete
    intent: Delete a seat property from one seat (v1)
    question: How do I remove a property from a single seat?
  - id: nsk_v1_trip_legKey_seats_properties_get
    intent: Get seat properties for a flight leg (v1)
    question: What seat properties are set across a whole flight leg?
  - id: nsk_v1_trip_contacts_post
    intent: Create a contacts-only booking
    question: How do I create a booking that holds only contact details?
  phrasing_ops: 43
  slug: tui-group-trip-api
- baseURL: https://prod.api.tui/search-holiday-offers
  baseurl_source: contract
  description: The Unique offer USL API API from TUI Group — 1 operation(s) for unique offer usl api.
  name: TUI Group Unique offer USL API
  phrasing_intents:
  - id: getPriceOffer
    intent: Get a unique package offer
    question: Can I get a unique offer for a package before booking?
  phrasing_ops: 1
  slug: tui-group-unique-offer-usl-api-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The user API from TUI Group — 11 operation(s) for user.
  name: TUI Group User API
  phrasing_intents:
  - id: nsk_v1_user_get
    intent: Get the current user
    question: Who is the user I'm logged in as?
  - id: nsk_v1_user_post
    intent: Create a user and person
    question: How do I create a new user account for a customer?
  - id: nsk_v1_user_put
    intent: Replace the current user's profile
    question: How do I change my own user profile details?
  - id: nsk_v1_user_patch
    intent: Patch the current user's profile
    question: Can I change just my user status without resending everything?
  - id: nsk_v1_user_bookings_get
    intent: Search my own bookings
    question: What bookings have I made myself?
  - id: nsk_v1_user_bookingsByContactCustomerNumber_get
    intent: Find bookings where I'm a contact
    question: Which bookings have me listed as a contact?
  - id: nsk_v1_user_bookingsByPassenger_get
    intent: Search bookings where I'm a passenger
    question: What bookings have I been a passenger on?
  - id: nsk_v1_user_impersonate_get
    intent: Check my impersonation state
    question: Am I currently impersonating another role?
  phrasing_ops: 25
  slug: tui-group-user-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The users API from TUI Group — 42 operation(s) for users.
  name: TUI Group Users API
  slug: tui-group-users-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The utilities API from TUI Group — 1 operation(s) for utilities.
  name: TUI Group Utilities API
  phrasing_intents:
  - id: nsk_v1_utilities_stationLocalTime_stationCode_get
    intent: Get a station's local time
    question: What time is it at a given airport station?
  phrasing_ops: 1
  slug: tui-group-utilities-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The verifiedTravelDocuments API from TUI Group — 3 operation(s) for verifiedtraveldocuments.
  name: TUI Group Verified Travel Documents API
  phrasing_intents:
  - id: dcs_v1_verifiedTravelDocuments_put
    intent: Replace a passenger's verified travel documents
    question: How do I replace the verified travel documents on a passenger's segment?
  - id: dcs_v1_verifiedTravelDocuments_recordLocator_segments_segmentKey_passengers_passengerKey_post
    intent: Add a verified travel document to a passenger
    question: How do I add a passport or visa to a passenger's verified travel documents?
  - id: dcs_v1_verifiedTravelDocuments_recordLocator_segments_segmentKey_passengers_passengerKey_delete
    intent: Delete a passenger's verified travel documents
    question: How do I remove all verified travel documents from a passenger?
  - id: dcs_v1_verifiedTravelDocuments_recordLocator_segments_segmentKey_passengers_passengerKey_documents_documentKey_post
    intent: Verify a travel document for a passenger
    question: How do I verify a specific travel document for a passenger?
  phrasing_ops: 4
  slug: tui-group-verifiedtraveldocuments-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The voucherIssuance API from TUI Group — 3 operation(s) for voucherissuance.
  name: TUI Group Voucher Issuance API
  phrasing_intents:
  - id: nsk_v1_voucherIssuance_post
    intent: Issue vouchers for a passenger
    question: How do I issue vouchers for a passenger by record locator?
  - id: nsk_v2_voucherIssuance_post
    intent: Issue vouchers for a passenger (v2)
    question: Can I issue vouchers for a passenger using the v2 voucher issuance endpoint?
  - id: nsk_v1_voucherIssuance_voucherIssuanceKey_get
    intent: Get a voucher issuance
    question: How do I look up a voucher issuance by its key?
  phrasing_ops: 3
  slug: tui-group-voucherissuance-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The vouchers API from TUI Group — 11 operation(s) for vouchers.
  name: TUI Group Vouchers API
  phrasing_intents:
  - id: nsk_v2_vouchers_get
    intent: Search vouchers by market or date
    question: How do I find vouchers issued for a particular flight or date range?
  - id: nsk_v1_vouchers_voucherKey_get
    intent: Get a single voucher
    question: What are the details of one specific voucher?
  - id: nsk_v1_vouchers_voucherKey_patch
    intent: Void or reinstate a voucher
    question: How do I void a voucher that was issued by mistake?
  - id: nsk_v1_vouchers_voucherKey_owner_patch
    intent: Change a voucher's owner
    question: How do I transfer a voucher to a different passenger?
  - id: nsk_v2_vouchers_byAgent_get
    intent: List vouchers issued by an agent
    question: Which vouchers has a particular agent issued?
  - id: nsk_v1_vouchers_byDate_get
    intent: Find vouchers issued within a date range
    question: How do I find vouchers issued between two dates?
  - id: nsk_v2_vouchers_byIssuance_voucherIssuanceKey_get
    intent: List vouchers from one issuance
    question: How do I see all vouchers from a single voucher issuance?
  - id: nsk_v2_vouchers_byMarket_get
    intent: Search vouchers by flight market
    question: How do I find vouchers issued for a specific flight?
  phrasing_ops: 16
  slug: tui-group-vouchers-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The watchList API from TUI Group — 4 operation(s) for watchlist.
  name: TUI Group Watch List API
  phrasing_intents:
  - id: nsk_v1_watchList_watchListKey_persons_get
    intent: List persons on a watch list (v1)
    question: How do I list the persons on a watch list with the v1 endpoint?
  - id: nsk_v2_watchList_watchListKey_persons_get
    intent: List persons on a watch list (v2)
    question: How do I list persons on a watch list with the v2 endpoint?
  - id: nsk_v1_watchList_persons_get
    intent: List all persons across every watch list (v1)
    question: How do I get every person on every watch list at once with v1?
  - id: nsk_v1_watchList_persons_watchListPersonKey_get
    intent: Get one watch list person (v1)
    question: How do I look up a single watch list person by key with v1?
  phrasing_ops: 4
  slug: tui-group-watchlist-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Air Shopping API from TUI Group, for air shopping.
  name: TUI Group Air Shopping API
  phrasing_intents:
  - id: GETAirShoppingRQV21.3
    intent: Search flights with the v21.3 API
    question: How do I search flights with the v21.3 API?
  - id: POSTAirShoppingRQV21.3
    intent: Submit a flight search with the v21.3 API
    question: Can I send a flight search request as a POST to the v21.3 API?
  - id: GETAirShoppingRQV21.3DAPI
    intent: Search flights with the v2 DAPI
    question: How do I search flights with the v2 DAPI?
  - id: POSTAirShoppingRQV21.3DAPI
    intent: Submit a flight search with the v2 DAPI
    question: Can I send a flight search request as a POST to the v2 DAPI?
  phrasing_ops: 4
  slug: tui-group-air-shopping-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The baggage API from TUI Group, for baggage.
  name: TUI Group Baggage API
  phrasing_intents:
  - id: dcs_v1_baggage_post
    intent: Add a bag to a booking (v1)
    question: How do I add a bag to a passenger's booking using the v1 baggage endpoint?
  - id: dcs_v1_baggage_delete
    intent: Remove a bag from a booking (v1)
    question: How do I remove a bag from a passenger's booking with the v1 endpoint?
  - id: dcs_v2_baggage_post
    intent: Add a bag to a booking (v2)
    question: How do I add a bag to a booking with the v2 baggage endpoint?
  - id: dcs_v1_baggage_byLegKey_delete
    intent: Remove a bag by leg key (v1)
    question: How do I remove a bag from a booking using the leg key instead of the journey key?
  - id: dcs_v1_baggage_checkIn_put
    intent: Check in a bag (v1)
    question: How do I check in a passenger's bag with the v1 baggage endpoint?
  - id: dcs_v2_baggage_checkIn_put
    intent: Check in a bag (v2)
    question: How do I check in a bag with the v2 baggage endpoint?
  - id: dcs_v3_baggage_post
    intent: Add several bags to a booking
    question: How do I add a list of bags to a booking with the v3 endpoint?
  phrasing_ops: 7
  slug: tui-group-baggage-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The booking/payments API from TUI Group, for booking/payments.
  name: TUI Group Booking/payments API
  phrasing_intents:
  - id: nsk_v1_booking_payments_get
    intent: List payments on a booking
    question: Which payments have been made against a booking?
  - id: nsk_v5_booking_payments_post
    intent: Pay a booking with a credit card
    question: How do I pay a booking with a credit card?
  - id: nsk_v1_booking_payments_paymentKey_get
    intent: Get a booking payment
    question: What are the details of one payment on a booking?
  - id: nsk_v1_booking_payments_paymentKey_delete
    intent: Delete a booking payment
    question: How do I remove a payment from a booking?
  - id: nsk_v2_booking_payments_paymentKey_authorize_patch
    intent: Authorize a committed booking payment
    question: How do I manually authorize a payment that was committed?
  - id: nsk_v2_booking_payments_paymentKey_decline_patch
    intent: Decline a committed booking payment
    question: How do I decline a payment that was committed?
  - id: nsk_v1_booking_payments_paymentMethod_dcc_post
    intent: Get a DCC offer for a booking payment
    question: Can I get a dynamic currency conversion offer for a booking payment?
  - id: nsk_v1_booking_payments_allocations_get
    intent: List how a booking's payments are allocated
    question: How is each payment on a booking allocated to its charges?
  phrasing_ops: 67
  slug: tui-group-booking-payments-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Bookings API from TUI Group, for bookings.
  name: TUI Group Bookings API
  phrasing_intents:
  - id: nsk_v2_bookings_get
    intent: Find a New Skies booking
    question: Can I find a New Skies booking by record locator or customer number?
  - id: nsk_v1_bookings_bookingKey_history_get
    intent: Get a booking's full history
    question: Can I see every change made to a booking's itinerary?
  - id: nsk_v1_bookings_bookingKey_history_bagTagPrint_get
    intent: Get a booking's bag tag print history
    question: Has a passenger's bag tag been printed yet?
  - id: nsk_v1_bookings_bookingKey_history_bagTagPrint_post
    intent: Record a bag tag being printed
    question: How do I log that a passenger's bag tag was printed?
  - id: nsk_v1_bookings_bookingKey_history_flightMove_get
    intent: Get a booking's flight move history
    question: Has a passenger's flight been moved?
  - id: nsk_v1_bookings_bookingKey_history_holdDateChange_get
    intent: Get a booking's hold date change history
    question: Has the hold date on a booking changed?
  - id: nsk_v1_bookings_bookingKey_history_itinerarySent_get
    intent: Get a booking's itinerary sent history
    question: When was the itinerary sent to a passenger?
  - id: nsk_v1_bookings_bookingKey_history_message_get
    intent: Get a booking's message history
    question: Has a passenger received messages about their booking?
  phrasing_ops: 76
  slug: tui-group-bookings-api
- baseURL: https://prod.api.tui/flight/newskies/gonow
  baseurl_source: declared
  description: The Check In API from TUI Group, for check in.
  name: TUI Group Check In API
  phrasing_intents:
  - id: dcs_v1_checkin_post
    intent: Check in passengers on segments
    question: How do I check in a group of passengers on a booking?
  - id: dcs_v1_checkin_delete
    intent: Undo a passenger check-in
    question: How do I undo a check-in for a passenger?
  - id: dcs_v1_checkin_requirements_custom_post
    intent: Get custom check-in pages for a booking
    question: Which client app pages must a passenger visit before checking in?
  - id: dcs_v1_checkin_requirements_general_post
    intent: Get general check-in requirements for a booking
    question: What general check-in steps does a passenger need to complete?
  - id: gss_v1_checkin_requirements_security_post
    intent: Get government security check-in requirements
    question: What government security checks apply to a passenger's check-in?
  phrasing_ops: 5
  slug: tui-group-check-in-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The E Tickets API from TUI Group, for e tickets.
  name: TUI Group E Tickets API
  phrasing_intents:
  - id: nsk_v2_eTickets_eTicketNumber_get
    intent: Get an e-ticket and its details
    question: Can I pull the full details of a passenger's e-ticket by its number?
  - id: nsk_v1_eTickets_eTicketNumber_coupons_get
    intent: List coupons on an e-ticket
    question: Which coupons are attached to a passenger's e-ticket?
  - id: nsk_v1_eTickets_eTicketNumber_coupons_couponNumber_get
    intent: Get one coupon on an e-ticket
    question: Can I fetch a single coupon line from an e-ticket?
  - id: nsk_v2_eTickets_eTicketNumber_coupons_couponNumber_put
    intent: Update a coupon on an e-ticket
    question: Can I change the status of a coupon on an e-ticket?
  phrasing_ops: 4
  slug: tui-group-e-tickets-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Fare Rules API from TUI Group, for fare rules.
  name: TUI Group Fare Rules API
  phrasing_intents:
  - id: nsk_v1_fareRules_fareAvailabilityKey_get
    intent: Get fare rules for an availability key
    question: What fare rules apply to a given fare availability key?
  - id: nsk_v2_fareRules_category50_journeys_journeyKey_segments_segmentKey_post
    intent: Get Category 50 fare rules for a segment
    question: What Category 50 fare rules apply to a segment after availability?
  phrasing_ops: 2
  slug: tui-group-fare-rules-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Graph API from TUI Group, for graph.
  name: TUI Group Graph API
  phrasing_intents:
  - id: v1_graph_post
    intent: Run a GraphQL query by its full text
    question: How do I send a raw GraphQL query and variables to the v1 graph endpoint?
  - id: v2_graph_queryName_post
    intent: Run a named v2 graph query
    question: How do I invoke a v2 graph query by its name?
  - id: nsk_v1_graph_queryName_post
    intent: Run a Newsy configured graph query
    question: How do I run a graph query configured in Newsy's Resource Management?
  phrasing_ops: 3
  slug: tui-group-graph-api
- baseURL: https://prod.api.tui/cruises/ship
  baseurl_source: declared
  description: The Graph QL API from TUI Group, for graph ql.
  name: TUI Group Graph QL API
  phrasing_intents:
  - id: postGraphql
    intent: Query ship cabin and deck data
    question: What cabin types and deck plans are available on a ship?
  phrasing_ops: 1
  slug: tui-group-graph-ql-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Health API from TUI Group, for health.
  name: TUI Group Health API
  phrasing_intents:
  - id: v1_health_get
    intent: Check the environment health status
    question: Is the current environment up and responding?
  - id: v2_health_get
    intent: Ping the server to see if it responds
    question: Is the server responding at all?
  - id: v3_health_get
    intent: Run a full health check
    question: Does the full health check pass, and what status does it return?
  phrasing_ops: 3
  slug: tui-group-health-api
- baseURL: https://prod.api.tui/sales/pip-package/live-search/v1-beta
  baseurl_source: declared
  description: The Live Search Packages (Beta) API from TUI Group, for live search packages (beta).
  name: TUI Group Live Search Packages (Beta) API
  phrasing_intents:
  - id: GetLocations
    intent: List package destinations for a market
    question: Which package destinations are available in a given market?
  - id: GetLiveSearch
    intent: Search for packages at the live endpoint
    question: How do I search for vacation packages at the live endpoint for my agent code?
  - id: GetAccommodations
    intent: List package accommodations for a market
    question: Which accommodations are available for package search in a market?
  - id: GetLocations
    intent: List package destinations for a market (legacy)
    question: Which package destinations does the older live search packages endpoint list?
  - id: GetLiveSearch
    intent: Get packages from the live-search path
    question: What packages are available using the live-search packages path?
  phrasing_ops: 5
  slug: tui-group-live-search-packages-beta-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Order Change API from TUI Group, for order change.
  name: TUI Group Order Change API
  phrasing_intents:
  - id: OrderChangeRQ
    intent: Request an order change over v21.3
    question: How do I request a change to a passenger's booking through the v21.3 API?
  - id: POSTOrderChangeRQV21.3DAPI
    intent: Request an order change over v2
    question: How do I request a change to a booking using the v2 endpoint?
  phrasing_ops: 2
  slug: tui-group-order-change-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Organization Groups API from TUI Group, for organization groups.
  name: TUI Group Organization Groups API
  phrasing_intents:
  - id: nsk_v1_organizationGroups_organizationGroupCode_post
    intent: Create an organization group
    question: How do I create a new organization group?
  - id: nsk_v1_organizationGroups_organizationGroupCode_put
    intent: Rename an organization group
    question: How do I rename an organization group?
  - id: nsk_v1_organizationGroups_organizationGroupCode_delete
    intent: Delete an organization group
    question: How do I delete an organization group?
  - id: nsk_v1_organizationGroups_organizationGroupCode_organizations_put
    intent: Clear all organizations from a group
    question: How do I empty an organization group of all its organizations?
  - id: nsk_v1_organizationGroups_organizationGroupCode_organizations_organizationCode_put
    intent: Remove one organization from a group
    question: How do I take a single organization out of a group?
  phrasing_ops: 5
  slug: tui-group-organization-groups-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Seat Maps API from TUI Group, for seat maps.
  name: TUI Group Seat Maps API
  phrasing_intents:
  - id: nsk_v4_seatmaps_journeyKey_get
    intent: Get seat maps for a journey
    question: What seat maps are available for a journey?
  - id: nsk_v1_seatmaps_legKey_get
    intent: Get seat maps for a leg
    question: What seats are available on a flight leg?
  phrasing_ops: 2
  slug: tui-group-seat-maps-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Settings API from TUI Group, for settings.
  name: TUI Group Settings API
  phrasing_intents:
  - id: nsk_v1_settings_booking_get
    intent: Get the general booking settings
    question: What general settings apply to booking for my role?
  - id: nsk_v1_settings_booking_checkin_get
    intent: Get the check-in settings
    question: What check-in settings are configured for my role?
  - id: nsk_v1_settings_booking_contact_get
    intent: Get the contact settings
    question: What contact settings are configured for my role?
  - id: nsk_v1_settings_booking_customerAccount_get
    intent: Get role-based customer account settings
    question: What customer account settings apply to my role?
  - id: nsk_v1_settings_booking_fee_get
    intent: Get the fee settings
    question: What fee settings are configured for my role?
  - id: nsk_v1_settings_booking_flightSearch_get
    intent: Get the flight search settings
    question: What flight search settings are configured for my role?
  - id: nsk_v1_settings_booking_flightSearch_post
    intent: Create flight search settings for a role
    question: How do I set the flight search preferences for a staff role?
  - id: nsk_v1_settings_booking_flightSearch_put
    intent: Replace the flight search settings
    question: How do I set the maximum number of connecting flights allowed?
  phrasing_ops: 47
  slug: tui-group-settings-api
- baseURL: https://prod.api.tui/flight/newskies/rest
  baseurl_source: declared
  description: The Token API from TUI Group, for token.
  name: TUI Group Token API
  phrasing_intents:
  - id: v1_token_post
    intent: Create a general access token
    question: How do I get a general access token for the API?
  - id: v1_token_put
    intent: Keep the active token alive
    question: How do I keep my current token from expiring?
  - id: v1_token_delete
    intent: Abandon the active token
    question: How do I abandon my active session token?
  - id: auth_v1_token_get
    intent: Get short-lived JWT token info
    question: What does my short-lived JWT contain?
  - id: auth_v1_token_put
    intent: Update a short-lived JWT
    question: How do I change the culture on my short-lived JWT?
  - id: nsk_v1_token_get
    intent: Get the current token info
    question: What does my current NSK token contain?
  - id: nsk_v1_token_delete
    intent: End the active newskies token
    question: How do I abandon my current NewsKies token?
  - id: nsk_v2_token_post
    intent: Create an NSK v2 general access token
    question: How do I create an NSK v2 general access token?
  phrasing_ops: 20
  slug: tui-group-token-api
artifact_total: 321
asyncapis:
- description: ''
  name: Tui Group Webhooks
  slug: tui-group-webhooks
collections:
- collection_type: open
  name: TravelMessage.v31
  slug: open-tui-group-tui-b2bota-g7-travelmessage
- collection_type: open
  name: CheckInHandler Service API
  slug: open-tui-group-tui-checkinhandler-service-api
- collection_type: open
  name: TUI Cruise Booking APIs
  slug: open-tui-group-tui-cruise-booking-apis
- collection_type: open
  name: Cruise Cabin Availability
  slug: open-tui-group-tui-cruise-cabin-availability
- collection_type: open
  name: TUI Cruise Price and Availability.
  slug: open-tui-group-tui-cruise-price-and-availability
- collection_type: open
  name: NSKCC Availability Search API
  slug: open-tui-group-tui-flight-availability-search-api
- collection_type: open
  name: flight-ndc-gateway-navitaire
  slug: open-tui-group-tui-flight-ndc-gateway
- collection_type: open
  name: HolidayOffersController API
  slug: open-tui-group-tui-holiday-offers-controller-api
- collection_type: open
  name: Meta Partner Package Live Search
  slug: open-tui-group-tui-meta-partner-package-live-search
- collection_type: open
  name: Meta Partner Packages & Flights
  slug: open-tui-group-tui-meta-partner-packages-flights
- collection_type: open
  name: Meta-Search-Generic API
  slug: open-tui-group-tui-meta-search-generic-api
- collection_type: open
  name: NewSkies-Digital-Api
  slug: open-tui-group-tui-newskies-digital-api
- collection_type: open
  name: NewSkies-GoNow-Api
  slug: open-tui-group-tui-newskies-gonow-api
- collection_type: open
  name: NewSkies Payment API
  slug: open-tui-group-tui-newskies-payment-api
- collection_type: open
  name: TUI NewSkies PriceFile Api
  slug: open-tui-group-tui-newskies-pricefile-api
- collection_type: open
  name: OTA Content API
  slug: open-tui-group-tui-ota-content-api
- collection_type: open
  name: Partner Content API
  slug: open-tui-group-tui-partner-content-api
- collection_type: open
  name: WallDy API
  slug: open-tui-group-tui-search-walldy-api
- collection_type: open
  name: Ship Content API
  slug: open-tui-group-tui-ship-content-api
- collection_type: open
  name: Supply
  slug: open-tui-group-tui-supply
common:
- group: design
  href: https://artifacts.apis.io/tui-group/rules/tui-group-rules.yml
  title: ''
  type: Spectral
  url: rules/tui-group-rules.yml
- group: design
  href: https://artifacts.apis.io/tui-group/json-ld/tui-group-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tui-group-context.jsonld
- group: design
  href: https://artifacts.apis.io/tui-group/vocabulary/tui-group-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tui-group-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tui-group/asyncapi/tui-group-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tui-group-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/tui-group/lifecycle/tui-group-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tui-group-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/tui-group/hosts/tui-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tui-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/tui-group/vendors/tui-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tui-group-vendors.yml
- group: build
  href: https://artifacts.apis.io/tui-group/packages/tui-group-packages.yml
  title: ''
  type: SDKs
  url: packages/tui-group-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.tuigroup.com/en/about-us/management
- group: company
  title: ''
  type: Blog
  url: https://www.tuigroup.com/en/Newsroom
- group: other
  href: https://artifacts.apis.io/tui-group/capabilities/tui-group-capability-edges.yml
  title: TUI Group Business Capability Map
  type: CapabilityMap
  url: capabilities/tui-group-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-newskies-digital-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-newskies-digital-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-newskies-gonow-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-newskies-gonow-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-newskies-payment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-newskies-payment-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-flight-availability-search-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-flight-availability-search-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-newskies-pricefile-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-newskies-pricefile-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-checkinhandler-service-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-checkinhandler-service-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-flight-ota-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-flight-ota-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-ota-content-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-ota-content-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-search-walldy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-search-walldy-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-holiday-offers-controller-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-holiday-offers-controller-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-meta-search-generic-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-meta-search-generic-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-partner-content-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-partner-content-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tui-group/overlays/tui-group-tui-ship-content-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tui-group-tui-ship-content-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tui-group/mcp/tui-group-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tui-group-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tui-group/agentic-access/tui-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tui-group-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tui-group/security/tui-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tui-group-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://vdp.tui.com/p/Policy
- group: auth
  href: https://artifacts.apis.io/tui-group/security/tui-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tui-group-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tui-group/scopes/tui-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tui-group-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tui-group/authentication/tui-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tui-group-authentication.yml
- group: design
  href: https://artifacts.apis.io/tui-group/conventions/tui-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tui-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/tui-group/errors/tui-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tui-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tui-group/lifecycle/tui-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tui-group-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tui-group/conformance/tui-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tui-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/tui-group/data-model/tui-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tui-group-data-model.yml
- group: start
  href: https://artifacts.apis.io/tui-group/sandbox/tui-group-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tui-group-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/tui-group/rate-limits/tui-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tui-group-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/tui-group/well-known/tui-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tui-group-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tui-group/well-known/tui-group-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tui-group-security.txt
- group: agent
  href: https://artifacts.apis.io/tui-group/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tui-group/llms/tui-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tui-group-llms.txt
- group: build
  href: https://artifacts.apis.io/tui-group/packages/tui-group-packages.yml
  title: ''
  type: Packages
  url: packages/tui-group-packages.yml
- group: design
  href: https://artifacts.apis.io/tui-group/components/tui-group-components.yml
  title: ''
  type: Components
  url: components/tui-group-components.yml
- group: build
  title: ''
  type: Postman
  url: https://developer.tui/api-catalog/flight-ndc-gateway-navitaire/postman-collection
- group: docs
  href: https://artifacts.apis.io/tui-group/schemas/tui-b2bota-g7-travelmessage-v31.xsd
  title: ''
  type: XMLSchema
  url: schemas/tui-b2bota-g7-travelmessage-v31.xsd
- group: company
  title: ''
  type: Website
  url: https://www.tuigroup.com/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tui/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tui/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.tui/api-catalog
- group: start
  title: ''
  type: SignUp
  url: https://signup.developer.tui
- group: auth
  title: ''
  type: Authentication
  url: https://developer.tui/docs/general/oauth2
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.tui/docs/getting-started_technical-integration
- group: other
  title: ''
  type: Environments
  url: https://developer.tui/docs/getting-started_environments
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.tui/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://developer.tui/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.tui/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.tui/privacy-policy
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://vdp.tui.com/p/Policy
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.tui.com/.well-known/security.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tuigroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tuigroup/
- group: other
  title: ''
  type: Email
  url: mailto:apiplatform@tui.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.tuigroup.com/en/investors
- group: other
  href: https://artifacts.apis.io/tui-group/privacy/tui-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tui-group-privacy-policy.yml
created: '2026-07-28'
description: 'TUI Group is the world''s largest integrated leisure tourism business — a vertically integrated tour operator that owns the hotels, the cruise ships, the airlines and the retail brands it sells through, serving 34.7 million customers a year across tour operators in 18 countries. The United Kingdom is its largest single source market: TUI UK & Ireland and the UK-registered carrier TUI Airways sit at the centre of the group, alongside Marella Cruises, TUI Musement and the TUI Blue, Robinson and TUI Magic Life hotel brands. The group is domiciled in Hannover, Germany and listed on the Frankfurt MDAX, having ended its London primary listing in 2023. TUI sits at the supply end of the travel distribution chain rather than the intermediation end — it is the principal that creates package holidays, not a GDS or a channel manager — and it distributes chiefly through its own retail estate and websites, supplemented by B2B feeds to travel agents, OTAs and metasearch partners. On the API
  front TUI runs a real, publicly readable developer portal at developer.tui fronted by Apigee X, with 21 documented API products covering flight shopping and booking, departure control, packages, accommodation content, cruise and metasearch distribution. The documentation is genuinely open — base URLs, endpoints, auth flows, quota tiers, downloadable Postman collections and a public OpenAPI 3.0 document for every one of the 21 products (1,261 operations in total, served from the portal''s Swagger UI) are all published without a login — but the runtime is not: every API product requires a partner-manager approval, most airline APIs additionally require a Navitaire New Skies agent profile and a production IP whitelist, and the TUI fly OTA API states plainly that step one is to conclude a contract. There is no self-serve key, no published developer terms of use (the portal''s terms page is still unfilled lorem-ipsum placeholder text), no idempotency contract on any booking or payment operation,
  no status page, no event or webhook surface, and no documented bulk-export or data-portability operation for a departing partner.'
image: https://cdn.sanity.io/images/b6xulh2p/production/450ff79041156e8d2ab60e8395d6b29f16910fc8-1920x1270.jpg?max-w=1080&q=75
json_schemas:
- name: AccommodationResponseModel
  property_count: 2
  slug: tui-group-accommodation-response-model
- name: AccountExpirationUpdateRequest
  property_count: 2
  slug: tui-group-account-expiration-update-request
- name: AccountForgotPasswordRequest
  property_count: 3
  slug: tui-group-account-forgot-password-request
- name: AccountPasswordChallengeRequest
  property_count: 4
  slug: tui-group-account-password-challenge-request
- name: AccountPasswordChallengeResetRequest
  property_count: 4
  slug: tui-group-account-password-challenge-reset-request
- name: AccountPasswordChallengeVerifyRequest
  property_count: 3
  slug: tui-group-account-password-challenge-verify-request
- name: AdHocMoveJourneyRequest
  property_count: 8
  slug: tui-group-ad-hoc-move-journey-request
- name: AddBaggageRequest
  property_count: 7
  slug: tui-group-add-baggage-request
- name: AddNewsRequest
  property_count: 11
  slug: tui-group-add-news-request
- name: ApiFlightsOnly
  property_count: 6
  slug: tui-group-api-flights-only
- name: ApiPackages
  property_count: 4
  slug: tui-group-api-packages
- name: ApisQueueRequest
  property_count: 6
  slug: tui-group-apis-queue-request
- name: ApplyOrganizationCreditRequest
  property_count: 6
  slug: tui-group-apply-organization-credit-request
- name: AssignTailNumberRequest
  property_count: 3
  slug: tui-group-assign-tail-number-request
- name: AutoAssignRequest
  property_count: 8
  slug: tui-group-auto-assign-request
- name: AutoAssignRequestv2
  property_count: 9
  slug: tui-group-auto-assign-requestv2
- name: AutoAssignSeatFeeQuoteRequest
  property_count: 7
  slug: tui-group-auto-assign-seat-fee-quote-request
- name: AvailabilityRequestv3
  property_count: 8
  slug: tui-group-availability-requestv3
- name: AvailabilitySimpleRequestv2
  property_count: 13
  slug: tui-group-availability-simple-requestv2
- name: AvailabilityWithSsrRequest
  property_count: 11
  slug: tui-group-availability-with-ssr-request
- name: AvailabilityWrapper
  property_count: 3
  slug: tui-group-availability-wrapper
- name: BagTagPrintHistoryRequest
  property_count: 5
  slug: tui-group-bag-tag-print-history-request
- name: BaggageAddRequestV3
  property_count: 5
  slug: tui-group-baggage-add-request-v3
- name: BoardPassengerBaseRequest
  property_count: 2
  slug: tui-group-board-passenger-base-request
- name: BoardingPassFilterRequest
  property_count: 4
  slug: tui-group-boarding-pass-filter-request
- name: BoardingPassPassengerFilterRequest
  property_count: 3
  slug: tui-group-boarding-pass-passenger-filter-request
- name: BookingPointOfSaleEditRequest
  property_count: 6
  slug: tui-group-booking-point-of-sale-edit-request
- name: BundleAvailabilityRequest
  property_count: 7
  slug: tui-group-bundle-availability-request
- name: CabinAvailabilityRequest
  property_count: 4
  slug: tui-group-cabin-availability-request
- name: CabinAvailabilityResponse
  property_count: 2
  slug: tui-group-cabin-availability-response
- name: CancelJourneyRequest
  property_count: 4
  slug: tui-group-cancel-journey-request
- name: CheckInValidation
  property_count: 3
  slug: tui-group-check-in-validation
- name: CheckinPassengersRequest
  property_count: 4
  slug: tui-group-checkin-passengers-request
- name: CheckinPassengersRequestv3
  property_count: 3
  slug: tui-group-checkin-passengers-requestv3
- name: ClassModifyBaseRequest
  property_count: 4
  slug: tui-group-class-modify-base-request
- name: CommitRequestv2
  property_count: 7
  slug: tui-group-commit-requestv2
- name: ConfirmHolidayRequest
  property_count: 1
  slug: tui-group-confirm-holiday-request
- name: ConfirmHolidayResponse
  property_count: 1
  slug: tui-group-confirm-holiday-response
- name: ContactRequest
  property_count: 10
  slug: tui-group-contact-request
- name: Contact
  property_count: 11
  slug: tui-group-contact
- name: ContentResponse
  property_count: 9
  slug: tui-group-content-response
- name: Cruise alternate cabin and board offers
  property_count: 6
  slug: tui-group-cruise-alternate-cabin-and-board-offers
- name: CruiseFlightVariantRequest
  property_count: 3
  slug: tui-group-cruise-flight-variant-request
- name: Cruise flight variants
  property_count: 1
  slug: tui-group-cruise-flight-variants
- name: CruiseHolidays
  property_count: 6
  slug: tui-group-cruise-holidays
- name: CruiseOffers
  property_count: 8
  slug: tui-group-cruise-offers
- name: CruiseStayOfferRequest
  property_count: 2
  slug: tui-group-cruise-stay-offer-request
- name: CruiseStayUpsellOfferRequest
  property_count: 3
  slug: tui-group-cruise-stay-upsell-offer-request
- name: Add a stay data for the selected cruise
  property_count: 2
  slug: tui-group-cruise-stay-upsell-offer-response
- name: Stay variants for the selected cruise
  property_count: 5
  slug: tui-group-cruise-stay-variants
- name: CruiseUniqueRequest
  property_count: 2
  slug: tui-group-cruise-unique-request
- name: DeltaMapperOfContactBase
  property_count: 9
  slug: tui-group-delta-mapper-of-contact-base
- name: DeltaMapperOfInventoryClassEditRequest
  property_count: 6
  slug: tui-group-delta-mapper-of-inventory-class-edit-request
- name: DeltaMapperOfPassengerAddressEditRequestv2
  property_count: 12
  slug: tui-group-delta-mapper-of-passenger-address-edit-requestv2
- name: DeltaMapperOfPassengerBase
  property_count: 5
  slug: tui-group-delta-mapper-of-passenger-base
- name: DeltaMapperOfTravelDocumentEditRequest
  property_count: 11
  slug: tui-group-delta-mapper-of-travel-document-edit-request
- name: DisruptionMoveRequest
  property_count: 9
  slug: tui-group-disruption-move-request
- name: DivideRequestv2
  property_count: 9
  slug: tui-group-divide-requestv2
- name: EnvironmentHealth
  property_count: 5
  slug: tui-group-environment-health
- name: EquipmentSwapRequest
  property_count: 11
  slug: tui-group-equipment-swap-request
- name: GenericTeletypeMessageRequest
  property_count: 3
  slug: tui-group-generic-teletype-message-request
- name: GraphQlQuery
  property_count: 4
  slug: tui-group-graph-ql-query
- name: GraphQlQueryv2
  property_count: 3
  slug: tui-group-graph-ql-queryv2
- name: HotelAvailabilityRequest
  property_count: 9
  slug: tui-group-hotel-availability-request
- name: HotelAvailabilityResponse
  property_count: 8
  slug: tui-group-hotel-availability-response
- name: HotelInventoryResponse
  property_count: 3
  slug: tui-group-hotel-inventory-response
- name: IATA_AirlineProfileRQ
  property_count: 5
  slug: tui-group-iata-airline-profile-rq
- name: IATA_AirlineProfileRS
  property_count: 3
  slug: tui-group-iata-airline-profile-rs
- name: IJsonResponseOfAddNewsResponse
  property_count: 3
  slug: tui-group-ijson-response-of-add-news-response
- name: IJsonResponseOfAddOnAllowedPayments
  property_count: 3
  slug: tui-group-ijson-response-of-add-on-allowed-payments
- name: IJsonResponseOfAncillaryPricingOptionsContext
  property_count: 3
  slug: tui-group-ijson-response-of-ancillary-pricing-options-context
- name: IJsonResponseOfApiConfiguration
  property_count: 3
  slug: tui-group-ijson-response-of-api-configuration
- name: IJsonResponseOfAssignTailNumbersResponse
  property_count: 3
  slug: tui-group-ijson-response-of-assign-tail-numbers-response
- name: IJsonResponseOfAvailabilityWithSsrResponse
  property_count: 3
  slug: tui-group-ijson-response-of-availability-with-ssr-response
- name: IJsonResponseOfBgrCommandsResponse
  property_count: 3
  slug: tui-group-ijson-response-of-bgr-commands-response
- name: IJsonResponseOfBoardPassengerResponsev2
  property_count: 3
  slug: tui-group-ijson-response-of-board-passenger-responsev2
- name: IJsonResponseOfBoardingPassesCollectionv2
  property_count: 3
  slug: tui-group-ijson-response-of-boarding-passes-collectionv2
- name: IJsonResponseOfBoardingPassesM2D
  property_count: 3
  slug: tui-group-ijson-response-of-boarding-passes-m2-d
- name: IJsonResponseOfBoardingPassesS2D
  property_count: 3
  slug: tui-group-ijson-response-of-boarding-passes-s2-d
- name: IJsonResponseOfBooking
  property_count: 3
  slug: tui-group-ijson-response-of-booking
- name: IJsonResponseOfBundleApplicationDetails
  property_count: 3
  slug: tui-group-ijson-response-of-bundle-application-details
- name: IJsonResponseOfBundleSetDetails
  property_count: 3
  slug: tui-group-ijson-response-of-bundle-set-details
- name: IJsonResponseOfCheckinRequirements
  property_count: 3
  slug: tui-group-ijson-response-of-checkin-requirements
- name: IJsonResponseOfCheckinRequirementsv2
  property_count: 3
  slug: tui-group-ijson-response-of-checkin-requirementsv2
- name: IJsonResponseOfContact
  property_count: 3
  slug: tui-group-ijson-response-of-contact
- name: IJsonResponseOfCurrencyConversion
  property_count: 3
  slug: tui-group-ijson-response-of-currency-conversion
- name: IJsonResponseOfDeviceManagerInfo
  property_count: 3
  slug: tui-group-ijson-response-of-device-manager-info
- name: IJsonResponseOfDictionaryOfStringAndListOfInventoryLegSSRLid
  property_count: 3
  slug: tui-group-ijson-response-of-dictionary-of-string-and-list-of-inventory-leg-ssrlid
- name: IJsonResponseOfDisruptionCombinedJourney
  property_count: 3
  slug: tui-group-ijson-response-of-disruption-combined-journey
- name: IJsonResponseOfDisruptionMoveResponse
  property_count: 3
  slug: tui-group-ijson-response-of-disruption-move-response
- name: IJsonResponseOfEnvironmentHealth
  property_count: 3
  slug: tui-group-ijson-response-of-environment-health
- name: IJsonResponseOfHoldDateChangeHistoryResponse
  property_count: 3
  slug: tui-group-ijson-response-of-hold-date-change-history-response
- name: IJsonResponseOfIDictionaryOfCharAndContact
  property_count: 3
  slug: tui-group-ijson-response-of-idictionary-of-char-and-contact
- name: IJsonResponseOfIDictionaryOfStringAndAddOnAllowedPayments
  property_count: 3
  slug: tui-group-ijson-response-of-idictionary-of-string-and-add-on-allowed-payments
- name: IJsonResponseOfIDictionaryOfStringAndIDictionaryOfStringAndIListOfOperationBag
  property_count: 3
  slug: tui-group-ijson-response-of-idictionary-of-string-and-idictionary-of-string-and-ilist-of-operation-bag
- name: IJsonResponseOfIDictionaryOfStringAndIListOfCheckinPassengerLiftStatus
  property_count: 3
  slug: tui-group-ijson-response-of-idictionary-of-string-and-ilist-of-checkin-passenger-lift-status
- name: IJsonResponseOfIDictionaryOfStringAndIListOfPassengerSeatFee
  property_count: 3
  slug: tui-group-ijson-response-of-idictionary-of-string-and-ilist-of-passenger-seat-fee
- name: IJsonResponseOfIDictionaryOfStringAndListOfManifestLightPassengerGovernmentSecurityInfo
  property_count: 3
  slug: tui-group-ijson-response-of-idictionary-of-string-and-list-of-manifest-light-passenger-government-security-info
- name: IJsonResponseOfIDictionaryOfStringAndManifestBookings
  property_count: 3
  slug: tui-group-ijson-response-of-idictionary-of-string-and-manifest-bookings
- name: IJsonResponseOfIListOfBagTagPrintHistory
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-bag-tag-print-history
- name: IJsonResponseOfIListOfBagTagPrinter
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-bag-tag-printer
- name: IJsonResponseOfIListOfBoardAllPassengerResponsev2
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-board-all-passenger-responsev2
- name: IJsonResponseOfIListOfBookingMessageHistory
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-booking-message-history
- name: IJsonResponseOfIListOfBookingNotificationHistory
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-booking-notification-history
- name: IJsonResponseOfIListOfBundleApplication
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-bundle-application
- name: IJsonResponseOfIListOfClassAvailability
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-class-availability
- name: IJsonResponseOfIListOfEquipmentSwapPassenger
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-equipment-swap-passenger
- name: IJsonResponseOfIListOfInventoryRouteClass
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-inventory-route-class
- name: IJsonResponseOfIListOfManifestBySegment
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-manifest-by-segment
- name: IJsonResponseOfIListOfPassengerSeatAssignment
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-passenger-seat-assignment
- name: IJsonResponseOfIListOfPhoneNumber
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-phone-number
- name: IJsonResponseOfIListOfSeatMapAvailability
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-seat-map-availability
- name: IJsonResponseOfIListOfTransaction
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-transaction
- name: IJsonResponseOfIListOfTripInformationResponsev2
  property_count: 3
  slug: tui-group-ijson-response-of-ilist-of-trip-information-responsev2
- name: IJsonResponseOfInventoryLegClass
  property_count: 3
  slug: tui-group-ijson-response-of-inventory-leg-class
- name: IJsonResponseOfListOfDisruptionFinalDestinationJourney
  property_count: 3
  slug: tui-group-ijson-response-of-list-of-disruption-final-destination-journey
- name: IJsonResponseOfListOfDisruptionFromLeg
  property_count: 3
  slug: tui-group-ijson-response-of-list-of-disruption-from-leg
- name: IJsonResponseOfListOfDisruptionToJourney
  property_count: 3
  slug: tui-group-ijson-response-of-list-of-disruption-to-journey
- name: IJsonResponseOfListOfLegCloseSecurityRequirement
  property_count: 3
  slug: tui-group-ijson-response-of-list-of-leg-close-security-requirement
- name: IJsonResponseOfListOfLegInfo
  property_count: 3
  slug: tui-group-ijson-response-of-list-of-leg-info
- name: IJsonResponseOfListOfLeg
  property_count: 3
  slug: tui-group-ijson-response-of-list-of-leg
- name: IJsonResponseOfMessageResponse
  property_count: 3
  slug: tui-group-ijson-response-of-message-response
- name: IJsonResponseOfMessagesSearchResponse
  property_count: 3
  slug: tui-group-ijson-response-of-messages-search-response
- name: IJsonResponseOfObject
  property_count: 3
  slug: tui-group-ijson-response-of-object
- name: IJsonResponseOfOneTimeTravelNotification
  property_count: 3
  slug: tui-group-ijson-response-of-one-time-travel-notification
- name: IJsonResponseOfOneTimeTravelNotificationv2
  property_count: 3
  slug: tui-group-ijson-response-of-one-time-travel-notificationv2
- name: IJsonResponseOfOperationsInfo
  property_count: 3
  slug: tui-group-ijson-response-of-operations-info
- name: IJsonResponseOfPagedFindNewsResponse
  property_count: 3
  slug: tui-group-ijson-response-of-paged-find-news-response
- name: IJsonResponseOfPagedTransactionResponse
  property_count: 3
  slug: tui-group-ijson-response-of-paged-transaction-response
- name: IJsonResponseOfPassengerSegment
  property_count: 3
  slug: tui-group-ijson-response-of-passenger-segment
- name: IJsonResponseOfString
  property_count: 3
  slug: tui-group-ijson-response-of-string
- name: IJsonResponse
  property_count: 3
  slug: tui-group-ijson-response
- name: InventoryLegEditv2Request
  property_count: 5
  slug: tui-group-inventory-leg-editv2-request
- name: ItineraryQuoteRequest
  property_count: 9
  slug: tui-group-itinerary-quote-request
- name: LocationResponseModel
  property_count: 2
  slug: tui-group-location-response-model
- name: LogRequest
  property_count: 7
  slug: tui-group-log-request
- name: LowFareAvailabilityRequest
  property_count: 7
  slug: tui-group-low-fare-availability-request
- name: LowFareAvailabilitySearchSimpleRequest
  property_count: 10
  slug: tui-group-low-fare-availability-search-simple-request
- name: MccPaymentMethodRequest
  property_count: 8
  slug: tui-group-mcc-payment-method-request
- name: MessageBase
  property_count: 3
  slug: tui-group-message-base
- name: MoveJourneyRequest
  property_count: 9
  slug: tui-group-move-journey-request
- name: MoveJourneyRequestv2
  property_count: 7
  slug: tui-group-move-journey-requestv2
- name: Navitaire.Ndc.Selling.Application.IataMessageHandlers.v213.IataMessages.IATA_OfferPriceRQ
  property_count: 5
  slug: tui-group-navitaire-ndc-selling-application-iata-message-handlers-v213-iata-messages-iata-offer-price-rq
- name: Navitaire.Ndc.Selling.Application.IataMessageHandlers.v213.IataMessages.IATA_OfferPriceRS
  property_count: 3
  slug: tui-group-navitaire-ndc-selling-application-iata-message-handlers-v213-iata-messages-iata-offer-price-rs
- name: Navitaire.Ndc.Selling.Application.IataMessageHandlers.v213.IataMessages.IATA_OrderCreateRQ
  property_count: 6
  slug: tui-group-navitaire-ndc-selling-application-iata-message-handlers-v213-iata-messages-iata-order-create-rq
- name: Newtonsoft.Json.Linq.JToken
  property_count: 0
  slug: tui-group-newtonsoft-json-linq-jtoken
- name: OfferRequest
  property_count: 21
  slug: tui-group-offer-request
- name: OneTimeNotificationCreateRequest
  property_count: 6
  slug: tui-group-one-time-notification-create-request
- name: OrderPaymentBase
  property_count: 11
  slug: tui-group-order-payment-base
- name: OrganizationRefundRequest
  property_count: 7
  slug: tui-group-organization-refund-request
- name: PassengerAddressCreateRequest
  property_count: 14
  slug: tui-group-passenger-address-create-request
- name: PassengerBagEditRequest
  property_count: 10
  slug: tui-group-passenger-bag-edit-request
- name: PassengerBagRequest
  property_count: 6
  slug: tui-group-passenger-bag-request
- name: PassengerInfantCreateRequest
  property_count: 7
  slug: tui-group-passenger-infant-create-request
- name: PassengerManualBagRequest
  property_count: 7
  slug: tui-group-passenger-manual-bag-request
- name: PassengerSsrKey
  property_count: 5
  slug: tui-group-passenger-ssr-key
- name: PaymentMethodRequest
  property_count: 7
  slug: tui-group-payment-method-request
- name: PaymentRefundRequest
  property_count: 7
  slug: tui-group-payment-refund-request
- name: PaymentReversalRequest
  property_count: 7
  slug: tui-group-payment-reversal-request
- name: PriceRequest
  property_count: 4
  slug: tui-group-price-request
- name: RecordLocatorResponse
  property_count: 1
  slug: tui-group-record-locator-response
- name: RemoveBaggageByLegKeyRequest
  property_count: 4
  slug: tui-group-remove-baggage-by-leg-key-request
- name: RemoveBaggageRequest
  property_count: 4
  slug: tui-group-remove-baggage-request
- name: ResellSsrRequest
  property_count: 4
  slug: tui-group-resell-ssr-request
- name: ScannedDocumentRequest
  property_count: 3
  slug: tui-group-scanned-document-request
- name: SearchOfferRequest
  property_count: 14
  slug: tui-group-search-offer-request
- name: SearchOfferResponse
  property_count: 2
  slug: tui-group-search-offer-response
- name: SingleSsrByKeyRequestv2
  property_count: 6
  slug: tui-group-single-ssr-by-key-requestv2
- name: SsrAvailabilityRequestv2
  property_count: 5
  slug: tui-group-ssr-availability-requestv2
- name: SsrAvailabilityRequestv3
  property_count: 5
  slug: tui-group-ssr-availability-requestv3
- name: SsrsRequest
  property_count: 4
  slug: tui-group-ssrs-request
- name: TicketRequest
  property_count: 4
  slug: tui-group-ticket-request
- name: TravelDocumentCreateRequest
  property_count: 13
  slug: tui-group-travel-document-create-request
- name: TravelDocumentEditRequest
  property_count: 11
  slug: tui-group-travel-document-edit-request
jsonld:
- class_count: 120
  name: Tui Group Context
  property_count: 449
  slug: tui-group-context
layout: provider
modified: '2026-10-06'
name: TUI Group
nav: Providers
network: true
overview: 'TUI Group publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 113 APIs, including Account API, Airline Profile API, APIS Message API, and 110 more. Tagged areas include Travel, United Kingdom, Aviation, Airlines, and Tour Operator.


  The TUI Group catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TUI Group''s developer surface includes engineering blog, authentication, sandbox, documentation, API reference, signup flow, getting-started guide, and 58 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 6
  name: TUI Group Rate Limits
  slug: tui-group-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: TUI Group API Rules
  rule_count: 68
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 22
  slug: tui-group-rules
scopes:
- name: TUI Group Scopes
  scope_count: 1
  slug: tui-group-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.06
  coverage:
    artifact_dirs: 40
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 26.6
    contract_governance: 35.6
    contract_quality: 70.6
    developer_ergonomics: 76.2
    discoverability: 91.1
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 113
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/tui-group/tui-group-2026-08-17T082459.png
security:
- kind: authentication
  name: TUI Group Authentication
  slug: tui-group-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: TUI Group Domain Security
  slug: tui-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TUI Group Vulnerability Disclosure
  slug: tui-group-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: authenticate-against-the-tui-api-gateway
  slug: tui-group-authenticate-apigee
  url: https://artifacts.apis.io/tui-group/skills/tui-group-authenticate-apigee.md
- name: book-a-tui-package-over-anvr-g7-travelmessage-3-1
  slug: tui-group-g7-travelmessage-booking
  url: https://artifacts.apis.io/tui-group/skills/tui-group-g7-travelmessage-booking.md
- name: shop-and-order-tui-fly-flights-over-ndc-21-3
  slug: tui-group-ndc-shop-and-order
  url: https://artifacts.apis.io/tui-group/skills/tui-group-ndc-shop-and-order.md
- name: search-and-book-a-tui-cruise-for-an-ota-partner
  slug: tui-group-search-and-book-cruise
  url: https://artifacts.apis.io/tui-group/skills/tui-group-search-and-book-cruise.md
- name: search-tui-package-holidays-and-flights
  slug: tui-group-search-package-holidays
  url: https://artifacts.apis.io/tui-group/skills/tui-group-search-package-holidays.md
slug: tui-group
tags:
- Travel
- United Kingdom
- Aviation
- Airlines
- Tour Operator
- Distribution
- NDC
- Hospitality
- Hotels
- Cruise
- Booking
- Packages
- Metasearch
website: https://www.tuigroup.com/en
---
