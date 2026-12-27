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
  band: agent-aware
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
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: BlaBlaCar Bus API Agentic Access
  operation_count: 7
  slug: blablacar-bus-api-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 5
apis:
- baseURL: https://bus-api.blablacar.com/v1
  baseurl_source: spec
  description: Create and manage bookings
  name: BlaBlaCar Bus API Bookings API
  slug: blablacar-bus-api-bookings-api
- baseURL: https://bus-api.blablacar.com/v1
  baseurl_source: spec
  description: Search and browse available coach routes
  name: BlaBlaCar Bus API Routes API
  slug: blablacar-bus-api-routes-api
- baseURL: https://bus-api.blablacar.com/v1
  baseurl_source: spec
  description: Access station information
  name: BlaBlaCar Bus API Stations API
  slug: blablacar-bus-api-stations-api
- baseURL: https://bus-api.blablacar.com/v1
  baseurl_source: spec
  description: Retrieve and manage passenger tickets
  name: BlaBlaCar Bus API Tickets API
  slug: blablacar-bus-api-tickets-api
- baseURL: https://bus-api.blablacar.com/v1
  baseurl_source: spec
  description: Search trip availability and pricing
  name: BlaBlaCar Bus API Trips API
  slug: blablacar-bus-api-trips-api
artifact_total: 56
collections:
- collection_type: open
  name: BlaBlaCar Bus Bookings API
  slug: open-blablacar-bus-api-bookings-api
- collection_type: open
  name: BlaBlaCar Bus Bookings Routes API
  slug: open-blablacar-bus-api-routes-api
- collection_type: open
  name: BlaBlaCar Bus Bookings Stations API
  slug: open-blablacar-bus-api-stations-api
- collection_type: open
  name: BlaBlaCar Bus Bookings Tickets API
  slug: open-blablacar-bus-api-tickets-api
- collection_type: open
  name: BlaBlaCar Bus Bookings Trips API
  slug: open-blablacar-bus-api-trips-api
common:
- group: design
  href: https://artifacts.apis.io/blablacar-bus-api/rules/blablacar-bus-api-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/blablacar-bus-api-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/blablacar-bus-api/rules/blablacar-bus-api-rules.yml
  title: ''
  type: Spectral
  url: rules/blablacar-bus-api-rules.yml
- group: design
  href: https://artifacts.apis.io/blablacar-bus-api/rules/blablacar-bus-api-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/blablacar-bus-api-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/blablacar-bus-api/json-ld/blablacar-bus-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blablacar-bus-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/blablacar-bus-api/vocabulary/blablacar-bus-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blablacar-bus-api-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blablacar-bus-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blablacar-bus-api/data-model/blablacar-bus-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blablacar-bus-api-data-model.yml
- group: auth
  href: https://artifacts.apis.io/blablacar-bus-api/security/blablacar-bus-api-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/blablacar-bus-api-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/blablacar-bus-api/errors/blablacar-bus-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blablacar-bus-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blablacar-bus-api/conformance/blablacar-bus-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blablacar-bus-api-conformance.yml
- group: other
  href: https://artifacts.apis.io/blablacar-bus-api/hosts/blablacar-bus-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blablacar-bus-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/blablacar-bus-api/packages/blablacar-bus-api-packages.yml
  title: ''
  type: SDKs
  url: packages/blablacar-bus-api-packages.yml
- group: build
  href: https://artifacts.apis.io/blablacar-bus-api/packages/blablacar-bus-api-packages.yml
  title: ''
  type: Packages
  url: packages/blablacar-bus-api-packages.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/blablacar-bus-api/overview
- group: commercial
  href: https://artifacts.apis.io/blablacar-bus-api/plans/blablacar-bus-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blablacar-bus-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blablacar-bus-api/rate-limits/blablacar-bus-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blablacar-bus-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blablacar-bus-api/finops/blablacar-bus-api-finops.yml
  title: ''
  type: FinOps
  url: finops/blablacar-bus-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/blablacar-bus-api/agentic-access/blablacar-bus-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blablacar-bus-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blablacar-bus-api/security/blablacar-bus-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blablacar-bus-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blablacar-bus-api/security/blablacar-bus-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blablacar-bus-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blablacar-bus-api/authentication/blablacar-bus-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blablacar-bus-api-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blablacar
- group: company
  title: ''
  type: Website
  url: https://www.blablacar.com/bus
- group: docs
  title: ''
  type: Documentation
  url: https://bus-api.blablacar.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blablacar
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blablacar.com/about-us/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blablacar.com/about-us/privacy-policy
- group: design
  href: https://artifacts.apis.io/blablacar-bus-api/rules/blablacar-bus-api-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/blablacar-bus-api-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/blablacar-bus-api/vocabulary/blablacar-bus-api-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/blablacar-bus-api-vocabulary.yaml
created: '2024-11-14'
description: BlaBlaCar Bus API enables transport operators, OTAs, and travel aggregators to integrate with BlaBlaCar's coach and bus booking platform across Europe. The API provides access to route search, seat availability, booking creation, ticket management, and passenger notifications. BlaBlaCar Bus operates coach services across France, Germany, Poland, Spain, Italy, Ukraine, and other European markets under the BlaBlaBus brand.
examples:
- key_count: 4
  name: BlaBlaCar Bus API Booking Example
  slug: blablacar-bus-api-booking-example
- key_count: 5
  name: BlaBlaCar Bus API Route Example
  slug: blablacar-bus-api-route-example
- key_count: 7
  name: BlaBlaCar Bus API Station Example
  slug: blablacar-bus-api-station-example
- key_count: 9
  name: BlaBlaCar Bus API Ticket Example
  slug: blablacar-bus-api-ticket-example
- key_count: 6
  name: BlaBlaCar Bus API Trip Example
  slug: blablacar-bus-api-trip-example
features:
- description: Search available coach routes between origin and destination stations across European markets with departure dates and passenger counts.
  name: Route Search
- description: Check real-time seat availability and pricing for specific routes, trips, and departure times.
  name: Seat Availability
- description: Create confirmed bookings for passengers with seat selection, passenger details, and payment processing integration.
  name: Booking Creation
- description: Retrieve, modify, and cancel tickets with electronic ticket delivery and QR code generation.
  name: Ticket Management
- description: Access comprehensive station data including names, addresses, GPS coordinates, and amenities across the BlaBlaCar Bus network.
  name: Station Information
- description: Single API integration covering coach routes across France, Germany, Poland, Spain, Italy, Ukraine, and other European markets.
  name: Multi-Market Coverage
finops:
- has_sources: false
  method: generated
  name: BlaBlaCar Bus API Finops
  primary_unit: request
  service_category: API
  slug: blablacar-bus-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blablacar-bus-api.png
integrations:
- description: BlaBlaCar Bus complements the carpooling marketplace, enabling multimodal journey planning combining bus and ridesharing.
  name: BlaBlaCar Carpooling
- description: Station coordinates and route data can be overlaid on mapping platforms for journey visualization.
  name: Google Maps Platform
json_schemas:
- name: BookingRequest
  property_count: 4
  slug: blablacar-bus-api-booking-request
- name: BookingResponse
  property_count: 5
  slug: blablacar-bus-api-booking-response
- name: Booking
  property_count: 4
  slug: blablacar-bus-api-booking
- name: CancellationResponse
  property_count: 3
  slug: blablacar-bus-api-cancellation-response
- name: RouteListResponse
  property_count: 1
  slug: blablacar-bus-api-route-list-response
- name: Route
  property_count: 5
  slug: blablacar-bus-api-route
- name: StationListResponse
  property_count: 1
  slug: blablacar-bus-api-station-list-response
- name: Station
  property_count: 7
  slug: blablacar-bus-api-station
- name: Ticket
  property_count: 9
  slug: blablacar-bus-api-ticket
- name: TripListResponse
  property_count: 1
  slug: blablacar-bus-api-trip-list-response
- name: Trip
  property_count: 6
  slug: blablacar-bus-api-trip
json_structures:
- name: BlaBlaCar Bus API Booking Structure
  property_count: 4
  slug: blablacar-bus-api-booking-structure
- name: BlaBlaCar Bus API Route Structure
  property_count: 5
  slug: blablacar-bus-api-route-structure
- name: BlaBlaCar Bus API Station Structure
  property_count: 7
  slug: blablacar-bus-api-station-structure
- name: BlaBlaCar Bus API Ticket Structure
  property_count: 9
  slug: blablacar-bus-api-ticket-structure
- name: BlaBlaCar Bus API Trip Structure
  property_count: 6
  slug: blablacar-bus-api-trip-structure
jsonld:
- class_count: 13
  name: Blablacar Bus Api Context
  property_count: 20
  slug: blablacar-bus-api-context
layout: provider
modified: '2026-05-19'
name: BlaBlaCar Bus API
nav: Providers
network: true
overview: 'BlaBlaCar Bus API is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Bookings API, Routes API, Stations API, and 2 more. Tagged areas include Booking, Bus, Coach, Europe, and Mobility.


  The BlaBlaCar Bus API catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  BlaBlaCar Bus API''s developer surface includes authentication, documentation, and 27 more developer resources.'
plans:
- name: BlaBlaCar Bus API Plans Pricing
  plan_count: 3
  slug: blablacar-bus-api-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: BlaBlaCar Bus API Rate Limits
  slug: blablacar-bus-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BlaBlaCar Bus API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: blablacar-bus-api-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: BlaBlaCar Bus API API Rules
  rule_count: 71
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 1
  slug: blablacar-bus-api-rules
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: BlaBlaCar Bus API API Rules
  rule_count: 41
  severity_counts:
    error: 13
    hint: 0
    info: 5
    warn: 23
  slug: blablacar-bus-api-spectral-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.71
  coverage:
    artifact_dirs: 30
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 31.8
    developer_ergonomics: 26.2
    discoverability: 62.5
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blablacar-bus-api/blablacar-bus-api-2026-06-20T173332.png
security:
- kind: authentication
  name: BlaBlaCar Bus API Authentication
  slug: blablacar-bus-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BlaBlaCar Bus API Domain Security
  slug: blablacar-bus-api-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BlaBlaCar Bus API Vulnerability Disclosure
  slug: blablacar-bus-api-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: blablacar-bus-api-bookings-workflow
  slug: blablacar-bus-api-bookings-workflow
  url: https://artifacts.apis.io/blablacar-bus-api/skills/blablacar-bus-api-bookings-workflow.md
slug: blablacar-bus-api
tags:
- Booking
- Bus
- Coach
- Europe
- Mobility
- Ticketing
- Transportation
- Travel
use_cases:
- description: Online travel agencies can search and book BlaBlaCar Bus routes alongside trains, flights, and car rentals for multimodal journey planning.
  name: OTA Integration
- description: Price comparison and travel search engines can surface BlaBlaCar Bus options in coach and intercity bus search results.
  name: Travel Aggregator
- description: Enterprise travel management companies can include BlaBlaCar Bus as an affordable intercity transport option for business travelers.
  name: Corporate Travel
- description: Mobility-as-a-Service platforms can integrate BlaBlaCar Bus as a long-distance transport mode in multimodal journey planning.
  name: Mobility Platform
- description: Authorized resellers can distribute BlaBlaCar Bus tickets through their own branded channels and sales touchpoints.
  name: Reseller Programs
website: https://www.blablacar.com/bus
---
