---
access_model:
  confidence: medium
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
  - security
  trial: true
  try_now: true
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Cronitor Agentic Access
  operation_count: 72
  slug: cronitor-agentic-access
  summary_line: 72 operations · 39 acting
api_count: 1
apis:
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The Groups API from Cronitor — 3 operation(s) for groups.
  name: Cronitor Groups API
  phrasing_intents:
  - id: groups_retrieve
    intent: List monitor groups
    question: Which monitor groups do I have?
  - id: groups_create
    intent: Create a monitor group
    question: How do I group monitors together?
  - id: groups_retrieve_2
    intent: Get a monitor group
    question: What is the configuration of one monitor group?
  - id: groups_update
    intent: Update a monitor group
    question: How do I rename a monitor group?
  - id: groups_destroy
    intent: Delete a monitor group
    question: How do I delete a monitor group?
  - id: groups_pause_retrieve
    intent: Check a monitor group's pause status
    question: Is a monitor group currently paused?
  - id: groups_pause_retrieve_2
    intent: Pause a monitor group for a set number of hours
    question: How do I silence alerts for a monitor group during maintenance for a few hours?
  phrasing_ops: 7
  slug: cronitor-groups-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The Notifications API from Cronitor — 2 operation(s) for notifications.
  name: Cronitor Notifications API
  phrasing_intents:
  - id: notifications_retrieve
    intent: List notification settings
    question: What notification settings are configured for my monitors?
  - id: notifications_create
    intent: Create a notification setting
    question: How do I add a new notification rule for a monitor?
  - id: notifications_retrieve_2
    intent: Get one notification setting
    question: What does a specific notification setting contain?
  - id: notifications_update
    intent: Update a notification setting
    question: How do I change an existing notification rule?
  - id: notifications_destroy
    intent: Delete a notification setting
    question: How do I remove a notification rule?
  phrasing_ops: 5
  slug: cronitor-notifications-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The aggregates API from Cronitor — 1 operation(s) for aggregates.
  name: Cronitor Aggregates API
  phrasing_intents:
  - id: aggregates_retrieve
    intent: Get aggregate metrics for monitors and heartbeats
    question: What are the aggregate metrics across all my monitors and heartbeats?
  phrasing_ops: 1
  slug: cronitor-aggregates-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The environments API from Cronitor — 2 operation(s) for environments.
  name: Cronitor Environments API
  phrasing_intents:
  - id: environments_retrieve
    intent: List monitor environments
    question: Which environments are defined for my monitors?
  - id: environments_create
    intent: Create a monitor environment
    question: How do I add a new environment like staging or production?
  - id: environments_retrieve_2
    intent: Get a monitor environment
    question: What are the settings of one monitor environment?
  - id: environments_update
    intent: Update a monitor environment
    question: How do I rename an existing monitor environment?
  - id: environments_destroy
    intent: Delete a monitor environment
    question: How do I remove an environment I no longer monitor?
  phrasing_ops: 5
  slug: cronitor-environments-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The integrations API from Cronitor — 4 operation(s) for integrations.
  name: Cronitor Integrations API
  phrasing_intents:
  - id: integrations_retrieve
    intent: List integrations
    question: Which integrations are connected to my Cronitor account?
  - id: integrations_create
    intent: Create an integration
    question: How do I connect a new integration to Cronitor?
  - id: integrations_destroy
    intent: Remove an integration
    question: How do I disconnect an integration?
  - id: integrations_connect_create
    intent: Connect an integration
    question: How do I connect an integration using the connect endpoint?
  - id: integrations_connect_retrieve
    intent: Look up an integration by connect token
    question: How do I look up an integration using its connect token?
  - id: integrations_services_retrieve
    intent: List the integrations monitor services
    question: What integrations services are available on my Cronitor account?
  phrasing_ops: 6
  slug: cronitor-integrations-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The issues API from Cronitor — 3 operation(s) for issues.
  name: Cronitor Issues API
  phrasing_intents:
  - id: issues_list
    intent: List incidents and issues
    question: Which cron jobs or heartbeats are currently in an issue?
  - id: issues_create
    intent: Create an incident
    question: How do I open a new incident for a monitor?
  - id: issues_retrieve
    intent: Get an incident
    question: What state and updates are recorded on a specific incident?
  - id: issues_update
    intent: Update an incident
    question: How do I resolve an incident I already opened?
  - id: issues_destroy
    intent: Delete an incident
    question: Can I delete an incident I opened by mistake?
  - id: issues_bulk_create
    intent: Assign, change state or delete incidents in bulk
    question: How do I reassign several incidents to a teammate at once?
  phrasing_ops: 6
  slug: cronitor-issues-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The keys API from Cronitor — 2 operation(s) for keys.
  name: Cronitor Keys API
  phrasing_intents:
  - id: keys_list
    intent: List API keys
    question: Which API keys have I created for Cronitor?
  - id: keys_create
    intent: Create an API key
    question: How do I generate a new API key for my cron jobs?
  - id: keys_retrieve
    intent: Get an API key
    question: What scopes does a given API key have?
  - id: keys_update
    intent: Rename or change an API key
    question: Can I rename an existing API key?
  - id: keys_destroy
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 5
  slug: cronitor-keys-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The maintenance_windows API from Cronitor — 2 operation(s) for maintenance_windows.
  name: Cronitor Maintenance Windows API
  phrasing_intents:
  - id: maintenance_windows_list
    intent: List maintenance windows
    question: Which maintenance windows are scheduled on my Cronitor account?
  - id: maintenance_windows_create
    intent: Create a maintenance window
    question: How do I schedule downtime for monitors?
  - id: maintenance_windows_retrieve
    intent: Get a maintenance window
    question: What start and end times does a maintenance window have?
  - id: maintenance_windows_update
    intent: Replace a maintenance window
    question: How do I fully replace a maintenance window's schedule?
  - id: maintenance_windows_partial_update
    intent: Change part of a maintenance window
    question: Can I extend just the end time of a maintenance window?
  - id: maintenance_windows_destroy
    intent: Delete a maintenance window
    question: How do I cancel a maintenance window?
  phrasing_ops: 6
  slug: cronitor-maintenance-windows-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The metrics API from Cronitor — 1 operation(s) for metrics.
  name: Cronitor Metrics API
  phrasing_intents:
  - id: metrics_retrieve
    intent: Get monitoring metrics
    question: How do I pull the latest metrics for my monitors?
  phrasing_ops: 1
  slug: cronitor-metrics-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The monitors API from Cronitor — 5 operation(s) for monitors.
  name: Cronitor Monitors API
  phrasing_intents:
  - id: monitors_retrieve
    intent: List monitors
    question: Which cron jobs and websites are being monitored across my account?
  - id: monitors_create
    intent: Create a monitor
    question: How do I create a cron job monitor that alerts after a certain number of failures?
  - id: monitors_update
    intent: Create or update monitors
    question: How do I upsert monitors by key in one request?
  - id: monitors_destroy
    intent: Delete several monitors
    question: How do I delete a batch of monitors by key?
  - id: monitors_retrieve_2
    intent: Get one monitor
    question: What are the settings of a single monitor?
  - id: monitors_destroy_2
    intent: Delete one monitor
    question: How do I delete a single monitor by its key?
  - id: monitors_pause_retrieve
    intent: Pause a monitor indefinitely
    question: How do I pause a monitor so it stops alerting for now?
  - id: monitors_pause_retrieve_2
    intent: Pause a monitor for a set number of hours
    question: How do I pause a monitor for exactly 24 hours?
  phrasing_ops: 9
  slug: cronitor-monitors-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The search API from Cronitor — 1 operation(s) for search.
  name: Cronitor Search API
  phrasing_intents:
  - id: search_retrieve
    intent: Search monitors by job, check, heartbeat or tag
    question: How do I find a heartbeat monitor by its name?
  phrasing_ops: 1
  slug: cronitor-search-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The site_errors API from Cronitor — 2 operation(s) for site_errors.
  name: Cronitor Site Errors API
  phrasing_intents:
  - id: site_errors_list
    intent: List site errors
    question: Which websites or APIs have errors recorded in Cronitor?
  - id: site_errors_retrieve
    intent: Get a site error
    question: What details are recorded for one site error?
  phrasing_ops: 2
  slug: cronitor-site-errors-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The sites API from Cronitor — 3 operation(s) for sites.
  name: Cronitor Sites API
  phrasing_intents:
  - id: sites_list
    intent: List Real User Monitoring sites
    question: Which Real User Monitoring sites do I have set up?
  - id: sites_create
    intent: Create a Real User Monitoring site
    question: How do I start monitoring a website with Real User Monitoring?
  - id: sites_retrieve
    intent: Get a Real User Monitoring site
    question: What sampling and filtering settings does one RUM site use?
  - id: sites_update
    intent: Update a Real User Monitoring site
    question: Can I change the sampling rate of an existing RUM site?
  - id: sites_destroy
    intent: Delete a Real User Monitoring site
    question: How do I stop monitoring a website by deleting its RUM site?
  - id: sites_query_create
    intent: Query Real User Monitoring sites
    question: Can I find RUM sites by name with a query?
  phrasing_ops: 6
  slug: cronitor-sites-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The statuspage_components API from Cronitor — 2 operation(s) for statuspage_components.
  name: Cronitor Statuspage Components API
  phrasing_intents:
  - id: statuspage_components_list
    intent: List status page components
    question: Which components make up a status page?
  - id: statuspage_components_create
    intent: Add a component to a status page
    question: How do I add a monitor to a status page?
  - id: statuspage_components_retrieve
    intent: Get a status page component
    question: What monitor and status does a status page component track?
  - id: statuspage_components_update
    intent: Update a status page component
    question: How do I change the monitor a status page component points to?
  - id: statuspage_components_destroy
    intent: Remove a status page component
    question: How do I take a component off a status page?
  phrasing_ops: 5
  slug: cronitor-statuspage-components-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: The statuspages API from Cronitor — 2 operation(s) for statuspages.
  name: Cronitor Statuspages API
  phrasing_intents:
  - id: statuspages_list
    intent: List status pages
    question: Which status pages do I have set up?
  - id: statuspages_create
    intent: Create a status page
    question: How do I publish a status page for my website?
  - id: statuspages_retrieve
    intent: Get a status page
    question: What are the settings of one status page?
  - id: statuspages_update
    intent: Update a status page
    question: How do I change the logo or website URL on a status page?
  - id: statuspages_destroy
    intent: Delete a status page
    question: How do I remove a status page I no longer need?
  phrasing_ops: 5
  slug: cronitor-statuspages-api
- baseURL: https://cronitor.io/api/monitors
  baseurl_source: declared
  description: Send events from jobs and heartbeats. Served from cronitor.link.
  name: Cronitor Telemetry API
  phrasing_intents:
  - id: telemetry_send
    intent: Record a job or heartbeat tick
    question: How do I send a heartbeat tick for a monitor?
  - id: telemetry_send_post
    intent: Post a job or heartbeat event
    question: Can I POST a job run event with metrics and exit code?
  phrasing_ops: 2
  slug: cronitor-telemetry-api
artifact_total: 37
collections:
- collection_type: open
  name: Cronitor Groups and Notifications Cronitor Telemetry API API
  slug: open-cronitor-cronitor-telemetry-api-api
- collection_type: open
  name: Cronitor and Notifications Cronitor Telemetry API Groups API
  slug: open-cronitor-groups-api
- collection_type: open
  name: Cronitor Groups and Notifications Cronitor Telemetry API Monitors API
  slug: open-cronitor-monitors-api
- collection_type: open
  name: Cronitor Groups and Cronitor Telemetry API Notifications API
  slug: open-cronitor-notifications-api
- collection_type: open
  name: Cronitor Groups and Notifications Cronitor Telemetry API P API
  slug: open-cronitor-p-api
- collection_type: open
  name: Cronitor Groups and Notifications Cronitor Telemetry API Search API
  slug: open-cronitor-search-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cronitor/overview
- group: other
  href: https://artifacts.apis.io/cronitor/capabilities/cronitor-capability-edges.yml
  title: Cronitor Business Capability Map
  type: CapabilityMap
  url: capabilities/cronitor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cronitor/agentic-access/cronitor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cronitor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cronitor/security/cronitor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cronitor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cronitor/authentication/cronitor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cronitor-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cronitor.io
- group: docs
  title: ''
  type: Documentation
  url: https://cronitor.io/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cronitorio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cronitor
- group: company
  title: ''
  type: Blog
  url: https://cronitor.io/cronicle
- group: commercial
  title: ''
  type: Pricing
  url: https://cronitor.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cronitor.io
- group: other
  title: ''
  type: X
  url: https://x.com/cronitorio
- group: commercial
  href: https://artifacts.apis.io/cronitor/plans/cronitor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cronitor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cronitor/rate-limits/cronitor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cronitor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cronitor/finops/cronitor-finops.yml
  title: ''
  type: FinOps
  url: finops/cronitor-finops.yml
- group: design
  href: https://artifacts.apis.io/cronitor/vocabulary/cronitor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cronitor-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cronitor/json-ld/cronitor-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/cronitor-context.jsonld
- group: docs
  href: https://artifacts.apis.io/cronitor/json-schema/cronitor-monitor-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cronitor-monitor-schema.json
- group: docs
  href: https://artifacts.apis.io/cronitor/json-schema/cronitor-telemetry-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cronitor-telemetry-event-schema.json
- group: docs
  href: https://artifacts.apis.io/cronitor/json-schema/cronitor-notification-list-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cronitor-notification-list-schema.json
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cronitorio/agent-skills
created: '2026-06-12'
description: Cronitor is a cron job and scheduled task monitoring platform that provides developers with instant alerts when jobs fail, run too long, or don't run at all. The platform offers a REST API for creating and managing monitors, recording job telemetry events, and configuring alert policies across teams. Cronitor supports job monitoring, heartbeat monitoring, website uptime checks, and Real User Monitoring (RUM), all accessible via a versioned HTTP API using Basic Auth with scoped API keys. SDKs are available for Python, Node.js, Ruby, PHP, Java, Go, and other languages through the cronitorio GitHub organization.
examples:
- key_count: 3
  name: Cronitor Create Monitor Example
  slug: cronitor-create-monitor-example
- key_count: 3
  name: Cronitor List Monitors Example
  slug: cronitor-list-monitors-example
- key_count: 2
  name: Cronitor Telemetry Event Example
  slug: cronitor-telemetry-event-example
finops:
- has_sources: true
  method: generated
  name: Cronitor Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: cronitor-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cronitor.png
json_schemas:
- name: Cronitor Monitor
  property_count: 26
  slug: cronitor-monitor
- name: Cronitor Notification List
  property_count: 8
  slug: cronitor-notification-list
- name: Cronitor Telemetry Event
  property_count: 7
  slug: cronitor-telemetry-event
jsonld:
- class_count: 6
  name: Cronitor Context
  property_count: 38
  slug: cronitor-context
layout: provider
mcp_servers:
- description: Remote MCP server at cronitor.io over HTTP.
  name: Cronitor MCP Server
  slug: cronitor
modified: '2026-09-16'
name: Cronitor
nav: Providers
network: true
overview: 'Cronitor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Groups API, Notifications API, Aggregates API, and 13 more. Tagged areas include Monitoring, Cron Jobs, Scheduled Tasks, Alerting, and Uptime.


  The Cronitor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cronitor''s developer surface includes authentication, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Cronitor Plans Pricing
  plan_count: 3
  slug: cronitor-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Cronitor Rate Limits
  slug: cronitor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cronitor — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cronitor-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 38.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.1
  coverage:
    artifact_dirs: 23
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 63.3
    developer_ergonomics: 28.4
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/cronitor/cronitor-2026-06-20T175236.png
security:
- kind: authentication
  name: Cronitor Authentication
  slug: cronitor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cronitor Domain Security
  slug: cronitor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cronitor
tags:
- Monitoring
- Cron Jobs
- Scheduled Tasks
- Alerting
- Uptime
- Telemetry
- Status Pages
- Scheduling
website: https://cronitor.io
---
