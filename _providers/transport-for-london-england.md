---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TfL API
  name: Transport for London, England
  slug: transport-for-london-england
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The AccidentStats API from Transport for London, England — 1 operation(s) for accidentstats.
  name: Transport for London, England Accident Stats API
  phrasing_intents:
  - id: AccidentStats_Get
    intent: Get road accident details for a year
    question: How many road accidents happened in London each year?
  phrasing_ops: 1
  slug: transport-for-london-england-accidentstats-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The AirQuality API from Transport for London, England — 1 operation(s) for airquality.
  name: Transport for London, England Air Quality API
  phrasing_intents:
  - id: AirQuality_Get
    intent: Get London's air quality data feed
    question: Is there a live air quality feed for London?
  phrasing_ops: 1
  slug: transport-for-london-england-airquality-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The BikePoint API from Transport for London, England — 3 operation(s) for bikepoint.
  name: Transport for London, England Bike Point API
  phrasing_intents:
  - id: BikePoint_GetAll
    intent: List all bike point locations
    question: Where are all the Santander Cycles bike points in London?
  - id: BikePoint_Get
    intent: Get one bike point's status
    question: How many bikes and spaces are left at a specific bike point?
  - id: BikePoint_Search
    intent: Search bike stations by name
    question: Which bike stations are near St. James's Park?
  phrasing_ops: 3
  slug: transport-for-london-england-bikepoint-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The Cabwise API from Transport for London, England — 1 operation(s) for cabwise.
  name: Transport for London, England Cabwise API
  phrasing_intents:
  - id: Cabwise_Get
    intent: Find nearby taxis and minicabs
    question: Which licensed taxis or minicabs are near me?
  phrasing_ops: 1
  slug: transport-for-london-england-cabwise-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The Journey API from Transport for London, England — 2 operation(s) for journey.
  name: Transport for London, England Journey API
  phrasing_intents:
  - id: Journey_Meta
    intent: List journey planner modes
    question: Which journey modes does the journey planner support?
  - id: Journey_JourneyResults
    intent: Plan a journey between two places
    question: How do I plan a journey from one stop to another?
  phrasing_ops: 2
  slug: transport-for-london-england-journey-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The Line API from Transport for London, England — 21 operation(s) for line.
  name: Transport for London, England Line API
  phrasing_intents:
  - id: Line_MetaModes
    intent: List valid line modes
    question: Which transport modes like tube or dlr can I filter lines by?
  - id: Line_MetaSeverity
    intent: List valid disruption severity codes
    question: What severity levels are used for line disruptions?
  - id: Line_MetaDisruptionCategories
    intent: List valid disruption categories
    question: Which disruption categories can I filter line disruptions by?
  - id: Line_MetaServiceTypes
    intent: List valid service types for lines
    question: What service types like Regular or Night can I filter lines by?
  - id: Line_Get
    intent: Get lines by line id
    question: How do I look up the status of specific lines by their id?
  - id: Line_GetByMode
    intent: Get lines serving a transport mode
    question: Which lines serve a particular mode like the tube or DLR?
  - id: Line_Route
    intent: List all line routes and termini
    question: What are the full routes and terminating stops for every line?
  - id: Line_LineRoutesByIds
    intent: List routes for specific lines
    question: What routes exist for a few specific lines?
  phrasing_ops: 21
  slug: transport-for-london-england-line-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The Mode API from Transport for London, England — 2 operation(s) for mode.
  name: Transport for London, England Mode API
  phrasing_intents:
  - id: Mode_GetActiveServiceTypes
    intent: Get the active service type for a mode
    question: Which service type is currently active for a given mode?
  - id: Mode_Arrivals
    intent: Get next arrival predictions for a mode
    question: When are the next trains arriving at stops for a mode?
  phrasing_ops: 2
  slug: transport-for-london-england-mode-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The Occupancy API from Transport for London, England — 5 operation(s) for occupancy.
  name: Transport for London, England Occupancy API
  phrasing_intents:
  - id: Occupancy_Get
    intent: Get occupancy for one car park
    question: How full is a specific car park right now?
  - id: Occupancy_Get
    intent: List occupancy for all car parks
    question: What is the occupancy of every car park that has data?
  - id: Occupancy_GetChargeConnectorStatus
    intent: Get occupancy for charge connectors
    question: How many EV charge connectors are currently in use?
  - id: Occupancy_GetAllChargeConnectorStatus
    intent: List occupancy for all charge connectors
    question: What is the occupancy of every EV charge connector?
  - id: Occupancy_GetBikePointsOccupancies
    intent: Get occupancy for bike points
    question: How many bikes are currently available at a bike point?
  phrasing_ops: 5
  slug: transport-for-london-england-occupancy-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The Place API from Transport for London, England — 9 operation(s) for place.
  name: Transport for London, England Place API
  phrasing_intents:
  - id: Place_MetaCategories
    intent: List place property categories
    question: What property categories can place records have?
  - id: Place_MetaPlaceTypes
    intent: List place types
    question: What place types exist in the data?
  - id: Place_GetStreetsByPostCode
    intent: List streets in a postcode area
    question: Which streets are in a given postcode area?
  - id: Place_GetByType
    intent: List places of a given type
    question: Where are all the bus stops in London?
  - id: Place_Get
    intent: Get a place by id
    question: What are the details of a place with a given id?
  - id: Place_GetByGeo
    intent: Find places within a geographic region
    question: What bus stops and bus stops lie within a radius of a point in London?
  - id: Place_GetAt
    intent: Find places of a type at a point
    question: Which borough boundaries contain a given latitude and longitude?
  - id: Place_GetOverlay
    intent: Get a place overlay for a zoomed region
    question: What place overlay does a tile at a latitude and longitude cover at a given zoom level?
  phrasing_ops: 9
  slug: transport-for-london-england-place-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The Road API from Transport for London, England — 8 operation(s) for road.
  name: Transport for London, England Road API
  phrasing_intents:
  - id: Road_Get
    intent: List roads managed by TfL
    question: Which roads does Transport for London manage?
  - id: Road_Get
    intent: Get a road by identifier
    question: What is the identifier for a given road, like the A1?
  - id: Road_Status
    intent: Get road status over a date range
    question: What is the status of a road over a date range?
  - id: Road_Disruption
    intent: List active road disruptions
    question: Are there any active road disruptions on a given road?
  - id: Road_DisruptedStreets
    intent: List streets disrupted over a date range
    question: Which streets are disrupted between two dates?
  - id: Road_DisruptionById
    intent: Get road disruptions by disruption ID
    question: Can I look up a road disruption by its disruption ID?
  - id: Road_MetaCategories
    intent: List valid road disruption categories
    question: What categories can road disruptions be filtered by?
  - id: Road_MetaSeverities
    intent: List valid road disruption severities
    question: What severity levels can road disruptions be assigned?
  phrasing_ops: 8
  slug: transport-for-london-england-road-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The Search API from Transport for London, England — 5 operation(s) for search.
  name: Transport for London, England Search API
  phrasing_intents:
  - id: Search_Get
    intent: Search the site for text
    question: How do I search the site for a word or phrase?
  - id: Search_BusSchedules
    intent: Search bus schedules for a bus number
    question: How do I find the schedule for a specific bus number?
  - id: Search_MetaSearchProviders
    intent: List search provider names
    question: Which search providers are available?
  - id: Search_MetaCategories
    intent: List search categories
    question: What categories can I search in?
  - id: Search_MetaSorts
    intent: List sorting options for search
    question: How can I sort search results?
  phrasing_ops: 5
  slug: transport-for-london-england-search-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The StopPoint API from Transport for London, England — 23 operation(s) for stoppoint.
  name: Transport for London, England Stop Point API
  phrasing_intents:
  - id: StopPoint_MetaCategories
    intent: List stop point additional information categories
    question: What categories of extra information can I get about a stop point?
  - id: StopPoint_MetaStopTypes
    intent: List stop point types
    question: What stop point types exist, like tube station or bus stop?
  - id: StopPoint_MetaModes
    intent: List stop point transport modes
    question: Which transport modes like tube, bus or DLR can stop points belong to?
  - id: StopPoint_Get
    intent: Get stop points by stop ids
    question: How do I look up several stop points by their stop ids at once?
  - id: StopPoint_Get
    intent: Get place types for a stop point
    question: What place types like station or stop are attached to a stop point?
  - id: StopPoint_Crowding
    intent: Get crowding data for a stop on a line
    question: How crowded is a stop on a given line in a particular direction?
  - id: StopPoint_GetByType
    intent: List stop points of a stop type
    question: Which stops are of a particular stop type, like a tube station?
  - id: StopPoint_GetByTypeWithPagination
    intent: List stop points of a stop type, page by page
    question: Can I page through stop points of a stop type?
  phrasing_ops: 23
  slug: transport-for-london-england-stoppoint-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The TravelTime API from Transport for London, England — 2 operation(s) for traveltime.
  name: Transport for London, England Travel Time API
  phrasing_intents:
  - id: TravelTime_GetOverlay
    intent: Get a travel time overlay map
    question: Can I get a travel time overlay centered on a location for a mode and time of day?
  - id: TravelTime_GetCompareOverlay
    intent: Get a travel time compare overlay map
    question: Can I get a map overlay that compares travel times against a baseline scenario?
  phrasing_ops: 2
  slug: transport-for-london-england-traveltime-api
- baseURL: https://api.tfl.gov.uk
  baseurl_source: declared
  description: The Vehicle API from Transport for London, England — 1 operation(s) for vehicle.
  name: Transport for London, England Vehicle API
  phrasing_intents:
  - id: Vehicle_Get
    intent: Get bus arrival predictions for vehicles
    question: When will the buses I'm tracking arrive at stops?
  phrasing_ops: 1
  slug: transport-for-london-england-vehicle-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/transport-for-london-england/capabilities/transport-for-london-england-capability-edges.yml
  title: Transport for London, England Business Capability Map
  type: CapabilityMap
  url: capabilities/transport-for-london-england-capability-edges.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tfl.gov.uk/corporate/privacy-and-cookies/
- group: start
  title: ''
  type: Login
  url: https://api-portal.tfl.gov.uk/signin
- group: docs
  title: ''
  type: APIReference
  url: https://api.tfl.gov.uk/swagger/docs/v1
- group: auth
  href: https://artifacts.apis.io/transport-for-london-england/security/transport-for-london-england-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transport-for-london-england-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.tfl.gov.uk
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: TfL API
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transport-for-london-england.png
layout: provider
modified: '2026-05-28'
name: Transport for London, England
nav: Providers
network: true
overview: 'Transport for London, England publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accident Stats API, Air Quality API, Bike Point API, and 12 more. Tagged areas include Transportation and Public APIs.


  Transport for London, England''s developer surface includes API reference and 6 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 21.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 43.9
    developer_ergonomics: 16.3
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/transport-for-london-england/transport-for-london-england-2026-06-20T195609.png
security:
- kind: domain-security
  name: Transport for London, England Domain Security
  slug: transport-for-london-england-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transport-for-london-england
tags:
- Transportation
- Public APIs
website: https://api.tfl.gov.uk
---
