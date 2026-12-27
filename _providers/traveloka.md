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
    agentic_access: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OpenTravel (OTA) 2017B XML connectivity API for channel managers, property-management systems and hotel technology partners. Traveloka hosts the ARI (availability, rates, inventory) and content push e
  name: Traveloka Connect - Connectivity API
  slug: traveloka-connect-connectivity-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The 1.1 Content - Hotel & Room API from Traveloka — 2 operation(s) for 1.1 content - hotel & room.
  name: Traveloka 1.1 Content - Hotel & Room API
  phrasing_intents:
  - id: hotelOperation
    intent: Import hotel and room data (v1)
    question: How do I push hotel and room data into Traveloka using the older v1 endpoint?
  - id: hotelOperationV2
    intent: Import hotel and room data (v1.1)
    question: How do I import hotel and room data with the v1.1 Content API?
  phrasing_ops: 2
  slug: traveloka-1-1-content-hotel-room-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The 2.1 Search - HotelList API from Traveloka — 1 operation(s) for 2.1 search - hotellist.
  name: Traveloka 2.1 Search - HotelList API
  phrasing_intents:
  - id: hotelList
    intent: Search hotels by provider hotel IDs
    question: How do I search for a batch of hotels by their provider IDs?
  phrasing_ops: 1
  slug: traveloka-2-1-search-hotellist-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The 2.2 Search - RoomList API from Traveloka — 1 operation(s) for 2.2 search - roomlist.
  name: Traveloka 2.2 Search - RoomList API
  phrasing_intents:
  - id: roomList
    intent: Search a hotel's rooms
    question: What rooms are available at a hotel for my dates?
  phrasing_ops: 1
  slug: traveloka-2-2-search-roomlist-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The 2.3 Search - BulkRoomList API from Traveloka — 1 operation(s) for 2.3 search - bulkroomlist.
  name: Traveloka 2.3 Search - BulkRoomList API
  phrasing_intents:
  - id: bulkRoomList
    intent: Bulk search rooms across hotels
    question: How do I search for the cheapest room across several hotels at once?
  phrasing_ops: 1
  slug: traveloka-2-3-search-bulkroomlist-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The 3.1 Booking - Book API from Traveloka — 1 operation(s) for 3.1 booking - book.
  name: Traveloka 3.1 Booking - Book API
  phrasing_intents:
  - id: book
    intent: Book a hotel room for a guest
    question: How do I book a hotel room for a group of guests?
  phrasing_ops: 1
  slug: traveloka-3-1-booking-book-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The 3.2 Booking - IssueCheck API from Traveloka — 1 operation(s) for 3.2 booking - issuecheck.
  name: Traveloka 3.2 Booking - IssueCheck API
  phrasing_intents:
  - id: issueCheck
    intent: Check the status of an issued booking
    question: Has my booking been issued yet?
  phrasing_ops: 1
  slug: traveloka-3-2-booking-issuecheck-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The 3.3 Booking - Issue API from Traveloka — 1 operation(s) for 3.3 booking - issue.
  name: Traveloka 3.3 Booking - Issue API
  phrasing_intents:
  - id: issue
    intent: Issue a hotel booking
    question: How do I issue a hotel booking from a request?
  phrasing_ops: 1
  slug: traveloka-3-3-booking-issue-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The 3.4 Booking - BookingSummary API from Traveloka — 1 operation(s) for 3.4 booking - bookingsummary.
  name: Traveloka 3.4 Booking - BookingSummary API
  phrasing_intents:
  - id: bookingSummary
    intent: Get a booking summary
    question: Can I get a summary of a booking by its issuance ID?
  phrasing_ops: 1
  slug: traveloka-3-4-booking-bookingsummary-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The 3.5 Booking - Cancel API from Traveloka — 1 operation(s) for 3.5 booking - cancel.
  name: Traveloka 3.5 Booking - Cancel API
  phrasing_intents:
  - id: cancel
    intent: Cancel a hotel booking
    question: How do I cancel a hotel booking through the API?
  phrasing_ops: 1
  slug: traveloka-3-5-booking-cancel-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The Authorization API from Traveloka — 1 operation(s) for authorization.
  name: Traveloka Authorization API
  phrasing_intents:
  - id: GenerateToken
    intent: Get an access token for the API
    question: How do I get an access token to call the Traveloka API?
  phrasing_ops: 1
  slug: traveloka-authorization-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The Booking API from Traveloka — 4 operation(s) for booking.
  name: Traveloka Booking API
  phrasing_intents:
  - id: postBookingsBookingCreate
    intent: Create a booking
    question: How do I book a room at a partner property?
  - id: getBookings
    intent: List bookings
    question: Which bookings were made in a date range?
  - id: getBookingsDetail
    intent: Get a booking
    question: What are the details of a booking?
  - id: postBookingsCancellationSubmit
    intent: Submit a booking cancellation
    question: How do I cancel a booking?
  phrasing_ops: 4
  slug: traveloka-booking-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The Content API from Traveloka — 2 operation(s) for content.
  name: Traveloka Content API
  phrasing_intents:
  - id: getPropertiesContentHotel
    intent: Get hotel content
    question: How do I get the content of a set of hotels in a country?
  - id: getPropertiesContentRoom
    intent: Get room content
    question: How do I get room details for a property?
  phrasing_ops: 2
  slug: traveloka-content-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: This API is optional and intended for partners who do not have their own master data.
  name: Traveloka Discovery (Optional) API
  phrasing_intents:
  - id: getDiscoveryGetGeo
    intent: Discover a place by coordinates or name
    question: What city or country is at a given latitude and longitude?
  - id: postDiscoveryGetRates
    intent: Find hotels in a place
    question: Which hotels are available in a city for a given check-in and check-out?
  phrasing_ops: 2
  slug: traveloka-discovery-optional-api
- baseURL: https://api.travelokapartnersnetwork.com/v2/
  baseurl_source: declared
  description: The Rate API from Traveloka — 2 operation(s) for rate.
  name: Traveloka Rate API
  phrasing_intents:
  - id: getProperties:getRates
    intent: Get cached rates for several properties
    question: Can I get cached rates for a batch of properties for a date range?
  - id: postPropertiesCheckRate
    intent: Get a dynamic price quote for a room
    question: Can I get an instant quote for a specific room before booking?
  phrasing_ops: 2
  slug: traveloka-rate-api
artifact_total: 37
asyncapis:
- description: ''
  name: Traveloka Connect Webhooks
  slug: traveloka-connect-webhooks
collections:
- collection_type: open
  name: Traveloka Atlas 1.1 Content - Hotel & Room API
  slug: open-traveloka-1-1-content-hotel-room-api
- collection_type: open
  name: Traveloka Atlas 2.1 Search - HotelList API
  slug: open-traveloka-2-1-search-hotellist-api
- collection_type: open
  name: Traveloka Atlas 2.2 Search - RoomList API
  slug: open-traveloka-2-2-search-roomlist-api
- collection_type: open
  name: Traveloka Atlas 2.3 Search - BulkRoomList API
  slug: open-traveloka-2-3-search-bulkroomlist-api
- collection_type: open
  name: Traveloka Atlas 3.1 Booking - Book API
  slug: open-traveloka-3-1-booking-book-api
- collection_type: open
  name: Traveloka Atlas 3.2 Booking - IssueCheck API
  slug: open-traveloka-3-2-booking-issuecheck-api
- collection_type: open
  name: Traveloka Atlas 3.3 Booking - Issue API
  slug: open-traveloka-3-3-booking-issue-api
- collection_type: open
  name: Traveloka Atlas 3.4 Booking - BookingSummary API
  slug: open-traveloka-3-4-booking-bookingsummary-api
- collection_type: open
  name: Traveloka Atlas 3.5 Booking - Cancel API
  slug: open-traveloka-3-5-booking-cancel-api
- collection_type: open
  name: LOKA Authorization API
  slug: open-traveloka-authorization-api
- collection_type: open
  name: LOKA Booking API
  slug: open-traveloka-booking-api
- collection_type: open
  name: LOKA Content API
  slug: open-traveloka-content-api
- collection_type: open
  name: LOKA Discovery (Optional) Discovery (Optional) API
  slug: open-traveloka-discovery-optional-api
- collection_type: open
  name: LOKA Rate API
  slug: open-traveloka-rate-api
common:
- group: other
  href: https://artifacts.apis.io/traveloka/capabilities/traveloka-capability-edges.yml
  title: Traveloka Business Capability Map
  type: CapabilityMap
  url: capabilities/traveloka-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/traveloka/mcp/traveloka-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/traveloka-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.traveloka.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.travelokapartnersnetwork.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.travelokapartnersnetwork.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.travelokapartnersnetwork.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.travelokapartnersnetwork.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.traveloka.com/en-id/help
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.traveloka.com/en-id/help
- group: company
  title: ''
  type: Blog
  url: https://www.traveloka.com/en-id/explore
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/traveloka
- group: start
  title: ''
  type: SignUp
  url: https://traveloka.sg.larksuite.com/share/base/form/shrlg7CyVohw5GHPRXwt8LdPCCW
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.traveloka.com/en-id/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.traveloka.com/en-id/privacy-notice
- group: auth
  href: https://artifacts.apis.io/traveloka/security/traveloka-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/traveloka-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/traveloka/security/traveloka-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/traveloka-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/traveloka/security/traveloka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traveloka-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/traveloka/authentication/traveloka-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traveloka-authentication.yml
- group: design
  href: https://artifacts.apis.io/traveloka/conventions/traveloka-conventions.yml
  title: ''
  type: Conventions
  url: conventions/traveloka-conventions.yml
- group: design
  href: https://artifacts.apis.io/traveloka/conventions/traveloka-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/traveloka-conventions.yml
- group: design
  href: https://artifacts.apis.io/traveloka/errors/traveloka-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/traveloka-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/traveloka/rate-limits/traveloka-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/traveloka-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/traveloka/lifecycle/traveloka-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/traveloka-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/traveloka/conformance/traveloka-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traveloka-conformance.yml
- group: start
  href: https://artifacts.apis.io/traveloka/sandbox/traveloka-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/traveloka-sandbox.yml
- group: build
  href: https://artifacts.apis.io/traveloka/packages/traveloka-packages.yml
  title: ''
  type: Packages
  url: packages/traveloka-packages.yml
- group: design
  href: https://artifacts.apis.io/traveloka/data-model/traveloka-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traveloka-data-model.yml
- group: design
  href: https://artifacts.apis.io/traveloka/asyncapi/traveloka-connect-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/traveloka-connect-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/traveloka/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/traveloka/llms/traveloka-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traveloka-llms.txt
- group: other
  href: https://artifacts.apis.io/traveloka/overlays/traveloka-loka-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/traveloka-loka-partner-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/traveloka/terms/traveloka-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/traveloka-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/traveloka/privacy/traveloka-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/traveloka-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/traveloka/eligibility/traveloka-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/traveloka-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/traveloka/ai-preferences/traveloka-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/traveloka-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/traveloka/data-license/traveloka-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/traveloka-data-license.yml
created: '2026-08-05'
description: 'Traveloka (Traveloka Services Pte. Ltd.) is a Southeast Asian multi-product online travel agency operating across Indonesia, Thailand, Vietnam, Malaysia, Singapore, the Philippines, Australia, Japan and South Korea, selling flights, hotels and alternative stays, activities (Xperience), trains, cruises, buses, car rental and airport transfers. Its API surface is entirely partner-facing and runs in three distinct programs: the Traveloka Partners Network (LOKA) v2 REST API for distribution partners reselling Traveloka accommodation inventory; Traveloka Connect, an OpenTravel (OTA) 2017B XML connectivity API for channel managers and property-management systems pushing availability, rates and content; and Traveloka Atlas, a published JSON specification that accommodation suppliers implement on their own hosts so Traveloka can search and book against them. All three are approval-gated behind a partnership agreement and certification; none offer self-serve signup.'
image: https://ik.imagekit.io/tvlk/image/imageResource/2024/08/09/1723192761223-35bd6fefad235fbb690b6d79b050343f.png?tr=q-75
layout: provider
modified: '2026-08-05'
name: Traveloka
nav: Providers
network: true
overview: 'Traveloka publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including 1.1 Content - Hotel & Room API, 2.1 Search - HotelList API, 2.2 Search - RoomList API, and 12 more. Tagged areas include Travel, Online Travel Agency, Accommodation, Hotel Booking, and Flights.


  The Traveloka catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Traveloka''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 29 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 1
  name: Traveloka Rate Limits
  slug: traveloka-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Traveloka API Rules
  rule_count: 51
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 13
  slug: traveloka-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.02
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 52.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/traveloka/traveloka-2026-08-17T125942.png
security:
- kind: authentication
  name: Traveloka Authentication
  slug: traveloka-authentication
  summary_line: oauth2/apiKey/http · 0 schemes
- kind: domain-security
  name: Traveloka Domain Security
  slug: traveloka-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Traveloka Vulnerability Disclosure
  slug: traveloka-vulnerability-disclosure
  summary_line: Bugcrowd
skill_count: 2
skills:
- name: traveloka-booking-cancellation
  slug: traveloka-booking-cancellation
  url: https://artifacts.apis.io/traveloka/skills/traveloka-booking-cancellation.md
- name: traveloka-search-to-booking
  slug: traveloka-search-to-booking
  url: https://artifacts.apis.io/traveloka/skills/traveloka-search-to-booking.md
slug: traveloka
tags:
- Travel
- Online Travel Agency
- Accommodation
- Hotel Booking
- Flights
- Activities
- Hospitality
- Distribution
- Channel Manager
- Open Travel
- Southeast Asia
- Indonesia
- Hotels
website: https://www.traveloka.com/
---
