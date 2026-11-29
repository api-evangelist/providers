---
access_model:
  confidence: medium
  gated: partner
  gated_source:
  - x-api-posture
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Expedia Group Agentic Access
  operation_count: 49
  slug: expedia-group-agentic-access
  summary_line: 49 operations · 22 acting
api_count: 5
apis:
- baseURL: https://test.ean.com/v3
  baseurl_source: spec
  description: The primary itinerary method of the Booking API creates a reservation for the selected hotel, room, rate and occupancy.
  name: Expedia Group Bookings API
  phrasing_intents:
  - id: postPaymentSessions
    intent: Register payment details for a booking
    question: How do I get a payment session ID to pay for a booking?
  - id: postItinerary
    intent: Create a booking from a payment session
    question: How do I turn a payment session into a confirmed booking?
  - id: putResumeBooking
    intent: Resume a held booking
    question: How do I let a guest finish a booking they left on hold?
  - id: putCompletePaymentSession
    intent: Complete a payment session
    question: How do I finalize a booking after the guest finishes 2FA?
  phrasing_ops: 4
  slug: expedia-group-bookings-api
- baseURL: https://test.ean.com/v3
  baseurl_source: spec
  description: This section outlines the API calls available to you to access property content.
  name: Expedia Group Content API
  phrasing_intents:
  - id: getPropertyContent
    intent: Search active property content
    question: How do I get property content for active hotels in a language?
  - id: getInactiveProperties
    intent: List properties removed from sale
    question: Which properties were removed from sale since a given date?
  - id: getPropertyGuestReviews
    intent: Get guest reviews for a property
    question: What do guests say about a specific hotel?
  - id: getPropertyCatalogFile
    intent: Download a master property catalog
    question: Can I download a master list of active properties in a language?
  - id: getPropertyContentFile
    intent: Download all property content
    question: Can I download content for every active property in a language?
  - id: getChainReference
    intent: Look up hotel chains and their brands
    question: Which hotel chains does Rapid recognize?
  phrasing_ops: 6
  slug: expedia-group-content-api
- baseURL: https://services.expediapartnercentral.com/
  baseurl_source: spec
  description: The Deposit resource
  name: Expedia Group Deposit API
  phrasing_intents:
  - id: getDepositPolicy
    intent: Get a property's deposit policy
    question: What deposit policy is set for a property?
  - id: setDepositPolicy
    intent: Set a property's deposit policy
    question: How do I set a default deposit policy for a property?
  - id: deleteDepositPolicy
    intent: Delete a property's deposit policy
    question: How do I remove the deposit policy from a property?
  phrasing_ops: 3
  slug: expedia-group-deposit-api
- baseURL: https://test.ean.com/v3
  baseurl_source: spec
  description: The EPS Geography API provides geography content for regions around the world.
  name: Expedia Group Geography API
  phrasing_intents:
  - id: getRegions
    intent: List regions matching a location
    question: Which regions are in a given country or continent?
  - id: getRegion
    intent: Get one region's definition
    question: What is the definition of a specific region?
  - id: postGeography
    intent: Find properties inside a polygon
    question: Which properties fall within a custom polygon?
  phrasing_ops: 3
  slug: expedia-group-geography-api
- baseURL: https://test.analytics.ean.com/template/v1
  baseurl_source: spec
  description: Template Loyalty Earn API
  name: Expedia Group Loyalty API
  phrasing_intents:
  - id: loyaltyTransactions
    intent: List loyalty earn transactions for a date range
    question: How do I see all loyalty points earned between two dates in Expedia Group?
  - id: loyaltyLastUpdate
    intent: Check when loyalty earn data last updated
    question: When was the loyalty earn transaction data last updated?
  phrasing_ops: 2
  slug: expedia-group-loyalty-api
- baseURL: https://test.ean.com/v3
  baseurl_source: spec
  description: Retrieve existing itineraries or cancel existing rooms.
  name: Expedia Group Manage Booking API
  phrasing_intents:
  - id: getReservation
    intent: Find a booking by affiliate reference
    question: How do I find a booking when I only have the affiliate reference ID?
  - id: getReservationByItineraryId
    intent: Retrieve a booking by itinerary ID
    question: How do I open a booking using the itinerary ID and token?
  - id: deleteHeldBooking
    intent: Cancel a held booking
    question: How do I cancel a booking that is still held?
  - id: changeRoomDetails
    intent: Change a room's smoking preference or special request
    question: Can I ask the hotel for a smoking room or a special request?
  - id: deleteRoom
    intent: Cancel a room in a booking
    question: How do I remove a room from a booking?
  - id: commitChange
    intent: Confirm a room change that costs more
    question: How do I confirm a room change that adds a payment?
  phrasing_ops: 6
  slug: expedia-group-manage-booking-api
- baseURL: https://test.ean.com/v3
  baseurl_source: spec
  description: Requests test notifications and undelivered notifications.
  name: Expedia Group Notifications API
  phrasing_intents:
  - id: requestUndeliveredNotifications
    intent: List undelivered notifications
    question: Which notifications failed to deliver to my partner?
  - id: requestTestNotification
    intent: Send a test notification
    question: Can I trigger a test notification for a specific event type?
  phrasing_ops: 2
  slug: expedia-group-notifications-api
- baseURL: https://api.sandbox.expediagroup.com/fraud-prevention/v2
  baseurl_source: spec
  description: The OrderPurchaseScreen API from Expedia Group — 1 operation(s) for orderpurchasescreen.
  name: Expedia Group OrderPurchaseScreen API
  phrasing_intents:
  - id: screen
    intent: Screen an order purchase for fraud
    question: Should a booking transaction be accepted, rejected or reviewed for fraud?
  phrasing_ops: 1
  slug: expedia-group-orderpurchasescreen-api
- baseURL: https://api.sandbox.expediagroup.com/fraud-prevention/v2
  baseurl_source: spec
  description: The OrderPurchaseUpdate API from Expedia Group — 1 operation(s) for orderpurchaseupdate.
  name: Expedia Group OrderPurchaseUpdate API
  phrasing_intents:
  - id: update
    intent: Send an order purchase update
    question: How do I notify Expedia Group when a customer cancels a reservation?
  phrasing_ops: 1
  slug: expedia-group-orderpurchaseupdate-api
- baseURL: https://services.expediapartnercentral.com/
  baseurl_source: spec
  description: The property resource
  name: Expedia Group Property API
  phrasing_intents:
  - id: getProperties
    intent: List properties
    question: Which properties do I have access to?
  - id: getProperty
    intent: Get a property
    question: How do I look up one property by ID?
  phrasing_ops: 2
  slug: expedia-group-property-api
- baseURL: https://services.expediapartnercentral.com/
  baseurl_source: spec
  description: The rate plan resource
  name: Expedia Group Rate Plan API
  phrasing_intents:
  - id: getRatePlans
    intent: List rate plans for a room type
    question: What rate plans are available for a room type?
  - id: createRatePlan
    intent: Create a rate plan for a room type
    question: How do I add a new rate plan to a room type?
  - id: getRatePlan
    intent: Read a rate plan
    question: What are the details of one rate plan?
  - id: updateRatePlan
    intent: Replace a rate plan
    question: How do I change the name or occupancy of an existing rate plan?
  - id: deleteRatePlan
    intent: Delete a rate plan
    question: How do I remove a rate plan from a room type?
  - id: patchRatePlan
    intent: Update an existing rate plan
    question: Can I change the name of a rate plan I already created?
  phrasing_ops: 6
  slug: expedia-group-rate-plan-api
- baseURL: https://services.expediapartnercentral.com/
  baseurl_source: spec
  description: Manage room types Rate Verification Thresholds
  name: Expedia Group Rate Verification Thresholds API
  phrasing_intents:
  - id: getRateVerificationThresholds
    intent: Read a room type's rate verification thresholds
    question: What rate verification thresholds apply to a room type on my property?
  phrasing_ops: 1
  slug: expedia-group-rate-verification-thresholds-api
- baseURL: https://services.expediapartnercentral.com/
  baseurl_source: spec
  description: Manage room type amenities
  name: Expedia Group Room Type Amenities API
  phrasing_intents:
  - id: getRoomTypeAmenities
    intent: Read a room type's amenities
    question: What amenities are included in a specific room type?
  - id: setRoomTypeAmenities
    intent: Set a room type's amenities
    question: How do I update the amenities on a room type?
  phrasing_ops: 2
  slug: expedia-group-room-type-amenities-api
- baseURL: https://services.expediapartnercentral.com/
  baseurl_source: spec
  description: Manage room types
  name: Expedia Group Room Type API
  phrasing_intents:
  - id: getRoomTypes
    intent: List a property's room types
    question: What room types does my hotel property offer?
  - id: createRoomType
    intent: Create a room type
    question: How do I add a new room type to my property?
  - id: getRoomType
    intent: Get one room type
    question: What are the details of a specific room type?
  - id: updateRoomType
    intent: Modify a room type
    question: How do I rename a room type or change its size?
  - id: patchRoomType
    intent: Patch a room type's details
    question: Can I change just the smoking preference of a room type?
  phrasing_ops: 5
  slug: expedia-group-room-type-api
- baseURL: https://test.ean.com/v3
  baseurl_source: spec
  description: The EPS shopping APIs provide you with access to live rates & availability.
  name: Expedia Group Shopping API
  phrasing_intents:
  - id: getAvailability
    intent: Get room rates and availability for properties
    question: What room types are available at a hotel for my dates?
  - id: getAdditionalAvailability
    intent: Load more room rates for a property
    question: Can I fetch more room rates for a property after the initial search?
  - id: priceCheck
    intent: Confirm a previously selected rate price
    question: Is the rate I picked still available and priced the same?
  - id: getPaymentOptions
    intent: List accepted payment types for a booking
    question: Which payment methods does a property accept for checkout?
  - id: getCalendarAvailability
    intent: Get a calendar of availability dates for properties
    question: Which dates are available at a property over a date range?
  phrasing_ops: 5
  slug: expedia-group-shopping-api
artifact_total: 41
collections:
- collection_type: open
  name: Expedia Group EPS Deposit Bookings API
  slug: open-expedia-group-bookings-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings Content API
  slug: open-expedia-group-content-api
- collection_type: open
  name: Expedia Group EPS Bookings Deposit API
  slug: open-expedia-group-deposit-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings Geography API
  slug: open-expedia-group-geography-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings Loyalty API
  slug: open-expedia-group-loyalty-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings Manage Booking API
  slug: open-expedia-group-manage-booking-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings Notifications API
  slug: open-expedia-group-notifications-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings OrderPurchaseScreen API
  slug: open-expedia-group-orderpurchasescreen-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings OrderPurchaseUpdate API
  slug: open-expedia-group-orderpurchaseupdate-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings Property API
  slug: open-expedia-group-property-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings Rate Plan API
  slug: open-expedia-group-rate-plan-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings Rate Verification Thresholds API
  slug: open-expedia-group-rate-verification-thresholds-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings Room Type Amenities API
  slug: open-expedia-group-room-type-amenities-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings Room Type API
  slug: open-expedia-group-room-type-api
- collection_type: open
  name: Expedia Group EPS Deposit Bookings Shopping API
  slug: open-expedia-group-shopping-api
common:
- group: commercial
  href: https://artifacts.apis.io/expedia-group/plans/expedia-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/expedia-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/expedia-group/rate-limits/expedia-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/expedia-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/expedia-group/finops/expedia-group-finops.yml
  title: ''
  type: FinOps
  url: finops/expedia-group-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.expediagroup.com/
- group: other
  href: https://artifacts.apis.io/expedia-group/capabilities/expedia-group-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/expedia-group-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/expedia-group/agentic-access/expedia-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/expedia-group-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/expedia-group/security/expedia-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expedia-group-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/expedia-group/authentication/expedia-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/expedia-group-authentication.yml
- group: auth
  href: https://artifacts.apis.io/expedia-group/scopes/expedia-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/expedia-group-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/expediagroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/expediagroup
- group: start
  title: ''
  type: Portal
  url: https://developers.expediagroup.com/docs/
- group: build
  title: ''
  type: SDKs
  url: https://developers.expediagroup.com/docs/sdk
- group: company
  title: ''
  type: Blog
  url: https://medium.com/expedia-group-tech
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/expedia-group-tech
- group: operate
  title: ''
  type: Support
  url: https://developers.expediagroup.com/docs/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.developers.expediagroup.com/
created: '2024-06-07'
description: Expedia Group is an American travel technology company that owns and operates travel fare aggregators and travel metasearch engines, including Expedia, Hotels.com, Vrbo, Travelocity, Hotwire.com, Orbitz, Ebookers, CheapTickets, CarRentals.com, and Trivago. Their developer platform provides APIs for travel inventory, lodging, and analytics.
features:
- 'Expedia Group: API access via partner / B2B contracts only'
- No public API pricing published — contact enterprise sales
- Expedia Group Rapid API (formerly EAN) and Partner Central require commercial agreements.
finops:
- has_sources: true
  method: generated
  name: Expedia Group Finops
  primary_unit: ''
  service_category: Travel / Hospitality
  slug: expedia-group-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/expedia-group.png
layout: provider
modified: '2026-05-19'
name: Expedia Group
nav: Providers
network: true
overview: 'Expedia Group publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Bookings API, Content API, Deposit API, and 12 more. Tagged areas include Flights, Hotels, Lodging, Travel, and Fortune 500.


  The Expedia Group catalog on APIs.io includes 1 Spectral governance ruleset.


  Expedia Group''s developer surface includes authentication, developer portal, engineering blog, support, and 13 more developer resources.'
plans:
- name: Expedia Group Plans Pricing
  plan_count: 1
  slug: expedia-group-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Expedia Group Rate Limits
  slug: expedia-group-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Expedia Group API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 5
    warn: 9
  slug: expedia-group-rules
scopes:
- name: Expedia Group Scopes
  scope_count: 3
  slug: expedia-group-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.26
  coverage:
    artifact_dirs: 19
    catalog_earned: 43.5
    catalog_earned_first_party: 0.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 56.0
    developer_ergonomics: 45.2
    discoverability: 62.5
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/expedia-group/expedia-group-2026-06-20T180935.png
security:
- kind: authentication
  name: Expedia Group Authentication
  slug: expedia-group-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Expedia Group Domain Security
  slug: expedia-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: expedia-group
tags:
- Flights
- Hotels
- Lodging
- Travel
- Fortune 500
website: https://www.expediagroup.com/
---
