---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    pagination_ratio: na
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Valhalla Agentic Access
  operation_count: 12
  slug: valhalla-agentic-access
  summary_line: 12 operations · 9 acting
api_count: 1
apis:
- baseURL: https://valhalla1.openstreetmap.de
  baseurl_source: declared
  description: The Expansion API from Valhalla — 1 operation(s) for expansion.
  name: Valhalla Expansion API
  phrasing_intents:
  - id: expansion
    intent: Expand the routing graph from locations
    question: How do I see which edges a routing expansion visited?
  phrasing_ops: 1
  slug: valhalla-expansion-api
- baseURL: https://valhalla1.openstreetmap.de
  baseurl_source: declared
  description: The Height API from Valhalla — 1 operation(s) for height.
  name: Valhalla Height API
  phrasing_intents:
  - id: height
    intent: Get elevation along a path
    question: How do I get elevation values along a route?
  phrasing_ops: 1
  slug: valhalla-height-api
- baseURL: https://valhalla1.openstreetmap.de
  baseurl_source: declared
  description: The Isochrone API from Valhalla — 1 operation(s) for isochrone.
  name: Valhalla Isochrone API
  phrasing_intents:
  - id: isochrone
    intent: Draw reachability isochrones from locations
    question: How far can I reach from a point in a given time?
  phrasing_ops: 1
  slug: valhalla-isochrone-api
- baseURL: https://valhalla1.openstreetmap.de
  baseurl_source: declared
  description: The Locate API from Valhalla — 1 operation(s) for locate.
  name: Valhalla Locate API
  phrasing_intents:
  - id: locateGet
    intent: Get graph metadata for nearby edges and nodes (GET)
    question: How do I get the graph metadata for edges and nodes near a point with the locate GET endpoint?
  - id: locate
    intent: Locate nearby edges and nodes for routing
    question: How do I find the closest road edges and nodes to a set of coordinates?
  phrasing_ops: 2
  slug: valhalla-locate-api
- baseURL: https://valhalla1.openstreetmap.de
  baseurl_source: declared
  description: The Optimized Route API from Valhalla — 1 operation(s) for optimized route.
  name: Valhalla Optimized Route API
  phrasing_intents:
  - id: optimizedRoute
    intent: Optimize a tour of many stops
    question: How do I get the shortest route that visits a whole list of stops?
  phrasing_ops: 1
  slug: valhalla-optimized-route-api
- baseURL: https://valhalla1.openstreetmap.de
  baseurl_source: declared
  description: The Route API from Valhalla — 1 operation(s) for route.
  name: Valhalla Route API
  phrasing_intents:
  - id: route
    intent: Get turn-by-turn directions between locations
    question: How do I get driving directions between several waypoints?
  phrasing_ops: 1
  slug: valhalla-route-api
- baseURL: https://valhalla1.openstreetmap.de
  baseurl_source: declared
  description: The Sources To Targets API from Valhalla — 1 operation(s) for sources to targets.
  name: Valhalla Sources To Targets API
  phrasing_intents:
  - id: sourcesToTargets
    intent: Get a time-distance matrix between sources and targets
    question: How far and how long does it take to get from many starting points to many destinations?
  phrasing_ops: 1
  slug: valhalla-sources-to-targets-api
- baseURL: https://valhalla1.openstreetmap.de
  baseurl_source: declared
  conformant_ops: 0
  description: The Status API from Valhalla — 1 operation(s) for status.
  name: Valhalla Status API
  phrasing_intents:
  - id: status
    intent: Check Valhalla service health and tileset info
    question: Is the Valhalla routing service up and healthy?
  phrasing_ops: 1
  slug: valhalla-status-api
- baseURL: https://valhalla1.openstreetmap.de
  baseurl_source: declared
  description: The Tile API from Valhalla — 1 operation(s) for tile.
  name: Valhalla Tile API
  phrasing_intents:
  - id: tile
    intent: Get a map tile of the routing graph
    question: Can I get a mapbox vector tile of the routing graph at a zoom and tile coordinate?
  phrasing_ops: 1
  slug: valhalla-tile-api
- baseURL: https://valhalla1.openstreetmap.de
  baseurl_source: declared
  description: The Trace Attributes API from Valhalla — 1 operation(s) for trace attributes.
  name: Valhalla Trace Attributes API
  phrasing_intents:
  - id: traceAttributes
    intent: Get attributes of map-matched edges
    question: Can I get the attributes of the edges a traced route matched to?
  phrasing_ops: 1
  slug: valhalla-trace-attributes-api
- baseURL: https://valhalla1.openstreetmap.de
  baseurl_source: declared
  description: The Trace Route API from Valhalla — 1 operation(s) for trace route.
  name: Valhalla Trace Route API
  phrasing_intents:
  - id: traceRoute
    intent: Map-match a GPS trace to a route
    question: How do I turn a noisy GPS track into a clean turn-by-turn route?
  phrasing_ops: 1
  slug: valhalla-trace-route-api
artifact_total: 37
collections:
- collection_type: open
  name: Valhalla Routing Expansion API
  slug: open-valhalla-expansion-api
- collection_type: open
  name: Valhalla Routing Expansion Height API
  slug: open-valhalla-height-api
- collection_type: open
  name: Valhalla Routing Expansion Isochrone API
  slug: open-valhalla-isochrone-api
- collection_type: open
  name: Valhalla Routing Expansion Locate API
  slug: open-valhalla-locate-api
- collection_type: open
  name: Valhalla Routing Expansion Optimized Route API
  slug: open-valhalla-optimized-route-api
- collection_type: open
  name: Valhalla Routing Expansion Route API
  slug: open-valhalla-route-api
- collection_type: open
  name: Valhalla Routing Expansion Sources To Targets API
  slug: open-valhalla-sources-to-targets-api
- collection_type: open
  name: Valhalla Routing Expansion Status API
  slug: open-valhalla-status-api
- collection_type: open
  name: Valhalla Routing Expansion Tile API
  slug: open-valhalla-tile-api
- collection_type: open
  name: Valhalla Routing Expansion Trace Attributes API
  slug: open-valhalla-trace-attributes-api
- collection_type: open
  name: Valhalla Routing Expansion Trace Route API
  slug: open-valhalla-trace-route-api
common:
- group: other
  href: https://artifacts.apis.io/valhalla/capabilities/valhalla-capability-edges.yml
  title: Valhalla Business Capability Map
  type: CapabilityMap
  url: capabilities/valhalla-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://valhalla.github.io
- group: agent
  href: https://artifacts.apis.io/valhalla/agentic-access/valhalla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/valhalla-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/valhalla/security/valhalla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valhalla-domain-security.yml
- group: build
  title: ''
  type: GitHub
  url: https://github.com/valhalla/valhalla
- group: docs
  title: ''
  type: Documentation
  url: https://valhalla.github.io/valhalla/
- group: docs
  title: ''
  type: OpenAPI
  url: https://valhalla.github.io/valhalla/api/openapi/
- group: start
  title: ''
  type: DemoServer
  url: https://valhalla.openstreetmap.de/
- group: commercial
  title: ''
  type: License
  url: https://github.com/valhalla/valhalla/blob/master/LICENSE.md
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/valhalla/refs/heads/main/rate-limits/openstreetmap-de.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/valhalla/refs/heads/main/plans/open-source.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/valhalla/refs/heads/main/finops/self-hosted.yml
created: '2026-06-13'
description: Valhalla is an open-source routing engine and library suite for OpenStreetMap data. It provides turn-by-turn navigation, isochrone computation, time-distance matrix analysis, map matching, elevation sampling, optimized routing (TSP), and graph expansion via a REST API. Valhalla supports multiple travel modes including auto, bicycle, pedestrian, transit, truck, motorcycle, and motor scooter. It uses a tiled hierarchical data structure for efficient offline routing and regional extracts, with dynamic costing via a plugin architecture.
examples:
- key_count: 3
  name: Height
  slug: height
- key_count: 3
  name: Isochrone
  slug: isochrone
- key_count: 3
  name: Route
  slug: route
- key_count: 3
  name: Sources To Targets
  slug: sources-to-targets
finops:
- has_sources: false
  method: generated
  name: Self Hosted
  primary_unit: ''
  service_category: ''
  slug: self-hosted
  template: true
image: https://valhalla.github.io/valhalla/images/valhalla.png
json_schemas:
- name: IsochroneRequest
  property_count: 11
  slug: isochrone-request
- name: Location
  property_count: 13
  slug: location
- name: MatrixRequest
  property_count: 10
  slug: matrix-request
- name: RouteRequest
  property_count: 15
  slug: route-request
jsonld:
- class_count: 0
  name: Valhalla Context
  property_count: 56
  slug: valhalla-context
layout: provider
modified: '2026-09-16'
name: Valhalla
nav: Providers
network: true
overview: 'Valhalla publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Expansion API, Height API, Isochrone API, and 8 more. Tagged areas include Routing, Navigation, OpenStreetMap, Mapping, and Geospatial.


  The Valhalla catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Valhalla''s developer surface includes GitHub presence, documentation, and 10 more developer resources.'
plans:
- name: Open Source
  plan_count: 2
  slug: open-source
random_paper: 37
rate_limits:
- limit_count: 5
  name: Openstreetmap De
  slug: openstreetmap-de
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Valhalla — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: valhalla-jsonschema-spectral-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 27.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 60.7
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 26.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/valhalla/valhalla-2026-08-17T082706.png
security:
- kind: domain-security
  name: Valhalla Domain Security
  slug: valhalla-domain-security
  summary_line: TLSv1.3
slug: valhalla
tags:
- Routing
- Navigation
- OpenStreetMap
- Mapping
- Geospatial
- Directions
- Isochrones
- Travel
- Transportation
- Open Source
website: https://valhalla.github.io
---
