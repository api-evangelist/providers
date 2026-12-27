---
access_model:
  confidence: high
  gated: partner
  gated_source:
  - x-api-posture
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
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
    error_semantics: false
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
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Ryder System Agentic Access
  operation_count: 20
  slug: ryder-system-agentic-access
  summary_line: 20 operations · 8 acting
api_count: 3
apis:
- description: The Ryder Last Mile API handles last-mile delivery operations, enabling integration with Ryder's last-mile delivery network for e-commerce fulfillment and parcel delivery management.
  name: Ryder Last Mile API
  slug: last-mile-api
- description: The Ryder 3PA Load Tracking API provides third-party logistics load tracking functionality, enabling visibility into load status and location throughout the shipment lifecycle.
  name: Ryder 3PA Load Tracking API
  slug: 3pa-load-tracking-api
- baseURL: https://api.ryder.com/rcsc/events/v1
  baseurl_source: contract
  description: Document upload to RyderShare
  name: Ryder System Documents API
  phrasing_intents:
  - id: uploadDocument
    intent: Upload a load document to RyderShare
    question: How do I upload a Bill of Lading to RyderShare for a load?
  phrasing_ops: 1
  slug: ryder-system-documents-api
- baseURL: https://developer.ryder.com/fms/apis
  baseurl_source: declared
  description: Fleet vehicle information and specifications
  name: Ryder System Fleet API
  phrasing_intents:
  - id: listFleetVehicles
    intent: List fleet vehicles
    question: Which vehicles are in my Ryder fleet?
  - id: getVehicle
    intent: Get a fleet vehicle's details
    question: What are the specifications of a particular vehicle?
  phrasing_ops: 2
  slug: ryder-system-fleet-api
- baseURL: https://developer.ryder.com/fms/apis
  baseurl_source: declared
  description: Invoice details and payment status
  name: Ryder System Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List fleet invoices
    question: What invoices have been issued for my fleet?
  phrasing_ops: 1
  slug: ryder-system-invoices-api
- baseURL: https://api.ryder.com/rcsc/events/v1
  baseurl_source: contract
  description: Load tender and event management
  name: Ryder System Load Events API
  phrasing_intents:
  - id: listLoads
    intent: List load tenders assigned to me
    question: Which load tenders has Ryder assigned to my carrier?
  - id: getLoad
    intent: Get details of one load tender
    question: What are the details of a specific load tender?
  - id: acceptLoad
    intent: Accept a load tender
    question: How do I accept a load tender Ryder sent me?
  - id: declineLoad
    intent: Decline a load tender
    question: How do I turn down a load tender from Ryder?
  - id: createLoadEvent
    intent: Submit a load event update
    question: How do I report a pickup or delivery for a load?
  phrasing_ops: 5
  slug: ryder-system-load-events-api
- baseURL: https://api.ryder.com/tmshipment/v1
  baseurl_source: contract
  description: Load management within shipments
  name: Ryder System Loads API
  phrasing_intents:
  - id: listLoads
    intent: List loads on shipments
    question: Which loads are on a particular shipment?
  - id: getLoad
    intent: Get a load
    question: What details are on a specific load?
  phrasing_ops: 2
  slug: ryder-system-loads-api
- baseURL: https://developer.ryder.com/fms/apis
  baseurl_source: declared
  description: Location information and service details
  name: Ryder System Locations API
  phrasing_intents:
  - id: listLocations
    intent: List Ryder locations
    question: What addresses and business hours do Ryder locations have?
  phrasing_ops: 1
  slug: ryder-system-locations-api
- baseURL: https://developer.ryder.com/fms/apis
  baseurl_source: declared
  description: Historical maintenance records
  name: Ryder System Service History API
  phrasing_intents:
  - id: getServiceHistory
    intent: Get a vehicle's service history
    question: What maintenance has been done on a specific vehicle?
  phrasing_ops: 1
  slug: ryder-system-service-history-api
- baseURL: https://api.ryder.com/tmshipment/v1
  baseurl_source: contract
  description: Shipment confirmation operations
  name: Ryder System Ship Confirmation API
  phrasing_intents:
  - id: confirmShipment
    intent: Confirm a shipment was shipped
    question: How do I tell Ryder the goods for a shipment were actually shipped?
  phrasing_ops: 1
  slug: ryder-system-ship-confirmation-api
- baseURL: https://api.ryder.com/tmshipment/v1
  baseurl_source: contract
  description: Shipment status and tracking
  name: Ryder System Ship Status API
  phrasing_intents:
  - id: getShipmentStatus
    intent: Get a shipment's tracking status
    question: Where is my shipment right now?
  phrasing_ops: 1
  slug: ryder-system-ship-status-api
- baseURL: https://api.ryder.com/tmshipment/v1
  baseurl_source: contract
  description: Shipment management operations
  name: Ryder System Shipments API
  phrasing_intents:
  - id: listShipments
    intent: List shipments
    question: What shipments are in progress right now?
  - id: createShipment
    intent: Create a shipment
    question: How do I submit a new freight shipment with its origin and destination?
  - id: getShipment
    intent: Get a shipment
    question: What are the details of one shipment?
  - id: updateShipment
    intent: Update a shipment
    question: Can I change a shipment's requested delivery date?
  phrasing_ops: 4
  slug: ryder-system-shipments-api
- baseURL: https://api.ryder.com/rcsc/events/v1
  baseurl_source: contract
  description: Vehicle and shipment location tracking
  name: Ryder System Tracking API
  phrasing_intents:
  - id: submitLocationUpdate
    intent: Report a vehicle's location
    question: How do I send a real-time location update for a load?
  phrasing_ops: 1
  slug: ryder-system-tracking-api
artifact_total: 48
collections:
- collection_type: open
  name: Ryder Carrier API
  slug: open-ryder-carrier-api
- collection_type: open
  name: Ryder Fleet Management API
  slug: open-ryder-fleet-management-api
- collection_type: open
  name: Ryder Carrier Documents API
  slug: open-ryder-system-documents-api
- collection_type: open
  name: Ryder Carrier Documents Fleet API
  slug: open-ryder-system-fleet-api
- collection_type: open
  name: Ryder Carrier Documents Invoices API
  slug: open-ryder-system-invoices-api
- collection_type: open
  name: Ryder Carrier Documents Load Events API
  slug: open-ryder-system-load-events-api
- collection_type: open
  name: Ryder Carrier Documents Loads API
  slug: open-ryder-system-loads-api
- collection_type: open
  name: Ryder Carrier Documents Locations API
  slug: open-ryder-system-locations-api
- collection_type: open
  name: Ryder Carrier Documents Service History API
  slug: open-ryder-system-service-history-api
- collection_type: open
  name: Ryder Carrier Documents Ship Confirmation API
  slug: open-ryder-system-ship-confirmation-api
- collection_type: open
  name: Ryder Carrier Documents Ship Status API
  slug: open-ryder-system-ship-status-api
- collection_type: open
  name: Ryder Carrier Documents Shipments API
  slug: open-ryder-system-shipments-api
- collection_type: open
  name: Ryder Carrier Documents Tracking API
  slug: open-ryder-system-tracking-api
- collection_type: open
  name: Ryder TM Shipment Management API
  slug: open-ryder-tm-shipment-api
common:
- group: commercial
  href: https://artifacts.apis.io/ryder-system/plans/ryder-system-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ryder-system-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ryder-system/rate-limits/ryder-system-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ryder-system-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ryder-system/finops/ryder-system-finops.yml
  title: ''
  type: FinOps
  url: finops/ryder-system-finops.yml
- group: other
  href: https://artifacts.apis.io/ryder-system/capabilities/ryder-system-capability-edges.yml
  title: Ryder System Business Capability Map
  type: CapabilityMap
  url: capabilities/ryder-system-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ryder-system/agentic-access/ryder-system-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ryder-system-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ryder-system/security/ryder-system-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ryder-system-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ryder-system/authentication/ryder-system-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ryder-system-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ryder-system/scopes/ryder-system-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ryder-system-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://ryder.com/en-us/api/rssfeed/showrssfeed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ryder
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ryder-system-inc
- group: company
  title: ''
  type: Website
  url: https://www.ryder.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ryder.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ryder.com/fms/overview
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/ryder-system/refs/heads/main/vocabulary/ryder-system-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/ryder-system/refs/heads/main/json-ld/ryder-system-context.jsonld
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/ryder-system/refs/heads/main/rules/ryder-spectral-rules.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ryder-system/refs/heads/main/json-schema/ryder-vehicle-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ryder-system/refs/heads/main/json-schema/ryder-shipment-schema.json
created: '2026-03-21'
description: Ryder System, Inc. is a leading provider of supply chain, dedicated transportation, and fleet management solutions. Ryder operates a developer portal offering REST APIs for fleet management and supply chain operations, enabling customers to integrate Ryder services into their business systems. The Fleet Management APIs support customers who lease, rent, and maintain vehicles, while the Supply Chain Solutions APIs support carrier management, load tracking, shipment management, and last-mile delivery operations.
examples:
- key_count: 2
  name: Ryder Create Shipment Example
  slug: ryder-create-shipment-example
- key_count: 2
  name: Ryder Get Service History Example
  slug: ryder-get-service-history-example
- key_count: 2
  name: Ryder List Fleet Vehicles Example
  slug: ryder-list-fleet-vehicles-example
features:
- 'Ryder System: API access via partner / B2B contracts only'
- No public API pricing published — contact enterprise sales
- Ryder fleet management and logistics APIs offered to commercial clients via Ryder Connect.
finops:
- has_sources: true
  method: generated
  name: Ryder System Finops
  primary_unit: ''
  service_category: Logistics / Fleet Management
  slug: ryder-system-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ryder-system.png
json_schemas:
- name: Ryder Shipment
  property_count: 12
  slug: ryder-shipment
- name: Ryder Vehicle
  property_count: 7
  slug: ryder-vehicle
json_structures:
- name: Ryder Shipment Structure
  property_count: 0
  slug: ryder-shipment-structure
- name: Ryder Vehicle Structure
  property_count: 0
  slug: ryder-vehicle-structure
jsonld:
- class_count: 0
  name: Ryder System Context
  property_count: 29
  slug: ryder-system-context
layout: provider
modified: '2026-05-19'
name: Ryder System
nav: Providers
network: true
overview: 'Ryder System publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Documents API, Fleet API, Invoices API, and 10 more. Tagged areas include Fleet Management, Logistics, Supply Chain, Transportation, and Trucking.


  The Ryder System catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Ryder System''s developer surface includes authentication, engineering blog, documentation, and 16 more developer resources.'
plans:
- name: Ryder System Plans Pricing
  plan_count: 1
  slug: ryder-system-plans-pricing
press:
- date: ''
  title: Ryder Establishes Silicon Valley-Based Technology Lab ...
  url: https://newsroom.ryder.com/news/news-details/2023/Ryder-Establishes-Silicon-Valley-Based-Technology-Lab-Led-by-Founders-of-Start-Up-Baton/default.aspx
- date: ''
  title: Ryder Silicon Valley Lab Developing AI-Driven Logistics ...
  url: https://www.truckinginfo.com/news/ryder-establishes-silicon-valley-transportation-technology-lab
- date: ''
  title: Ryder names Richard Mohr as the new chief technology ...
  url: https://www.facebook.com/RyderSystemInc/posts/ryder-names-richard-mohr-as-the-new-chief-technology-officer-for-fleet-managemen/2530603403640485/
- date: ''
  title: Ryder System, Inc. - News
  url: https://newsroom.ryder.com/news/default.aspx
- date: ''
  title: Ryder and Terminal Digitize Yard; Achieve 99% Accuracy ...
  url: https://www.businesswire.com/news/home/20240821139395/en/Ryder-and-Terminal-Digitize-Yard-Achieve-99-Accuracy-with-AI-Computer-Vision
random_paper: 32
rate_limits:
- limit_count: 1
  name: Ryder System Rate Limits
  slug: ryder-system-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Ryder System — ryder rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 3
  slug: ryder-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ryder System — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ryder-system-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Ryder System API Rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 6
  slug: ryder-system-spectral-rules
scopes:
- name: Ryder System Scopes
  scope_count: 1
  slug: ryder-system-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.22
  coverage:
    artifact_dirs: 25
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 61.9
    developer_ergonomics: 44.2
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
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
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ryder-system/ryder-system-2026-06-20T193310.png
security:
- kind: authentication
  name: Ryder System Authentication
  slug: ryder-system-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Ryder System Domain Security
  slug: ryder-system-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ryder-system
tags:
- Fleet Management
- Logistics
- Supply Chain
- Transportation
- Trucking
- Fortune 500
website: https://www.ryder.com
---
