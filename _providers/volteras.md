---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: Volteras Agentic Access
  operation_count: 50
  slug: volteras-agentic-access
  summary_line: 50 operations · 24 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Accounts API from Volteras — 4 operation(s) for accounts.
  name: Volteras Accounts API
  phrasing_intents:
  - id: list_accounts_v1_accounts_get
    intent: List connected vehicle accounts
    question: Which vehicle accounts are connected to my organization?
  - id: get_account_v1_accounts__account_id__get
    intent: Get a connected account
    question: What are the details of one connected vehicle account?
  - id: action_connect_v1_accounts_connect_post
    intent: Generate a vehicle account connection URL
    question: How do I let a user connect their vehicle account?
  - id: action_disconnect_v1_accounts__account_id__disconnect_post
    intent: Disconnect a vehicle account
    question: How do I disconnect a vehicle account?
  phrasing_ops: 4
  slug: volteras-accounts-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Authentication API from Volteras — 2 operation(s) for authentication.
  name: Volteras Authentication API
  phrasing_intents:
  - id: auth_token_v1_oauth2_token_post
    intent: Request an OAuth 2.0 access token
    question: How do I get an access token for the Volteras API?
  - id: test_token_v1_oauth2_test_token_post
    intent: Validate an access token
    question: How do I check that my access token is valid?
  phrasing_ops: 2
  slug: volteras-authentication-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Rate Limit API from Volteras — 1 operation(s) for rate limit.
  name: Volteras Rate Limit API
  phrasing_intents:
  - id: get_rate_limits_v1_rate_limits_get
    intent: Get rate limits for an entity
    question: What rate limits apply to a specific vehicle?
  phrasing_ops: 1
  slug: volteras-rate-limit-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Tags API from Volteras — 2 operation(s) for tags.
  name: Volteras Tags API
  phrasing_intents:
  - id: add_tag_to_entity_v1_tags_post
    intent: Add a tag to a vehicle or battery
    question: How do I tag a vehicle with a fleet id?
  - id: remove_tag_from_entity_v1_tags_delete
    intent: Remove a tag from a vehicle or battery
    question: How do I remove a tag from a vehicle?
  - id: get_tags_v1_tags__entity_type___entity_id__get
    intent: List tags on a vehicle or battery
    question: What tags are attached to a vehicle?
  phrasing_ops: 3
  slug: volteras-tags-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Alerts API from Volteras — 1 operation(s) for vehicle alerts.
  name: Volteras Vehicle Alerts API
  phrasing_intents:
  - id: get_vehicle_alerts_v1_vehicles__vehicle_id__alerts_get
    intent: List a vehicle's alerts
    question: What alerts have been raised for a vehicle?
  phrasing_ops: 1
  slug: volteras-vehicle-alerts-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Charging History API from Volteras — 2 operation(s) for vehicle charging history.
  name: Volteras Vehicle Charging History API
  phrasing_intents:
  - id: list_vehicle_charging_history_v1_vehicles__vehicle_id__charging_history_get
    intent: List a vehicle's charging history
    question: How do I see all the charging sessions for one EV?
  - id: get_vehicle_charging_history_v1_vehicles__vehicle_id__charging_history__vehicle_charging_session_id__get
    intent: Get one vehicle charging session
    question: How do I look up a single charging session by its ID?
  phrasing_ops: 2
  slug: volteras-vehicle-charging-history-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Charging Schedule API from Volteras — 2 operation(s) for vehicle charging schedule.
  name: Volteras Vehicle Charging Schedule API
  phrasing_intents:
  - id: list_vehicle_departure_times_v1_vehicles__vehicle_id__departure_times_get
    intent: List a vehicle's departure times
    question: When does a particular vehicle need to be ready to drive?
  - id: list_charging_windows_v1_vehicles__vehicle_id__charging_windows_get
    intent: List a vehicle's charging windows
    question: When are the off-peak charging windows set for a vehicle?
  phrasing_ops: 2
  slug: volteras-vehicle-charging-schedule-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Command Executions API from Volteras — 15 operation(s) for vehicle command executions.
  name: Volteras Vehicle Command Executions API
  phrasing_intents:
  - id: list_vehicle_command_executions_v1_vehicles__vehicle_id__command_executions_get
    intent: List a vehicle's command executions
    question: What command executions have been sent to a vehicle?
  - id: get_vehicle_command_execution_v1_vehicles__vehicle_id__command_executions__vehicle_command_execution_id__get
    intent: Get a vehicle command execution
    question: Did a command sent to a vehicle succeed?
  - id: action_actuate_front_trunk_v1_vehicles__vehicle_id__command_execution_actuate_front_trunk_post
    intent: Open the front trunk of a vehicle
    question: Can I pop the front trunk of a car remotely?
  - id: action_actuate_rear_trunk_v1_vehicles__vehicle_id__command_execution_actuate_rear_trunk_post
    intent: Open the rear trunk of a vehicle
    question: Can I open the rear trunk of a car from my phone?
  - id: action_climate_off_v1_vehicles__vehicle_id__command_execution_climate_off_post
    intent: Turn off a vehicle's climate control
    question: Can I turn off the car's climate system remotely?
  - id: action_climate_on_v1_vehicles__vehicle_id__command_execution_climate_on_post
    intent: Turn on a vehicle's climate control
    question: Can I turn on the car's climate system remotely?
  - id: action_close_charge_port_v1_vehicles__vehicle_id__command_execution_close_charge_port_post
    intent: Close a vehicle's charge port
    question: Can I close the charge port of an electric car remotely?
  - id: action_lock_doors_v1_vehicles__vehicle_id__command_execution_lock_doors_post
    intent: Lock a vehicle's doors
    question: Can I lock all the doors of a car from my phone?
  phrasing_ops: 15
  slug: volteras-vehicle-command-executions-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Connection API from Volteras — 4 operation(s) for vehicle connection.
  name: Volteras Vehicle Connection API
  phrasing_intents:
  - id: action_disconnect_v1_vehicles__vehicle_id__delete
    intent: Disconnect a vehicle from my organization
    question: How do I stop syncing a vehicle's data with my organization?
  - id: Bulk_VIN_connect_v1_vehicles_connect_post
    intent: Connect many VINs to my organization
    question: Can I connect a batch of VINs to my organization in one request?
  - id: bulk_vehicle_connect_group_status_v1_vehicles_connect__id__get
    intent: Check a bulk VIN connection request
    question: Has my bulk VIN connection request finished?
  - id: bulk_vehicle_connect_vin_results_v1_vehicles_connect__id__results_get
    intent: Get VIN connection results for a batch
    question: Which VINs in my batch request actually connected?
  phrasing_ops: 4
  slug: volteras-vehicle-connection-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Eligibility API from Volteras — 2 operation(s) for vehicle eligibility.
  name: Volteras Vehicle Eligibility API
  phrasing_intents:
  - id: Bulk_VIN_eligibility_check_v1_vehicles_eligibility_post
    intent: Check eligibility for many VINs
    question: How do I check whether a batch of vehicles are eligible?
  - id: bulk_vehicle_eligibility_check_results_v1_vehicles_eligibility__id__results_get
    intent: Get results of a VIN eligibility check
    question: Where do I get the eligibility results for a VIN check I sent?
  phrasing_ops: 2
  slug: volteras-vehicle-eligibility-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Journeys API from Volteras — 1 operation(s) for vehicle journeys.
  name: Volteras Vehicle Journeys API
  phrasing_intents:
  - id: list_vehicle_journeys_v1_vehicles__vehicle_id__journeys_get
    intent: List a vehicle's journeys
    question: What journeys has a vehicle completed?
  phrasing_ops: 1
  slug: volteras-vehicle-journeys-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Listening API from Volteras — 2 operation(s) for vehicle listening.
  name: Volteras Vehicle Listening API
  phrasing_intents:
  - id: Set_Vehicle_Listening_State_v1_vehicles__vehicle_id__listening_post
    intent: Turn listening on or off for a vehicle
    question: How do I stop a vehicle from accepting remote commands by turning off its listening state?
  - id: get_vehicle_listening_audit_v1_vehicles__vehicle_id__listening_audit_get
    intent: Get a vehicle's listening state history
    question: When did a vehicle last change its listening state?
  phrasing_ops: 2
  slug: volteras-vehicle-listening-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Manufacturer Alerts API from Volteras — 1 operation(s) for vehicle manufacturer alerts.
  name: Volteras Vehicle Manufacturer Alerts API
  phrasing_intents:
  - id: get_current_vehicle_oem_alerts_v1_vehicles__vehicle_id__maintenance_manufacturer_alerts_current_get
    intent: List a vehicle's active manufacturer alerts
    question: What active manufacturer alerts does a vehicle currently have, like low tire pressure or faulty brakes?
  phrasing_ops: 1
  slug: volteras-vehicle-manufacturer-alerts-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Range API from Volteras — 1 operation(s) for vehicle range.
  name: Volteras Vehicle Range API
  phrasing_intents:
  - id: get_vehicle_range_v1_vehicles__vehicle_id__range_get
    intent: Get a vehicle's nominal and real-world range
    question: What is the standard and real-world maximum range of a vehicle?
  phrasing_ops: 1
  slug: volteras-vehicle-range-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Services API from Volteras — 1 operation(s) for vehicle services.
  name: Volteras Vehicle Services API
  phrasing_intents:
  - id: get_vehicle_services_v1_vehicles__vehicle_id__maintenance_services_get
    intent: List recommended vehicle services
    question: Which services are recommended for my vehicle?
  phrasing_ops: 1
  slug: volteras-vehicle-services-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle State of Health API from Volteras — 1 operation(s) for vehicle state of health.
  name: Volteras Vehicle State of Health API
  phrasing_intents:
  - id: get_vehicle_state_of_health_v1_vehicles__vehicle_id__state_of_health_get
    intent: Get a vehicle's state of health
    question: What is the state of health of a vehicle's battery pack?
  phrasing_ops: 1
  slug: volteras-vehicle-state-of-health-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Telemetry API from Volteras — 1 operation(s) for vehicle telemetry.
  name: Volteras Vehicle Telemetry API
  phrasing_intents:
  - id: get_vehicle_telemetry_v1_vehicles__vehicle_id__telemetry_get
    intent: Get a vehicle's telemetry data
    question: How do I see the current location and odometer of a vehicle?
  phrasing_ops: 1
  slug: volteras-vehicle-telemetry-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicle Tires API from Volteras — 1 operation(s) for vehicle tires.
  name: Volteras Vehicle Tires API
  phrasing_intents:
  - id: get_vehicle_tires_readings_historic_v1_vehicles__vehicle_id__maintenance_tires_historic_get
    intent: Get a vehicle's tire pressure history
    question: What were my vehicle's tire pressures over the last few months?
  phrasing_ops: 1
  slug: volteras-vehicle-tires-api
- baseURL: https://api.volteras.com
  baseurl_source: declared
  description: The Vehicles API from Volteras — 5 operation(s) for vehicles.
  name: Volteras Vehicles API
  phrasing_intents:
  - id: list_vehicles_v1_vehicles_get
    intent: List vehicles in my organization
    question: Which vehicles in my organization have enabled synchronization?
  - id: get_vehicle_v1_vehicles__vehicle_id__get
    intent: Get a vehicle's details
    question: What are the basic details of one vehicle?
  - id: get_vehicle_options_v1_vehicles__vehicle_id__options_get
    intent: Get a Tesla vehicle's options
    question: What options were selected on a Tesla when it was ordered?
  - id: update_registration_plate_v1_vehicles__vehicle_id__registration_plate_post
    intent: Update a vehicle's registration plate
    question: How do I change the registration plate on a vehicle?
  - id: get_vehicle_specifications_v1_vehicles__vehicle_id__specifications_get
    intent: Get a vehicle's specifications
    question: What are the detailed specifications of a vehicle?
  phrasing_ops: 5
  slug: volteras-vehicles-api
artifact_total: 47
asyncapis:
- description: ''
  name: Volteras Webhooks
  slug: volteras-webhooks
collections:
- collection_type: open
  name: VOLTERAS CONNECT Accounts API
  slug: open-volteras-accounts-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Authentication API
  slug: open-volteras-authentication-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Rate Limit API
  slug: open-volteras-rate-limit-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Tags API
  slug: open-volteras-tags-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Alerts API
  slug: open-volteras-vehicle-alerts-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Charging History API
  slug: open-volteras-vehicle-charging-history-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Charging Schedule API
  slug: open-volteras-vehicle-charging-schedule-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Command Executions API
  slug: open-volteras-vehicle-command-executions-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Connection API
  slug: open-volteras-vehicle-connection-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Eligibility API
  slug: open-volteras-vehicle-eligibility-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Journeys API
  slug: open-volteras-vehicle-journeys-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Listening API
  slug: open-volteras-vehicle-listening-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Manufacturer Alerts API
  slug: open-volteras-vehicle-manufacturer-alerts-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Range API
  slug: open-volteras-vehicle-range-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Services API
  slug: open-volteras-vehicle-services-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle State of Health API
  slug: open-volteras-vehicle-state-of-health-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Telemetry API
  slug: open-volteras-vehicle-telemetry-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicle Tires API
  slug: open-volteras-vehicle-tires-api
- collection_type: open
  name: VOLTERAS CONNECT Accounts Vehicles API
  slug: open-volteras-vehicles-api
common:
- group: other
  href: https://artifacts.apis.io/volteras/capabilities/volteras-capability-edges.yml
  title: Volteras Business Capability Map
  type: CapabilityMap
  url: capabilities/volteras-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://volteras.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.volteras.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.volteras.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.volteras.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.volteras.com/overview/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://portal.volteras.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://www.volteras.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.volteras.com/blog/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/volteras
- group: operate
  title: ''
  type: StatusPage
  url: https://status.volteras.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.volteras.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.volteras.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.volteras.com/
- group: agent
  href: https://artifacts.apis.io/volteras/llms/volteras-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volteras-llms.txt
- group: auth
  href: https://artifacts.apis.io/volteras/authentication/volteras-authentication.yml
  title: ''
  type: Authentication
  url: authentication/volteras-authentication.yml
- group: auth
  href: https://artifacts.apis.io/volteras/scopes/volteras-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/volteras-scopes.yml
- group: auth
  href: https://artifacts.apis.io/volteras/security/volteras-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volteras-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/volteras/agentic-access/volteras-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/volteras-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/volteras/conventions/volteras-conventions.yml
  title: ''
  type: Conventions
  url: conventions/volteras-conventions.yml
- group: design
  href: https://artifacts.apis.io/volteras/errors/volteras-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/volteras-error-codes.yml
- group: design
  href: https://artifacts.apis.io/volteras/lifecycle/volteras-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/volteras-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/volteras/sandbox/volteras-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/volteras-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/volteras/rate-limits/volteras-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/volteras-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/volteras/asyncapi/volteras-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/volteras-webhooks.yml
- group: design
  href: https://artifacts.apis.io/volteras/conformance/volteras-conformance.yml
  title: ''
  type: Conformance
  url: conformance/volteras-conformance.yml
- group: design
  href: https://artifacts.apis.io/volteras/data-model/volteras-data-model.yml
  title: ''
  type: DataModel
  url: data-model/volteras-data-model.yml
- group: other
  href: https://artifacts.apis.io/volteras/overlays/volteras-connect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/volteras-connect-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/volteras/mcp/volteras-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/volteras-mcp.yml
- group: agent
  href: https://artifacts.apis.io/volteras/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/volteras/terms/volteras-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/volteras-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/volteras/privacy/volteras-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/volteras-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/volteras/compliance/volteras-compliance.yml
  title: ''
  type: Attestations
  url: compliance/volteras-compliance.yml
- group: other
  href: https://artifacts.apis.io/volteras/eligibility/volteras-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/volteras-eligibility.yml
created: '2026-07-17'
description: Volteras is the intelligence layer for OEM-grade connected vehicle data, providing a single Connect API that streams real-time telemetry, charging sessions, journeys, battery state of health, alerts, and asynchronous remote commands (charging, climate, locks) from 35+ global automakers across 340+ vehicle models, sourced directly from manufacturers rather than scrapers or hardware. Vehicles onboard via consent flow or bulk VIN upload, with a full-fidelity sandbox, Svix-powered webhooks, and OAuth 2.0 client-credentials security, serving fleet telematics, insurance, leasing, ride-hailing, and EV charging use cases across North America, Europe, and Australia. Backed by Union Square Ventures, Edenred, WEX, and Long Journey Ventures.
image: https://avatars.githubusercontent.com/u/89023482
layout: provider
modified: '2026-07-21'
name: Volteras
nav: Providers
network: true
overview: 'Volteras publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Accounts API, Authentication API, Rate Limit API, and 16 more. Tagged areas include Company, Electric Vehicles, Connected Vehicles, Automotive, and Vehicle Telemetry.


  The Volteras catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Volteras'' developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 27 more developer resources.'
random_paper: 0
rate_limits:
- limit_count: 0
  name: Volteras Rate Limits
  slug: volteras-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Volteras API Rules
  rule_count: 50
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 8
  slug: volteras-rules
scopes:
- name: Volteras Scopes
  scope_count: 12
  slug: volteras-scopes
  summary_line: 12 scopes · clientCredentials
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.15
      facet: regulatory
      mean: 13.2
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.9
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 59.4
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/volteras/volteras-2026-08-17T082816.png
security:
- kind: authentication
  name: Volteras Authentication
  slug: volteras-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Volteras Domain Security
  slug: volteras-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Connect vehicles and read telemetry with Volteras
  slug: volteras-connect-vehicles-and-read-telemetry
  url: https://artifacts.apis.io/volteras/skills/volteras-connect-vehicles-and-read-telemetry.md
- name: Manage EV charging with Volteras commands
  slug: volteras-manage-charging-commands
  url: https://artifacts.apis.io/volteras/skills/volteras-manage-charging-commands.md
slug: volteras
tags:
- Company
- Electric Vehicles
- Connected Vehicles
- Automotive
- Vehicle Telemetry
- EV Charging
- Energy
- Mobility
- Fleet Management
- Telematics
website: https://volteras.com
---
