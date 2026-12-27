---
access_model:
  confidence: medium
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Sabre Corporation Agentic Access
  operation_count: 8
  slug: sabre-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 2
apis:
- description: Sabre Air Booking API enables flight booking, passenger name record (PNR) creation and management, seat selection, ticketing, and booking modification for travel agencies and online travel application
  name: Sabre Air Booking API
  slug: air-booking
- description: Sabre Cars API provides car rental search, availability, rate shopping, reservation, and management APIs for travel agencies and OTAs, connecting to over 40 global car rental brands across 40,000 loca
  name: Sabre Cars API
  slug: cars
- description: Sabre Destination Content API provides destination guides, points of interest, geo data, and travel inspiration content for travel applications and itinerary planning tools.
  name: Sabre Destination Content API
  slug: destination-content
- description: Sabre Booking Management API provides unified management of multi-segment travel reservations including flights, hotels, and car rentals within a single booking record. Supports booking creation, retr
  name: Sabre Booking Management API
  slug: booking-management
- description: Sabre Rail API provides rail ticket search, booking, and management capabilities connecting to over 30 rail operators worldwide for travel agencies and multi-modal booking platforms.
  name: Sabre Rail API
  slug: rail
- baseURL: https://api.sabre.com
  baseurl_source: spec
  description: Low-fare search and offer retrieval
  name: Sabre Air Shopping API
  phrasing_intents:
  - id: bargainFinderMaxSearch
    intent: Search for the lowest air fares
    question: What is the cheapest flight between two cities right now?
  - id: bargainFinderMaxReShop
    intent: Re-shop an itinerary for updated pricing
    question: Can I check current pricing on an itinerary I already picked?
  phrasing_ops: 2
  slug: sabre-air-shopping-api
- baseURL: https://api.sabre.com
  baseurl_source: spec
  description: Token-based authentication
  name: Sabre Authentication API
  phrasing_intents:
  - id: getAuthToken
    intent: Get an OAuth2 access token
    question: How do I get a bearer token to call the Sabre API?
  phrasing_ops: 1
  slug: sabre-authentication-api
- baseURL: https://api.sabre.com
  baseurl_source: spec
  description: Reservation management
  name: Sabre Hotel Booking API
  phrasing_intents:
  - id: createHotelReservation
    intent: Book a hotel room
    question: How do I book a room at a hotel by its code?
  - id: getHotelReservation
    intent: Get a hotel reservation
    question: What are the details of a hotel booking?
  - id: cancelHotelReservation
    intent: Cancel a hotel reservation
    question: Can I cancel a hotel booking before check-in?
  phrasing_ops: 3
  slug: sabre-hotel-booking-api
- baseURL: https://api.sabre.com
  baseurl_source: spec
  description: Search and availability operations
  name: Sabre Hotel Search API
  phrasing_intents:
  - id: searchHotelAvailability
    intent: Search hotels and rates in a destination
    question: Which hotels are available in Paris for my dates?
  - id: getHotelRates
    intent: Get room rates and cancellation rules for a hotel
    question: What room types and rates are available at a specific hotel?
  phrasing_ops: 2
  slug: sabre-hotel-search-api
- description: 'Sabre Cruise API is the XML transaction interface between the Sabre GDS and cruise lines, covering sailing, rate option, category, cabin, dining and transportation availability, cabin holds, pricing, '
  name: Sabre Cruise API
  slug: cruise
artifact_total: 74
collections:
- collection_type: open
  name: Sabre Bargain Finder Max Air Shopping API
  slug: open-sabre-air-shopping-api
- collection_type: open
  name: Sabre Bargain Finder Max Air Shopping Authentication API
  slug: open-sabre-authentication-api
- collection_type: open
  name: Sabre Bargain Finder Max API
  slug: open-sabre-bargain-finder-max
- collection_type: open
  name: Sabre Bargain Finder Max Air Shopping Hotel Booking API
  slug: open-sabre-hotel-booking-api
- collection_type: open
  name: Sabre Bargain Finder Max Air Shopping Hotel Search API
  slug: open-sabre-hotel-search-api
- collection_type: open
  name: Sabre Hotels API
  slug: open-sabre-hotels
common:
- group: other
  href: https://artifacts.apis.io/sabre/overlays/sabre-air-shopping-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sabre-air-shopping-api-phrasing-overlay.yaml
- group: design
  href: https://artifacts.apis.io/sabre/rules/sabre-rules.yml
  title: ''
  type: Spectral
  url: rules/sabre-rules.yml
- group: design
  href: https://artifacts.apis.io/sabre/rules/sabre-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sabre-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sabre/json-ld/sabre-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sabre-context.jsonld
- group: agent
  href: https://artifacts.apis.io/sabre/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sabre/data-model/sabre-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sabre-data-model.yml
- group: design
  href: https://artifacts.apis.io/sabre/errors/sabre-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sabre-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sabre/conformance/sabre-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sabre-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sabre/llms/sabre-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sabre-llms.txt
- group: agent
  href: https://artifacts.apis.io/sabre/mcp/sabre-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sabre-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sabre/well-known/sabre-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sabre-well-known.yml
- group: other
  href: https://artifacts.apis.io/sabre/hosts/sabre-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sabre-hosts.yml
- group: build
  href: https://artifacts.apis.io/sabre/integrations/sabre-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sabre-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sabre/vendors/sabre-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sabre-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sabre.com/about/privacy
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sabre/overview
- group: commercial
  href: https://artifacts.apis.io/sabre/plans/sabre-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sabre-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sabre/rate-limits/sabre-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sabre-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sabre/finops/sabre-finops.yml
  title: ''
  type: FinOps
  url: finops/sabre-finops.yml
- group: other
  href: https://artifacts.apis.io/sabre/capabilities/sabre-capability-edges.yml
  title: Sabre Business Capability Map
  type: CapabilityMap
  url: capabilities/sabre-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sabre/agentic-access/sabre-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sabre-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sabre/security/sabre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sabre-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sabre/authentication/sabre-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sabre-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sabre-corporation
- group: start
  title: ''
  type: Portal
  url: https://developer.sabre.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sabre.com/
- group: company
  title: ''
  type: Website
  url: https://www.sabre.com/
- group: operate
  title: ''
  type: Support
  url: https://developer.sabre.com/support
- group: company
  title: ''
  type: Blog
  url: https://developer.sabre.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SabreDevStudio
- group: build
  title: ''
  type: SDKs
  url: https://github.com/SabreDevStudio
- group: design
  href: https://artifacts.apis.io/sabre/rules/sabre-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sabre-rules.yml
- group: docs
  href: https://artifacts.apis.io/sabre/json-schema/sabre-itinerary-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sabre-itinerary-schema.json
- group: docs
  href: https://artifacts.apis.io/sabre/json-schema/sabre-hotel-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sabre-hotel-schema.json
- group: design
  href: https://artifacts.apis.io/sabre/json-structure/sabre-air-itinerary-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/sabre-air-itinerary-structure.json
- group: design
  href: https://artifacts.apis.io/sabre/json-structure/sabre-hotel-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/sabre-hotel-structure.json
- group: design
  href: https://artifacts.apis.io/sabre/json-ld/sabre-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/sabre-context.jsonld
- group: design
  href: https://artifacts.apis.io/sabre/vocabulary/sabre-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sabre-vocabulary.yml
created: '2026-03-18'
description: Sabre Corporation is a leading technology provider for the global travel industry, operating one of the world’s largest travel marketplaces through its Global Distribution System (GDS). Sabre offers a comprehensive suite of APIs enabling air shopping, flight booking, hotel reservations, car rentals, rail ticketing, and travel agency workflow automation. These APIs empower airlines, hotels, travel agencies, and online travel agencies (OTAs) to build innovative travel solutions, integrate with Sabre’s extensive content, and deliver seamless booking experiences for travelers worldwide. Sabre also provides data analytics, loyalty program integration, and a robust developer ecosystem with extensive documentation, SDKs, and support resources to help partners create customized travel solutions.
examples:
- key_count: 2
  name: Sabre Corporation Bargain Finder Max Search Example
  slug: sabre-bargain-finder-max-search-example
- key_count: 2
  name: Sabre Corporation Get Auth Token Example
  slug: sabre-get-auth-token-example
- key_count: 2
  name: Sabre Corporation Hotel Search Example
  slug: sabre-hotel-search-example
finops:
- has_sources: true
  method: generated
  name: Sabre Corporation Finops
  primary_unit: ''
  service_category: Travel / GDS
  slug: sabre-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sabre.png
json_schemas:
- name: Address
  property_count: 5
  slug: sabre-address
- name: AirportSearch
  property_count: 2
  slug: sabre-airportsearch
- name: APIError
  property_count: 4
  slug: sabre-apierror
- name: BFMRequest
  property_count: 1
  slug: sabre-bfmrequest
- name: BFMResponse
  property_count: 1
  slug: sabre-bfmresponse
- name: CancellationResponse
  property_count: 3
  slug: sabre-cancellation-response
- name: CancellationResponse
  property_count: 3
  slug: sabre-cancellationresponse
- name: CitySearch
  property_count: 2
  slug: sabre-citysearch
- name: ErrorResponse
  property_count: 4
  slug: sabre-errorresponse
- name: FlightSegment
  property_count: 11
  slug: sabre-flightsegment
- name: GeoCodeSearch
  property_count: 3
  slug: sabre-geocodesearch
- name: GuestInfo
  property_count: 6
  slug: sabre-guestinfo
- name: HotelRatesResponse
  property_count: 3
  slug: sabre-hotel-rates-response
- name: HotelReservationRequest
  property_count: 8
  slug: sabre-hotel-reservation-request
- name: HotelReservationResponse
  property_count: 8
  slug: sabre-hotel-reservation-response
- name: Sabre Hotel
  property_count: 10
  slug: sabre-hotel
- name: HotelSearchRequest
  property_count: 6
  slug: sabre-hotel-search-request
- name: HotelSearchResponse
  property_count: 3
  slug: sabre-hotel-search-response
- name: HotelRatesResponse
  property_count: 3
  slug: sabre-hotelratesresponse
- name: HotelReservationRequest
  property_count: 8
  slug: sabre-hotelreservationrequest
- name: HotelReservationResponse
  property_count: 8
  slug: sabre-hotelreservationresponse
- name: HotelSearchRequest
  property_count: 6
  slug: sabre-hotelsearchrequest
- name: HotelSearchResponse
  property_count: 3
  slug: sabre-hotelsearchresponse
- name: HotelSummary
  property_count: 8
  slug: sabre-hotelsummary
- name: Sabre Itinerary
  property_count: 5
  slug: sabre-itinerary
- name: OriginDestinationInformation
  property_count: 4
  slug: sabre-origindestinationinformation
- name: OriginDestinationOption
  property_count: 1
  slug: sabre-origindestinationoption
- name: PaymentInfo
  property_count: 4
  slug: sabre-paymentinfo
- name: PricedItinerary
  property_count: 3
  slug: sabre-priceditinerary
- name: Rate
  property_count: 2
  slug: sabre-rate
- name: RatePlan
  property_count: 7
  slug: sabre-rateplan
- name: ReShopRequest
  property_count: 1
  slug: sabre-re-shop-request
- name: ReShopRequest
  property_count: 1
  slug: sabre-reshoprequest
- name: RoomType
  property_count: 6
  slug: sabre-roomtype
- name: TokenResponse
  property_count: 3
  slug: sabre-token-response
- name: TokenResponse
  property_count: 3
  slug: sabre-tokenresponse
- name: TravelerInfoSummary
  property_count: 2
  slug: sabre-travelerinfosummary
- name: TravelPreferences
  property_count: 3
  slug: sabre-travelpreferences
json_structures:
- name: Sabre Corporation Air Itinerary Structure
  property_count: 0
  slug: sabre-air-itinerary-structure
- name: Sabre Corporation Hotel Structure
  property_count: 0
  slug: sabre-hotel-structure
- name: Sabre Corporation Structure
  property_count: 0
  slug: sabre-structure
jsonld:
- class_count: 37
  name: Sabre Context
  property_count: 10
  slug: sabre-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sabre.com over HTTP.
  name: Sabre Corporation MCP Server
  slug: sabre
modified: '2026-05-19'
name: Sabre Corporation
nav: Providers
network: true
overview: 'Sabre Corporation publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Sabre Air Shopping API, Sabre Authentication API, Sabre Hotel Booking API, and 7 more. Tagged areas include Travel, GDS, Airlines, Hotels, and Car Rental.


  The Sabre Corporation catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sabre Corporation''s developer surface includes authentication, developer portal, documentation, support, engineering blog, and 33 more developer resources.'
plans:
- name: Sabre Corporation Plans Pricing
  plan_count: 1
  slug: sabre-plans-pricing
press:
- date: ''
  title: Sabre unveils once-in-a-generation company rebuild and ...
  url: https://www.prnewswire.com/news-releases/sabre-unveils-once-in-a-generation-company-rebuild-and-its-ai-first-platform-at-itb-berlin-2026-302701932.html
- date: ''
  title: SABR Stock Price, News & Analysis
  url: https://www.stocktitan.net/overview/SABR/
- date: ''
  title: 'Sabre: the open platform powering modern travel'
  url: https://www.sabre.com/
- date: ''
  title: Sabre Forges 10-Year Partnership with Google to Build ...
  url: https://www.googlecloudpresscorner.com/2020-01-21-Sabre-Forges-10-Year-Partnership-with-Google-to-Build-the-Future-of-Travel
- date: ''
  title: Press Releases Archive
  url: https://www.sabre.com/releases/
random_paper: 5
rate_limits:
- limit_count: 1
  name: Sabre Corporation Rate Limits
  slug: sabre-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Sabre Corporation — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: sabre-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Sabre Corporation API Rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 4
    warn: 4
  slug: sabre-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.19
  coverage:
    artifact_dirs: 34
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 67.9
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sabre/sabre-2026-06-20T193316.png
security:
- kind: authentication
  name: Sabre Corporation Authentication
  slug: sabre-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sabre Corporation Domain Security
  slug: sabre-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: sabre-air-shopping
  slug: sabre-air-shopping
  url: https://artifacts.apis.io/sabre/skills/sabre-air-shopping.md
- name: sabre-hotel-booking
  slug: sabre-hotel-booking
  url: https://artifacts.apis.io/sabre/skills/sabre-hotel-booking.md
- name: sabre-hotel-search-and-rates
  slug: sabre-hotel-search-and-rates
  url: https://artifacts.apis.io/sabre/skills/sabre-hotel-search-and-rates.md
- name: sample-skill
  slug: sabre-sample-skill
  url: https://artifacts.apis.io/sabre/skills/sabre-sample-skill.md
slug: sabre
tags:
- Travel
- GDS
- Airlines
- Hotels
- Car Rental
- Booking
website: https://www.sabre.com/
---
