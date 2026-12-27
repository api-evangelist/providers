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
    pagination_ratio: paginated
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
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Booking Holdings Agentic Access
  operation_count: 39
  slug: booking-holdings-agentic-access
  summary_line: 39 operations · 39 acting
api_count: 1
apis:
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: declared
  description: 'This API collection is specific for the stay part of the connected trip. </br></br>Use these endpoints to search for stays such as hotels and apartments, check availability, retrieve reviews, and get '
  name: Booking Holdings Accommodations API
  slug: booking-holdings-accommodations-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: declared
  description: Provides endpoints for handling message attachments. </br></br>Use these endpoints to upload and download images shared within conversations.
  name: Booking Holdings Attachments API
  slug: booking-holdings-attachments-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: declared
  description: This API collection is specific to the car rentals part of the connected trip.</br></br> Use these endpoints to search for car rentals, check car details and look for depots and suppliers.
  name: Booking Holdings Cars API
  slug: booking-holdings-cars-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: declared
  description: Provides a list of supported language codes for use in API requests.
  name: Booking Holdings Common/languages API
  slug: booking-holdings-common-languages-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: declared
  description: 'Provides identifiers for a wide range of geographical locations, including airports, countries, cities, and regions. </br></br>Use these identifiers to construct your requests. </br></br>Note: These i'
  name: Booking Holdings Common/locations API
  slug: booking-holdings-common-locations-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: declared
  description: Provides generic payment-related endpoints, including supported currencies and payment types.
  name: Booking Holdings Common/payments API
  slug: booking-holdings-common-payments-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: declared
  description: Provides endpoints to retrieve and manage messaging conversations. </br></br>Use these endpoints to list conversations, fetch conversation details, and track updates.
  name: Booking Holdings Conversations API
  slug: booking-holdings-conversations-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: declared
  description: Provides endpoints for two-way post-booking communication between guests and properties. </br></br>Use these endpoints to send and retrieve messages, exchange images, and check conversation details.
  name: Booking Holdings Messages API
  slug: booking-holdings-messages-api
- baseURL: https://demandapi.booking.com/3.1
  baseurl_source: declared
  description: Enables management of booking orders within the Demand API. </br></br>Use these endpoints to preview and create new orders, check order details, cancel or modify existing orders. This collection is re
  name: Booking Holdings Orders API
  slug: booking-holdings-orders-api
- baseURL: https://supply-xml.booking.com/connections-api
  baseurl_source: declared
  description: Check the connection status of a property.
  name: Booking Holdings Connection status API
  slug: booking-holdings-connection-status-api
- baseURL: https://supply-xml.booking.com/connections-api
  baseurl_source: declared
  description: Retrieve and deactivate active connections with properties.
  name: Booking Holdings Connections API
  slug: booking-holdings-connections-api
- baseURL: https://supply-xml.booking.com/connections-api
  baseurl_source: declared
  description: Retrieve per-property summaries of partial and full disconnections.
  name: Booking Holdings Disconnection summaries API
  slug: booking-holdings-disconnection-summaries-api
- baseURL: https://supply-xml.booking.com/connections-api
  baseurl_source: declared
  description: Retrieve, approve, and reject pending connection requests from properties.
  name: Booking Holdings Requests API
  slug: booking-holdings-requests-api
artifact_total: 113
collections:
- collection_type: open
  name: Booking.com Demand Accommodations API
  slug: open-booking-holdings-accommodations-api
- collection_type: open
  name: Booking.com Demand Accommodations Attachments API
  slug: open-booking-holdings-attachments-api
- collection_type: open
  name: Booking.com Demand Accommodations Cars API
  slug: open-booking-holdings-cars-api
- collection_type: open
  name: Booking.com Demand Accommodations Common/languages API
  slug: open-booking-holdings-common-languages-api
- collection_type: open
  name: Booking.com Demand Accommodations Common/locations API
  slug: open-booking-holdings-common-locations-api
- collection_type: open
  name: Booking.com Demand Accommodations Common/payments API
  slug: open-booking-holdings-common-payments-api
- collection_type: open
  name: Booking.com Demand Accommodations Conversations API
  slug: open-booking-holdings-conversations-api
- collection_type: open
  name: Booking.com Demand Accommodations Messages API
  slug: open-booking-holdings-messages-api
- collection_type: open
  name: Booking.com Demand Accommodations Orders API
  slug: open-booking-holdings-orders-api
common:
- group: design
  href: https://artifacts.apis.io/booking-holdings/rules/booking-holdings-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/booking-holdings-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/booking-holdings/rules/booking-holdings-rules.yml
  title: ''
  type: Spectral
  url: rules/booking-holdings-rules.yml
- group: design
  href: https://artifacts.apis.io/booking-holdings/rules/booking-holdings-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/booking-holdings-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/booking-holdings/rules/booking-com-demand-api-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/booking-com-demand-api-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/booking-holdings/json-ld/booking-holdings-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/booking-holdings-context.jsonld
- group: design
  href: https://artifacts.apis.io/booking-holdings/vocabulary/booking-holdings-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/booking-holdings-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/booking-holdings/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/booking-holdings/data-model/booking-holdings-data-model.yml
  title: ''
  type: DataModel
  url: data-model/booking-holdings-data-model.yml
- group: design
  href: https://artifacts.apis.io/booking-holdings/errors/booking-holdings-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/booking-holdings-problem-types.yml
- group: design
  href: https://artifacts.apis.io/booking-holdings/conformance/booking-holdings-conformance.yml
  title: ''
  type: Conformance
  url: conformance/booking-holdings-conformance.yml
- group: other
  href: https://artifacts.apis.io/booking-holdings/a2a/booking-holdings-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/booking-holdings-a2a.yml
- group: other
  href: https://artifacts.apis.io/booking-holdings/hosts/booking-holdings-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/booking-holdings-hosts.yml
- group: other
  href: https://artifacts.apis.io/booking-holdings/vendors/booking-holdings-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/booking-holdings-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bookingholdings.com/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bookingholdings.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.bookingholdings.com/about/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.booking.com/connectivity/docs/payments-by-booking-onboarding-api/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.booking.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.booking.com/llms-full.txt
- group: agent
  href: https://artifacts.apis.io/booking-holdings/agentic-access/booking-holdings-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/booking-holdings-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/booking-holdings/security/booking-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/booking-holdings-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/booking-holdings/authentication/booking-holdings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/booking-holdings-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bookingholdings
- group: company
  title: ''
  type: Website
  url: https://www.bookingholdings.com
- group: company
  title: ''
  type: About
  url: https://www.bookingholdings.com/about/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.bookingholdings.com
- group: company
  title: ''
  type: Careers
  url: https://www.bookingholdings.com/careers/
- group: commercial
  href: https://artifacts.apis.io/booking-holdings/plans/booking-holdings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/booking-holdings-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/booking-holdings/rate-limits/booking-holdings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/booking-holdings-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/booking-holdings/finops/booking-holdings-finops.yml
  title: ''
  type: FinOps
  url: finops/booking-holdings-finops.yml
- group: design
  href: https://artifacts.apis.io/booking-holdings/rules/booking-com-demand-api-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/booking-com-demand-api-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/booking-holdings/vocabulary/booking-holdings-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/booking-holdings-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/booking-holdings/json-ld/booking-holdings-demand-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/booking-holdings-demand-api-context.jsonld
- group: build
  title: Booking.com
  type: GitHubOrganization
  url: https://github.com/bookingcom
- group: build
  title: OpenTable
  type: GitHubOrganization
  url: https://github.com/opentable
- group: build
  title: KAYAK
  type: GitHubOrganization
  url: https://github.com/kayak
- group: other
  title: Properties
  type: Properties
  url: ''
- group: company
  title: ''
  type: Blog
  url: https://www.bookingholdings.com/feed/
created: '2024-01-01'
description: Booking Holdings is the world's leading provider of online travel and related services, operating a portfolio of brands including Booking.com, Priceline, Agoda, KAYAK, OpenTable, Rentalcars.com, Rocketmiles, FareHarbor, HotelsCombined, Cheapflights, and Momondo. The company connects travelers with accommodations, flights, rental cars, restaurant reservations, and travel experiences worldwide.
examples:
- key_count: 5
  name: Demand Api Accommodations Availability Input Example
  slug: demand-api-accommodations-availability-input-example
- key_count: 6
  name: Demand Api Accommodations Availability Product Output Example
  slug: demand-api-accommodations-availability-product-output-example
- key_count: 6
  name: Demand Api Accommodations Details Data Output Example
  slug: demand-api-accommodations-details-data-output-example
- key_count: 6
  name: Demand Api Accommodations Details Input Example
  slug: demand-api-accommodations-details-input-example
- key_count: 6
  name: Demand Api Accommodations Details Room Output Example
  slug: demand-api-accommodations-details-room-output-example
- key_count: 6
  name: Demand Api Accommodations Location Output Example
  slug: demand-api-accommodations-location-output-example
- key_count: 6
  name: Demand Api Accommodations Policies Output Example
  slug: demand-api-accommodations-policies-output-example
- key_count: 6
  name: Demand Api Accommodations Review Output Example
  slug: demand-api-accommodations-review-output-example
- key_count: 6
  name: Demand Api Accommodations Reviews Scores Output Example
  slug: demand-api-accommodations-reviews-scores-output-example
- key_count: 4
  name: Demand Api Accommodations Search Input Example
  slug: demand-api-accommodations-search-input-example
- key_count: 6
  name: Demand Api Accommodations Search Product Output Example
  slug: demand-api-accommodations-search-product-output-example
- key_count: 6
  name: Demand Api Airports Input Example
  slug: demand-api-airports-input-example
- key_count: 6
  name: Demand Api Cities Input Example
  slug: demand-api-cities-input-example
- key_count: 6
  name: Demand Api Constants Data Output Example
  slug: demand-api-constants-data-output-example
- key_count: 6
  name: Demand Api Countries Input Example
  slug: demand-api-countries-input-example
- key_count: 6
  name: Demand Api Districts Input Example
  slug: demand-api-districts-input-example
- key_count: 6
  name: Demand Api Flights Output Example
  slug: demand-api-flights-output-example
- key_count: 6
  name: Demand Api Landmarks Input Example
  slug: demand-api-landmarks-input-example
- key_count: 4
  name: Demand Api Order Create Booker Input Example
  slug: demand-api-order-create-booker-input-example
- key_count: 1
  name: Demand Api Order Create Payment Input Example
  slug: demand-api-order-create-payment-input-example
- key_count: 6
  name: Demand Api Order Details Booker Output Example
  slug: demand-api-order-details-booker-output-example
- key_count: 6
  name: Demand Api Order Details Data Output Example
  slug: demand-api-order-details-data-output-example
- key_count: 6
  name: Demand Api Orders Preview Product Output Example
  slug: demand-api-orders-preview-product-output-example
- key_count: 6
  name: Demand Api Regions Input Example
  slug: demand-api-regions-input-example
- key_count: 6
  name: Demand Api Trader Output Example
  slug: demand-api-trader-output-example
finops:
- has_sources: true
  method: generated
  name: Booking Holdings Finops
  primary_unit: ''
  service_category: Travel + Accommodations
  slug: booking-holdings-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/booking-holdings.png
json_schemas:
- name: AccommodationsAvailabilityInput
  property_count: 9
  slug: demand-api-accommodations-availability-input
- name: AccommodationsAvailabilityProductOutput
  property_count: 10
  slug: demand-api-accommodations-availability-product-output
- name: AccommodationsDetailsDataOutput
  property_count: 33
  slug: demand-api-accommodations-details-data-output
- name: AccommodationsDetailsInput
  property_count: 13
  slug: demand-api-accommodations-details-input
- name: AccommodationsDetailsRoomOutput
  property_count: 13
  slug: demand-api-accommodations-details-room-output
- name: AccommodationsLocationOutput
  property_count: 7
  slug: demand-api-accommodations-location-output
- name: AccommodationsPoliciesOutput
  property_count: 6
  slug: demand-api-accommodations-policies-output
- name: AccommodationsReviewOutput
  property_count: 9
  slug: demand-api-accommodations-review-output
- name: AccommodationsReviewsScoresOutput
  property_count: 6
  slug: demand-api-accommodations-reviews-scores-output
- name: AccommodationsSearchInput
  property_count: 29
  slug: demand-api-accommodations-search-input
- name: AccommodationsSearchProductOutput
  property_count: 11
  slug: demand-api-accommodations-search-product-output
- name: AirportsInput
  property_count: 9
  slug: demand-api-airports-input
- name: CitiesInput
  property_count: 9
  slug: demand-api-cities-input
- name: ConstantsDataOutput
  property_count: 9
  slug: demand-api-constants-data-output
- name: CountriesInput
  property_count: 9
  slug: demand-api-countries-input
- name: DistrictsInput
  property_count: 9
  slug: demand-api-districts-input
- name: FlightsOutput
  property_count: 7
  slug: demand-api-flights-output
- name: LandmarksInput
  property_count: 9
  slug: demand-api-landmarks-input
- name: OrderCreateBookerInput
  property_count: 6
  slug: demand-api-order-create-booker-input
- name: OrderCreatePaymentInput
  property_count: 6
  slug: demand-api-order-create-payment-input
- name: OrderDetailsBookerOutput
  property_count: 7
  slug: demand-api-order-details-booker-output
- name: OrderDetailsDataOutput
  property_count: 14
  slug: demand-api-order-details-data-output
- name: OrdersPreviewProductOutput
  property_count: 9
  slug: demand-api-orders-preview-product-output
- name: RegionsInput
  property_count: 8
  slug: demand-api-regions-input
- name: TraderOutput
  property_count: 7
  slug: demand-api-trader-output
json_structures:
- name: Demand Api Accommodations Availability Input Structure
  property_count: 9
  slug: demand-api-accommodations-availability-input-structure
- name: Demand Api Accommodations Availability Product Output Structure
  property_count: 10
  slug: demand-api-accommodations-availability-product-output-structure
- name: Demand Api Accommodations Details Data Output Structure
  property_count: 33
  slug: demand-api-accommodations-details-data-output-structure
- name: Demand Api Accommodations Details Input Structure
  property_count: 13
  slug: demand-api-accommodations-details-input-structure
- name: Demand Api Accommodations Details Room Output Structure
  property_count: 13
  slug: demand-api-accommodations-details-room-output-structure
- name: Demand Api Accommodations Location Output Structure
  property_count: 7
  slug: demand-api-accommodations-location-output-structure
- name: Demand Api Accommodations Policies Output Structure
  property_count: 6
  slug: demand-api-accommodations-policies-output-structure
- name: Demand Api Accommodations Review Output Structure
  property_count: 9
  slug: demand-api-accommodations-review-output-structure
- name: Demand Api Accommodations Reviews Scores Output Structure
  property_count: 6
  slug: demand-api-accommodations-reviews-scores-output-structure
- name: Demand Api Accommodations Search Input Structure
  property_count: 29
  slug: demand-api-accommodations-search-input-structure
- name: Demand Api Accommodations Search Product Output Structure
  property_count: 11
  slug: demand-api-accommodations-search-product-output-structure
- name: Demand Api Airports Input Structure
  property_count: 9
  slug: demand-api-airports-input-structure
- name: Demand Api Cities Input Structure
  property_count: 9
  slug: demand-api-cities-input-structure
- name: Demand Api Constants Data Output Structure
  property_count: 9
  slug: demand-api-constants-data-output-structure
- name: Demand Api Countries Input Structure
  property_count: 9
  slug: demand-api-countries-input-structure
- name: Demand Api Districts Input Structure
  property_count: 9
  slug: demand-api-districts-input-structure
- name: Demand Api Flights Output Structure
  property_count: 7
  slug: demand-api-flights-output-structure
- name: Demand Api Landmarks Input Structure
  property_count: 9
  slug: demand-api-landmarks-input-structure
- name: Demand Api Order Create Booker Input Structure
  property_count: 6
  slug: demand-api-order-create-booker-input-structure
- name: Demand Api Order Create Payment Input Structure
  property_count: 6
  slug: demand-api-order-create-payment-input-structure
- name: Demand Api Order Details Booker Output Structure
  property_count: 7
  slug: demand-api-order-details-booker-output-structure
- name: Demand Api Order Details Data Output Structure
  property_count: 14
  slug: demand-api-order-details-data-output-structure
- name: Demand Api Orders Preview Product Output Structure
  property_count: 9
  slug: demand-api-orders-preview-product-output-structure
- name: Demand Api Regions Input Structure
  property_count: 8
  slug: demand-api-regions-input-structure
- name: Demand Api Trader Output Structure
  property_count: 7
  slug: demand-api-trader-output-structure
jsonld:
- class_count: 21
  name: Booking Holdings Context
  property_count: 34
  slug: booking-holdings-context
- class_count: 37
  name: Booking Holdings Demand Api Context
  property_count: 284
  slug: booking-holdings-demand-api-context
layout: provider
modified: '2026-06-02'
name: Booking Holdings
nav: Providers
network: true
overview: 'Booking Holdings publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accommodations API, Attachments API, Cars API, and 10 more. Tagged areas include Accommodation, Airlines, Car Rentals, Hospitality, and Hotels.


  The Booking Holdings catalog on APIs.io includes 2 JSON-LD contexts and 4 Spectral governance rulesets.


  Booking Holdings'' developer surface includes getting-started guide, API reference, authentication, engineering blog, and 33 more developer resources.'
plans:
- name: Booking Holdings Plans Pricing
  plan_count: 2
  slug: booking-holdings-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Booking Holdings Rate Limits
  slug: booking-holdings-rate-limits
rules:
- authorship: generated
  effective_rule_count: 30
  extends: []
  name: Booking Holdings — booking com demand api rules
  rule_count: 30
  severity_counts:
    error: 10
    hint: 0
    info: 7
    warn: 13
  slug: booking-com-demand-api-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Booking Holdings — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: booking-holdings-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Booking Holdings API Rules
  rule_count: 65
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 7
  slug: booking-holdings-rules
- authorship: generated
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Booking Holdings API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: booking-holdings-spectral-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.14
  coverage:
    artifact_dirs: 31
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.0
  facets:
    access_clarity: 12.8
    contract_governance: 31.8
    contract_quality: 34.2
    developer_ergonomics: 41.3
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 20.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 10
      marker_coverage: 71.4
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/booking-holdings/booking-holdings-2026-06-20T173602.png
security:
- kind: authentication
  name: Booking Holdings Authentication
  slug: booking-holdings-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Booking Holdings Domain Security
  slug: booking-holdings-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: booking-holdings-accommodations-search-and-details
  slug: booking-holdings-accommodations-search-and-details
  url: https://artifacts.apis.io/booking-holdings/skills/booking-holdings-accommodations-search-and-details.md
- name: booking-holdings-approve-request
  slug: booking-holdings-approve-request
  url: https://artifacts.apis.io/booking-holdings/skills/booking-holdings-approve-request.md
- name: booking-holdings-create-order
  slug: booking-holdings-create-order
  url: https://artifacts.apis.io/booking-holdings/skills/booking-holdings-create-order.md
- name: booking-holdings-messages-workflow
  slug: booking-holdings-messages-workflow
  url: https://artifacts.apis.io/booking-holdings/skills/booking-holdings-messages-workflow.md
slug: booking-holdings
tags:
- Accommodation
- Airlines
- Car Rentals
- Hospitality
- Hotels
- Restaurant
- Travel
website: https://www.bookingholdings.com
---
