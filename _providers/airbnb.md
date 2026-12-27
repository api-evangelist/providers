---
access_model:
  confidence: medium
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Airbnb Agentic Access
  operation_count: 34
  slug: airbnb-agentic-access
  summary_line: 34 operations · 19 acting
api_count: 2
apis:
- baseURL: https://api.airbnb.com
  baseurl_source: declared
  description: The Airbnb Webhooks API enables connectivity partners to receive real-time notifications when events occur on the Airbnb platform. It supports webhook subscriptions for reservation changes, message cr
  name: Airbnb Webhooks API
  slug: webhooks-api
- baseURL: https://api.airbnb.com
  baseurl_source: declared
  description: Operations for managing guest bookings for experiences, including confirmations, cancellations, and attendee details.
  name: airbnb Bookings API
  phrasing_intents:
  - id: listBookings
    intent: List experience bookings
    question: Which experience bookings has my partner account managed?
  - id: getBooking
    intent: Get an experience booking
    question: What are the attendee details and schedule for a booking?
  - id: confirmBooking
    intent: Confirm a pending experience booking
    question: How do I confirm a pending booking so attendees can be added to the schedule?
  - id: cancelBooking
    intent: Cancel an experience booking
    question: Can I cancel a booking and record a reason?
  phrasing_ops: 4
  slug: airbnb-bookings-api
- baseURL: https://api.airbnb.com
  baseurl_source: declared
  description: Operations for managing listing availability, pricing, and calendar synchronization across platforms.
  name: airbnb Calendar API
  phrasing_intents:
  - id: getListingCalendar
    intent: Get a listing's availability calendar
    question: What dates are available for a listing over a date range?
  - id: updateListingCalendar
    intent: Update a listing's availability and pricing
    question: How do I block dates on a listing's calendar?
  phrasing_ops: 2
  slug: airbnb-calendar-api
- baseURL: https://api.airbnb.com
  baseurl_source: declared
  description: Operations for sending and retrieving messages between experience hosts and booked guests.
  name: airbnb Experience Messages API
  phrasing_intents:
  - id: listBookingMessages
    intent: Read messages exchanged on a booking
    question: What has the guest and host said to each other about an experience booking?
  - id: sendBookingMessage
    intent: Message a guest about an experience booking
    question: How does a host message a guest about an experience booking?
  phrasing_ops: 2
  slug: airbnb-experience-messages-api
- baseURL: https://api.airbnb.com
  baseurl_source: declared
  description: Operations for creating, reading, updating, and managing experience and activity listings on Airbnb.
  name: airbnb Experiences API
  phrasing_intents:
  - id: listExperiences
    intent: List my experience listings
    question: Which experiences have I listed on Airbnb?
  - id: createExperience
    intent: List an experience
    question: How do I list a new experience on Airbnb?
  - id: getExperience
    intent: Get an experience listing
    question: What are the full details of one experience listing?
  - id: updateExperience
    intent: Update an experience listing
    question: Can I change the description or pricing of an existing experience?
  - id: deleteExperience
    intent: Delete an experience listing
    question: How do I remove an experience listing from Airbnb?
  phrasing_ops: 5
  slug: airbnb-experiences-api
- baseURL: https://api.airbnb.com
  baseurl_source: declared
  description: Operations for creating, reading, updating, and managing property listings on Airbnb, including descriptions, amenities, and photos.
  name: airbnb Listings API
  phrasing_intents:
  - id: listListings
    intent: List my partner listings
    question: Which property listings do I manage as a partner?
  - id: createListing
    intent: Create a new property listing
    question: How do I add a new vacation rental listing?
  - id: getListing
    intent: Get a listing's details
    question: What are the description, amenities and availability of a listing?
  - id: updateListing
    intent: Update a listing
    question: How do I change the amenities on an existing listing?
  - id: deleteListing
    intent: Delete a listing
    question: How do I remove a listing from the platform?
  phrasing_ops: 5
  slug: airbnb-listings-api
- baseURL: https://api.airbnb.com
  baseurl_source: declared
  description: Operations for sending and retrieving guest and host messages within reservation threads.
  name: airbnb Messages API
  phrasing_intents:
  - id: listReservationMessages
    intent: Read messages exchanged on a reservation
    question: What has been said between the host and guest on a reservation?
  - id: sendReservationMessage
    intent: Message a guest about a reservation
    question: How do I send a message to a guest about their booking?
  phrasing_ops: 2
  slug: airbnb-messages-api
- baseURL: https://api.airbnb.com
  baseurl_source: declared
  description: Operations for uploading, updating, and managing listing photos.
  name: airbnb Photos API
  phrasing_intents:
  - id: listListingPhotos
    intent: List a listing's photos
    question: What photos are on a vacation rental listing?
  - id: uploadListingPhoto
    intent: Upload a photo to a listing
    question: How do I add a new photo to a vacation rental listing?
  - id: deleteListingPhoto
    intent: Remove a photo from a listing
    question: How do I delete a photo from a vacation rental listing?
  phrasing_ops: 3
  slug: airbnb-photos-api
- baseURL: https://api.airbnb.com
  baseurl_source: declared
  description: Operations for managing reservations, including accepting, declining, and retrieving booking details.
  name: airbnb Reservations API
  phrasing_intents:
  - id: listReservations
    intent: List partner-managed reservations
    question: Which reservations do I manage as a partner?
  - id: getReservation
    intent: Get a reservation's details
    question: What dates, price and guest does a reservation cover?
  - id: acceptReservation
    intent: Accept a pending reservation
    question: How do I confirm a guest's pending reservation?
  - id: denyReservation
    intent: Deny a pending reservation
    question: Can I turn down a guest's pending reservation and tell them why?
  - id: cancelReservation
    intent: Cancel an accepted reservation
    question: Can I cancel a reservation I already accepted?
  phrasing_ops: 5
  slug: airbnb-reservations-api
- baseURL: https://api.airbnb.com
  baseurl_source: declared
  description: Operations for retrieving and responding to guest and host reviews.
  name: airbnb Reviews API
  phrasing_intents:
  - id: listReservationReviews
    intent: List reviews for a reservation
    question: Did the guest leave a review on a reservation I managed?
  - id: listListingReviews
    intent: List reviews for a listing
    question: What ratings and comments have guests left for a listing?
  phrasing_ops: 2
  slug: airbnb-reviews-api
- baseURL: https://api.airbnb.com
  baseurl_source: declared
  description: Operations for managing experience schedules, time slots, and availability for hosted activities.
  name: airbnb Schedules API
  phrasing_intents:
  - id: listExperienceSchedules
    intent: List an experience's schedule slots
    question: What time slots are available for an experience over a date range?
  - id: createExperienceSchedule
    intent: Add a scheduled time slot to an experience
    question: How do I add a new time slot to an experience?
  - id: updateExperienceSchedule
    intent: Update an experience's schedule entry
    question: Can I change the start time of an existing schedule entry?
  - id: deleteExperienceSchedule
    intent: Delete an experience's schedule entry
    question: How do I remove a scheduled time slot from an experience?
  phrasing_ops: 4
  slug: airbnb-schedules-api
artifact_total: 119
asyncapis:
- description: The Airbnb Webhooks API enables connectivity partners to receive real-time notifications when events occur on the Airbnb platform. It supports webhook subscriptions for reservation changes, message cr
  name: Airbnb Webhooks API
  slug: airbnb-webhooks-asyncapi
collections:
- collection_type: open
  name: Airbnb Activities API
  slug: open-airbnb-activities-api
- collection_type: open
  name: Airbnb Activities Bookings API
  slug: open-airbnb-bookings-api
- collection_type: open
  name: Airbnb Activities Bookings Calendar API
  slug: open-airbnb-calendar-api
- collection_type: open
  name: Airbnb Activities Bookings Experience Messages API
  slug: open-airbnb-experience-messages-api
- collection_type: open
  name: Airbnb Activities Bookings Experiences API
  slug: open-airbnb-experiences-api
- collection_type: open
  name: Airbnb Homes API
  slug: open-airbnb-homes-api
- collection_type: open
  name: Airbnb Activities Bookings Listings API
  slug: open-airbnb-listings-api
- collection_type: open
  name: Airbnb Activities Bookings Messages API
  slug: open-airbnb-messages-api
- collection_type: open
  name: Airbnb Activities Bookings Photos API
  slug: open-airbnb-photos-api
- collection_type: open
  name: Airbnb Activities Bookings Reservations API
  slug: open-airbnb-reservations-api
- collection_type: open
  name: Airbnb Activities Bookings Schedules API
  slug: open-airbnb-schedules-api
common:
- group: agent
  href: https://artifacts.apis.io/airbnb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/airbnb/rules/airbnb-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/airbnb-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/airbnb/rules/airbnb-rules.yml
  title: ''
  type: Spectral
  url: rules/airbnb-rules.yml
- group: design
  href: https://artifacts.apis.io/airbnb/rules/airbnb-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/airbnb-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/airbnb/rules/airbnb-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/airbnb-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/airbnb/vocabulary/airbnb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/airbnb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/airbnb/asyncapi/airbnb-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/airbnb-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/airbnb/data-model/airbnb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airbnb-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/airbnb#overview
- group: design
  href: https://artifacts.apis.io/airbnb/errors/airbnb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airbnb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airbnb/conformance/airbnb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airbnb-conformance.yml
- group: other
  href: https://artifacts.apis.io/airbnb/overlays/airbnb-bookings-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airbnb-bookings-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/airbnb/well-known/airbnb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airbnb-security.txt
- group: auth
  href: https://artifacts.apis.io/airbnb/well-known/airbnb-communitycenter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airbnb-communitycenter-security.txt
- group: auth
  href: https://artifacts.apis.io/airbnb/well-known/airbnb-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airbnb-api-security.txt
- group: agent
  href: https://artifacts.apis.io/airbnb/well-known/airbnb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airbnb-well-known.yml
- group: other
  href: https://artifacts.apis.io/airbnb/hosts/airbnb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airbnb-hosts.yml
- group: build
  href: https://artifacts.apis.io/airbnb/integrations/airbnb-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/airbnb-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/airbnb/vendors/airbnb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airbnb-vendors.yml
- group: build
  href: https://artifacts.apis.io/airbnb/packages/airbnb-packages.yml
  title: ''
  type: SDKs
  url: packages/airbnb-packages.yml
- group: build
  href: https://artifacts.apis.io/airbnb/packages/airbnb-packages.yml
  title: ''
  type: Packages
  url: packages/airbnb-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.airbnb.com/help
- group: start
  title: ''
  type: SignUp
  url: https://www.airbnb.com/signup_login
- group: commercial
  href: https://artifacts.apis.io/airbnb/plans/airbnb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airbnb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airbnb/rate-limits/airbnb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airbnb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airbnb/finops/airbnb-finops.yml
  title: ''
  type: FinOps
  url: finops/airbnb-finops.yml
- group: other
  href: https://artifacts.apis.io/airbnb/capabilities/airbnb-capability-edges.yml
  title: airbnb Business Capability Map
  type: CapabilityMap
  url: capabilities/airbnb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/airbnb/agentic-access/airbnb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airbnb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/airbnb/security/airbnb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airbnb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airbnb/security/airbnb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airbnb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/airbnb/authentication/airbnb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airbnb-authentication.yml
- group: auth
  href: https://artifacts.apis.io/airbnb/scopes/airbnb-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/airbnb-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.airbnb.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.withairbnb.com/
- group: design
  href: https://artifacts.apis.io/airbnb/json-ld/airbnb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/airbnb-context.jsonld
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-listing-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-listing-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-reservation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-reservation-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-webhook-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-webhook-event-schema.json
- group: build
  title: ''
  type: GitHub
  url: https://github.com/airbnb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airbnb
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/airbnb
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airbnb.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airbnb.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://airbnb.statuspage.io/
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-address-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-address-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-booking-guest-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-booking-guest-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-booking-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-booking-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-calendar-day-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-calendar-day-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-calendar-operation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-calendar-operation-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-experience-create-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-experience-create-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-experience-host-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-experience-host-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-experience-location-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-experience-location-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-experience-message-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-experience-message-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-experience-photo-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-experience-photo-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-experience-pricing-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-experience-pricing-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-experience-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-experience-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-experience-update-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-experience-update-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-guest-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-guest-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-listing-create-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-listing-create-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-listing-update-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-listing-update-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-message-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-message-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-photo-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-photo-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-pricing-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-pricing-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-review-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-review-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-schedule-create-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-schedule-create-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-schedule-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-schedule-schema.json
- group: docs
  href: https://artifacts.apis.io/airbnb/json-schema/airbnb-schedule-update-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/airbnb-schedule-update-schema.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-address-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-address-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-booking-guest-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-booking-guest-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-booking-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-booking-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-calendar-day-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-calendar-day-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-calendar-operation-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-calendar-operation-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-experience-create-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-experience-create-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-experience-host-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-experience-host-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-experience-location-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-experience-location-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-experience-message-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-experience-message-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-experience-photo-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-experience-photo-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-experience-pricing-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-experience-pricing-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-experience-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-experience-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-experience-update-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-experience-update-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-guest-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-guest-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-listing-create-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-listing-create-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-listing-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-listing-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-listing-update-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-listing-update-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-message-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-message-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-photo-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-photo-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-pricing-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-pricing-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-reservation-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-reservation-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-review-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-review-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-schedule-create-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-schedule-create-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-schedule-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-schedule-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-schedule-update-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-schedule-update-structure.json
- group: design
  href: https://artifacts.apis.io/airbnb/json-structure/airbnb-webhook-event-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/airbnb-webhook-event-structure.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-address-example.json
  title: ''
  type: Examples
  url: examples/airbnb-address-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-booking-example.json
  title: ''
  type: Examples
  url: examples/airbnb-booking-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-booking-guest-example.json
  title: ''
  type: Examples
  url: examples/airbnb-booking-guest-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-calendar-day-example.json
  title: ''
  type: Examples
  url: examples/airbnb-calendar-day-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-calendar-operation-example.json
  title: ''
  type: Examples
  url: examples/airbnb-calendar-operation-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-experience-create-example.json
  title: ''
  type: Examples
  url: examples/airbnb-experience-create-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-experience-example.json
  title: ''
  type: Examples
  url: examples/airbnb-experience-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-experience-host-example.json
  title: ''
  type: Examples
  url: examples/airbnb-experience-host-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-experience-location-example.json
  title: ''
  type: Examples
  url: examples/airbnb-experience-location-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-experience-message-example.json
  title: ''
  type: Examples
  url: examples/airbnb-experience-message-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-experience-photo-example.json
  title: ''
  type: Examples
  url: examples/airbnb-experience-photo-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-experience-pricing-example.json
  title: ''
  type: Examples
  url: examples/airbnb-experience-pricing-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-experience-update-example.json
  title: ''
  type: Examples
  url: examples/airbnb-experience-update-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-guest-example.json
  title: ''
  type: Examples
  url: examples/airbnb-guest-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-listing-create-example.json
  title: ''
  type: Examples
  url: examples/airbnb-listing-create-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-listing-example.json
  title: ''
  type: Examples
  url: examples/airbnb-listing-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-listing-update-example.json
  title: ''
  type: Examples
  url: examples/airbnb-listing-update-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-message-example.json
  title: ''
  type: Examples
  url: examples/airbnb-message-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-photo-example.json
  title: ''
  type: Examples
  url: examples/airbnb-photo-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-pricing-example.json
  title: ''
  type: Examples
  url: examples/airbnb-pricing-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-reservation-example.json
  title: ''
  type: Examples
  url: examples/airbnb-reservation-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-review-example.json
  title: ''
  type: Examples
  url: examples/airbnb-review-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-schedule-create-example.json
  title: ''
  type: Examples
  url: examples/airbnb-schedule-create-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-schedule-example.json
  title: ''
  type: Examples
  url: examples/airbnb-schedule-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-schedule-update-example.json
  title: ''
  type: Examples
  url: examples/airbnb-schedule-update-example.json
- group: build
  href: https://artifacts.apis.io/airbnb/examples/airbnb-webhook-event-example.json
  title: ''
  type: Examples
  url: examples/airbnb-webhook-event-example.json
- group: design
  href: https://artifacts.apis.io/airbnb/rules/airbnb-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/airbnb-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/airbnb/vocabulary/airbnb-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/airbnb-vocabulary.yaml
- group: other
  href: https://artifacts.apis.io/airbnb/privacy/airbnb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airbnb-privacy-policy.yml
coverage:
  checked: '2026-12-07'
  detail: OpenAPI spec requires partner login, redirecting to Airbnb login page.
  evidence:
  - status: 200
    url: https://developer.withairbnb.com/homes/openapi.json
  reason: auth-required
  state: gated
description: Airbnb is a global online marketplace that connects hosts offering unique homes, apartments, and experiences with travelers seeking accommodations worldwide. Through its developer platform, approved partners such as property management systems, channel managers, and experience providers can integrate via APIs to create, update, and retrieve listings, manage reservations and calendars, handle messaging and reviews, and receive webhook notifications for real‑time events. The platform emphasizes secure, partner‑only access to ensure reliable and high‑quality travel experiences for guests and hosts alike.
examples:
- key_count: 7
  name: Airbnb Address Example
  slug: airbnb-address-example
- key_count: 9
  name: Airbnb Booking Example
  slug: airbnb-booking-example
- key_count: 5
  name: Airbnb Booking Guest Example
  slug: airbnb-booking-guest-example
- key_count: 6
  name: Airbnb Calendar Day Example
  slug: airbnb-calendar-day-example
- key_count: 6
  name: Airbnb Calendar Operation Example
  slug: airbnb-calendar-operation-example
- key_count: 10
  name: Airbnb Experience Create Example
  slug: airbnb-experience-create-example
- key_count: 9
  name: Airbnb Experience Example
  slug: airbnb-experience-example
- key_count: 5
  name: Airbnb Experience Host Example
  slug: airbnb-experience-host-example
- key_count: 6
  name: Airbnb Experience Location Example
  slug: airbnb-experience-location-example
- key_count: 5
  name: Airbnb Experience Message Example
  slug: airbnb-experience-message-example
- key_count: 4
  name: Airbnb Experience Photo Example
  slug: airbnb-experience-photo-example
- key_count: 3
  name: Airbnb Experience Pricing Example
  slug: airbnb-experience-pricing-example
- key_count: 10
  name: Airbnb Experience Update Example
  slug: airbnb-experience-update-example
- key_count: 7
  name: Airbnb Guest Example
  slug: airbnb-guest-example
- key_count: 14
  name: Airbnb Listing Create Example
  slug: airbnb-listing-create-example
- key_count: 12
  name: Airbnb Listing Example
  slug: airbnb-listing-example
- key_count: 13
  name: Airbnb Listing Update Example
  slug: airbnb-listing-update-example
- key_count: 6
  name: Airbnb Message Example
  slug: airbnb-message-example
- key_count: 6
  name: Airbnb Photo Example
  slug: airbnb-photo-example
- key_count: 5
  name: Airbnb Pricing Example
  slug: airbnb-pricing-example
- key_count: 10
  name: Airbnb Reservation Example
  slug: airbnb-reservation-example
- key_count: 7
  name: Airbnb Review Example
  slug: airbnb-review-example
- key_count: 3
  name: Airbnb Schedule Create Example
  slug: airbnb-schedule-create-example
- key_count: 9
  name: Airbnb Schedule Example
  slug: airbnb-schedule-example
- key_count: 3
  name: Airbnb Schedule Update Example
  slug: airbnb-schedule-update-example
- key_count: 5
  name: Airbnb Webhook Event Example
  slug: airbnb-webhook-event-example
finops:
- has_sources: true
  method: generated
  name: Airbnb Finops
  primary_unit: ''
  service_category: Hospitality Marketplace
  slug: airbnb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airbnb.png
json_schemas:
- name: Address
  property_count: 7
  slug: airbnb-address
- name: BookingGuest
  property_count: 5
  slug: airbnb-booking-guest
- name: Booking
  property_count: 12
  slug: airbnb-booking
- name: CalendarDay
  property_count: 6
  slug: airbnb-calendar-day
- name: CalendarOperation
  property_count: 6
  slug: airbnb-calendar-operation
- name: ExperienceCreate
  property_count: 10
  slug: airbnb-experience-create
- name: ExperienceHost
  property_count: 5
  slug: airbnb-experience-host
- name: ExperienceLocation
  property_count: 6
  slug: airbnb-experience-location
- name: ExperienceMessage
  property_count: 5
  slug: airbnb-experience-message
- name: ExperiencePhoto
  property_count: 4
  slug: airbnb-experience-photo
- name: ExperiencePricing
  property_count: 3
  slug: airbnb-experience-pricing
- name: Experience
  property_count: 16
  slug: airbnb-experience
- name: ExperienceUpdate
  property_count: 10
  slug: airbnb-experience-update
- name: Guest
  property_count: 6
  slug: airbnb-guest
- name: ListingCreate
  property_count: 14
  slug: airbnb-listing-create
- name: Listing
  property_count: 20
  slug: airbnb-listing
- name: ListingUpdate
  property_count: 13
  slug: airbnb-listing-update
- name: Message
  property_count: 5
  slug: airbnb-message
- name: Pagination
  property_count: 4
  slug: airbnb-pagination
- name: Photo
  property_count: 6
  slug: airbnb-photo
- name: Pricing
  property_count: 6
  slug: airbnb-pricing
- name: Reservation
  property_count: 14
  slug: airbnb-reservation
- name: Review
  property_count: 8
  slug: airbnb-review
- name: ScheduleCreate
  property_count: 3
  slug: airbnb-schedule-create
- name: Schedule
  property_count: 9
  slug: airbnb-schedule
- name: ScheduleUpdate
  property_count: 3
  slug: airbnb-schedule-update
- name: Airbnb Webhook Event
  property_count: 5
  slug: airbnb-webhook-event
json_structures:
- name: Airbnb Address Structure
  property_count: 0
  slug: airbnb-address-structure
- name: Airbnb Booking Guest Structure
  property_count: 0
  slug: airbnb-booking-guest-structure
- name: Airbnb Booking Structure
  property_count: 0
  slug: airbnb-booking-structure
- name: Airbnb Calendar Day Structure
  property_count: 0
  slug: airbnb-calendar-day-structure
- name: Airbnb Calendar Operation Structure
  property_count: 0
  slug: airbnb-calendar-operation-structure
- name: Airbnb Experience Create Structure
  property_count: 0
  slug: airbnb-experience-create-structure
- name: Airbnb Experience Host Structure
  property_count: 0
  slug: airbnb-experience-host-structure
- name: Airbnb Experience Location Structure
  property_count: 0
  slug: airbnb-experience-location-structure
- name: Airbnb Experience Message Structure
  property_count: 0
  slug: airbnb-experience-message-structure
- name: Airbnb Experience Photo Structure
  property_count: 0
  slug: airbnb-experience-photo-structure
- name: Airbnb Experience Pricing Structure
  property_count: 0
  slug: airbnb-experience-pricing-structure
- name: Airbnb Experience Structure
  property_count: 0
  slug: airbnb-experience-structure
- name: Airbnb Experience Update Structure
  property_count: 0
  slug: airbnb-experience-update-structure
- name: Airbnb Guest Structure
  property_count: 0
  slug: airbnb-guest-structure
- name: Airbnb Listing Create Structure
  property_count: 0
  slug: airbnb-listing-create-structure
- name: Airbnb Listing Structure
  property_count: 0
  slug: airbnb-listing-structure
- name: Airbnb Listing Update Structure
  property_count: 0
  slug: airbnb-listing-update-structure
- name: Airbnb Message Structure
  property_count: 0
  slug: airbnb-message-structure
- name: Airbnb Photo Structure
  property_count: 0
  slug: airbnb-photo-structure
- name: Airbnb Pricing Structure
  property_count: 0
  slug: airbnb-pricing-structure
- name: Airbnb Reservation Structure
  property_count: 0
  slug: airbnb-reservation-structure
- name: Airbnb Review Structure
  property_count: 0
  slug: airbnb-review-structure
- name: Airbnb Schedule Create Structure
  property_count: 0
  slug: airbnb-schedule-create-structure
- name: Airbnb Schedule Structure
  property_count: 0
  slug: airbnb-schedule-structure
- name: Airbnb Schedule Update Structure
  property_count: 0
  slug: airbnb-schedule-update-structure
- name: Airbnb Webhook Event Structure
  property_count: 0
  slug: airbnb-webhook-event-structure
jsonld:
- class_count: 0
  name: Airbnb Context
  property_count: 34
  slug: airbnb-context
layout: provider
modified: '2026-09-16'
name: Airbnb
nav: Providers
network: true
overview: 'Airbnb publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Webhooks API, Bookings API, Calendar API, and 8 more. Tagged areas include Reservations, Hospitality, Travel, Airbnb, and Booking.


  The Airbnb catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Airbnb''s developer surface includes support, signup flow, authentication, developer portal, GitHub presence, code examples, and 116 more developer resources.'
plans:
- name: Airbnb Plans Pricing
  plan_count: 5
  slug: airbnb-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Airbnb Rate Limits
  slug: airbnb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Airbnb — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: airbnb-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Airbnb — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: airbnb-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Airbnb API Rules
  rule_count: 69
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 4
  slug: airbnb-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Airbnb API Rules
  rule_count: 26
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 20
  slug: airbnb-spectral-rules
scopes:
- name: Airbnb Scopes
  scope_count: 13
  slug: airbnb-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.26
  coverage:
    artifact_dirs: 39
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 77.2
    developer_ergonomics: 34.3
    discoverability: 71.4
    operational_transparency: 40.5
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airbnb/airbnb-2026-06-20T171418.png
security:
- kind: authentication
  name: Airbnb Authentication
  slug: airbnb-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Airbnb Domain Security
  slug: airbnb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Airbnb Vulnerability Disclosure
  slug: airbnb-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: airbnb-cancel-booking
  slug: airbnb-cancel-booking
  url: https://artifacts.apis.io/airbnb/skills/airbnb-cancel-booking.md
- name: airbnb-experiences-list-and-get
  slug: airbnb-experiences-list-and-get
  url: https://artifacts.apis.io/airbnb/skills/airbnb-experiences-list-and-get.md
- name: airbnb-messages-workflow
  slug: airbnb-messages-workflow
  url: https://artifacts.apis.io/airbnb/skills/airbnb-messages-workflow.md
- name: airbnb-reservation-accept
  slug: airbnb-reservation-accept
  url: https://artifacts.apis.io/airbnb/skills/airbnb-reservation-accept.md
slug: airbnb
tags:
- Reservations
- Hospitality
- Travel
- Airbnb
- Booking
website: https://www.airbnb.com/
---
