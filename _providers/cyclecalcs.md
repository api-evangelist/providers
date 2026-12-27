---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CycleCalcs Agentic Access
  operation_count: 29
  slug: cyclecalcs-agentic-access
  summary_line: 29 operations
api_count: 1
apis:
- description: Hosted stateless Streamable HTTP MCP server exposing 11 astronomy tools backed by the v2 REST endpoints. Tool calls work without a key up to 50 a day per network address; a RapidAPI key (Basic plan fr
  name: CycleCalcs MCP Server
  slug: cyclecalcs-mcp-server
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Apsides API from CycleCalcs — 1 operation(s) for apsides.
  name: CycleCalcs Apsides API
  phrasing_intents:
  - id: getApsides
    intent: List perigee, apogee, perihelion and aphelion events
    question: When is the next perigee of the Moon?
  phrasing_ops: 1
  slug: cyclecalcs-apsides-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Attribution API from CycleCalcs — 1 operation(s) for attribution.
  name: CycleCalcs Attribution API
  phrasing_intents:
  - id: getAttribution
    intent: List the data sources behind every endpoint
    question: Which licence does each endpoint's data carry?
  phrasing_ops: 1
  slug: cyclecalcs-attribution-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Conjunctions API from CycleCalcs — 1 operation(s) for conjunctions.
  name: CycleCalcs Conjunctions API
  phrasing_intents:
  - id: getConjunctions
    intent: Find close approaches between planets
    question: Which planets will appear close together in the sky this year?
  phrasing_ops: 1
  slug: cyclecalcs-conjunctions-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Conventions API from CycleCalcs — 1 operation(s) for conventions.
  name: CycleCalcs Conventions API
  phrasing_intents:
  - id: getConventions
    intent: List every convention and threshold the API uses
    question: What epoch, frame and time scale does the API use for its calculations?
  phrasing_ops: 1
  slug: cyclecalcs-conventions-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The CycleCalcs Astronomy API API from CycleCalcs — 1 operation(s) for cyclecalcs astronomy api.
  name: CycleCalcs Astronomy API
  phrasing_intents:
  - id: getDiscovery
    intent: Read the API discovery document
    question: What endpoints, parameters and limits does the astronomy API expose?
  phrasing_ops: 1
  slug: cyclecalcs-cyclecalcs-astronomy-api-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Cycles API from CycleCalcs — 1 operation(s) for cycles.
  name: CycleCalcs Cycles API
  phrasing_intents:
  - id: getCycles
    intent: Where we are in every astronomical cycle
    question: Where are we in every astronomical cycle the site tracks right now?
  phrasing_ops: 1
  slug: cyclecalcs-cycles-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  description: The Dark Window API from CycleCalcs — 1 operation(s) for dark window.
  name: CycleCalcs Dark Window API
  phrasing_intents:
  - id: getDarkWindow
    intent: Find the moonless observing window of a night
    question: When is the next moonless night good for deep-sky observing?
  phrasing_ops: 1
  slug: cyclecalcs-dark-window-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Eclipses API from CycleCalcs — 1 operation(s) for eclipses.
  name: CycleCalcs Eclipses API
  phrasing_intents:
  - id: getEclipses
    intent: Find solar and lunar eclipses
    question: Will there be a solar eclipse visible from London next year?
  phrasing_ops: 1
  slug: cyclecalcs-eclipses-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Enums API from CycleCalcs — 1 operation(s) for enums.
  name: CycleCalcs Enums API
  phrasing_intents:
  - id: getEnums
    intent: List every enumerated value the API can emit or accept
    question: What values can I pass to a moon phase name field?
  phrasing_ops: 1
  slug: cyclecalcs-enums-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Equation Of Time API from CycleCalcs — 1 operation(s) for equation of time.
  name: CycleCalcs Equation Of Time API
  phrasing_intents:
  - id: getEquationOfTime
    intent: Get the equation of time
    question: How far ahead or behind the clock a sundial runs?
  phrasing_ops: 1
  slug: cyclecalcs-equation-of-time-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Jupiter Moons API from CycleCalcs — 1 operation(s) for jupiter moons.
  name: CycleCalcs Jupiter Moons API
  phrasing_intents:
  - id: getJupiterMoons
    intent: Get Galilean moon events for a time
    question: Where are Io, Europa, Ganymede and Callisto right now?
  phrasing_ops: 1
  slug: cyclecalcs-jupiter-moons-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Libration API from CycleCalcs — 1 operation(s) for libration.
  name: CycleCalcs Libration API
  phrasing_intents:
  - id: getLibration
    intent: Get lunar libration and terminator angles
    question: What libration angles does the Moon show at a given time?
  phrasing_ops: 1
  slug: cyclecalcs-libration-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Moon API from CycleCalcs — 1 operation(s) for moon.
  name: CycleCalcs Moon API
  phrasing_intents:
  - id: getMoon
    intent: Get the Moon's phase and libration
    question: What phase is the Moon at a given time and location?
  phrasing_ops: 1
  slug: cyclecalcs-moon-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Moon Nodes API from CycleCalcs — 1 operation(s) for moon nodes.
  name: CycleCalcs Moon Nodes API
  phrasing_intents:
  - id: getMoonNodes
    intent: List lunar node crossings and eclipse seasons
    question: When does the Moon cross the ecliptic each year, and when are the eclipse seasons?
  phrasing_ops: 1
  slug: cyclecalcs-moon-nodes-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Phases API from CycleCalcs — 1 operation(s) for phases.
  name: CycleCalcs Phases API
  phrasing_intents:
  - id: getPhases
    intent: Get the lunar phase calendar
    question: When is the next full moon and what is its apparent size?
  phrasing_ops: 1
  slug: cyclecalcs-phases-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  description: The Places API from CycleCalcs — 1 operation(s) for places.
  name: CycleCalcs Places API
  phrasing_intents:
  - id: getPlaces
    intent: Search or reverse-lookup a place
    question: How do I find the coordinates and timezone of a city by name?
  phrasing_ops: 1
  slug: cyclecalcs-places-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Planet Board API from CycleCalcs — 1 operation(s) for planet board.
  name: CycleCalcs Planet Board API
  phrasing_intents:
  - id: getPlanetBoard
    intent: Get positions and brightness of all planets
    question: Where are all the planets tonight and which are visible?
  phrasing_ops: 1
  slug: cyclecalcs-planet-board-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Planet Events API from CycleCalcs — 1 operation(s) for planet events.
  name: CycleCalcs Planet Events API
  phrasing_intents:
  - id: getPlanetEvents
    intent: Get Mercury and Venus apparition events
    question: When does Venus reach its greatest eastern elongation this year?
  phrasing_ops: 1
  slug: cyclecalcs-planet-events-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Positions API from CycleCalcs — 1 operation(s) for positions.
  name: CycleCalcs Positions API
  phrasing_intents:
  - id: getPositions
    intent: Get positions of celestial bodies
    question: Where is the sun and moon right now?
  phrasing_ops: 1
  slug: cyclecalcs-positions-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Retrogrades API from CycleCalcs — 1 operation(s) for retrogrades.
  name: CycleCalcs Retrogrades API
  phrasing_intents:
  - id: getRetrogrades
    intent: List retrograde and direct stations of planets
    question: When is Mercury going retrograde this year?
  phrasing_ops: 1
  slug: cyclecalcs-retrogrades-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  description: The Rise Set API from CycleCalcs — 1 operation(s) for rise set.
  name: CycleCalcs Rise Set API
  phrasing_intents:
  - id: getRiseSet
    intent: Get rise, set and transit times for a celestial object
    question: When does the moon rise and set over Oslo tonight?
  phrasing_ops: 1
  slug: cyclecalcs-rise-set-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Seasons API from CycleCalcs — 1 operation(s) for seasons.
  name: CycleCalcs Seasons API
  phrasing_intents:
  - id: getSeasons
    intent: List equinoxes and solstices over a range
    question: When do the equinoxes and solstices fall in a given year?
  phrasing_ops: 1
  slug: cyclecalcs-seasons-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Separation API from CycleCalcs — 1 operation(s) for separation.
  name: CycleCalcs Separation API
  phrasing_intents:
  - id: getSeparation
    intent: Get angular separation between two targets
    question: How close do Jupiter and Saturn get to each other in the sky?
  phrasing_ops: 1
  slug: cyclecalcs-separation-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Sidereal Time API from CycleCalcs — 1 operation(s) for sidereal time.
  name: CycleCalcs Sidereal Time API
  phrasing_intents:
  - id: getSiderealTime
    intent: Get Greenwich and local sidereal time
    question: What is the Greenwich sidereal time right now?
  phrasing_ops: 1
  slug: cyclecalcs-sidereal-time-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  description: The Sky Quality API from CycleCalcs — 1 operation(s) for sky quality.
  name: CycleCalcs Sky Quality API
  phrasing_intents:
  - id: getSkyQuality
    intent: Estimate naked-eye limiting magnitude for a sky class
    question: What is the naked-eye limiting magnitude for a Bortle class 3 sky?
  phrasing_ops: 1
  slug: cyclecalcs-sky-quality-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  description: The Sun API from CycleCalcs — 1 operation(s) for sun.
  name: CycleCalcs Sun API
  phrasing_intents:
  - id: getSun
    intent: Get the full solar day for a location
    question: When does the sun rise and set at a given latitude and longitude?
  phrasing_ops: 1
  slug: cyclecalcs-sun-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Time API from CycleCalcs — 1 operation(s) for time.
  name: CycleCalcs Time API
  phrasing_intents:
  - id: getTime
    intent: Get sidereal, solar and Julian time for a location
    question: What is the sidereal time and equation of time at a given location?
  phrasing_ops: 1
  slug: cyclecalcs-time-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Today API from CycleCalcs — 1 operation(s) for today.
  name: CycleCalcs Today API
  phrasing_intents:
  - id: getToday
    intent: Get the whole sky for a place right now
    question: What is happening in the sky right now for a given location?
  phrasing_ops: 1
  slug: cyclecalcs-today-api
- baseURL: https://www.cyclecalcs.com/v2
  baseurl_source: declared
  description: The Twilight API from CycleCalcs — 1 operation(s) for twilight.
  name: CycleCalcs Twilight API
  phrasing_intents:
  - id: getTwilight
    intent: Get civil, nautical and astronomical twilight intervals
    question: When does civil twilight begin and end in London today?
  phrasing_ops: 1
  slug: cyclecalcs-twilight-api
arazzos:
- description: Resolve an observer, then ask the eclipse endpoint for an explicit visible-from-here answer with local contact times.
  name: Is the next eclipse visible from here
  slug: cyclecalcs-eclipse-visibility
- description: One ranged request for the solar day, one for daily moon state, one for the quarter instants — a month of calendar in three calls, not ninety.
  name: Build a sun and moon calendar for a location
  slug: cyclecalcs-sun-moon-calendar
- description: Resolve a place name, take the whole-sky snapshot, then find the dark moonless observing window for the next week.
  name: Tonight's sky for a place
  slug: cyclecalcs-tonights-sky
artifact_total: 92
collections:
- collection_type: open
  name: CycleCalcs Astronomy Apsides API
  slug: open-cyclecalcs-apsides-api
- collection_type: open
  name: CycleCalcs Astronomy Attribution API
  slug: open-cyclecalcs-attribution-api
- collection_type: open
  name: CycleCalcs Astronomy Conjunctions API
  slug: open-cyclecalcs-conjunctions-api
- collection_type: open
  name: CycleCalcs Astronomy Conventions API
  slug: open-cyclecalcs-conventions-api
- collection_type: open
  name: CycleCalcs Astronomy CycleCalcs Astronomy API API
  slug: open-cyclecalcs-cyclecalcs-astronomy-api-api
- collection_type: open
  name: CycleCalcs Astronomy Cycles API
  slug: open-cyclecalcs-cycles-api
- collection_type: open
  name: CycleCalcs Astronomy Dark Window API
  slug: open-cyclecalcs-dark-window-api
- collection_type: open
  name: CycleCalcs Astronomy Eclipses API
  slug: open-cyclecalcs-eclipses-api
- collection_type: open
  name: CycleCalcs Astronomy Enums API
  slug: open-cyclecalcs-enums-api
- collection_type: open
  name: CycleCalcs Astronomy Equation Of Time API
  slug: open-cyclecalcs-equation-of-time-api
- collection_type: open
  name: CycleCalcs Astronomy Jupiter Moons API
  slug: open-cyclecalcs-jupiter-moons-api
- collection_type: open
  name: CycleCalcs Astronomy Libration API
  slug: open-cyclecalcs-libration-api
- collection_type: open
  name: CycleCalcs Astronomy Moon API
  slug: open-cyclecalcs-moon-api
- collection_type: open
  name: CycleCalcs Astronomy Moon Nodes API
  slug: open-cyclecalcs-moon-nodes-api
- collection_type: open
  name: CycleCalcs Astronomy Phases API
  slug: open-cyclecalcs-phases-api
- collection_type: open
  name: CycleCalcs Astronomy Places API
  slug: open-cyclecalcs-places-api
- collection_type: open
  name: CycleCalcs Astronomy Planet Board API
  slug: open-cyclecalcs-planet-board-api
- collection_type: open
  name: CycleCalcs Astronomy Planet Events API
  slug: open-cyclecalcs-planet-events-api
- collection_type: open
  name: CycleCalcs Astronomy Positions API
  slug: open-cyclecalcs-positions-api
- collection_type: open
  name: CycleCalcs Astronomy Retrogrades API
  slug: open-cyclecalcs-retrogrades-api
- collection_type: open
  name: CycleCalcs Astronomy Rise Set API
  slug: open-cyclecalcs-rise-set-api
- collection_type: open
  name: CycleCalcs Astronomy Seasons API
  slug: open-cyclecalcs-seasons-api
- collection_type: open
  name: CycleCalcs Astronomy Separation API
  slug: open-cyclecalcs-separation-api
- collection_type: open
  name: CycleCalcs Astronomy Sidereal Time API
  slug: open-cyclecalcs-sidereal-time-api
- collection_type: open
  name: CycleCalcs Astronomy Sky Quality API
  slug: open-cyclecalcs-sky-quality-api
- collection_type: open
  name: CycleCalcs Astronomy Sun API
  slug: open-cyclecalcs-sun-api
- collection_type: open
  name: CycleCalcs Astronomy Time API
  slug: open-cyclecalcs-time-api
- collection_type: open
  name: CycleCalcs Astronomy Today API
  slug: open-cyclecalcs-today-api
- collection_type: open
  name: CycleCalcs Astronomy Twilight API
  slug: open-cyclecalcs-twilight-api
- collection_type: open
  name: API Collection
  slug: open-cyclecalcs-v2-discovery
common:
- group: other
  href: https://artifacts.apis.io/cyclecalcs/capabilities/cyclecalcs-capability-edges.yml
  title: CycleCalcs Business Capability Map
  type: CapabilityMap
  url: capabilities/cyclecalcs-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/cyclecalcs/plans/cyclecalcs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cyclecalcs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/rules/cyclecalcs-rules.yml
  title: ''
  type: Spectral
  url: rules/cyclecalcs-rules.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/json-ld/cyclecalcs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cyclecalcs-context.jsonld
- group: operate
  href: https://artifacts.apis.io/cyclecalcs/changelog/cyclecalcs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cyclecalcs-changelog.yml
- group: other
  href: https://artifacts.apis.io/cyclecalcs/hosts/cyclecalcs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cyclecalcs-hosts.yml
- group: other
  href: https://artifacts.apis.io/cyclecalcs/vendors/cyclecalcs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cyclecalcs-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.cyclecalcs.com/
- group: other
  href: https://artifacts.apis.io/cyclecalcs/overlays/cyclecalcs-astronomy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cyclecalcs-astronomy-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cyclecalcs/agentic-access/cyclecalcs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cyclecalcs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cyclecalcs/security/cyclecalcs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyclecalcs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cyclecalcs/authentication/cyclecalcs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyclecalcs-authentication.yml
- group: start
  title: Build with CycleCalcs
  type: DeveloperPortal
  url: https://www.cyclecalcs.com/api.html
- group: docs
  title: Endpoint reference
  type: Documentation
  url: https://www.cyclecalcs.com/api/reference.html
- group: docs
  title: Endpoint reference
  type: APIReference
  url: https://www.cyclecalcs.com/api/reference.html
- group: start
  title: Start here — a first request you can paste into a terminal
  type: GettingStarted
  url: https://www.cyclecalcs.com/api.html
- group: operate
  title: About and contact
  type: Support
  url: https://www.cyclecalcs.com/about.html
- group: commercial
  title: Plans on RapidAPI
  type: Pricing
  url: https://rapidapi.com/info-8KZIhinZ9/api/cyclecalcs-astronomy-api3
- group: start
  title: RapidAPI subscription (the only signup that exists; Basic needs none)
  type: SignUp
  url: https://rapidapi.com/info-8KZIhinZ9/api/cyclecalcs-astronomy-api3
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cyclecalcs.com/api/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cyclecalcs.com/privacy.html
- group: operate
  title: Live status board (UptimeRobot, off the provider's own infrastructure)
  type: StatusPage
  url: https://stats.uptimerobot.com/b2ue50rVZI
- group: operate
  title: Versioning and deprecation policy
  type: Deprecation
  url: https://www.cyclecalcs.com/api/versioning.html
- group: design
  href: https://artifacts.apis.io/cyclecalcs/lifecycle/cyclecalcs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cyclecalcs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/conventions/cyclecalcs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cyclecalcs-conventions.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/conventions/cyclecalcs-conventions.yml
  title: Retry and determinism contract (all 29 operations are safe GETs, byte-deterministic, ETag/304)
  type: Idempotency
  url: conventions/cyclecalcs-conventions.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/errors/cyclecalcs-problem-types.yml
  title: RFC 9457 problem types (117 registered codes)
  type: ErrorCatalog
  url: errors/cyclecalcs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/conformance/cyclecalcs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyclecalcs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cyclecalcs/well-known/cyclecalcs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyclecalcs-well-known.yml
- group: other
  title: RFC 9727 api-catalog linkset
  type: APICatalog
  url: https://www.cyclecalcs.com/.well-known/api-catalog
- group: build
  href: https://artifacts.apis.io/cyclecalcs/packages/cyclecalcs-packages.yml
  title: Client-library survey (no first-party SDKs published)
  type: Packages
  url: packages/cyclecalcs-packages.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/vocabulary/cyclecalcs-vocabulary.yml
  title: Published controlled vocabulary (40 enumerated sets, live at /v2/enums)
  type: Vocabulary
  url: vocabulary/cyclecalcs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/data-model/cyclecalcs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cyclecalcs-data-model.yml
- group: start
  href: https://artifacts.apis.io/cyclecalcs/sandbox/cyclecalcs-sandbox.yml
  title: Keyless production tier and the in-browser request runner
  type: Sandbox
  url: sandbox/cyclecalcs-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/components/cyclecalcs-components.yml
  title: Embeddable sky widgets
  type: Components
  url: components/cyclecalcs-components.yml
- group: operate
  href: https://artifacts.apis.io/cyclecalcs/rate-limits/cyclecalcs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cyclecalcs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cyclecalcs/plans/cyclecalcs-plans.yml
  title: ''
  type: Plans
  url: plans/cyclecalcs-plans.yml
- group: build
  href: https://artifacts.apis.io/cyclecalcs/examples/_index.yml
  title: Live response captures from the spec's executable examples
  type: Examples
  url: examples/_index.yml
- group: agent
  href: https://artifacts.apis.io/cyclecalcs/llms/cyclecalcs-llms.txt
  title: Site llms.txt (harvested verbatim)
  type: LLMsTxt
  url: llms/cyclecalcs-llms.txt
- group: agent
  href: https://artifacts.apis.io/cyclecalcs/skills/_index.yml
  title: Packaged Agent Skills for the CycleCalcs API
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/arazzo/cyclecalcs-tonights-sky.yml
  title: Tonight's sky for a place
  type: Arazzo
  url: arazzo/cyclecalcs-tonights-sky.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/arazzo/cyclecalcs-eclipse-visibility.yml
  title: Is the next eclipse visible from here
  type: Arazzo
  url: arazzo/cyclecalcs-eclipse-visibility.yml
- group: design
  href: https://artifacts.apis.io/cyclecalcs/arazzo/cyclecalcs-sun-moon-calendar.yml
  title: Build a sun and moon calendar for a location
  type: Arazzo
  url: arazzo/cyclecalcs-sun-moon-calendar.yml
- group: commercial
  href: https://artifacts.apis.io/cyclecalcs/terms/cyclecalcs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cyclecalcs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cyclecalcs/privacy/cyclecalcs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cyclecalcs-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/cyclecalcs/deprecation/cyclecalcs-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/cyclecalcs-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/cyclecalcs/eligibility/cyclecalcs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cyclecalcs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cyclecalcs/data-license/cyclecalcs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cyclecalcs-data-license.yml
- group: build
  title: ''
  type: SDKs
  url: https://pypi.org/project/cyclecalcs/
created: '2026-08-09'
description: 'CycleCalcs publishes a read-only positional-astronomy engine as both a REST API and a hosted MCP server over the same core: sun and moon rise/set and twilight, moon phases and libration, planet positions and a visibility board, eclipses with per-observer local circumstances, seasons, apsides, lunar nodes, retrograde stations, conjunctions and angular separation, sidereal time, the equation of time, Jupiter''s Galilean moons, sky quality and dark-sky windows, place lookup, and a one-call whole-sky snapshot. It returns the named answer and the numbers behind it rather than raw ephemeris, and every response states its frame, epoch, time scale and refraction model. Computed live with the MIT-licensed Astronomy Engine, arcminute class for the Sun, Moon and planets from 1700 to 2200. Twenty-nine GET endpoints, JSON/CSV/TXT, RFC 9457 problem documents, open CORS, and a free tier that needs no key, no signup and no card; paid volume tiers sell through RapidAPI. Pure astronomy — no
  astrology and no claims that sky events affect people or Earth.'
examples:
- key_count: 9
  name: CycleCalcs V2 Cycles Example
  slug: cyclecalcs-v2-cycles-example
- key_count: 9
  name: CycleCalcs V2 Dark Window Example
  slug: cyclecalcs-v2-dark-window-example
- key_count: 9
  name: CycleCalcs V2 Eclipses Example
  slug: cyclecalcs-v2-eclipses-example
- key_count: 9
  name: CycleCalcs V2 Moon Example
  slug: cyclecalcs-v2-moon-example
- key_count: 9
  name: CycleCalcs V2 Phases Example
  slug: cyclecalcs-v2-phases-example
- key_count: 9
  name: CycleCalcs V2 Places Example
  slug: cyclecalcs-v2-places-example
- key_count: 9
  name: CycleCalcs V2 Planet Board Example
  slug: cyclecalcs-v2-planet-board-example
- key_count: 9
  name: CycleCalcs V2 Planet Events Example
  slug: cyclecalcs-v2-planet-events-example
- key_count: 9
  name: CycleCalcs V2 Positions Example
  slug: cyclecalcs-v2-positions-example
- key_count: 9
  name: CycleCalcs V2 Rise Set Example
  slug: cyclecalcs-v2-rise-set-example
- key_count: 9
  name: CycleCalcs V2 Sun Example
  slug: cyclecalcs-v2-sun-example
- key_count: 9
  name: CycleCalcs V2 Today Example
  slug: cyclecalcs-v2-today-example
finops:
- has_sources: true
  method: derived
  name: CycleCalcs Finops
  primary_unit: requests
  service_category: ''
  slug: cyclecalcs-finops
  template: false
image: https://www.cyclecalcs.com/assets/og-card.png?v=2
json_schemas:
- name: Envelope
  property_count: 9
  slug: cyclecalcs-envelope
jsonld:
- class_count: 3
  name: Cyclecalcs Context
  property_count: 24
  slug: cyclecalcs-context
layout: provider
mcp_servers:
- description: CycleCalcs publishes a hosted, stateless Streamable HTTP MCP server that exposes eleven read-only astronomy tools, each backed by exactly one live /v2 REST endpoint. The server speaks MCP revision 202
  name: CycleCalcs Astronomy
  slug: mcp
modified: '2026-09-16'
name: CycleCalcs
nav: Providers
network: true
overview: 'CycleCalcs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Apsides API, Attribution API, Conjunctions API, and 27 more. Tagged areas include Astronomy, Space, Science, Ephemeris, and Sun.


  The CycleCalcs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CycleCalcs'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 42 more developer resources.'
plans:
- name: CycleCalcs Plans Pricing
  plan_count: 4
  slug: cyclecalcs-plans-pricing
- name: CycleCalcs Plans
  plan_count: 4
  slug: cyclecalcs-plans
- name: CycleCalcs Price Estimates
  plan_count: 0
  slug: cyclecalcs-price-estimates
random_paper: 6
rate_limits:
- limit_count: 15
  name: CycleCalcs Rate Limits
  slug: cyclecalcs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: CycleCalcs API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: cyclecalcs-rules
score:
  band: exemplar
  composite: 74.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 73.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.84
  coverage:
    artifact_dirs: 45
    catalog_earned: 86.9
    catalog_earned_first_party: 29.0
    catalog_gap: 28.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 47.0
    contract_quality: 80.0
    developer_ergonomics: 69.2
    discoverability: 91.7
    operational_transparency: 69.0
  previous_composite: 74.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 96.7
      derived: 0
      marker_coverage: 96.7
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cyclecalcs/cyclecalcs-2026-08-17T080843.png
security:
- kind: authentication
  name: CycleCalcs Authentication
  slug: cyclecalcs-authentication
  summary_line: none/apiKey · 4 schemes
- kind: domain-security
  name: CycleCalcs Domain Security
  slug: cyclecalcs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: discover-the-cyclecalcs-contract
  slug: cyclecalcs-discover-the-contract
  url: https://artifacts.apis.io/cyclecalcs/skills/cyclecalcs-discover-the-contract.md
- name: eclipse-visibility
  slug: cyclecalcs-eclipse-visibility
  url: https://artifacts.apis.io/cyclecalcs/skills/cyclecalcs-eclipse-visibility.md
- name: planet-visibility
  slug: cyclecalcs-planet-visibility
  url: https://artifacts.apis.io/cyclecalcs/skills/cyclecalcs-planet-visibility.md
- name: sun-and-moon-calendar
  slug: cyclecalcs-sun-and-moon-calendar
  url: https://artifacts.apis.io/cyclecalcs/skills/cyclecalcs-sun-and-moon-calendar.md
- name: tonights-sky
  slug: cyclecalcs-tonights-sky
  url: https://artifacts.apis.io/cyclecalcs/skills/cyclecalcs-tonights-sky.md
slug: cyclecalcs
tags:
- Astronomy
- Space
- Science
- Ephemeris
- Sun
- Moon
- Planets
- Eclipses
- Time
- Calendar
- Geolocation
- MCP
- Agent-Native
website: https://www.cyclecalcs.com/
---
