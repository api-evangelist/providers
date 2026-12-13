---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Azure Maps Agentic Access
  operation_count: 69
  slug: microsoft-azure-maps-agentic-access
  summary_line: 69 operations · 17 acting
api_count: 9
apis:
- description: Performs spatial computations such as distance, closest point, point in polygon, geofence evaluation, and great circle distance. Enables location analytics and spatial reasoning workloads.
  name: Azure Maps Spatial API
  slug: azure-maps-spatial-api
- description: Returns elevation data in meters above sea level for points, polylines, and bounding boxes. Useful for terrain analysis, topographic visualization, and elevation profile calculations along a route.
  name: Azure Maps Elevation API
  slug: azure-maps-elevation-api
- description: Indoor maps service for creating, managing, and rendering custom indoor maps. Supports drawing package conversion, dataset and tileset management, feature state, and wayfinding for indoor environments
  name: Azure Maps Creator API
  slug: azure-maps-creator-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Search API from Azure Maps — 2 operation(s) for search.
  name: Azure Maps Search API
  slug: microsoft-azure-maps-search-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Geocode API from Azure Maps — 1 operation(s) for geocode.
  name: Azure Maps Geocode API
  slug: microsoft-azure-maps-geocode-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Geocode:autocomplete API from Azure Maps — 1 operation(s) for geocode:autocomplete.
  name: Azure Maps Geocode:autocomplete API
  slug: microsoft-azure-maps-geocode-autocomplete-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Geocode:batch API from Azure Maps — 1 operation(s) for geocode:batch.
  name: Azure Maps Geocode:batch API
  slug: microsoft-azure-maps-geocode-batch-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Geolocation API from Azure Maps — 1 operation(s) for geolocation.
  name: Azure Maps Geolocation API
  slug: microsoft-azure-maps-geolocation-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Map API from Azure Maps — 9 operation(s) for map.
  name: Azure Maps Map API
  slug: microsoft-azure-maps-map-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The ReverseGeocode API from Azure Maps — 1 operation(s) for reversegeocode.
  name: Azure Maps Reverse Geocode API
  slug: microsoft-azure-maps-reversegeocode-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The ReverseGeocode:batch API from Azure Maps — 1 operation(s) for reversegeocode:batch.
  name: Azure Maps Reverse Geocode:batch API
  slug: microsoft-azure-maps-reversegeocode-batch-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Route API from Azure Maps — 10 operation(s) for route.
  name: Azure Maps Route API
  slug: microsoft-azure-maps-route-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Timezone API from Azure Maps — 6 operation(s) for timezone.
  name: Azure Maps Timezone API
  slug: microsoft-azure-maps-timezone-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Traffic API from Azure Maps — 1 operation(s) for traffic.
  name: Azure Maps Traffic API
  slug: microsoft-azure-maps-traffic-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Weather API from Azure Maps — 18 operation(s) for weather.
  name: Azure Maps Weather API
  slug: microsoft-azure-maps-weather-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Accounts API from Azure Maps — 6 operation(s) for accounts.
  name: Azure Maps Accounts API
  slug: microsoft-azure-maps-accounts-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Creators API from Azure Maps — 2 operation(s) for creators.
  name: Azure Maps Creators API
  slug: microsoft-azure-maps-creators-api
- baseURL: https://management.azure.com
  baseurl_source: declared
  description: The Operations API from Azure Maps — 2 operation(s) for operations.
  name: Azure Maps Operations API
  slug: microsoft-azure-maps-operations-api
- baseURL: https://atlas.microsoft.com
  baseurl_source: declared
  description: The Geocoding API from Azure Maps, for geocoding.
  name: Azure Maps Geocoding API
  slug: microsoft-azure-maps-geocoding-api
artifact_total: 73
collections:
- collection_type: open
  name: Azure Maps Search REST Geocoding API
  slug: open-microsoft-azure-maps-geocoding-api
- collection_type: open
  name: Azure Maps REST Geocoding Search API
  slug: open-microsoft-azure-maps-search-api
- collection_type: open
  name: Azure Maps Search REST API
  slug: open-microsoft-azure-maps
common:
- group: other
  href: https://artifacts.apis.io/microsoft-azure-maps/capabilities/microsoft-azure-maps-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/microsoft-azure-maps-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/json-ld/microsoft-azure-maps-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-maps-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/components/microsoft-azure-maps-components.yml
  title: ''
  type: Components
  url: components/microsoft-azure-maps-components.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-maps/changelog/microsoft-azure-maps-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-maps-changelog.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-maps/llms/microsoft-azure-maps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-maps-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-maps/well-known/microsoft-azure-maps-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-maps-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-maps/well-known/microsoft-azure-maps-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-maps-well-known.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/rules/microsoft-azure-maps-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-maps-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/vocabulary/microsoft-azure-maps-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-maps-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-maps/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/data-model/microsoft-azure-maps-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-maps-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/conventions/microsoft-azure-maps-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-maps-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/lifecycle/microsoft-azure-maps-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-maps-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/errors/microsoft-azure-maps-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-maps-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-maps/conformance/microsoft-azure-maps-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-maps-conformance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-maps/hosts/microsoft-azure-maps-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-maps-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-maps/vendors/microsoft-azure-maps-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-maps-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-maps/packages/microsoft-azure-maps-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-maps-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-maps/overview
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-maps/plans/microsoft-azure-maps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-maps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-maps/rate-limits/microsoft-azure-maps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-maps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-maps/finops/microsoft-azure-maps-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-maps-finops.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-maps/agentic-access/microsoft-azure-maps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-maps-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-maps/security/microsoft-azure-maps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-maps-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-maps/authentication/microsoft-azure-maps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-maps-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-maps/scopes/microsoft-azure-maps-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-maps-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/azure-maps/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/azure-maps/quick-demo-map-app
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/azure-maps/azure-maps-authentication
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/azure/azure-maps/about-azure-maps
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/azure-maps/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/options/
- group: company
  title: ''
  type: Blog
  url: https://azure.microsoft.com/en-us/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://learn.microsoft.com/en-us/azure/azure-maps/release-notes-map-control
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/azure-maps
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free
- group: agent
  title: ''
  type: LlmsText
  url: https://portal.azure.com/llms.txt
created: '2026-03-13'
description: Azure Maps provides geospatial APIs for maps, routing, geocoding, traffic, weather, and spatial analysis. The service offers a comprehensive suite of REST APIs to embed location intelligence into applications spanning mobile, web, and IoT scenarios across multiple transport modes.
finops:
- has_sources: true
  method: derived
  name: Azure Maps Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-maps-finops
  template: true
image: https://azure.microsoft.com/svghandler/azure-maps/
json_schemas:
- name: AccountSasParameters
  property_count: 6
  slug: microsoft-azure-maps-account-sas-parameters
- name: AutocompleteResponse
  property_count: 3
  slug: microsoft-azure-maps-autocomplete-response
- name: Boundary
  property_count: 3
  slug: microsoft-azure-maps-boundary
- name: CopyrightCaption
  property_count: 2
  slug: microsoft-azure-maps-copyright-caption
- name: Copyright
  property_count: 3
  slug: microsoft-azure-maps-copyright
- name: CreatorList
  property_count: 2
  slug: microsoft-azure-maps-creator-list
- name: Creator
  property_count: 4
  slug: microsoft-azure-maps-creator
- name: CreatorUpdateParameters
  property_count: 2
  slug: microsoft-azure-maps-creator-update-parameters
- name: DailyAirQualityForecastResult
  property_count: 2
  slug: microsoft-azure-maps-daily-air-quality-forecast-result
- name: DailyHistoricalActualsResult
  property_count: 2
  slug: microsoft-azure-maps-daily-historical-actuals-result
- name: DailyHistoricalRecordsResult
  property_count: 2
  slug: microsoft-azure-maps-daily-historical-records-result
- name: DirectionsRequest
  property_count: 12
  slug: microsoft-azure-maps-directions-request
- name: GeocodingBatchRequestBody
  property_count: 1
  slug: microsoft-azure-maps-geocoding-batch-request-body
- name: GeocodingBatchResponse
  property_count: 3
  slug: microsoft-azure-maps-geocoding-batch-response
- name: GeocodingResponse
  property_count: 3
  slug: microsoft-azure-maps-geocoding-response
- name: IanaId
  property_count: 4
  slug: microsoft-azure-maps-iana-id
- name: IpAddressToLocationResult
  property_count: 2
  slug: microsoft-azure-maps-ip-address-to-location-result
- name: MapAttribution
  property_count: 1
  slug: microsoft-azure-maps-map-attribution
- name: MapTileset
  property_count: 15
  slug: microsoft-azure-maps-map-tileset
- name: MapsAccountKeys
  property_count: 4
  slug: microsoft-azure-maps-maps-account-keys
- name: MapsAccount
  property_count: 7
  slug: microsoft-azure-maps-maps-account
- name: MapsAccountUpdateParameters
  property_count: 5
  slug: microsoft-azure-maps-maps-account-update-parameters
- name: MapsAccounts
  property_count: 2
  slug: microsoft-azure-maps-maps-accounts
- name: MapsKeySpecification
  property_count: 1
  slug: microsoft-azure-maps-maps-key-specification
- name: MapsOperations
  property_count: 2
  slug: microsoft-azure-maps-maps-operations
- name: MinuteForecastResult
  property_count: 3
  slug: microsoft-azure-maps-minute-forecast-result
- name: ReverseGeocodingBatchRequestBody
  property_count: 1
  slug: microsoft-azure-maps-reverse-geocoding-batch-request-body
- name: RouteMatrixAsyncRequest
  property_count: 9
  slug: microsoft-azure-maps-route-matrix-async-request
- name: RouteMatrixRequest
  property_count: 9
  slug: microsoft-azure-maps-route-matrix-request
- name: RouteOperation
  property_count: 7
  slug: microsoft-azure-maps-route-operation
- name: RouteRangeRequest
  property_count: 3
  slug: microsoft-azure-maps-route-range-request
- name: SnapToRoadsRequest
  property_count: 5
  slug: microsoft-azure-maps-snap-to-roads-request
- name: StormForecastResult
  property_count: 2
  slug: microsoft-azure-maps-storm-forecast-result
- name: StormLocationsResult
  property_count: 2
  slug: microsoft-azure-maps-storm-locations-result
- name: TimezoneIanaVersionResult
  property_count: 1
  slug: microsoft-azure-maps-timezone-iana-version-result
- name: TimezoneResult
  property_count: 3
  slug: microsoft-azure-maps-timezone-result
- name: TimezoneWindows
  property_count: 3
  slug: microsoft-azure-maps-timezone-windows
- name: TrafficIncidentResponse
  property_count: 2
  slug: microsoft-azure-maps-traffic-incident-response
jsonld:
- class_count: 120
  name: Microsoft Azure Maps Context
  property_count: 173
  slug: microsoft-azure-maps-context
layout: provider
modified: '2026-05-19'
name: Azure Maps
nav: Providers
network: true
overview: 'Azure Maps publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Search API, Geocode API, Geocode:autocomplete API, and 16 more. Tagged areas include Geocoding, Geospatial, Location, Maps, and Mobility.


  The Azure Maps catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Azure Maps'' developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, pricing, support, and 37 more developer resources.'
plans:
- name: Azure Maps Plans Pricing
  plan_count: 1
  slug: microsoft-azure-maps-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Azure Maps Rate Limits
  slug: microsoft-azure-maps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Azure Maps API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 9
  slug: microsoft-azure-maps-rules
scopes:
- name: Azure Maps Scopes
  scope_count: 2
  slug: microsoft-azure-maps-scopes
  summary_line: 2 scopes · implicit
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.92
  coverage:
    artifact_dirs: 37
    catalog_earned: 76.8
    catalog_earned_first_party: 8.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 65.7
    discoverability: 89.3
    operational_transparency: 50.0
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 29.4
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
    score: 34.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-maps/microsoft-azure-maps-2026-06-20T185424.png
security:
- kind: authentication
  name: Azure Maps Authentication
  slug: microsoft-azure-maps-authentication
  summary_line: apiKey/oauth2 · 4 schemes
- kind: domain-security
  name: Azure Maps Domain Security
  slug: microsoft-azure-maps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: check-weather-at-a-location
  slug: microsoft-azure-maps-check-weather-at-a-location
- name: geocode-an-address
  slug: microsoft-azure-maps-geocode-an-address
- name: plan-a-route
  slug: microsoft-azure-maps-plan-a-route
- name: render-a-static-map
  slug: microsoft-azure-maps-render-a-static-map
slug: microsoft-azure-maps
tags:
- Geocoding
- Geospatial
- Location
- Maps
- Mobility
- Routing
- Traffic
- Weather
website: https://azure.microsoft.com/en-us/products/azure-maps
---
