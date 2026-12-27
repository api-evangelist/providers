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
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 11
  name: Tessie Agentic Access
  operation_count: 92
  slug: tessie-agentic-access
  summary_line: 92 operations · 67 acting · 11 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tessie.com
  baseurl_source: declared
  description: Driver management endpoints
  name: Tessie Driver Management API
  phrasing_intents:
  - id: get-drivers
    intent: List additional drivers on a vehicle
    question: Which additional drivers are registered on a Tesla?
  - id: delete-driver
    intent: Remove a driver from a vehicle
    question: How do I remove a driver from a car?
  - id: enable-guest
    intent: Enable guest mode on a vehicle
    question: How do I turn on guest mode for a car?
  - id: disable-guest
    intent: Disable guest mode on a vehicle
    question: How do I turn off guest mode on a car?
  - id: get-roles
    intent: Get owner, drivers and payer roles
    question: Who owns a vehicle and who are its drivers?
  - id: set-roles
    intent: Assign a payer role on a vehicle
    question: How do I make a driver the charging payer?
  - id: get-invitations
    intent: List driver invitations
    question: Which driver invitations are still open?
  - id: create-invitation
    intent: Send a driver invitation
    question: How do I invite a new driver to a car?
  phrasing_ops: 9
  slug: tessie-driver-management-api
- baseURL: https://api.tessie.com
  baseurl_source: declared
  description: Vehicle telemetry configuration endpoints
  name: Tessie Telemetry Configuration API
  phrasing_intents:
  - id: get-fleet-telemetry-config
    intent: Get a vehicle's fleet telemetry config
    question: What telemetry signals are currently enabled for a vehicle?
  - id: set-fleet-telemetry-config
    intent: Set a vehicle's fleet telemetry config
    question: How do I change which signals a vehicle sends to Tessie?
  - id: delete-fleet-telemetry-config
    intent: Delete a vehicle's fleet telemetry config
    question: What happens to Tessie functionality if I delete a vehicle's telemetry config?
  phrasing_ops: 3
  slug: tessie-telemetry-configuration-api
- baseURL: https://api.tessie.com
  baseurl_source: declared
  description: Vehicle command endpoints
  name: Tessie Vehicle Commands API
  phrasing_intents:
  - id: wake
    intent: Wake a sleeping vehicle
    question: How do I wake up a Tesla that is asleep?
  - id: lock
    intent: Lock the vehicle doors
    question: How do I lock the doors of my Tesla remotely?
  - id: unlock
    intent: Unlock the vehicle doors
    question: How do I unlock my Tesla doors from the app?
  - id: activate-front-trunk
    intent: Open the front trunk
    question: How do I open the front trunk of my Model S?
  - id: activate-rear-trunk
    intent: Open or close the rear trunk
    question: How do I open the rear trunk of my Tesla?
  - id: open-tonneau
    intent: Open the tonneau cover
    question: How do I open the tonneau cover on a Cybertruck?
  - id: close-tonneau
    intent: Close the tonneau cover
    question: How do I close the tonneau cover on a Cybertruck?
  - id: vent-windows
    intent: Vent all windows
    question: How do I vent the windows of my Tesla?
  phrasing_ops: 56
  slug: tessie-vehicle-commands-api
- baseURL: https://api.tessie.com
  baseurl_source: declared
  description: Vehicle data endpoints
  name: Tessie Vehicle Data API
  phrasing_intents:
  - id: get-state
    intent: Get a vehicle's latest state
    question: What is the current state of my Tesla, like charge level and location?
  - id: get-vehicles
    intent: List all vehicles
    question: Which vehicles are linked to my account?
  - id: get-historical-states
    intent: Get a vehicle's historical states
    question: How has a vehicle's state changed over a time period?
  - id: get-battery
    intent: Get a vehicle's battery state
    question: What is the current battery charge and range of my vehicle?
  - id: get-battery-health
    intent: Get battery health across vehicles
    question: How healthy are the batteries of all my vehicles?
  - id: get-battery-health-measurements
    intent: Get battery health measurements for a car
    question: What is a Model 3's battery health over time?
  - id: get-location
    intent: Get a vehicle's location
    question: Where is my vehicle parked right now?
  - id: get-firmware-alerts
    intent: Get a vehicle's firmware alerts
    question: What firmware alerts has my vehicle generated?
  phrasing_ops: 24
  slug: tessie-vehicle-data-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/tessie/capabilities/tessie-capability-edges.yml
  title: Tessie Business Capability Map
  type: CapabilityMap
  url: capabilities/tessie-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tessie/agentic-access/tessie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tessie-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tessie/rules/tessie-rules.yml
  title: ''
  type: Spectral
  url: rules/tessie-rules.yml
- group: design
  href: https://artifacts.apis.io/tessie/json-ld/tessie-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tessie-context.jsonld
- group: design
  href: https://artifacts.apis.io/tessie/vocabulary/tessie-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tessie-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tessie/data-model/tessie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tessie-data-model.yml
- group: design
  href: https://artifacts.apis.io/tessie/conformance/tessie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tessie-conformance.yml
- group: other
  href: https://artifacts.apis.io/tessie/overlays/tessie-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tessie-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tessie/llms/tessie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tessie-llms.txt
- group: other
  href: https://artifacts.apis.io/tessie/a2a/tessie-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tessie-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tessie/mcp/tessie-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tessie-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tessie/well-known/tessie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tessie-well-known.yml
- group: other
  href: https://artifacts.apis.io/tessie/hosts/tessie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tessie-hosts.yml
- group: other
  href: https://artifacts.apis.io/tessie/vendors/tessie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tessie-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tessie.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tessietech
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.tessie.com/reference/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://developer.tessie.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/tessie/authentication/tessie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tessie-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tessie/security/tessie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tessie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tessie.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tessie.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.tessie.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tessie.com/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.tessie.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tessie.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tessie.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tessie.com/terms
- group: commercial
  href: https://artifacts.apis.io/tessie/terms/tessie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tessie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tessie/privacy/tessie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tessie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tessie/eligibility/tessie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tessie-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tessie/data-license/tessie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tessie-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.tessie.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.tessie.com/.well-known/skills/index.json
created: '2026-10-28'
description: Tessie provides a Tesla management platform offering apps, analytics, automations and APIs for the world's most sophisticated vehicles. Trusted by over 500,000 Tesla drivers and fleet managers, it enables comprehensive vehicle data access, remote control, and fleet optimization through robust RESTful APIs and webhooks.
json_schemas:
- name: Charge
  property_count: 15
  slug: tessie-charge
- name: Condensed History States
  property_count: 35
  slug: tessie-condensed-history-states
- name: CurrentState
  property_count: 21
  slug: tessie-current-state
- name: Drive
  property_count: 20
  slug: tessie-drive
- name: Historical State
  property_count: 35
  slug: tessie-history-state
- name: ReleaseNotes
  property_count: 3
  slug: tessie-release-notes
jsonld:
- class_count: 7
  name: Tessie Context
  property_count: 113
  slug: tessie-context
layout: provider
mcp_servers:
- description: Remote MCP server at developer.tessie.com.
  name: Tessie MCP Server
  slug: tessie-mcp-yml
modified: '2026-10-28'
name: Tessie
nav: Providers
network: true
overview: 'Tessie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Driver Management API, Telemetry Configuration API, Vehicle Commands API, and 1 more. Tagged areas include Company, Tesla, Fleet Management, and Automotive.


  The Tessie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tessie''s developer surface includes getting-started guide, API reference, authentication, documentation, pricing, and 29 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Tessie API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 7
  slug: tessie-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.37
  coverage:
    artifact_dirs: 29
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 59.8
    discoverability: 63.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tessie/tessie-2026-11-03T144458.png
security:
- kind: authentication
  name: Tessie Authentication
  slug: tessie-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tessie Domain Security
  slug: tessie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tessie
tags:
- Company
- Tesla
- Fleet Management
- Automotive
website: https://tessie.com/
---
