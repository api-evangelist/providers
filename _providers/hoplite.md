---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 72.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 5
  name: Hoplite Agentic Access
  operation_count: 120
  slug: hoplite-agentic-access
  summary_line: 120 operations · 58 acting · 5 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Stage, confirm, and download thread attachments.
  name: Hoplite Attachments API
  slug: hoplite-attachments-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Configure scheduled or webhook-triggered work and inspect executions.
  name: Hoplite Automations API
  slug: hoplite-automations-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Read plan limits, credit balances, and usage attribution.
  name: Hoplite Billing and usage API
  slug: hoplite-billing-and-usage-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Review code changes and restore saved workspace state.
  name: Hoplite Diffs and checkpoints API
  slug: hoplite-diffs-and-checkpoints-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Manage encrypted project environment variables.
  name: Hoplite Environment variables API
  slug: hoplite-environment-variables-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Replay durable events and stream live progress.
  name: Hoplite Events API
  slug: hoplite-events-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Read the Linear installation and route Linear issues into projects and repositories.
  name: Hoplite Linear API
  slug: hoplite-linear-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Manage external tool servers and their configuration.
  name: Hoplite MCP servers API
  slug: hoplite-mcp-servers-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Read, append, and export thread conversations.
  name: Hoplite Messages API
  slug: hoplite-messages-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Discover authorized models and execution capabilities.
  name: Hoplite Models API
  slug: hoplite-models-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Reconcile the outcome of idempotent API writes.
  name: Hoplite Operation receipts API
  slug: hoplite-operation-receipts-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Start managed previews for repository-backed threads and issue preview access.
  name: Hoplite Previews API
  slug: hoplite-previews-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Create and configure projects and their repository bindings.
  name: Hoplite Projects API
  slug: hoplite-projects-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Configure when the review loop fixes feedback and which reviewer apps it trusts.
  name: Hoplite Pull request review API
  slug: hoplite-pull-request-review-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Create, inspect, and merge PRs and configure their review loops.
  name: Hoplite Pull requests API
  slug: hoplite-pull-requests-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Discover connected repositories, branches, and repository configuration.
  name: Hoplite Repositories API
  slug: hoplite-repositories-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Inspect execution state, activity, and failures; stop or retry work.
  name: Hoplite Runs API
  slug: hoplite-runs-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Organization identities, permissions, and credential lifecycle.
  name: Hoplite Service accounts API
  slug: hoplite-service-accounts-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Manage organization skills available to every agent.
  name: Hoplite Skills API
  slug: hoplite-skills-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: 'Create and direct swarms: coordinators that plan work, run it across child threads, and report back.'
  name: Hoplite Swarms API
  slug: hoplite-swarms-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Check service health and discover the available API capabilities.
  name: Hoplite System API
  slug: hoplite-system-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Create and manage conversations and their execution configuration.
  name: Hoplite Threads API
  slug: hoplite-threads-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Manage event subscriptions, signing secrets, and deliveries.
  name: Hoplite Webhooks API
  slug: hoplite-webhooks-api
- baseURL: https://api.hoplite.sh
  baseurl_source: declared
  description: Inspect recovery options and recover a thread workspace.
  name: Hoplite Workspaces API
  slug: hoplite-workspaces-api
artifact_total: 53
asyncapis:
- description: ''
  name: Hoplite Webhooks
  slug: hoplite-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hoplite/capabilities/hoplite-capability-edges.yml
  title: Hoplite Business Capability Map
  type: CapabilityMap
  url: capabilities/hoplite-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hoplite/agentic-access/hoplite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hoplite-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hoplite/plans/hoplite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hoplite-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hoplite/rules/hoplite-rules.yml
  title: ''
  type: Spectral
  url: rules/hoplite-rules.yml
- group: design
  href: https://artifacts.apis.io/hoplite/json-ld/hoplite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hoplite-context.jsonld
- group: design
  href: https://artifacts.apis.io/hoplite/vocabulary/hoplite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hoplite-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hoplite/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/hoplite/changelog/hoplite-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hoplite-changelog.yml
- group: operate
  href: https://artifacts.apis.io/hoplite/lifecycle/hoplite-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hoplite-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hoplite/errors/hoplite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hoplite-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/hoplite/well-known/hoplite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hoplite-well-known.yml
- group: other
  href: https://artifacts.apis.io/hoplite/hosts/hoplite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hoplite-hosts.yml
- group: build
  href: https://artifacts.apis.io/hoplite/integrations/hoplite-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hoplite-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hoplite/vendors/hoplite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hoplite-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hoplite.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hoplite.sh/privacy
- group: other
  title: ''
  type: Leadership
  url: https://hoplite.sh/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://hoplite.sh/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://hoplite.sh/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://hoplite.sh/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://hoplite.sh/feed.xml
- group: auth
  href: https://artifacts.apis.io/hoplite/security/hoplite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoplite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hoplite.sh
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hoplite.sh/docs
- group: docs
  title: ''
  type: Documentation
  url: https://hoplite.sh/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://hoplite.sh/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://hoplite.sh/pricing
- group: start
  title: ''
  type: SignUp
  url: https://hoplite.sh/signup
- group: start
  title: ''
  type: Login
  url: https://hoplite.sh/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hoplite.sh
- group: agent
  href: https://artifacts.apis.io/hoplite/llms/hoplite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hoplite-llms.txt
- group: agent
  href: https://artifacts.apis.io/hoplite/mcp/hoplite-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hoplite-mcp.yml
- group: build
  href: https://artifacts.apis.io/hoplite/cli/hoplite-cli.yml
  title: ''
  type: CLI
  url: cli/hoplite-cli.yml
- group: auth
  href: https://artifacts.apis.io/hoplite/authentication/hoplite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hoplite-authentication.yml
- group: design
  href: https://artifacts.apis.io/hoplite/conventions/hoplite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hoplite-conventions.yml
- group: design
  href: https://artifacts.apis.io/hoplite/conventions/hoplite-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hoplite-conventions.yml
- group: design
  href: https://artifacts.apis.io/hoplite/lifecycle/hoplite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hoplite-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hoplite/asyncapi/hoplite-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hoplite-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hoplite/conformance/hoplite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hoplite-conformance.yml
- group: design
  href: https://artifacts.apis.io/hoplite/data-model/hoplite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hoplite-data-model.yml
created: '2026-07-17'
description: Hoplite is a cloud coding-agent platform (Y Combinator S26). You connect a GitHub repository, describe a task in a thread, and an autonomous agent does the work inside an isolated, cloned dev environment (a "sandbox") — reading and editing code, running your test suite, starting your dev server, verifying changes in a built-in browser, and opening a pull request when it's done. Runs stream live into the thread with inline approvals for sensitive actions, a diff view, and a PR rail that tracks checks, reviews, and unresolved comments. Hoplite runs a lineup of OpenAI (GPT-5.6 family, GPT-5.3 Codex) and Anthropic (Fable 5, Opus 4.8, Sonnet 4.6, Haiku 4.5) models, bills on prepaid credits via Stripe, and integrates with GitHub, Slack, Linear, and customer-hosted MCP servers. It also exposes its own hosted MCP server and a CLI so you can drive Hoplite from Claude Code, Cursor, or any MCP client. Founded 2026 in San Francisco by Ryan Morrissey and Bence Redmond.
image: https://hoplite.sh/favicon.svg
json_schemas:
- name: AppendThreadMessageRequest
  property_count: 5
  slug: hoplite-append-thread-message-request
- name: BranchesResponse
  property_count: 2
  slug: hoplite-branches-response
- name: createMcpServerRequestschema0
  property_count: 0
  slug: hoplite-create-mcp-server-requestschema0
- name: createMcpServerResponseschema0
  property_count: 0
  slug: hoplite-create-mcp-server-responseschema0
- name: CreateProjectRequest
  property_count: 17
  slug: hoplite-create-project-request
- name: CreateThreadRequest
  property_count: 18
  slug: hoplite-create-thread-request
- name: getApiOperationResponseschema0
  property_count: 0
  slug: hoplite-get-api-operation-responseschema0
- name: getThreadRunStateResponseschema0
  property_count: 0
  slug: hoplite-get-thread-run-state-responseschema0
- name: GitHubInstallationsResponse
  property_count: 2
  slug: hoplite-git-hub-installations-response
- name: GitHubRepositoriesResponse
  property_count: 2
  slug: hoplite-git-hub-repositories-response
- name: Health
  property_count: 3
  slug: hoplite-health
- name: listAutomationExecutionsResponseschema2
  property_count: 0
  slug: hoplite-list-automation-executions-responseschema2
- name: listMcpServersResponseschema0
  property_count: 0
  slug: hoplite-list-mcp-servers-responseschema0
- name: MessagesResponse
  property_count: 5
  slug: hoplite-messages-response
- name: RepositoryInspectionResponse
  property_count: 2
  slug: hoplite-repository-inspection-response
- name: runAutomationResponseschema2
  property_count: 0
  slug: hoplite-run-automation-responseschema2
- name: ThreadsResponse
  property_count: 6
  slug: hoplite-threads-response
- name: TranscriptExport
  property_count: 6
  slug: hoplite-transcript-export
- name: updateMcpServerRequestschema0
  property_count: 0
  slug: hoplite-update-mcp-server-requestschema0
- name: updateMcpServerResponseschema0
  property_count: 0
  slug: hoplite-update-mcp-server-responseschema0
jsonld:
- class_count: 46
  name: Hoplite Context
  property_count: 201
  slug: hoplite-context
layout: provider
mcp_servers:
- description: Hoplite operates its own official hosted Model Context Protocol server so an MCP client (Claude Code, Cursor, or any MCP client) can list projects, start Hoplite agent threads, and call reviewed Hopli
  name: Hoplite MCP Server
  slug: hoplite
modified: '2026-10-06'
name: Hoplite
nav: Providers
network: true
overview: 'Hoplite publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Attachments API, Automations API, Billing and usage API, and 21 more. Tagged areas include Company, Coding Agents, Developer Tools, AI Agents, and Cloud Development Environments.


  The Hoplite catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hoplite''s developer surface includes changelog, API reference, engineering blog, documentation, getting-started guide, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Hoplite Plans Pricing
  plan_count: 3
  slug: hoplite-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Hoplite API Rules
  rule_count: 70
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 13
  slug: hoplite-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.16
  coverage:
    artifact_dirs: 33
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 77.7
    developer_ergonomics: 62.2
    discoverability: 81.7
    operational_transparency: 47.6
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hoplite/hoplite-2026-07-25T221418.png
security:
- kind: authentication
  name: Hoplite Authentication
  slug: hoplite-authentication
  summary_line: apiKey/oauth2/http-bearer · 3 schemes
- kind: domain-security
  name: Hoplite Domain Security
  slug: hoplite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: hoplite-create-and-run-automation
  slug: hoplite-create-and-run-automation
  url: https://artifacts.apis.io/hoplite/skills/hoplite-create-and-run-automation.md
slug: hoplite
tags:
- Company
- Coding Agents
- Developer Tools
- AI Agents
- Cloud Development Environments
- DevOps
- MCP
- Pull Requests
- Software Automation
- GitHub
website: https://hoplite.sh
---
