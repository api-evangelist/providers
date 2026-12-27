---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 14
  name: Tesla Agentic Access
  operation_count: 65
  slug: tesla-agentic-access
  summary_line: 65 operations · 54 acting · 14 human-in-the-loop
api_count: 1
apis:
- baseURL: https://fleet-api.prd.na.vn.cloud.tesla.com/api/1
  baseurl_source: declared
  description: The Authentication API from Tesla — 1 operation(s) for authentication.
  name: Tesla Authentication API
  phrasing_intents:
  - id: CreateOauthToken
    intent: Get an access token for the API
    question: How do I get an access token to call the Tesla API?
  phrasing_ops: 1
  slug: tesla-authentication-api
- baseURL: https://fleet-api.prd.na.vn.cloud.tesla.com/api/1
  baseurl_source: declared
  description: The Media Control API from Tesla — 8 operation(s) for media control.
  name: Tesla Media Control API
  phrasing_intents:
  - id: MediaTogglePlayback
    intent: Pause or play media
    question: How do I pause or resume the music in my Tesla?
  - id: MediaNextTrack
    intent: Skip to the next track
    question: How do I skip to the next song in the car?
  - id: MediaPrevTrack
    intent: Go back to the previous track
    question: How do I go back to the previous song in the car?
  - id: MediaNextFavorite
    intent: Play the next favorite
    question: How do I play the next saved favorite in the car?
  - id: MediaPrevFavorite
    intent: Play the previous favorite
    question: How do I play the previous saved favorite in the car?
  - id: MediaVolumeUp
    intent: Turn up the car's volume
    question: How do I increase the volume in my Tesla?
  - id: MediaVolumeDown
    intent: Turn down the car's volume
    question: How do I lower the volume in my Tesla?
  - id: MediaAdjustVolume
    intent: Set the car's volume level
    question: How do I set the car's media volume to a specific level?
  phrasing_ops: 8
  slug: tesla-media-control-api
- baseURL: https://fleet-api.prd.na.vn.cloud.tesla.com/api/1
  baseurl_source: declared
  description: The Vehicle Commands API from Tesla — 45 operation(s) for vehicle commands.
  name: Tesla Vehicle Commands API
  phrasing_intents:
  - id: WakeUpVehicle
    intent: Wake up the car from sleep
    question: How do I wake up a Tesla that's in sleep mode?
  - id: WakeUpVehicleCommand
    intent: Wake up the car using the command endpoint
    question: Is there a command endpoint that wakes up the car?
  - id: ToggleValetMode
    intent: Turn valet mode on or off
    question: How do I enable valet mode so valets can't use Bluetooth or Wifi?
  - id: ResetValetPin
    intent: Reset the valet PIN
    question: How do I clear the valet PIN if I forgot it?
  - id: OpenChargePort
    intent: Open the charge port
    question: How do I open the charge port to plug in?
  - id: CloseChargePort
    intent: Close the charge port
    question: How do I close the charge port door after charging?
  - id: SendStandardChargeLimit
    intent: Set charge limit to standard (90%)
    question: How do I set the charge limit back to standard instead of max range?
  - id: SetMaxChargeLimit
    intent: Set charge limit to max range (100%)
    question: How do I charge the car to 100% for a long trip?
  phrasing_ops: 45
  slug: tesla-vehicle-commands-api
- baseURL: https://fleet-api.prd.na.vn.cloud.tesla.com/api/1
  baseurl_source: declared
  description: The Vehicles API from Tesla — 11 operation(s) for vehicles.
  name: Tesla Vehicles API
  phrasing_intents:
  - id: GetVehicles
    intent: List my vehicles
    question: Which Tesla vehicles do I own, including ones still in transit?
  - id: GetVehicle
    intent: Get a vehicle
    question: What are the details of one specific car I own?
  - id: GetVehicleMobileEnabled
    intent: Check mobile access for a car
    question: Is mobile access enabled for one of my vehicles?
  - id: GetVehicleChargeState
    intent: Get a car's battery charge state
    question: What is the current charge level of one of my vehicles?
  - id: GetVehicleClimateState
    intent: Get a car's climate and temperature
    question: What is the inside temperature of one of my vehicles?
  - id: GetVehicleDriveState
    intent: Get a car's driving and position state
    question: Where is one of my vehicles currently parked?
  - id: GetVehilceGuiSettings
    intent: Get a car's GUI settings
    question: What unit format and range display does one of my vehicles use?
  - id: GetVehicleState
    intent: Get a car's physical state
    question: Which doors are open on one of my vehicles?
  phrasing_ops: 11
  slug: tesla-vehicles-api
artifact_total: 38
collections:
- collection_type: open
  name: Tesla Authentication API
  slug: open-tesla-authentication-api
- collection_type: open
  name: Tesla Authentication Media Control API
  slug: open-tesla-media-control-api
- collection_type: open
  name: Tesla Authentication Vehicle Commands API
  slug: open-tesla-vehicle-commands-api
- collection_type: open
  name: Tesla Authentication Vehicles API
  slug: open-tesla-vehicles-api
common:
- group: agent
  href: https://artifacts.apis.io/tesla/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tesla/rules/tesla-rules.yml
  title: ''
  type: Spectral
  url: rules/tesla-rules.yml
- group: design
  href: https://artifacts.apis.io/tesla/rules/tesla-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tesla-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tesla/json-ld/tesla-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tesla-context.jsonld
- group: design
  href: https://artifacts.apis.io/tesla/vocabulary/tesla-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tesla-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tesla/data-model/tesla-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tesla-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tesla/security/tesla-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tesla-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/tesla/conformance/tesla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tesla-conformance.yml
- group: other
  href: https://artifacts.apis.io/tesla/overlays/tesla-authentication-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tesla-authentication-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tesla/llms/tesla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tesla-llms.txt
- group: agent
  href: https://artifacts.apis.io/tesla/well-known/tesla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tesla-well-known.yml
- group: other
  href: https://artifacts.apis.io/tesla/hosts/tesla-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tesla-hosts.yml
- group: build
  href: https://artifacts.apis.io/tesla/integrations/tesla-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tesla-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tesla/vendors/tesla-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tesla-vendors.yml
- group: build
  href: https://artifacts.apis.io/tesla/packages/tesla-packages.yml
  title: ''
  type: Packages
  url: packages/tesla-packages.yml
- group: commercial
  href: https://artifacts.apis.io/tesla/plans/tesla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tesla-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tesla/rate-limits/tesla-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tesla-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tesla/finops/tesla-finops.yml
  title: ''
  type: FinOps
  url: finops/tesla-finops.yml
- group: other
  href: https://artifacts.apis.io/tesla/capabilities/tesla-capability-edges.yml
  title: Tesla Business Capability Map
  type: CapabilityMap
  url: capabilities/tesla-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/timdorr/tesla-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/timdorr/tesla-api/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/timdorr/tesla-api/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/tesla/agentic-access/tesla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tesla-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tesla/security/tesla-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tesla-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tesla/security/tesla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tesla-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tesla-motors
- group: start
  title: Tesla Developer Portal
  type: Portal
  url: https://developer.tesla.com/
- group: other
  title: Tesla Fleet API Announcements
  type: Announcements
  url: https://developer.tesla.com/docs/fleet-api/announcements
- group: operate
  title: Tesla Fleet API FAQ
  type: FAQ
  url: https://developer.tesla.com/docs/fleet-api/support/faq
- group: operate
  title: Tesla Developer Support
  type: Contact
  url: https://developer.tesla.com/docs/fleet-api/support/contact
- group: other
  title: Tesla GitHub Organization
  type: Repository
  url: https://github.com/teslamotors
- group: company
  title: Tesla Website
  type: Website
  url: https://www.tesla.com
- group: build
  title: TeslaPy SDK
  type: SDKs
  url: https://github.com/tdorssers/TeslaPy
- group: build
  title: Tesla API Ruby Gem
  type: SDKs
  url: https://github.com/timdorr/tesla-api
- group: build
  title: Tesla Postman Collection
  type: Postman
  url: https://documenter.getpostman.com/view/781424/2s9YRCWB4f
- group: agent
  title: ''
  type: LlmsText
  url: https://tesla-api.timdorr.com/llms.txt
created: '2025-02-25'
description: Tesla, Inc. is an American electric vehicle and clean energy company founded in 2003. Through its publicly documented Developer Portal (https://developer.tesla.com), Tesla provides the Fleet API suite that enables partners to programmatically access vehicle telemetry, remote commands, charging management, energy site data, and fleet management capabilities. The portal offers onboarding guides, API reference documentation, authentication details, rate‑limit information, and SDKs, allowing developers to integrate Tesla’s EV and energy products into applications while respecting owner‑granted permissions.
examples:
- key_count: 2
  name: Tesla List Vehicles Example
  slug: tesla-list-vehicles-example
finops:
- has_sources: false
  method: generated
  name: Tesla Finops
  primary_unit: request
  service_category: API
  slug: tesla-finops
  template: true
image: https://developer.tesla.com/favicon.ico
json_schemas:
- name: Adjust Volume request
  property_count: 1
  slug: tesla-adjust-volume-request
- name: Climate Settings response
  property_count: 1
  slug: tesla-climate-settings-response
- name: CommandResponse
  property_count: 1
  slug: tesla-command-response
- name: Get an Access Token request
  property_count: 6
  slug: tesla-create-access-token-request
- name: Get an Access Token response
  property_count: 5
  slug: tesla-create-access-token-response
- name: Driving and Position response
  property_count: 1
  slug: tesla-drive-state-response
- name: List all Vehicles response
  property_count: 2
  slug: tesla-get-vehicles-response
- name: Mobile Access response
  property_count: 1
  slug: tesla-mobile-access-response
- name: Move Panoramic Roof
  property_count: 2
  slug: tesla-move-pano-roof-request
- name: Navigation Request request
  property_count: 4
  slug: tesla-navigation-request-request
- name: NearbyChargerResponse
  property_count: 1
  slug: tesla-nearby-charger-response
- name: Remote Auto Seat Climate
  property_count: 2
  slug: tesla-remote-auto-seat-climate-request
- name: Scheduled Departure Request
  property_count: 7
  slug: tesla-scheduled-departure-request
- name: Share request (v10 only)
  property_count: 4
  slug: tesla-share-request
- name: Vehicle Data Response
  property_count: 1
  slug: tesla-vehicle-data-response
- name: Tesla Vehicle
  property_count: 10
  slug: tesla-vehicle
- name: Wake Up Response
  property_count: 1
  slug: tesla-wake-up-response
json_structures:
- name: Tesla Vehicle State Structure
  property_count: 0
  slug: tesla-vehicle-state-structure
jsonld:
- class_count: 30
  name: Tesla Context
  property_count: 0
  slug: tesla-context
layout: provider
modified: '2026-05-19'
name: Tesla
nav: Providers
network: true
overview: 'Tesla publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Media Control API, Vehicle Commands API, and 1 more. Tagged areas include Automobiles, Cars, Vehicles, Electric Vehicles, and Energy.


  The Tesla catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tesla''s developer surface includes developer portal, FAQ, and 34 more developer resources.'
plans:
- name: Tesla Plans Pricing
  plan_count: 3
  slug: tesla-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Tesla Rate Limits
  slug: tesla-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tesla — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tesla-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Tesla API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 5
  slug: tesla-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 13.2
      score: 19.8
      weight: 0.15
    - against: base
      contribution: -1.66
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.2
  coverage:
    artifact_dirs: 30
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 59.6
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 25.0
  previous_composite: 40.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tesla/tesla-2026-10-11T193324.png
security:
- kind: domain-security
  name: Tesla Domain Security
  slug: tesla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tesla Vulnerability Disclosure
  slug: tesla-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: tesla-media-control
  slug: tesla-media-control
  url: https://artifacts.apis.io/tesla/skills/tesla-media-control.md
- name: tesla-start-charging
  slug: tesla-start-charging
  url: https://artifacts.apis.io/tesla/skills/tesla-start-charging.md
slug: tesla
tags:
- Automobiles
- Cars
- Vehicles
- Electric Vehicles
- Energy
- Clean Energy
- IoT
website: https://www.tesla.com
---
