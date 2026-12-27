---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Google Places Agentic Access
  operation_count: 5
  slug: google-places-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://places.googleapis.com/v1
  baseurl_source: declared
  description: Operations for retrieving place details and media.
  name: Google Places API
  phrasing_intents:
  - id: places.places.searchNearby
    intent: Search places near a location
    question: What places are near a given latitude and longitude?
  - id: places.places.autocomplete
    intent: Autocomplete a place name
    question: How do I suggest places as a user types a search?
  - id: places.places.get
    intent: Get a place's details
    question: What are the details of a specific place?
  - id: places.places.searchText
    intent: Search places by text query
    question: How do I find places by typing a keyword like coffee?
  - id: places.places.photos.getMedia
    intent: Get a place photo
    question: How do I download a photo of a place?
  phrasing_ops: 5
  slug: google-places-places-api
- baseURL: https://places.googleapis.com/v1
  baseurl_source: declared
  description: Operations for searching and autocompleting places.
  name: Google Places Search API
  slug: google-places-search-api
artifact_total: 72
collections:
- collection_type: open
  name: Google API (New) Places API
  slug: open-google-places-places-api
- collection_type: open
  name: Google API (New) Places Search API
  slug: open-google-places-search-api
- collection_type: open
  name: Google Places API (New)
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-places/components/google-places-components.yml
  title: ''
  type: Components
  url: components/google-places-components.yml
- group: design
  href: https://artifacts.apis.io/google-places/errors/google-places-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-places-error-codes.yml
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-transit.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-transit.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-routing_summary.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-routing_summary.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-route_modifiers.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-route_modifiers.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-review.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-review.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-reference.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-reference.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-price_range.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-price_range.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-polyline.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-polyline.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-place.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-place.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-photo.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-photo.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-geometry.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-geometry.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-fuel_options.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-fuel_options.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-ev_charging.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-ev_charging.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-contextual_content.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-contextual_content.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-content_block.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-content_block.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-attribution.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-attribution.proto
- group: other
  href: https://artifacts.apis.io/google-places/grpc/google-places-address_descriptor.proto
  title: ''
  type: Protobuf
  url: grpc/google-places-address_descriptor.proto
- group: other
  href: https://artifacts.apis.io/google-places/overlays/google-places-places-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-places-places-api-overlay.yaml
- group: auth
  title: ''
  type: TrustCenter
  url: https://mapsplatform.google.com/resources/trust-center
- group: auth
  title: ''
  type: Security
  url: https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1225259940:1798118288298509
- group: design
  href: https://artifacts.apis.io/google-places/rules/google-places-rules.yml
  title: ''
  type: Spectral
  url: rules/google-places-rules.yml
- group: design
  href: https://artifacts.apis.io/google-places/rules/google-places-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-places-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-places/json-ld/google-places-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-places-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-places/json-ld/google-places-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-places-api-context.jsonld
- group: agent
  href: https://artifacts.apis.io/google-places/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-places/data-model/google-places-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-places-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-places/changelog/google-places-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-places-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-places/conventions/google-places-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-places-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/maps/deprecations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/maps-platform/
- group: design
  href: https://artifacts.apis.io/google-places/lifecycle/google-places-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-places-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-places/errors/google-places-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-places-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-places/conformance/google-places-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-places-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-places/llms/google-places-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-places-llms.txt
- group: build
  href: https://artifacts.apis.io/google-places/mcp/google-places-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/google-places-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-places/mcp/google-places-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-places-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-places/well-known/google-places-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-places-security.txt
- group: agent
  href: https://artifacts.apis.io/google-places/well-known/google-places-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-places-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-places/hosts/google-places-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/google-places-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-places/packages/google-places-packages.yml
  title: ''
  type: Packages
  url: packages/google-places-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/maps
- group: other
  href: https://artifacts.apis.io/google-places/capabilities/google-places-capability-edges.yml
  title: Google Places Business Capability Map
  type: X-CapabilityMap
  url: capabilities/google-places-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-places/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/maps/documentation/places/web-service
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.google.com/maps/documentation/places/web-service/release-notes
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/maps/support
- group: company
  title: ''
  type: Website
  url: https://mapsplatform.google.com/maps-products/places/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/maps/documentation/places/web-service/reference/rest
- group: company
  title: ''
  type: Blog
  url: https://mapsplatform.google.com/resources/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/maps-platform/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: agent
  href: https://artifacts.apis.io/google-places/agentic-access/google-places-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-places-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-places/security/google-places-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-places-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-places/security/google-places-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-places-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-places/authentication/google-places-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-places-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-places/scopes/google-places-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-places-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googlemaps
- group: build
  title: MCP Server
  type: Tools
  url: https://github.com/googlemaps/platform-ai
- group: build
  title: MCP Server (Grounding)
  type: Tools
  url: https://developers.google.com/maps/ai/maps-experience-agent-tools/reference/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/maps/documentation/places/web-service/overview
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/maps/documentation/places/web-service/get-api-key
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.google.com/maps/billing-and-pricing/pricing
- group: operate
  href: https://artifacts.apis.io/google-places/rate-limits/google-places-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-places-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-places/plans/google-places-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-places-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/google-places/finops/google-places-finops.yml
  title: ''
  type: FinOps
  url: finops/google-places-finops.yml
- group: design
  href: https://artifacts.apis.io/google-places/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: design
  href: https://artifacts.apis.io/google-places/rules/google-places-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-places-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-places/vocabulary/google-places-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-places-vocabulary.yml
- group: operate
  title: ''
  type: SupportTermsOfService
  url: https://cloud.google.com/maps-platform/terms
created: '2026-03-13'
description: Google Places is the Google Maps Platform product, operated by Google LLC, that exposes Google's database of places, establishments, geographic locations and points of interest to developers. The Places API (New) at places.googleapis.com accepts HTTP requests and returns structured place data and imagery, supporting text search, nearby search, place details, place photos and autocomplete, with companion Places SDKs for Android and iOS and a Places library in the Maps JavaScript API. Usage is billed through Google Cloud under Google Maps Platform pricing.
examples:
- key_count: 3
  name: Author Attribution Example
  slug: author-attribution-example
- key_count: 6
  name: Autocomplete Request Example
  slug: autocomplete-request-example
- key_count: 1
  name: Autocomplete Response Example
  slug: autocomplete-response-example
- key_count: 2
  name: Circle Example
  slug: circle-example
- key_count: 2
  name: Lat Lng Example
  slug: lat-lng-example
- key_count: 2
  name: Localized Text Example
  slug: localized-text-example
- key_count: 7
  name: Nearby Search Request Example
  slug: nearby-search-request-example
- key_count: 3
  name: Opening Hours Example
  slug: opening-hours-example
- key_count: 4
  name: Photo Example
  slug: photo-example
- key_count: 2
  name: Photo Media Example
  slug: photo-media-example
- key_count: 19
  name: Place Example
  slug: place-example
- key_count: 7
  name: Review Example
  slug: review-example
- key_count: 1
  name: Search Response Example
  slug: search-response-example
- key_count: 2
  name: Suggestion Example
  slug: suggestion-example
- key_count: 9
  name: Text Search Request Example
  slug: text-search-request-example
- key_count: 3
  name: Time Point Example
  slug: time-point-example
finops:
- has_sources: true
  method: derived
  name: Google Places Finops
  primary_unit: 1000 events
  service_category: ''
  slug: google-places-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-places.png
json_schemas:
- name: Google Place
  property_count: 12
  slug: Place
- name: AuthorAttribution
  property_count: 3
  slug: author-attribution
- name: AutocompleteRequest
  property_count: 6
  slug: autocomplete-request
- name: AutocompleteResponse
  property_count: 1
  slug: autocomplete-response
- name: Circle
  property_count: 2
  slug: circle
- name: LatLng
  property_count: 2
  slug: lat-lng
- name: LocalizedText
  property_count: 2
  slug: localized-text
- name: NearbySearchRequest
  property_count: 7
  slug: nearby-search-request
- name: OpeningHours
  property_count: 3
  slug: opening-hours
- name: PhotoMedia
  property_count: 2
  slug: photo-media
- name: Photo
  property_count: 4
  slug: photo
- name: Place
  property_count: 19
  slug: place
- name: Review
  property_count: 7
  slug: review
- name: SearchResponse
  property_count: 1
  slug: search-response
- name: Suggestion
  property_count: 2
  slug: suggestion
- name: TextSearchRequest
  property_count: 9
  slug: text-search-request
- name: TimePoint
  property_count: 3
  slug: time-point
json_structures:
- name: Author Attribution Structure
  property_count: 3
  slug: author-attribution-structure
- name: Autocomplete Request Structure
  property_count: 6
  slug: autocomplete-request-structure
- name: Autocomplete Response Structure
  property_count: 1
  slug: autocomplete-response-structure
- name: Circle Structure
  property_count: 2
  slug: circle-structure
- name: Lat Lng Structure
  property_count: 2
  slug: lat-lng-structure
- name: Localized Text Structure
  property_count: 2
  slug: localized-text-structure
- name: Nearby Search Request Structure
  property_count: 7
  slug: nearby-search-request-structure
- name: Opening Hours Structure
  property_count: 3
  slug: opening-hours-structure
- name: Photo Media Structure
  property_count: 2
  slug: photo-media-structure
- name: Photo Structure
  property_count: 4
  slug: photo-structure
- name: Place Structure
  property_count: 19
  slug: place-structure
- name: Review Structure
  property_count: 7
  slug: review-structure
- name: Search Response Structure
  property_count: 1
  slug: search-response-structure
- name: Suggestion Structure
  property_count: 2
  slug: suggestion-structure
- name: Text Search Request Structure
  property_count: 9
  slug: text-search-request-structure
- name: Time Point Structure
  property_count: 3
  slug: time-point-structure
jsonld:
- class_count: 16
  name: context Context
  property_count: 0
  slug: context
- class_count: 24
  name: Google Places Api Context
  property_count: 57
  slug: google-places-api-context
- class_count: 80
  name: Google Places Context
  property_count: 272
  slug: google-places-context
layout: provider
mcp_servers:
- description: Remote MCP server at mapstools.googleapis.com; 6 tools listed.
  name: Google Maps Experience agent tools MCP server
  slug: maps-experience-agent-tools
modified: '2026-12-24'
name: Google Places
nav: Providers
network: true
overview: 'Google Places publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Search API, and 1 more. Tagged areas include Restaurant, Geolocation, Google, Location, and Maps.


  The Google Places catalog on APIs.io includes 3 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Places'' developer surface includes sandbox, changelog, documentation, support, API reference, engineering blog, authentication, and 65 more developer resources.'
plans:
- name: Google Places Plans Pricing
  plan_count: 7
  slug: google-places-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Google Places Rate Limits
  slug: google-places-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Places — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-places-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Places API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: google-places-rules
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Google Places API Rules
  rule_count: 44
  severity_counts:
    error: 6
    hint: 0
    info: 14
    warn: 24
  slug: google-places-spectral-rules
scopes:
- name: Google Places Scopes
  scope_count: 2
  slug: google-places-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.95
  coverage:
    artifact_dirs: 45
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.5
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 82.0
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 67.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-places/google-places-2026-06-20T182225.png
security:
- kind: authentication
  name: Google Places Authentication
  slug: google-places-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Google Places Domain Security
  slug: google-places-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Places Vulnerability Disclosure
  slug: google-places-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: google-places-autocomplete-and-photo
  slug: google-places-autocomplete-and-photo
  url: https://artifacts.apis.io/google-places/skills/google-places-autocomplete-and-photo.md
- name: google-places-find-a-place
  slug: google-places-find-a-place
  url: https://artifacts.apis.io/google-places/skills/google-places-find-a-place.md
- name: places-api-web-api
  slug: google-places-places-api-web-api
  url: https://artifacts.apis.io/google-places/skills/google-places-places-api-web-api.md
slug: google-places
tags:
- Restaurant
- Geolocation
- Google
- Location
- Maps
- Places
- Points of Interest
website: https://mapsplatform.google.com/maps-products/places/
---
