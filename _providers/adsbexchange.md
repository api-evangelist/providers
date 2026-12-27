---
access_model:
  confidence: high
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
  - rate-limits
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ADS-B Exchange Agentic Access
  operation_count: 30
  slug: adsbexchange-agentic-access
  summary_line: 30 operations · 1 acting
api_count: 3
apis:
- baseURL: https://gateway.adsbexchange.com/api/aircraft/v2
  baseurl_source: declared
  description: Allows filtering live data based on geopolitical boundaries, such as states/provinces, countries, regions, or even continents. All endpoints support ISO 3166-1 alpha-2 country codes and ISO 3166-2 sub
  name: ADS-B Exchange Geopolitical Filtering API
  slug: adsbexchange-geopolitical-filtering-api
- baseURL: https://gateway.adsbexchange.com/api/aircraft/v2
  baseurl_source: declared
  description: 'Endpoints allow filtering live data based on geospatial boundaries, such as latitude, longitude, altitudes, or even custom GeoJSON shapes. Use these endpoints to get information about aircraft within '
  name: ADS-B Exchange Geospatial Filtering API
  slug: adsbexchange-geospatial-filtering-api
- baseURL: https://gateway.adsbexchange.com/api/aircraft/v2
  baseurl_source: declared
  description: Endpoints provide access to airborne or recently landed aircraft, as well as last known positions. Use these endpoints to get information about aircraft, such as location, flight, altitude, speed, and
  name: ADS-B Exchange Live Positional Data API
  slug: adsbexchange-live-positional-data-api
- baseURL: https://gateway.adsbexchange.com/api/aircraft/v2
  baseurl_source: declared
  description: Endpoints provide access to Takeoffs/Landings operational events.
  name: ADS-B Exchange Operations API
  slug: adsbexchange-operations-api
- baseURL: https://gateway.adsbexchange.com/api/aircraft/v2
  baseurl_source: declared
  description: Endpoints provide access to historical trace files for an aircraft.
  name: ADS-B Exchange Traces API
  slug: adsbexchange-traces-api
artifact_total: 89
collections:
- collection_type: open
  name: ADSB Exchange Geopolitical Filtering API
  slug: open-adsbexchange-geopolitical-filtering-api
- collection_type: open
  name: ADSB Exchange Geopolitical Filtering Geospatial Filtering API
  slug: open-adsbexchange-geospatial-filtering-api
- collection_type: open
  name: ADSB Exchange Geopolitical Filtering Live Positional Data API
  slug: open-adsbexchange-live-positional-data-api
- collection_type: open
  name: ADSB Exchange Geopolitical Filtering Operations API
  slug: open-adsbexchange-operations-api
- collection_type: open
  name: ADSB Exchange Geopolitical Filtering Traces API
  slug: open-adsbexchange-traces-api
common:
- group: operate
  href: https://artifacts.apis.io/adsbexchange/rate-limits/adsbexchange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adsbexchange-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/adsbexchange/rules/adsbexchange-rules.yml
  title: ''
  type: Spectral
  url: rules/adsbexchange-rules.yml
- group: design
  href: https://artifacts.apis.io/adsbexchange/rules/adsbexchange-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/adsbexchange-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/adsbexchange/json-ld/adsbexchange-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adsbexchange-context.jsonld
- group: design
  href: https://artifacts.apis.io/adsbexchange/vocabulary/adsbexchange-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adsbexchange-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/adsbexchange/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adsbexchange/data-model/adsbexchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adsbexchange-data-model.yml
- group: design
  href: https://artifacts.apis.io/adsbexchange/errors/adsbexchange-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adsbexchange-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adsbexchange/conformance/adsbexchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adsbexchange-conformance.yml
- group: other
  href: https://artifacts.apis.io/adsbexchange/hosts/adsbexchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adsbexchange-hosts.yml
- group: other
  href: https://artifacts.apis.io/adsbexchange/vendors/adsbexchange-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adsbexchange-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://streaming-docs.adsbexchange.com/quickstart/docker
- group: docs
  title: ''
  type: APIReference
  url: https://gateway.adsbexchange.com/api/aircraft/v2/docs/index.html?url=/api/aircraft/v2/docs/openapi.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ADSBexchange
- group: commercial
  href: https://artifacts.apis.io/adsbexchange/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/adsbexchange/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adsbexchange/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.adsbexchange.com/news/
- group: other
  href: https://artifacts.apis.io/adsbexchange/capabilities/adsbexchange-capability-edges.yml
  title: ADS-B Exchange Business Capability Map
  type: CapabilityMap
  url: capabilities/adsbexchange-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adsbexchange/agentic-access/adsbexchange-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adsbexchange-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/adsbexchange/security/adsbexchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adsbexchange-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adsbexchange/authentication/adsbexchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adsbexchange-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.adsbexchange.com
- group: other
  title: ''
  type: Developer
  url: https://www.adsbexchange.com/community/developer-hub/
- group: docs
  title: ''
  type: Documentation
  url: https://www.adsbexchange.com/version-2-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adsbexchange.com/data-products/
- group: other
  title: ''
  type: DataProducts
  url: https://www.adsbexchange.com/data-products/
- group: operate
  title: ''
  type: Contact
  url: https://www.adsbexchange.com/contact/
- group: other
  title: ''
  type: RapidAPI
  url: https://rapidapi.com/adsbx/api/adsbexchange-com1
created: '2026-06-13'
description: ADS-B Exchange provides an unfiltered, real‑time flight tracking network accessible via REST APIs. It aggregates data from a worldwide community of ADS‑B and MLAT receivers, delivering ultra‑low‑latency aircraft positions, including civilian, military, and private flights. The service offers comprehensive filtering, geospatial queries, and historical trace data, supporting developers, researchers, and aviation enthusiasts in building applications, analytics, and visualizations without data throttling or selective omission.
examples:
- key_count: 7
  name: Getapiaircraftv2Airport
  slug: getapiaircraftv2airport
- key_count: 7
  name: Getapiaircraftv2All
  slug: getapiaircraftv2all
- key_count: 7
  name: Getapiaircraftv2Callsign
  slug: getapiaircraftv2callsign
- key_count: 7
  name: Getapiaircraftv2Geospatialcontinent
  slug: getapiaircraftv2geospatialcontinent
- key_count: 7
  name: Getapiaircraftv2Geospatialcountry
  slug: getapiaircraftv2geospatialcountry
- key_count: 7
  name: Getapiaircraftv2Geospatialcountrysubdivision
  slug: getapiaircraftv2geospatialcountrysubdivision
- key_count: 7
  name: Getapiaircraftv2Geospatialcountrysubdivisions
  slug: getapiaircraftv2geospatialcountrysubdivisions
- key_count: 7
  name: Getapiaircraftv2Geospatialregion
  slug: getapiaircraftv2geospatialregion
- key_count: 7
  name: Getapiaircraftv2Hex
  slug: getapiaircraftv2hex
- key_count: 7
  name: Getapiaircraftv2Icao
  slug: getapiaircraftv2icao
- key_count: 7
  name: Getapiaircraftv2Latlondist
  slug: getapiaircraftv2latlondist
- key_count: 7
  name: Getapiaircraftv2Mil
  slug: getapiaircraftv2mil
- key_count: 7
  name: Getapiaircraftv2Minimallatlondist
  slug: getapiaircraftv2minimallatlondist
- key_count: 7
  name: Getapiaircraftv2Nohexdistabovelatlon
  slug: getapiaircraftv2nohexdistabovelatlon
- key_count: 7
  name: Getapiaircraftv2Operationsairport
  slug: getapiaircraftv2operationsairport
- key_count: 7
  name: Getapiaircraftv2Operationsicao
  slug: getapiaircraftv2operationsicao
- key_count: 7
  name: Getapiaircraftv2Registration
  slug: getapiaircraftv2registration
- key_count: 7
  name: Getapiaircraftv2Sqk
  slug: getapiaircraftv2sqk
- key_count: 7
  name: Getapiaircraftv2Totalaircraft
  slug: getapiaircraftv2totalaircraft
- key_count: 7
  name: Getapiaircraftv2Traces
  slug: getapiaircraftv2traces
- key_count: 7
  name: Getapiaircraftv2Traceshisttraces
  slug: getapiaircraftv2traceshisttraces
- key_count: 8
  name: Postapiaircraftv2Airport
  slug: postapiaircraftv2airport
- key_count: 8
  name: Postapiaircraftv2Filter
  slug: postapiaircraftv2filter
- key_count: 8
  name: Postapiaircraftv2Geospatialboundary
  slug: postapiaircraftv2geospatialboundary
- key_count: 8
  name: Postapiaircraftv2Hex
  slug: postapiaircraftv2hex
- key_count: 8
  name: Postapiaircraftv2Icao
  slug: postapiaircraftv2icao
- key_count: 8
  name: Postapiaircraftv2Operationsairports
  slug: postapiaircraftv2operationsairports
- key_count: 8
  name: Postapiaircraftv2Operationsicaos
  slug: postapiaircraftv2operationsicaos
- key_count: 8
  name: Postapiaircraftv2Proximityradius
  slug: postapiaircraftv2proximityradius
- key_count: 8
  name: Postapiaircraftv2Registration
  slug: postapiaircraftv2registration
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adsbexchange.png
json_schemas:
- name: AcasResolutionAdvisoryResponse
  property_count: 11
  slug: acasresolutionadvisoryresponse
- name: AircraftCollectionMinimalResponse
  property_count: 6
  slug: adsbexchange-aircraft-collection-minimal-response
- name: AircraftCollectionResponse
  property_count: 6
  slug: adsbexchange-aircraft-collection-response
- name: FeatureCollectionRequest
  property_count: 2
  slug: adsbexchange-feature-collection-request
- name: FilterRequest
  property_count: 2
  slug: adsbexchange-filter-request
- name: GeoboundaryCountrySubdivisionsResponse
  property_count: 2
  slug: adsbexchange-geoboundary-country-subdivisions-response
- name: OperationsResponse
  property_count: 8
  slug: adsbexchange-operations-response
- name: AircraftCollectionMinimalResponse
  property_count: 6
  slug: aircraftcollectionminimalresponse
- name: AircraftCollectionResponse
  property_count: 6
  slug: aircraftcollectionresponse
- name: AircraftRequest
  property_count: 1
  slug: aircraftrequest
- name: AircraftSingleMinimalResponse
  property_count: 33
  slug: aircraftsingleminimalresponse
- name: AircraftSingleResponse
  property_count: 60
  slug: aircraftsingleresponse
- name: AirportRequest
  property_count: 1
  slug: airportrequest
- name: ApiForbiddenResponse
  property_count: 2
  slug: apiforbiddenresponse
- name: ApiTooManyRequestsResponse
  property_count: 1
  slug: apitoomanyrequestsresponse
- name: ApiUnauthorizedResponse
  property_count: 2
  slug: apiunauthorizedresponse
- name: BadRequest
  property_count: 1
  slug: badrequest
- name: FeatureCollectionRequest
  property_count: 2
  slug: featurecollectionrequest
- name: FeatureGeometryRequest
  property_count: 2
  slug: featuregeometryrequest
- name: FeatureRequest
  property_count: 3
  slug: featurerequest
- name: FilterDefinition
  property_count: 3
  slug: filterdefinition
- name: FilterRequest
  property_count: 2
  slug: filterrequest
- name: GeoboundaryCountrySubdivision
  property_count: 6
  slug: geoboundarycountrysubdivision
- name: GeoboundaryCountrySubdivisionsResponse
  property_count: 2
  slug: geoboundarycountrysubdivisionsresponse
- name: LastPositionDataResponse
  property_count: 5
  slug: lastpositiondataresponse
- name: OperationsAirportRequest
  property_count: 1
  slug: operationsairportrequest
- name: OperationsIcaosRequest
  property_count: 1
  slug: operationsicaosrequest
- name: OperationsResponse
  property_count: 8
  slug: operationsresponse
- name: OperationsResponseItem
  property_count: 39
  slug: operationsresponseitem
- name: ProblemDetails
  property_count: 5
  slug: problemdetails
- name: ProximityPointFilter
  property_count: 5
  slug: proximitypointfilter
- name: ProximityRequest
  property_count: 1
  slug: proximityrequest
- name: RegistrationRequest
  property_count: 1
  slug: registrationrequest
- name: RequestedUrlTooLongResponse
  property_count: 1
  slug: requestedurltoolongresponse
- name: TraceNotFoundResponse
  property_count: 6
  slug: tracenotfoundresponse
- name: TraceResponse
  property_count: 3
  slug: traceresponse
jsonld:
- class_count: 30
  name: Adsbexchange Context
  property_count: 145
  slug: adsbexchange-context
- class_count: 8
  name: context Context
  property_count: 25
  slug: context
layout: provider
modified: '2026-10-06'
name: ADS-B Exchange
nav: Providers
network: true
overview: 'ADS-B Exchange publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Geopolitical Filtering API, Geospatial Filtering API, Live Positional Data API, and 2 more. Tagged areas include Aviation, Flight Tracking, ADS-B, Aircraft, and Real-Time.


  The ADS-B Exchange catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  ADS-B Exchange''s developer surface includes getting-started guide, API reference, engineering blog, authentication, documentation, pricing, and 23 more developer resources.'
plans:
- name: Plans
  plan_count: 5
  slug: plans
random_paper: 5
rate_limits:
- limit_count: 2
  name: ADS-B Exchange Rate Limits
  slug: adsbexchange-rate-limits
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ADS-B Exchange — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: adsbexchange-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: ADS-B Exchange API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: adsbexchange-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.82
  coverage:
    artifact_dirs: 31
    catalog_earned: 76.8
    catalog_earned_first_party: 8.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 43.6
    discoverability: 71.4
    operational_transparency: 23.8
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adsbexchange/adsbexchange-2026-06-20T165151.png
security:
- kind: authentication
  name: ADS-B Exchange Authentication
  slug: adsbexchange-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ADS-B Exchange Domain Security
  slug: adsbexchange-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: adsbexchange-get-live-positional-data
  slug: adsbexchange-get-live-positional-data
  url: https://artifacts.apis.io/adsbexchange/skills/adsbexchange-get-live-positional-data.md
- name: adsbexchange-get-multiple-icao-operations
  slug: adsbexchange-get-multiple-icao-operations
  url: https://artifacts.apis.io/adsbexchange/skills/adsbexchange-get-multiple-icao-operations.md
slug: adsbexchange
tags:
- Aviation
- Flight Tracking
- ADS-B
- Aircraft
- Real-Time
- Military
- MLAT
website: https://www.adsbexchange.com
---
