---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: quarter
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 11
  name: evcc (self-hosted) Agentic Access
  operation_count: 89
  slug: evcc-agentic-access
  summary_line: 89 operations · 73 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://demo.evcc.io/api
  baseurl_source: declared
  description: The auth API from evcc (self-hosted) — 5 operation(s) for auth.
  name: evcc (self-hosted) Auth API
  phrasing_intents:
  - id: login
    intent: Log in as administrator
    question: How do I get an authorization cookie to call the protected endpoints?
  - id: logout
    intent: Log out and clear the cookie
    question: How do I log out and delete my authorization cookie?
  - id: changePassword
    intent: Change the admin password
    question: How do I change the administrator password?
  - id: getAuthStatus
    intent: Check whether I am logged in
    question: Am I currently logged in as administrator?
  - id: getApiKeyStatus
    intent: Check whether an API key exists
    question: Has an API key been generated yet?
  - id: regenerateApiKey
    intent: Generate or rotate the API key
    question: How do I get a fresh API key that replaces the old one?
  phrasing_ops: 6
  slug: evcc-auth-api
- baseURL: https://demo.evcc.io/api
  baseurl_source: declared
  description: The battery API from evcc (self-hosted) — 12 operation(s) for battery.
  name: evcc (self-hosted) Battery API
  phrasing_intents:
  - id: setBatteryDischargeControl
    intent: Prevent battery discharge during fast charging
    question: How do I stop my home battery from discharging while my car is fast charging?
  - id: setBatteryGridDischarge
    intent: Allow battery to discharge to the grid
    question: Can my home battery export energy back to the grid?
  - id: removeBatteryGridChargeLimit
    intent: Remove the battery grid charge limit
    question: How do I remove the limit on charging the battery from the grid?
  - id: setBatteryGridChargeLimit
    intent: Charge battery from the grid below a cost
    question: How do I charge my home battery from the grid when electricity is cheap?
  - id: removeBatteryGridDischargeLimit
    intent: Remove the battery grid discharge limit
    question: How do I remove the limit on discharging the battery to the grid?
  - id: setBatteryGridDischargeLimit
    intent: Discharge battery to the grid above a price
    question: Can my battery export energy to the grid when export prices are high?
  - id: disableExternalBatteryControl
    intent: Restore evcc's default battery control
    question: How do I stop external control and go back to evcc's default battery behavior?
  - id: setExternalBatteryMode
    intent: Externally control all batteries
    question: Can an external system take over control of every controllable battery?
  phrasing_ops: 12
  slug: evcc-battery-api
- baseURL: https://demo.evcc.io/api
  baseurl_source: declared
  description: The db API from evcc (self-hosted) — 5 operation(s) for db.
  name: evcc (self-hosted) Db API
  phrasing_intents:
  - id: downloadBackup
    intent: Download the database backup
    question: How do I download the SQLite database as a backup file?
  - id: restoreBackup
    intent: Restore the database from a backup
    question: How do I restore the database from a previously downloaded backup?
  - id: resetDatabase
    intent: Reset the database selectively
    question: How do I delete charging sessions, settings or remote access data from the database?
  - id: deleteEnergyMetrics
    intent: Delete energy metrics
    question: How do I remove energy usage records for a time range?
  - id: deleteTariffMetrics
    intent: Delete tariff metrics
    question: How do I clear tariff values recorded in a time range?
  phrasing_ops: 5
  slug: evcc-db-api
- baseURL: https://demo.evcc.io/api
  baseurl_source: declared
  conformant_ops: 3
  description: The experimental API from evcc (self-hosted) — 6 operation(s) for experimental.
  name: evcc (self-hosted) Experimental API
  phrasing_intents:
  - id: setBatteryGridDischarge
    intent: Allow the battery to export to the grid
    question: How do I let my home battery feed energy back to the grid?
  - id: setSolarAdjusted
    intent: Adjust the solar forecast
    question: Can I correct the solar forecast with today's actual production?
  - id: setOptimizerAutomatic
    intent: Let the optimizer control battery and loadpoints
    question: Can the optimizer directly control the battery instead of just advising?
  - id: getEnergyHistory
    intent: Get aggregated energy history
    question: How much energy did my home use over a period?
  - id: getEnergyFlow
    intent: Get energy flow from sources to sinks
    question: Which energy sources fed my home and loadpoints over a period?
  - id: getTariffHistory
    intent: Get tariff history
    question: What electricity tariffs did I pay over a period?
  phrasing_ops: 6
  slug: evcc-experimental-api
- baseURL: https://demo.evcc.io/api
  baseurl_source: declared
  description: The general API from evcc (self-hosted) — 9 operation(s) for general.
  name: evcc (self-hosted) General API
  phrasing_intents:
  - id: setGridExportLimit
    intent: Set a static grid export power limit
    question: How do I cap how much power my solar exports to the grid?
  - id: setOnboarding
    intent: Mark onboarding setup as done
    question: How do I mark the setup wizard as finished?
  - id: removeGlobalSmartFeedInPriorityLimit
    intent: Remove the feed-in priority limit for all chargers
    question: How do I lift the feed-in priority limit across every loadpoint?
  - id: setGlobalSmartFeedInPriorityLimit
    intent: Set a feed-in priority limit for all chargers
    question: How do I set a feed-in priority limit for every charger at once?
  - id: setCurrency
    intent: Set the currency for prices and savings
    question: Is it possible to show prices and savings in a different currency?
  - id: setCountry
    intent: Set the site country
    question: How do I change the country setting so hints show the right defaults?
  - id: setGridConnection
    intent: Set the grid connection type
    question: Which setting do I use for the three-phase four-wire grid?
  - id: removeGlobalSmartCostLimit
    intent: Remove the smart charging cost limit for all chargers
    question: How do I lift the smart charging cost limit across every loadpoint?
  phrasing_ops: 9
  slug: evcc-general-api
- baseURL: https://demo.evcc.io/api
  baseurl_source: declared
  description: The loadpoints API from evcc (self-hosted) — 29 operation(s) for loadpoints.
  name: evcc (self-hosted) Loadpoints API
  phrasing_intents:
  - id: setLoadpointAlwaysCharge
    intent: Always charge a loadpoint
    question: How do I make a loadpoint charge continuously at minimum power?
  - id: setLoadpointBatteryBoost
    intent: Enable or disable battery boost on a loadpoint
    question: Can a loadpoint draw extra power from the home battery?
  - id: setLoadpointBatteryBoostLimit
    intent: Set the SoC limit for battery boost
    question: What SoC does battery boost stop at?
  - id: setLoadpointDisableDelay
    intent: Set the delay before smart charging stops
    question: How long does smart charging keep going after the grid draw drops?
  - id: setLoadpointDisableThreshold
    intent: Set the grid draw power that stops smart charging
    question: At what grid draw does smart charging stop?
  - id: setLoadpointEnableDelay
    intent: Set the delay before smart charging starts
    question: How long does smart charging wait before starting?
  - id: setLoadpointEnableThreshold
    intent: Set the surplus power that starts smart charging
    question: At what surplus power does smart charging begin?
  - id: setLoadpointEnergyLimit
    intent: Set an energy limit for a loadpoint
    question: Can I cap how much energy a guest vehicle draws on a loadpoint?
  phrasing_ops: 30
  slug: evcc-loadpoints-api
- baseURL: https://demo.evcc.io/api
  baseurl_source: declared
  conformant_ops: 1
  description: The sessions API from evcc (self-hosted) — 3 operation(s) for sessions.
  name: evcc (self-hosted) Sessions API
  phrasing_intents:
  - id: updateSession
    intent: Update a charging session
    question: How do I record a vehicle's odometer reading from a charging session?
  - id: deleteSession
    intent: Delete a charging session
    question: How do I remove a charging session?
  - id: getGridSessions
    intent: List grid limitation events
    question: What grid limitation events has the HEMS recorded?
  - id: getSessions
    intent: List charging sessions
    question: What charging sessions have been recorded?
  phrasing_ops: 4
  slug: evcc-sessions-api
- baseURL: https://demo.evcc.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: The state API from evcc (self-hosted) — 1 operation(s) for state.
  name: evcc (self-hosted) State API
  phrasing_intents:
  - id: getState
    intent: Get the complete system state
    question: What is the current state of my EV charging system?
  phrasing_ops: 1
  slug: evcc-state-api
- baseURL: https://demo.evcc.io/api
  baseurl_source: declared
  description: The system API from evcc (self-hosted) — 5 operation(s) for system.
  name: evcc (self-hosted) System API
  phrasing_intents:
  - id: setTelemetryStatus
    intent: Turn telemetry on or off
    question: How do I turn telemetry on or off?
  - id: getSystemLogs
    intent: Read system log lines
    question: What are the latest system log lines?
  - id: getLogAreas
    intent: List log areas
    question: Which log areas are available?
  - id: clearCache
    intent: Clear cached data
    question: How do I clear all cached data?
  - id: shutdownSystem
    intent: Shut down evcc
    question: How do I shut down the evcc instance?
  phrasing_ops: 5
  slug: evcc-system-api
- baseURL: https://demo.evcc.io/api
  baseurl_source: declared
  description: The tariffs API from evcc (self-hosted) — 1 operation(s) for tariffs.
  name: evcc (self-hosted) Tariffs API
  phrasing_intents:
  - id: getTariffInfo
    intent: Get electricity prices or emissions for a tariff type
    question: What are the electricity prices for the next hours?
  phrasing_ops: 1
  slug: evcc-tariffs-api
- baseURL: https://demo.evcc.io/api
  baseurl_source: declared
  description: The vehicles API from evcc (self-hosted) — 10 operation(s) for vehicles.
  name: evcc (self-hosted) Vehicles API
  phrasing_intents:
  - id: setVehicleSocLimit
    intent: Set a maximum charge level
    question: How do I cap how full my car charges?
  - id: setVehicleMinSoc
    intent: Set a minimum charge level
    question: How do I make my car fast-charge down to a minimum SoC?
  - id: deleteVehicleMode
    intent: Reset a vehicle's charge mode
    question: How do I clear a vehicle's charge mode so it keeps the loadpoint's setting?
  - id: setVehicleMode
    intent: Set a vehicle's charge mode
    question: How do I choose which charge mode a vehicle uses when it connects?
  - id: deleteVehicleAlwaysCharge
    intent: Reset a vehicle's always-charge setting
    question: How do I turn off always-charge on a vehicle so it follows the loadpoint?
  - id: setVehicleAlwaysCharge
    intent: Set a vehicle's always-charge setting
    question: How do I make a vehicle always charge when it's connected?
  - id: updateVehicleRepeatingPlans
    intent: Update a vehicle's repeating charging plans
    question: How do I change the repeating charging plans for a vehicle?
  - id: deleteVehicleSocPlan
    intent: Delete a SoC-based charging plan
    question: How do I remove a charging plan that targets a specific SoC?
  phrasing_ops: 10
  slug: evcc-vehicles-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/evcc/capabilities/evcc-capability-edges.yml
  title: evcc (self-hosted) Business Capability Map
  type: CapabilityMap
  url: capabilities/evcc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/evcc/agentic-access/evcc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evcc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/evcc/rules/evcc-rules.yml
  title: ''
  type: Spectral
  url: rules/evcc-rules.yml
- group: design
  href: https://artifacts.apis.io/evcc/json-ld/evcc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evcc-context.jsonld
- group: design
  href: https://artifacts.apis.io/evcc/vocabulary/evcc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evcc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/evcc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/evcc/data-model/evcc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evcc-data-model.yml
- group: design
  href: https://artifacts.apis.io/evcc/components/evcc-components.yml
  title: ''
  type: Components
  url: components/evcc-components.yml
- group: auth
  href: https://artifacts.apis.io/evcc/authentication/evcc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evcc-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.evcc.io/
- group: design
  href: https://artifacts.apis.io/evcc/lifecycle/evcc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evcc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evcc/errors/evcc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evcc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evcc/conformance/evcc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evcc-conformance.yml
- group: other
  href: https://artifacts.apis.io/evcc/overlays/evcc-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/evcc-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/evcc/llms/evcc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evcc-llms.txt
- group: other
  href: https://artifacts.apis.io/evcc/hosts/evcc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evcc-hosts.yml
- group: other
  href: https://artifacts.apis.io/evcc/vendors/evcc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evcc-vendors.yml
- group: build
  href: https://artifacts.apis.io/evcc/packages/evcc-packages.yml
  title: ''
  type: SDKs
  url: packages/evcc-packages.yml
- group: build
  href: https://artifacts.apis.io/evcc/packages/evcc-packages.yml
  title: ''
  type: Packages
  url: packages/evcc-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.evcc.io/de/features/plans
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.qrserver.com/v1/create-qr-code/?color=000000\&bgcolor=FFFFFF\&data=evcc%3A%2F%2Fserver%3Furl%3Dhttps%3A%2F%2Fdemo.evcc.io%26title%3DDemo%2520Server%26username%3Dadmin%26password%3Dsecret\&qzone=1\&margin=0\&size=150x150\&ecc=L
- group: auth
  href: https://artifacts.apis.io/evcc/security/evcc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evcc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evcc.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evcc.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.evcc.io/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.evcc.io/de/installation
- group: company
  title: ''
  type: Blog
  url: https://docs.evcc.io/de/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evcc-io
- group: operate
  title: ''
  type: Support
  url: https://github.com/evcc-io/evcc/issues
created: '2026-10-28'
description: evcc is an open-source, self-hosted smart charging solution for electric vehicles. It intelligently manages charging by coordinating wallboxes, heat pumps, home batteries, and solar surplus, supporting a wide range of manufacturers. Users retain full control and ownership of their data, with community-driven development and extensive integrations. A public demo API is available at https://demo.evcc.io/api, and comprehensive documentation is hosted at docs.evcc.io.
image: https://evcc.io/favicon.ico
json_schemas:
- name: AlwaysCharge
  property_count: 0
  slug: evcc-always-charge
- name: ChangePassword
  property_count: 2
  slug: evcc-change-password
- name: ChargingSessions
  property_count: 0
  slug: evcc-charging-sessions
- name: Flow
  property_count: 5
  slug: evcc-flow
- name: GridSessions
  property_count: 0
  slug: evcc-grid-sessions
- name: Id
  property_count: 0
  slug: evcc-id
- name: LogAreas
  property_count: 0
  slug: evcc-log-areas
- name: OnboardingState
  property_count: 2
  slug: evcc-onboarding-state
- name: Password
  property_count: 0
  slug: evcc-password
- name: PlanRates
  property_count: 4
  slug: evcc-plan-rates
- name: PlanStrategy
  property_count: 2
  slug: evcc-plan-strategy
- name: Rates
  property_count: 0
  slug: evcc-rates
- name: RepeatingPlan
  property_count: 5
  slug: evcc-repeating-plan
- name: State
  property_count: 88
  slug: evcc-state
- name: StaticEnergyPlan
  property_count: 2
  slug: evcc-static-energy-plan
- name: VehicleTitle
  property_count: 0
  slug: evcc-vehicle-title
jsonld:
- class_count: 75
  name: Evcc Context
  property_count: 313
  slug: evcc-context
layout: provider
modified: '2026-10-28'
name: evcc (self-hosted)
nav: Providers
network: true
overview: 'evcc (self-hosted) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Auth API, Battery API, Db API, and 8 more. Tagged areas include Company, Electric Vehicles, Smart Charging, Open Source, and Energy Management.


  The evcc (self-hosted) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  evcc (self-hosted)''s developer surface includes authentication, pricing, documentation, API reference, getting-started guide, engineering blog, support, and 22 more developer resources.'
plans:
- name: evcc (self-hosted) Plans Pricing
  plan_count: 0
  slug: evcc-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: evcc (self-hosted) Rate Limits
  slug: evcc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: evcc (self-hosted) API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: evcc-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 13.2
      score: 8.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.65
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 73.7
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evcc/evcc-2026-11-03T131649.png
security:
- kind: authentication
  name: evcc (self-hosted) Authentication
  slug: evcc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: evcc (self-hosted) Domain Security
  slug: evcc-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: evcc-auth-flow
  slug: evcc-auth-flow
  url: https://artifacts.apis.io/evcc/skills/evcc-auth-flow.md
- name: get-state
  slug: evcc-get-state
  url: https://artifacts.apis.io/evcc/skills/evcc-get-state.md
slug: evcc
tags:
- Company
- Electric Vehicles
- Smart Charging
- Open Source
- Energy Management
- Home Automation
website: https://evcc.io/
---
