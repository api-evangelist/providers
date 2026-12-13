---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 49
  human_in_the_loop: 10
  name: Rachio Agentic Access
  operation_count: 79
  slug: rachio-agentic-access
  summary_line: 79 operations · 49 acting · 10 human-in-the-loop
api_count: 10
apis:
- baseURL: https://api.rach.io/1
  baseurl_source: declared
  description: 'REST API for Rachio smart irrigation controllers, Smart Hose Timers and lighting controllers: read people, devices and zones; start/stop watering; manage schedules and rain delays; subscribe to webhoo'
  name: Rachio Public API
  phrasing_intents:
  - id: publicdeviceid
    intent: Get public device information
    question: What does the public device endpoint return for a device?
  - id: publicdeviceoff-1
    intent: Turn off all features of a public device
    question: How do I turn off weather intelligence and watering on a public device?
  - id: publicdeviceon-1
    intent: Turn on all features of a public device
    question: How do I re-enable weather intelligence on a public device?
  - id: publicdevicepause_zone_run
    intent: Pause a zone run on a public device
    question: How do I pause a zone run on a public device for a set time?
  - id: devicerain_delay
    intent: Set a rain delay on a public device
    question: How do I delay watering on a public device after rain?
  - id: publicdeviceresume_zone_run
    intent: Resume a paused zone run on a public device
    question: How do I resume a zone run that was paused on a public device?
  - id: devicestop_water
    intent: Stop all watering on a public device
    question: How do I stop all watering on a public device immediately?
  - id: publicnotificationdeviceidwebhook
    intent: List webhooks for a public device
    question: What webhooks are configured for a public device?
  phrasing_ops: 22
  slug: rachio-public-api
- baseURL: https://cloud-rest.rach.io
  baseurl_source: contract
  description: The LightingService API from Rachio — 28 operation(s) for lightingservice.
  name: Rachio Lighting Service API
  phrasing_intents:
  - id: LightingService_ActivateLightingScene
    intent: Activate a lighting scene
    question: How do I turn on a lighting scene on my smart lights?
  - id: LightingService_CreateLightingProgram
    intent: Create a lighting program
    question: How do I schedule lights to turn on and off at certain times?
  - id: LightingService_CreateLightingScene
    intent: Create a lighting scene
    question: How do I save a custom light color and brightness as a scene?
  - id: LightingService_CreateLightingZoneGroup
    intent: Create a lighting zone group
    question: How do I group several lighting zones together?
  - id: LightingService_DeactivateLightingScene
    intent: Deactivate a lighting scene
    question: How do I turn off a lighting scene?
  - id: LightingService_DeleteLightingProgram
    intent: Delete a lighting program
    question: How do I remove a scheduled lighting program?
  - id: LightingService_DeleteLightingScene
    intent: Delete a lighting scene
    question: How do I delete a saved lighting scene?
  - id: LightingService_DeleteLightingZoneGroup
    intent: Delete a lighting zone group
    question: How do I delete a lighting zone group?
  phrasing_ops: 28
  slug: rachio-lightingservice-api
- baseURL: https://cloud-rest.rach.io
  baseurl_source: contract
  description: The ProgramService API from Rachio — 11 operation(s) for programservice.
  name: Rachio Program Service API
  phrasing_intents:
  - id: ProgramService_CreatePlannedRunSkipOverrides
    intent: Skip a scheduled run on a specific date
    question: How do I skip a scheduled run on a particular date?
  - id: ProgramService_CreateProgramV2
    intent: Create a watering program
    question: How do I create a new watering program?
  - id: ProgramService_CreateSkipOverrides
    intent: Skip a program run at a specific time
    question: How do I skip a watering run at a specific time?
  - id: ProgramService_DeletePlannedRunSkipOverrides
    intent: Cancel a planned run skip
    question: How do I undo a skip I added for a scheduled run?
  - id: ProgramService_DeleteProgram
    intent: Delete a watering program
    question: How do I delete a watering program?
  - id: ProgramService_DeleteSkipOverrides
    intent: Cancel program skips at a time
    question: How do I cancel the skips I added for a program run?
  - id: ProgramService_GetProgram
    intent: Get a watering program (single-valve)
    question: What are the settings of a watering program that runs on a single valve?
  - id: ProgramService_GetProgramV2
    intent: Get a watering program (V2)
    question: How do I read a V2 program's settings?
  phrasing_ops: 11
  slug: rachio-programservice-api
- baseURL: https://cloud-rest.rach.io
  baseurl_source: contract
  description: The PropertyService API from Rachio — 3 operation(s) for propertyservice.
  name: Rachio Property Service API
  phrasing_intents:
  - id: PropertyService_FindPropertyByEntity
    intent: Find the property for an entity
    question: Which property belongs to a given location, base station or lighting area?
  - id: PropertyService_GetProperty
    intent: Get a property
    question: What details are stored for a property?
  - id: PropertyService_ListProperties
    intent: List a user's properties
    question: Which properties does a user own?
  phrasing_ops: 3
  slug: rachio-propertyservice-api
- baseURL: https://api.rach.io/1
  baseurl_source: declared
  description: The Public API from Rachio — 21 operation(s) for public.
  name: Rachio Public API
  phrasing_intents:
  - id: publicdeviceid
    intent: Get public device information
    question: What does the public device endpoint return for a device?
  - id: publicdeviceoff-1
    intent: Turn off all features of a public device
    question: How do I turn off weather intelligence and watering on a public device?
  - id: publicdeviceon-1
    intent: Turn on all features of a public device
    question: How do I re-enable weather intelligence on a public device?
  - id: publicdevicepause_zone_run
    intent: Pause a zone run on a public device
    question: How do I pause a zone run on a public device for a set time?
  - id: devicerain_delay
    intent: Set a rain delay on a public device
    question: How do I delay watering on a public device after rain?
  - id: publicdeviceresume_zone_run
    intent: Resume a paused zone run on a public device
    question: How do I resume a zone run that was paused on a public device?
  - id: devicestop_water
    intent: Stop all watering on a public device
    question: How do I stop all watering on a public device immediately?
  - id: publicnotificationdeviceidwebhook
    intent: List webhooks for a public device
    question: What webhooks are configured for a public device?
  phrasing_ops: 22
  slug: rachio-public-api
- baseURL: https://cloud-rest.rach.io
  baseurl_source: contract
  description: The SummaryService API from Rachio — 1 operation(s) for summaryservice.
  name: Rachio Summary Service API
  phrasing_intents:
  - id: SummaryService_GetValveDayViews
    intent: List a valve's runs and skips
    question: What runs and skips has a valve had over a date range?
  phrasing_ops: 1
  slug: rachio-summaryservice-api
- baseURL: https://cloud-rest.rach.io
  baseurl_source: contract
  description: The ValveService API from Rachio — 7 operation(s) for valveservice.
  name: Rachio Valve Service API
  phrasing_intents:
  - id: ValveService_GetBaseStation
    intent: Get a base station
    question: What model and firmware version is a base station running?
  - id: ValveService_GetValve
    intent: Get a valve
    question: What is the current status of a specific valve?
  - id: ValveService_ListBaseStations
    intent: List base stations for a user
    question: Which base stations does a user have?
  - id: ValveService_ListValves
    intent: List valves on a base station
    question: Which valves are connected to a base station?
  - id: ValveService_SetDefaultRuntime
    intent: Set a valve's default runtime
    question: How long does a valve run when the button is pressed?
  - id: ValveService_StartWatering
    intent: Start watering a valve
    question: How do I turn on a valve manually for a set time?
  - id: ValveService_StopWatering
    intent: Stop watering a valve
    question: How do I stop watering on a valve that is running?
  phrasing_ops: 7
  slug: rachio-valveservice-api
- baseURL: https://cloud-rest.rach.io
  baseurl_source: contract
  description: The WebhookService API from Rachio — 7 operation(s) for webhookservice.
  name: Rachio Webhook Service API
  phrasing_intents:
  - id: WebhookService_CreateWebhook
    intent: Create a webhook
    question: How do I send a webhook when a valve starts watering?
  - id: WebhookService_DeleteAllWebhooks
    intent: Delete all webhooks
    question: How do I remove every webhook on a controller?
  - id: WebhookService_DeleteWebhook
    intent: Delete a webhook
    question: How do I stop one webhook from firing?
  - id: WebhookService_GetWebhook
    intent: Get a webhook
    question: What URL and event types does a webhook have?
  - id: WebhookService_ListWebhookEventTypes
    intent: List webhook event types
    question: Which events can trigger a webhook?
  - id: WebhookService_ListWebhooks
    intent: List webhooks
    question: Which webhooks are set up for a valve?
  - id: WebhookService_UpdateWebhook
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  phrasing_ops: 7
  slug: rachio-webhookservice-api
artifact_total: 44
asyncapis:
- description: ''
  name: Rachio Webhooks
  slug: rachio-webhooks
common:
- group: other
  href: https://artifacts.apis.io/rachio/capabilities/rachio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/rachio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rachio/agentic-access/rachio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rachio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rachio/rules/rachio-rules.yml
  title: ''
  type: Spectral
  url: rules/rachio-rules.yml
- group: design
  href: https://artifacts.apis.io/rachio/json-ld/rachio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rachio-context.jsonld
- group: design
  href: https://artifacts.apis.io/rachio/vocabulary/rachio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rachio-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/rachio/hosts/rachio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rachio-hosts.yml
- group: other
  href: https://artifacts.apis.io/rachio/vendors/rachio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rachio-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://rachio.statuspage.io/
- group: start
  title: ''
  type: SignUp
  url: https://rachio.com/pro/signup
- group: company
  title: ''
  type: Newsroom
  url: https://rachio.com/newsroom
- group: company
  title: ''
  type: Website
  url: https://rachio.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rachio.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://rachio.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://rachio.readme.io/reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://rachio.readme.io/reference/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.rachio.com
- group: company
  title: ''
  type: Blog
  url: https://rachio.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rachio.com/products
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rachio.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rachio.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/rachio/authentication/rachio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rachio-authentication.yml
- group: design
  href: https://artifacts.apis.io/rachio/conventions/rachio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rachio-conventions.yml
- group: operate
  href: https://artifacts.apis.io/rachio/rate-limits/rachio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rachio-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rachio/asyncapi/rachio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rachio-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rachio/errors/rachio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rachio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rachio/data-model/rachio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rachio-data-model.yml
- group: design
  href: https://artifacts.apis.io/rachio/lifecycle/rachio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rachio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rachio/conformance/rachio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rachio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rachio/mcp/rachio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rachio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rachio/llms/rachio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rachio-llms.txt
- group: agent
  href: https://artifacts.apis.io/rachio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/rachio/security/rachio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rachio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rachio/terms/rachio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rachio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rachio/privacy/rachio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rachio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rachio/eligibility/rachio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rachio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rachio/data-license/rachio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rachio-data-license.yml
created: '2026-07-17'
description: Rachio makes smart, WiFi-connected irrigation controllers, Smart Hose Timers and lighting controllers for homes and landscapes. The Rachio Public API lets developers read a person's account, controllers (devices) and irrigation zones, start and stop watering, manage fixed and Flex (weather-adjusted) schedules, set rain delays, and subscribe to real-time webhook events for schedule and zone activity. Requests authenticate with an OAuth2 bearer token retrieved from the Rachio mobile app; the Controller and User API is served at https://api.rach.io/1 and newer product surfaces at https://cloud-rest.rach.io, with a quota of 3,500 requests per day per token.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rachio.png
json_schemas:
- name: CreateLightingProgramRequest
  property_count: 8
  slug: rachio-create-lighting-program-request
- name: CreateLightingSceneRequest
  property_count: 3
  slug: rachio-create-lighting-scene-request
- name: CreatePlannedRunSkipOverridesResponse
  property_count: 3
  slug: rachio-create-planned-run-skip-overrides-response
- name: CreateProgramV2Request
  property_count: 9
  slug: rachio-create-program-v2-request
- name: CreateSkipOverridesResponse
  property_count: 3
  slug: rachio-create-skip-overrides-response
- name: CreateWebhookRequest
  property_count: 4
  slug: rachio-create-webhook-request
- name: CreateWebhookResponse
  property_count: 1
  slug: rachio-create-webhook-response
- name: DeleteSkipOverridesRequest
  property_count: 2
  slug: rachio-delete-skip-overrides-request
- name: FindPropertyByEntityResponse
  property_count: 1
  slug: rachio-find-property-by-entity-response
- name: GetBaseStationResponse
  property_count: 1
  slug: rachio-get-base-station-response
- name: GetPropertyResponse
  property_count: 1
  slug: rachio-get-property-response
- name: GetValveDayViewsRequest
  property_count: 3
  slug: rachio-get-valve-day-views-request
- name: GetValveResponse
  property_count: 1
  slug: rachio-get-valve-response
- name: GetWebhookResponse
  property_count: 1
  slug: rachio-get-webhook-response
- name: ListBaseStationsResponse
  property_count: 1
  slug: rachio-list-base-stations-response
- name: ListPropertiesResponse
  property_count: 1
  slug: rachio-list-properties-response
- name: ListValvesResponse
  property_count: 1
  slug: rachio-list-valves-response
- name: ListWebhookEventTypesResponse
  property_count: 1
  slug: rachio-list-webhook-event-types-response
- name: ListWebhooksResponse
  property_count: 1
  slug: rachio-list-webhooks-response
- name: SetDefaultRuntimeRequest
  property_count: 2
  slug: rachio-set-default-runtime-request
- name: StartWateringRequest
  property_count: 2
  slug: rachio-start-watering-request
- name: UpdateLightingProgramRequest
  property_count: 9
  slug: rachio-update-lighting-program-request
- name: UpdateLightingSceneRequest
  property_count: 3
  slug: rachio-update-lighting-scene-request
- name: UpdateLightingZoneGroupRequest
  property_count: 3
  slug: rachio-update-lighting-zone-group-request
- name: UpdateLightingZoneRequest
  property_count: 5
  slug: rachio-update-lighting-zone-request
- name: UpdateProgramV2Request
  property_count: 11
  slug: rachio-update-program-v2-request
- name: UpdateWebhookRequest
  property_count: 5
  slug: rachio-update-webhook-request
jsonld:
- class_count: 120
  name: Rachio Context
  property_count: 176
  slug: rachio-context
layout: provider
modified: '2026-07-20'
name: Rachio
nav: Providers
network: true
overview: 'Rachio publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Public API, Lighting Service API, Program Service API, and 5 more. Tagged areas include Company, Smart Home, IoT, Irrigation, and Home Automation.


  The Rachio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rachio''s developer surface includes signup flow, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 29 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 1
  name: Rachio Rate Limits
  slug: rachio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Rachio API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 2
  slug: rachio-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 55.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.27
  coverage:
    artifact_dirs: 36
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 57.6
    discoverability: 80.4
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/rachio/rachio-2026-08-17T081438.png
security:
- kind: authentication
  name: Rachio Authentication
  slug: rachio-authentication
  summary_line: oauth2/http · 1 scheme
- kind: domain-security
  name: Rachio Domain Security
  slug: rachio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Subscribe to device and schedule events
  slug: rachio-subscribe-to-events
- name: Start and stop watering a zone
  slug: rachio-water-a-zone
slug: rachio
tags:
- Company
- Smart Home
- IoT
- Irrigation
- Home Automation
- Water Management
- Webhook
website: https://rachio.com
---
