---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Mercedes-Benz Mercedes me Agentic Access
  operation_count: 39
  slug: mercedes-me-agentic-access
  summary_line: 39 operations · 1 acting
api_count: 4
apis:
- description: The Vehicle Status API delivers real-time vehicle state — doors, windows, deck lid, sunroof, tire pressure, and overall lock state — for a customer-consented Mercedes-Benz vehicle by VIN. Returns last
  name: Mercedes-Benz Vehicle Status API
  slug: mercedes-me-vehicle-status-api
- description: 'The Vehicle Lock Status API returns the current door-lock, deck-lid, and position-lock state of a Mercedes-Benz vehicle by VIN. Designed for parking, insurance, and security-monitoring use cases that '
  name: Mercedes-Benz Vehicle Lock Status API
  slug: mercedes-me-vehicle-lock-status-api
- description: The Fuel Status API exposes a Mercedes-Benz combustion vehicle's current tank level, remaining fuel range in km, and last-update timestamp by VIN. Targeted at fueling, fleet, and concierge integration
  name: Mercedes-Benz Fuel Status API
  slug: mercedes-me-fuel-status-api
- description: The Electric Vehicle Status API (currently at v3) provides charge state, state-of-charge percent, remaining electric range in km, charging-active flag, and time-to-full estimates for Mercedes-EQ and E
  name: Mercedes-Benz Electric Vehicle Status API
  slug: mercedes-me-electric-vehicle-status-api
- description: The Pay As You Drive 2.0 API supplies precise odometer readings and geographical position for a consented Mercedes-Benz vehicle, designed for usage-based insurance, mileage-based subscriptions, and PA
  name: Mercedes-Benz Pay As You Drive 2.0 API
  slug: mercedes-me-pay-as-you-drive-insurance-api
- description: The Mercedes-Benz Fleet API integrates vehicle data into fleet management systems without retrofit hardware. It splits into a REST Management API (add vehicles, activate/deactivate per-vehicle data pa
  name: Mercedes-Benz Fleet API
  slug: mercedes-benz-fleet-api
- baseURL: https://api.mercedes-benz.com/image/v1/vehicles
  baseurl_source: declared
  description: The Components API from Mercedes-Benz Mercedes me — 7 operation(s) for components.
  name: Mercedes-Benz Mercedes me Components API
  phrasing_intents:
  - id: imageComponentsGET
    intent: List all vehicle component images
    question: Where can I get the highest-res images of a car's engine, rims and trim?
  - id: imageComponentsEngineGET
    intent: Get a vehicle's engine image
    question: What does the engine of a specific car look like in a high-res image?
  - id: imageComponentsEquipmentsGET
    intent: Get a vehicle's equipment images
    question: Where can I see the equipment images of a car, like its wheels and trim?
  - id: imageComponentsPaintGET
    intent: Get a vehicle's paint images
    question: What colors are available for a car's paint?
  - id: imageComponentsRimGET
    intent: Get a vehicle's rim image
    question: What does a car's wheel rim look like in a high-res image?
  - id: imageComponentsTrimGET
    intent: Get a vehicle's trim image
    question: What does the trim of a car look like in a high-res image?
  - id: imageComponentsUpholsteryGET
    intent: Get a vehicle's upholstery images
    question: What do the interior seats of a car look like in a high-res image?
  phrasing_ops: 7
  slug: mercedes-me-components-api
- baseURL: https://api.mercedes-benz.com/configurator/v1
  baseurl_source: declared
  description: Select equipment and configure a car
  name: Mercedes-Benz Mercedes me Configurations API
  phrasing_intents:
  - id: modelConfigurationsGET
    intent: Get a car's initial configuration
    question: What does the factory configuration of a Mercedes-Benz model look like in my country?
  - id: modelConfigurationGET
    intent: Get a saved car configuration
    question: How do I retrieve a car configuration I saved earlier?
  - id: modelConfigurationAlternativesGET
    intent: See alternative configurations
    question: What would the car look like with different wheels or paint?
  - id: modelConfigurationSelectablesGET
    intent: List selectable components on a configuration
    question: Which wheels or paint colors can I choose for my saved config?
  phrasing_ops: 4
  slug: mercedes-me-configurations-api
- baseURL: https://api.mercedes-benz.com/dealer/v1
  baseurl_source: declared
  description: Resources that provide search functions for dealers (dealer, garage, retailer, etc.) based on given attributes.
  name: Mercedes-Benz Mercedes me Dealer search API
  phrasing_intents:
  - id: dealersGET
    intent: Find dealers near a location
    question: Which Mercedes-Benz dealers are near my current location?
  - id: dealerGET
    intent: Get one dealer's details
    question: What are the details of a specific dealer?
  phrasing_ops: 2
  slug: mercedes-me-dealer-search-api
- baseURL: https://api.mercedes-benz.com/remotediagnostic/v1
  baseurl_source: declared
  description: Remote Diagnostic Support service for view dtc snapshot List.
  name: Mercedes-Benz Mercedes me Diagnostic Trouble Code (DTC) Snapshots API
  phrasing_intents:
  - id: getDtcSnapshotReadoutsUsingPOST
    intent: Read a DTC snapshot readout
    question: How do I read the snapshot data for a specific diagnostic trouble code on a vehicle?
  phrasing_ops: 1
  slug: mercedes-me-diagnostic-trouble-code-dtc-snapshots-api
- baseURL: https://api.mercedes-benz.com/remotediagnostic/v1
  baseurl_source: declared
  description: Remote Diagnostic Support service for view dtc List.
  name: Mercedes-Benz Mercedes me Diagnostic Trouble Codes (DTC's) API
  phrasing_intents:
  - id: getDtcDataListByEcuUsingPOST
    intent: Read diagnostic trouble codes for a vehicle
    question: How do I read the trouble codes stored in my car's ECUs?
  phrasing_ops: 1
  slug: mercedes-me-diagnostic-trouble-codes-dtc-s-api
- baseURL: https://api.mercedes-benz.com/remotediagnostic/v1
  baseurl_source: declared
  description: Remote Diagnostic Support services for view ecu List.
  name: Mercedes-Benz Mercedes me Electronical Control Units (ECU's) API
  phrasing_intents:
  - id: getEcuDataListByVehicleIdUsingPOST
    intent: Read electronic control unit data for a vehicle
    question: How do I read the ECU readouts for a vehicle?
  phrasing_ops: 1
  slug: mercedes-me-electronical-control-units-ecu-s-api
- baseURL: https://api.mercedes-benz.com/configurator/v1
  baseurl_source: declared
  description: Get images for the vehicle configuration and its components
  name: Mercedes-Benz Mercedes me Images API
  phrasing_intents:
  - id: imageComponentsGET
    intent: Get all vehicle image components
    question: Where can I get high-res images of a car's engine, rims, trim and paint?
  - id: imageComponentsEngineGET
    intent: Get the engine image
    question: Can I get a close-up image of the engine in a configured car?
  - id: imageComponentsEquipmentsGET
    intent: Get images of all vehicle equipment
    question: Where are the images of every equipment on a configured car?
  - id: imageComponentsEquipmentsByCodeGET
    intent: Get an equipment image by component code
    question: Can I fetch just one equipment image by its component code?
  - id: imageComponentsPaintGET
    intent: Get the paint images
    question: Where are the images of a car's paint colours?
  - id: imageComponentsRimGET
    intent: Get the rim image
    question: Can I get a close-up of the wheels on a configured car?
  - id: imageComponentsTrimGET
    intent: Get the trim image
    question: Where are the images of a car's trim details?
  - id: imageComponentsUpholsteryGET
    intent: Get the upholstery images
    question: Where are the images of a car's interior upholstery?
  phrasing_ops: 9
  slug: mercedes-me-images-api
- baseURL: https://api.mercedes-benz.com/image/v1/vehicles
  baseurl_source: declared
  description: The Perspectives API from Mercedes-Benz Mercedes me — 1 operation(s) for perspectives.
  name: Mercedes-Benz Mercedes me Perspectives API
  phrasing_intents:
  - id: imageVehicleGET
    intent: Get vehicle images with a transparent background
    question: Can I get PNG images of a car with a transparent background?
  phrasing_ops: 1
  slug: mercedes-me-perspectives-api
- baseURL: https://api.mercedes-benz.com/configurator/v1
  baseurl_source: declared
  description: Provide static reference data about cars like markets, bodies, classes, etc.
  name: Mercedes-Benz Mercedes me References API
  phrasing_intents:
  - id: marketsGET
    intent: List all vehicle markets
    question: Which countries and languages can I configure vehicle options for?
  - id: marketGET
    intent: Get a vehicle market
    question: What details are available for one vehicle market?
  - id: bodiesGET
    intent: List vehicle body styles for a market
    question: What body styles are available for a vehicle class in a given market?
  - id: bodyGET
    intent: Get a vehicle body style
    question: What are the details of one vehicle body style?
  - id: classesGET
    intent: List vehicle classes for a market
    question: Which vehicle classes are available in a given market?
  - id: classGET
    intent: Get a vehicle class
    question: What are the details of one vehicle class?
  - id: modelsGET
    intent: List vehicle models for a market
    question: Which vehicle models are available in a given market?
  - id: modelGET
    intent: Get a vehicle model
    question: What are the details of one vehicle model?
  phrasing_ops: 10
  slug: mercedes-me-references-api
- baseURL: https://api.mercedes-benz.com/remotediagnostic/v1
  baseurl_source: declared
  description: Remote Diagnostic Support service for view all resources.
  name: Mercedes-Benz Mercedes me Resources API
  phrasing_intents:
  - id: getResourceReadoutsUsingPOST
    intent: Request a readout of a vehicle's resources
    question: How do I get a readout of the resources available on a vehicle?
  phrasing_ops: 1
  slug: mercedes-me-resources-api
- baseURL: https://api.mercedes-benz.com/configurator/v1
  baseurl_source: declared
  description: Store and load configurations with an onlinecode
  name: Mercedes-Benz Mercedes me Saved configurations API
  phrasing_intents:
  - id: onlineCodePOST
    intent: Save a car configuration to get an online code
    question: How do I save a Mercedes-Benz car configuration so it can be restored or shared later?
  - id: onlineCodeGET
    intent: Get a saved car configuration
    question: How do I retrieve a saved car configuration by its online code?
  phrasing_ops: 2
  slug: mercedes-me-saved-configurations-api
artifact_total: 54
asyncapis:
- description: ''
  name: Mercedes Me Fleet Event Catalog
  slug: mercedes-me-fleet-event-catalog
collections:
- collection_type: open
  name: Car Configurator Components API
  slug: open-mercedes-me-components-api
- collection_type: open
  name: Car Configurator Components Configurations API
  slug: open-mercedes-me-configurations-api
- collection_type: open
  name: Car Configurator
  slug: open-mercedes-me-configurator-api
- collection_type: open
  name: Dealer
  slug: open-mercedes-me-dealer-api
- collection_type: open
  name: Car Configurator Components Dealer search API
  slug: open-mercedes-me-dealer-search-api
- collection_type: open
  name: Car Configurator Components Diagnostic Trouble Code (DTC) Snapshots API
  slug: open-mercedes-me-diagnostic-trouble-code-dtc-snapshots-api
- collection_type: open
  name: Car Configurator Components Diagnostic Trouble Codes (DTC's) API
  slug: open-mercedes-me-diagnostic-trouble-codes-dtc-s-api
- collection_type: open
  name: Car Configurator Components Electronical Control Units (ECU's) API
  slug: open-mercedes-me-electronical-control-units-ecu-s-api
- collection_type: open
  name: Car Configurator Components Images API
  slug: open-mercedes-me-images-api
- collection_type: open
  name: Car Configurator Components Perspectives API
  slug: open-mercedes-me-perspectives-api
- collection_type: open
  name: Car Configurator Components References API
  slug: open-mercedes-me-references-api
- collection_type: open
  name: Remote Diagnostic Support
  slug: open-mercedes-me-remote-diagnostic-support-api
- collection_type: open
  name: Car Configurator Components Resources API
  slug: open-mercedes-me-resources-api
- collection_type: open
  name: Car Configurator Components Saved configurations API
  slug: open-mercedes-me-saved-configurations-api
- collection_type: open
  name: Vehicle Image
  slug: open-mercedes-me-vehicle-images-api
common:
- group: other
  href: https://artifacts.apis.io/mercedes-me/capabilities/mercedes-me-capability-edges.yml
  title: Mercedes-Benz Mercedes me Business Capability Map
  type: CapabilityMap
  url: capabilities/mercedes-me-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mercedes-me/agentic-access/mercedes-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mercedes-me-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mercedes-me/security/mercedes-me-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mercedes-me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mercedes-me/security/mercedes-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercedes-me-domain-security.yml
- group: start
  title: Mercedes-Benz /developers
  type: Portal
  url: https://developer.mercedes-benz.com/
- group: docs
  title: API Products Catalog
  type: Documentation
  url: https://developer.mercedes-benz.com/products
- group: build
  title: Mercedes-Benz SDKs
  type: SDKs
  url: https://developer.mercedes-benz.com/sdks
- group: build
  title: MBSDK Mobile - Android
  type: SDKs
  url: https://github.com/mercedes-benz/MBSDK-Mobile-Android
- group: build
  title: MBSDK Mobile - iOS
  type: SDKs
  url: https://github.com/mercedes-benz/MBSDK-Mobile-iOS
- group: build
  title: MBSDK Community Support (Archived)
  type: SDKs
  url: https://github.com/mercedes-benz/MBSDK-community-support
- group: build
  title: Kafka Integration Samples (Fleet API)
  type: SDKs
  url: https://github.com/mercedes-benz/kafka-integration-samples
- group: build
  title: Mercedes-Benz Group GitHub
  type: GitHub
  url: https://github.com/mercedes-benz
- group: build
  title: Mercedes-Benz FOSS Landing
  type: GitHub
  url: https://github.com/mercedes-benz/foss
- group: build
  title: Mercedes-Benz FOSS Manifesto
  type: GitHub
  url: https://github.com/mercedes-benz/mercedes-benz-foss-manifesto
- group: build
  title: Mercedes-Benz Postman Workspace
  type: Postman
  url: https://www.postman.com/mbdevelopers/mercedes-benz/overview
- group: other
  title: Mercedes-Benz Connectivity Services
  type: Connectivity
  url: https://connectivity.mercedes-benz.com/
- group: company
  title: Mercedes-Benz AG on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/mercedes-benz-ag/
- group: company
  title: '@MercedesBenz on Twitter'
  type: Twitter
  url: https://twitter.com/MercedesBenz
- group: other
  title: Mercedes me App (US)
  type: ConsumerApp
  url: https://www.mbusa.com/en/mercedes-benz-app
- group: other
  title: Mercedes pay (in-car payments)
  type: Payments
  url: https://group.mercedes-benz.com/innovations/digitalisation/connectivity/mercedes-pay.html
- group: other
  title: Mercedes-Benz Mobility Payment Services
  type: Payments
  url: https://www.mercedes-benz-mobility.com/en/what-we-do/payment-services/
- group: design
  href: https://artifacts.apis.io/mercedes-me/vocabulary/mercedes-me-vocabulary.yml
  title: Mercedes me Vocabulary
  type: Vocabulary
  url: vocabulary/mercedes-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mercedes-me/rules/mercedes-me-rules.yml
  title: Mercedes me Spectral Ruleset
  type: SpectralRules
  url: rules/mercedes-me-rules.yml
- group: commercial
  href: https://artifacts.apis.io/mercedes-me/plans/mercedes-me-plans-pricing.yml
  title: Mercedes me Plans & Pricing
  type: Plans
  url: plans/mercedes-me-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mercedes-me/rate-limits/mercedes-me-rate-limits.yml
  title: Mercedes me Rate Limits
  type: RateLimits
  url: rate-limits/mercedes-me-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mercedes-me/finops/mercedes-me-finops.yml
  title: Mercedes me FinOps Alignment
  type: FinOps
  url: finops/mercedes-me-finops.yml
- group: agent
  href: https://artifacts.apis.io/mercedes-me/well-known/mercedes-me-well-known.yml
  title: Well-Known Document Probe
  type: WellKnown
  url: well-known/mercedes-me-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mercedes-me/authentication/mercedes-me-authentication.yml
  title: Authentication Profile
  type: Authentication
  url: authentication/mercedes-me-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mercedes-me/scopes/mercedes-me-scopes.yml
  title: OAuth Scopes (probed from the Mercedes-Benz identity provider)
  type: OAuthScopes
  url: scopes/mercedes-me-scopes.yml
- group: auth
  href: https://artifacts.apis.io/mercedes-me/security/mercedes-me-vulnerability-disclosure.yml
  title: Vulnerability Disclosure Programme
  type: Security
  url: security/mercedes-me-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/mercedes-me/conventions/mercedes-me-conventions.yml
  title: Runtime Conventions and Reversibility
  type: Conventions
  url: conventions/mercedes-me-conventions.yml
- group: design
  href: https://artifacts.apis.io/mercedes-me/errors/mercedes-me-problem-types.yml
  title: Error Catalogue
  type: ErrorCatalog
  url: errors/mercedes-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mercedes-me/lifecycle/mercedes-me-lifecycle.yml
  title: Versioning and Lifecycle
  type: Lifecycle
  url: lifecycle/mercedes-me-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mercedes-me/conformance/mercedes-me-conformance.yml
  title: Standards Conformance
  type: Conformance
  url: conformance/mercedes-me-conformance.yml
- group: design
  href: https://artifacts.apis.io/mercedes-me/data-model/mercedes-me-data-model.yml
  title: Data Model
  type: DataModel
  url: data-model/mercedes-me-data-model.yml
- group: start
  href: https://artifacts.apis.io/mercedes-me/sandbox/mercedes-me-sandbox.yml
  title: Sandbox (tryout base paths)
  type: Sandbox
  url: sandbox/mercedes-me-sandbox.yml
- group: build
  href: https://artifacts.apis.io/mercedes-me/packages/mercedes-me-packages.yml
  title: Client Library Inventory
  type: Packages
  url: packages/mercedes-me-packages.yml
- group: build
  href: https://artifacts.apis.io/mercedes-me/packages/mercedes-me-packages.yml
  title: First-party SDK inventory (all twelve MBSDK repositories archived since 2021)
  type: SDKs
  url: packages/mercedes-me-packages.yml
- group: agent
  href: https://artifacts.apis.io/mercedes-me/skills/_index.yml
  title: Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mercedes-me/llms/mercedes-me-llms.txt
  title: llms.txt (generated by API Evangelist)
  type: LLMsTxt
  url: llms/mercedes-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/mercedes-me/mcp/mercedes-me-mcp.yml
  title: MCP Tool Candidate (Mercedes-Benz ships no MCP server)
  type: MCPCandidate
  url: mcp/mercedes-me-mcp.yml
- group: other
  href: https://artifacts.apis.io/mercedes-me/asyncapi/mercedes-me-fleet-event-catalog.yml
  title: Fleet API Kafka Event Surface (no AsyncAPI published)
  type: EventCatalog
  url: asyncapi/mercedes-me-fleet-event-catalog.yml
created: '2025-05-25'
description: 'Mercedes-Benz operates one of the few genuinely public OEM API platforms. Its /developers portal at developer.mercedes-benz.com sells connected-vehicle data as individually-subscribable products — Vehicle Status, Vehicle Lock Status, Fuel Status, Electric Vehicle Status and Pay As You Drive — each gated by its own OAuth 2.0 scope and each requiring the vehicle owner''s explicit per-signal consent, granted through the Mercedes-Benz identity provider at id.mercedes-benz.com. Alongside them sit four content and service APIs with published Swagger 2.0 contracts: the Car Configurator, the Dealer API, the Vehicle Images API and Remote Diagnostic Support. Mercedes-Benz Connectivity Services GmbH sells the Fleet API separately, pairing a REST management surface with a managed Apache Kafka push channel that streams nineteen activatable telemetry packages plus five remote-command packages, including remote door lock and unlock. Every API is versioned by URI path and shipped with a *_tryout
  sandbox base path on the same host.'
examples:
- key_count: 2
  name: Mercedes-Benz Mercedes me Create Dtc Readout Example
  slug: mercedes-me-create-dtc-readout-example
- key_count: 2
  name: Mercedes-Benz Mercedes me List Dealers Example
  slug: mercedes-me-list-dealers-example
- key_count: 2
  name: Mercedes-Benz Mercedes me List Markets Example
  slug: mercedes-me-list-markets-example
finops:
- has_sources: true
  method: derived
  name: Mercedes-Benz Mercedes me Finops
  primary_unit: ''
  service_category: ''
  slug: mercedes-me-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mercedes-me.png
json_schemas:
- name: Mercedes-Benz DTC Readout
  property_count: 7
  slug: mercedes-me-dtc-readout
- name: Mercedes-Benz Vehicle Configuration
  property_count: 10
  slug: mercedes-me-vehicle-configuration
json_structures:
- name: Mercedes-Benz Mercedes me Vehicle Configuration Structure
  property_count: 0
  slug: mercedes-me-vehicle-configuration-structure
jsonld:
- class_count: 23
  name: Mercedes Me Context
  property_count: 32
  slug: mercedes-me-context
layout: provider
modified: '2026-08-26'
name: Mercedes-Benz Mercedes me
nav: Providers
network: true
overview: 'Mercedes-Benz Mercedes me publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Components API, Configurations API, Dealer search API, and 14 more. Tagged areas include Automotive, Connected Vehicles, Daimler, Fleet Management, and Mercedes me.


  The Mercedes-Benz Mercedes me catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Mercedes-Benz Mercedes me''s developer surface includes developer portal, documentation, GitHub presence, authentication, sandbox, and 37 more developer resources.'
plans:
- name: Mercedes-Benz Mercedes me Plans Pricing
  plan_count: 4
  slug: mercedes-me-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Mercedes-Benz Mercedes me Rate Limits
  slug: mercedes-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mercedes-Benz Mercedes me — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mercedes-me-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Mercedes-Benz Mercedes me API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: mercedes-me-rules
scopes:
- name: Mercedes-Benz Mercedes me Scopes
  scope_count: 38
  slug: mercedes-me-scopes
  summary_line: 38 scopes
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.76
  coverage:
    artifact_dirs: 36
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 45.5
    contract_quality: 66.5
    developer_ergonomics: 57.6
    discoverability: 62.5
    operational_transparency: 14.3
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mercedes-me/mercedes-me-2026-06-20T185206.png
security:
- kind: authentication
  name: Mercedes-Benz Mercedes me Authentication
  slug: mercedes-me-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Mercedes-Benz Mercedes me Domain Security
  slug: mercedes-me-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mercedes-Benz Mercedes me Vulnerability Disclosure
  slug: mercedes-me-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: mercedes-me-configure-and-save-vehicle
  slug: mercedes-me-configure-and-save-vehicle
  url: https://artifacts.apis.io/mercedes-me/skills/mercedes-me-configure-and-save-vehicle.md
- name: mercedes-me-find-dealer
  slug: mercedes-me-find-dealer
  url: https://artifacts.apis.io/mercedes-me/skills/mercedes-me-find-dealer.md
- name: mercedes-me-remote-diagnostic-readout
  slug: mercedes-me-remote-diagnostic-readout
  url: https://artifacts.apis.io/mercedes-me/skills/mercedes-me-remote-diagnostic-readout.md
- name: mercedes-me-render-vehicle-imagery
  slug: mercedes-me-render-vehicle-imagery
  url: https://artifacts.apis.io/mercedes-me/skills/mercedes-me-render-vehicle-imagery.md
slug: mercedes-me
tags:
- Automotive
- Connected Vehicles
- Daimler
- Fleet Management
- Mercedes me
- Mercedes-Benz
- OEM
- Telematics
- Vehicle Data
website: https://developer.mercedes-benz.com/
---
