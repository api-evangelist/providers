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
  - '{''url'': ''https://www.smartthings.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.samsung.com/us/smartthings/ — a different registrable domain (smartthings.com -> samsung.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Samsung SmartThings Agentic Access
  operation_count: 65
  slug: smartthings-agentic-access
  summary_line: 65 operations · 35 acting
api_count: 1
apis:
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: SmartApp registrations (Lambda or webhook endpoints).
  name: Samsung SmartThings Apps API
  phrasing_intents:
  - id: listApps
    intent: List my SmartApps
    question: Which SmartApps have I registered?
  - id: createApp
    intent: Create a SmartApp
    question: How do I register a new SmartApp?
  - id: getApp
    intent: Get a SmartApp
    question: What type and details does a particular SmartApp have?
  - id: updateApp
    intent: Update a SmartApp
    question: How do I change the type or webhook of an existing SmartApp?
  - id: deleteApp
    intent: Delete a SmartApp
    question: How do I remove a SmartApp I no longer use?
  phrasing_ops: 5
  slug: smartthings-apps-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Standard and custom capability definitions.
  name: Samsung SmartThings Capabilities API
  phrasing_intents:
  - id: listCapabilities
    intent: List device capabilities
    question: Which device capabilities can I use in SmartThings?
  - id: getCapability
    intent: Get a device capability
    question: What does a specific capability do?
  phrasing_ops: 2
  slug: smartthings-capabilities-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Execute commands, create events, and read device/component/capability status.
  name: Samsung SmartThings Device Commands & Status API
  phrasing_intents:
  - id: executeDeviceCommands
    intent: Send commands to a device
    question: How do I turn on a light or lock a door with a command?
  - id: createDeviceEvents
    intent: Send state events to a device
    question: How do I report a device's state from the cloud?
  - id: getDeviceStatus
    intent: Get a device's full status
    question: What is the current status of a device?
  - id: getDeviceComponentStatus
    intent: Get a device component's status
    question: What is the current state of one component of a device?
  - id: getDeviceCapabilityStatus
    intent: Get a device capability's current value
    question: What is the current value of one specific capability, like switch or temperature, on a device?
  phrasing_ops: 5
  slug: smartthings-device-commands-status-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Access, control, install, update, and delete devices.
  name: Samsung SmartThings Devices API
  phrasing_intents:
  - id: listDevices
    intent: List my SmartThings devices
    question: Which smart home devices do I have set up?
  - id: installDevice
    intent: Install a new device
    question: How do I add a new virtual or cloud-connected device?
  - id: getDevice
    intent: Get a device's description
    question: What type and details does a specific device have?
  - id: updateDevice
    intent: Update a device
    question: Can I rename or edit an existing device?
  - id: deleteDevice
    intent: Remove a device
    question: How do I remove a device from my account?
  - id: getDeviceHealth
    intent: Check a device's health state
    question: Is a particular device reporting any health issues?
  phrasing_ops: 6
  slug: smartthings-devices-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Event history for devices and locations.
  name: Samsung SmartThings History API
  phrasing_intents:
  - id: getDeviceHistory
    intent: Get device event history
    question: How do I see the event history of a device in a location?
  phrasing_ops: 1
  slug: smartthings-history-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Per-user installations of a SmartApp.
  name: Samsung SmartThings Installed Apps API
  phrasing_intents:
  - id: listInstalledApps
    intent: List installed apps
    question: Which apps are installed on my SmartThings account?
  - id: getInstalledApp
    intent: Get an installed app
    question: What are the details of one installed app?
  - id: deleteInstalledApp
    intent: Uninstall an installed app
    question: How do I uninstall an app I installed?
  - id: listInstalledAppConfigs
    intent: List an installed app's configurations
    question: What configurations does an installed app have?
  - id: createInstalledAppEvents
    intent: Send an event to an installed app
    question: How do I send an event to an installed app?
  phrasing_ops: 5
  slug: smartthings-installed-apps-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Locations (homes) and their Modes.
  name: Samsung SmartThings Locations API
  phrasing_intents:
  - id: listLocations
    intent: List my home locations
    question: Which home locations have I set up in SmartThings?
  - id: createLocation
    intent: Add a new home location
    question: How do I add a new location like a vacation home?
  - id: getLocation
    intent: Get a home location
    question: What are the details of one location?
  - id: updateLocation
    intent: Replace a home location's details
    question: How do I change the name or country of an existing location?
  - id: patchLocation
    intent: Change a home location's details
    question: Can I change just the name of a location without resending everything?
  - id: deleteLocation
    intent: Delete a home location
    question: How do I remove a location I no longer use?
  - id: listModes
    intent: List the modes of a location
    question: What modes are defined for a location?
  - id: createMode
    intent: Add a mode to a location
    question: How do I add a new mode like 'Away' to a location?
  phrasing_ops: 10
  slug: smartthings-locations-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Device presentation and configuration metadata.
  name: Samsung SmartThings Presentations API
  phrasing_intents:
  - id: getPresentation
    intent: Get a device presentation
    question: How do I get the presentation for a device?
  - id: getDeviceConfig
    intent: Get a device configuration
    question: How do I fetch the configuration for a device presentation?
  - id: createDeviceConfig
    intent: Create a device configuration
    question: How do I create a device configuration for a presentation?
  phrasing_ops: 3
  slug: smartthings-presentations-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Groupings of devices within a Location.
  name: Samsung SmartThings Rooms API
  phrasing_intents:
  - id: listRooms
    intent: List the rooms in a location
    question: What rooms are set up in a SmartThings location?
  - id: createRoom
    intent: Create a room in a location
    question: How do I add a new room to a location?
  - id: getRoom
    intent: Get a room
    question: What is the name of a specific room?
  - id: updateRoom
    intent: Rename a room
    question: How do I rename an existing room?
  - id: deleteRoom
    intent: Delete a room
    question: How do I remove a room from a location?
  phrasing_ops: 5
  slug: smartthings-rooms-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Condition/action Automations over connected devices.
  name: Samsung SmartThings Rules API
  phrasing_intents:
  - id: listRules
    intent: List automation rules
    question: What automations are set up in my location?
  - id: createRule
    intent: Create an automation rule
    question: How do I create a new automation rule?
  - id: getRule
    intent: Get an automation rule
    question: What actions does a specific rule contain?
  - id: updateRule
    intent: Update an automation rule
    question: Can I change the actions of an existing rule?
  - id: deleteRule
    intent: Delete an automation rule
    question: How do I remove an automation rule?
  - id: executeRule
    intent: Run an automation rule now
    question: Can I trigger a rule immediately instead of waiting for its condition?
  phrasing_ops: 6
  slug: smartthings-rules-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Saved sets of device states that can be executed on demand.
  name: Samsung SmartThings Scenes API
  phrasing_intents:
  - id: listScenes
    intent: List scenes
    question: What scenes are defined in my SmartThings account?
  - id: createScene
    intent: Create a scene
    question: How do I create a new scene?
  - id: getScene
    intent: Get a scene
    question: What devices and actions does a particular scene contain?
  - id: updateScene
    intent: Update a scene
    question: How do I change the devices or actions in an existing scene?
  - id: deleteScene
    intent: Delete a scene
    question: How do I delete a scene I no longer use?
  - id: executeScene
    intent: Run a scene
    question: How do I trigger a scene right now?
  phrasing_ops: 6
  slug: smartthings-scenes-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Future/cron executions for Installed Apps.
  name: Samsung SmartThings Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List schedules for an installed app
    question: Which schedules are set up for my installed app?
  - id: createSchedule
    intent: Create a schedule for an installed app
    question: How do I schedule a routine to run at a specific time on my installed app?
  - id: deleteSchedule
    intent: Delete a schedule from an installed app
    question: Can I remove a schedule from an installed app?
  phrasing_ops: 3
  slug: smartthings-schedules-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Event subscriptions for Installed Apps.
  name: Samsung SmartThings Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List an installed app's subscriptions
    question: Which subscriptions does my installed app have?
  - id: createSubscription
    intent: Subscribe an installed app to events
    question: How do I get an installed app notified when a device's capability changes?
  - id: deleteAllSubscriptions
    intent: Delete all subscriptions of an installed app
    question: Can I remove every subscription an installed app has?
  - id: getSubscription
    intent: Get one subscription of an installed app
    question: How do I look up a single subscription by its ID?
  - id: deleteSubscription
    intent: Delete one subscription of an installed app
    question: How do I stop an installed app from receiving events for one device?
  phrasing_ops: 5
  slug: smartthings-subscriptions-api
- baseURL: https://api.smartthings.com/v1
  baseurl_source: declared
  description: Software devices for testing automations and integrations.
  name: Samsung SmartThings Virtual Devices API
  phrasing_intents:
  - id: listVirtualDevices
    intent: List virtual devices
    question: What virtual devices have I created for testing?
  - id: createVirtualDevice
    intent: Create a virtual device
    question: How do I create a virtual device to test a device type?
  - id: createVirtualDeviceEvents
    intent: Send state events to a virtual device
    question: How do I simulate a light turning on on a virtual device?
  phrasing_ops: 3
  slug: smartthings-virtual-devices-api
artifact_total: 38
collections:
- collection_type: open
  name: Samsung SmartThings Apps API
  slug: open-smartthings-apps-api
- collection_type: open
  name: Samsung SmartThings Apps Capabilities API
  slug: open-smartthings-capabilities-api
- collection_type: open
  name: Samsung SmartThings Apps Device Commands & Status API
  slug: open-smartthings-device-commands-status-api
- collection_type: open
  name: Samsung SmartThings Apps Devices API
  slug: open-smartthings-devices-api
- collection_type: open
  name: Samsung SmartThings Apps History API
  slug: open-smartthings-history-api
- collection_type: open
  name: Samsung SmartThings Apps Installed Apps API
  slug: open-smartthings-installed-apps-api
- collection_type: open
  name: Samsung SmartThings Apps Locations API
  slug: open-smartthings-locations-api
- collection_type: open
  name: Samsung SmartThings Apps Presentations API
  slug: open-smartthings-presentations-api
- collection_type: open
  name: Samsung SmartThings Apps Rooms API
  slug: open-smartthings-rooms-api
- collection_type: open
  name: Samsung SmartThings Apps Rules API
  slug: open-smartthings-rules-api
- collection_type: open
  name: Samsung SmartThings Apps Scenes API
  slug: open-smartthings-scenes-api
- collection_type: open
  name: Samsung SmartThings Apps Schedules API
  slug: open-smartthings-schedules-api
- collection_type: open
  name: Samsung SmartThings Apps Subscriptions API
  slug: open-smartthings-subscriptions-api
- collection_type: open
  name: Samsung SmartThings Apps Virtual Devices API
  slug: open-smartthings-virtual-devices-api
- collection_type: open
  name: Samsung SmartThings API
  slug: open-smartthings
common:
- group: other
  href: https://artifacts.apis.io/smartthings/capabilities/smartthings-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/smartthings-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smartthings/agentic-access/smartthings-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartthings-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smartthings/security/smartthings-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smartthings-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/smartthings/security/smartthings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartthings-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smartthings/authentication/smartthings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartthings-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smartthings/scopes/smartthings-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/smartthings-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SmartThingsCommunity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/smartthings
- group: company
  title: ''
  type: Website
  url: https://www.smartthings.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.smartthings.com/docs
- group: commercial
  href: https://artifacts.apis.io/smartthings/plans/smartthings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartthings-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smartthings/rate-limits/smartthings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartthings-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartthings/finops/smartthings-finops.yml
  title: ''
  type: FinOps
  url: finops/smartthings-finops.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/smartthingscommunity/wwst-skills
created: '2026-07-03'
description: Samsung SmartThings is a smart-home IoT platform for connecting, controlling, and automating devices across a home. The SmartThings API is a RESTful interface (base https://api.smartthings.com/v1) that lets integrations control devices, read device status, manage locations, rooms, and modes, build automations with Rules and Scenes, define and inspect capabilities, and build SmartApps that subscribe to events and run schedules. Authentication is via a Personal Access Token (PAT) for testing or OAuth 2.0 for production integrations. SmartThings publishes a real OpenAPI/Swagger definition at swagger.api.smartthings.com/public/st-api.yml. Event delivery is push-based over HTTP webhooks (SmartApp lifecycle callbacks and the Enterprise Eventing API sinks/subscriptions), not a public WebSocket.
finops:
- has_sources: true
  method: generated
  name: Samsung SmartThings Finops
  primary_unit: ''
  service_category: IoT and Smart Home Platform
  slug: smartthings-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartthings.png
layout: provider
modified: '2026-07-03'
name: Samsung SmartThings
nav: Providers
network: true
overview: 'Samsung SmartThings publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Apps API, Capabilities API, Device Commands & Status API, and 11 more. Tagged areas include Smart Home, IoT, Home Automation, Devices, and Samsung.


  The Samsung SmartThings catalog on APIs.io includes 1 Spectral governance ruleset.


  Samsung SmartThings'' developer surface includes authentication, documentation, and 12 more developer resources.'
plans:
- name: Samsung SmartThings Plans Pricing
  plan_count: 2
  slug: smartthings-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 17
  name: Samsung SmartThings Rate Limits
  slug: smartthings-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Samsung SmartThings API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: smartthings-rules
scopes:
- name: Samsung SmartThings Scopes
  scope_count: 8
  slug: smartthings-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 15.1
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.02
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.1
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 43.7
    developer_ergonomics: 35.3
    discoverability: 66.1
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smartthings/smartthings-2026-09-02T155939.png
security:
- kind: authentication
  name: Samsung SmartThings Authentication
  slug: smartthings-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Samsung SmartThings Domain Security
  slug: smartthings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Samsung SmartThings Vulnerability Disclosure
  slug: smartthings-vulnerability-disclosure
  summary_line: Bugcrowd
slug: smartthings
tags:
- Smart Home
- IoT
- Home Automation
- Devices
- Samsung
website: https://www.smartthings.com
---
