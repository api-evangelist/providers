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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Viator Agentic Access
  operation_count: 86
  slug: viator-agentic-access
  summary_line: 86 operations · 48 acting
api_count: 4
apis:
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Attraction services
  name: Viator Attraction services API
  phrasing_intents:
  - id: searchAttractions
    intent: Search attractions in a destination
    question: Which attractions are available in a destination?
  - id: attraction
    intent: Get details of an attraction
    question: What are the details of a specific attraction?
  - id: attractionReviews
    intent: Get reviews for an attraction
    question: What do travelers say about an attraction?
  - id: attractionPhotos
    intent: Get photos of an attraction
    question: What photos are available for an attraction?
  - id: attractionProducts
    intent: Get products related to an attraction
    question: What products are related to an attraction?
  phrasing_ops: 5
  slug: viator-attraction-services-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Attractions API from Viator — 2 operation(s) for attractions.
  name: Viator Attractions API
  phrasing_intents:
  - id: attractionsSearch
    intent: Search attractions in a destination
    question: What attractions are available in a destination?
  - id: attractions
    intent: Get an attraction and its products
    question: What products are mapped to a specific attraction?
  phrasing_ops: 2
  slug: viator-attractions-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Auxiliary API from Viator — 6 operation(s) for auxiliary.
  name: Viator Auxiliary API
  phrasing_intents:
  - id: searchFreeText
    intent: Search products, attractions and destinations
    question: How do I find active tours or attractions by keyword?
  - id: locationsBulk
    intent: Look up full details for location references
    question: How do I get the full details for a list of location references?
  - id: exchangeRates
    intent: Get currency exchange rates
    question: What is the exchange rate between USD and EUR today?
  - id: reviewsProduct
    intent: Get reviews for a product
    question: How do I pull the latest reviews for a product on my site?
  - id: suppliersSearchProductCodes
    intent: Look up suppliers for product codes
    question: How do I find out which supplier operates each of my products?
  - id: destinations
    intent: List supported destinations
    question: Which destinations does the API support for product content?
  phrasing_ops: 6
  slug: viator-auxiliary-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Availability API from Viator — 4 operation(s) for availability.
  name: Viator Availability API
  phrasing_intents:
  - id: availabilityCheck
    intent: Check real-time availability and pricing for a tour
    question: Is a tour still available for a given date and passenger mix?
  - id: availabilitySchedules
    intent: Get availability for all options of a product
    question: What times and prices are available for every option of a tour?
  - id: availabilitySchedulesBulk
    intent: Get availability for many products at once
    question: Can I fetch availability for a whole list of products in one call?
  - id: availabilitySchedulesModifiedSince
    intent: Get availability for products changed since a time
    question: Which tours have had their availability updated since a certain time?
  phrasing_ops: 4
  slug: viator-availability-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Booking services
  name: Viator Booking services API
  phrasing_intents:
  - id: bookingAvailability
    intent: Get the lowest-priced tour grade per day for a month
    question: Which tour grade is cheapest for each day of a given month?
  - id: bookingAvailabilityDates
    intent: Get booking dates for a product
    question: Which dates are available to book for a tour product?
  - id: bookingAvailabilityTourgrades
    intent: Get available tour grades for a date
    question: Which tour grades are available for a product on a specific day?
  - id: bookingAvailabilityTourgradesPricingmatrix
    intent: Get a pricing matrix for a product's tour grades
    question: What are the tour grades and prices for a product each day of a month?
  - id: bookingCalculateprice
    intent: Confirm the price of a booking before booking
    question: Can I check the price of a tour before actually booking it?
  - id: bookingHotels
    intent: List hotel pickup locations for a product
    question: Which hotels can I pick up at for a product?
  - id: bookingBook
    intent: Book a tour or activity
    question: How do I book a tour for a customer?
  - id: bookingStatus
    intent: Check the status of several bookings
    question: How do I check the status of many bookings at once?
  phrasing_ops: 16
  slug: viator-booking-services-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Bookings API from Viator — 13 operation(s) for bookings.
  name: Viator Bookings API
  phrasing_intents:
  - id: bookingsCartHold
    intent: Hold prices and availability for cart items
    question: How do I hold prices and availability for items in a partner cart before booking?
  - id: bookingsCartBook
    intent: Book all items in a cart
    question: How do I book every item in a partner cart at once?
  - id: bookingsHold
    intent: Hold a single product's price and availability
    question: How do I hold a product's price and availability before booking it?
  - id: bookingsBook
    intent: Book a single product
    question: How do I book a single product through the API?
  - id: bookingsStatus
    intent: Check the status of a booking
    question: Has my booking been confirmed yet?
  - id: bookingsCancelReasons
    intent: List cancellation reasons
    question: What reasons can I give when cancelling a booking?
  - id: bookingsCancelQuote
    intent: Get a cancellation quote for a booking
    question: How much will I get refunded if I cancel a booking?
  - id: bookingsCancel
    intent: Cancel a booking
    question: How do I cancel a booking I made?
  phrasing_ops: 13
  slug: viator-bookings-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: This section lists endpoints that are no longer recommended for new or updated integrations. These endpoints remain available for existing connections only, will stop receiving new features or behavio
  name: Viator Deprecated API
  phrasing_intents:
  - id: availability
    intent: Check real-time tour availability
    question: Is a tour available for a specific date and number of passengers?
  - id: batchAvailability
    intent: Push future date-range availability
    question: How do I tell Viator which future dates are available for my products?
  - id: batchPricing
    intent: Push bulk pricing for products
    question: Can I send pricing for all my products at once?
  - id: availabilityNotification2
    intent: Notify Viator of availability changes
    question: How do I tell Viator a tour is now available or sold out?
  phrasing_ops: 4
  slug: viator-deprecated-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Deprecated services
  name: Viator Deprecated services API
  phrasing_intents:
  - id: merchantCancellation
    intent: Cancel a booking
    question: How do I cancel a booking I sold through Viator?
  phrasing_ops: 1
  slug: viator-deprecated-services-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: General services
  name: Viator General services API
  phrasing_intents:
  - id: healthCheck
    intent: Check the Viator API is online
    question: Is the Viator API up and my API key valid?
  phrasing_ops: 1
  slug: viator-general-services-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Payments API from Viator — 1 operation(s) for payments.
  name: Viator Payments API
  phrasing_intents:
  - id: paymentsCreateToken
    intent: Create a payment token from card details
    question: How do I tokenize a credit card so I can pay for a booking?
  phrasing_ops: 1
  slug: viator-payments-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: The Products API from Viator — 7 operation(s) for products.
  name: Viator Products API
  phrasing_intents:
  - id: productsModifiedSince
    intent: Get products modified since a date
    question: Which products have been changed since a given time?
  - id: productsBulk
    intent: Get full details for several products
    question: How do I get full details for a batch of product codes?
  - id: products
    intent: Get full details for one product
    question: What are the full details of a single product?
  - id: productsTags
    intent: Get all product tags
    question: What tags are available for products?
  - id: productsBookingQuestions
    intent: List all preset booking questions
    question: What preset booking questions does Viator make available for products?
  - id: productsSearch
    intent: Search products
    question: How do I search products by filtering and sorting?
  - id: productsRecommendations
    intent: Get product recommendations
    question: How do I get similar products for a given product?
  phrasing_ops: 7
  slug: viator-products-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: 'This section describes all the possible services, some of which are mandatory, that reservation systems can develop to integrate with Viator. All API requests made by Viator to the reservation system '
  name: Viator Reservation system APIs API
  phrasing_intents:
  - id: availabilityCheck
    intent: Check capacity and pricing for a date
    question: How many tickets are still available for a product on a given date?
  - id: calendar
    intent: Get a date-range calendar of capacity and pricing
    question: Can I pull capacity and pricing for a whole month across all ticket types?
  - id: reserve
    intent: Reserve inventory for a booking
    question: How do I hold inventory and price for a customer who wants to book?
  - id: specialOffers
    intent: Get special offer metadata
    question: What special offers apply to a discounted event?
  - id: tourList
    intent: Get a list of available tours
    question: Which tours and tour options are available to book?
  - id: booking
    intent: Create a booking
    question: How do I confirm a booking in my reservation system?
  - id: bookingAmendment
    intent: Amend a booking
    question: Can I change an existing confirmed booking?
  - id: bookingCancellation
    intent: Cancel a booking
    question: How do I cancel a booking that was confirmed?
  phrasing_ops: 9
  slug: viator-reservation-system-apis-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Support services
  name: Viator Support services API
  phrasing_intents:
  - id: supportCustomercare
    intent: Get the help page URL
    question: Where can I send customers who need help?
  phrasing_ops: 1
  slug: viator-support-services-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: contract
  description: Utility services
  name: Viator Utility services API
  phrasing_intents:
  - id: utilSitedetails
    intent: Get my organization's site settings
    question: What currency and language settings does my organization use?
  - id: utilCountrymap
    intent: Map country codes to names and dialling prefixes
    question: What is the international dialling prefix for a given country code?
  - id: utilGuid
    intent: Generate a GUID
    question: Can I generate a new GUID for my partner account?
  - id: utilSiteBinaryData
    intent: Get partner logo, favicon or quick links
    question: How do I get my partner's logo or favicon as base64?
  phrasing_ops: 4
  slug: viator-utility-services-api
- baseURL: https://api.viator.com/partner
  baseurl_source: declared
  description: 'This section describes the Viator built API(s) available for reservation system consumption. **Note**: For these APIs, the request is sent **to** Viator and the response is received **from** Viator.'
  name: Viator APIs
  phrasing_intents:
  - id: eventNotification
    intent: Notify Viator of event availability changes
    question: How do I tell Viator that remaining capacity changed for my tour options?
  - id: specialOffersNotification
    intent: Notify Viator of new or updated special offers
    question: How do I sync new special offers to Viator for a date range?
  phrasing_ops: 2
  slug: viator-viator-apis-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: declared
  description: Product services
  name: Viator Product services API
  phrasing_intents:
  - id: searchProducts
    intent: Search products by destination or attraction
    question: How do I find tours operating in a specific destination?
  - id: searchProductsCodes
    intent: Look up products by their codes
    question: Can I fetch several products by their codes for a shopping cart?
  - id: searchFreetext
    intent: Free text search across products and destinations
    question: How do I search all products, destinations and recommendations by keyword?
  - id: product
    intent: Get full details for one product
    question: What age bands, languages and pickup options does a specific tour offer?
  - id: productReviews
    intent: Get reviews for a product
    question: What do travelers say about a particular product?
  - id: productPhotos
    intent: Get photos of a product
    question: Where can I see pictures of a tour?
  - id: availableProducts
    intent: Check product availability for a date range
    question: Is a tour available for a given number of adults on a specific date?
  phrasing_ops: 7
  slug: viator-product-services-api
- baseURL: https://viatorapi.viator.com/service
  baseurl_source: declared
  description: Taxonomy services
  name: Viator Taxonomy services API
  phrasing_intents:
  - id: taxonomyDestinations
    intent: List destinations for navigation
    question: How do I get a flat list of all Viator destinations with parent IDs?
  - id: taxonomyCategories
    intent: List product categories for a destination
    question: What product categories and subcategories are available for a destination?
  - id: taxonomyAttractions
    intent: Find attractions by destination
    question: How do I find the Eiffel Tower or Empire State Building by ID?
  phrasing_ops: 3
  slug: viator-taxonomy-services-api
artifact_total: 96
asyncapis:
- description: ''
  name: Viator Events
  slug: viator-events
collections:
- collection_type: open
  name: Viator API Documentation & Specification - Affiliate Partners
  slug: open-viator-affiliate-api-v1
- collection_type: open
  name: Viator API Documentation & Specification – Merchant Partners
  slug: open-viator-merchant-api-v1
- collection_type: open
  name: Viator Partner API
  slug: open-viator-partner-api-v2
- collection_type: open
  name: Viator Reservation System API
  slug: open-viator-reservation-system-api
common:
- group: design
  href: https://artifacts.apis.io/viator/rules/viator-rules.yml
  title: ''
  type: Spectral
  url: rules/viator-rules.yml
- group: design
  href: https://artifacts.apis.io/viator/json-ld/viator-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/viator-context.jsonld
- group: design
  href: https://artifacts.apis.io/viator/vocabulary/viator-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viator-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/viator/hosts/viator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viator-hosts.yml
- group: build
  href: https://artifacts.apis.io/viator/integrations/viator-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/viator-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/viator/vendors/viator-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viator-vendors.yml
- group: other
  href: https://artifacts.apis.io/viator/capabilities/viator-capability-edges.yml
  title: Viator Business Capability Map
  type: CapabilityMap
  url: capabilities/viator-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/viator/agentic-access/viator-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/viator-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/viator/security/viator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viator-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/viator/authentication/viator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viator-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.viator.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.viator.com/partner-api/technical/
- group: start
  title: ''
  type: Portal
  url: https://partnerresources.viator.com/
- group: operate
  title: ''
  type: Support
  url: https://partnerhelp.viator.com/en
- group: company
  title: ''
  type: Blog
  url: https://partnerresources.viator.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/viator
- group: build
  href: https://artifacts.apis.io/viator/collections/Viator-Basic-Access-Affiliate-API-v2.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/Viator-Basic-Access-Affiliate-API-v2.postman_collection.json
- group: build
  href: https://artifacts.apis.io/viator/collections/Viator-Affiliate-API-v2.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/Viator-Affiliate-API-v2.postman_collection.json
- group: build
  href: https://artifacts.apis.io/viator/collections/Viator-Affiliate-Booking-API-v2.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/Viator-Affiliate-Booking-API-v2.postman_collection.json
- group: build
  href: https://artifacts.apis.io/viator/collections/Viator-Merchant-API-v2.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/Viator-Merchant-API-v2.postman_collection.json
- group: docs
  title: ''
  type: APIReference
  url: https://docs.viator.com/partner-api/technical/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partnerresources.viator.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://partnerresources.viator.com/travel-commerce/affiliate/basic-access/golden-path/
- group: commercial
  title: ''
  type: Pricing
  url: https://partnerresources.viator.com/travel-commerce/levels-of-access/
- group: start
  title: ''
  type: SignUp
  url: https://partners.viator.com/signup?mcid=66150&program=affiliate
- group: start
  title: ''
  type: Login
  url: https://partners.viator.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viator.com/support/termsAndConditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viator.com/support/privacyPolicy
- group: design
  href: https://artifacts.apis.io/viator/conventions/viator-conventions.yml
  title: ''
  type: Conventions
  url: conventions/viator-conventions.yml
- group: design
  href: https://artifacts.apis.io/viator/conventions/viator-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/viator-conventions.yml
- group: design
  href: https://artifacts.apis.io/viator/errors/viator-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/viator-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/viator/rate-limits/viator-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/viator-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/viator/lifecycle/viator-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/viator-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.viator.com/partner-api/technical/#section/Localization/API-versioning-strategy
- group: operate
  href: https://artifacts.apis.io/viator/changelog/viator-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/viator-changelog.yml
- group: design
  href: https://artifacts.apis.io/viator/conformance/viator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viator-conformance.yml
- group: design
  href: https://artifacts.apis.io/viator/data-model/viator-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viator-data-model.yml
- group: start
  href: https://artifacts.apis.io/viator/sandbox/viator-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/viator-sandbox.yml
- group: build
  href: https://artifacts.apis.io/viator/packages/viator-packages.yml
  title: ''
  type: Packages
  url: packages/viator-packages.yml
- group: design
  href: https://artifacts.apis.io/viator/components/viator-components.yml
  title: ''
  type: Components
  url: components/viator-components.yml
- group: design
  href: https://artifacts.apis.io/viator/asyncapi/viator-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/viator-events.yml
- group: agent
  href: https://artifacts.apis.io/viator/mcp/viator-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/viator-mcp.yml
- group: agent
  href: https://artifacts.apis.io/viator/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/viator/overlays/viator-partner-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viator-partner-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/viator/overlays/viator-reservation-system-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viator-reservation-system-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/viator/overlays/viator-merchant-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viator-merchant-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/viator/overlays/viator-affiliate-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viator-affiliate-api-v1-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/viator/deprecation/viator-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/viator-deprecation-policy.yml
coverage:
  checked: '2026-12-12'
  detail: Developer portal https://developer.viator.com could not be fetched (no response), preventing spec discovery.
  evidence:
  - status: '000'
    url: https://developer.viator.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-28'
description: 'Viator is a Tripadvisor company and the largest online marketplace for tours, activities and travel experiences, headquartered in the United States and listing more than 300,000 bookable products across roughly 2,500 destinations. It sits on the demand side of the travel distribution chain as an aggregator and reseller of third-party operator inventory, and on the supply side as the channel counterparty that tour operators'' reservation systems connect into. Its API posture is unusually open for travel: the full Viator Partner API v2 OpenAPI, the legacy v1 affiliate and merchant specifications, the Viator Reservation System (supplier) API and four Postman collections are all published without a login at docs.viator.com, and Basic Access affiliate keys are issued self-serve at no cost on account creation. Everything beyond that is gated - Full Access, Full Access plus Booking, Merchant and supplier connectivity all require qualification by Viator and, for transactional integrations,
  passing a two-part front-end and back-end certification. No open travel standard is referenced anywhere in the specifications: the contract is entirely Viator-proprietary, product identifiers are Viator-internal, and partners are contractually required to prevent search engines indexing Viator reviews and unique content.'
image: https://partnerresources.viator.com/wp-content/uploads/2023/08/V-logo_Green.png
json_schemas:
- name: AttractionDetails
  property_count: 14
  slug: viator-attraction-details
- name: AttractionsSearchRequest
  property_count: 3
  slug: viator-attractions-search-request
- name: AttractionsSearchResponse
  property_count: 2
  slug: viator-attractions-search-response
- name: AvailabilityNotification2Request
  property_count: 6
  slug: viator-availability-notification2-request
- name: AvailabilityRequest
  property_count: 11
  slug: viator-availability-request
- name: AvailabilityResponse
  property_count: 8
  slug: viator-availability-response
- name: AvailabilitySchedulesResponse
  property_count: 2
  slug: viator-availability-schedules-response
- name: basicErrorModel
  property_count: 12
  slug: viator-basic-error-model
- name: BatchAvailabilityRequest
  property_count: 8
  slug: viator-batch-availability-request
- name: BatchAvailabilityResponse
  property_count: 7
  slug: viator-batch-availability-response
- name: BatchPricingResponse
  property_count: 8
  slug: viator-batch-pricing-response
- name: BookingAmendmentRequest
  property_count: 23
  slug: viator-booking-amendment-request
- name: BookingAmendmentResponse
  property_count: 13
  slug: viator-booking-amendment-response
- name: BookingBookRequest
  property_count: 13
  slug: viator-booking-book-request
- name: BookingBookResponse
  property_count: 9
  slug: viator-booking-book-response
- name: BookingCancellationResponse
  property_count: 10
  slug: viator-booking-cancellation-response
- name: bookingEngineId-response
  property_count: 0
  slug: viator-booking-engine-id-response
- name: BookingHoldResponse
  property_count: 7
  slug: viator-booking-hold-response
- name: BookingRequest
  property_count: 22
  slug: viator-booking-request
- name: BookingResponse
  property_count: 13
  slug: viator-booking-response
- name: bookingStatus_item
  property_count: 9
  slug: viator-booking-status-item
- name: bookingStatus_itinerary
  property_count: 9
  slug: viator-booking-status-itinerary
- name: BookingsCartBookResponse
  property_count: 7
  slug: viator-bookings-cart-book-response
- name: BookingsCartHoldRequest
  property_count: 5
  slug: viator-bookings-cart-hold-request
- name: BookingsCartHoldResponse
  property_count: 9
  slug: viator-bookings-cart-hold-response
- name: BulkAvailabilityScheduleRequest
  property_count: 1
  slug: viator-bulk-availability-schedule-request
- name: BulkAvailabilityScheduleResponse
  property_count: 1
  slug: viator-bulk-availability-schedule-response
- name: BulkLocationReferencesRequest
  property_count: 1
  slug: viator-bulk-location-references-request
- name: BulkProductRecommendationsRequest
  property_count: 2
  slug: viator-bulk-product-recommendations-request
- name: CancelBookingQuoteResponse
  property_count: 3
  slug: viator-cancel-booking-quote-response
- name: CancelBookingResponse
  property_count: 3
  slug: viator-cancel-booking-response
- name: CheckAvailabilityRequest
  property_count: 6
  slug: viator-check-availability-request
- name: CheckAvailabilityResponse
  property_count: 4
  slug: viator-check-availability-response
- name: destinationType
  property_count: 0
  slug: viator-destination-type
- name: EventNotificationRequest
  property_count: 5
  slug: viator-event-notification-request
- name: EventNotificationResponse
  property_count: 1
  slug: viator-event-notification-response
- name: ExchangeRatesRequest
  property_count: 2
  slug: viator-exchange-rates-request
- name: FreetextSearchRequest
  property_count: 5
  slug: viator-freetext-search-request
- name: FreetextSearchResponse
  property_count: 3
  slug: viator-freetext-search-response
- name: iataCode
  property_count: 0
  slug: viator-iata-code
- name: onSale
  property_count: 0
  slug: viator-on-sale
- name: photoObject
  property_count: 18
  slug: viator-photo-object
- name: ProductAvailabilitySchedule
  property_count: 5
  slug: viator-product-availability-schedule
- name: ProductRecommendation
  property_count: 2
  slug: viator-product-recommendation
- name: ProductReviewsRequest
  property_count: 8
  slug: viator-product-reviews-request
- name: ProductReviewsResponse
  property_count: 3
  slug: viator-product-reviews-response
- name: Product
  property_count: 5
  slug: viator-product
- name: ProductSearchRequest
  property_count: 4
  slug: viator-product-search-request
- name: ProductSearchResponse
  property_count: 2
  slug: viator-product-search-response
- name: ratingCounts
  property_count: 5
  slug: viator-rating-counts
- name: reviewObject
  property_count: 16
  slug: viator-review-object
- name: reviews
  property_count: 0
  slug: viator-reviews
- name: rrpFormatted
  property_count: 0
  slug: viator-rrp-formatted
- name: savingAmountFormated
  property_count: 0
  slug: viator-saving-amount-formated
- name: savingAmount
  property_count: 0
  slug: viator-saving-amount
- name: sortOrder
  property_count: 0
  slug: viator-sort-order
- name: SpecialOffersNotificationRequest
  property_count: 2
  slug: viator-special-offers-notification-request
- name: TagsResponse
  property_count: 1
  slug: viator-tags-response
- name: topX
  property_count: 0
  slug: viator-top-x
- name: TourListResponse
  property_count: 7
  slug: viator-tour-list-response
- name: VaultCardRequest
  property_count: 1
  slug: viator-vault-card-request
- name: VaultPaymentResponse
  property_count: 1
  slug: viator-vault-payment-response
- name: webURL
  property_count: 0
  slug: viator-web-url
jsonld:
- class_count: 120
  name: Viator Context
  property_count: 264
  slug: viator-context
layout: provider
modified: '2026-09-16'
name: Viator
nav: Providers
network: true
overview: 'Viator publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Attraction services API, Attractions API, Auxiliary API, and 14 more. Tagged areas include Travel, United States, Tours and Activities, Experience, and OTA.


  The Viator catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Viator''s developer surface includes authentication, documentation, developer portal, support, engineering blog, API reference, getting-started guide, and 41 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 0
  name: Viator Rate Limits
  slug: viator-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Viator API Rules
  rule_count: 62
  severity_counts:
    error: 45
    hint: 0
    info: 6
    warn: 11
  slug: viator-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.34
  coverage:
    artifact_dirs: 39
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 61.0
    discoverability: 71.4
    operational_transparency: 33.3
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
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 82.4
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/viator/viator-2026-08-17T082742.png
security:
- kind: authentication
  name: Viator Authentication
  slug: viator-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Viator Domain Security
  slug: viator-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: amend-cancel-and-reconcile-viator-bookings
  slug: viator-amend-cancel-and-reconcile
  url: https://artifacts.apis.io/viator/skills/viator-amend-cancel-and-reconcile.md
- name: book-a-multi-item-viator-cart-and-tokenise-payment
  slug: viator-cart-booking-and-payment
  url: https://artifacts.apis.io/viator/skills/viator-cart-booking-and-payment.md
- name: ingest-and-maintain-the-viator-product-catalogue
  slug: viator-ingest-product-catalogue
  url: https://artifacts.apis.io/viator/skills/viator-ingest-product-catalogue.md
- name: implement-viator-reservation-system-connectivity-supplier-side
  slug: viator-reservation-system-connectivity
  url: https://artifacts.apis.io/viator/skills/viator-reservation-system-connectivity.md
- name: search-check-availability-and-complete-a-viator-booking
  slug: viator-search-and-book
  url: https://artifacts.apis.io/viator/skills/viator-search-and-book.md
slug: viator
tags:
- Travel
- United States
- Tours and Activities
- Experience
- OTA
- Booking
- Distribution
- Marketplace
- Affiliates
- Hospitality
website: https://www.viator.com/
---
