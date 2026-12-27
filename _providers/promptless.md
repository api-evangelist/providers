---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 72.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Promptless Agentic Access
  operation_count: 18
  slug: promptless-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- description: Hosted remote Model Context Protocol server that lets coding agents and chat apps hand documentation tasks to Promptless, review and edit suggestions, maintain docs screenshots and (on the with-direct
  name: Promptless MCP Server
  slug: promptless-mcp-server
- baseURL: https://api.gopromptless.ai
  baseurl_source: declared
  description: The Agent sign-up API from Promptless, for agent sign-up.
  name: Promptless Agent sign-up API
  slug: promptless-agent-sign-up-api
- baseURL: https://api.gopromptless.ai
  baseurl_source: declared
  description: The Read endpoints API from Promptless, for read endpoints.
  name: Promptless Read endpoints API
  slug: promptless-read-endpoints-api
- baseURL: https://api.gopromptless.ai
  baseurl_source: declared
  description: The Term base API from Promptless, for term base.
  name: Promptless Term base API
  slug: promptless-term-base-api
- baseURL: https://api.gopromptless.ai
  baseurl_source: declared
  description: The Triggers API from Promptless, for triggers.
  name: Promptless Triggers API
  slug: promptless-triggers-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/promptless/agentic-access/promptless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/promptless-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/promptless/rate-limits/promptless-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/promptless-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/promptless/plans/promptless-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptless-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/promptless/rules/promptless-rules.yml
  title: ''
  type: Spectral
  url: rules/promptless-rules.yml
- group: design
  href: https://artifacts.apis.io/promptless/json-ld/promptless-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/promptless-context.jsonld
- group: design
  href: https://artifacts.apis.io/promptless/vocabulary/promptless-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/promptless-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/promptless/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/promptless/data-model/promptless-data-model.yml
  title: ''
  type: DataModel
  url: data-model/promptless-data-model.yml
- group: build
  href: https://artifacts.apis.io/promptless/cli/promptless-cli.yml
  title: ''
  type: CLI
  url: cli/promptless-cli.yml
- group: operate
  href: https://artifacts.apis.io/promptless/changelog/promptless-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/promptless-changelog.yml
- group: design
  href: https://artifacts.apis.io/promptless/conventions/promptless-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/promptless-conventions.yml
- group: design
  href: https://artifacts.apis.io/promptless/conventions/promptless-conventions.yml
  title: ''
  type: Conventions
  url: conventions/promptless-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.promptless.ai/
- group: auth
  href: https://artifacts.apis.io/promptless/security/promptless-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/promptless-trust-center.yml
- group: design
  href: https://artifacts.apis.io/promptless/lifecycle/promptless-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/promptless-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/promptless/errors/promptless-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/promptless-problem-types.yml
- group: design
  href: https://artifacts.apis.io/promptless/conformance/promptless-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promptless-conformance.yml
- group: agent
  href: https://artifacts.apis.io/promptless/llms/promptless-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptless-llms.txt
- group: build
  href: https://artifacts.apis.io/promptless/mcp/promptless-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/promptless-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/promptless/mcp/promptless-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/promptless-mcp.yml
- group: agent
  href: https://artifacts.apis.io/promptless/well-known/promptless-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promptless-well-known.yml
- group: other
  href: https://artifacts.apis.io/promptless/hosts/promptless-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/promptless-hosts.yml
- group: build
  href: https://artifacts.apis.io/promptless/integrations/promptless-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/promptless-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/promptless/vendors/promptless-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/promptless-vendors.yml
- group: build
  href: https://artifacts.apis.io/promptless/packages/promptless-packages.yml
  title: ''
  type: SDKs
  url: packages/promptless-packages.yml
- group: build
  href: https://artifacts.apis.io/promptless/packages/promptless-packages.yml
  title: ''
  type: Packages
  url: packages/promptless-packages.yml
- group: auth
  href: https://artifacts.apis.io/promptless/authentication/promptless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/promptless-authentication.yml
- group: auth
  href: https://artifacts.apis.io/promptless/security/promptless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptless-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promptless.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://promptless.ai/docs/for-docs/start-here/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://promptless.ai/docs/for-docs/automate/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://promptless.ai/docs/for-docs/start-here/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://promptless.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://promptless.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://promptless.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://promptless.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promptless.ai/terms
- group: start
  title: ''
  type: Login
  url: https://app.gopromptless.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Promptless
- group: other
  title: ''
  type: Subprocessors
  url: https://promptless.ai/docs/for-docs/start-here/security/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://promptless.ai/docs/for-docs/start-here/security/compliance
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://promptless.ai/docs/for-docs/start-here/security/privacy
created: '2026-12-23'
description: 'Promptless is an AI agent that keeps documentation current: it watches pull requests, Slack threads, support tickets and other triggers, drafts documentation updates as suggestions for review, and opens docs pull requests. It also offers Promptless Instruction Governance (PIG) for managing coding-agent instructions. Developers can drive it over a hosted MCP server (OAuth, no API key) from Claude Code, Codex, Cursor, Claude and ChatGPT, over the Promptless REST API with an organization API key (submit tasks, follow them, read suggestions, manage the term base), and through the @promptless/cli command-line tool. Backed by Y Combinator.'
image: https://promptless.ai/favicon.ico
json_schemas:
- name: ApiTriggerAcceptedResponse
  property_count: 2
  slug: promptless-api-trigger-accepted-response
- name: ApiTriggerIntakeRequest
  property_count: 3
  slug: promptless-api-trigger-intake-request
- name: CreateAgentSignupResponse
  property_count: 6
  slug: promptless-create-agent-signup-response
- name: TaskStatusResponse
  property_count: 11
  slug: promptless-task-status-response
- name: TermRevisionResponse
  property_count: 3
  slug: promptless-term-revision-response
- name: TermRevision
  property_count: 12
  slug: promptless-term-revision
jsonld:
- class_count: 42
  name: Promptless Context
  property_count: 112
  slug: promptless-context
layout: provider
mcp_servers:
- description: Hosted remote MCP server for Promptless. Clients sign in with OAuth (dynamic client registration, no scopes, no API key). Tool names are as documented in the provider MCP tools reference; the live too
  name: Promptless MCP Server
  slug: promptless-mcp-server
modified: '2026-12-23'
name: Promptless
nav: Providers
network: true
overview: 'Promptless publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent sign-up API, Read endpoints API, Term base API, and 2 more. Tagged areas include Company, Documentation, AI Agents, Developer Tools, and MCP.


  The Promptless catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Promptless'' developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 35 more developer resources.'
plans:
- name: Promptless Plans Pricing
  plan_count: 9
  slug: promptless-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Promptless Rate Limits
  slug: promptless-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Promptless API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 10
  slug: promptless-rules
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.68
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Promptless Authentication
  slug: promptless-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Promptless Domain Security
  slug: promptless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Promptless Trust Center
  slug: promptless-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: promptless-manage-term-base
  slug: promptless-manage-term-base
  url: https://artifacts.apis.io/promptless/skills/promptless-manage-term-base.md
- name: promptless-poll-suggestions
  slug: promptless-poll-suggestions
  url: https://artifacts.apis.io/promptless/skills/promptless-poll-suggestions.md
- name: promptless-submit-docs-task
  slug: promptless-submit-docs-task
  url: https://artifacts.apis.io/promptless/skills/promptless-submit-docs-task.md
slug: promptless
tags:
- Company
- Documentation
- AI Agents
- Developer Tools
- MCP
- Technical Writing
- Automation
website: https://promptless.ai/
---
