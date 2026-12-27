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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 7
  name: Sinatra Agentic Access
  operation_count: 62
  slug: sinatra-dev-agentic-access
  summary_line: 62 operations · 39 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, OAuth sign-in or personal access token) for starting and following Sinatra tasks from Claude Code, Codex, Cursor, claude.ai, ChatGPT and other MCP clients, as liste
  name: Sinatra MCP Server
  slug: sinatra-mcp-server
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: Manage workspace invitations, access requests, membership and ownership.
  name: Sinatra Access API
  slug: sinatra-dev-access-api
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: Read workspace billing status and open owner-only Stripe checkout or billing management.
  name: Sinatra Billing API
  slug: sinatra-dev-billing-api
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: Connect services such as Neon and Supabase whose hosted MCP servers the workspace's agents read through, and disconnect them. Connecting is available only in workspaces with connectors enabled; listin
  name: Sinatra Connectors API
  slug: sinatra-dev-connectors-api
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: Get browser handoffs for workspace integrations and personal Telegram linking.
  name: Sinatra Integrations API
  slug: sinatra-dev-integrations-api
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: The token and who it acts as.
  name: Sinatra Me API
  slug: sinatra-dev-me-api
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: A task's conversation.
  name: Sinatra Messages API
  slug: sinatra-dev-messages-api
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: Read workspace model defaults and configured providers; owners manage defaults and owners or admins manage API keys.
  name: Sinatra Models API
  slug: sinatra-dev-models-api
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: Inspect repository configuration and environment status, manage your own overrides and manage secret metadata. Secret values are never returned.
  name: Sinatra Repositories API
  slug: sinatra-dev-repositories-api
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: Connect and manage your own model subscriptions in a workspace.
  name: Sinatra Subscriptions API
  slug: sinatra-dev-subscriptions-api
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: Start, read and stop tasks.
  name: Sinatra Tasks API
  slug: sinatra-dev-tasks-api
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: Find and delegate Linear and GitHub issues.
  name: Sinatra Tickets API
  slug: sinatra-dev-tickets-api
- baseURL: https://api.sinatra.dev
  baseurl_source: declared
  description: Create a workspace, and read workspace integration, repository, plan and model settings.
  name: Sinatra Workspaces API
  slug: sinatra-dev-workspaces-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/sinatra-dev/agentic-access/sinatra-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sinatra-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sinatra-dev/rate-limits/sinatra-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sinatra-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sinatra-dev/plans/sinatra-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sinatra-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sinatra-dev/rules/sinatra-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/sinatra-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/sinatra-dev/json-ld/sinatra-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sinatra-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/sinatra-dev/vocabulary/sinatra-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sinatra-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sinatra-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sinatra-dev/data-model/sinatra-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sinatra-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/sinatra-dev/cli/sinatra-dev-cli.yml
  title: ''
  type: CLI
  url: cli/sinatra-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/sinatra-dev/changelog/sinatra-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sinatra-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/sinatra-dev/conventions/sinatra-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sinatra-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/sinatra-dev/conventions/sinatra-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sinatra-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sinatra-dev/scopes/sinatra-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sinatra-dev-scopes.yml
- group: operate
  href: https://artifacts.apis.io/sinatra-dev/lifecycle/sinatra-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sinatra-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sinatra-dev/lifecycle/sinatra-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sinatra-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sinatra-dev/errors/sinatra-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sinatra-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sinatra-dev/errors/sinatra-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sinatra-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sinatra-dev/conformance/sinatra-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sinatra-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/sinatra-dev/overlays/sinatra-dev-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sinatra-dev-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sinatra-dev/llms/sinatra-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sinatra-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/sinatra-dev/mcp/sinatra-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sinatra-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sinatra-dev/mcp/sinatra-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sinatra-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sinatra-dev/well-known/sinatra-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sinatra-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/sinatra-dev/hosts/sinatra-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sinatra-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/sinatra-dev/integrations/sinatra-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sinatra-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sinatra-dev/vendors/sinatra-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sinatra-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/sinatra-dev/packages/sinatra-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/sinatra-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/sinatra-dev/packages/sinatra-dev-packages.yml
  title: ''
  type: Packages
  url: packages/sinatra-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/sinatra-dev/authentication/sinatra-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sinatra-dev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.sinatra.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sinatra.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sinatra.dev/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sinatra.dev/docs/cli-and-api
- group: company
  title: ''
  type: Blog
  url: https://www.sinatra.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sinatra.dev/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sinatra.dev/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.sinatra.dev/support
- group: auth
  title: ''
  type: Security
  url: https://www.sinatra.dev/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sinatra.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sinatra.dev/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.sinatra.dev/signup
- group: start
  title: ''
  type: Login
  url: https://app.sinatra.dev/login
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.sinatra.dev/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sinatradev
- group: other
  title: ''
  type: X
  url: https://x.com/Sinatradev
- group: auth
  href: https://artifacts.apis.io/sinatra-dev/security/sinatra-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sinatra-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sinatra-dev/security/sinatra-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sinatra-dev-domain-security.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://sinatra.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.sinatra.dev/.well-known/agent-skills/index.json
created: '2026-11-25'
description: 'Sinatra (sinatra.dev) is an autonomous AI coding agent that runs in its own sandbox and turns Linear tickets, labeled GitHub issues, Slack mentions, Telegram messages and tasks started from its `sinatra` CLI, remote MCP server or HTTP task API into pull requests: it checks out the repository, writes the code, runs the tests and opens a PR, and can also review pull requests. Customers bring their own Claude, ChatGPT or Cursor subscription or model API key. Not related to the Ruby web framework of the same name.'
image: https://www.sinatra.dev/icon.png
json_schemas:
- name: Account
  property_count: 3
  slug: sinatra-dev-account
- name: RepoConfig
  property_count: 13
  slug: sinatra-dev-repo-config
- name: subscriptions_usage_200
  property_count: 0
  slug: sinatra-dev-subscriptions-usage-200
- name: Task
  property_count: 10
  slug: sinatra-dev-task
- name: WorkspaceOverview
  property_count: 14
  slug: sinatra-dev-workspace-overview
- name: WorkspacePlanStatus
  property_count: 0
  slug: sinatra-dev-workspace-plan-status
jsonld:
- class_count: 68
  name: Sinatra Dev Context
  property_count: 142
  slug: sinatra-dev-context
layout: provider
mcp_servers:
- description: Official remote MCP server from Sinatra (sinatra.dev) for starting and following coding-agent tasks and managing workspaces, repositories, models, connectors and billing. Tool names below are the prov
  name: Sinatra MCP Server
  slug: sinatra-mcp-server
modified: '2026-11-25'
name: Sinatra
nav: Providers
network: true
overview: 'Sinatra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Access API, Billing API, Connectors API, and 10 more. Tagged areas include Company, AI Coding Agents, Developer Tools, Pull Requests, and MCP.


  The Sinatra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sinatra''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 42 more developer resources.'
plans:
- name: Sinatra Plans Pricing
  plan_count: 5
  slug: sinatra-dev-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: Sinatra Rate Limits
  slug: sinatra-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Sinatra API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 6
  slug: sinatra-dev-rules
scopes:
- name: Sinatra Scopes
  scope_count: 2
  slug: sinatra-dev-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 68.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.38
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 78.3
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sinatra Authentication
  slug: sinatra-dev-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Sinatra Domain Security
  slug: sinatra-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sinatra Vulnerability Disclosure
  slug: sinatra-dev-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: sinatra-configure-models
  slug: sinatra-dev-configure-models
  url: https://artifacts.apis.io/sinatra-dev/skills/sinatra-dev-configure-models.md
- name: sinatra-delegate-issue
  slug: sinatra-dev-delegate-issue
  url: https://artifacts.apis.io/sinatra-dev/skills/sinatra-dev-delegate-issue.md
- name: sinatra-manage-workspace-access
  slug: sinatra-dev-manage-workspace-access
  url: https://artifacts.apis.io/sinatra-dev/skills/sinatra-dev-manage-workspace-access.md
- name: sinatra-run-coding-task
  slug: sinatra-dev-run-coding-task
  url: https://artifacts.apis.io/sinatra-dev/skills/sinatra-dev-run-coding-task.md
slug: sinatra-dev
tags:
- Company
- AI Coding Agents
- Developer Tools
- Pull Requests
- MCP
- Code Review
- Automation
- CLI
website: https://www.sinatra.dev/
---
