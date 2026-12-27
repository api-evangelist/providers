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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Samsung Agentic Access
  operation_count: 24
  slug: samsung-agentic-access
  summary_line: 24 operations · 12 acting
api_count: 1
apis:
- description: 'Samsung Knox provides enterprise-grade device management and security APIs. Knox Cloud APIs enable programmatic access to Knox Deployment Program, Knox Mobile Enrollment, Knox Configure, Knox Manage, '
  name: Knox Cloud APIs
  slug: knox-cloud
- description: 'The Samsung Health SDK enables developers to create health and fitness applications for Galaxy Watch and smartphones, providing access to health data including steps, heart rate, sleep, workouts, and '
  name: Samsung Health SDK
  slug: health-sdk
- description: Samsung Galaxy mobile SDKs provide access to device-specific hardware and software features including S Pen Remote, DeX desktop mode, AR Emoji, foldable device optimization, Samsung Blockchain, eSE (e
  name: Galaxy Mobile SDKs
  slug: galaxy-mobile
- description: The Samsung Smart TV developer platform enables development of Tizen-based applications for Samsung Smart TVs, including access to TV-specific APIs for media playback, user interface, smart signage, h
  name: Samsung Smart TV SDK
  slug: smart-tv
- description: The Bixby developer platform allows developers to integrate Samsung's voice assistant into their applications and create custom Bixby capsules (skills) that respond to natural language commands across
  name: Bixby Developer API
  slug: bixby
- description: Samsung Wallet API allows developers to add digital passes, tickets, boarding passes, loyalty cards, coupons, and payment cards to the Samsung Wallet app on Galaxy devices.
  name: Samsung Wallet API
  slug: samsung-wallet
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: SmartApp registration and management.
  name: Samsung Apps API
  phrasing_intents:
  - id: listApps
    intent: List SmartApps registered to my account
    question: Which SmartApps have I registered to my SmartThings account?
  - id: getApp
    intent: Get details of one SmartApp
    question: What are the details of a specific SmartApp?
  phrasing_ops: 2
  slug: samsung-apps-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Connected device management and control.
  name: Samsung Devices API
  phrasing_intents:
  - id: listDevices
    intent: List my connected devices
    question: Which smart devices do I have connected to SmartThings?
  - id: getDevice
    intent: Get a device's details
    question: What type and model is a particular device?
  - id: deleteDevice
    intent: Remove a device from SmartThings
    question: How do I remove a device I no longer use from my account?
  - id: getDeviceStatus
    intent: Get a device's current status
    question: What are all the current values of a device's attributes right now?
  - id: executeDeviceCommands
    intent: Turn on or control a device
    question: How do I turn on a light or lock a door with a command?
  phrasing_ops: 5
  slug: samsung-devices-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Location and room management.
  name: Samsung Locations API
  phrasing_intents:
  - id: listLocations
    intent: List my SmartThings locations
    question: Which SmartThings locations do I have set up?
  - id: createLocation
    intent: Create a SmartThings location
    question: How do I add a new location to SmartThings?
  - id: getLocation
    intent: Get a SmartThings location
    question: What are the details of one location?
  - id: updateLocation
    intent: Update a SmartThings location
    question: How do I rename an existing location?
  - id: deleteLocation
    intent: Delete a SmartThings location
    question: How do I delete a location and everything in it?
  - id: listRooms
    intent: List rooms in a location
    question: What rooms are in one of my locations?
  - id: createRoom
    intent: Create a room in a location
    question: How do I add a room to a location?
  phrasing_ops: 7
  slug: samsung-locations-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Automation rule management.
  name: Samsung Rules API
  phrasing_intents:
  - id: listRules
    intent: List automation rules
    question: What automations have I set up in SmartThings?
  - id: createRule
    intent: Create an automation rule
    question: How do I turn on the lights when the front door opens?
  - id: getRule
    intent: Get an automation rule
    question: What triggers and actions does a particular rule have?
  - id: updateRule
    intent: Update an automation rule
    question: Can I change the actions of an existing rule?
  - id: deleteRule
    intent: Delete an automation rule
    question: How do I remove an automation rule I no longer use?
  phrasing_ops: 5
  slug: samsung-rules-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Scene activation and management.
  name: Samsung Scenes API
  phrasing_intents:
  - id: listScenes
    intent: List my SmartThings scenes
    question: Which scenes have I saved in SmartThings?
  - id: executeScene
    intent: Run a SmartThings scene
    question: How do I trigger a scene to turn on all the lights?
  phrasing_ops: 2
  slug: samsung-scenes-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Device event subscriptions.
  name: Samsung Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List event subscriptions
    question: Which event subscriptions has my app created?
  - id: createSubscription
    intent: Subscribe to device events
    question: How do I get notified when a device capability changes?
  - id: deleteSubscription
    intent: Delete an event subscription
    question: How do I stop receiving events for a subscription?
  phrasing_ops: 3
  slug: samsung-subscriptions-api
artifact_total: 59
asyncapis:
- description: ''
  name: Samsung Webhooks
  slug: samsung-webhooks
collections:
- collection_type: open
  name: Samsung SmartThings Apps API
  slug: open-samsung-apps-api
- collection_type: open
  name: Samsung SmartThings Apps Devices API
  slug: open-samsung-devices-api
- collection_type: open
  name: Samsung SmartThings Apps Locations API
  slug: open-samsung-locations-api
- collection_type: open
  name: Samsung SmartThings Apps Rules API
  slug: open-samsung-rules-api
- collection_type: open
  name: Samsung SmartThings Apps Scenes API
  slug: open-samsung-scenes-api
- collection_type: open
  name: Samsung SmartThings API
  slug: open-samsung-smartthings
- collection_type: open
  name: Samsung SmartThings Apps Subscriptions API
  slug: open-samsung-subscriptions-api
common:
- group: agent
  href: https://artifacts.apis.io/samsung/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/samsung/asyncapi/samsung-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/samsung-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/samsung/changelog/samsung-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/samsung-changelog.yml
- group: other
  href: https://artifacts.apis.io/samsung/overlays/samsung-apps-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/samsung-apps-api-phrasing-overlay.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.smartthings.com/docs/getting-started/architecture-of-smartthings#__docusaurus_skipToContent_fallback
- group: docs
  title: ''
  type: Documentation
  url: https://developer.samsungknox.com/
- group: design
  href: https://artifacts.apis.io/samsung/rules/samsung-rules.yml
  title: ''
  type: Spectral
  url: rules/samsung-rules.yml
- group: design
  href: https://artifacts.apis.io/samsung/rules/samsung-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/samsung-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/samsung/json-ld/samsung-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/samsung-context.jsonld
- group: design
  href: https://artifacts.apis.io/samsung/data-model/samsung-data-model.yml
  title: ''
  type: DataModel
  url: data-model/samsung-data-model.yml
- group: design
  href: https://artifacts.apis.io/samsung/errors/samsung-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/samsung-problem-types.yml
- group: design
  href: https://artifacts.apis.io/samsung/conformance/samsung-conformance.yml
  title: ''
  type: Conformance
  url: conformance/samsung-conformance.yml
- group: agent
  href: https://artifacts.apis.io/samsung/mcp/samsung-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/samsung-mcp.yml
- group: agent
  href: https://artifacts.apis.io/samsung/well-known/samsung-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/samsung-well-known.yml
- group: other
  href: https://artifacts.apis.io/samsung/hosts/samsung-hosts.yml
  title: ''
  type: Hosts
  url: hosts/samsung-hosts.yml
- group: build
  href: https://artifacts.apis.io/samsung/integrations/samsung-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/samsung-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/samsung/vendors/samsung-vendors.yml
  title: ''
  type: Vendors
  url: vendors/samsung-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/samsung/plans/samsung-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/samsung-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/samsung/rate-limits/samsung-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/samsung-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/samsung/finops/samsung-finops.yml
  title: ''
  type: FinOps
  url: finops/samsung-finops.yml
- group: other
  href: https://artifacts.apis.io/samsung/capabilities/samsung-capability-edges.yml
  title: Samsung Business Capability Map
  type: CapabilityMap
  url: capabilities/samsung-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/samsung/agentic-access/samsung-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/samsung-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/samsung/security/samsung-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samsung-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/samsung/authentication/samsung-authentication.yml
  title: ''
  type: Authentication
  url: authentication/samsung-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://developer.samsung.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/samsung-electronics
- group: company
  title: ''
  type: Website
  url: https://developer.samsung.com/
- group: docs
  title: Samsung Knox Developer Documentation
  type: Documentation
  url: https://docs.samsungknox.com/dev/
- group: docs
  title: SmartThings Developer Documentation
  type: Documentation
  url: https://developer.smartthings.com/docs/
- group: build
  title: SmartThings Community GitHub
  type: GitHubOrganization
  url: https://github.com/SmartThingsCommunity
- group: build
  title: Samsung GitHub Organization
  type: GitHubOrganization
  url: https://github.com/samsung
- group: design
  href: https://artifacts.apis.io/samsung/rules/samsung-rules.yml
  title: Samsung API Spectral Rules
  type: SpectralRules
  url: rules/samsung-rules.yml
- group: docs
  href: https://artifacts.apis.io/samsung/json-schema/samsung-smartthings-device-schema.json
  title: Samsung SmartThings Device Schema
  type: JSONSchema
  url: json-schema/samsung-smartthings-device-schema.json
- group: design
  href: https://artifacts.apis.io/samsung/json-structure/samsung-smartthings-device-structure.json
  title: Samsung SmartThings Device Structure
  type: JSONStructure
  url: json-structure/samsung-smartthings-device-structure.json
- group: design
  href: https://artifacts.apis.io/samsung/json-ld/samsung-context.jsonld
  title: Samsung JSON-LD Context
  type: JSONLDContext
  url: json-ld/samsung-context.jsonld
- group: build
  href: https://artifacts.apis.io/samsung/examples/samsung-list-devices-example.json
  title: Samsung SmartThings List Devices Example
  type: Examples
  url: examples/samsung-list-devices-example.json
- group: build
  href: https://artifacts.apis.io/samsung/examples/samsung-execute-device-command-example.json
  title: Samsung SmartThings Execute Device Command Example
  type: Examples
  url: examples/samsung-execute-device-command-example.json
- group: design
  href: https://artifacts.apis.io/samsung/vocabulary/samsung-vocabulary.yml
  title: Samsung Developer Vocabulary
  type: Vocabulary
  url: vocabulary/samsung-vocabulary.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/samsung/tizen-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/samsung/qaboard
coverage:
  checked: '2026-12-12'
  detail: Developer documentation pages are rendered via Docusaurus JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.smartthings.com/docs/api/public
  reason: js-rendered-docs
  state: unreadable
created: '2025-02-08'
description: Samsung Electronics is a global technology leader offering developer platforms for building applications and services across mobile devices, IoT, smart home, enterprise security, and entertainment. The Samsung Developer ecosystem spans SmartThings (IoT and smart home platform), Knox (enterprise device security and management), Galaxy mobile SDKs, Smart TV, and Tizen cross-platform development. Samsung provides REST APIs, SDKs, and tools that enable developers to create connected experiences for hundreds of millions of Galaxy devices and Samsung smart home products worldwide.
examples:
- key_count: 4
  name: Samsung Execute Device Command Example
  slug: samsung-execute-device-command-example
- key_count: 6
  name: Samsung Executedevicecommands Example
  slug: samsung-executedevicecommands-example
- key_count: 4
  name: Samsung List Devices Example
  slug: samsung-list-devices-example
finops:
- has_sources: true
  method: generated
  name: Samsung Finops
  primary_unit: ''
  service_category: Consumer Electronics / IoT Platform
  slug: samsung-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/samsung.png
json_schemas:
- name: App
  property_count: 9
  slug: samsung-app
- name: CreateLocationRequest
  property_count: 8
  slug: samsung-create-location-request
- name: CreateRuleRequest
  property_count: 3
  slug: samsung-create-rule-request
- name: CreateSubscriptionRequest
  property_count: 2
  slug: samsung-create-subscription-request
- name: CreateLocationRequest
  property_count: 8
  slug: samsung-createlocationrequest
- name: CreateRuleRequest
  property_count: 3
  slug: samsung-createrulerequest
- name: CreateSubscriptionRequest
  property_count: 2
  slug: samsung-createsubscriptionrequest
- name: DeviceCommandRequest
  property_count: 1
  slug: samsung-device-command-request
- name: Device
  property_count: 10
  slug: samsung-device
- name: DeviceStatus
  property_count: 1
  slug: samsung-device-status
- name: DeviceCommandRequest
  property_count: 1
  slug: samsung-devicecommandrequest
- name: DeviceComponent
  property_count: 4
  slug: samsung-devicecomponent
- name: DeviceStatus
  property_count: 1
  slug: samsung-devicestatus
- name: Links
  property_count: 2
  slug: samsung-links
- name: Location
  property_count: 9
  slug: samsung-location
- name: Room
  property_count: 4
  slug: samsung-room
- name: Rule
  property_count: 6
  slug: samsung-rule
- name: Scene
  property_count: 9
  slug: samsung-scene
- name: Samsung SmartThings Device
  property_count: 13
  slug: samsung-smartthings-device
- name: Subscription
  property_count: 4
  slug: samsung-subscription
json_structures:
- name: Samsung Smartthings Device Structure
  property_count: 0
  slug: samsung-smartthings-device-structure
- name: Samsung Structure
  property_count: 0
  slug: samsung-structure
jsonld:
- class_count: 43
  name: Samsung Context
  property_count: 0
  slug: samsung-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.smartthings.com over HTTP.
  name: Samsung MCP Server
  slug: samsung
modified: '2026-05-19'
name: Samsung
nav: Providers
network: true
overview: 'Samsung publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Apps API, Devices API, Locations API, and 9 more. Tagged areas include Consumer Electronics, Developer Platform, IoT, Mobile, and Smart Home.


  The Samsung catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Samsung''s developer surface includes changelog, getting-started guide, documentation, authentication, engineering blog, code examples, and 34 more developer resources.'
plans:
- name: Samsung Plans Pricing
  plan_count: 1
  slug: samsung-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Samsung Rate Limits
  slug: samsung-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Samsung — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: samsung-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Samsung API Rules
  rule_count: 13
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 9
  slug: samsung-rules
score:
  band: developing
  composite: 39.7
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
    base: 41.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.72
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 31.8
    contract_quality: 75.9
    developer_ergonomics: 36.6
    discoverability: 60.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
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
screenshot: https://apis.io/screenshots/samsung/samsung-2026-06-20T193400.png
security:
- kind: authentication
  name: Samsung Authentication
  slug: samsung-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Samsung Domain Security
  slug: samsung-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: samsung-list-status-execute
  slug: samsung-list-status-execute
  url: https://artifacts.apis.io/samsung/skills/samsung-list-status-execute.md
- name: samsung-manage-rules
  slug: samsung-manage-rules
  url: https://artifacts.apis.io/samsung/skills/samsung-manage-rules.md
- name: samsung-scenes-execute
  slug: samsung-scenes-execute
  url: https://artifacts.apis.io/samsung/skills/samsung-scenes-execute.md
- name: samsung-subscriptions-manage
  slug: samsung-subscriptions-manage
  url: https://artifacts.apis.io/samsung/skills/samsung-subscriptions-manage.md
slug: samsung
tags:
- Consumer Electronics
- Developer Platform
- IoT
- Mobile
- Smart Home
- Smart TV
- Wearables
website: https://developer.samsung.com/
---
