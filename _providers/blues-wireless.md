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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 2
  name: Blues Agentic Access
  operation_count: 128
  slug: blues-wireless-agentic-access
  summary_line: 128 operations · 62 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Notecard API is the firmware-level JSON API for interacting with Blues Notecard hardware modules directly over serial or I2C. It supports card, dfu, env, file, hub, note, ntn, var, and web request
  name: Notecard API
  slug: blues-wireless-notecard-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: The alert API from Blues — 1 operation(s) for alert.
  name: Blues Alert API
  phrasing_intents:
  - id: GetAlerts
    intent: List alert definitions for a monitor
    question: What alert definitions are configured for a monitor?
  phrasing_ops: 1
  slug: blues-wireless-alert-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Authorization operations
  name: Blues Authorization API
  phrasing_intents:
  - id: Login
    intent: Get an API key from username and password
    question: How do I get an API key for Notehub using my username and password?
  - id: OAuth2ClientCredentials
    intent: Issue an OAuth 2.0 access token
    question: How do I get an OAuth 2.0 access token for a client application?
  phrasing_ops: 2
  slug: blues-wireless-authorization-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Billing Account operations
  name: Blues Billing Account API
  phrasing_intents:
  - id: GetBillingAccounts
    intent: List billing accounts
    question: Which billing accounts can my API key access?
  - id: GetBillingAccount
    intent: Get a billing account
    question: What are the details of a specific billing account?
  - id: GetBillingAccountBalanceHistory
    intent: Get a billing account's balance history
    question: How has a billing account's balance changed over time?
  phrasing_ops: 3
  slug: blues-wireless-billing-account-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Device operations
  name: Blues Device API
  phrasing_intents:
  - id: GetDeviceEnvironmentVariablesByPin
    intent: Read a device's environment variables with a pin
    question: How do I read a device's environment variables using its device pin?
  - id: SetDeviceEnvironmentVariablesByPin
    intent: Set a device's environment variables with a pin
    question: How do I set a device's environment variables using its device pin?
  - id: GetDevices
    intent: List devices in a project
    question: Which devices are in my project?
  - id: DeleteDevice
    intent: Delete a device
    question: How do I permanently delete a device from my project?
  - id: GetDevice
    intent: Get a device's details
    question: What are the details of a specific device?
  - id: DisableDevice
    intent: Disable a device
    question: How do I disable a device so it stops sending data?
  - id: EnableDevice
    intent: Enable a disabled device
    question: How do I turn a disabled device back on?
  - id: GetDeviceEnvironmentHierarchy
    intent: Get a device's environment variable hierarchy
    question: What is the hierarchy of environment variables for a device?
  phrasing_ops: 31
  slug: blues-wireless-device-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Event retrieval operations
  name: Blues Event API
  phrasing_intents:
  - id: GetEvents
    intent: List events for a project
    question: How do I see all the events captured by a project?
  - id: GetEventsByCursor
    intent: List project events with a cursor
    question: How do I paginate project events with a cursor?
  - id: GetRouteLogsByEvent
    intent: Get route logs for an event
    question: How do I see where a specific event was routed?
  - id: GetFleetEvents
    intent: Download events from a fleet
    question: What events has a fleet collected recently?
  - id: GetFleetEventsByCursor
    intent: List fleet events with a cursor
    question: How do I paginate a fleet's events with a cursor?
  phrasing_ops: 5
  slug: blues-wireless-event-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: APIs for events and sessions for external devices
  name: Blues external devices API
  phrasing_intents:
  - id: CreateEventExtDevice
    intent: Send an event to an external device
    question: How do I send a GPS or signal strength event to an external device?
  - id: ExtDeviceSessionClose
    intent: Close an external device session
    question: How do I close an external device session that is still open?
  - id: ExtDeviceSessionOpen
    intent: Open a session on an external device
    question: How do I open a new session on an external device?
  phrasing_ops: 3
  slug: blues-wireless-external-devices-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Batch job operations
  name: Blues Jobs API
  phrasing_intents:
  - id: GetJobs
    intent: List batch jobs for a project
    question: What batch jobs have been run on my Notehub project?
  - id: CreateJob
    intent: Create a batch job
    question: How do I create a batch job that runs on certain devices?
  - id: DeleteJob
    intent: Delete a batch job
    question: How do I delete a batch job I no longer need?
  - id: GetJob
    intent: Get a batch job definition
    question: What operations does a specific batch job contain?
  - id: RunJob
    intent: Run a batch job
    question: How do I execute a batch job on my devices?
  - id: GetJobRuns
    intent: List runs of a batch job
    question: Which runs of a batch job succeeded or failed?
  - id: DeleteJobRun
    intent: Delete a batch job run result
    question: How do I clear the results of a job run?
  - id: GetJobRun
    intent: Get a batch job run result
    question: What was the outcome of a specific batch job run?
  phrasing_ops: 9
  slug: blues-wireless-jobs-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: The monitor API from Blues — 2 operation(s) for monitor.
  name: Blues Monitor API
  phrasing_intents:
  - id: GetMonitors
    intent: List monitors in a project
    question: Which monitors are defined in my project?
  - id: CreateMonitor
    intent: Create a monitor
    question: How do I alert when a device's battery drops below a threshold?
  - id: DeleteMonitor
    intent: Delete a monitor
    question: How do I remove a monitor I no longer need?
  - id: GetMonitor
    intent: Get a monitor
    question: What condition and threshold does one monitor use?
  - id: UpdateMonitor
    intent: Update a monitor
    question: How do I change the threshold on an existing monitor?
  phrasing_ops: 5
  slug: blues-wireless-monitor-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Organization operations
  name: Blues Organization API
  phrasing_intents:
  - id: GetOrganizations
    intent: List organizations accessible to my key
    question: Which Notehub organizations can my API key access?
  - id: GetOrganization
    intent: Get an organization's details
    question: What are the details of a specific organization?
  - id: GetOrganizationBalanceHistory
    intent: Get an organization's balance history
    question: How has an organization's balance changed over time?
  phrasing_ops: 3
  slug: blues-wireless-organization-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Project operations
  name: Blues Project API
  phrasing_intents:
  - id: GetProjectByProduct
    intent: Get the project for a product
    question: Which Notehub project is a given product UID attached to?
  - id: GetProjects
    intent: List projects
    question: What projects can my API key access?
  - id: CreateProject
    intent: Create a project
    question: How do I create a new project under a billing account?
  - id: DeleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: GetProject
    intent: Get a project
    question: How do I look up a project by its UID?
  - id: GetAWSRoleConfig
    intent: Get AWS role config for a project
    question: What AWS account and external ID do I need to trust an IAM role for a project?
  - id: CloneProject
    intent: Clone a project
    question: How do I copy a project into a new billing account?
  - id: GetDeviceDfuHistory
    intent: Get a device's firmware update history
    question: What firmware updates has a device received?
  phrasing_ops: 45
  slug: blues-wireless-project-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Route operations
  name: Blues Route API
  phrasing_intents:
  - id: GetRoutes
    intent: List routes in a project
    question: Which data routing destinations are set up in my Notehub project?
  - id: CreateRoute
    intent: Create a data route
    question: How do I send device data to a cloud storage destination like AWS or Google Cloud?
  - id: DeleteRoute
    intent: Delete a route
    question: How do I remove a data route I no longer use?
  - id: GetRoute
    intent: Get one route
    question: What destination and settings does a specific route use?
  - id: UpdateRoute
    intent: Update a route
    question: How do I change the destination of an existing route?
  - id: GetRouteLogsByRoute
    intent: Get logs for a route
    question: What did a specific route log for a device over a date range?
  phrasing_ops: 6
  slug: blues-wireless-route-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Project Usage information related to events, route logs, sessions, and data usage
  name: Blues Usage API
  phrasing_intents:
  - id: GetDataUsage
    intent: Get data usage for a project
    question: How many bytes did my devices send in a project last month?
  - id: GetEventsUsage
    intent: Get events usage for a project
    question: How many events has my project received over a time period?
  - id: GetRouteLogsUsage
    intent: Get route logs usage for a project
    question: How much route log data has a route generated?
  - id: GetSessionsUsage
    intent: Get sessions usage for a project
    question: How many sessions has a device had in a time range?
  phrasing_ops: 4
  slug: blues-wireless-usage-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Webhook APIs for non-notecard event ingestion
  name: Blues Webhook API
  phrasing_intents:
  - id: CreateLegacyWebhookEvent
    intent: Send a legacy webhook event from a device
    question: How do I send a legacy webhook event from a device through the older endpoint?
  - id: UpdateLegacyWebhookSession
    intent: Open or update a legacy webhook session
    question: How do I open a legacy webhook session for a device?
  - id: CreateWebhookDeviceEventByProduct
    intent: Send a webhook event to a device via a webhook
    question: How do I send an event to a specific device through a webhook?
  - id: CreateWebhookEventByProduct
    intent: Send a webhook event to a webhook
    question: How do I send an event to a webhook without targeting a specific device?
  - id: GetWebhookSettingsByProduct
    intent: Get a webhook's settings
    question: What are the configuration settings of a webhook in a product?
  - id: UpdateWebhookSettingsByProduct
    intent: Update a webhook's settings
    question: How do I disable a webhook in a product?
  - id: GetWebhooks
    intent: List webhooks in a project
    question: Which webhooks exist in my project?
  - id: DeleteWebhook
    intent: Delete a webhook
    question: How do I delete a webhook?
  phrasing_ops: 11
  slug: blues-wireless-webhook-api
artifact_total: 61
collections:
- collection_type: postman
  name: Notehub alert API
  slug: postman-blues-wireless-alert-api
- collection_type: postman
  name: Notehub alert authorization API
  slug: postman-blues-wireless-authorization-api
- collection_type: postman
  name: Notehub alert billing_account API
  slug: postman-blues-wireless-billing-account-api
- collection_type: postman
  name: Notehub alert device API
  slug: postman-blues-wireless-device-api
- collection_type: postman
  name: Notehub alert event API
  slug: postman-blues-wireless-event-api
- collection_type: postman
  name: Notehub alert external devices API
  slug: postman-blues-wireless-external-devices-api
- collection_type: postman
  name: Notehub alert jobs API
  slug: postman-blues-wireless-jobs-api
- collection_type: postman
  name: Notehub alert monitor API
  slug: postman-blues-wireless-monitor-api
- collection_type: postman
  name: Notehub alert organization API
  slug: postman-blues-wireless-organization-api
- collection_type: postman
  name: Notehub alert project API
  slug: postman-blues-wireless-project-api
- collection_type: postman
  name: Notehub alert route API
  slug: postman-blues-wireless-route-api
- collection_type: postman
  name: Notehub alert usage API
  slug: postman-blues-wireless-usage-api
- collection_type: postman
  name: Notehub alert webhook API
  slug: postman-blues-wireless-webhook-api
- collection_type: open
  name: Notehub alert API
  slug: open-blues-wireless-alert-api
- collection_type: open
  name: Notehub alert authorization API
  slug: open-blues-wireless-authorization-api
- collection_type: open
  name: Notehub alert billing_account API
  slug: open-blues-wireless-billing-account-api
- collection_type: open
  name: Notehub alert device API
  slug: open-blues-wireless-device-api
- collection_type: open
  name: Notehub alert event API
  slug: open-blues-wireless-event-api
- collection_type: open
  name: Notehub alert external devices API
  slug: open-blues-wireless-external-devices-api
- collection_type: open
  name: Notehub alert jobs API
  slug: open-blues-wireless-jobs-api
- collection_type: open
  name: Notehub alert monitor API
  slug: open-blues-wireless-monitor-api
- collection_type: open
  name: Notehub alert organization API
  slug: open-blues-wireless-organization-api
- collection_type: open
  name: Notehub alert project API
  slug: open-blues-wireless-project-api
- collection_type: open
  name: Notehub alert route API
  slug: open-blues-wireless-route-api
- collection_type: open
  name: Notehub alert usage API
  slug: open-blues-wireless-usage-api
- collection_type: open
  name: Notehub alert webhook API
  slug: open-blues-wireless-webhook-api
common:
- group: other
  href: https://artifacts.apis.io/blues-wireless/capabilities/blues-wireless-capability-edges.yml
  title: Blues Business Capability Map
  type: CapabilityMap
  url: capabilities/blues-wireless-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/blues/overview
- group: agent
  href: https://artifacts.apis.io/blues-wireless/agentic-access/blues-wireless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blues-wireless-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blues-wireless/security/blues-wireless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blues-wireless-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blues-wireless/authentication/blues-wireless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blues-wireless-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://blues.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.blues.io
- group: docs
  title: ''
  type: Documentation
  url: https://dev.blues.io/api-reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blues
- group: company
  title: ''
  type: Blog
  url: https://dev.blues.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://dev.blues.io/blog/whats-new-in-notehub/
- group: commercial
  title: ''
  type: Pricing
  url: https://blues.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.notehub.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/buildwithblues
- group: other
  title: ''
  type: X
  url: https://twitter.com/buildwithblues
- group: build
  title: ''
  type: SDKs
  url: https://blues.github.io/opensource/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/blues-wireless/refs/heads/main/plans/blues-wireless-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/blues-wireless/refs/heads/main/rate-limits/blues-wireless-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/blues-wireless/refs/heads/main/finops/blues-wireless-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/blues-wireless/refs/heads/main/vocabulary/blues-wireless-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/blues-wireless/refs/heads/main/json-ld/blues-wireless-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blues/skills
created: '2026-06-12'
description: Blues (formerly Blues Wireless) is an IoT connectivity platform that provides hardware modules called Notecards and a cloud service called Notehub for routing device data from edge devices to cloud applications. The Notehub REST API enables developers to manage fleets of cellular, satellite, LoRa, and Wi-Fi connected devices across 130+ countries. Developers can use the API to retrieve device events, manage projects and fleets, configure routes to downstream cloud services, and monitor device health. Blues follows a consumption-based pricing model with no subscription fees, charging per ingressed event beyond a free monthly allowance bundled with each Notecard hardware purchase.
examples:
- key_count: 14
  name: Blues Notehub Api Examples
  slug: blues-wireless-notehub-api-examples
finops:
- has_sources: true
  method: derived
  name: Blues Finops
  primary_unit: event
  service_category: ''
  slug: blues-wireless-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blues-wireless.png
json_schemas:
- name: BillingAccount
  property_count: 3
  slug: blues-wireless-billing-account
- name: Device
  property_count: 20
  slug: blues-wireless-device
- name: Event
  property_count: 60
  slug: blues-wireless-event
- name: Firmware
  property_count: 11
  slug: blues-wireless-firmware
- name: Fleet
  property_count: 8
  slug: blues-wireless-fleet
- name: Job
  property_count: 7
  slug: blues-wireless-job
- name: Monitor
  property_count: 21
  slug: blues-wireless-monitor
- name: Note
  property_count: 7
  slug: blues-wireless-note
- name: Notefile
  property_count: 3
  slug: blues-wireless-notefile
- name: Project
  property_count: 6
  slug: blues-wireless-project
- name: HttpRoute
  property_count: 8
  slug: blues-wireless-route
jsonld:
- class_count: 0
  name: Blues Wireless Context
  property_count: 36
  slug: blues-wireless-context
layout: provider
modified: '2026-06-12'
name: Blues
nav: Providers
network: true
overview: 'Blues publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Alert API, Authorization API, Billing Account API, and 11 more. Tagged areas include IoT, Cellular, Connectivity, Device Management, and Fleet Management.


  The Blues catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blues'' developer surface includes authentication, documentation, engineering blog, changelog, pricing, and 17 more developer resources.'
plans:
- name: Blues Plans Pricing
  plan_count: 4
  slug: blues-wireless-plans-pricing
- name: Blues Price Estimates
  plan_count: 0
  slug: blues-wireless-price-estimates
random_paper: 22
rate_limits:
- limit_count: 3
  name: Blues Rate Limits
  slug: blues-wireless-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Blues — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: blues-wireless-jsonschema-spectral-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.57
  coverage:
    artifact_dirs: 26
    catalog_earned: 75.3
    catalog_earned_first_party: 12.0
    catalog_gap: 39.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 74.5
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/blues-wireless/blues-wireless-2026-06-20T173533.png
security:
- kind: authentication
  name: Blues Authentication
  slug: blues-wireless-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Blues Domain Security
  slug: blues-wireless-domain-security
  summary_line: TLSv1.3 · DMARC
slug: blues-wireless
tags:
- IoT
- Cellular
- Connectivity
- Device Management
- Fleet Management
- Satellite
- LoRA
- Wi-Fi
- Notecard
- Notehub
website: https://blues.com
---
