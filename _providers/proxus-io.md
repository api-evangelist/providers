---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://{hub-host}:8443/api
  baseurl_source: declared
  description: OData v4 REST API served by every self-hosted Proxus hub on the same port as its screens. A user name and password (or an identity-provider access token) is exchanged for a bearer token, which then re
  name: Proxus Hub REST API
  slug: proxus-hub-rest-api
- description: Model Context Protocol server built into every self-hosted Proxus hub at /mcp over Streamable HTTP. An AI assistant signs in as a Proxus user inside the conversation and reads plant model, device stat
  name: Proxus Hub MCP Server
  slug: proxus-hub-mcp-server
- description: 'Open-source, Apache-2.0 MCP server distributed as a single Native AOT binary and an OCI image that runs locally over stdio and gives Claude, Cursor, VS Code and other MCP clients read-only Modbus TCP '
  name: Proxus Industrial MCP Server
  slug: proxus-industrial-mcp-server
- description: MQTT broker built into every Proxus edge gateway that publishes live tag values, device state and alarms on topics following the plant Unified Namespace (enterprise, site, area, line, equipment), with
  name: Proxus Unified Namespace MQTT
  slug: proxus-uns-mqtt
artifact_total: 22
common:
- group: operate
  href: https://artifacts.apis.io/proxus-io/rate-limits/proxus-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proxus-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proxus-io/plans/proxus-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxus-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proxus-io/rules/proxus-io-rules.yml
  title: ''
  type: Spectral
  url: rules/proxus-io-rules.yml
- group: design
  href: https://artifacts.apis.io/proxus-io/json-ld/proxus-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proxus-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/proxus-io/vocabulary/proxus-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proxus-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/proxus-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/proxus-io/data-model/proxus-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proxus-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/proxus-io/changelog/proxus-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/proxus-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/proxus-io/conventions/proxus-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proxus-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/proxus-io/sandbox/proxus-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/proxus-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://proxus.io/trust/
- group: auth
  href: https://artifacts.apis.io/proxus-io/security/proxus-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/proxus-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/proxus-io/security/proxus-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/proxus-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proxus-io/authentication/proxus-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proxus-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/proxus-io/lifecycle/proxus-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proxus-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/proxus-io/errors/proxus-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/proxus-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/proxus-io/conformance/proxus-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proxus-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proxus-io/llms/proxus-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proxus-io-llms.txt
- group: build
  href: https://artifacts.apis.io/proxus-io/mcp/proxus-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/proxus-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/proxus-io/mcp/proxus-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proxus-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/proxus-io/well-known/proxus-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proxus-io-security.txt
- group: agent
  href: https://artifacts.apis.io/proxus-io/well-known/proxus-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proxus-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/proxus-io/hosts/proxus-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proxus-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/proxus-io/integrations/proxus-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/proxus-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/proxus-io/vendors/proxus-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proxus-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/proxus-io/packages/proxus-io-packages.yml
  title: ''
  type: SDKs
  url: packages/proxus-io-packages.yml
- group: build
  href: https://artifacts.apis.io/proxus-io/packages/proxus-io-packages.yml
  title: ''
  type: Packages
  url: packages/proxus-io-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://proxus.io/trust/
- group: auth
  href: https://artifacts.apis.io/proxus-io/security/proxus-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proxus-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proxus-io/security/proxus-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxus-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proxus.io/
- group: docs
  title: ''
  type: Documentation
  url: https://proxus.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://proxus.io/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://proxus.io/docs/get-started/
- group: company
  title: ''
  type: Blog
  url: https://proxus.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://proxus.io/changelog/
- group: start
  title: ''
  type: Login
  url: https://portal.proxus.io
- group: commercial
  title: ''
  type: Pricing
  url: https://proxus.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proxus.io/privacy-policy/
- group: operate
  title: ''
  type: Roadmap
  url: https://proxus.io/roadmap/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proxus.io/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/proxus-io
- group: operate
  title: ''
  type: Support
  url: https://proxus.io/contact/
created: '2026-12-25'
description: Proxus is an industrial IoT and Unified Namespace platform built by Proxus Yazılım Hizmetleri İthalat İhracat Sanayi ve Ticaret Limited Şirketi (Çorlu, Türkiye). It connects PLCs, CNCs, robots, meters and OPC UA sources through edge gateways to a self-hosted hub that stores telemetry, runs rules and pipelines, publishes live values over MQTT and Sparkplug B, and delivers data to databases, brokers and clouds. Every hub serves an OData v4 REST API, a SQL telemetry API, an MQTT Unified Namespace and a built-in MCP server for AI agents, and the company also publishes the open-source, Apache-2.0 Proxus Industrial MCP Server that gives AI assistants read-only Modbus TCP and OPC UA access to listed devices.
image: https://proxus.io/og-image.png
json_schemas:
- name: GetApiOdataDeviceResponse
  property_count: 2
  slug: proxus-io-get-api-odata-device-response
- name: PostApiAuthenticationAuthenticateRequest
  property_count: 2
  slug: proxus-io-post-api-authentication-authenticate-request
- name: PostApiAuthenticationExchangeRequest
  property_count: 1
  slug: proxus-io-post-api-authentication-exchange-request
- name: PostApiAuthenticationExchangeResponse
  property_count: 1
  slug: proxus-io-post-api-authentication-exchange-response
- name: PostApiWorkOrdersRequest
  property_count: 10
  slug: proxus-io-post-api-work-orders-request
- name: PostApiWorkOrdersResponse
  property_count: 3
  slug: proxus-io-post-api-work-orders-response
jsonld:
- class_count: 8
  name: Proxus Io Context
  property_count: 18
  slug: proxus-io-context
layout: provider
mcp_servers:
- description: MCP server; 72 tools listed.
  name: Proxus Industrial MCP Server
  slug: proxus-industrial-mcp-server
- description: ''
  name: Proxus MCP Server
  slug: server-json
modified: '2026-12-25'
name: Proxus
nav: Providers
network: true
overview: 'Proxus is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Hub REST API, and 3 more. Tagged areas include Company, Industrial IoT, Unified Namespace, MCP, and OPC UA.


  The Proxus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Proxus'' developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 36 more developer resources.'
plans:
- name: Proxus Plans Pricing
  plan_count: 4
  slug: proxus-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: Proxus Rate Limits
  slug: proxus-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Proxus API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: proxus-io-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 54.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.89
  coverage:
    artifact_dirs: 26
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 28.0
    developer_ergonomics: 62.2
    discoverability: 78.3
    operational_transparency: 61.9
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Proxus Authentication
  slug: proxus-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Proxus Domain Security
  slug: proxus-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Proxus Vulnerability Disclosure
  slug: proxus-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Proxus Trust Center
  slug: proxus-io-trust-center
  summary_line: ISO 27001:2022, ISO 9001:2015
skill_count: 2
skills:
- name: proxus-io-query-telemetry
  slug: proxus-io-query-telemetry
  url: https://artifacts.apis.io/proxus-io/skills/proxus-io-query-telemetry.md
- name: proxus-io-read-devices
  slug: proxus-io-read-devices
  url: https://artifacts.apis.io/proxus-io/skills/proxus-io-read-devices.md
slug: proxus-io
tags:
- Company
- Industrial IoT
- Unified Namespace
- MCP
- OPC UA
- Modbus
- MQTT
- Manufacturing
- OData
- Historian
website: https://proxus.io/
---
