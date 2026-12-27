---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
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
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Holidu Agentic Access
  operation_count: 57
  slug: holidu-agentic-access
  summary_line: 57 operations · 25 acting
api_count: 5
apis:
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Apartment API from Holidu — 5 operation(s) for apartment.
  name: Holidu Apartment API
  phrasing_intents:
  - id: deactivateApartment
    intent: Deactivate an apartment
    question: How do I take an apartment off the market for a provider?
  - id: activateApartment
    intent: Reactivate an apartment
    question: How do I bring an apartment back online?
  - id: getApartment
    intent: Get an apartment
    question: What are the details of a provider's apartment?
  - id: upsertApartment
    intent: Create or update an apartment
    question: How do I add a new rental apartment with its address and capacity rules?
  - id: getAllApartmentInformation
    intent: List basic information for all apartments
    question: What basic information is available for every apartment?
  - id: getApartmentValidation
    intent: Check an apartment's validation
    question: Why is an apartment not showing up on the marketplace?
  phrasing_ops: 6
  slug: holidu-apartment-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Availabilities API from Holidu — 1 operation(s) for availabilities.
  name: Holidu Availabilities API
  phrasing_intents:
  - id: availabilities
    intent: Check real-time availability and prices for offers
    question: Is a property available for my dates and number of guests?
  phrasing_ops: 1
  slug: holidu-availabilities-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Availability API from Holidu — 1 operation(s) for availability.
  name: Holidu Availability API
  phrasing_intents:
  - id: getAvailability
    intent: Get an apartment's availability
    question: Is a particular apartment available on certain dates?
  - id: updateAvailability
    intent: Update an apartment's availability
    question: How do I mark days as booked or available for an apartment?
  phrasing_ops: 2
  slug: holidu-availability-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Booking Terms API from Holidu — 5 operation(s) for booking terms.
  name: Holidu Booking Terms API
  phrasing_intents:
  - id: getTermsAndConditions
    intent: Get an apartment's terms and conditions
    question: What terms and conditions apply to a vacation rental?
  - id: updateTermsAndConditions
    intent: Update an apartment's terms and conditions
    question: How do I change the terms and conditions of a rental?
  - id: getPaymentConfiguration
    intent: Get an apartment's payment configuration
    question: What payment schedule and methods are set for a rental?
  - id: updatePaymentConfiguration
    intent: Set an apartment's payment schedule and methods
    question: How do I change how a rental is paid?
  - id: deletePaymentConfiguration
    intent: Delete an apartment's payment configuration
    question: How do I remove the payment schedule from a rental?
  - id: getCancellationPolicy
    intent: Get an apartment's cancellation conditions
    question: What are the cancellation conditions for a vacation rental?
  - id: updateCancellationConditions
    intent: Set an apartment's cancellation conditions
    question: How do I change the cancellation conditions of a rental?
  - id: deleteCancellationPolicy
    intent: Delete an apartment's cancellation policy
    question: How do I remove the cancellation policy from a rental?
  phrasing_ops: 10
  slug: holidu-booking-terms-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Bookings API from Holidu — 3 operation(s) for bookings.
  name: Holidu Bookings API
  phrasing_intents:
  - id: updateBooking
    intent: Update a booking's dates and price
    question: How do I change the arrival and departure dates of a booking?
  - id: cancelBooking
    intent: Cancel a booking
    question: How do I cancel a booking with a provider?
  - id: getBookingDetails
    intent: Get a booking's details
    question: What are the dates and price of a booking?
  phrasing_ops: 3
  slug: holidu-bookings-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Changed API from Holidu — 1 operation(s) for changed.
  name: Holidu Changed API
  phrasing_intents:
  - id: changed
    intent: List property IDs with changed data
    question: Which property IDs have had their data changed since a given time?
  phrasing_ops: 1
  slug: holidu-changed-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Descriptions API from Holidu — 1 operation(s) for descriptions.
  name: Holidu Descriptions API
  phrasing_intents:
  - id: getApartmentDescriptions
    intent: Get an apartment's description
    question: What description is stored for a given apartment?
  - id: upsertApartmentDescriptions
    intent: Create or update an apartment's description
    question: How do I create a description for a new apartment?
  phrasing_ops: 2
  slug: holidu-descriptions-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Details API from Holidu — 1 operation(s) for details.
  name: Holidu Details API
  phrasing_intents:
  - id: details
    intent: Get detailed information about offers
    question: What is the description, facilities and photos for a list of properties?
  phrasing_ops: 1
  slug: holidu-details-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Discounts API from Holidu — 2 operation(s) for discounts.
  name: Holidu Discounts API
  phrasing_intents:
  - id: getDiscountById
    intent: Get one discount for an apartment
    question: How do I look up a single discount by its ID?
  - id: upsertDiscount
    intent: Create or update a discount for an apartment
    question: How do I create a discount for an apartment?
  - id: getDiscounts
    intent: List discounts for an apartment
    question: What discounts are set up for an apartment?
  phrasing_ops: 3
  slug: holidu-discounts-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Extra Costs API from Holidu — 1 operation(s) for extra costs.
  name: Holidu Extra Costs API
  phrasing_intents:
  - id: getExtraCosts
    intent: List an apartment's extra costs
    question: What extra costs are set for an apartment?
  - id: updateExtraCosts
    intent: Set an apartment's extra costs
    question: How do I set the cleaning or service fees for an apartment?
  phrasing_ops: 2
  slug: holidu-extra-costs-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Facilities API from Holidu — 3 operation(s) for facilities.
  name: Holidu Facilities API
  phrasing_intents:
  - id: getFacilities
    intent: Get an apartment's facilities
    question: What facilities are available in an apartment?
  - id: updateFacilities
    intent: Update an apartment's facilities
    question: How do I add or remove facilities from an apartment?
  - id: getFacilityTypes
    intent: List facility types
    question: Which facility types can I set on an apartment?
  - id: getFacilityLocations
    intent: List facility locations
    question: Where can I place facilities in an apartment?
  phrasing_ops: 4
  slug: holidu-facilities-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The LOS API from Holidu — 2 operation(s) for los.
  name: Holidu LOS API
  phrasing_intents:
  - id: getLos
    intent: Get length of stay for an apartment
    question: What length of stay is set for a rental apartment?
  - id: upsertLos
    intent: Set or update an apartment's length of stay
    question: How do I set the length of stay for an apartment?
  - id: deleteLos
    intent: Delete an apartment's length of stay
    question: How do I remove the length of stay from an apartment?
  - id: getLosRateIds
    intent: List length of stay rate IDs for an apartment
    question: Which rate IDs have length of stay set for an apartment?
  phrasing_ops: 4
  slug: holidu-los-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: Length of Stay pricing push operations.
  name: Holidu LOS Push API
  phrasing_intents:
  - id: upsertLos
    intent: Push length-of-stay pricing for an apartment
    question: How do I push full LOS pricing data for an apartment?
  phrasing_ops: 1
  slug: holidu-los-push-api-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The MultiUnit API from Holidu — 1 operation(s) for multiunit.
  name: Holidu MultiUnit API
  phrasing_intents:
  - id: getMultiUnit
    intent: Get a parent apartment in a multi-unit structure
    question: What is the parent apartment for a multi-unit property?
  - id: upsertMultiUnit
    intent: Create or update a parent apartment in a multi-unit
    question: How do I register a parent property like an apartment in a multi-unit structure?
  phrasing_ops: 2
  slug: holidu-multiunit-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The MultiUnit Facility API from Holidu — 1 operation(s) for multiunit facility.
  name: Holidu MultiUnit Facility API
  phrasing_intents:
  - id: getMultiUnitFacilities
    intent: List facilities for a multi-unit
    question: What facilities are available for a multi-unit property?
  - id: updateMultiUnitFacilities
    intent: Update facilities for a multi-unit
    question: How do I change the facilities of a multi-unit property?
  phrasing_ops: 2
  slug: holidu-multiunit-facility-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The MultiUnit Localization API from Holidu — 1 operation(s) for multiunit localization.
  name: Holidu MultiUnit Localization API
  phrasing_intents:
  - id: getMultiUnitDescriptions
    intent: Get a multi-unit's descriptions
    question: What descriptions are stored for a multi-unit?
  - id: updateMultiUnitDescriptions
    intent: Update a multi-unit's descriptions
    question: How do I update the descriptions of a multi-unit?
  phrasing_ops: 2
  slug: holidu-multiunit-localization-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The MultiUnit Photo API from Holidu — 1 operation(s) for multiunit photo.
  name: Holidu MultiUnit Photo API
  phrasing_intents:
  - id: getMultiUnitPhotos
    intent: Get photos for a multi-unit
    question: What photos are stored for a multi-unit?
  - id: updateMultiUnitPhotos
    intent: Update photos for a multi-unit
    question: How do I upload new photos for a multi-unit?
  phrasing_ops: 2
  slug: holidu-multiunit-photo-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Photos API from Holidu — 1 operation(s) for photos.
  name: Holidu Photos API
  phrasing_intents:
  - id: getPhotos
    intent: Get photos for an apartment
    question: What photos are stored for an apartment?
  - id: updatePhotos
    intent: Update an apartment's photos
    question: How do I upload new photos for an apartment?
  phrasing_ops: 2
  slug: holidu-photos-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Rates API from Holidu — 1 operation(s) for rates.
  name: Holidu Rates API
  phrasing_intents:
  - id: getRates
    intent: Get an apartment's rate plans
    question: What nightly and weekly rates are set for my apartment?
  - id: setRates
    intent: Update an apartment's rate plans
    question: How do I change the nightly and weekly rates for my apartment?
  phrasing_ops: 2
  slug: holidu-rates-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Reviews API from Holidu — 1 operation(s) for reviews.
  name: Holidu Reviews API
  phrasing_intents:
  - id: getCustomerReviews
    intent: Get customer reviews for an apartment
    question: What reviews have guests left for my apartment?
  - id: updateCustomerReviews
    intent: Post customer reviews for an apartment
    question: How do I send guest reviews to Holidu for an apartment?
  phrasing_ops: 2
  slug: holidu-reviews-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Search API from Holidu — 1 operation(s) for search.
  name: Holidu Search API
  phrasing_intents:
  - id: search
    intent: Search vacation offers by dates and guests
    question: How do I find vacation rentals available for a check-in and check-out date?
  phrasing_ops: 1
  slug: holidu-search-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Test API from Holidu — 1 operation(s) for test.
  name: Holidu Test API
  phrasing_intents:
  - id: get-an-apartment
    intent: Get a test apartment
    question: Can I fetch a sample apartment for testing?
  phrasing_ops: 1
  slug: holidu-test-api
- baseURL: https://external-api.holidu.com
  baseurl_source: declared
  description: The Testa API from Holidu — 1 operation(s) for testa.
  name: Holidu Testa API
  phrasing_intents:
  - id: get-access_token-using-refresh_token
    intent: Exchange a refresh token for an access token
    question: How do I get a new access token when my old one expires?
  phrasing_ops: 1
  slug: holidu-testa-api
artifact_total: 54
asyncapis:
- description: ''
  name: Holidu Webhooks
  slug: holidu-webhooks
collections:
- collection_type: open
  name: Affiliate Apartment API
  slug: open-holidu-apartment-api
- collection_type: open
  name: Affiliate Apartment Availabilities API
  slug: open-holidu-availabilities-api
- collection_type: open
  name: Affiliate Apartment Availability API
  slug: open-holidu-availability-api
- collection_type: open
  name: Affiliate Apartment Booking Terms API
  slug: open-holidu-booking-terms-api
- collection_type: open
  name: Affiliate Apartment Bookings API
  slug: open-holidu-bookings-api
- collection_type: open
  name: Affiliate Apartment Changed API
  slug: open-holidu-changed-api
- collection_type: open
  name: Affiliate Apartment Descriptions API
  slug: open-holidu-descriptions-api
- collection_type: open
  name: Affiliate Apartment Details API
  slug: open-holidu-details-api
- collection_type: open
  name: Affiliate Apartment Discounts API
  slug: open-holidu-discounts-api
- collection_type: open
  name: Affiliate Apartment Extra Costs API
  slug: open-holidu-extra-costs-api
- collection_type: open
  name: Affiliate Apartment Facilities API
  slug: open-holidu-facilities-api
- collection_type: open
  name: Affiliate Apartment LOS API
  slug: open-holidu-los-api
- collection_type: open
  name: Affiliate Apartment LOS Push API API
  slug: open-holidu-los-push-api-api
- collection_type: open
  name: Affiliate Apartment MultiUnit API
  slug: open-holidu-multiunit-api
- collection_type: open
  name: Affiliate Apartment MultiUnit Facility API
  slug: open-holidu-multiunit-facility-api
- collection_type: open
  name: Affiliate Apartment MultiUnit Localization API
  slug: open-holidu-multiunit-localization-api
- collection_type: open
  name: Affiliate Apartment MultiUnit Photo API
  slug: open-holidu-multiunit-photo-api
- collection_type: open
  name: Affiliate Apartment Photos API
  slug: open-holidu-photos-api
- collection_type: open
  name: Affiliate Apartment Rates API
  slug: open-holidu-rates-api
- collection_type: open
  name: Affiliate Apartment Search API
  slug: open-holidu-search-api
- collection_type: open
  name: Affiliate Apartment Test API
  slug: open-holidu-test-api
- collection_type: open
  name: Affiliate Apartment Testa API
  slug: open-holidu-testa-api
common:
- group: other
  href: https://artifacts.apis.io/holidu/capabilities/holidu-capability-edges.yml
  title: Holidu Business Capability Map
  type: CapabilityMap
  url: capabilities/holidu-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/holidu/overlays/holidu-affiliate-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/holidu-affiliate-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.holidu.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.holidu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.holidu.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.holidu.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.holidu.com/reference/how-to-integrate-with-holidu-capabilities-use-cases
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.holidu.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.holidu.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.holidu.com/discuss
- group: start
  title: ''
  type: SignUp
  url: https://partner.holidu.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/holidu
- group: agent
  href: https://artifacts.apis.io/holidu/llms/holidu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/holidu-llms.txt
- group: docs
  href: https://artifacts.apis.io/holidu/openapi/_original/holidu-affiliate-api.json
  title: ''
  type: OpenAPI
  url: openapi/_original/holidu-affiliate-api.json
- group: docs
  href: https://artifacts.apis.io/holidu/openapi/_original/holidu-connectivity-api.json
  title: ''
  type: OpenAPI
  url: openapi/_original/holidu-connectivity-api.json
- group: auth
  href: https://artifacts.apis.io/holidu/authentication/holidu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/holidu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/holidu/scopes/holidu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/holidu-scopes.yml
- group: agent
  href: https://artifacts.apis.io/holidu/agentic-access/holidu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/holidu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/holidu/conventions/holidu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/holidu-conventions.yml
- group: design
  href: https://artifacts.apis.io/holidu/conventions/holidu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/holidu-conventions.yml
- group: design
  href: https://artifacts.apis.io/holidu/errors/holidu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/holidu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/holidu/lifecycle/holidu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/holidu-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.holidu.com/changelog/hapi-version-1-is-deprecated
- group: operate
  href: https://artifacts.apis.io/holidu/changelog/holidu-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/holidu-changelog.yml
- group: start
  href: https://artifacts.apis.io/holidu/sandbox/holidu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/holidu-sandbox.yml
- group: design
  href: https://artifacts.apis.io/holidu/data-model/holidu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/holidu-data-model.yml
- group: design
  href: https://artifacts.apis.io/holidu/conformance/holidu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/holidu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/holidu/mcp/holidu-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/holidu-mcp.yml
- group: design
  href: https://artifacts.apis.io/holidu/asyncapi/holidu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/holidu-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/holidu/well-known/holidu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/holidu-well-known.yml
- group: auth
  href: https://artifacts.apis.io/holidu/well-known/holidu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/holidu-security.txt
- group: auth
  href: https://artifacts.apis.io/holidu/security/holidu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holidu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/holidu/security/holidu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/holidu-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.holidu.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/holidu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/holidu/deprecation/holidu-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/holidu-deprecation-policy.yml
created: '2026-07-17'
description: 'Holidu is a Munich-based vacation-rental search engine and short-term-rental technology company that helps travellers find and book holiday homes and helps property owners and managers distribute their inventory. Holidu exposes a public Developer Hub with two production REST APIs: the Affiliate API, for searching offers, retrieving property details, checking real-time availability and syncing changes; and the Connectivity (provider) API, a v2 property-management surface of ~50 operations covering apartments, multi-unit listings, descriptions, photos, facilities, reviews, rates, length-of-stay pricing, availability, extra costs, discounts, booking terms, payment and cancellation configuration, and bookings. Authentication is via per-partner API keys (with an OAuth 2.0 security service and Bearer-JWT callbacks), sandbox and production hosts are separated, and Holidu runs a HackerOne bug-bounty program. Holidu is backed by EQT Ventures, HV Capital and Northzone.'
image: https://www.holidu.com/favicon.ico
layout: provider
modified: '2026-09-16'
name: Holidu
nav: Providers
network: true
overview: 'Holidu publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Apartment API, Availabilities API, Availability API, and 20 more. Tagged areas include Company, Travel And Leisure, Vacation Rentals, Short-Term Rental, and Hospitality.


  The Holidu catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Holidu''s developer surface includes documentation, API reference, getting-started guide, changelog, support, signup flow, authentication, and 29 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Holidu API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 11
  slug: holidu-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 42.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.69
  coverage:
    artifact_dirs: 30
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 62.4
    developer_ergonomics: 43.6
    discoverability: 78.6
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 91.3
      derived: 0
      marker_coverage: 69.6
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/holidu/holidu-2026-07-25T221319.png
security:
- kind: authentication
  name: Holidu Authentication
  slug: holidu-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Holidu Domain Security
  slug: holidu-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Holidu Vulnerability Disclosure
  slug: holidu-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Manage Holidu rates, availability and length-of-stay pricing
  slug: holidu-manage-rates-availability
  url: https://artifacts.apis.io/holidu/skills/holidu-manage-rates-availability.md
- name: Onboard an apartment to Holidu
  slug: holidu-onboard-apartment
  url: https://artifacts.apis.io/holidu/skills/holidu-onboard-apartment.md
- name: Search Holidu offers and retrieve details
  slug: holidu-search-and-details
  url: https://artifacts.apis.io/holidu/skills/holidu-search-and-details.md
slug: holidu
tags:
- Company
- Travel And Leisure
- Vacation Rentals
- Short-Term Rental
- Hospitality
- Property Management
- Booking
- Channel Manager
- Connectivity
- Affiliates
website: https://www.holidu.com/
---
