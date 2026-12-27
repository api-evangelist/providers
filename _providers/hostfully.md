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
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 100
  human_in_the_loop: 0
  name: Hostfully Agentic Access
  operation_count: 176
  slug: hostfully-agentic-access
  summary_line: 176 operations · 100 acting
api_count: 1
apis:
- description: Hostfully Property Management Platform REST API v3.x covering properties (single and multi-unit), leads (inquiries, booking requests, bookings, group bookings, holds, cancellations, rebooking), orders
  name: Hostfully REST API
  slug: hostfully-rest-api
- description: Hostfully GraphQL endpoint for executing queries and mutations against the same underlying property-management domain as the REST API. Useful for clients that need to shape responses, fetch multi-reso
  name: Hostfully GraphQL API
  slug: hostfully-graphql-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Agencies API from Hostfully — 2 operation(s) for agencies.
  name: Hostfully Agencies API
  phrasing_intents:
  - id: getAgency
    intent: Get an agency by UID
    question: How do I look up an agency's details when I know its UID?
  - id: getAgencies
    intent: List agencies I can access
    question: Which agencies does my API client have access to?
  phrasing_ops: 2
  slug: hostfully-agencies-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Amenities API from Hostfully — 2 operation(s) for amenities.
  name: Hostfully Amenities API
  phrasing_intents:
  - id: getOne_8
    intent: Get an amenity by UID
    question: How do I look up one amenity by its UID?
  - id: put_9
    intent: Update an amenity
    question: How do I change an amenity's description?
  - id: delete_10
    intent: Delete an amenity
    question: How do I remove an amenity?
  - id: getAll_14
    intent: List amenities
    question: Which amenities exist for a hotel?
  - id: post_11
    intent: Create an amenity
    question: How do I add a new amenity to a property?
  phrasing_ops: 5
  slug: hostfully-amenities-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Available Amenities API from Hostfully — 1 operation(s) for available amenities.
  name: Hostfully Available Amenities API
  phrasing_intents:
  - id: getAll_13
    intent: List amenities available for a property
    question: What amenities are available for a property?
  phrasing_ops: 1
  slug: hostfully-available-amenities-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Available Property Rules API from Hostfully — 1 operation(s) for available property rules.
  name: Hostfully Available Property Rules API
  phrasing_intents:
  - id: findAll_7
    intent: List property availability rules
    question: What availability rules apply to a property?
  phrasing_ops: 1
  slug: hostfully-available-property-rules-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Custom Amenities API from Hostfully — 2 operation(s) for custom amenities.
  name: Hostfully Custom Amenities API
  phrasing_intents:
  - id: getAll_12
    intent: List custom amenities for an object
    question: What custom amenities are set up for a listing?
  - id: post_10
    intent: Add a custom amenity
    question: How do I add a custom amenity to a listing?
  - id: delete_9
    intent: Delete a custom amenity
    question: How do I remove a custom amenity from a listing?
  phrasing_ops: 3
  slug: hostfully-custom-amenities-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Custom Data API from Hostfully — 1 operation(s) for custom data.
  name: Hostfully Custom Data API
  phrasing_intents:
  - id: getAll_19
    intent: Get custom data for a property or lead
    question: How do I read the custom data stored on a property?
  - id: post_16
    intent: Add or update custom data
    question: How do I store custom text on a property or a lead?
  - id: delete_15
    intent: Delete custom data
    question: How do I remove custom data from a property?
  phrasing_ops: 3
  slug: hostfully-custom-data-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Custom Data Fields API from Hostfully — 2 operation(s) for custom data fields.
  name: Hostfully Custom Data Fields API
  phrasing_intents:
  - id: getAll_16
    intent: List an agency's custom data fields
    question: What custom data fields are defined for an agency?
  - id: post_13
    intent: Create a custom data field
    question: How do I add a custom data field to an agency?
  - id: getOne_10
    intent: Get a custom data field
    question: What type and variable does one custom field have?
  - id: delete_12
    intent: Delete a custom data field
    question: How do I remove a custom data field from an agency?
  phrasing_ops: 4
  slug: hostfully-custom-data-fields-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: 'Endpoint presenting read-only Hostfully''s Booking Site settings. More info at: https://help.hostfully.com/en/articles/4487522-activate-hostfully-channel'
  name: Hostfully Direct Booking Site API
  phrasing_intents:
  - id: getPropertyDbsSettings
    intent: Get a property's direct booking settings
    question: How is direct booking configured for one property?
  - id: getAgencyDbsSettings
    intent: Get an agency's direct booking settings
    question: How is direct booking set up for an agency?
  phrasing_ops: 2
  slug: hostfully-direct-booking-site-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Employees API from Hostfully — 2 operation(s) for employees.
  name: Hostfully Employees API
  phrasing_intents:
  - id: getOne_7
    intent: Get an employee
    question: How do I look up one employee's details by UID?
  - id: put_8
    intent: Update an employee
    question: How do I change an employee's name or phone number?
  - id: getAll_11
    intent: List an agency's employees
    question: Which employees work for a given agency?
  phrasing_ops: 3
  slug: hostfully-employees-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Extra Guests API from Hostfully — 1 operation(s) for extra guests.
  name: Hostfully Extra Guests API
  phrasing_intents:
  - id: fetchExtraGuestsByLead
    intent: List extra guests for a lead
    question: How many extra guests were added to a booking lead?
  phrasing_ops: 1
  slug: hostfully-extra-guests-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Fees API from Hostfully — 2 operation(s) for fees.
  name: Hostfully Fees API
  phrasing_intents:
  - id: findByUid_3
    intent: Get a fee by its UID
    question: How do I look up one fee's details when I have its UID?
  - id: updateFee
    intent: Update a fee
    question: How do I change the amount of an existing fee?
  - id: deleteFee
    intent: Delete a fee
    question: How do I remove a fee I no longer charge?
  - id: findAll_8
    intent: List all fees for a property
    question: What fees are set up for one property?
  - id: createFee
    intent: Create a fee for a property
    question: How do I add a new fee to a property?
  phrasing_ops: 5
  slug: hostfully-fees-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Guests API from Hostfully — 1 operation(s) for guests.
  name: Hostfully Guests API
  phrasing_intents:
  - id: getAll_10
    intent: List guests for an agency
    question: Which guests are checked in to my agency's properties?
  phrasing_ops: 1
  slug: hostfully-guests-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The ICals API from Hostfully — 1 operation(s) for icals.
  name: Hostfully I Cals API
  phrasing_intents:
  - id: findAll_6
    intent: List a property's iCal entries
    question: What iCal entries are set up for a property?
  phrasing_ops: 1
  slug: hostfully-icals-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Jobs API from Hostfully — 5 operation(s) for jobs.
  name: Hostfully Jobs API
  phrasing_intents:
  - id: getOne_11
    intent: Get a job
    question: How do I look up one job by its UID?
  - id: put_11
    intent: Update a job
    question: Can I change the start and end dates of a job?
  - id: delete_14
    intent: Delete a job
    question: How do I remove a job from a property?
  - id: markAsDone
    intent: Mark a job as done
    question: How do I mark a job as completed?
  - id: declineJob
    intent: Decline a maintenance job
    question: How do I decline an owner's job request?
  - id: acceptJob
    intent: Accept a maintenance job
    question: Can I accept a maintenance job I was asked to do?
  - id: getAll_18
    intent: List jobs in a date range
    question: Which jobs are scheduled between two dates?
  - id: post_15
    intent: Create a job
    question: How do I create a new job for a service?
  phrasing_ops: 8
  slug: hostfully-jobs-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Leads API from Hostfully — 17 operation(s) for leads.
  name: Hostfully Leads API
  phrasing_intents:
  - id: findLeads
    intent: Search leads by property or dates
    question: How do I find leads for a specific property?
  - id: createLead
    intent: Create a new lead
    question: How do I add a new lead for a guest?
  - id: updateRentalAgreementUrl
    intent: Set the rental agreement URL on a lead
    question: How do I attach the rental agreement link to a lead?
  - id: reopen
    intent: Reopen a lead inquiry
    question: How do I reopen a lead that was ignored?
  - id: rebook
    intent: Rebook a cancelled booking
    question: How do I rebook a guest whose booking was cancelled?
  - id: putLeadOnHold
    intent: Place a lead on hold
    question: How do I put a lead on hold for a few days?
  - id: markPreArrivalFormCompleted
    intent: Mark the pre-arrival form as completed
    question: How do I mark a guest's pre-arrival form as completed?
  - id: markAsBooked
    intent: Convert a lead into a booking
    question: How do I turn an inquiry into a booking?
  phrasing_ops: 20
  slug: hostfully-leads-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Leads Test Endpoint API from Hostfully — 2 operation(s) for leads test endpoint.
  name: Hostfully Leads Test Endpoint API
  phrasing_intents:
  - id: createGroupBookingLead
    intent: Create a group booking lead
    question: How do I create a group booking lead for a property?
  - id: cancelGroupBooking
    intent: Cancel a group booking lead
    question: How do I cancel a group booking lead and all its sub-leads?
  phrasing_ops: 2
  slug: hostfully-leads-test-endpoint-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Messages API from Hostfully — 3 operation(s) for messages.
  name: Hostfully Messages API
  phrasing_intents:
  - id: resendMessage
    intent: Resend a failed message
    question: How do I resend a message that failed to send?
  - id: findAllMessagesForAgency
    intent: List messages for an agency
    question: Which messages has an agency received?
  - id: createMessage
    intent: Send a message to a lead
    question: How do I email a lead through the messaging API?
  - id: findMessagesByUid
    intent: Get a message by uid
    question: What does a single message contain?
  phrasing_ops: 4
  slug: hostfully-messages-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Multi-Unit Properties API from Hostfully — 2 operation(s) for multi-unit properties.
  name: Hostfully Multi-Unit Properties API
  phrasing_intents:
  - id: findHotelsByAgencyUid
    intent: List multi-unit properties for an agency
    question: Which multi-unit properties belong to a given agency?
  - id: create_1
    intent: Create a multi-unit property
    question: How do I add a new multi-unit property for an agency?
  - id: findByUid_4
    intent: Get a multi-unit property
    question: What are the details of one multi-unit property?
  - id: deleteByUid
    intent: Delete a multi-unit property
    question: How do I remove a multi-unit property from an agency?
  - id: patch_3
    intent: Update a multi-unit property
    question: Can I change the address or pricing of an existing multi-unit property?
  phrasing_ops: 5
  slug: hostfully-multi-unit-properties-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Order Adjustments API from Hostfully — 2 operation(s) for order adjustments.
  name: Hostfully Order Adjustments API
  phrasing_intents:
  - id: getOrderAdjustments
    intent: List adjustments on an order
    question: What adjustments have been made to a booking order?
  - id: createOrderAdjustment
    intent: Add an adjustment to an order
    question: How do I add a discount or fee to a booking order?
  - id: deleteOrderAdjustment
    intent: Remove an adjustment from an order
    question: Can I remove an adjustment from a booking order?
  phrasing_ops: 3
  slug: hostfully-order-adjustments-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Orders API from Hostfully — 1 operation(s) for orders.
  name: Hostfully Orders API
  phrasing_intents:
  - id: getAll_9
    intent: List orders matching filters
    question: Which orders were booked by a given guest?
  phrasing_ops: 1
  slug: hostfully-orders-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Owner Adjustments API from Hostfully — 2 operation(s) for owner adjustments.
  name: Hostfully Owner Adjustments API
  phrasing_intents:
  - id: findByUid_2
    intent: Get an owner adjustment by UID
    question: How do I look up one owner adjustment record by its UID?
  - id: updateOwnerAdjustment
    intent: Update an owner adjustment
    question: How do I change the amount or notes on an owner adjustment?
  - id: deleteOwnerAdjustmentByUid
    intent: Delete an owner adjustment
    question: How do I remove an owner adjustment I no longer need?
  - id: findAll_5
    intent: List owner adjustments for a property
    question: Which owner adjustments have been posted to a property?
  - id: createOwnerAdjustment
    intent: Create an owner adjustment
    question: How do I add an owner adjustment to a property?
  phrasing_ops: 5
  slug: hostfully-owner-adjustments-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Owners API from Hostfully — 2 operation(s) for owners.
  name: Hostfully Owners API
  phrasing_intents:
  - id: getOne_6
    intent: Get an owner's details
    question: What details are stored for a property owner?
  - id: delete_8
    intent: Remove an owner from the agency
    question: How do I remove a property owner from the agency?
  - id: patch_2
    intent: Update an owner's details
    question: Can I change an owner's phone number or commission rate?
  - id: getAll_8
    intent: List owners in an agency
    question: Which owners belong to my agency?
  phrasing_ops: 4
  slug: hostfully-owners-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Photos API from Hostfully — 2 operation(s) for photos.
  name: Hostfully Photos API
  phrasing_intents:
  - id: put_7
    intent: Replace a listing photo
    question: How do I swap out an existing photo on a listing?
  - id: delete_7
    intent: Delete a photo
    question: How do I permanently remove a photo from a property?
  - id: patch_1
    intent: Update a photo's metadata
    question: Can I change just a photo's description or display order?
  - id: getAll_7
    intent: List photos for a property or hotel
    question: What photos are attached to a property or hotel?
  - id: post_9
    intent: Upload a new photo
    question: How do I add a new photo to a property or hotel?
  - id: deleteAll
    intent: Delete several photos at once
    question: Can I remove multiple photos from a property in one request?
  phrasing_ops: 6
  slug: hostfully-photos-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Pin Codes API from Hostfully — 2 operation(s) for pin codes.
  name: Hostfully Pin Codes API
  phrasing_intents:
  - id: put_10
    intent: Update a pin code
    question: Can I change the code value of an existing pin code?
  - id: delete_13
    intent: Revoke a pin code
    question: How do I revoke a guest's pin code?
  - id: getAll_17
    intent: List pin codes for a lead or property
    question: Which pin codes have been issued to a guest?
  - id: post_14
    intent: Create a pin code for a property
    question: How do I generate a new pin code for a property?
  phrasing_ops: 4
  slug: hostfully-pin-codes-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Pricing Periods API from Hostfully — 1 operation(s) for pricing periods.
  name: Hostfully Pricing Periods API
  phrasing_intents:
  - id: findByPropertyUid_2
    intent: Get a property's pricing periods
    question: What rates are set for a property between two dates?
  - id: post_8
    intent: Create, update or remove a pricing period
    question: How do I set a new rate period for a property?
  phrasing_ops: 2
  slug: hostfully-pricing-periods-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Pricing Periods Bulk API from Hostfully — 2 operation(s) for pricing periods bulk.
  name: Hostfully Pricing Periods Bulk API
  phrasing_intents:
  - id: post_7
    intent: Submit a bulk pricing periods update
    question: How do I change many pricing periods at once?
  - id: findUpdateTaskStatusByUid
    intent: Check a bulk pricing update task
    question: Has my bulk pricing periods update finished?
  phrasing_ops: 2
  slug: hostfully-pricing-periods-bulk-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The PromoCodes API from Hostfully — 2 operation(s) for promocodes.
  name: Hostfully Promo Codes API
  phrasing_intents:
  - id: getAll_15
    intent: List promo codes
    question: Which promo codes are still valid?
  - id: post_12
    intent: Create a promo code
    question: How do I create a promo code for a property?
  - id: getOne_9
    intent: Get a promo code
    question: What are the details of one promo code?
  - id: delete_11
    intent: Delete a promo code
    question: How do I remove a promo code?
  phrasing_ops: 4
  slug: hostfully-promocodes-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Properties API from Hostfully — 2 operation(s) for properties.
  name: Hostfully Properties API
  phrasing_intents:
  - id: findByPropertyUid_1
    intent: Get a property's details
    question: What are the details of a property by its UID?
  - id: updatePropertyInFull
    intent: Replace a property's full record
    question: How do I replace every field of a property at once?
  - id: deletePropertyByUid
    intent: Delete a property
    question: How do I remove a property from the system?
  - id: updatePropertyPartially
    intent: Partially update a property
    question: Can I change just a property's name or address?
  - id: findByAgencyUid
    intent: List a property agency's properties
    question: Which properties does an agency manage?
  - id: createProperty
    intent: Create a new property
    question: How do I add a new property to an agency?
  phrasing_ops: 6
  slug: hostfully-properties-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Property Calendar API from Hostfully — 2 operation(s) for property calendar.
  name: Hostfully Property Calendar API
  phrasing_intents:
  - id: findByPropertyUid
    intent: Get one property's availability calendar
    question: Is a specific property available for a given date range?
  - id: findAll_4
    intent: Get availability calendars for several properties
    question: Can I get the availability calendars for a list of properties at once?
  phrasing_ops: 2
  slug: hostfully-property-calendar-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Property Channel Links API from Hostfully — 2 operation(s) for property channel links.
  name: Hostfully Property Channel Links API
  phrasing_intents:
  - id: getOne_5
    intent: Get a property channel link
    question: How do I see the details of one channel connection on a property?
  - id: put_6
    intent: Update a property channel link
    question: Can I change the URL of an existing channel connection?
  - id: delete_6
    intent: Remove a property channel link
    question: How do I disconnect a channel from a property?
  - id: getAll_6
    intent: List a property's channel links
    question: Which channels are connected to a property?
  - id: post_6
    intent: Connect a channel to a property
    question: How do I connect a channel to a property?
  phrasing_ops: 5
  slug: hostfully-property-channel-links-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Property Descriptions API from Hostfully — 2 operation(s) for property descriptions.
  name: Hostfully Property Descriptions API
  phrasing_intents:
  - id: put_5
    intent: Create or update a property description
    question: How do I add a short summary and notes to a property description?
  - id: delete_5
    intent: Delete a property description
    question: How do I remove a property description in a given locale?
  - id: getAll_5
    intent: Get all property descriptions
    question: What descriptions exist for a property in all locales?
  phrasing_ops: 3
  slug: hostfully-property-descriptions-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Property Ownership API from Hostfully — 1 operation(s) for property ownership.
  name: Hostfully Property Ownership API
  phrasing_intents:
  - id: getOne_4
    intent: View who owns a property
    question: Who is the owner of a given property?
  - id: delete_4
    intent: Remove the owner of a property
    question: How do I remove the owner from a property?
  - id: patch
    intent: Set or change a property's owner
    question: How do I assign a new owner to a property?
  phrasing_ops: 3
  slug: hostfully-property-ownership-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Property Pricing Rules API from Hostfully — 1 operation(s) for property pricing rules.
  name: Hostfully Property Pricing Rules API
  phrasing_intents:
  - id: findByPropertyUid_3
    intent: Get a property's pricing rules
    question: What pricing rules apply to a property?
  - id: update
    intent: Set a property's pricing rules
    question: How do I change a property's pricing rules?
  phrasing_ops: 2
  slug: hostfully-property-pricing-rules-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Property Rules API from Hostfully — 2 operation(s) for property rules.
  name: Hostfully Property Rules API
  phrasing_intents:
  - id: findByUid_1
    intent: Get a property rule
    question: What does a specific property rule contain?
  - id: updatePropertyRule
    intent: Replace a property rule
    question: How do I overwrite a property rule's configuration?
  - id: deletePropertyRule
    intent: Delete a property rule
    question: How do I remove a rule from a property?
  - id: patchPropertyRule
    intent: Partially update a property rule
    question: Can I change just part of a property rule?
  - id: findAll_3
    intent: List a property's rules
    question: Which rules are configured for a property?
  - id: createPropertyRule
    intent: Create a property rule
    question: How do I add a new rule to a property?
  phrasing_ops: 6
  slug: hostfully-property-rules-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Quote API from Hostfully — 1 operation(s) for quote.
  name: Hostfully Quote API
  phrasing_intents:
  - id: calculateQuote
    intent: Calculate a rental quote for a stay
    question: How much will a stay cost for a property over a given check-in and check-out?
  phrasing_ops: 1
  slug: hostfully-quote-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Rate Multipliers API from Hostfully — 1 operation(s) for rate multipliers.
  name: Hostfully Rate Multipliers API
  phrasing_intents:
  - id: findAll_2
    intent: Get rate multipliers for active channels
    question: What rate multipliers are set for my active channels?
  - id: updateRateMultipliers
    intent: Update rate multipliers for active channels
    question: How do I change the rate multipliers for my active channels?
  phrasing_ops: 2
  slug: hostfully-rate-multipliers-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Reviews API from Hostfully — 3 operation(s) for reviews.
  name: Hostfully Reviews API
  phrasing_intents:
  - id: getOne_3
    intent: Get a guest review
    question: What did a guest write in a specific review?
  - id: put_4
    intent: Replace a guest review
    question: How do I overwrite a guest review's content?
  - id: delete_3
    intent: Delete a guest review
    question: How do I remove a guest review?
  - id: getAll_4
    intent: List guest reviews
    question: What guest reviews have been left on a property?
  - id: post_5
    intent: Create a guest review
    question: How do I add a guest review to a property?
  - id: getStatistics
    intent: Get review statistics for a property
    question: What are the overall review ratings and counts for a property?
  phrasing_ops: 6
  slug: hostfully-reviews-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Reviews-Bulk API from Hostfully — 1 operation(s) for reviews-bulk.
  name: Hostfully Reviews Bulk API
  phrasing_intents:
  - id: post_4
    intent: Create reviews in bulk
    question: How do I import many reviews into Hostfully at once?
  phrasing_ops: 1
  slug: hostfully-reviews-bulk-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Rooms API from Hostfully — 2 operation(s) for rooms.
  name: Hostfully Rooms API
  phrasing_intents:
  - id: getOne_2
    intent: Get a room's details
    question: What type and bed counts does a specific room have?
  - id: put_2
    intent: Update a room
    question: How do I change a room's type or bathroom?
  - id: delete_2
    intent: Delete a room
    question: How do I remove a room from a property?
  - id: getAll_3
    intent: List a property's rooms
    question: What rooms are on a property?
  - id: post_3
    intent: Create a room
    question: How do I add a new room to a property?
  phrasing_ops: 5
  slug: hostfully-rooms-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Rooms Bulk API from Hostfully — 1 operation(s) for rooms bulk.
  name: Hostfully Rooms Bulk API
  phrasing_intents:
  - id: put_3
    intent: Add or update property rooms in bulk
    question: How do I add new rooms to a property in one call?
  phrasing_ops: 1
  slug: hostfully-rooms-bulk-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Service Providers API from Hostfully — 2 operation(s) for service providers.
  name: Hostfully Service Providers API
  phrasing_intents:
  - id: getOne_1
    intent: Get a service provider
    question: What details are stored for one service provider?
  - id: put_1
    intent: Update a service provider
    question: How do I change a service provider's name or email?
  - id: delete_1
    intent: Remove a service provider
    question: How do I remove a service provider from my agency?
  - id: getAll_2
    intent: List an agency's service providers
    question: Which service providers belong to my agency?
  - id: post_2
    intent: Add a service provider
    question: How do I add a new service provider to my agency?
  phrasing_ops: 5
  slug: hostfully-service-providers-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Services API from Hostfully — 2 operation(s) for services.
  name: Hostfully Services API
  phrasing_intents:
  - id: getOne
    intent: Get a service's details
    question: What are the details of a service I added?
  - id: put
    intent: Update a service
    question: How do I change the price or duration of an existing service?
  - id: getAll_1
    intent: List services
    question: Which services does a particular agency offer?
  - id: post_1
    intent: Create a service
    question: How do I add a new service to the system?
  phrasing_ops: 4
  slug: hostfully-services-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Sub Units API from Hostfully — 1 operation(s) for sub units.
  name: Hostfully Sub Units API
  phrasing_intents:
  - id: getAll
    intent: List an agency's sub-units
    question: Which sub-units does an agency have?
  phrasing_ops: 1
  slug: hostfully-sub-units-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Tags API from Hostfully — 1 operation(s) for tags.
  name: Hostfully Tags API
  phrasing_intents:
  - id: TagsByObject
    intent: List tags on an object
    question: What tags are set on a listing or booking?
  - id: SetTagsForObject
    intent: Set all tags on an object
    question: How do I replace all the tags on a listing?
  - id: RemoveTagForObject
    intent: Remove a tag from an object
    question: How do I remove one tag from a listing?
  phrasing_ops: 3
  slug: hostfully-tags-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Threads API from Hostfully — 2 operation(s) for threads.
  name: Hostfully Threads API
  phrasing_intents:
  - id: findThreadByUid
    intent: Get a messaging thread
    question: How do I look up one messaging thread by its ID?
  - id: findThreads
    intent: List messaging threads
    question: Which messaging threads exist for a lead or agency?
  phrasing_ops: 2
  slug: hostfully-threads-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Transactions API from Hostfully — 2 operation(s) for transactions.
  name: Hostfully Transactions API
  phrasing_intents:
  - id: findAll_1
    intent: List transactions on an order
    question: What payments and refunds have been recorded on a booking?
  - id: create
    intent: Record a payment or refund on an order
    question: How do I record a manual payment on a booking?
  - id: findByUid
    intent: Get one transaction
    question: What are the details of a single transaction?
  phrasing_ops: 3
  slug: hostfully-transactions-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Unit types API from Hostfully — 2 operation(s) for unit types.
  name: Hostfully Unit types API
  phrasing_intents:
  - id: findByPropertyUid_4
    intent: Get a multi-unit type
    question: What are the details of a multi-unit type?
  - id: deletePropertyByUid_1
    intent: Delete a multi-unit type
    question: How do I remove a unit type from a hotel?
  - id: updatePropertyPartially_1
    intent: Update a multi-unit type
    question: Can I change the number of bedrooms in a unit type?
  - id: findByHotelUid
    intent: List a hotel's multi-unit types
    question: Which unit types does a hotel have?
  phrasing_ops: 4
  slug: hostfully-unit-types-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Units API from Hostfully — 2 operation(s) for units.
  name: Hostfully Units API
  phrasing_intents:
  - id: findUnitByUid
    intent: Get a multi-unit property's unit
    question: What are the details of a unit in a multi-unit property?
  - id: findUnitsByUnitType
    intent: List units of a unit type
    question: Which units belong to a given unit type?
  phrasing_ops: 2
  slug: hostfully-units-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Version API from Hostfully — 2 operation(s) for version.
  name: Hostfully Version API
  phrasing_intents:
  - id: updateApiVersion
    intent: Upgrade the API version
    question: How do I move my integration to a newer API version?
  - id: currentApiVersion
    intent: Get the current API version
    question: Which API version is my integration currently on?
  phrasing_ops: 2
  slug: hostfully-version-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Webhooks API from Hostfully — 2 operation(s) for webhooks.
  name: Hostfully Webhooks API
  phrasing_intents:
  - id: findAll
    intent: List webhooks for an agency or integration
    question: Which webhooks are configured for my agency?
  - id: post
    intent: Create a webhook
    question: How do I register a callback URL for a webhook?
  - id: findByWebhookUid
    intent: Get a webhook's details
    question: What URL and event type does a given webhook use?
  - id: delete
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 4
  slug: hostfully-webhooks-api
- baseURL: https://sandbox-api.hostfully.com
  baseurl_source: spec
  description: The Graph QL API from Hostfully — 1 operation(s) for graph ql.
  name: Hostfully Graph QL API
  phrasing_intents:
  - id: execute
    intent: Run a GraphQL query or mutation
    question: How do I run a GraphQL query against the v3.3 API?
  phrasing_ops: 1
  slug: hostfully-graph-ql-api
artifact_total: 147
common:
- group: other
  href: https://artifacts.apis.io/hostfully/capabilities/hostfully-capability-edges.yml
  title: Hostfully Business Capability Map
  type: CapabilityMap
  url: capabilities/hostfully-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hostfully/plans/hostfully-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hostfully-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hostfully/agentic-access/hostfully-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hostfully-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hostfully/rules/hostfully-rules.yml
  title: ''
  type: Spectral
  url: rules/hostfully-rules.yml
- group: design
  href: https://artifacts.apis.io/hostfully/json-ld/hostfully-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hostfully-context.jsonld
- group: design
  href: https://artifacts.apis.io/hostfully/vocabulary/hostfully-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hostfully-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hostfully/data-model/hostfully-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hostfully-data-model.yml
- group: design
  href: https://artifacts.apis.io/hostfully/errors/hostfully-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hostfully-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hostfully/conformance/hostfully-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hostfully-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hostfully/llms/hostfully-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hostfully-llms.txt
- group: auth
  href: https://artifacts.apis.io/hostfully/well-known/hostfully-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hostfully-help-security.txt
- group: agent
  href: https://artifacts.apis.io/hostfully/well-known/hostfully-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hostfully-well-known.yml
- group: other
  href: https://artifacts.apis.io/hostfully/hosts/hostfully-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hostfully-hosts.yml
- group: build
  href: https://artifacts.apis.io/hostfully/integrations/hostfully-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hostfully-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hostfully/vendors/hostfully-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hostfully-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hostfully.com/newsroom/
- group: auth
  href: https://artifacts.apis.io/hostfully/authentication/hostfully-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hostfully-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hostfully/security/hostfully-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hostfully-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hostfully.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.hostfully.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hostfully.com/reference/getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.hostfully.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hostfully.com/pricing/property-management-software/
- group: commercial
  title: Hostfully Property Management Software Plans
  type: Plans
  url: ''
- group: operate
  title: ''
  type: RateLimits
  url: https://dev.hostfully.com/reference/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hostfully
- group: other
  title: ''
  type: ChannelManager
  url: https://www.hostfully.com/property-management-software/features/channel-manager/
- group: other
  title: ''
  type: Product
  url: https://www.hostfully.com/property-management-software/
- group: other
  title: ''
  type: Product
  url: https://www.hostfully.com/digital-guidebooks/
- group: other
  title: ''
  type: Features
  url: https://www.hostfully.com/property-management-software/features/open-api/
- group: other
  title: ''
  type: Features
  url: https://www.hostfully.com/property-management-software/features/direct-booking-site/
- group: build
  title: ''
  type: Integrations
  url: https://www.hostfully.com/integrations/
- group: company
  title: ''
  type: Partners
  url: https://www.hostfully.com/partners/
- group: company
  title: ''
  type: Blog
  url: https://www.hostfully.com/blog/
- group: operate
  title: ''
  type: Contact
  url: https://www.hostfully.com/contact/
- group: company
  title: ''
  type: About
  url: https://www.hostfully.com/about/
- group: company
  title: ''
  type: Careers
  url: https://www.hostfully.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hostfully.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hostfully.com/privacy-policy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hostfully
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/hostfully
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Hostfully
- group: commercial
  href: https://artifacts.apis.io/hostfully/terms/hostfully-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hostfully-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hostfully/privacy/hostfully-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hostfully-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hostfully/eligibility/hostfully-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hostfully-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hostfully/data-license/hostfully-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hostfully-data-license.yml
created: '2026-05-25'
description: Hostfully is a San Francisco-based short-term rental (STR) property management platform serving vacation rental managers, property managers, and hospitality operators worldwide. The Hostfully Property Management Platform (PMP) provides a channel manager that syncs listings across 60+ booking channels including Airbnb, Vrbo, and Booking.com (where Hostfully holds preferred/elite partner status), a central calendar, unified inbox with InboxAI for guest communication, direct booking site builder, automation and task management, multi-unit and group-booking management, payment processing via Stripe/PayPal/VRP, owner portal, mobile apps for iOS and Android, and digital guidebooks. The platform manages 62,000+ properties for 40,000+ customers, processing 96,000+ bookings monthly. Hostfully exposes a developer-grade public REST API (v3.3) and a GraphQL API for partners and property managers, supporting OAuth 2.0 authorization-code, basic auth, and X-HOSTFULLY-APIKEY authentication,
  cursor-based pagination, webhooks for agency/booking/property/messaging/custom-data events, and a 10,000 calls/hour per-client rate limit. The API is offered as an add-on across the Growth, Pro, and Enterprise Property Management Software plans.
features:
- REST API v3.3 covering Properties, Leads, Bookings, Group Bookings, Orders, Fees, Owner Adjustments, Messaging, Webhooks, Photos, Amenities, Jobs, Custom Data, Agencies, Employees, Owners, Guests, and Reviews
- GraphQL API endpoint for shaped queries and mutations across the property-management domain
- OAuth 2.0 Authorization Code Flow for partner-to-customer authorization
- X-HOSTFULLY-APIKEY header authentication for direct account access
- Basic Auth for partner OAuth token exchange
- 10,000 calls per hour per client rate limit with x-ratelimit-* response headers
- Cursor-based pagination across list endpoints
- Sandbox environment for partner integration testing prior to production approval
- Webhooks for booking, property, messaging, custom-data, pincode, and partner-channel events with POST_JSON or POST_FORM callback formats
- Multi-unit (hotel) property management with master/sub-unit hierarchy
- Group bookings spanning multi-unit properties with main-lead and sub-lead structure
- Channel manager integrations with Airbnb, Vrbo, Booking.com, and 60+ OTAs (Hostfully holds Preferred/Elite Partner status)
- 100+ third-party software partner integrations (dynamic pricing, smart locks, cleaning, accounting, CRM, analytics)
- InboxAI unified messaging across channels (email, Airbnb, Vrbo, Booking.com)
- Direct booking site builder with DBS (Direct Booking System) settings exposed via API
- Per-property monthly subscription pricing across Growth ($15), Pro ($25), and Enterprise (custom) plans
- Open API offered as add-on across all PMP plans
- Digital Guidebooks product available standalone
- Screen & Protect guest screening and damage protection up to $50K
- Hostfully Devices smart-home integrations
finops:
- has_sources: true
  method: derived
  name: Hostfully Finops
  primary_unit: property
  service_category: ''
  slug: hostfully-finops
  template: false
graphqls:
- description: Hostfully GraphQL endpoint for executing queries and mutations against the same underlying property-management domain as the REST API. Useful for clients that need to shape responses, fetch multi-reso
  name: Hostfully GraphQL API
  slug: hostfully-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hostfully.png
json_schemas:
- name: AgenciesApiV3ResponseWrapper
  property_count: 2
  slug: hostfully-agencies-api-v3-response-wrapper
- name: AgencyApiV3ResponseWrapper
  property_count: 1
  slug: hostfully-agency-api-v3-response-wrapper
- name: AgencyDbsResponseWrapper
  property_count: 1
  slug: hostfully-agency-dbs-response-wrapper
- name: AmenityAddingApi3Dto
  property_count: 6
  slug: hostfully-amenity-adding-api3-dto
- name: AvailableAmenitiesApiResponseWrapper
  property_count: 2
  slug: hostfully-available-amenities-api-response-wrapper
- name: CustomAmenitiesApiResponseWrapper
  property_count: 2
  slug: hostfully-custom-amenities-api-response-wrapper
- name: CustomAmenityAddingApi3Dto
  property_count: 3
  slug: hostfully-custom-amenity-adding-api3-dto
- name: CustomAmenityApiResponseWrapper
  property_count: 1
  slug: hostfully-custom-amenity-api-response-wrapper
- name: CustomDataAddingApi3Dto
  property_count: 4
  slug: hostfully-custom-data-adding-api3-dto
- name: CustomDataApiResponseWrapperCustomDataApi3_1Dto
  property_count: 1
  slug: hostfully-custom-data-api-response-wrapper-custom-data-api3-1-dto
- name: CustomDataApi3ResponseWrapperCustomDataApi3_1Dto
  property_count: 2
  slug: hostfully-custom-data-api3-response-wrapper-custom-data-api3-1-dto
- name: CustomDataFieldAddingApi3Dto
  property_count: 8
  slug: hostfully-custom-data-field-adding-api3-dto
- name: CustomDataFieldApiResponseWrapper
  property_count: 1
  slug: hostfully-custom-data-field-api-response-wrapper
- name: CustomDataV32ResponseWrapper
  property_count: 3
  slug: hostfully-custom-data-v32-response-wrapper
- name: DbsPropertyDtoWrapper
  property_count: 1
  slug: hostfully-dbs-property-dto-wrapper
- name: EmployeeApiResponseWrapper
  property_count: 1
  slug: hostfully-employee-api-response-wrapper
- name: EmployeeApi3UpdatingDto
  property_count: 6
  slug: hostfully-employee-api3-updating-dto
- name: EmployeesApiResponseWrapper
  property_count: 2
  slug: hostfully-employees-api-response-wrapper
- name: ExtraGuestsApiV3ResponseWrapper
  property_count: 2
  slug: hostfully-extra-guests-api-v3-response-wrapper
- name: FeeSavingApi3_3Dto
  property_count: 18
  slug: hostfully-fee-saving-api3-3-dto
- name: GuestsApi3ResponseWrapper
  property_count: 2
  slug: hostfully-guests-api3-response-wrapper
- name: HotelApi3_1PaginatedListWrapper
  property_count: 3
  slug: hostfully-hotel-api3-1-paginated-list-wrapper
- name: HotelApi3_1SingleResourceWrapper
  property_count: 1
  slug: hostfully-hotel-api3-1-single-resource-wrapper
- name: HotelCreationRequestApi3_1Dto
  property_count: 9
  slug: hostfully-hotel-creation-request-api3-1-dto
- name: HotelUpdateRequestApi3_1Dto
  property_count: 8
  slug: hostfully-hotel-update-request-api3-1-dto
- name: ICalsApiResponseWrapper
  property_count: 2
  slug: hostfully-icals-api-response-wrapper
- name: JobApiResponseWrapperJobApi3_1Dto
  property_count: 1
  slug: hostfully-job-api-response-wrapper-job-api3-1-dto
- name: JobApi3_1AddingDto
  property_count: 8
  slug: hostfully-job-api3-1-adding-dto
- name: JobApi3_1UpdatingDto
  property_count: 5
  slug: hostfully-job-api3-1-updating-dto
- name: JobsApiResponseWrapperJobApi3_1Dto
  property_count: 2
  slug: hostfully-jobs-api-response-wrapper-job-api3-1-dto
- name: LeadApiV3_1AlterationRequestDto
  property_count: 11
  slug: hostfully-lead-api-v3-1-alteration-request-dto
- name: LeadApiV3_1CreationDto
  property_count: 16
  slug: hostfully-lead-api-v3-1-creation-dto
- name: LeadApiV3GroupBookingCreationDto
  property_count: 18
  slug: hostfully-lead-api-v3-group-booking-creation-dto
- name: LeadApiV3GroupBookingDto
  property_count: 23
  slug: hostfully-lead-api-v3-group-booking-dto
- name: LeadApiV3PatchDto
  property_count: 3
  slug: hostfully-lead-api-v3-patch-dto
- name: LeadApiV3RentalConditionsDto
  property_count: 1
  slug: hostfully-lead-api-v3-rental-conditions-dto
- name: LeadApi3ListOfResourcesResponseLeadApiV3_1Dto
  property_count: 3
  slug: hostfully-lead-api3-list-of-resources-response-lead-api-v3-1-dto
- name: LeadApi3ListOfResourcesResponseLeadApiV3GroupBookingDto
  property_count: 3
  slug: hostfully-lead-api3-list-of-resources-response-lead-api-v3-group-booking-dto
- name: MessageCreationApi3_2Dto
  property_count: 4
  slug: hostfully-message-creation-api3-2-dto
- name: MessagesApiListOfResourcesResponseWrapperMessagesApi3_2ResponseDto
  property_count: 3
  slug: hostfully-messages-api-list-of-resources-response-wrapper-messages-api3-2-response-dto
- name: MessagesApiResponseWrapperMessagesApi3_2ResponseDto
  property_count: 1
  slug: hostfully-messages-api-response-wrapper-messages-api3-2-response-dto
- name: OrderAdjustmentItemAddingApi3Dto
  property_count: 4
  slug: hostfully-order-adjustment-item-adding-api3-dto
- name: OrderAdjustmentItemApi3ResponseWrapper
  property_count: 1
  slug: hostfully-order-adjustment-item-api3-response-wrapper
- name: OrderAdjustmentsResponseWrapper
  property_count: 2
  slug: hostfully-order-adjustments-response-wrapper
- name: OrdersApiResponseWrapper
  property_count: 2
  slug: hostfully-orders-api-response-wrapper
- name: OwnerAdjustmentApiResponseWrapper
  property_count: 1
  slug: hostfully-owner-adjustment-api-response-wrapper
- name: OwnerAdjustmentSavingApi3Dto
  property_count: 10
  slug: hostfully-owner-adjustment-saving-api3-dto
- name: OwnerAdjustmentsApiResponseWrapper
  property_count: 2
  slug: hostfully-owner-adjustments-api-response-wrapper
- name: OwnerApiResponseWrapper
  property_count: 1
  slug: hostfully-owner-api-response-wrapper
- name: OwnerUpdatingApi3Dto
  property_count: 14
  slug: hostfully-owner-updating-api3-dto
- name: OwnersApiResponseWrapper
  property_count: 2
  slug: hostfully-owners-api-response-wrapper
- name: PhotoAddingApi3Dto
  property_count: 7
  slug: hostfully-photo-adding-api3-dto
- name: PhotoApiResponseWrapper
  property_count: 1
  slug: hostfully-photo-api-response-wrapper
- name: PhotoUpdatingApi3Dto
  property_count: 4
  slug: hostfully-photo-updating-api3-dto
- name: PhotosApiResponseWrapper
  property_count: 2
  slug: hostfully-photos-api-response-wrapper
- name: PinCodeAddingApi3_1Dto
  property_count: 8
  slug: hostfully-pin-code-adding-api3-1-dto
- name: PinCodeApi3ResponseWrapperPinCodeApi3_1Dto
  property_count: 1
  slug: hostfully-pin-code-api3-response-wrapper-pin-code-api3-1-dto
- name: PinCodesApi3ResponseWrapperPinCodeApi3_1Dto
  property_count: 2
  slug: hostfully-pin-codes-api3-response-wrapper-pin-code-api3-1-dto
- name: PricingPeriodApiResponseWrapper
  property_count: 1
  slug: hostfully-pricing-period-api-response-wrapper
- name: PricingPeriodModificationApi3Dto
  property_count: 2
  slug: hostfully-pricing-period-modification-api3-dto
- name: PricingPeriodsApiResponseWrapper
  property_count: 2
  slug: hostfully-pricing-periods-api-response-wrapper
- name: PricingPeriodsBulkUpdatesApi3Dto
  property_count: 1
  slug: hostfully-pricing-periods-bulk-updates-api3-dto
- name: PropertiesCreationApi3Dto
  property_count: 37
  slug: hostfully-properties-creation-api3-dto
- name: PropertiesPatchApi3Dto
  property_count: 38
  slug: hostfully-properties-patch-api3-dto
- name: PropertiesSavingApi3Dto
  property_count: 38
  slug: hostfully-properties-saving-api3-dto
- name: UnitTypeApi3_1UpdateRequestDto
  property_count: 36
  slug: hostfully-unit-type-api3-1-update-request-dto
jsonld:
- class_count: 120
  name: Hostfully Context
  property_count: 267
  slug: hostfully-context
layout: provider
modified: '2026-05-25'
name: Hostfully
nav: Providers
network: true
overview: 'Hostfully publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 53 APIs, including Agencies API, Amenities API, Available Amenities API, and 50 more. Tagged areas include Short-Term Rental, Vacation Rentals, Property Management, PMS, and Hospitality.


  The Hostfully catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hostfully''s developer surface includes authentication, documentation, pricing, engineering blog, YouTube channel, and 40 more developer resources.'
plans:
- name: Hostfully Plans Pricing
  plan_count: 3
  slug: hostfully-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Hostfully API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 3
  slug: hostfully-rules
score:
  band: developing
  composite: 52.4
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
    base: 51.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.4
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 37.2
    discoverability: 76.8
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 51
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
screenshot: https://apis.io/screenshots/hostfully/hostfully-2026-06-20T182842.png
security:
- kind: authentication
  name: Hostfully Authentication
  slug: hostfully-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Hostfully Domain Security
  slug: hostfully-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hostfully
tags:
- Short-Term Rental
- Vacation Rentals
- Property Management
- PMS
- Hospitality
- Channel Manager
- Direct Booking
- Real Estate
- Travel
- Booking
- Reservations
- Guest Communication
- Webhook
- GraphQL
- OAuth
- Authentication
website: https://www.hostfully.com
---
