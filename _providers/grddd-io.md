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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: GRDDD Agentic Access
  operation_count: 4
  slug: grddd-io-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP) that gives Claude and other MCP clients one GRDDD Environment: its Systems, workflows, tasks, signals and team, with every write passing the Envi'
  name: GRDDD MCP Server
  slug: grddd-mcp
- description: 'HTTP interface that lets an agent from any vendor ask a GRDDD Environment before each action (allow, held or deny), poll or receive a signed callback for held decisions, and report what it did to the '
  name: GRDDD Agent Gate
  slug: grddd-agent-gate
- baseURL: https://www.grddd.io/api/v1
  baseurl_source: declared
  description: Records of a workflow or System being run.
  name: GRDDD Executions API
  slug: grddd-io-executions-api
- baseURL: https://www.grddd.io/api/v1
  baseurl_source: declared
  description: Named areas of the business, such as Finance or Product.
  name: GRDDD Systems API
  slug: grddd-io-systems-api
- baseURL: https://www.grddd.io/api/v1
  baseurl_source: declared
  description: Ordered stages a System carries out.
  name: GRDDD Workflows API
  slug: grddd-io-workflows-api
artifact_total: 21
asyncapis:
- description: ''
  name: Grddd Io Webhooks
  slug: grddd-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/grddd-io/agentic-access/grddd-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grddd-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/grddd-io/rate-limits/grddd-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grddd-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grddd-io/plans/grddd-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grddd-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/grddd-io/rules/grddd-io-rules.yml
  title: ''
  type: Spectral
  url: rules/grddd-io-rules.yml
- group: design
  href: https://artifacts.apis.io/grddd-io/json-ld/grddd-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grddd-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/grddd-io/vocabulary/grddd-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grddd-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/grddd-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grddd-io/asyncapi/grddd-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/grddd-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/grddd-io/data-model/grddd-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grddd-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/grddd-io/changelog/grddd-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/grddd-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/grddd-io/conventions/grddd-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/grddd-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/grddd-io/conventions/grddd-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/grddd-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/grddd-io/sandbox/grddd-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/grddd-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/grddd-io/scopes/grddd-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/grddd-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/grddd-io/lifecycle/grddd-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/grddd-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/grddd-io/errors/grddd-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grddd-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/grddd-io/conformance/grddd-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grddd-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grddd-io/llms/grddd-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grddd-io-llms.txt
- group: build
  href: https://artifacts.apis.io/grddd-io/mcp/grddd-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/grddd-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/grddd-io/mcp/grddd-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/grddd-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/grddd-io/well-known/grddd-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grddd-io-security.txt
- group: auth
  href: https://artifacts.apis.io/grddd-io/well-known/grddd-io-grddd-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grddd-io-grddd-security.txt
- group: agent
  href: https://artifacts.apis.io/grddd-io/well-known/grddd-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grddd-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/grddd-io/hosts/grddd-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/grddd-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/grddd-io/integrations/grddd-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/grddd-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/grddd-io/vendors/grddd-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/grddd-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.grddd.io/security
- group: auth
  href: https://artifacts.apis.io/grddd-io/authentication/grddd-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grddd-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/grddd-io/security/grddd-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grddd-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/grddd-io/security/grddd-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grddd-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grddd.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.grddd.io/help
- group: start
  title: ''
  type: GettingStarted
  url: https://www.grddd.io/help/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.grddd.io/help
- group: company
  title: ''
  type: Blog
  url: https://www.grddd.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.grddd.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.grddd.io/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://www.grddd.io/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://www.grddd.io/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grddd.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grddd.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Digital-Development-Design
- group: operate
  title: ''
  type: StatusPage
  url: https://www.grddd.io/status
- group: other
  title: ''
  type: Subprocessors
  url: https://www.grddd.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.grddd.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.grddd.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.grddd.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.grddd.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://www.grddd.io/privacy
created: '2026-12-25'
description: 'GRDDD (GRDDD INC., Canada) is an AI agent governance platform it calls organized intelligence for a business: each System (a named area of the business) acts at an autonomy level the owner sets, anything above that level waits in Approvals for a named person, and every action, held action and refusal is written to an append-only audit trail. Developers reach it through a REST API that reads Systems, workflows and executions and records workflow runs, a remote MCP server for Claude and other MCP clients, and an agent gate that lets agents from any vendor ask before acting and report what they did.'
image: https://www.grddd.io/opengraph-image
json_schemas:
- name: Execution
  property_count: 9
  slug: grddd-io-execution
- name: System
  property_count: 10
  slug: grddd-io-system
- name: Workflow
  property_count: 10
  slug: grddd-io-workflow
jsonld:
- class_count: 4
  name: Grddd Io Context
  property_count: 20
  slug: grddd-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.grddd.io requiring OAuth; 32 tools listed.
  name: GRDDD MCP Server
  slug: grddd-mcp-server
modified: '2026-12-25'
name: GRDDD
nav: Providers
network: true
overview: 'GRDDD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Executions API, Systems API, Workflows API, and 2 more. Tagged areas include AI Agents, Agent Governance, Approvals, Audit Trail, and MCP.


  The GRDDD catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GRDDD''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, support, engineering blog, and 42 more developer resources.'
plans:
- name: GRDDD Plans Pricing
  plan_count: 4
  slug: grddd-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: GRDDD Rate Limits
  slug: grddd-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: GRDDD API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: grddd-io-rules
scopes:
- name: GRDDD Scopes
  scope_count: 2
  slug: grddd-io-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 69.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.7
      facet: regulatory
      mean: 15.1
      score: 59.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.49
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 83.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 59.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GRDDD Authentication
  slug: grddd-io-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: GRDDD Domain Security
  slug: grddd-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: GRDDD Vulnerability Disclosure
  slug: grddd-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: grddd-review-executions
  slug: grddd-io-review-executions
  url: https://artifacts.apis.io/grddd-io/skills/grddd-io-review-executions.md
- name: grddd-run-a-workflow
  slug: grddd-io-run-a-workflow
  url: https://artifacts.apis.io/grddd-io/skills/grddd-io-run-a-workflow.md
slug: grddd-io
tags:
- AI Agents
- Agent Governance
- Approvals
- Audit Trail
- MCP
- Workflows
- Automation
- Company
website: https://www.grddd.io/
---
