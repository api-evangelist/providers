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
    agent_skills: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: United Technologies Agentic Access
  operation_count: 4
  slug: united-technologies-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 3
apis:
- baseURL: https://api.arinconline.collinsaerospace.com
  baseurl_source: declared
  description: Flight information and tracking operations
  name: United Technologies Flights API
  slug: united-technologies-flights-api
- baseURL: https://api.arinconline.collinsaerospace.com
  baseurl_source: declared
  description: Aviation message transmission and retrieval operations
  name: United Technologies Messages API
  slug: united-technologies-messages-api
- baseURL: https://api.arinconline.collinsaerospace.com
  baseurl_source: declared
  description: Aviation weather data operations
  name: United Technologies Weather API
  slug: united-technologies-weather-api
artifact_total: 58
collections:
- collection_type: open
  name: Collins Aerospace ARINC Messaging API
  slug: open-united-technologies-arinc-messaging
- collection_type: open
  name: Collins Aerospace ARINC Messaging Flights API
  slug: open-united-technologies-flights-api
- collection_type: open
  name: Collins Aerospace ARINC Messaging Flights Messages API
  slug: open-united-technologies-messages-api
- collection_type: open
  name: Collins Aerospace ARINC Messaging Flights Weather API
  slug: open-united-technologies-weather-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/united-technologies/overview
- group: commercial
  href: https://artifacts.apis.io/united-technologies/plans/united-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/united-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/united-technologies/rate-limits/united-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/united-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/united-technologies/finops/united-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/united-technologies-finops.yml
- group: agent
  href: https://artifacts.apis.io/united-technologies/agentic-access/united-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/united-technologies-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/united-technologies/security/united-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-technologies-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/united-technologies/authentication/united-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/united-technologies-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/united-technologies
- group: company
  title: ''
  type: Website
  url: https://www.rtx.com/collinsaerospace
- group: start
  title: ''
  type: Portal
  url: https://arinconline.collinsaerospace.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.rtx.com/collinsaerospace/what-we-do/industries/commercial-aviation/ground-operations/messaging-data-exchange
- group: design
  href: https://artifacts.apis.io/united-technologies/rules/united-technologies-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/united-technologies-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/united-technologies/vocabulary/united-technologies-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/united-technologies-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://www.rtx.com/rss-feeds/news
description: United Technologies Corporation (UTC) was an American multinational conglomerate that merged with Raytheon Company in 2020 to form Raytheon Technologies, later renamed RTX Corporation in 2023. Prior to the merger, UTC's major subsidiaries included Otis Elevator (now independent), Carrier Global (now independent), Pratt & Whitney, and Collins Aerospace. Today, Collins Aerospace (formerly UTC Aerospace Systems and Rockwell Collins) provides aviation connectivity and data exchange services through the ARINC Digital Exchange platform, including messaging, flight operations, and weather data APIs for commercial aviation.
examples:
- key_count: 2
  name: Arinc Messaging Cloud Layer Example
  slug: arinc-messaging-cloud-layer-example
- key_count: 13
  name: Arinc Messaging Flight Example
  slug: arinc-messaging-flight-example
- key_count: 2
  name: Arinc Messaging Flight List Example
  slug: arinc-messaging-flight-list-example
- key_count: 10
  name: Arinc Messaging Message Example
  slug: arinc-messaging-message-example
- key_count: 2
  name: Arinc Messaging Message List Example
  slug: arinc-messaging-message-list-example
- key_count: 6
  name: Arinc Messaging Send Message Request Example
  slug: arinc-messaging-send-message-request-example
- key_count: 3
  name: Arinc Messaging Send Message Response Example
  slug: arinc-messaging-send-message-response-example
- key_count: 8
  name: Arinc Messaging Weather Data Example
  slug: arinc-messaging-weather-data-example
features:
- description: Industry-standard aviation communications network connecting aircraft, airlines, airports, and ground operations worldwide.
  name: ARINC Global Network
- description: Aircraft Communications Addressing and Reporting System messaging for digital communications between aircraft and ground.
  name: ACARS Messaging
- description: Real-time Out, Off, On, In flight event tracking for operational efficiency and on-time performance monitoring.
  name: OOOI Flight Events
- description: METARs, TAFs, SIGMETs, PIREPs, and graphical weather services for flight operations and dispatch.
  name: Aviation Weather Data
- description: Flexible integration platform deployable on-premise, SaaS, or in customer cloud for managing aviation data exchange.
  name: ARINC Integrator Platform
- description: InteliSight, GlobalConnect, and FlightHub platforms for comprehensive connected aircraft and ground operations.
  name: Connected Aircraft Solutions
- description: AviNet Airport and GLOBALink network infrastructure for airport ground operations and avionics connectivity.
  name: Airport Network Connectivity
finops:
- has_sources: false
  method: generated
  name: United Technologies Finops
  primary_unit: request
  service_category: API
  slug: united-technologies-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/united-technologies.png
integrations:
- description: Collins Aerospace joined the Digital Alliance for Aviation powered by Airbus Skywise for predictive maintenance and health monitoring.
  name: Airbus Skywise
- description: ARINC flight operations data integrates with SAP IS-A for airline operations and financial management.
  name: SAP Aviation
- description: OOOI and flight status data integrates with Amadeus Altea CM for airline departure control and passenger services.
  name: Amadeus
- description: Complementary aviation communications network for shared messaging and airport data exchange services.
  name: SITA
json_schemas:
- name: CloudLayer
  property_count: 2
  slug: arinc-messaging-cloud-layer
- name: FlightList
  property_count: 2
  slug: arinc-messaging-flight-list
- name: Flight
  property_count: 13
  slug: arinc-messaging-flight
- name: MessageList
  property_count: 2
  slug: arinc-messaging-message-list
- name: Message
  property_count: 10
  slug: arinc-messaging-message
- name: SendMessageRequest
  property_count: 6
  slug: arinc-messaging-send-message-request
- name: SendMessageResponse
  property_count: 3
  slug: arinc-messaging-send-message-response
- name: WeatherData
  property_count: 8
  slug: arinc-messaging-weather-data
- name: WeatherData
  property_count: 8
  slug: united-technologies-weather-data
json_structures:
- name: Arinc Messaging Cloud Layer Structure
  property_count: 2
  slug: arinc-messaging-cloud-layer-structure
- name: Arinc Messaging Flight List Structure
  property_count: 2
  slug: arinc-messaging-flight-list-structure
- name: Arinc Messaging Flight Structure
  property_count: 13
  slug: arinc-messaging-flight-structure
- name: Arinc Messaging Message List Structure
  property_count: 2
  slug: arinc-messaging-message-list-structure
- name: Arinc Messaging Message Structure
  property_count: 10
  slug: arinc-messaging-message-structure
- name: Arinc Messaging Send Message Request Structure
  property_count: 6
  slug: arinc-messaging-send-message-request-structure
- name: Arinc Messaging Send Message Response Structure
  property_count: 3
  slug: arinc-messaging-send-message-response-structure
- name: Arinc Messaging Weather Data Structure
  property_count: 8
  slug: arinc-messaging-weather-data-structure
jsonld:
- class_count: 8
  name: United Technologies Arinc Messaging Context
  property_count: 32
  slug: united-technologies-arinc-messaging-context
layout: provider
modified: '2026-05-19'
name: United Technologies
nav: Providers
network: true
overview: 'United Technologies is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Flights API, Messages API, and Weather API. Tagged areas include Aerospace, Defense, Aviation, Manufacturing, and Connectivity.


  The United Technologies catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  United Technologies'' developer surface includes authentication, developer portal, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: United Technologies Plans Pricing
  plan_count: 3
  slug: united-technologies-plans-pricing
press:
- date: ''
  title: Raytheon and United Technologies Aerospace Businesses ...
  url: https://www.prnewswire.com/news-releases/raytheon-and-united-technologies-aerospace-businesses-to-combine-in-merger-of-equals-300864268.html
- date: ''
  title: United Technologies Press Release
  url: https://www.pressreleasepoint.com/united-technologies-0
- date: ''
  title: 'Press Release: Raytheon and UTC businesses to combine'
  url: https://runwaygirlnetwork.com/2019/06/press-release-raytheon-and-utc-businesses-to-combine/
- date: ''
  title: United Technologies Aerospace Businesses and Raytheon ...
  url: https://investors.rtx.com/static-files/0e5ad90b-0e03-4d32-96a3-6504e5d6310b
- date: ''
  title: United Technologies - Oak Ridge Leadership Computing Facility
  url: https://www.olcf.ornl.gov/tag/united-technologies/
random_paper: 18
rate_limits:
- limit_count: 5
  name: United Technologies Rate Limits
  slug: united-technologies-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: United Technologies — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: united-technologies-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: United Technologies API Rules
  rule_count: 31
  severity_counts:
    error: 13
    hint: 0
    info: 5
    warn: 13
  slug: united-technologies-spectral-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.77
  coverage:
    artifact_dirs: 20
    catalog_earned: 71.4
    catalog_earned_first_party: 0.0
    catalog_gap: 43.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 32.1
    developer_ergonomics: 33.7
    discoverability: 71.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/united-technologies/united-technologies-2026-06-20T200101.png
security:
- kind: authentication
  name: United Technologies Authentication
  slug: united-technologies-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: United Technologies Domain Security
  slug: united-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: united-technologies
tags:
- Aerospace
- Defense
- Aviation
- Manufacturing
- Connectivity
- Fortune 100
use_cases:
- description: Monitor real-time flight status, OOOI events, and aircraft communications for dispatch and operations center workflows.
  name: Airline Operations Control
- description: Automate gate assignments, crew notifications, and turnaround communications using ACARS uplink messaging.
  name: Ground Operations Automation
- description: Access METARs, TAFs, and SIGMETs for pre-flight weather briefings and in-flight weather monitoring.
  name: Flight Dispatch
- description: Receive ACARS maintenance messages and fault codes from aircraft for predictive maintenance workflows.
  name: Maintenance MRO Integration
- description: Send gate change and operational update messages to aircraft for cabin crew announcements.
  name: Passenger Service Messaging
- description: Integrate OOOI flight data into airport management systems for terminal planning and resource allocation.
  name: Airport Operations Management
website: https://www.rtx.com/collinsaerospace
---
