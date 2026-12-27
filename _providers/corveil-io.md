---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP) exposing Corveil''s first-party tools in three namespaces: ontology_* to read and write the organization''s knowledge graph, control_* to operate C'
  name: Corveil MCP
  slug: corveil-mcp
- baseURL: https://corveil.io/v1
  baseurl_source: declared
  description: OpenAI-compatible REST API that proxies LLM requests (chat completions, streaming, model listing, plus Anthropic-style messages) through one governed endpoint, so every call is logged, priced and held
  name: Corveil AI Gateway
  slug: corveil-ai-gateway
- baseURL: https://corveil.io
  baseurl_source: declared
  description: 'Inbound webhook endpoints on a Corveil instance: webhook trigger URLs that start one of an organization''s Workforce jobs from a signed or unsigned JSON POST (with X-Delivery-Id de-duplication and per-'
  name: Corveil Webhooks
  slug: core-api
- baseURL: https://corveil.io
  baseurl_source: declared
  description: 'Sensor management and custom-event ingestion for Corvus, Corveil''s knowledge graph: create and list sensors, confirm a sensor''s signal-to-entity-type bindings, rotate a webhook sensor''s URL, and POST '
  name: Corveil Sensors API
  slug: sensors-api
artifact_total: 28
asyncapis:
- description: ''
  name: Corveil Io Webhooks
  slug: corveil-io-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/corveil-io/well-known/corveil-io-corveil-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corveil-io-corveil-security.txt
- group: build
  href: https://artifacts.apis.io/corveil-io/integrations/corveil-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/corveil-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/corveil-io/rate-limits/corveil-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corveil-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corveil-io/plans/corveil-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corveil-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corveil-io/rules/corveil-io-rules.yml
  title: ''
  type: Spectral
  url: rules/corveil-io-rules.yml
- group: design
  href: https://artifacts.apis.io/corveil-io/json-ld/corveil-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corveil-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/corveil-io/vocabulary/corveil-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corveil-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corveil-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corveil-io/asyncapi/corveil-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/corveil-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/corveil-io/data-model/corveil-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corveil-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/corveil-io/cli/corveil-io-cli.yml
  title: ''
  type: CLI
  url: cli/corveil-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/corveil-io/changelog/corveil-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/corveil-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/corveil-io/conventions/corveil-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/corveil-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/corveil-io/conventions/corveil-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corveil-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://corveil.com/trust/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/corveil-io/authentication/corveil-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corveil-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corveil-io/scopes/corveil-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corveil-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/corveil-io/lifecycle/corveil-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corveil-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corveil-io/errors/corveil-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corveil-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corveil-io/conformance/corveil-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corveil-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corveil-io/llms/corveil-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corveil-io-llms.txt
- group: build
  href: https://artifacts.apis.io/corveil-io/mcp/corveil-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/corveil-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/corveil-io/mcp/corveil-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corveil-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/corveil-io/well-known/corveil-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corveil-io-security.txt
- group: agent
  href: https://artifacts.apis.io/corveil-io/well-known/corveil-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corveil-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/corveil-io/hosts/corveil-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/corveil-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/corveil-io/vendors/corveil-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/corveil-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/corveil-io/packages/corveil-io-packages.yml
  title: ''
  type: SDKs
  url: packages/corveil-io-packages.yml
- group: build
  href: https://artifacts.apis.io/corveil-io/packages/corveil-io-packages.yml
  title: ''
  type: Packages
  url: packages/corveil-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.corveil.com/
- group: auth
  href: https://artifacts.apis.io/corveil-io/security/corveil-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/corveil-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/corveil-io/security/corveil-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corveil-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corveil-io/security/corveil-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corveil-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corveil.io/
- group: docs
  title: ''
  type: Documentation
  url: https://corveil.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://corveil.com/docs/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://corveil.io/ui/signup
- group: start
  title: ''
  type: Login
  url: https://corveil.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corveil.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corveil.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corveil
- group: company
  title: ''
  type: About
  url: https://corveil.com/company
- group: other
  title: ''
  type: Subprocessors
  url: https://corveil.com/trust
- group: other
  title: ''
  type: DataResidency
  url: https://corveil.com/trust
- group: other
  title: ''
  type: SBOM
  url: https://github.com/corveil/corveil-releases/releases/tag/v0.5.29
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://corveil.com/docs/security/data-deletion
- group: other
  title: ''
  type: ExitAssistance
  url: https://corveil.com/terms
created: '2026-12-24'
description: Corveil (Corveil, Inc.) is an AI gateway that builds a company knowledge graph. Coding agents and AI clients such as Claude Code, Cursor, Codex and Claude Desktop are routed through one governed, OpenAI-compatible endpoint with budgets, guardrails, tool policies and an audit trail, while sensors ingest chat, meetings, tickets, code, documents and CRM data into a per-organization knowledge graph (Corvus). Agents read and write that graph as shared memory through a remote MCP server at corveil.io/mcp, secured with API keys, agent keys or OAuth 2.0 with dynamic client registration, and a corveil CLI exposes the same graph from the terminal.
image: https://corveil.com/assets/corveil_brandmark.png
json_schemas:
- name: GetApiOntologySensorsIdBindingsResponse
  property_count: 1
  slug: corveil-io-get-api-ontology-sensors-id-bindings-response
- name: GetApiSensorsResponse
  property_count: 1
  slug: corveil-io-get-api-sensors-response
- name: GetV1ModelsResponse
  property_count: 1
  slug: corveil-io-get-v1-models-response
- name: PostApiSensorsRequest
  property_count: 5
  slug: corveil-io-post-api-sensors-request
- name: PostApiSensorsResponse
  property_count: 2
  slug: corveil-io-post-api-sensors-response
- name: PostAuthCliExchangeRequest
  property_count: 2
  slug: corveil-io-post-auth-cli-exchange-request
- name: PostAuthCliExchangeResponse
  property_count: 1
  slug: corveil-io-post-auth-cli-exchange-response
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: corveil-io-post-v1-chat-completions-request
- name: PostV1MessagesRequest
  property_count: 2
  slug: corveil-io-post-v1-messages-request
- name: PostV1MessagesResponse
  property_count: 1
  slug: corveil-io-post-v1-messages-response
- name: PostWebhooksWebhookTokenRequest
  property_count: 10
  slug: corveil-io-post-webhooks-webhook-token-request
- name: PostWebhooksWebhookTokenResponse
  property_count: 5
  slug: corveil-io-post-webhooks-webhook-token-response
jsonld:
- class_count: 7
  name: Corveil Io Context
  property_count: 23
  slug: corveil-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at corveil.io over streamable HTTP requiring OAuth; 22 tools listed.
  name: Corveil MCP Server
  slug: com-corveil-corveil
modified: '2026-12-24'
name: Corveil
nav: Providers
network: true
overview: 'Corveil is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including AI Gateway, Webhooks, Sensors API, and 1 more. Tagged areas include Company, AI Gateway, Knowledge Graph, MCP, and AI Governance.


  The Corveil catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Corveil''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, signup flow, and 41 more developer resources.'
plans:
- name: Corveil Plans Pricing
  plan_count: 1
  slug: corveil-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Corveil Rate Limits
  slug: corveil-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Corveil API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: corveil-io-rules
scopes:
- name: Corveil Scopes
  scope_count: 6
  slug: corveil-io-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.42
      facet: regulatory
      mean: 15.1
      score: 57.9
      weight: 0.15
    base: 53.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.82
  coverage:
    artifact_dirs: 28
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 34.1
    developer_ergonomics: 55.8
    discoverability: 90.0
    operational_transparency: 78.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 57.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Corveil Authentication
  slug: corveil-io-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Corveil Domain Security
  slug: corveil-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Corveil Vulnerability Disclosure
  slug: corveil-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Corveil Trust Center
  slug: corveil-io-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: corveil-memory
  slug: corveil-io-corveil-memory
  url: https://artifacts.apis.io/corveil-io/skills/corveil-io-corveil-memory.md
slug: corveil-io
tags:
- Company
- AI Gateway
- Knowledge Graph
- MCP
- AI Governance
- LLM
- Agents
- Developer Tools
website: https://corveil.io/
---
