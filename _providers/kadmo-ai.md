---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: Kadmo Agentic Access
  operation_count: 13
  slug: kadmo-ai-agentic-access
  summary_line: 13 operations · 5 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'Hosted remote MCP server that lets Claude, Cursor, VS Code, Codex or a script drive a Kadmo account: dispatch work to agents, read tasks and runs, manage goals, and edit the skill pack, playbooks, rol'
  name: Kadmo MCP Server
  slug: kadmo-mcp-server
- description: 'The local Kadmo runtime installed from npm as @kadmo/cli: the kadmo command, a local MCP server registered over stdio, a dashboard on localhost, workflow runs, skill packs and Chrome browser automatio'
  name: Kadmo Runtime
  slug: kadmo-runtime
- baseURL: https://app.kadmo.ai/api/v1
  baseurl_source: declared
  description: The Account API from Kadmo, for account.
  name: Kadmo Account API
  slug: kadmo-ai-account-api
- baseURL: https://app.kadmo.ai/api/v1
  baseurl_source: declared
  description: The Catalog API from Kadmo, for catalog.
  name: Kadmo Catalog API
  slug: kadmo-ai-catalog-api
- baseURL: https://app.kadmo.ai/api/v1
  baseurl_source: declared
  description: The Jobs API from Kadmo, for jobs.
  name: Kadmo Jobs API
  slug: kadmo-ai-jobs-api
- baseURL: https://app.kadmo.ai/api/v1
  baseurl_source: declared
  description: The Tasks API from Kadmo, for tasks.
  name: Kadmo Tasks API
  slug: kadmo-ai-tasks-api
- baseURL: https://app.kadmo.ai/api/v1
  baseurl_source: declared
  description: The Webhooks API from Kadmo, for webhooks.
  name: Kadmo Webhooks API
  slug: kadmo-ai-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Kadmo Ai Webhooks
  slug: kadmo-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/kadmo-ai/agentic-access/kadmo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kadmo-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kadmo-ai/rate-limits/kadmo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kadmo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kadmo-ai/plans/kadmo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kadmo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kadmo-ai/rules/kadmo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/kadmo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/kadmo-ai/json-ld/kadmo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kadmo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/kadmo-ai/vocabulary/kadmo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kadmo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kadmo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kadmo-ai/asyncapi/kadmo-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kadmo-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kadmo-ai/data-model/kadmo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kadmo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/kadmo-ai/components/kadmo-ai-components.yml
  title: ''
  type: Components
  url: components/kadmo-ai-components.yml
- group: build
  href: https://artifacts.apis.io/kadmo-ai/cli/kadmo-ai-cli.yml
  title: ''
  type: CLI
  url: cli/kadmo-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/kadmo-ai/changelog/kadmo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kadmo-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/kadmo-ai/conventions/kadmo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kadmo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/kadmo-ai/conventions/kadmo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kadmo-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kadmo-ai/scopes/kadmo-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kadmo-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.kadmo.ai/api/overview#versions
- group: design
  href: https://artifacts.apis.io/kadmo-ai/lifecycle/kadmo-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kadmo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kadmo-ai/errors/kadmo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kadmo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kadmo-ai/conformance/kadmo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kadmo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kadmo-ai/llms/kadmo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kadmo-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/kadmo-ai/mcp/kadmo-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/kadmo-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kadmo-ai/mcp/kadmo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kadmo-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kadmo-ai/well-known/kadmo-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kadmo-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/kadmo-ai/well-known/kadmo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kadmo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kadmo-ai/hosts/kadmo-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kadmo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/kadmo-ai/integrations/kadmo-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kadmo-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kadmo-ai/vendors/kadmo-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kadmo-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/kadmo-ai/packages/kadmo-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/kadmo-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/kadmo-ai/packages/kadmo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/kadmo-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://kadmo.ai/security
- group: auth
  href: https://artifacts.apis.io/kadmo-ai/authentication/kadmo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kadmo-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kadmo-ai/security/kadmo-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kadmo-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kadmo-ai/security/kadmo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kadmo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kadmo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kadmo.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kadmo.ai/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kadmo.ai/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.kadmo.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://kadmo.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kadmo-GmbH
- group: start
  title: ''
  type: Login
  url: https://app.kadmo.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.kadmo.ai/trial
- group: commercial
  title: ''
  type: Pricing
  url: https://kadmo.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kadmo.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kadmo.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://kadmo.ai/support
- group: other
  title: ''
  type: Subprocessors
  url: https://kadmo.ai/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://kadmo.ai/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://kadmo.ai/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://kadmo.ai/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://kadmo.ai/dpa
created: '2026-12-24'
description: 'Kadmo (Kadmo GmbH, Berlin) runs AI coding agents and people as one team: tickets from Jira, Linear, Notion, Asana or GitHub go to agents that work them through playbooks with review gates and return pull requests. Developers reach it through an HTTP API at app.kadmo.ai/api/v1 for starting and following jobs, tasks and webhooks, a hosted remote MCP server at app.kadmo.ai/mcp with OAuth, and the Kadmo runtime (@kadmo/cli) that serves a local stdio MCP server, skill packs and browser automation.'
image: https://kadmo.ai/og-home-2026-09-18.png
json_schemas:
- name: Job
  property_count: 18
  slug: kadmo-ai-job
- name: Me
  property_count: 4
  slug: kadmo-ai-me
- name: RunTaskRequest
  property_count: 7
  slug: kadmo-ai-run-task-request
- name: TaskRunResult
  property_count: 3
  slug: kadmo-ai-task-run-result
- name: Task
  property_count: 15
  slug: kadmo-ai-task
- name: WebhookCreated
  property_count: 10
  slug: kadmo-ai-webhook-created
jsonld:
- class_count: 22
  name: Kadmo Ai Context
  property_count: 59
  slug: kadmo-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.kadmo.ai over streamable HTTP requiring OAuth; 53 tools listed.
  name: Kadmo MCP server
  slug: kadmo-mcp-server
modified: '2026-12-24'
name: Kadmo
nav: Providers
network: true
overview: 'Kadmo publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Catalog API, Jobs API, and 4 more. Tagged areas include Company, AI Agents, AI Coding Agents, Developer Tools, and MCP.


  The Kadmo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Kadmo''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 44 more developer resources.'
plans:
- name: Kadmo Plans Pricing
  plan_count: 3
  slug: kadmo-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 7
  name: Kadmo Rate Limits
  slug: kadmo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Kadmo API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: kadmo-ai-rules
scopes:
- name: Kadmo Scopes
  scope_count: 2
  slug: kadmo-ai-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 71.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.54
      facet: regulatory
      mean: 15.1
      score: 58.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.5
  coverage:
    artifact_dirs: 30
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.1
    developer_ergonomics: 69.8
    discoverability: 76.7
    operational_transparency: 71.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Kadmo Authentication
  slug: kadmo-ai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Kadmo Domain Security
  slug: kadmo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kadmo Vulnerability Disclosure
  slug: kadmo-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: dispatch-and-follow-a-job
  slug: kadmo-ai-dispatch-and-follow-a-job
  url: https://artifacts.apis.io/kadmo-ai/skills/kadmo-ai-dispatch-and-follow-a-job.md
- name: file-and-run-a-task
  slug: kadmo-ai-file-and-run-a-task
  url: https://artifacts.apis.io/kadmo-ai/skills/kadmo-ai-file-and-run-a-task.md
- name: subscribe-to-job-events
  slug: kadmo-ai-subscribe-to-job-events
  url: https://artifacts.apis.io/kadmo-ai/skills/kadmo-ai-subscribe-to-job-events.md
slug: kadmo-ai
tags:
- Company
- AI Agents
- AI Coding Agents
- Developer Tools
- MCP
- Automation
- Workflows
- Webhook
website: https://kadmo.ai/
---
