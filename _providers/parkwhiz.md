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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: ParkWhiz Agentic Access
  operation_count: 36
  slug: parkwhiz-agentic-access
  summary_line: 36 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.parkwhiz.com/v4
  baseurl_source: declared
  description: User accounts, vehicles, and payment methods.
  name: ParkWhiz Accounts & Vehicles API
  phrasing_intents:
  - id: createAccount
    intent: Create a user account
    question: How do I sign up a new user with an email and phone?
  - id: getCurrentAccount
    intent: Get the current user's account
    question: What account details are stored for the signed-in user?
  - id: updateCurrentAccount
    intent: Update the current user's account
    question: How do I change my phone number on file?
  - id: listVehicles
    intent: List saved vehicles
    question: Which vehicles are saved to my account?
  - id: addVehicle
    intent: Add a vehicle
    question: How do I add a new car to my account?
  - id: getVehicle
    intent: Get a saved vehicle
    question: What details are stored for one of my saved cars?
  - id: updateVehicle
    intent: Update a saved vehicle
    question: How do I change the color of a car on file?
  - id: deleteVehicle
    intent: Delete a saved vehicle
    question: How do I remove a car from my account?
  phrasing_ops: 10
  slug: parkwhiz-accounts-vehicles-api
- baseURL: https://api.parkwhiz.com/v4
  baseurl_source: declared
  description: Create and manage parking reservations and parking passes.
  name: ParkWhiz Bookings API
  phrasing_intents:
  - id: listBookings
    intent: List my parking bookings
    question: What parking bookings do I have?
  - id: createBooking
    intent: Reserve parking from a quote
    question: How do I book a parking spot from a quote I already selected?
  - id: previewBooking
    intent: Preview the price of a booking
    question: What would a booking from a quote cost before I commit?
  - id: getBooking
    intent: Retrieve a booking
    question: What are the details of one of my parking bookings?
  - id: cancelBooking
    intent: Cancel a parking booking
    question: How do I cancel a parking reservation?
  - id: getBookingParkingPass
    intent: Get a booking's parking pass
    question: Where do I get the parking pass for my booking?
  - id: getBookingVehicle
    intent: Get the vehicle on a booking
    question: Which vehicle is attached to my booking?
  - id: setBookingVehicle
    intent: Attach a vehicle to a booking
    question: How do I add a car to a parking booking?
  phrasing_ops: 10
  slug: parkwhiz-bookings-api
- baseURL: https://api.parkwhiz.com/v4
  baseurl_source: declared
  description: Recurring monthly parking bookings.
  name: ParkWhiz Monthly Parking API
  phrasing_intents:
  - id: listMonthlyBookings
    intent: List monthly parking bookings
    question: Which monthly parking bookings do I have?
  - id: getMonthlyBooking
    intent: Get a monthly parking booking
    question: How do I look up one monthly parking booking?
  phrasing_ops: 2
  slug: parkwhiz-monthly-parking-api
- baseURL: https://api.parkwhiz.com/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Search bookable availability and pricing, and parking location details.
  name: ParkWhiz Quotes & Locations API
  phrasing_intents:
  - id: searchQuotes
    intent: Search bookable parking quotes
    question: Is parking available for a concert at a venue this weekend?
  - id: searchLocations
    intent: Find parking facilities in an area
    question: Where are parking facilities within a radius of a venue?
  - id: getLocation
    intent: Get a parking location
    question: What are the details of one parking location?
  - id: listLocationReviews
    intent: List reviews for a parking location
    question: What do guests say about a parking facility?
  - id: createLocationReview
    intent: Leave a review for a parking location
    question: Can I leave a guest review for a parking facility?
  phrasing_ops: 5
  slug: parkwhiz-quotes-locations-api
- baseURL: https://api.parkwhiz.com/v4
  baseurl_source: declared
  description: Drive-up parking transactions, violations, and payment.
  name: ParkWhiz Tickets API
  phrasing_intents:
  - id: createTicket
    intent: Create a drive-up parking transaction
    question: How do I record a parking violation as a ticket?
  - id: previewTicket
    intent: Preview a ticket payment
    question: What would a ticket cost before I pay it?
  - id: payTicket
    intent: Pay a parking ticket
    question: How do I pay a parking ticket?
  phrasing_ops: 3
  slug: parkwhiz-tickets-api
- baseURL: https://api.parkwhiz.com/v4
  baseurl_source: declared
  conformant_ops: 4
  description: Venue and event lookup for event parking.
  name: ParkWhiz Venues & Events API
  phrasing_intents:
  - id: searchVenues
    intent: Search parking venues
    question: Which parking venues are available near a location?
  - id: getVenue
    intent: Get a parking venue
    question: What are the details of a specific parking venue?
  - id: listVenueEvents
    intent: List events at a venue
    question: What events are happening at a parking venue?
  - id: searchEvents
    intent: Search events
    question: Which events are happening at parking venues?
  - id: getEvent
    intent: Get an event
    question: What are the details of a specific event?
  phrasing_ops: 5
  slug: parkwhiz-venues-events-api
- baseURL: https://api.parkwhiz.com/v4
  baseurl_source: declared
  description: Token issuance for partner and user authorization.
  name: ParkWhiz O Auth API
  phrasing_intents:
  - id: createToken
    intent: Get an OAuth access token
    question: How do I exchange my client credentials for an access token?
  phrasing_ops: 1
  slug: parkwhiz-oauth-api
artifact_total: 23
collections:
- collection_type: open
  name: ParkWhiz / Arrive API v4 Accounts & Vehicles API
  slug: open-parkwhiz-accounts-vehicles-api
- collection_type: open
  name: ParkWhiz / Arrive API v4 Accounts & Vehicles Bookings API
  slug: open-parkwhiz-bookings-api
- collection_type: open
  name: ParkWhiz / Arrive API v4 Accounts & Vehicles Monthly Parking API
  slug: open-parkwhiz-monthly-parking-api
- collection_type: open
  name: ParkWhiz / Arrive API v4 Accounts & Vehicles OAuth API
  slug: open-parkwhiz-oauth-api
- collection_type: open
  name: ParkWhiz / Arrive API v4 Accounts & Vehicles Quotes & Locations API
  slug: open-parkwhiz-quotes-locations-api
- collection_type: open
  name: ParkWhiz / Arrive API v4 Accounts & Vehicles Tickets API
  slug: open-parkwhiz-tickets-api
- collection_type: open
  name: ParkWhiz / Arrive API v4 Accounts & Vehicles Venues & Events API
  slug: open-parkwhiz-venues-events-api
- collection_type: open
  name: ParkWhiz / Arrive API v4
  slug: open-parkwhiz
common:
- group: other
  href: https://artifacts.apis.io/parkwhiz/capabilities/parkwhiz-capability-edges.yml
  title: ParkWhiz Business Capability Map
  type: CapabilityMap
  url: capabilities/parkwhiz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/parkwhiz/agentic-access/parkwhiz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parkwhiz-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/parkwhiz/security/parkwhiz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parkwhiz-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/parkwhiz/authentication/parkwhiz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parkwhiz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/parkwhiz/scopes/parkwhiz-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/parkwhiz-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.parkwhiz.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parkwhiz
- group: docs
  title: ''
  type: Documentation
  url: https://developer.parkwhiz.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.parkwhiz.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.parkwhiz.com/getting_started/
- group: operate
  title: ''
  type: Changelog
  url: https://developer.parkwhiz.com/changes/
- group: build
  title: ''
  type: SDK
  url: https://developer.parkwhiz.com/libraries/
- group: commercial
  href: https://artifacts.apis.io/parkwhiz/plans/parkwhiz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parkwhiz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parkwhiz/rate-limits/parkwhiz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parkwhiz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parkwhiz/finops/parkwhiz-finops.yml
  title: ''
  type: FinOps
  url: finops/parkwhiz-finops.yml
created: '2026-07-03'
description: ParkWhiz is a parking reservation and mobility platform (with the BestParking discovery brand) that lets drivers search, price, reserve, and pay for parking at facilities, venues, and events across North America. Its consumer apps and website are backed by a documented v4 REST API (api.parkwhiz.com / api.arrive.com) covering location and quote search, bookings, parking passes, venues and events, monthly parking, vehicles, payment methods, and accounts. ParkWhiz was rebranded to Arrive / Arrive Mobility and merged into FlashParking (Flash) in January 2021; separately, EasyPark Group acquired the rights to the "Arrive" name from Flash and rebranded itself to Arrive in 2025. The v4 API is publicly documented but partner-gated - OAuth client credentials are issued to approved partners on request (dev@parkwhiz.com), not self-serve.
finops:
- has_sources: true
  method: generated
  name: ParkWhiz Finops
  primary_unit: ''
  service_category: Mobility and Parking
  slug: parkwhiz-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parkwhiz.png
layout: provider
modified: '2026-07-03'
name: ParkWhiz
nav: Providers
network: true
overview: 'ParkWhiz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts & Vehicles API, Bookings API, Monthly Parking API, and 4 more. Tagged areas include Parking, Mobility, Reservations, Booking, and Transportation.


  The ParkWhiz catalog on APIs.io includes 1 Spectral governance ruleset.


  ParkWhiz''s developer surface includes authentication, documentation, getting-started guide, changelog, SDKs, and 10 more developer resources.'
plans:
- name: ParkWhiz Plans Pricing
  plan_count: 3
  slug: parkwhiz-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: ParkWhiz Rate Limits
  slug: parkwhiz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: ParkWhiz API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 2
  slug: parkwhiz-rules
scopes:
- name: ParkWhiz Scopes
  scope_count: 4
  slug: parkwhiz-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.51
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.0
    developer_ergonomics: 57.0
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parkwhiz/parkwhiz-2026-08-07T191441.png
security:
- kind: authentication
  name: ParkWhiz Authentication
  slug: parkwhiz-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: ParkWhiz Domain Security
  slug: parkwhiz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parkwhiz
tags:
- Parking
- Mobility
- Reservations
- Booking
- Transportation
- Location
- Event
website: https://www.parkwhiz.com
---
