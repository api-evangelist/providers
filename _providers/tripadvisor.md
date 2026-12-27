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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Tripadvisor Agentic Access
  operation_count: 8
  slug: tripadvisor-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.content.tripadvisor.com/api/v1
  baseurl_source: declared
  description: Availability endpoint called in real-time when users view hotel pages on Tripadvisor to retrieve pricing and room availability.
  name: Tripadvisor Availability API
  phrasing_intents:
  - id: checkAvailability
    intent: Check hotel availability and pricing
    question: How do I check room availability and prices for a hotel?
  phrasing_ops: 1
  slug: tripadvisor-availability-api
- baseURL: https://api.content.tripadvisor.com/api/v1
  baseurl_source: declared
  description: Configuration endpoint that Tripadvisor queries to discover the partner's supported features and API version.
  name: Tripadvisor Configuration API
  phrasing_intents:
  - id: getConfiguration
    intent: Get the partner's API configuration
    question: Which API version and features does my partner configuration support?
  phrasing_ops: 1
  slug: tripadvisor-configuration-api
- baseURL: https://api.content.tripadvisor.com/api/v1
  baseurl_source: declared
  description: Hotel inventory endpoint queried daily by Tripadvisor to import the partner's full list of connected hotels.
  name: Tripadvisor Hotel Inventory API
  phrasing_intents:
  - id: getHotelInventory
    intent: List hotel properties connected for availability checks
    question: Which of my hotel properties are connected for availability checking?
  phrasing_ops: 1
  slug: tripadvisor-hotel-inventory-api
- baseURL: https://api.content.tripadvisor.com/api/v1
  baseurl_source: declared
  description: Retrieve comprehensive information about a specific location including name, address, rating, and Tripadvisor listing URLs.
  name: Tripadvisor Location Details API
  phrasing_intents:
  - id: getLocationDetails
    intent: Get a location's details
    question: What is the rating and address of a hotel or restaurant on Tripadvisor?
  phrasing_ops: 1
  slug: tripadvisor-location-details-api
- baseURL: https://api.content.tripadvisor.com/api/v1
  baseurl_source: declared
  description: Access high-quality recent photos for a specific location in multiple size formats.
  name: Tripadvisor Location Photos API
  phrasing_intents:
  - id: getLocationPhotos
    intent: Get recent photos of a location
    question: What are the latest photos of a hotel or restaurant on Tripadvisor?
  phrasing_ops: 1
  slug: tripadvisor-location-photos-api
- baseURL: https://api.content.tripadvisor.com/api/v1
  baseurl_source: declared
  description: Retrieve the most recent reviews for a specific location, up to 5 reviews per request.
  name: Tripadvisor Location Reviews API
  phrasing_intents:
  - id: getLocationReviews
    intent: Get recent reviews for a location
    question: What are the latest reviews for a hotel or restaurant?
  phrasing_ops: 1
  slug: tripadvisor-location-reviews-api
- baseURL: https://api.content.tripadvisor.com/api/v1
  baseurl_source: declared
  description: Search for locations by keyword query or geographic proximity. Returns up to 10 matching locations per request.
  name: Tripadvisor Location Search API
  phrasing_intents:
  - id: searchForLocations
    intent: Search for a location by text
    question: How do I find a hotel or restaurant by name?
  - id: searchForNearbyLocations
    intent: Find locations near a point
    question: Which restaurants are near a given latitude and longitude?
  phrasing_ops: 2
  slug: tripadvisor-location-search-api
artifact_total: 63
collections:
- collection_type: open
  name: Tripadvisor Content Availability API
  slug: open-tripadvisor-availability-api
- collection_type: open
  name: Tripadvisor Content Availability Configuration API
  slug: open-tripadvisor-configuration-api
- collection_type: open
  name: Tripadvisor Content API
  slug: open-tripadvisor-content-api
- collection_type: open
  name: Tripadvisor Hotel Availability Check API
  slug: open-tripadvisor-hotel-availability-check-api
- collection_type: open
  name: Tripadvisor Content Availability Hotel Inventory API
  slug: open-tripadvisor-hotel-inventory-api
- collection_type: open
  name: Tripadvisor Content Availability Location Details API
  slug: open-tripadvisor-location-details-api
- collection_type: open
  name: Tripadvisor Content Availability Location Photos API
  slug: open-tripadvisor-location-photos-api
- collection_type: open
  name: Tripadvisor Content Availability Location Search API
  slug: open-tripadvisor-location-search-api
common:
- group: agent
  href: https://artifacts.apis.io/tripadvisor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tripadvisor/rules/tripadvisor-rules.yml
  title: ''
  type: Spectral
  url: rules/tripadvisor-rules.yml
- group: design
  href: https://artifacts.apis.io/tripadvisor/rules/tripadvisor-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tripadvisor-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tripadvisor/data-model/tripadvisor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tripadvisor-data-model.yml
- group: design
  href: https://artifacts.apis.io/tripadvisor/errors/tripadvisor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tripadvisor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tripadvisor/conformance/tripadvisor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tripadvisor-conformance.yml
- group: other
  href: https://artifacts.apis.io/tripadvisor/overlays/tripadvisor-availability-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tripadvisor-availability-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tripadvisor/hosts/tripadvisor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tripadvisor-hosts.yml
- group: build
  href: https://artifacts.apis.io/tripadvisor/integrations/tripadvisor-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tripadvisor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tripadvisor/vendors/tripadvisor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tripadvisor-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/tripadvisor/plans/tripadvisor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tripadvisor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tripadvisor/rate-limits/tripadvisor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tripadvisor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tripadvisor/finops/tripadvisor-finops.yml
  title: ''
  type: FinOps
  url: finops/tripadvisor-finops.yml
- group: other
  href: https://artifacts.apis.io/tripadvisor/capabilities/tripadvisor-capability-edges.yml
  title: Tripadvisor Business Capability Map
  type: CapabilityMap
  url: capabilities/tripadvisor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tripadvisor/agentic-access/tripadvisor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tripadvisor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tripadvisor/security/tripadvisor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripadvisor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tripadvisor/authentication/tripadvisor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tripadvisor-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tripadvisor.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tripadvisor
- group: company
  title: Tripadvisor
  type: Website
  url: https://www.tripadvisor.com
- group: start
  title: Tripadvisor Developer Portal
  type: DeveloperPortal
  url: https://developer-tripadvisor.com
- group: docs
  title: Content API Reference
  type: Documentation
  url: https://tripadvisor-content-api.readme.io/reference/overview
- group: start
  title: Register for Content API
  type: Signup
  url: https://developer-tripadvisor.com/content-api/
- group: commercial
  title: Content API Terms of Use
  type: TermsOfService
  url: https://developer-tripadvisor.com/content-api/terms-of-use/
- group: build
  title: Tripadvisor GitHub Organization
  type: GitHubOrganization
  url: https://github.com/tripadvisor
- group: build
  title: Tripadvisor Developers GitHub
  type: GitHubOrganization
  url: https://github.com/tripadvisor-dev
- group: design
  href: https://artifacts.apis.io/tripadvisor/json-ld/tripadvisor-context.jsonld
  title: Tripadvisor JSON-LD Context
  type: JSONLD
  url: json-ld/tripadvisor-context.jsonld
- group: docs
  href: https://artifacts.apis.io/tripadvisor/json-schema/tripadvisor-location-schema.json
  title: Location JSON Schema
  type: JSONSchema
  url: json-schema/tripadvisor-location-schema.json
- group: docs
  href: https://artifacts.apis.io/tripadvisor/json-schema/tripadvisor-review-schema.json
  title: Review JSON Schema
  type: JSONSchema
  url: json-schema/tripadvisor-review-schema.json
- group: docs
  href: https://artifacts.apis.io/tripadvisor/json-schema/tripadvisor-hotel-availability-schema.json
  title: Hotel Availability JSON Schema
  type: JSONSchema
  url: json-schema/tripadvisor-hotel-availability-schema.json
- group: design
  href: https://artifacts.apis.io/tripadvisor/rules/tripadvisor-rules.yml
  title: Tripadvisor Spectral Rules
  type: SpectralRules
  url: rules/tripadvisor-rules.yml
- group: design
  href: https://artifacts.apis.io/tripadvisor/vocabulary/tripadvisor-vocabulary.yml
  title: Tripadvisor Vocabulary
  type: Vocabulary
  url: vocabulary/tripadvisor-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://tripadvisor-content-api.readme.io/llms.txt
coverage:
  checked: '2026-12-11'
  detail: Developer portal pages require JavaScript rendering and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://developer-tripadvisor.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-03'
description: Tripadvisor is the world's largest travel guidance platform, helping hundreds of millions of travelers each month find places to stay, things to do, and restaurants through reviews, photos, and tools. The platform maintains over 7.5 million locations and 1 billion reviews across 43 markets and 29 languages. Tripadvisor provides APIs for content integration, hotel connectivity, and restaurant reservations.
examples:
- key_count: 2
  name: Tripadvisor Check Hotel Availability Example
  slug: tripadvisor-check-hotel-availability-example
- key_count: 2
  name: Tripadvisor Get Location Details Example
  slug: tripadvisor-get-location-details-example
- key_count: 2
  name: Tripadvisor Get Location Reviews Example
  slug: tripadvisor-get-location-reviews-example
- key_count: 2
  name: Tripadvisor Search For Locations Example
  slug: tripadvisor-search-for-locations-example
features:
- name: Location Search
- name: Nearby Search
- name: Location Details
- name: Location Photos
- name: Location Reviews
- name: Hotel Availability Check
- name: Hotel Inventory Management
- name: 7.5 Million Locations
- name: 1 Billion Reviews
- name: 29 Languages
- name: 43 Markets
finops:
- has_sources: true
  method: generated
  name: Tripadvisor Finops
  primary_unit: ''
  service_category: Travel Content / Reviews API
  slug: tripadvisor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tripadvisor.png
integrations:
- name: Booking.com
- name: Expedia
- name: Hotels.com
- name: Viator
- name: TheFork
json_schemas:
- name: AvailabilityRequest
  property_count: 11
  slug: tripadvisor-availability-request
- name: AvailabilityResponse
  property_count: 3
  slug: tripadvisor-availability-response
- name: ConfigResponse
  property_count: 3
  slug: tripadvisor-config-response
- name: Tripadvisor Hotel Availability Response
  property_count: 3
  slug: tripadvisor-hotel-availability
- name: HotelInventoryResponse
  property_count: 3
  slug: tripadvisor-hotel-inventory-response
- name: LocationDetails
  property_count: 27
  slug: tripadvisor-location-details
- name: LocationPhotosResponse
  property_count: 1
  slug: tripadvisor-location-photos-response
- name: LocationReviewsResponse
  property_count: 1
  slug: tripadvisor-location-reviews-response
- name: Tripadvisor Location
  property_count: 25
  slug: tripadvisor-location
- name: LocationSearchResponse
  property_count: 1
  slug: tripadvisor-location-search-response
- name: Tripadvisor Review
  property_count: 14
  slug: tripadvisor-review
json_structures:
- name: Tripadvisor Location Structure
  property_count: 0
  slug: tripadvisor-location-structure
jsonld:
- class_count: 0
  name: Tripadvisor Context
  property_count: 7
  slug: tripadvisor-context
layout: provider
modified: '2026-06-03'
name: Tripadvisor
nav: Providers
network: true
overview: 'Tripadvisor publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Availability API, Configuration API, Hotel Inventory API, and 4 more. Tagged areas include Attractions, Hotels, Hospitality, Restaurant, and Reviews.


  The Tripadvisor catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tripadvisor''s developer surface includes authentication, engineering blog, documentation, signup flow, and 29 more developer resources.'
plans:
- name: Tripadvisor Plans Pricing
  plan_count: 2
  slug: tripadvisor-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Tripadvisor Rate Limits
  slug: tripadvisor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Tripadvisor — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: tripadvisor-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Tripadvisor API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 7
  slug: tripadvisor-rules
score:
  band: developing
  composite: 41.5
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
    base: 42.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.54
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 67.9
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tripadvisor/tripadvisor-2026-06-20T195729.png
security:
- kind: authentication
  name: Tripadvisor Authentication
  slug: tripadvisor-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tripadvisor Domain Security
  slug: tripadvisor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tripadvisor
tags:
- Attractions
- Hotels
- Hospitality
- Restaurant
- Reviews
- Travel
use_cases:
- name: Travel Content Integration
- name: Hotel Booking Widget
- name: Restaurant Discovery
- name: Attraction Finder
- name: Hotel Connectivity Partner
- name: Travel App Development
- name: Review Aggregation
website: https://www.tripadvisor.com
---
