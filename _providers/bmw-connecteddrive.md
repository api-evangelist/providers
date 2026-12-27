---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: BMW ConnectedDrive Agentic Access
  operation_count: 11
  slug: bmw-connecteddrive-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- description: The BMW CarData Streaming API delivers near-real-time vehicle telematics over MQTT 3.1.1 with TLS. Clients connect to `customer.streaming-cardata.bmwgroup.com` on port 9000, authenticate with their GC
  name: BMW CarData Streaming API
  slug: bmw-cardata-streaming-api
- description: The third-party variant of BMW CarData targets independent service providers — repair shops, charging operators, fleet platforms, insurance, and aftermarket integrators — who consume vehicle data on b
  name: BMW CarData Third-Party API
  slug: bmw-cardata-thirdparty-api
- baseURL: https://api-cardata.bmwgroup.com
  baseurl_source: declared
  description: Management of containers
  name: BMW ConnectedDrive Containers API
  slug: bmw-connecteddrive-containers-api
- baseURL: https://api-cardata.bmwgroup.com
  baseurl_source: declared
  description: Access vehicle data and information
  name: BMW ConnectedDrive Vehicles API
  slug: bmw-connecteddrive-vehicles-api
artifact_total: 34
collections:
- collection_type: open
  name: CARDATA API
  slug: open-bmw-cardata-customer-api
- collection_type: open
  name: CARDATA Containers API
  slug: open-bmw-connecteddrive-containers-api
- collection_type: open
  name: CARDATA Containers Vehicles API
  slug: open-bmw-connecteddrive-vehicles-api
common:
- group: commercial
  href: https://artifacts.apis.io/bmw-connecteddrive/plans/bmw-connecteddrive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bmw-connecteddrive-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bmwgroup.com/de/general/Security.html
- group: auth
  href: https://artifacts.apis.io/bmw-connecteddrive/security/bmw-connecteddrive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bmw-connecteddrive-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/bmw-connecteddrive/rules/bmw-connecteddrive-rules.yml
  title: ''
  type: Spectral
  url: rules/bmw-connecteddrive-rules.yml
- group: design
  href: https://artifacts.apis.io/bmw-connecteddrive/json-ld/bmw-connecteddrive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bmw-connecteddrive-context.jsonld
- group: design
  href: https://artifacts.apis.io/bmw-connecteddrive/vocabulary/bmw-connecteddrive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bmw-connecteddrive-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bmw-connecteddrive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bmw-connecteddrive/data-model/bmw-connecteddrive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bmw-connecteddrive-data-model.yml
- group: design
  href: https://artifacts.apis.io/bmw-connecteddrive/errors/bmw-connecteddrive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bmw-connecteddrive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bmw-connecteddrive/conformance/bmw-connecteddrive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bmw-connecteddrive-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bmw-connecteddrive/well-known/bmw-connecteddrive-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bmw-connecteddrive-security.txt
- group: agent
  href: https://artifacts.apis.io/bmw-connecteddrive/well-known/bmw-connecteddrive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bmw-connecteddrive-well-known.yml
- group: other
  href: https://artifacts.apis.io/bmw-connecteddrive/hosts/bmw-connecteddrive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bmw-connecteddrive-hosts.yml
- group: other
  href: https://artifacts.apis.io/bmw-connecteddrive/vendors/bmw-connecteddrive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bmw-connecteddrive-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.bmwgroup.com/
- group: other
  href: https://artifacts.apis.io/bmw-connecteddrive/capabilities/bmw-connecteddrive-capability-edges.yml
  title: BMW ConnectedDrive Business Capability Map
  type: CapabilityMap
  url: capabilities/bmw-connecteddrive-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bmw-connecteddrive/agentic-access/bmw-connecteddrive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bmw-connecteddrive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bmw-connecteddrive/security/bmw-connecteddrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bmw-connecteddrive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bmw-connecteddrive/authentication/bmw-connecteddrive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bmw-connecteddrive-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bmw.com
- group: start
  title: ''
  type: Portal
  url: https://www.bmwgroup.com
- group: start
  title: BMW Open Data Platform / CarData
  type: Portal
  url: https://bmw-cardata.bmwgroup.com/
- group: docs
  title: CarData Customer API Documentation
  type: Documentation
  url: https://bmw-cardata.bmwgroup.com/customer/public/api-documentation
- group: docs
  title: CarData Customer API Specification (Swagger UI)
  type: Documentation
  url: https://bmw-cardata.bmwgroup.com/customer/public/api-specification
- group: docs
  title: CarData Third-Party API Documentation
  type: Documentation
  url: https://bmw-cardata.bmwgroup.com/thirdparty/public/car-data/technical-configuration/api-documentation
- group: docs
  title: CarData Third-Party API Specification
  type: Documentation
  url: https://bmw-cardata.bmwgroup.com/thirdparty/public/car-data/technical-configuration/api-specification
- group: docs
  title: Repair and Maintenance API Documentation
  type: Documentation
  url: https://bmw-cardata.bmwgroup.com/thirdparty/public/repair-and-maintenance/technical-configuration/api-documentation
- group: start
  title: CarData Customer Portal
  type: Signup
  url: https://bmw-cardata.bmwgroup.com/customer
- group: start
  title: CarData Third-Party Portal
  type: Signup
  url: https://bmw-cardata.bmwgroup.com/thirdparty
- group: company
  title: ''
  type: Blog
  url: https://www.press.bmwgroup.com/global/rss
- group: auth
  title: BMW ID / GCDM OAuth (Device Code Flow)
  type: Authentication
  url: https://customer.bmwgroup.com/oneid/login
- group: other
  title: BMW ConnectedDrive overview
  type: ConnectedDrive
  url: https://www.bmw.com/en/explore-bmw/connected-drive.html
- group: other
  title: My BMW App
  type: MyBMW
  url: https://www.bmw.com/en/footer/my-bmw-app.html
- group: build
  title: BMW Car IT GitHub (joynr, ramses, MoCOCrW, python-dlt)
  type: GitHubOrganization
  url: https://github.com/bmwcarit
- group: build
  title: BMW Group GitHub
  type: GitHubOrganization
  url: https://github.com/bmwgroup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bmw.com/en/footer/metanavigation/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bmw.com/en/footer/metanavigation/legal-notice-pool/legal-notice.html
- group: company
  title: ''
  type: Press
  url: https://www.press.bmwgroup.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.bmwgroup.com/en/news.html
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/BMWGroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bmw-group
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@BMWGroup
coverage:
  checked: '2026-12-07'
  detail: Documentation pages return HTML with JavaScript rendering and no downloadable OpenAPI spec.
  evidence:
  - status: 200
    url: https://bmw-cardata.bmwgroup.com/customer/public/api-specification
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-25'
description: BMW ConnectedDrive is BMW Group's umbrella for connected vehicle services spanning navigation, remote services, intelligent emergency call, ConnectedDrive Store add-ons, and the My BMW app. Programmatic access for customers, third-party developers, and the repair-and-maintenance ecosystem is consolidated under the BMW Open Data Platform / BMW CarData. CarData exposes an OAuth 2.0 Device Code Flow protected REST API at api-cardata.bmwgroup.com for retrieving static vehicle metadata (basicData), telematics, charging history, smart maintenance tyre diagnosis, location-based charging settings, vehicle images, and managing data "containers" that scope which telematics descriptors a client is authorized to read. A companion MQTT 3.1.1 streaming service at customer.streaming-cardata.bmwgroup.com:9000 (TLS) pushes live container data on the per-VIN topic `{gcid}/{vin}`. CarData is the EU regulatory successor to the legacy BMW ConnectedDrive REST endpoints used by the My BMW app and
  is the canonical surface for third-party automotive integrations, including independent repair, fleet, charging, and home-automation use cases.
features:
- OAuth 2.0 Device Code Flow against GCDM for customer consent
- Scoped client subscriptions — `cardata:api:read` and `cardata:streaming:read`
- CarData "containers" let customers scope which telematics descriptors flow to each client
- REST endpoints for basic data, telematic data, charging history, smart maintenance tyre diagnosis, location-based charging settings, vehicle images, and vehicle mappings
- MQTT 3.1.1 streaming over TLS for near-real-time per-VIN telematics on topic `{gcid}/{vin}`
- GCID-based identity model for both REST bearer tokens and MQTT credentials
- One-hour ID tokens with refresh-token rotation
- Third-party developer track aligned with EU Data Act / right-to-repair
- Separate Repair & Maintenance API track for independent workshops
- Companion BMW Car IT open-source stack (joynr, ramses, MoCOCrW, python-dlt) underpinning connected-vehicle middleware
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bmw-connecteddrive.png
json_schemas:
- name: ChargingHistoryResponseDto
  property_count: 2
  slug: bmw-connecteddrive-charging-history-response-dto
- name: ContainerDetailsDto
  property_count: 6
  slug: bmw-connecteddrive-container-details-dto
- name: ContainerListDto
  property_count: 1
  slug: bmw-connecteddrive-container-list-dto
- name: CreateContainerRequest
  property_count: 3
  slug: bmw-connecteddrive-create-container-request
- name: ExVeTelematicDataResponseDto
  property_count: 1
  slug: bmw-connecteddrive-ex-ve-telematic-data-response-dto
- name: LocationBasedChargingSettingsDto
  property_count: 2
  slug: bmw-connecteddrive-location-based-charging-settings-dto
- name: SmartMaintenanceTyreDiagnosisDto
  property_count: 2
  slug: bmw-connecteddrive-smart-maintenance-tyre-diagnosis-dto
- name: VehicleDto
  property_count: 25
  slug: bmw-connecteddrive-vehicle-dto
- name: VehicleMappingDto
  property_count: 3
  slug: bmw-connecteddrive-vehicle-mapping-dto
jsonld:
- class_count: 36
  name: Bmw Connecteddrive Context
  property_count: 129
  slug: bmw-connecteddrive-context
layout: provider
modified: '2026-05-25'
name: BMW ConnectedDrive
nav: Providers
network: true
overview: 'BMW ConnectedDrive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Containers API, Vehicles API, and 2 more. Tagged areas include Automotive, Connected Vehicles, Telematics, Vehicle Data, and Car Data.


  The BMW ConnectedDrive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BMW ConnectedDrive''s developer surface includes authentication, developer portal, documentation, signup flow, engineering blog, YouTube channel, and 36 more developer resources.'
plans:
- name: BMW ConnectedDrive Plans Pricing
  plan_count: 5
  slug: bmw-connecteddrive-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: BMW ConnectedDrive API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: bmw-connecteddrive-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.98
  coverage:
    artifact_dirs: 29
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 68.3
    developer_ergonomics: 32.0
    discoverability: 69.6
    operational_transparency: 14.3
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bmw-connecteddrive/bmw-connecteddrive-2026-06-20T173542.png
security:
- kind: authentication
  name: BMW ConnectedDrive Authentication
  slug: bmw-connecteddrive-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BMW ConnectedDrive Domain Security
  slug: bmw-connecteddrive-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: BMW ConnectedDrive Vulnerability Disclosure
  slug: bmw-connecteddrive-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: bmw-connecteddrive-manage-container-lifecycle
  slug: bmw-connecteddrive-manage-container-lifecycle
  url: https://artifacts.apis.io/bmw-connecteddrive/skills/bmw-connecteddrive-manage-container-lifecycle.md
slug: bmw-connecteddrive
tags:
- Automotive
- Connected Vehicles
- Telematics
- Vehicle Data
- Car Data
- Connected Drive
- Electric Vehicles
- Charging
- MQTT
- Streaming
- OAuth
- Device Code Flow
- GDPR
- Right To Repair
- Mobility
- Authentication
website: https://www.bmwgroup.com/
---
