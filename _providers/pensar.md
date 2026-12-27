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
  - scopes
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
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Pensar Agentic Access
  operation_count: 75
  slug: pensar-agentic-access
  summary_line: 75 operations · 31 acting
api_count: 1
apis:
- description: Pensar's remote Model Context Protocol server (Streamable HTTP, OAuth 2.0 sign-in) lets AI tools list and dispatch pentests, review and update issues, request and refine remediations, search agent log
  name: Pensar MCP Server
  slug: pensar-mcp-server
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The agentLogs API from Pensar, for agentlogs.
  name: Pensar Agent Logs API
  slug: pensar-agentlogs-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The applications API from Pensar, for applications.
  name: Pensar Applications API
  slug: pensar-applications-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The auth API from Pensar, for auth.
  name: Pensar Auth API
  slug: pensar-auth-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The domains API from Pensar, for domains.
  name: Pensar Domains API
  slug: pensar-domains-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The endpoints API from Pensar, for endpoints.
  name: Pensar Endpoints API
  slug: pensar-endpoints-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The fixes API from Pensar, for fixes.
  name: Pensar Fixes API
  slug: pensar-fixes-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The incidents API from Pensar, for incidents.
  name: Pensar Incidents API
  slug: pensar-incidents-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The issues API from Pensar, for issues.
  name: Pensar Issues API
  slug: pensar-issues-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The knowledgeBase API from Pensar, for knowledgebase.
  name: Pensar Knowledge Base API
  slug: pensar-knowledgebase-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The pentests API from Pensar, for pentests.
  name: Pensar Pentests API
  slug: pensar-pentests-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The remediations API from Pensar, for remediations.
  name: Pensar Remediations API
  slug: pensar-remediations-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The topology API from Pensar, for topology.
  name: Pensar Topology API
  slug: pensar-topology-api
- baseURL: https://api.pensar.dev
  baseurl_source: declared
  description: The webhookEndpoints API from Pensar, for webhookendpoints.
  name: Pensar Webhook Endpoints API
  slug: pensar-webhookendpoints-api
artifact_total: 38
asyncapis:
- description: ''
  name: Pensar Webhooks
  slug: pensar-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/pensar/agentic-access/pensar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pensar-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pensar/plans/pensar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pensar-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pensar/rules/pensar-rules.yml
  title: ''
  type: Spectral
  url: rules/pensar-rules.yml
- group: design
  href: https://artifacts.apis.io/pensar/json-ld/pensar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pensar-context.jsonld
- group: design
  href: https://artifacts.apis.io/pensar/vocabulary/pensar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pensar-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pensar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pensar/asyncapi/pensar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pensar-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pensar/data-model/pensar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pensar-data-model.yml
- group: build
  href: https://artifacts.apis.io/pensar/cli/pensar-cli.yml
  title: ''
  type: CLI
  url: cli/pensar-cli.yml
- group: operate
  href: https://artifacts.apis.io/pensar/changelog/pensar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pensar-changelog.yml
- group: design
  href: https://artifacts.apis.io/pensar/conventions/pensar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pensar-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.pensarai.com
- group: auth
  href: https://artifacts.apis.io/pensar/security/pensar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pensar-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pensar/security/pensar-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pensar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pensar/scopes/pensar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pensar-scopes.yml
- group: operate
  href: https://artifacts.apis.io/pensar/lifecycle/pensar-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pensar-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pensar/lifecycle/pensar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pensar-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pensar/errors/pensar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pensar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pensar/conformance/pensar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pensar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pensar/llms/pensar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pensar-llms.txt
- group: agent
  href: https://artifacts.apis.io/pensar/llms/pensar-console-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pensar-console-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/pensar/mcp/pensar-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pensar-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pensar/mcp/pensar-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pensar-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pensar/well-known/pensar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pensar-security.txt
- group: auth
  href: https://artifacts.apis.io/pensar/well-known/pensar-pensar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pensar-pensar-security.txt
- group: auth
  href: https://artifacts.apis.io/pensar/well-known/pensar-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pensar-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/pensar/well-known/pensar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pensar-well-known.yml
- group: other
  href: https://artifacts.apis.io/pensar/hosts/pensar-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pensar-hosts.yml
- group: build
  href: https://artifacts.apis.io/pensar/integrations/pensar-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pensar-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pensar/vendors/pensar-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pensar-vendors.yml
- group: build
  href: https://artifacts.apis.io/pensar/packages/pensar-packages.yml
  title: ''
  type: SDKs
  url: packages/pensar-packages.yml
- group: build
  href: https://artifacts.apis.io/pensar/packages/pensar-packages.yml
  title: ''
  type: Packages
  url: packages/pensar-packages.yml
- group: auth
  href: https://artifacts.apis.io/pensar/authentication/pensar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pensar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pensar/security/pensar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pensar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pensar/security/pensar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pensar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pensar.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pensar.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pensar.dev/console/api/overview/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pensar.dev/console/overview/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.pensar.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pensarai
- group: start
  title: ''
  type: Login
  url: https://console.pensar.dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pensar.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pensar.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.pensar.dev/console/features/billing-usage
- group: other
  title: ''
  type: Subprocessors
  url: https://www.pensar.dev/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pensar.dev/privacy
created: '2026-12-23'
description: 'Pensar (PensarAI, Inc.) is a continuous adversarial testing platform: offensive AI agents use a customer''s source code, docs and business logic to plan attacks, then attack running systems (staging and preview deploys, APIs, AI agents, devices), prove exploits with reproducible proofs of concept, ship patches as pull requests and retest every fix. It publishes the Pensar Console REST API, a remote OAuth-protected MCP server, signed webhooks, and Apex, an open-source offensive security agent distributed as the pensar CLI and TypeScript SDK.'
image: https://www.pensar.dev/opengraph-image?b0e63e9b89821314
json_schemas:
- name: Incidents_getIncident_Response_200
  property_count: 34
  slug: pensar-incidents-get-incident-response-200
- name: IssueDetail
  property_count: 32
  slug: pensar-issue-detail
- name: PentestLaunchRequest
  property_count: 10
  slug: pensar-pentest-launch-request
- name: Remediation
  property_count: 16
  slug: pensar-remediation
- name: Retest
  property_count: 15
  slug: pensar-retest
- name: UpdateIssueRequest
  property_count: 10
  slug: pensar-update-issue-request
jsonld:
- class_count: 120
  name: Pensar Context
  property_count: 155
  slug: pensar-context
layout: provider
mcp_servers:
- description: Pensar's remote MCP server (Streamable HTTP) exposes the Pensar Console workspace to AI tools. Tool names below are the ones Pensar PUBLISHES in its docs; the live tools/list is OAuth-gated and was no
  name: Pensar MCP Server
  slug: pensar-mcp-server
modified: '2026-12-23'
name: Pensar
nav: Providers
network: true
overview: 'Pensar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Agent Logs API, Applications API, Auth API, and 11 more. Tagged areas include Company, Security, Penetration Testing, Application Security, and Offensive Security.


  The Pensar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pensar''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 40 more developer resources.'
plans:
- name: Pensar Plans Pricing
  plan_count: 2
  slug: pensar-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Pensar Rate Limits
  slug: pensar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Pensar API Rules
  rule_count: 55
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 10
  slug: pensar-rules
scopes:
- name: Pensar Scopes
  scope_count: 17
  slug: pensar-scopes
  summary_line: 17 scopes
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.73
      facet: regulatory
      mean: 15.1
      score: 53.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 61.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.94
  coverage:
    artifact_dirs: 29
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Pensar Authentication
  slug: pensar-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Pensar Domain Security
  slug: pensar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pensar Vulnerability Disclosure
  slug: pensar-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pensar Trust Center
  slug: pensar-trust-center
  summary_line: SOC 2 Type 2
skill_count: 6
skills:
- name: pensar-create-and-retrieve-application
  slug: pensar-create-and-retrieve-application
  url: https://artifacts.apis.io/pensar/skills/pensar-create-and-retrieve-application.md
- name: pensar-launch-and-track-pentest
  slug: pensar-launch-and-track-pentest
  url: https://artifacts.apis.io/pensar/skills/pensar-launch-and-track-pentest.md
- name: pensar-link-issue-pull-request
  slug: pensar-link-issue-pull-request
  url: https://artifacts.apis.io/pensar/skills/pensar-link-issue-pull-request.md
- name: pensar-manage-domain-allowlist
  slug: pensar-manage-domain-allowlist
  url: https://artifacts.apis.io/pensar/skills/pensar-manage-domain-allowlist.md
- name: pensar-register-webhook
  slug: pensar-register-webhook
  url: https://artifacts.apis.io/pensar/skills/pensar-register-webhook.md
- name: pensar-triage-and-remediate-issue
  slug: pensar-triage-and-remediate-issue
  url: https://artifacts.apis.io/pensar/skills/pensar-triage-and-remediate-issue.md
slug: pensar
tags:
- Company
- Security
- Penetration Testing
- Application Security
- Offensive Security
- AI Agents
- Vulnerability Management
- DevSecOps
website: https://pensar.dev
---
