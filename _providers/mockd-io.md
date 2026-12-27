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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: http://localhost:4290
  baseurl_source: declared
  description: The Mockd Admin API is the control plane of a self-hosted mockd server. It manages mock endpoints across all supported protocols, stateful resources, request logs, recordings, chaos fault injection, v
  name: Mockd Admin API
  slug: mockd-admin-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/mockd-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/mockd-io/integrations/mockd-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mockd-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/mockd-io/rate-limits/mockd-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mockd-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mockd-io/plans/mockd-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mockd-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mockd-io/rules/mockd-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mockd-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mockd-io/json-ld/mockd-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mockd-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mockd-io/vocabulary/mockd-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mockd-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mockd-io/data-model/mockd-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mockd-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/mockd-io/cli/mockd-io-cli.yml
  title: ''
  type: CLI
  url: cli/mockd-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/mockd-io/changelog/mockd-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mockd-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mockd-io/conventions/mockd-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mockd-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mockd-io/authentication/mockd-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mockd-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/mockd-io/lifecycle/mockd-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mockd-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mockd-io/errors/mockd-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mockd-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mockd-io/conformance/mockd-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mockd-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mockd-io/llms/mockd-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mockd-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mockd-io/mcp/mockd-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mockd-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mockd-io/mcp/mockd-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mockd-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mockd-io/well-known/mockd-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mockd-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mockd-io/hosts/mockd-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mockd-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mockd-io/vendors/mockd-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mockd-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/mockd-io/packages/mockd-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mockd-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mockd-io/packages/mockd-io-packages.yml
  title: ''
  type: Packages
  url: packages/mockd-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/mockd-io/security/mockd-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mockd-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mockd.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mockd.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mockd.io/getting-started/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mockd.io/reference/admin-api/
- group: company
  title: ''
  type: Blog
  url: https://mockd.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://mockd.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getmockd
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/getmockd/mockd
- group: commercial
  title: ''
  type: Pricing
  url: https://mockd.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mockd.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mockd.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://mockd.io/auth/register
- group: other
  title: ''
  type: Features
  url: https://mockd.io/features
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mockd.io/privacy
created: '2026-12-25'
description: Mockd is an open-source (Apache 2.0), multi-protocol API mock server distributed as a single Go binary. It mocks HTTP/REST, GraphQL, gRPC, WebSocket, MQTT, Server-Sent Events, SOAP and OAuth from one process, with request matching, response templating with faker data, stateful CRUD resources, proxy recording and replay, chaos engineering and mock verification. Mocks are managed through a self-hosted Admin API, a CLI, a web dashboard and a built-in Model Context Protocol (MCP) server for AI coding agents, and can be imported from OpenAPI, Postman, HAR, WireMock, cURL, WSDL and Mockoon. Paid cloud sync and team plans are announced as coming soon.
image: https://mockd.io/favicon.png
json_schemas:
- name: GetGrpcConnectionsIdResponse
  property_count: 7
  slug: mockd-io-get-grpc-connections-id-response
- name: GetGrpcStatsResponse
  property_count: 6
  slug: mockd-io-get-grpc-stats-response
- name: GetMqttIdStatusResponse
  property_count: 4
  slug: mockd-io-get-mqtt-id-status-response
- name: GetMqttRecordingsIdResponse
  property_count: 5
  slug: mockd-io-get-mqtt-recordings-id-response
- name: GetSseConnectionsIdResponse
  property_count: 9
  slug: mockd-io-get-sse-connections-id-response
- name: PostRequestsStreamResponse
  property_count: 4
  slug: mockd-io-post-requests-stream-response
jsonld:
- class_count: 67
  name: Mockd Io Context
  property_count: 95
  slug: mockd-io-context
layout: provider
mcp_servers:
- description: MCP server; 18 tools listed.
  name: Mockd MCP server
  slug: mockd-mcp-server
modified: '2026-12-25'
name: Mockd
nav: Providers
network: true
overview: 'Mockd is listed with 1 API on the [APIs.io](https://apis.io/) network: Admin API. Tagged areas include Company, API Mocking, Mock Servers, Testing, and Open Source.


  The Mockd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mockd''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 31 more developer resources.'
plans:
- name: Mockd Plans Pricing
  plan_count: 4
  slug: mockd-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Mockd Rate Limits
  slug: mockd-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Mockd API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: mockd-io-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 45.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.89
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 59.9
    discoverability: 63.3
    operational_transparency: 38.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Mockd Authentication
  slug: mockd-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Mockd Domain Security
  slug: mockd-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: create-and-verify-mock
  slug: mockd-io-create-and-verify-mock
  url: https://artifacts.apis.io/mockd-io/skills/mockd-io-create-and-verify-mock.md
- name: reset-stateful-resources
  slug: mockd-io-reset-stateful-resources
  url: https://artifacts.apis.io/mockd-io/skills/mockd-io-reset-stateful-resources.md
slug: mockd-io
tags:
- Company
- API Mocking
- Mock Servers
- Testing
- Open Source
- MCP
- Developer Tools
- Chaos Engineering
- Service Virtualization
website: https://mockd.io/
---
