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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Cloud Studio IoT Agentic Access
  operation_count: 15
  slug: cloudstudioiot-agentic-access
  summary_line: 15 operations · 2 acting
api_count: 2
apis:
- baseURL: https://{host}
  baseurl_source: declared
  description: Create and delete the persistent access tokens the rest of the API uses.
  name: Cloud Studio IoT Access tokens API
  phrasing_intents:
  - id: createAccessToken
    intent: Create a persistent access token
    question: How do I get a long-lived access token for my integration?
  - id: deleteAccessToken
    intent: Delete a persistent access token
    question: How do I revoke an access token I no longer use?
  phrasing_ops: 2
  slug: cloudstudioiot-access-tokens-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Alarms recorded by the platform, open and closed.
  name: Cloud Studio IoT Alarms API
  phrasing_intents:
  - id: listAlarms
    intent: List alarms
    question: What alarms are active at a facility?
  - id: listAlarmsIncremental
    intent: List alarms changed since a sequence number
    question: How do I get alarms that changed since my last sync?
  - id: getAlarm
    intent: Get an alarm by ID
    question: What details are stored for one alarm?
  phrasing_ops: 3
  slug: cloudstudioiot-alarms-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Alert definitions (the rules that open alarms).
  name: Cloud Studio IoT Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List device alerts
    question: Which device alerts have been raised across my facilities?
  - id: listAlertsIncremental
    intent: List alerts changed since a sequence number
    question: How do I get only the alerts that changed since my last sync?
  - id: getAlert
    intent: Get a device alert
    question: What are the details of one specific alert?
  phrasing_ops: 3
  slug: cloudstudioiot-alerts-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Readings reported by endpoints (sensors and actuators).
  name: Cloud Studio IoT Endpoint data API
  phrasing_intents:
  - id: listEndpointData
    intent: Get data for one endpoint
    question: How do I read the recorded data for a single endpoint?
  - id: listEndpointDataIncremental
    intent: Get new readings since a sequence number
    question: How do I fetch readings recorded after a given sequence number?
  - id: getLatestEndpointData
    intent: Get the latest reading for several endpoints
    question: Can I get the most recent reading for several endpoints in one call?
  phrasing_ops: 3
  slug: cloudstudioiot-endpoint-data-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Geozones of a client and the vehicles inside them.
  name: Cloud Studio IoT Geozones API
  phrasing_intents:
  - id: listGeozones
    intent: List a client's geo zones
    question: Which geo zones are configured for my client?
  - id: listGeozonesIncremental
    intent: List geo zones changed since a sequence number
    question: Which geo zones changed since my last sync sequence number?
  - id: getGeozone
    intent: Get a geo zone by ID
    question: How do I look up one geo zone's configuration?
  phrasing_ops: 3
  slug: cloudstudioiot-geozones-api
- baseURL: https://{host}
  baseurl_source: declared
  description: Map of clients, facilities, devices and endpoints.
  name: Cloud Studio IoT Instance API
  phrasing_intents:
  - id: getInstanceMapping
    intent: Map clients, facilities, devices and endpoints
    question: How do I get the full instance tree of clients, facilities, devices and endpoints?
  - id: getInstanceDetails
    intent: Get instance details as flat lists (deprecated)
    question: Is the flat instance details call still supported?
  phrasing_ops: 2
  slug: cloudstudioiot-instance-api
- baseURL: https://gear.cloud.studio
  baseurl_source: declared
  description: 'Events the platform sends to your own URL: a step of an action ("Call a webhook") and the alarms of an alert when they open, close or are acknowledged. Webhooks are off by default and are switched on '
  name: Cloud Studio IoT Webhooks API
  slug: cloudstudioiot-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Cloudstudioiot Webhooks
  slug: cloudstudioiot-webhooks
common:
- group: build
  href: https://artifacts.apis.io/cloudstudioiot/mcp/cloudstudioiot-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cloudstudioiot-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudstudioiot/mcp/cloudstudioiot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudstudioiot-mcp.yml
- group: agent
  title: ''
  type: MCPServerCard
  url: https://cloudstudioiot.com/.well-known/mcp/server-card.json
- group: start
  title: ''
  type: MCPRegistry
  url: https://registry.modelcontextprotocol.io/v0/servers?search=io.github.CloudStudioIoT/gear-mcp
- group: build
  href: https://artifacts.apis.io/cloudstudioiot/packages/cloudstudioiot-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudstudioiot-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudstudioiot/packages/cloudstudioiot-packages.yml
  title: ''
  type: Packages
  url: packages/cloudstudioiot-packages.yml
- group: commercial
  href: https://artifacts.apis.io/cloudstudioiot/finops/cloudstudioiot-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudstudioiot-finops.yml
- group: agent
  href: https://artifacts.apis.io/cloudstudioiot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudstudioiot/asyncapi/cloudstudioiot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudstudioiot-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/cloudstudioiot/well-known/cloudstudioiot-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cloudstudioiot-status-security.txt
- group: auth
  href: https://artifacts.apis.io/cloudstudioiot/well-known/cloudstudioiot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cloudstudioiot-security.txt
- group: agent
  href: https://artifacts.apis.io/cloudstudioiot/well-known/cloudstudioiot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudstudioiot-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cloudstudioiot/security/cloudstudioiot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudstudioiot-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/cloudstudioiot/agentic-access/cloudstudioiot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudstudioiot-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cloudstudioiot/plans/cloudstudioiot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudstudioiot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudstudioiot/rules/cloudstudioiot-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudstudioiot-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudstudioiot/json-ld/cloudstudioiot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudstudioiot-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudstudioiot/vocabulary/cloudstudioiot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudstudioiot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cloudstudioiot/data-model/cloudstudioiot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudstudioiot-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloudstudioiot/errors/cloudstudioiot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudstudioiot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudstudioiot/conformance/cloudstudioiot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudstudioiot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudstudioiot/llms/cloudstudioiot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudstudioiot-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudstudioiot/hosts/cloudstudioiot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudstudioiot-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudstudioiot/vendors/cloudstudioiot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudstudioiot-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloudstudioiot.com/
- group: auth
  title: ''
  type: Security
  url: https://cloudstudioiot.com/hub/topics/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloudstudioiot.com/docs/release-notes
- group: auth
  href: https://artifacts.apis.io/cloudstudioiot/authentication/cloudstudioiot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudstudioiot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudstudioiot/security/cloudstudioiot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudstudioiot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudstudioiot.com
- group: docs
  title: ''
  type: Documentation
  url: https://cloudstudioiot.com/docs/apis-de-extraccion-de-datos
- group: start
  title: ''
  type: GettingStarted
  url: https://cloudstudioiot.com/docs/apis-de-extraccion-de-datos
- group: operate
  title: ''
  type: Support
  url: https://cloudstudioiot.com/contact
- group: company
  title: ''
  type: Blog
  url: https://cloudstudioiot.com/hub
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CloudStudioIoT
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudstudioiot.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloudstudioiot.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudstudioiot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudstudioiot.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/cloudstudioiot/workspace
- group: commercial
  href: https://artifacts.apis.io/cloudstudioiot/terms/cloudstudioiot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudstudioiot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudstudioiot/privacy/cloudstudioiot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudstudioiot-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cloudstudioiot/gear-api-skill
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cloudstudioiot.com/.well-known/agent-skills/index.json
created: '2026-10-05'
description: Cloud Studio IoT provides an Industrial AI IoT platform delivering end‑to‑end solutions for verticals such as smart cities, energy management, agriculture and manufacturing. Their cloud‑based services include data extraction APIs, AI‑driven analytics, device connectivity (LoRaWAN, MQTT, NB‑IoT) and a low‑code scripting environment. The company emphasizes real‑time telemetry, AI‑powered insights and a comprehensive suite of tools for developers to integrate, monitor and manage IoT deployments.
finops:
- has_sources: true
  method: derived
  name: Cloud Studio IoT Finops
  primary_unit: ''
  service_category: ''
  slug: cloudstudioiot-finops
  template: true
image: https://cloudstudioiot.com/og?title=Industrial+AI+Software+for+IoT&subtitle=Industrial+AI+software+on+your+IoT+platform%3A+an+AI+Copilot+that+answers+questions+about+your+real-time+telemetry%2C+under+your+own%E2%80%A6
json_schemas:
- name: Alarm
  property_count: 11
  slug: cloudstudioiot-alarm
- name: Alert
  property_count: 16
  slug: cloudstudioiot-alert
- name: ClientAccessToken
  property_count: 6
  slug: cloudstudioiot-client-access-token
- name: CreateAccessTokenRequest
  property_count: 3
  slug: cloudstudioiot-create-access-token-request
- name: EndpointData
  property_count: 11
  slug: cloudstudioiot-endpoint-data
- name: Geozone
  property_count: 8
  slug: cloudstudioiot-geozone
jsonld:
- class_count: 8
  name: Cloudstudioiot Context
  property_count: 49
  slug: cloudstudioiot-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 8 tools listed.
  name: Cloud Studio Gear MCP server
  slug: cloud-studio-gear-mcp-server
modified: '2026-12-05'
name: Cloud Studio IoT
nav: Providers
network: true
overview: 'Cloud Studio IoT publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Access tokens API, Alarms API, Alerts API, and 4 more. Tagged areas include Company, IoT, Artificial Intelligence, Industrial, and Platform.


  The Cloud Studio IoT catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cloud Studio IoT''s developer surface includes changelog, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Cloud Studio IoT Plans Pricing
  plan_count: 2
  slug: cloudstudioiot-plans-pricing
- name: Cloud Studio IoT Price Estimates
  plan_count: 0
  slug: cloudstudioiot-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Cloud Studio IoT API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 3
  slug: cloudstudioiot-rules
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.74
  coverage:
    artifact_dirs: 36
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 55.8
    discoverability: 88.3
    operational_transparency: 54.8
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudstudioiot/cloudstudioiot-2026-11-03T124554.png
security:
- kind: authentication
  name: Cloud Studio IoT Authentication
  slug: cloudstudioiot-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cloud Studio IoT Domain Security
  slug: cloudstudioiot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cloud Studio IoT Vulnerability Disclosure
  slug: cloudstudioiot-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: gear-api
  slug: cloudstudioiot-gear-api
  url: https://artifacts.apis.io/cloudstudioiot/skills/cloudstudioiot-gear-api.md
slug: cloudstudioiot
tags:
- Company
- IoT
- Artificial Intelligence
- Industrial
- Platform
website: https://cloudstudioiot.com
---
