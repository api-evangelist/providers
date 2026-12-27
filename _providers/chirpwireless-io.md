---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 7
  name: CHIRP Wireless Agentic Access
  operation_count: 100
  slug: chirpwireless-io-agentic-access
  summary_line: 100 operations · 61 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Advanced gRPC interface for typed, on-premise Chirp integrations using the same X-API-Key sign-in as REST; the docs say service definitions and the endpoint come from the customer's integration packag
  name: Chirp gRPC API
  slug: chirp-grpc-api
- description: Remote MCP server (Streamable HTTP) giving AI apps such as Claude, ChatGPT, Codex and Cursor access to a Chirp home, signing in with the user's Chirp account; an organization-pinned variant is documen
  name: Chirp MCP Server
  slug: chirp-mcp-server
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: gRPC service `organization_access_control.AccessControlService` — use a gRPC client to call these methods.
  name: CHIRP Wireless Access Control (gRPC) API
  slug: chirpwireless-io-access-control-grpc-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: gRPC service `actuator_command.v2.ActuatorCommandService` — use a gRPC client to call these methods.
  name: CHIRP Wireless Actuator Command (gRPC) API
  slug: chirpwireless-io-actuator-command-grpc-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Api-Keys API from CHIRP Wireless — 4 operation(s) for api-keys.
  name: CHIRP Wireless API Keys API
  slug: chirpwireless-io-api-keys-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Commands API from CHIRP Wireless — 4 operation(s) for commands.
  name: CHIRP Wireless Commands API
  slug: chirpwireless-io-commands-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: gRPC service `connection.ConnectionService` — use a gRPC client to call these methods.
  name: CHIRP Wireless Connection (gRPC) API
  slug: chirpwireless-io-connection-grpc-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Connections API from CHIRP Wireless — 2 operation(s) for connections.
  name: CHIRP Wireless Connections API
  slug: chirpwireless-io-connections-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: gRPC service `connector.ConnectorService` — use a gRPC client to call these methods.
  name: CHIRP Wireless Connector (gRPC) API
  slug: chirpwireless-io-connector-grpc-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Connectors API from CHIRP Wireless — 1 operation(s) for connectors.
  name: CHIRP Wireless Connectors API
  slug: chirpwireless-io-connectors-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: gRPC service `dashboard.v2.DashboardService` — use a gRPC client to call these methods.
  name: CHIRP Wireless Dashboard (gRPC) API
  slug: chirpwireless-io-dashboard-grpc-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Dashboards API from CHIRP Wireless — 5 operation(s) for dashboards.
  name: CHIRP Wireless Dashboards API
  slug: chirpwireless-io-dashboards-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Devices API from CHIRP Wireless — 4 operation(s) for devices.
  name: CHIRP Wireless Devices API
  slug: chirpwireless-io-devices-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: gRPC service `digitaldevice.v2.DigitalDeviceService` — use a gRPC client to call these methods.
  name: CHIRP Wireless Digital Device (gRPC) API
  slug: chirpwireless-io-digital-device-grpc-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: gRPC service `OrganizationsService` — use a gRPC client to call these methods.
  name: CHIRP Wireless Organizations (gRPC) API
  slug: chirpwireless-io-organizations-grpc-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Orgs API from CHIRP Wireless — 8 operation(s) for orgs.
  name: CHIRP Wireless Orgs API
  slug: chirpwireless-io-orgs-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Rules API from CHIRP Wireless — 2 operation(s) for rules.
  name: CHIRP Wireless Rules API
  slug: chirpwireless-io-rules-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: gRPC service `sensorquery.v1.SensorQueryService` — use a gRPC client to call these methods.
  name: CHIRP Wireless Sensor Query (gRPC) API
  slug: chirpwireless-io-sensor-query-grpc-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: gRPC service `sensor_template.v2.SensorTemplateService` — use a gRPC client to call these methods.
  name: CHIRP Wireless Sensor Template (gRPC) API
  slug: chirpwireless-io-sensor-template-grpc-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Sensors API from CHIRP Wireless — 6 operation(s) for sensors.
  name: CHIRP Wireless Sensors API
  slug: chirpwireless-io-sensors-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Subscriptions API from CHIRP Wireless — 1 operation(s) for subscriptions.
  name: CHIRP Wireless Subscriptions API
  slug: chirpwireless-io-subscriptions-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Telemetry API from CHIRP Wireless — 3 operation(s) for telemetry.
  name: CHIRP Wireless Telemetry API
  slug: chirpwireless-io-telemetry-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: gRPC service `userprofile.UserProfileService` — use a gRPC client to call these methods.
  name: CHIRP Wireless User Profile (gRPC) API
  slug: chirpwireless-io-user-profile-grpc-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: The Users API from CHIRP Wireless — 1 operation(s) for users.
  name: CHIRP Wireless Users API
  slug: chirpwireless-io-users-api
- baseURL: https://api.chirpwireless.io
  baseurl_source: declared
  description: gRPC service `widget.v2.WidgetService` — use a gRPC client to call these methods.
  name: CHIRP Wireless Widget (gRPC) API
  slug: chirpwireless-io-widget-grpc-api
artifact_total: 40
common:
- group: other
  href: https://artifacts.apis.io/chirpwireless-io/capabilities/chirpwireless-io-capability-edges.yml
  title: CHIRP Wireless Business Capability Map
  type: CapabilityMap
  url: capabilities/chirpwireless-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chirpwireless-io/agentic-access/chirpwireless-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chirpwireless-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/chirpwireless-io/plans/chirpwireless-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chirpwireless-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chirpwireless-io/rules/chirpwireless-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chirpwireless-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chirpwireless-io/json-ld/chirpwireless-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chirpwireless-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/chirpwireless-io/vocabulary/chirpwireless-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chirpwireless-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chirpwireless-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chirpwireless-io/data-model/chirpwireless-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chirpwireless-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/chirpwireless-io/changelog/chirpwireless-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chirpwireless-io-changelog.yml
- group: start
  href: https://artifacts.apis.io/chirpwireless-io/sandbox/chirpwireless-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chirpwireless-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.kiloiot.io/trust-security-compliance/incident-response-and-vulnerability-reporting
- group: operate
  href: https://artifacts.apis.io/chirpwireless-io/lifecycle/chirpwireless-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/chirpwireless-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chirpwireless-io/lifecycle/chirpwireless-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chirpwireless-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chirpwireless-io/errors/chirpwireless-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chirpwireless-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chirpwireless-io/conformance/chirpwireless-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chirpwireless-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/chirpwireless-io/overlays/chirpwireless-io-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chirpwireless-io-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chirpwireless-io/llms/chirpwireless-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chirpwireless-io-llms.txt
- group: build
  href: https://artifacts.apis.io/chirpwireless-io/mcp/chirpwireless-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/chirpwireless-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chirpwireless-io/mcp/chirpwireless-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chirpwireless-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/chirpwireless-io/well-known/chirpwireless-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chirpwireless-io-security.txt
- group: agent
  href: https://artifacts.apis.io/chirpwireless-io/well-known/chirpwireless-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chirpwireless-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chirpwireless-io/hosts/chirpwireless-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chirpwireless-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/chirpwireless-io/integrations/chirpwireless-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chirpwireless-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chirpwireless-io/vendors/chirpwireless-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chirpwireless-io-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chirpwireless
- group: auth
  href: https://artifacts.apis.io/chirpwireless-io/authentication/chirpwireless-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chirpwireless-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chirpwireless-io/security/chirpwireless-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chirpwireless-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chirpwireless-io/security/chirpwireless-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chirpwireless-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chirpwireless.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chirpwireless.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chirpwireless.io/api/public-rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chirpwireless.io/first-steps
- group: operate
  title: ''
  type: Support
  url: https://docs.chirpwireless.io/get-help
- group: company
  title: ''
  type: Blog
  url: https://chirpwireless.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://chirpwireless.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://chirpwireless.io/start-free/
- group: start
  title: ''
  type: Login
  url: https://app.chirpwireless.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chirpwireless.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chirpwireless.io/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.chirpwireless.io/changelog
- group: commercial
  href: https://artifacts.apis.io/chirpwireless-io/terms/chirpwireless-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chirpwireless-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chirpwireless-io/privacy/chirpwireless-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chirpwireless-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chirpwireless-io/eligibility/chirpwireless-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chirpwireless-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chirpwireless-io/ai-preferences/chirpwireless-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chirpwireless-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chirpwireless-io/data-license/chirpwireless-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chirpwireless-io-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://chirpwireless.io/.well-known/agent-skills/index.json
created: '2026-11-03'
description: CHIRP Wireless (branded CHIRP / Chirp) is a remote home monitoring and automation platform that brings multi-brand LoRaWAN sensors, cameras (via Chirp Lens) and connected devices together, with an AI setup assistant, alerts, a visual rules engine for automations, and automatic device actions for remote homes and vacation rentals. Developers get programmatic access to home sensor data through a scoped-API-key REST API, an advanced gRPC API for on-premise integrations, and an MCP server for AI apps. Plans start with two devices free.
image: https://chirpwireless.io/images/chirp-og.jpg
json_schemas:
- name: Command
  property_count: 18
  slug: chirpwireless-io-command
jsonld:
- class_count: 2
  name: Chirpwireless Io Context
  property_count: 20
  slug: chirpwireless-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-auth.chirpwireless.io over streamable HTTP requiring OAuth.
  name: Chirp MCP Server
  slug: chirp-mcp-server
modified: '2026-11-03'
name: CHIRP Wireless
nav: Providers
network: true
overview: 'CHIRP Wireless publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Access Control (gRPC) API, Actuator Command (gRPC) API, API Keys API, and 22 more. Tagged areas include Company, Home Automation, IoT, LoRaWAN, and Sensors.


  The CHIRP Wireless catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CHIRP Wireless'' developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 39 more developer resources.'
plans:
- name: CHIRP Wireless Plans Pricing
  plan_count: 4
  slug: chirpwireless-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: CHIRP Wireless Rate Limits
  slug: chirpwireless-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: CHIRP Wireless API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 6
  slug: chirpwireless-io-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.5
  coverage:
    artifact_dirs: 38
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 55.2
    discoverability: 76.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chirpwireless-io/chirpwireless-io-2026-12-08T195947.png
security:
- kind: authentication
  name: CHIRP Wireless Authentication
  slug: chirpwireless-io-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: CHIRP Wireless Domain Security
  slug: chirpwireless-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CHIRP Wireless Vulnerability Disclosure
  slug: chirpwireless-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: chirpwireless-io-build-a-dashboard
  slug: chirpwireless-io-build-a-dashboard
  url: https://artifacts.apis.io/chirpwireless-io/skills/chirpwireless-io-build-a-dashboard.md
- name: chirpwireless-io-connect-a-sensor
  slug: chirpwireless-io-connect-a-sensor
  url: https://artifacts.apis.io/chirpwireless-io/skills/chirpwireless-io-connect-a-sensor.md
- name: chirpwireless-io-execute-device-command
  slug: chirpwireless-io-execute-device-command
  url: https://artifacts.apis.io/chirpwireless-io/skills/chirpwireless-io-execute-device-command.md
- name: chirpwireless-io-manage-household-members
  slug: chirpwireless-io-manage-household-members
  url: https://artifacts.apis.io/chirpwireless-io/skills/chirpwireless-io-manage-household-members.md
- name: chirpwireless-io-read-sensor-telemetry
  slug: chirpwireless-io-read-sensor-telemetry
  url: https://artifacts.apis.io/chirpwireless-io/skills/chirpwireless-io-read-sensor-telemetry.md
slug: chirpwireless-io
tags:
- Company
- Home Automation
- IoT
- LoRaWAN
- Sensors
- Remote Monitoring
- Smart Home
- MCP
website: https://chirpwireless.io/
---
