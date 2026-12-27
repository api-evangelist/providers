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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: EcoFlow Agentic Access
  operation_count: 5
  slug: ecoflow-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.ecoflow.com
  baseurl_source: declared
  conformant_ops: 1
  description: Device discovery and binding
  name: EcoFlow Devices API
  slug: ecoflow-devices-api
- baseURL: https://api.ecoflow.com
  baseurl_source: declared
  conformant_ops: 1
  description: Obtain MQTT streaming/command certificate
  name: EcoFlow MQTT API
  slug: ecoflow-mqtt-api
- baseURL: https://api.ecoflow.com
  baseurl_source: declared
  description: Read device property (quota) values and send device function commands
  name: EcoFlow Quota API
  slug: ecoflow-quota-api
artifact_total: 23
asyncapis:
- description: 'Real-time streaming and command channel for the EcoFlow IoT Open Platform. After obtaining a certificate from the HTTP `getMqttCertification` endpoint, a developer connects to the EcoFlow MQTT broker '
  name: EcoFlow IoT Open Platform MQTT API
  slug: ecoflow-mqtt-asyncapi
collections:
- collection_type: open
  name: EcoFlow IoT Open Platform Devices API
  slug: open-ecoflow-devices-api
- collection_type: open
  name: EcoFlow IoT Open Platform Devices MQTT API
  slug: open-ecoflow-mqtt-api
- collection_type: open
  name: EcoFlow IoT Open Platform Devices Quota API
  slug: open-ecoflow-quota-api
common:
- group: design
  href: https://artifacts.apis.io/ecoflow/rules/ecoflow-rules.yml
  title: ''
  type: Spectral
  url: rules/ecoflow-rules.yml
- group: design
  href: https://artifacts.apis.io/ecoflow/json-ld/ecoflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ecoflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/ecoflow/vocabulary/ecoflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ecoflow-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/ecoflow/lifecycle/ecoflow-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ecoflow-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ecoflow/well-known/ecoflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecoflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecoflow/hosts/ecoflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecoflow-hosts.yml
- group: build
  href: https://artifacts.apis.io/ecoflow/integrations/ecoflow-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ecoflow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ecoflow/vendors/ecoflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ecoflow-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.ecoflow.com:443/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us.ecoflow.com:443/pages/privacy-policy
- group: other
  href: https://artifacts.apis.io/ecoflow/overlays/ecoflow-iot-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ecoflow-iot-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/ecoflow/security/ecoflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecoflow-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ecoflow/agentic-access/ecoflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecoflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ecoflow/authentication/ecoflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ecoflow-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ecoflow.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ecoflow.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ecoflow.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ecoflow.com
- group: operate
  title: ''
  type: Support
  url: https://developer.ecoflow.com
- group: company
  title: ''
  type: Blog
  url: https://www.ecoflow.com/us/blog
- group: docs
  href: https://artifacts.apis.io/ecoflow/asyncapi/ecoflow-mqtt-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/ecoflow-mqtt-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/ecoflow/mcp/ecoflow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ecoflow-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ecoflow/llms/ecoflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecoflow-llms.txt
- group: design
  href: https://artifacts.apis.io/ecoflow/conformance/ecoflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecoflow-conformance.yml
- group: design
  href: https://artifacts.apis.io/ecoflow/lifecycle/ecoflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ecoflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ecoflow/errors/ecoflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ecoflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ecoflow/conventions/ecoflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ecoflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/ecoflow/data-model/ecoflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ecoflow-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ecoflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
coverage:
  checked: '2026-12-12'
  detail: GraphQL endpoint returned JSON but schema belongs to Shopify, not EcoFlow, indicating no owned contract; developer portal pages return HTML shells with no machine-readable specs.
  evidence:
  - status: 200
    url: https://us.ecoflow.com:443/api/graphql
  - status: 200
    url: https://developer.ecoflow.com/asyncapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: EcoFlow is a portable power and home energy-storage company known for its Delta and River portable power stations, PowerStream balcony micro-inverter, Power Kits, smart generators, whole-home backup systems and solar panels. For developers it operates the EcoFlow IoT Open Platform (developer.ecoflow.com), an HTTP + MQTT API that lets applications discover the EcoFlow devices bound to a user account, read live device telemetry ("quota" property values such as battery state of charge, input/output watts, temperatures and switch states), send device function commands, and stream real-time updates over MQTT. Access is authenticated with an accessKey / secretKey pair from the developer console and an HMAC-SHA256 request signature. The platform serves both a global/US region (api.ecoflow.com) and a separate Europe region (api-e.ecoflow.com), reflecting EcoFlow's strict per-region account separation.
image: https://cdn-fe.ecoflow.com/ef-open-platform/logo192.png
json_schemas:
- name: CertificationResponse
  property_count: 3
  slug: ecoflow-certification-response
- name: CommandResponse
  property_count: 2
  slug: ecoflow-command-response
- name: DeviceListResponse
  property_count: 3
  slug: ecoflow-device-list-response
- name: GetQuotaRequest
  property_count: 2
  slug: ecoflow-get-quota-request
- name: QuotaResponse
  property_count: 3
  slug: ecoflow-quota-response
- name: SetQuotaRequest
  property_count: 4
  slug: ecoflow-set-quota-request
jsonld:
- class_count: 4
  name: Ecoflow Context
  property_count: 8
  slug: ecoflow-context
layout: provider
modified: '2026-07-19'
name: EcoFlow
nav: Providers
network: true
overview: 'EcoFlow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Devices API, MQTT API, and Quota API. Tagged areas include Company, Technology, Energy, Energy Storage, and Portable Power.


  The EcoFlow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  EcoFlow''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, and 24 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: EcoFlow API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: ecoflow-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 13.2
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.72
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 20.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ecoflow/ecoflow-2026-07-25T212755.png
security:
- kind: authentication
  name: EcoFlow Authentication
  slug: ecoflow-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: EcoFlow Domain Security
  slug: ecoflow-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 5
skills:
- name: turn-an-ecoflow-device-ac-output-on-or-off
  slug: ecoflow-control-ac-output
  url: https://artifacts.apis.io/ecoflow/skills/ecoflow-control-ac-output.md
- name: list-devices
  slug: ecoflow-list-devices
  url: https://artifacts.apis.io/ecoflow/skills/ecoflow-list-devices.md
- name: list-devices
  slug: ecoflow-list_devices
  url: https://artifacts.apis.io/ecoflow/skills/ecoflow-list_devices.md
- name: read-ecoflow-device-status
  slug: ecoflow-read-device-status
  url: https://artifacts.apis.io/ecoflow/skills/ecoflow-read-device-status.md
- name: stream-ecoflow-device-telemetry-over-mqtt
  slug: ecoflow-stream-telemetry-mqtt
  url: https://artifacts.apis.io/ecoflow/skills/ecoflow-stream-telemetry-mqtt.md
slug: ecoflow
tags:
- Company
- Technology
- Energy
- Energy Storage
- Portable Power
- IoT
- Smart Home
- Solar
- Developer API
- Real-Time
website: https://ecoflow.com
---
