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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Toyota Agentic Access
  operation_count: 25
  slug: toyota-agentic-access
  summary_line: 25 operations · 7 acting
api_count: 2
apis:
- description: Toyota Dealers API enables searching and retrieving dealer information including location, hours, services offered, and inventory. Supports dealer locator applications and service scheduling integrati
  name: Toyota Dealers API
  slug: toyota-dealers
- baseURL: https://api.toyota.com/connected/v1
  baseurl_source: spec
  description: Climate control management
  name: Toyota Climate API
  phrasing_intents:
  - id: getClimateStatus
    intent: Get the vehicle's climate status
    question: Is the vehicle's climate system on and what is the current temperature?
  - id: updateClimateSettings
    intent: Change the vehicle's climate settings
    question: How do I set the target temperature of the car's climate system?
  - id: sendClimateCommand
    intent: Start or stop the vehicle's climate system
    question: How do I turn on the climate control remotely before I get in the car?
  phrasing_ops: 3
  slug: toyota-climate-api
- baseURL: https://api.toyota.com/connected/v1
  baseurl_source: spec
  description: Electric and hybrid vehicle battery data
  name: Toyota Electric API
  phrasing_intents:
  - id: getElectricStatus
    intent: Get a vehicle's EV battery and charging status
    question: How much charge does my EV have right now?
  - id: refreshElectricStatus
    intent: Request a fresh EV battery reading
    question: Can I force my car to send a new charge reading?
  phrasing_ops: 2
  slug: toyota-electric-api
- baseURL: https://api.eig.toyota.com/telematics/v1
  baseurl_source: spec
  description: Fleet vehicle management operations
  name: Toyota Fleet API
  phrasing_intents:
  - id: listFleetVehicles
    intent: List vehicles enrolled in a fleet
    question: Which vehicles are enrolled in my fleet?
  - id: enrollVehicle
    intent: Enroll a vehicle in the fleet program
    question: How do I enroll a new vehicle into the fleet program?
  phrasing_ops: 2
  slug: toyota-fleet-api
- baseURL: https://api.eig.toyota.com/telematics/v1
  baseurl_source: spec
  description: Vehicle health and diagnostics
  name: Toyota Health API
  phrasing_intents:
  - id: getVehicleHealth
    intent: Get a vehicle's health status
    question: Are any warning lights on my car's dashboard?
  phrasing_ops: 1
  slug: toyota-health-api
- baseURL: https://api.toyota.com/connected/v1
  baseurl_source: spec
  description: Service history
  name: Toyota History API
  phrasing_intents:
  - id: getServiceHistory
    intent: Get a vehicle's service history
    question: What service work has been done on my car?
  phrasing_ops: 1
  slug: toyota-history-api
- baseURL: https://api.toyota.com/connected/v1
  baseurl_source: spec
  description: Vehicle location services
  name: Toyota Location API
  phrasing_intents:
  - id: getVehiclePosition
    intent: Get a parked vehicle's last known GPS location
    question: Where is my car parked right now?
  phrasing_ops: 1
  slug: toyota-location-api
- baseURL: https://api.toyota.com/connected/v1
  baseurl_source: spec
  description: Vehicle notification management
  name: Toyota Notifications API
  phrasing_intents:
  - id: getVehicleNotifications
    intent: Get a vehicle's alerts and recalls
    question: What alerts and recall notices are waiting on my car?
  phrasing_ops: 1
  slug: toyota-notifications-api
- baseURL: https://api.toyota.com/connected/v1
  baseurl_source: spec
  description: Remote vehicle commands
  name: Toyota Remote API
  phrasing_intents:
  - id: sendRemoteCommand
    intent: Send a remote command to the car
    question: How do I lock or unlock a connected car remotely?
  phrasing_ops: 1
  slug: toyota-remote-api
- baseURL: https://api.toyota.com/connected/v1
  baseurl_source: spec
  description: Vehicle status and diagnostics
  name: Toyota Status API
  phrasing_intents:
  - id: getVehicleStatus
    intent: Get a vehicle's current status
    question: What is my car's current status right now?
  - id: refreshVehicleStatus
    intent: Wake a vehicle and refresh its status
    question: How do I wake up a connected car so the agent can read its battery or lock status?
  - id: getVehicleHealthStatus
    intent: Get a vehicle's health and warning lights
    question: Are there any warning lights on my car?
  phrasing_ops: 3
  slug: toyota-status-api
- baseURL: https://api.eig.toyota.com/telematics/v1
  baseurl_source: spec
  description: Connected service and satellite radio subscriptions
  name: Toyota Subscriptions API
  phrasing_intents:
  - id: getVehicleSubscriptions
    intent: Get connected service subscriptions for a vehicle
    question: Which connected services are active on a vehicle?
  phrasing_ops: 1
  slug: toyota-subscriptions-api
- baseURL: https://api.eig.toyota.com/telematics/v1
  baseurl_source: spec
  description: Real-time vehicle telemetry data
  name: Toyota Telemetry API
  phrasing_intents:
  - id: getVehicleTelemetry
    intent: Get a vehicle's current telemetry
    question: What is the current fuel level and odometer reading of a connected vehicle?
  - id: getVehicleLocation
    intent: Get a vehicle's current GPS location
    question: Where is a connected vehicle right now?
  - id: getVehicleTrips
    intent: Get a vehicle's trip history
    question: What trips has a connected vehicle taken between two dates?
  phrasing_ops: 3
  slug: toyota-telemetry-api
- baseURL: https://api.toyota.com/connected/v1
  baseurl_source: spec
  description: Trip history and driving data
  name: Toyota Trips API
  phrasing_intents:
  - id: getTrips
    intent: Get a vehicle's trip history
    question: How do I pull trip history for a car over a date range?
  phrasing_ops: 1
  slug: toyota-trips-api
- baseURL: https://api.toyota.com/connected/v1
  baseurl_source: declared
  description: Vehicle registration and management
  name: Toyota Vehicles API
  phrasing_intents:
  - id: listConnectedVehicles
    intent: List my connected vehicles
    question: Which connected vehicles are registered to my account?
  - id: getConnectedVehicle
    intent: Get a connected vehicle's registration
    question: What registration details are on file for one of my connected cars?
  - id: updateVehicleAlias
    intent: Rename a connected vehicle
    question: How do I change the nickname of one of my connected cars?
  phrasing_ops: 3
  slug: toyota-vehicles-api
artifact_total: 66
collections:
- collection_type: open
  name: Toyota Connected Services Climate API
  slug: open-toyota-climate-api
- collection_type: open
  name: Toyota Connected Services API
  slug: open-toyota-connected-services
- collection_type: open
  name: Toyota Connected Services Climate Electric API
  slug: open-toyota-electric-api
- collection_type: open
  name: Toyota Connected Services Climate Fleet API
  slug: open-toyota-fleet-api
- collection_type: open
  name: Toyota Connected Services Climate Health API
  slug: open-toyota-health-api
- collection_type: open
  name: Toyota Connected Services Climate History API
  slug: open-toyota-history-api
- collection_type: open
  name: Toyota Connected Services Climate Location API
  slug: open-toyota-location-api
- collection_type: open
  name: Toyota Connected Services Climate Notifications API
  slug: open-toyota-notifications-api
- collection_type: open
  name: Toyota Connected Services Climate Remote API
  slug: open-toyota-remote-api
- collection_type: open
  name: Toyota Connected Services Climate Status API
  slug: open-toyota-status-api
- collection_type: open
  name: Toyota Connected Services Climate Subscriptions API
  slug: open-toyota-subscriptions-api
- collection_type: open
  name: Toyota Telematics API
  slug: open-toyota-telematics
- collection_type: open
  name: Toyota Connected Services Climate Telemetry API
  slug: open-toyota-telemetry-api
- collection_type: open
  name: Toyota Connected Services Climate Trips API
  slug: open-toyota-trips-api
- collection_type: open
  name: Toyota Connected Services Climate Vehicles API
  slug: open-toyota-vehicles-api
common:
- group: auth
  href: https://artifacts.apis.io/toyota/well-known/toyota-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/toyota-security.txt
- group: agent
  href: https://artifacts.apis.io/toyota/well-known/toyota-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toyota-well-known.yml
- group: other
  href: https://artifacts.apis.io/toyota/vendors/toyota-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toyota-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.toyota.com/s/?language=en_US
- group: design
  href: https://artifacts.apis.io/toyota/rules/toyota-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/toyota-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/toyota/rules/toyota-rules.yml
  title: ''
  type: Spectral
  url: rules/toyota-rules.yml
- group: design
  href: https://artifacts.apis.io/toyota/rules/toyota-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/toyota-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/toyota/json-ld/toyota-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toyota-context.jsonld
- group: agent
  href: https://artifacts.apis.io/toyota/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/toyota/data-model/toyota-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toyota-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/toyota
- group: design
  href: https://artifacts.apis.io/toyota/errors/toyota-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toyota-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toyota/conformance/toyota-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toyota-conformance.yml
- group: other
  href: https://artifacts.apis.io/toyota/overlays/toyota-climate-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/toyota-climate-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/toyota/hosts/toyota-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toyota-hosts.yml
- group: build
  href: https://artifacts.apis.io/toyota/integrations/toyota-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/toyota-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/toyota/plans/toyota-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toyota-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/toyota/rate-limits/toyota-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/toyota-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toyota/finops/toyota-finops.yml
  title: ''
  type: FinOps
  url: finops/toyota-finops.yml
- group: other
  href: https://artifacts.apis.io/toyota/capabilities/toyota-capability-edges.yml
  title: Toyota Business Capability Map
  type: CapabilityMap
  url: capabilities/toyota-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/toyota/agentic-access/toyota-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toyota-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/toyota/security/toyota-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/toyota-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/toyota/security/toyota-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toyota-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/toyota/authentication/toyota-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toyota-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TOYOTA
- group: company
  title: ''
  type: Website
  url: https://www.toyota.com
- group: other
  title: ''
  type: Developer
  url: https://developer.eig.toyota.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.eig.toyota.com/apis
- group: docs
  title: ''
  type: APIReference
  url: https://developer.eig.toyota.com/apis
- group: design
  href: https://artifacts.apis.io/toyota/rules/toyota-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/toyota-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/toyota/vocabulary/toyota-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toyota-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toyota/json-ld/toyota-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/toyota-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://pressroom.toyota.com/feed/
coverage:
  checked: '2026-12-13'
  detail: Developer documentation at https://developer.eig.toyota.com returns 403 Forbidden, blocking access to API specs.
  evidence:
  - status: 403
    url: https://developer.eig.toyota.com/
  reason: auth-required
  state: gated
created: '2025-02-25'
description: Toyota Motor Corporation is a Japanese multinational automotive manufacturer that designs, manufactures, and sells vehicles, including cars, trucks, and buses. Founded in 1937, Toyota has become one of the largest automakers in the world, known for its reliability, innovation, and commitment to sustainability. Toyota's developer platform (developer.eig.toyota.com) provides APIs for vehicle lifecycle management, telematics and connected services, dealer data, and fleet management for business partners, dealers, fleet operators, and developers building mobility applications. Toyota's product lineup includes hybrids like the Prius, trucks like the Tacoma, and EVs including the bZ4X.
examples:
- key_count: 2
  name: Toyota Get Electric Status Example
  slug: toyota-get-electric-status-example
- key_count: 2
  name: Toyota Send Remote Command Example
  slug: toyota-send-remote-command-example
finops:
- has_sources: true
  method: generated
  name: Toyota Finops
  primary_unit: ''
  service_category: Connected Vehicle / Telematics
  slug: toyota-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toyota.png
json_schemas:
- name: ClimateCommand
  property_count: 2
  slug: toyota-climate-command
- name: ClimateSettings
  property_count: 3
  slug: toyota-climate-settings
- name: ClimateStatus
  property_count: 6
  slug: toyota-climate-status
- name: ConnectedVehicleList
  property_count: 1
  slug: toyota-connected-vehicle-list
- name: ConnectedVehicle
  property_count: 10
  slug: toyota-connected-vehicle
- name: Toyota Electric Status
  property_count: 10
  slug: toyota-electric-status
- name: NotificationList
  property_count: 3
  slug: toyota-notification-list
- name: RefreshStatus
  property_count: 4
  slug: toyota-refresh-status
- name: RemoteCommand
  property_count: 2
  slug: toyota-remote-command
- name: ServiceHistoryList
  property_count: 1
  slug: toyota-service-history-list
- name: TripHistoryList
  property_count: 4
  slug: toyota-trip-history-list
- name: TripList
  property_count: 4
  slug: toyota-trip-list
- name: VehicleEnrollmentRequest
  property_count: 3
  slug: toyota-vehicle-enrollment-request
- name: VehicleHealth
  property_count: 7
  slug: toyota-vehicle-health
- name: VehicleList
  property_count: 4
  slug: toyota-vehicle-list
- name: VehicleLocation
  property_count: 7
  slug: toyota-vehicle-location
- name: VehiclePosition
  property_count: 5
  slug: toyota-vehicle-position
- name: Toyota Vehicle
  property_count: 10
  slug: toyota-vehicle
- name: VehicleStatus
  property_count: 6
  slug: toyota-vehicle-status
- name: VehicleSubscriptions
  property_count: 3
  slug: toyota-vehicle-subscriptions
- name: VehicleTelemetry
  property_count: 6
  slug: toyota-vehicle-telemetry
json_structures:
- name: Toyota Vehicle Structure
  property_count: 0
  slug: toyota-vehicle-structure
jsonld:
- class_count: 58
  name: Toyota Context
  property_count: 0
  slug: toyota-context
layout: provider
modified: '2026-05-19'
name: Toyota
nav: Providers
network: true
overview: 'Toyota publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Climate API, Electric API, Fleet API, and 11 more. Tagged areas include Automobiles, Cars, Vehicles, Connected Vehicles, and Telematics.


  The Toyota catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Toyota''s developer surface includes support, authentication, documentation, API reference, engineering blog, and 28 more developer resources.'
plans:
- name: Toyota Plans Pricing
  plan_count: 1
  slug: toyota-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Toyota Rate Limits
  slug: toyota-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Toyota — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: toyota-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Toyota API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: toyota-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Toyota API Rules
  rule_count: 18
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 12
  slug: toyota-spectral-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.16
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 31.8
    contract_quality: 65.7
    developer_ergonomics: 41.2
    discoverability: 67.9
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 69.2
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/toyota/toyota-2026-10-11T131125.png
security:
- kind: authentication
  name: Toyota Authentication
  slug: toyota-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Toyota Domain Security
  slug: toyota-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Toyota Vulnerability Disclosure
  slug: toyota-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: toyota-get-electric-status-and-refresh
  slug: toyota-get-electric-status-and-refresh
  url: https://artifacts.apis.io/toyota/skills/toyota-get-electric-status-and-refresh.md
- name: toyota-vehicle-status-check
  slug: toyota-vehicle-status-check
  url: https://artifacts.apis.io/toyota/skills/toyota-vehicle-status-check.md
slug: toyota
tags:
- Automobiles
- Cars
- Vehicles
- Connected Vehicles
- Telematics
- Fleet Management
- Electric Vehicles
website: https://www.toyota.com
---
