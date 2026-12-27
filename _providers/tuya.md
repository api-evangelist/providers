---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 2
  name: Tuya Agentic Access
  operation_count: 15
  slug: tuya-agentic-access
  summary_line: 15 operations · 7 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Tuya Device Management API provides endpoints to query, control, and manage IoT devices registered to a Tuya cloud project. Capabilities include device information retrieval, factory reset, device
  name: Tuya Device Management API
  slug: device-management
- description: The Tuya Smart Home API provides management capabilities for smart home deployments, including home and room management, device grouping, scene automation (tap-to-run and automation rules), member man
  name: Tuya Smart Home API
  slug: smart-home
- description: The Tuya Authorization API handles authentication for cloud-to-cloud integrations. Supports HMAC-SHA256 request signing using Access ID and Access Secret credentials. Provides token management endpoin
  name: Tuya Authorization API
  slug: authorization
- description: The Tuya Industry API provides enterprise IoT capabilities for non-consumer deployments including industrial device registration, device management, status queries, device control, user management, an
  name: Tuya Industry API
  slug: industry
- baseURL: https://openapi.tuyaus.com
  baseurl_source: declared
  description: Control and command IoT devices
  name: Tuya Device Control API
  phrasing_intents:
  - id: sendDeviceCommands
    intent: Send control commands to a device
    question: How do I turn on a light or lock a door with a command?
  - id: getDeviceStatus
    intent: Get a device's current status
    question: What are all the data points on a device right now?
  - id: resetDeviceFactory
    intent: Reset a device to factory settings
    question: How do I factory reset a device so it forgets my account?
  phrasing_ops: 3
  slug: tuya-device-control-api
- baseURL: https://openapi.tuyaus.com
  baseurl_source: declared
  description: Query device operation and event logs
  name: Tuya Device Logs API
  phrasing_intents:
  - id: getDeviceLogs
    intent: Get a device's operation logs
    question: How do I see what a smart device has done over a time range?
  phrasing_ops: 1
  slug: tuya-device-logs-api
- baseURL: https://openapi.tuyaus.com
  baseurl_source: declared
  description: Manage user associations with devices
  name: Tuya Device Users API
  phrasing_intents:
  - id: addDeviceUser
    intent: Share a device with a user
    question: How do I let a guest user control my smart device?
  - id: getDeviceUser
    intent: Get a user's role on a device
    question: What role does a particular user have on my device?
  - id: updateDeviceUser
    intent: Change a user's role on a device
    question: Can I change a shared user's role on a device?
  - id: removeDeviceUser
    intent: Remove a user's access to a device
    question: How do I revoke someone's access to my device?
  phrasing_ops: 4
  slug: tuya-device-users-api
- baseURL: https://openapi.tuyaus.com
  baseurl_source: declared
  conformant_ops: 1
  description: Query and manage IoT device information
  name: Tuya Devices API
  phrasing_intents:
  - id: getDevice
    intent: Get a device's details
    question: What attributes and status does a specific device report?
  - id: updateDevice
    intent: Rename a device
    question: How do I change a device's friendly name?
  - id: removeDevice
    intent: Remove a device from the account
    question: How do I deregister a device from my cloud account?
  - id: listDevices
    intent: List devices in a project
    question: Which devices are registered to my cloud project?
  - id: listUserDevices
    intent: List devices a user owns
    question: What devices are associated with a particular user account?
  - id: getDeviceFactoryInfos
    intent: Get factory information for devices
    question: What factory and manufacturing details are stored for my devices?
  phrasing_ops: 6
  slug: tuya-devices-api
- baseURL: https://openapi.tuyaus.com
  baseurl_source: declared
  description: Manage gateway sub-devices
  name: Tuya Sub Devices API
  phrasing_intents:
  - id: listSubDevices
    intent: List sub-devices of a gateway
    question: Which sub-devices are connected to my gateway?
  phrasing_ops: 1
  slug: tuya-sub-devices-api
artifact_total: 38
collections:
- collection_type: open
  name: Tuya Device Management Device Control API
  slug: open-tuya-device-control-api
- collection_type: open
  name: Tuya Device Management Device Control Device Logs API
  slug: open-tuya-device-logs-api
- collection_type: open
  name: Tuya Device Management API
  slug: open-tuya-device-management
- collection_type: open
  name: Tuya Device Management Device Control Device Users API
  slug: open-tuya-device-users-api
- collection_type: open
  name: Tuya Device Management Device Control Devices API
  slug: open-tuya-devices-api
- collection_type: open
  name: Tuya Device Management Device Control Sub Devices API
  slug: open-tuya-sub-devices-api
common:
- group: build
  href: https://artifacts.apis.io/tuya/packages/tuya-packages.yml
  title: ''
  type: SDKs
  url: packages/tuya-packages.yml
- group: build
  href: https://artifacts.apis.io/tuya/packages/tuya-packages.yml
  title: ''
  type: Packages
  url: packages/tuya-packages.yml
- group: design
  href: https://artifacts.apis.io/tuya/rules/tuya-rules.yml
  title: ''
  type: Spectral
  url: rules/tuya-rules.yml
- group: design
  href: https://artifacts.apis.io/tuya/rules/tuya-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tuya-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/tuya/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tuya/data-model/tuya-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tuya-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tuya/changelog/tuya-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tuya-changelog.yml
- group: design
  href: https://artifacts.apis.io/tuya/errors/tuya-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tuya-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tuya/conformance/tuya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tuya-conformance.yml
- group: other
  href: https://artifacts.apis.io/tuya/overlays/tuya-device-control-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tuya-device-control-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tuya/well-known/tuya-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tuya-well-known.yml
- group: other
  href: https://artifacts.apis.io/tuya/hosts/tuya-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tuya-hosts.yml
- group: build
  href: https://artifacts.apis.io/tuya/integrations/tuya-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tuya-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tuya/capabilities/tuya-capability-edges.yml
  title: Tuya Business Capability Map
  type: CapabilityMap
  url: capabilities/tuya-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tuya/overview
- group: commercial
  href: https://artifacts.apis.io/tuya/plans/tuya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tuya-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tuya/rate-limits/tuya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tuya-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tuya/finops/tuya-finops.yml
  title: ''
  type: FinOps
  url: finops/tuya-finops.yml
- group: agent
  href: https://artifacts.apis.io/tuya/agentic-access/tuya-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tuya-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tuya/security/tuya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuya-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tuya/authentication/tuya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tuya-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tuya-smart
- group: company
  title: ''
  type: Website
  url: https://developer.tuya.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tuya.com/en/docs/cloud/
- group: start
  title: ''
  type: Signup
  url: https://auth.tuya.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.tuya.com/en/docs/iot/quick-start1?id=K95ztz9u9t89n
- group: other
  title: ''
  type: API Explorer
  url: https://developer.tuya.com/en/docs/cloud
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tuya
- group: auth
  title: ''
  type: Authentication
  url: https://developer.tuya.com/en/docs/iot/guide-explanation?id=Ke0wpiw0dwxun
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.tuya.com/en/docs/iot/compliance?id=Ka9t0qa3qihn3
- group: start
  title: ''
  type: Portal
  url: https://iot.tuya.com/
- group: docs
  href: https://artifacts.apis.io/tuya/openapi/_original/tuya-device-management-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/tuya-device-management-openapi.yml
- group: docs
  href: https://artifacts.apis.io/tuya/json-schema/tuya-device-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tuya-device-schema.json
- group: docs
  href: https://artifacts.apis.io/tuya/json-schema/tuya-command-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tuya-command-schema.json
- group: design
  href: https://artifacts.apis.io/tuya/json-ld/tuya-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tuya-context.jsonld
- group: design
  href: https://artifacts.apis.io/tuya/rules/tuya-rules.yml
  title: ''
  type: SpectralRules
  url: rules/tuya-rules.yml
- group: design
  href: https://artifacts.apis.io/tuya/vocabulary/tuya-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tuya-vocabulary.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/tuya/tuya-mcp-sdk
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tuya/tuya-openclaw-skills
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.tuya.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tuya/TuyaOpen-dev-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tuya/tuyaopen-ide-manifests
coverage:
  checked: '2026-12-11'
  detail: Provider documentation is public HTML but no OpenAPI, Async‑API, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://developer.tuya.com/en/docs/cloud
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-03-01'
description: 'Tuya Smart is a global leading AI cloud platform service provider (NYSE: TUYA; HKEX: 2391) that enables IoT device manufacturers, solution providers, and app developers to build smart home and industrial IoT applications. The platform provides APIs for device management, smart home management, scene automation, data analytics, and industry-specific integrations across smart home, energy, security, and industrial verticals. Tuya operates six global data centers and handles over 100 million concurrent requests.'
examples:
- key_count: 4
  name: Tuya Get Device Example
  slug: tuya-get-device-example
- key_count: 4
  name: Tuya Send Device Commands Example
  slug: tuya-send-device-commands-example
finops:
- has_sources: true
  method: generated
  name: Tuya Finops
  primary_unit: ''
  service_category: IoT Cloud Platform
  slug: tuya-finops
  template: false
image: https://images.tuya.com/smart/tuya-logo.png
json_schemas:
- name: Tuya Device Command
  property_count: 1
  slug: tuya-command
- name: DeviceListResponse
  property_count: 3
  slug: tuya-device-list-response
- name: DeviceLogsResponse
  property_count: 3
  slug: tuya-device-logs-response
- name: DeviceResponse
  property_count: 3
  slug: tuya-device-response
- name: Tuya Device
  property_count: 17
  slug: tuya-device
- name: DeviceStatusResponse
  property_count: 3
  slug: tuya-device-status-response
- name: FactoryInfoResponse
  property_count: 3
  slug: tuya-factory-info-response
- name: SuccessResponse
  property_count: 3
  slug: tuya-success-response
- name: UserResponse
  property_count: 3
  slug: tuya-user-response
json_structures:
- name: Tuya Device Structure
  property_count: 0
  slug: tuya-device-structure
jsonld:
- class_count: 0
  name: Tuya Context
  property_count: 6
  slug: tuya-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Tuya
nav: Providers
network: true
overview: 'Tuya publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Device Control API, Device Logs API, Device Users API, and 6 more. Tagged areas include IoT, Smart Home, Devices, Cloud Platform, and Automation.


  The Tuya catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tuya''s developer surface includes changelog, authentication, documentation, signup flow, getting-started guide, developer portal, and 36 more developer resources.'
plans:
- name: Tuya Plans Pricing
  plan_count: 1
  slug: tuya-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Tuya Rate Limits
  slug: tuya-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tuya — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tuya-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Tuya API Rules
  rule_count: 12
  severity_counts:
    error: 4
    hint: 1
    info: 0
    warn: 7
  slug: tuya-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.14
  coverage:
    artifact_dirs: 35
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 68.8
    developer_ergonomics: 19.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/tuya/tuya-2026-06-20T195841.png
security:
- kind: authentication
  name: Tuya Authentication
  slug: tuya-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tuya Domain Security
  slug: tuya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: tuya-smart-control
  slug: tuya-smart-control
slug: tuya
tags:
- IoT
- Smart Home
- Devices
- Cloud Platform
- Automation
- Industrial IoT
- Device Management
website: https://developer.tuya.com/en/
---
