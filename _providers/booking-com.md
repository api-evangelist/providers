---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - x-api-posture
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
    agent_skills: partial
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 0
  name: Booking.com Agentic Access
  operation_count: 129
  slug: booking-com-agentic-access
  summary_line: 129 operations · 72 acting
api_count: 17
apis:
- baseURL: https://partnerships-status.booking.com
  baseurl_source: declared
  description: The Status API reports the current operational status of monitored Demand API endpoints, grouped by endpoint group, so partners can detect degradation and drive automated responses such as adjusting r
  name: Booking.com Status API
  phrasing_intents:
  - id: getApiStatus
    intent: Check the operational status of Demand API endpoints
    question: Are the Booking.com Demand API endpoints up right now?
  phrasing_ops: 1
  slug: booking-com-status-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: declared
  description: The Connectivity Contacts endpoint manages the contact records attached to a property on Booking.com, letting connectivity providers read and maintain property contact details programmatically instead
  name: Booking.com Contacts API
  phrasing_intents:
  - id: getAllContacts
    intent: List a property's contact details
    question: What phone number and email does Booking.com show for a property?
  - id: overwriteContacts
    intent: Replace a property's contact details
    question: How do I set the phone and email a guest sees for a property?
  phrasing_ops: 2
  slug: booking-com-contacts-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: declared
  description: 'Retrieve a property''s historical reservation details to initialise or reconcile reservation data for revenue management. Room reservations are selected by creation timestamp and optionally by status, '
  name: Booking.com Historical Reservations API
  phrasing_intents:
  - id: getHistoricalReservations
    intent: Get a property's historical reservations
    question: How do I pull confirmed, cancelled and no-show reservations for a property?
  phrasing_ops: 1
  slug: booking-com-historical-reservations-api
- baseURL: https://supply-xml.booking.com/property-health-api
  baseurl_source: declared
  description: A read-only JSON API for connectivity providers that returns property health and status data, explaining why properties are unbookable or at risk so providers can prioritise action across the properti
  name: Booking.com Property Health API
  phrasing_intents:
  - id: getPropertyHealth
    intent: Get health for all provider properties
    question: Why are some of my properties unbookable, and which ones are at risk?
  - id: getPropertyHealthByPropertyIds
    intent: Get health for specific property IDs
    question: Can I check the health of a specific set of property IDs?
  phrasing_ops: 2
  slug: booking-com-property-health-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: contract
  description: 'This API collection is specific for the stay part of the connected trip. </br></br>Use these endpoints to search for stays such as hotels and apartments, check availability, retrieve reviews, and get '
  name: Booking.com Accommodations API
  phrasing_intents:
  - id: /accommodations/search
    intent: Search accommodations by dates, guests and filters
    question: How do I find the cheapest hotel rooms in Paris for my check-in and check-out?
  - id: /accommodations/availability
    intent: Check room availability and price for a hotel
    question: Can I check if a specific hotel has rooms available for my dates and guests?
  - id: /accommodations/bulk-availability
    intent: Check availability across many hotels
    question: Can I check availability across a whole portfolio of hotels at once?
  - id: /accommodations/chains
    intent: List hotel chains and their brands
    question: Which hotel chains operate under a brand like Radisson Blu?
  - id: /accommodations/constants
    intent: Get accommodation type codes and names
    question: What facility, room type and bed type codes are available for filters?
  - id: /accommodations/details
    intent: Get detailed information about accommodations
    question: How do I get full details for a hotel by its ID?
  - id: /accommodations/details/changes
    intent: Track opened, closed or updated accommodations
    question: Which hotels opened, closed or had content changes since a timestamp?
  - id: /accommodations/reviews
    intent: Get guest reviews for accommodations
    question: What do guests say about a particular hotel?
  phrasing_ops: 11
  slug: booking-com-accommodations-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: contract
  description: Provides endpoints for handling message attachments. </br></br>Use these endpoints to upload and download images shared within conversations.
  name: Booking.com Attachments API
  phrasing_intents:
  - id: uploadAttachment
    intent: Upload a file to a message
    question: How do I attach a photo to a message with Booking.com?
  - id: downloadMessageAttachment
    intent: Download a message attachment
    question: Can I fetch the file a guest attached to a message?
  - id: getAttachmentMetadata
    intent: Get metadata for a message attachment
    question: What is the size and type of an attachment I uploaded?
  phrasing_ops: 3
  slug: booking-com-attachments-api
- baseURL: https://demandapi.booking.com/3.2
  baseurl_source: declared
  description: The Attractions API from Booking.com — 5 operation(s) for attractions.
  name: Booking.com Attractions API
  slug: booking-com-attractions-api
- baseURL: https://payments-api.booking.com
  baseurl_source: contract
  description: Retrieve Bank Transfer payout details for accommodation reservations.
  name: Booking.com Bank transfer payout API
  phrasing_intents:
  - id: getBTDetails
    intent: Get a reservation's bank transfer payout details
    question: What bank account and amount is a reservation being paid out to?
  phrasing_ops: 1
  slug: booking-com-bank-transfer-payout-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: contract
  description: This API collection is specific to the car rentals part of the connected trip.</br></br> Use these endpoints to search for car rentals, check car details and look for depots and suppliers.
  name: Booking.com Cars API
  phrasing_intents:
  - id: /search
    intent: Search available car rentals
    question: Which rental cars are available for my pickup and drop-off route?
  - id: /depots
    intent: List all car rental depots
    question: What car rental depots are available?
  - id: /depots/reviews/scores
    intent: Get review scores for car rental depots
    question: What are the review scores for car rental depots?
  - id: /details
    intent: Get car specifications like doors and bags
    question: What are the specs of the rental cars, such as bag capacity and number of doors?
  - id: /suppliers
    intent: List car rental suppliers
    question: Which car rental suppliers are available?
  - id: /constants
    intent: List car rental constant names
    question: What are the names of car rental constants such as fuel policy types?
  - id: /availability
    intent: Check availability and extras for a car offer
    question: What is the final price for a specific car rental offer?
  - id: terms-and-conditions
    intent: Get car rental terms and conditions
    question: What are the terms and conditions for a car rental offer?
  phrasing_ops: 8
  slug: booking-com-cars-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: contract
  description: Lists the details of the Charges endpoints to set and retrieve taxes and fees at the property and room level.
  name: Booking.com Charges endpoint API
  phrasing_intents:
  - id: getChargesForProperty
    intent: Get a property's charges
    question: What taxes and fees are set on my property?
  - id: updateChargesForProperty
    intent: Create, update and delete property and room charges
    question: How do I add a tax or fee to a property?
  phrasing_ops: 2
  slug: booking-com-charges-endpoint-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: contract
  conformant_ops: 0
  description: Lists the details of the Charges meta endpoint to retrieve a full list of charge types supported by the Charges API.
  name: Booking.com Charges meta endpoint API
  phrasing_intents:
  - id: meta
    intent: List supported charge types
    question: Which charge types can I apply to properties and rooms?
  phrasing_ops: 1
  slug: booking-com-charges-meta-endpoint-api
- baseURL: https://supply-xml.booking.com/contracts-api
  baseurl_source: contract
  description: Check legal details of Partner using email or entity ID.
  name: Booking.com Check legal details API
  phrasing_intents:
  - id: postPartnersLegalDetails
    intent: Check a partner's legal details by email
    question: How do I look up a partner's legal entity using their contract email?
  - id: getPartnersLegalDetailsLegalEntityById
    intent: Get a partner's legal entity by ID
    question: How do I fetch a partner's legal entity using its legal entity ID?
  phrasing_ops: 2
  slug: booking-com-check-legal-details-api
- baseURL: https://demandapi.booking.com/3.2
  baseurl_source: declared
  description: Use this endpoint to retrieve ranked suggestions based on a free-text query. Designed for real-time "as-you-type" autocomplete experiences.
  name: Booking.com Common/autocomplete API
  phrasing_intents:
  - id: /common/autocomplete
    intent: Get destination autocomplete suggestions
    question: How do I show as-you-type destination suggestions in a Booking.com search box?
  phrasing_ops: 1
  slug: booking-com-common-autocomplete-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: contract
  description: Provides a list of supported language codes for use in API requests.
  name: Booking.com Common/languages API
  phrasing_intents:
  - id: /common/languages
    intent: List supported language codes and names
    question: Which language codes does Booking.com support for its other endpoints?
  phrasing_ops: 1
  slug: booking-com-common-languages-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: contract
  description: 'Provides identifiers for a wide range of geographical locations, including airports, countries, cities, and regions. </br></br>Use these identifiers to construct your requests. </br></br>Note: These i'
  name: Booking.com Common/locations API
  phrasing_intents:
  - id: /common/locations/airports
    intent: List airports with IATA codes and names
    question: Which airports can I look up, and what are their IATA codes?
  - id: /common/locations/cities
    intent: List cities with their IDs and names
    question: What cities are available, and what are their city IDs?
  - id: /common/locations/countries
    intent: List countries with their codes and names
    question: Which countries are available, and what are their two-letter codes?
  - id: /common/locations/districts
    intent: List districts within cities
    question: What districts or neighborhoods does a city have, such as in Amsterdam?
  - id: /common/locations/landmarks
    intent: List landmarks and attractions by location
    question: What landmarks are there in a city like Paris?
  - id: /common/locations/regions
    intent: List regions with their IDs and names
    question: What regions are available, and how do I find a region ID?
  phrasing_ops: 6
  slug: booking-com-common-locations-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: contract
  description: Provides generic payment-related endpoints, including supported currencies and payment types.
  name: Booking.com Common/payments API
  phrasing_intents:
  - id: /common/payments/cards
    intent: List supported payment card types
    question: Which payment cards can guests use when booking through Booking.com?
  - id: /common/payments/currencies
    intent: List supported currency codes and names
    question: Which currencies are supported for pricing and payments?
  phrasing_ops: 2
  slug: booking-com-common-payments-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: contract
  description: Provides endpoints to retrieve and manage messaging conversations. </br></br>Use these endpoints to list conversations, fetch conversation details, and track updates.
  name: Booking.com Conversations API
  phrasing_intents:
  - id: retrieve-conversation
    intent: Get a conversation and its message history
    question: How do I read the message history of a conversation with a guest?
  phrasing_ops: 1
  slug: booking-com-conversations-api
- baseURL: https://metasearch-connect-api.booking.com
  baseurl_source: contract
  description: The demand-api-v2-compatible API from Booking.com — 8 operation(s) for demand-api-v2-compatible.
  name: Booking.com Demand API V2 Compatible API
  phrasing_intents:
  - id: getHotelsReviews
    intent: List reviews for hotels
    question: What do guests say about a hotel?
  - id: getHotelsReviewScores
    intent: Get review scores for hotels
    question: What is the average review score for a hotel?
  - id: getHotels
    intent: Get hotel and room details
    question: What room types and prices does a hotel offer?
  - id: getHotelTypes
    intent: List hotel types
    question: What hotel types are available?
  - id: getHotelThemeTypes
    intent: List hotel theme types
    question: What theme types can hotels be tagged with?
  - id: getRoomFacilityTypes
    intent: List room facility types
    question: What room facilities are available?
  - id: getHotelAvailability
    intent: Find the cheapest available room at a hotel
    question: What is the cheapest room price at a hotel for my dates?
  - id: getBlockAvailability
    intent: List bookable room blocks at a property
    question: Which rooms are bookable at a property right now?
  phrasing_ops: 8
  slug: booking-com-demand-api-v2-compatible-api
- baseURL: https://metasearch-connect-api.booking.com
  baseurl_source: contract
  description: The Inventory API from Booking.com — 1 operation(s) for inventory.
  name: Booking.com Inventory API
  phrasing_intents:
  - id: streamProperties
    intent: Stream accommodation inventory
    question: How do I get the full inventory of properties to build my own property database?
  phrasing_ops: 1
  slug: booking-com-inventory-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: contract
  description: 'Use the GET and the PUT endpoints to: <ul><li>Retrieve room bathroom configuration</li> <li>Add, modify or delete room-level bathroom information</li></ul>'
  name: Booking.com Manage bathrooms API
  phrasing_intents:
  - id: getBathroomDetails
    intent: Get a room's bathroom configuration
    question: What bathroom features does a room have?
  - id: setBathroomDetails
    intent: Set a room's bathroom configuration
    question: How do I add or remove bathrooms from a room?
  - id: getPropertiesByPropertyIdRoomsByRoomIdBathrooms
    intent: Get a room's bathroom configuration (legacy path)
    question: What does the older path return for a room's bathrooms?
  - id: putPropertiesByPropertyIdRoomsByRoomIdBathrooms
    intent: Set a room's bathroom configuration (legacy path)
    question: How do I update a room's bathrooms with the legacy path?
  phrasing_ops: 4
  slug: booking-com-manage-bathrooms-api
- baseURL: https://supply-xml.booking.com/contracts-api
  baseurl_source: contract
  description: Create, update or resend contract details.
  name: Booking.com Manage contracts API
  phrasing_intents:
  - id: postPartnersInvite
    intent: Invite a new partner to sign a contract
    question: How do I invite a new hotel partner to sign a contract with Booking.com?
  - id: postPartnersAddendum
    intent: Add countries to an existing contract
    question: How do I add new countries to a partner's signed contract?
  - id: postPartnersResendInvite
    intent: Resend a partner's contract invitation
    question: Can I resend the contract invitation to a partner who hasn't signed yet?
  - id: postPartnersResendAddendum
    intent: Resend an addendum to a partner
    question: Can I resend an addendum to a partner who already has a contract?
  phrasing_ops: 4
  slug: booking-com-manage-contracts-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: contract
  description: 'Use the GET and the PUT endpoints to: <ul><li>Retrieve property-level facilities details</li> <li>Add, modify or delete property-level facilities details<ul><li>Add single-instance facilities</li> <li'
  name: Booking.com Manage property facilities API
  phrasing_intents:
  - id: getFacilities
    intent: List a property's facilities
    question: Which facilities are set up on my property?
  - id: setFacilities
    intent: Set the property-level facilities
    question: How do I add or remove facilities at my property level?
  - id: getPropertiesByPropertyId
    intent: List a property's facilities (legacy)
    question: Can I get a property's facilities through the older properties endpoint?
  - id: putPropertiesByPropertyId
    intent: Update a property's facilities
    question: Which endpoint adds facilities at the property level?
  phrasing_ops: 4
  slug: booking-com-manage-property-facilities-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: contract
  description: 'Use the GET and the PUT endpoints to: <ul><li>Retrieve room facilities set for a property.</li><li>Add, modify or delete room facilities.</li></ul>'
  name: Booking.com Manage room facilities API
  phrasing_intents:
  - id: getRoomFacilities
    intent: Get the facilities set on a room
    question: Which facilities are set on a specific room at a property?
  - id: setRoomFacilities
    intent: Set facilities on a room
    question: How do I add or change the facilities on a room?
  - id: getPropertiesByPropertyIdRoomsByRoomId
    intent: Get room facilities via the legacy path
    question: Is there an older endpoint that returns a room's facilities?
  - id: putPropertiesByPropertyIdRoomsByRoomId
    intent: Set room facilities via the legacy path
    question: Can I update a room's facilities through the legacy properties endpoint?
  phrasing_ops: 4
  slug: booking-com-manage-room-facilities-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: contract
  description: Provides endpoints for two-way post-booking communication between guests and properties. </br></br>Use these endpoints to send and retrieve messages, exchange images, and check conversation details.
  name: Booking.com Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send a message in a conversation
    question: How do I reply to a guest's message in a Booking.com conversation?
  - id: fetchLatestMessages
    intent: Fetch the latest messages in a conversation
    question: How do I sync recent messages from a guest conversation?
  - id: confirmMessageReceipt
    intent: Confirm I've read the latest messages
    question: How do I acknowledge messages so I can keep receiving new ones?
  - id: metadata
    intent: Get details about an uploaded file
    question: What is the name, type and size of an uploaded file?
  phrasing_ops: 4
  slug: booking-com-messages-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: contract
  conformant_ops: 0
  description: Retrieve units meta data and translations
  name: Booking.com Meta API
  phrasing_intents:
  - id: getRoomMeta
    intent: Get unit type metadata for rooms
    question: Which unit type IDs can I use when creating a room?
  phrasing_ops: 1
  slug: booking-com-meta-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: contract
  conformant_ops: 1
  description: '<p>Retrieve the latest facility definitions.</p> <ul> <li>Get the list of all supported facilities<ul> <li>To get the details of a property-level facility: Look for a matching name under the facility_'
  name: Booking.com Meta data endpoint API
  phrasing_intents:
  - id: meta
    intent: Explore facilities and facility IDs
    question: Which facilities and facility IDs are available for booking?
  - id: getMeta
    intent: Get facilities metadata
    question: Can I fetch the facilities metadata in a simple call?
  phrasing_ops: 2
  slug: booking-com-meta-data-endpoint-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: contract
  description: Enables management of booking orders within the Demand API. </br></br>Use these endpoints to preview and create new orders, check order details, cancel or modify existing orders. This collection is re
  name: Booking.com Orders API
  phrasing_intents:
  - id: /orders/preview
    intent: Preview the price and cancellation policies of an order
    question: What will an upcoming booking cost, including fees and cancellation terms?
  - id: /orders/create
    intent: Confirm a booking and proceed with payment
    question: How do I confirm a customer's booking and charge their card?
  - id: /orders/details
    intent: Get basic details for filtered orders
    question: Which orders match my filters, and what basic details come back for each?
  - id: /orders/details/accommodations
    intent: Get full details of accommodation orders
    question: Which hotel bookings have I made, newest first?
  - id: /orders/details/cars
    intent: Get details of car rental orders
    question: What are the details of my car rental orders?
  - id: /orders/details/flights
    intent: Get detailed information for flight orders
    question: What itinerary segments and airport codes come back for a flight order?
  - id: /orders/modify
    intent: Change guest details or dates on a hotel booking
    question: Can I change a guest's name, check-in or check-out dates on an accommodation booking?
  - id: /orders/cancel
    intent: Cancel a booking
    question: How do I cancel a customer's booking?
  phrasing_ops: 12
  slug: booking-com-orders-api
- baseURL: https://demandapi.booking.com/3.2
  baseurl_source: declared
  description: Update Payments by Booking payout configurations for properties.
  name: Booking.com Payments by Booking configurations API
  phrasing_intents:
  - id: updatePBBConfigurations
    intent: Update Payments by Booking configurations
    question: How do I change my Payments by Booking payout settings?
  phrasing_ops: 1
  slug: booking-com-payments-by-booking-configurations-api
- baseURL: https://demandapi.booking.com/3.2
  baseurl_source: declared
  description: Check the processing status of Payments by Booking configuration update requests.
  name: Booking.com Payments by Booking configurations status API
  phrasing_intents:
  - id: fetchAcceptedPBBConfigurationUpdateRequestsStatus
    intent: Check a Payments by Booking config request
    question: Has my Payments by Booking configuration update been processed?
  phrasing_ops: 1
  slug: booking-com-payments-by-booking-configurations-status-api
- baseURL: https://demandapi.booking.com/3.2
  baseurl_source: declared
  description: Retrieve payments eligibility details for partners.
  name: Booking.com Payments eligibility details for partners API
  phrasing_intents:
  - id: checkPaymentsEligibility
    intent: Check payout eligibility for properties
    question: Which payout options are available to my properties?
  phrasing_ops: 1
  slug: booking-com-payments-eligibility-details-for-partners-api
- baseURL: https://supply-xml.booking.com/property-api
  baseurl_source: contract
  description: Create, update and retrieve property description
  name: Booking.com Property Description API
  phrasing_intents:
  - id: get
    intent: Get a property's description
    question: What does the description of a property currently say?
  - id: create
    intent: Create or update a property description
    question: How do I add a description to a property?
  - id: delete
    intent: Delete a property description
    question: How do I remove the description from a property?
  phrasing_ops: 3
  slug: booking-com-property-description-api-api
- baseURL: https://supply-xml.booking.com/property-api
  baseurl_source: contract
  conformant_ops: 1
  description: Create, update and retrieve property details
  name: Booking.com Property Details API
  phrasing_intents:
  - id: createPropertyInfo
    intent: Create a property
    question: How do I add a new hotel property to Booking.com?
  - id: readPropertyInfo
    intent: Get a property's details
    question: What are the details of a property I created?
  - id: patchPropertyInfo
    intent: Update a property's details
    question: Can I change the name or address of an existing property?
  - id: readPropertyInfoMeta
    intent: Get property metadata
    question: What property categories and languages can I use when creating a property?
  phrasing_ops: 4
  slug: booking-com-property-details-api-api
- baseURL: https://supply-xml.booking.com/property-api
  baseurl_source: contract
  description: Add, update or retrieve property settings
  name: Booking.com Property Settings API
  phrasing_intents:
  - id: readPropertySettings
    intent: Get a property's settings
    question: What settings are configured for my property?
  - id: createPropertySettings
    intent: Set a property's settings
    question: How do I set a property's pet policy and quiet hours?
  - id: getDamageProgrammeTerms
    intent: Get the damage programme terms
    question: What are the terms of the damage programme?
  phrasing_ops: 3
  slug: booking-com-property-settings-api-api
- baseURL: https://supply-xml.booking.com/property-api
  baseurl_source: contract
  description: Check if a property is ready to open; open or close a property
  name: Booking.com Property Status API
  phrasing_intents:
  - id: checkPropertyStatus
    intent: Check a property's status
    question: Is my property currently active or inactive?
  phrasing_ops: 1
  slug: booking-com-property-status-api-api
- baseURL: https://payments-api.booking.com
  baseurl_source: contract
  description: Generate financial reconciliation reports for one or more properties.
  name: Booking.com Reconciliation reports API
  phrasing_intents:
  - id: generateReconReport
    intent: Generate a financial reconciliation report
    question: How do I get a payout reconciliation report for my properties?
  phrasing_ops: 1
  slug: booking-com-reconciliation-reports-api
- baseURL: https://payments-api.booking.com
  baseurl_source: contract
  description: Provides information of the refundable VCCs.
  name: Booking.com Refundable VCCs API
  phrasing_intents:
  - id: getVCCRefundablesForProperty
    intent: List refundable VCCs for a property
    question: Which refundable virtual credit cards are set up for a property?
  phrasing_ops: 1
  slug: booking-com-refundable-vccs-api
- baseURL: https://payments-api.booking.com
  baseurl_source: contract
  description: Retrieve the available filter and configuration options for reconciliation report generation.
  name: Booking.com Report filters API
  phrasing_intents:
  - id: getReconReportFilters
    intent: Get reconciliation report filters
    question: Which properties can I generate a reconciliation report for?
  phrasing_ops: 1
  slug: booking-com-report-filters-api
- baseURL: https://payments-api.booking.com
  baseurl_source: contract
  description: Check the processing status of a reconciliation report generation request and retrieve the download URL when the report is ready.
  name: Booking.com Report status API
  phrasing_intents:
  - id: getReconReportStatus
    intent: Check a reconciliation report's status
    question: Has my reconciliation report finished generating?
  phrasing_ops: 1
  slug: booking-com-report-status-api
- baseURL: https://metasearch-connect-api.booking.com
  baseurl_source: contract
  description: The Reports API from Booking.com — 1 operation(s) for reports.
  name: Booking.com Reports API
  phrasing_intents:
  - id: getConversions
    intent: List booking conversions in a date range
    question: How do I pull conversion data for bookings in Booking.com's Connect Reports API?
  phrasing_ops: 1
  slug: booking-com-reports-api
- baseURL: https://supply-xml.booking.com/contracts-api
  baseurl_source: contract
  description: Request access to existing partner.
  name: Booking.com Request access API
  phrasing_intents:
  - id: postPartnersRequestAccess
    intent: Request access to an existing partner
    question: How do I request access to a partner I already know?
  phrasing_ops: 1
  slug: booking-com-request-access-api
- baseURL: https://payments-api.booking.com
  baseurl_source: contract
  description: Retrieve detailed breakdown for accommodation reservations with respect to partner payout.
  name: Booking.com Reservation breakdown API
  phrasing_intents:
  - id: getPriceBreakdown
    intent: Get the price breakdown for a reservation
    question: How much VAT and fees were charged on a guest's booking?
  phrasing_ops: 1
  slug: booking-com-reservation-breakdown-api
- baseURL: https://payments-api.booking.com
  baseurl_source: contract
  description: Retrieve detailed partner payout information for accommodation reservations.
  name: Booking.com Reservation payout details API
  phrasing_intents:
  - id: getPayoutDetails
    intent: Get payout details for a reservation
    question: How much will a property get paid for a reservation?
  phrasing_ops: 1
  slug: booking-com-reservation-payout-details-api
- baseURL: https://payments-api.booking.com
  baseurl_source: contract
  description: Provides reservation status information with respect to a reservation ID.
  name: Booking.com Reservation Status API
  phrasing_intents:
  - id: getReservationStatusResponse
    intent: Get a reservation's payment status
    question: Has the guest paid for a reservation yet?
  phrasing_ops: 1
  slug: booking-com-reservation-status-api-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: contract
  description: Create, update, retrieve and delete property units
  name: Booking.com Rooms API
  phrasing_intents:
  - id: getUnits
    intent: List active units at a property
    question: Which room units are currently active at my property?
  - id: createUnit
    intent: Create a room unit at a property
    question: How do I add a new room unit to a property?
  - id: deleteUnit
    intent: Delete a room unit from a property
    question: How do I remove a room unit from a property?
  - id: updateUnit
    intent: Update a room unit at a property
    question: Can I change the smoking policy of an existing unit?
  - id: getDeletedUnits
    intent: List deleted units at a property
    question: Which units have been deleted from my property?
  phrasing_ops: 5
  slug: booking-com-rooms-api-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: contract
  description: Create, update and delete multiple units
  name: Booking.com Rooms API Bulk API
  phrasing_intents:
  - id: createUnits
    intent: Create units in bulk
    question: How do I add several units to a property in one request?
  - id: deleteUnits
    intent: Delete units in bulk
    question: Can I remove several existing units from a property in one request?
  - id: updateUnits
    intent: Update units in bulk
    question: How do I update several units on a property in one request?
  phrasing_ops: 3
  slug: booking-com-rooms-api-bulk-api
- baseURL: https://demandapi.booking.com/3.2
  baseurl_source: declared
  description: This collection includes endpoints related to **transfer** services within the connected trip experience.<br/>Use these endpoints to:<br/>- Search for airport transfers and point-to-point rides.<br/>-
  name: Booking.com Transfers API
  phrasing_intents:
  - id: searchTransfers
    intent: Search airport and point-to-point transfers
    question: What transfer vehicles are available for my airport pickup?
  phrasing_ops: 1
  slug: booking-com-transfers-api
- baseURL: https://supply-xml.booking.com
  baseurl_source: contract
  description: Retrieve catalog of value adds available for properties with dynamic attributes
  name: Booking.com Value Adds API
  phrasing_intents:
  - id: getValueAddsCatalog
    intent: List value adds available to properties
    question: Which value adds can I offer on my property?
  phrasing_ops: 1
  slug: booking-com-value-adds-api
- baseURL: https://payments-api.booking.com
  baseurl_source: contract
  description: Provides VCC payout details for an accommodation reservation
  name: Booking.com VCC payout details, per accommodation reservation API
  phrasing_intents:
  - id: getVCCDetailsPerReservation
    intent: Get VCC payout details for a reservation
    question: Which virtual credit cards are linked to a reservation's payout?
  phrasing_ops: 1
  slug: booking-com-vcc-payout-details-per-accommodation-reservation-api
- baseURL: https://payments-api.booking.com
  baseurl_source: contract
  description: Provides information of the VCCs to be charged.
  name: Booking.com VCCs to be charged API
  phrasing_intents:
  - id: getVCCtoChargeForProperty
    intent: List chargeable VCCs for a property
    question: Which virtual credit cards are set up for a property's bookings?
  phrasing_ops: 1
  slug: booking-com-vccs-to-be-charged-api
artifact_total: 101
asyncapis:
- description: ''
  name: Booking Com Webhooks
  slug: booking-com-webhooks
collections:
- collection_type: open
  name: Booking.com Car Rentals Accommodations API
  slug: open-booking-com-accommodations-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Availability API
  slug: open-booking-com-availability-api
- collection_type: open
  name: Booking.com Car Rentals API
  slug: open-booking-com-car-rentals-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Cars API
  slug: open-booking-com-cars-api
- collection_type: open
  name: Booking.com Connectivity Content API
  slug: open-booking-com-connectivity-content-api
- collection_type: open
  name: Booking.com Connectivity Promotions API
  slug: open-booking-com-connectivity-promotions-api
- collection_type: open
  name: Booking.com Connectivity Rates and Availability API
  slug: open-booking-com-connectivity-rates-availability-api
- collection_type: open
  name: Booking.com Connectivity Reservations API
  slug: open-booking-com-connectivity-reservations-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Constants API
  slug: open-booking-com-constants-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Conversations API
  slug: open-booking-com-conversations-api
- collection_type: open
  name: Booking.com Demand API
  slug: open-booking-com-demand-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Depots API
  slug: open-booking-com-depots-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Derived Pricing API
  slug: open-booking-com-derived-pricing-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Facilities API
  slug: open-booking-com-facilities-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Inventory API
  slug: open-booking-com-inventory-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Locations API
  slug: open-booking-com-locations-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Messages API
  slug: open-booking-com-messages-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Orders API
  slug: open-booking-com-orders-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations OTA Availability API
  slug: open-booking-com-ota-availability-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations OTA Legacy API
  slug: open-booking-com-ota-legacy-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations OTA Reservations API
  slug: open-booking-com-ota-reservations-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Payments API
  slug: open-booking-com-payments-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Photos API
  slug: open-booking-com-photos-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Promotions API
  slug: open-booking-com-promotions-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Property Management API
  slug: open-booking-com-property-management-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Rates API
  slug: open-booking-com-rates-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Recovery API
  slug: open-booking-com-recovery-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Reservations API
  slug: open-booking-com-reservations-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Rooms API
  slug: open-booking-com-rooms-api
- collection_type: open
  name: Booking.com Car Rentals Accommodations Suppliers API
  slug: open-booking-com-suppliers-api
common:
- group: other
  href: https://artifacts.apis.io/booking-com/capabilities/booking-com-capability-edges.yml
  title: Booking.com Business Capability Map
  type: CapabilityMap
  url: capabilities/booking-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-demand-api-3-2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-demand-api-3-2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-demand-api-3-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-demand-api-3-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-demand-api-3-2-beta-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-demand-api-3-2-beta-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-connect-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-connect-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-charges-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-charges-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-contracting-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-contracting-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-facilities-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-facilities-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-facilities-api-remote-sync-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-facilities-api-remote-sync-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-payments-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-payments-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-payments-by-booking-onboarding-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-payments-by-booking-onboarding-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-property-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-property-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-reconciliation-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-reconciliation-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-rooms-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-rooms-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-rooms-api-bulk-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-rooms-api-bulk-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-rooms-api-generated-names-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-rooms-api-generated-names-overlay.yaml
- group: other
  href: https://artifacts.apis.io/booking-com/overlays/booking-com-valueadds-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/booking-com-valueadds-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/booking-com/security/booking-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/booking-com-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.booking.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.booking.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.booking.com/demand/docs/getting-started/overview
- group: other
  title: ''
  type: AffiliateProgram
  url: https://www.booking.com/affiliate-program/v2/
- group: company
  title: ''
  type: ConnectivityPartners
  url: https://developers.booking.com/connectivity/docs
- group: company
  title: ''
  type: About
  url: https://www.booking.com/content/about.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.booking.com/content/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.booking.com/content/terms.html
- group: agent
  href: https://artifacts.apis.io/booking-com/agentic-access/booking-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/booking-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/booking-com/security/booking-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/booking-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/booking-com/security/booking-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/booking-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/booking-com/authentication/booking-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/booking-com-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bookingcom
- group: design
  href: https://artifacts.apis.io/booking-com/json-ld/booking-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/booking-com-context.jsonld
- group: docs
  href: https://artifacts.apis.io/booking-com/json-schema/booking-com-accommodation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/booking-com-accommodation-schema.json
- group: docs
  href: https://artifacts.apis.io/booking-com/json-schema/booking-com-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/booking-com-order-schema.json
- group: docs
  href: https://artifacts.apis.io/booking-com/json-schema/booking-com-promotion-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/booking-com-promotion-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.booking.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://news.booking.com/feed/
- group: agent
  href: https://artifacts.apis.io/booking-com/well-known/booking-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/booking-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/booking-com/well-known/booking-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/booking-com-security.txt
- group: other
  href: https://artifacts.apis.io/booking-com/a2a/booking-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/booking-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/booking-com/mcp/booking-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/booking-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/booking-com/mcp/booking-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/booking-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/booking-com/llms/booking-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/booking-com-llms.txt
- group: design
  href: https://artifacts.apis.io/booking-com/conventions/booking-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/booking-com-conventions.yml
- group: build
  href: https://artifacts.apis.io/booking-com/packages/booking-com-packages.yml
  title: ''
  type: Packages
  url: packages/booking-com-packages.yml
- group: design
  href: https://artifacts.apis.io/booking-com/lifecycle/booking-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/booking-com-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.booking.com/connectivity/docs/deprecation-policy/deprecation-and-sunsetting
- group: operate
  title: ''
  type: StatusPage
  url: https://developers.booking.com/demand/docs/additional-services/status-api/about
- group: auth
  href: https://artifacts.apis.io/booking-com/security/booking-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/booking-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/booking-com/security/booking-com-trust-center.yml
  title: ''
  type: Compliance
  url: security/booking-com-trust-center.yml
- group: design
  href: https://artifacts.apis.io/booking-com/conformance/booking-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/booking-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/booking-com/asyncapi/booking-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/booking-com-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/booking-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/booking-com/sandbox/booking-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/booking-com-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/booking-com/changelog/booking-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/booking-com-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/booking-com/plans/booking-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/booking-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/booking-com/rate-limits/booking-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/booking-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/booking-com/errors/booking-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/booking-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/booking-com/errors/booking-com-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/booking-com-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/booking-com/data-model/booking-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/booking-com-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/booking-com/finops/booking-com-finops.yml
  title: ''
  type: FinOps
  url: finops/booking-com-finops.yml
- group: design
  href: https://artifacts.apis.io/booking-com/rules/booking-com-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/booking-com-jsonschema-spectral-rules.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.booking.com/demand/docs/open-api/3.2/demand-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.booking.com/demand/docs/getting-started/overview
- group: operate
  title: ''
  type: Support
  url: https://connectivity.booking.com/s/article/Contact-Us
- group: start
  title: ''
  type: SignUp
  url: https://www.booking.com/affiliate-program/v2/index.html
- group: commercial
  href: https://artifacts.apis.io/booking-com/terms/booking-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/booking-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/booking-com/privacy/booking-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/booking-com-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/booking-com/deprecation/booking-com-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/booking-com-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/booking-com/eligibility/booking-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/booking-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/booking-com/ai-preferences/booking-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/booking-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/booking-com/data-license/booking-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/booking-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bookingcom/temper
created: '2026-05-03'
description: 'Booking.com is the world''s largest online travel agency, part of Booking Holdings, listing more than 28 million accommodation options plus car rentals, flights, attractions and airport transfers in over 60,000 destinations. It runs two distinct API programmes. The Demand API serves affiliate partners who want to search, price and book Booking.com inventory inside their own product; the Connectivity platform serves the supply side - channel managers, property management systems and hotel groups keeping rooms, rates, availability, content, reservations and payouts in sync. Twenty OpenAPI descriptions covering 210 operations are published through the developer portal, and the Connectivity estate additionally speaks OpenTravel Alliance (OTA) and Booking.com''s own B.XML message formats. Both programmes are credentialed: keys come from the Affiliate Partner Centre or from a machine account in the Connectivity Portal, and no API host answers an anonymous request.'
features:
- 'Booking.com: API access via partner / B2B contracts only'
- No public API pricing published — contact enterprise sales
- Booking.com Connectivity APIs require Hotel Manager/Connectivity Partner approval; commission per booking.
finops:
- has_sources: true
  method: derived
  name: Booking.com Finops
  primary_unit: ''
  service_category: ''
  slug: booking-com-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/booking-com.png
json_schemas:
- name: Booking.com Accommodation
  property_count: 25
  slug: booking-com-accommodation
- name: Booking.com Order
  property_count: 16
  slug: booking-com-order
- name: Booking.com Promotion
  property_count: 19
  slug: booking-com-promotion
jsonld:
- class_count: 0
  name: Booking Com Context
  property_count: 10
  slug: booking-com-context
layout: provider
mcp_servers:
- description: 'Booking.com runs a first-party, anonymous, remote MCP server on its developer portal host. It is a DOCUMENTATION server rather than a booking server: it exposes the portal''s own API catalogue, endpoin'
  name: Booking.com Docs MCP server
  slug: booking-com-docs-mcp-server
modified: '2026-09-17'
name: Booking.com
nav: Providers
network: true
overview: 'Booking.com publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Status API, Contacts API, Historical Reservations API, and 46 more. Tagged areas include Travel, Hospitality, Accommodation, Booking, and Car Rental.


  The Booking.com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Booking.com''s developer surface includes documentation, authentication, engineering blog, sandbox, changelog, API reference, getting-started guide, and 66 more developer resources.'
plans:
- name: Booking.com Plans Pricing
  plan_count: 0
  slug: booking-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: Booking.com Rate Limits
  slug: booking-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Booking.com — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: booking-com-jsonschema-spectral-rules
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.73
      facet: regulatory
      mean: 19.5
      score: 44.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.37
  coverage:
    artifact_dirs: 43
    catalog_earned: 63.3
    catalog_earned_first_party: 12.0
    catalog_gap: 51.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 14.4
    contract_quality: 64.5
    developer_ergonomics: 62.2
    discoverability: 90.0
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 1.3
      total: 79
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 44.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/booking-com/booking-com-2026-06-20T173602.png
security:
- kind: authentication
  name: Booking.com Authentication
  slug: booking-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Booking.com Domain Security
  slug: booking-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Booking.com Vulnerability Disclosure
  slug: booking-com-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Booking.com Trust Center
  slug: booking-com-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 4
skills:
- name: booking-com-cancel-or-modify-order
  slug: booking-com-cancel-or-modify-order
  url: https://artifacts.apis.io/booking-com/skills/booking-com-cancel-or-modify-order.md
- name: booking-com-reconcile-connectivity-payouts
  slug: booking-com-reconcile-connectivity-payouts
  url: https://artifacts.apis.io/booking-com/skills/booking-com-reconcile-connectivity-payouts.md
- name: booking-com-search-and-book-accommodation
  slug: booking-com-search-and-book-accommodation
  url: https://artifacts.apis.io/booking-com/skills/booking-com-search-and-book-accommodation.md
- name: booking-com-search-car-rentals
  slug: booking-com-search-car-rentals
  url: https://artifacts.apis.io/booking-com/skills/booking-com-search-car-rentals.md
slug: booking-com
tags:
- Travel
- Hospitality
- Accommodation
- Booking
- Car Rental
- Payments
- Connectivity
- Marketplace
- OTA
- Attractions
- A2A
- Hotels
website: https://www.booking.com
---
