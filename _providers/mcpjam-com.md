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
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 123
  human_in_the_loop: 6
  name: MCPJam Agentic Access
  operation_count: 214
  slug: mcpjam-com-agentic-access
  summary_line: 214 operations · 123 acting · 6 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server over Streamable HTTP with OAuth sign-in that gives agents access to MCPJam projects, saved servers and evals; also runnable locally over stdio via the CLI.
  name: MCPJam MCP Server
  slug: mcpjam-mcp-server
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: 'Headless agent turns over the public API: send a message history, the server runs one assistant turn with project-scoped workspace tools (eval reads + suite creation) on a pinned hosted model, and ret'
  name: MCPJam Agent API
  slug: mcpjam-com-agent-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: 'Discover the resources the other routes operate on: your account, projects, servers, eval suites, and chat sessions.'
  name: MCPJam Catalog API
  slug: mcpjam-com-catalog-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: The Chat sessions API from MCPJam, for chat sessions.
  name: MCPJam Chat sessions API
  slug: mcpjam-com-chat-sessions-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: 'Clients: the named, reusable configurations that define how MCPJam connects to and talks to your MCP servers. The original `/hosts` paths remain as deprecated, ID-only compatibility aliases with their'
  name: MCPJam Clients API
  slug: mcpjam-com-clients-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: Ingest MCP spec-conformance results from the SDK/CLI into project-owned history. Distinct from Eval runs (authored LLM cases) and from directory readiness.
  name: MCPJam Conformance runs API
  slug: mcpjam-com-conformance-runs-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: 'Grade a saved server against a publisher''s listing requirements: Anthropic''s connector directory or OpenAI''s plugin directory. Reported as lane status and coverage, never as a numeric score, and exclu'
  name: MCPJam Directory readiness API
  slug: mcpjam-com-directory-readiness-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: 'Project environments: named, live-editable execution bundles (one host and an optional standalone server group) that eval suites and goals run against. Reads require project membership; archiving requ'
  name: MCPJam Environments API
  slug: mcpjam-com-environments-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: 'Asynchronous eval suite runs: create with 202, poll status, iterations, and traces.'
  name: MCPJam Eval runs API
  slug: mcpjam-com-eval-runs-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: The Eval suites API from MCPJam, for eval suites.
  name: MCPJam Eval suites API
  slug: mcpjam-com-eval-suites-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: The Evals API from MCPJam, for evals.
  name: MCPJam Evals API
  slug: mcpjam-com-evals-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: 'Run the server''s primitives: call tools, render prompts.'
  name: MCPJam Execution API
  slug: mcpjam-com-execution-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: Full-server snapshots for diffing and CI.
  name: MCPJam Export API
  slug: mcpjam-com-export-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: Feedback about MCPJam itself (bugs, missing capabilities, confusing behavior), sent to the MCPJam team and kept for 180 days. The `send_feedback` MCP tool calls the same endpoint.
  name: MCPJam Feedback API
  slug: mcpjam-com-feedback-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: 'Bring-your-own OAuth: import externally obtained tokens for a server.'
  name: MCPJam OAuth API
  slug: mcpjam-com-oauth-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: 'The server''s MCP primitives: tools, prompts, and resources.'
  name: MCPJam Primitives API
  slug: mcpjam-com-primitives-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: The Projects API from MCPJam, for projects.
  name: MCPJam Projects API
  slug: mcpjam-com-projects-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: The Secrets API from MCPJam, for secrets.
  name: MCPJam Secrets API
  slug: mcpjam-com-secrets-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: 'The accounts a saved server signs in with, addressed by id or by name. Tokens are write-only: an upload takes them and no route returns one.'
  name: MCPJam Server accounts API
  slug: mcpjam-com-server-accounts-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: Connect an MCP server URL to a project, authorizing in a browser when the server requires it.
  name: MCPJam Server connections API
  slug: mcpjam-com-server-connections-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: Connect-level health checks against a saved MCP server.
  name: MCPJam Server diagnostics API
  slug: mcpjam-com-server-diagnostics-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: The Servers API from MCPJam, for servers.
  name: MCPJam Servers API
  slug: mcpjam-com-servers-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: Publish a project environment as a **study** for people outside the project to talk to, read what they did, and control who can reach it. Several of these NARROW access and take effect immediately. Th
  name: MCPJam Studies API
  slug: mcpjam-com-studies-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: What a swarm run revealed. The scorecard and findings are deterministic and free; requesting wave insights runs models and draws on your shared daily ledger.
  name: MCPJam Swarm insights API
  slug: mcpjam-com-swarm-insights-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: Launching journeys and reading what they produced. Launching SPENDS. See the per-operation notes.
  name: MCPJam Swarm runs API
  slug: mcpjam-com-swarm-runs-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: Personas, journeys and swarm containers (the authoring half of Swarms) plus the model-backed generation that drafts them.
  name: MCPJam Swarms API
  slug: mcpjam-com-swarms-api
- baseURL: https://app.mcpjam.com/api/v1
  baseurl_source: declared
  description: Relay tunnels that expose local MCP servers through a public URL, registered as first-class project servers (the `mcpjam cloud tunnel` CLI flow).
  name: MCPJam Tunnels API
  slug: mcpjam-com-tunnels-api
artifact_total: 44
common:
- group: build
  href: https://artifacts.apis.io/mcpjam-com/integrations/mcpjam-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mcpjam-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/mcpjam-com/agentic-access/mcpjam-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mcpjam-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mcpjam-com/rate-limits/mcpjam-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mcpjam-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mcpjam-com/plans/mcpjam-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcpjam-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcpjam-com/rules/mcpjam-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpjam-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mcpjam-com/json-ld/mcpjam-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcpjam-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcpjam-com/vocabulary/mcpjam-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcpjam-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mcpjam-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mcpjam-com/data-model/mcpjam-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcpjam-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/mcpjam-com/cli/mcpjam-com-cli.yml
  title: ''
  type: CLI
  url: cli/mcpjam-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/mcpjam-com/changelog/mcpjam-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mcpjam-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/mcpjam-com/conventions/mcpjam-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mcpjam-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mcpjam-com/conventions/mcpjam-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mcpjam-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mcpjam.com
- group: auth
  href: https://artifacts.apis.io/mcpjam-com/security/mcpjam-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mcpjam-com-trust-center.yml
- group: design
  href: https://artifacts.apis.io/mcpjam-com/lifecycle/mcpjam-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mcpjam-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mcpjam-com/errors/mcpjam-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mcpjam-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mcpjam-com/errors/mcpjam-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mcpjam-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mcpjam-com/conformance/mcpjam-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpjam-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpjam-com/llms/mcpjam-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpjam-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mcpjam-com/a2a/mcpjam-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mcpjam-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/mcpjam-com/mcp/mcpjam-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mcpjam-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mcpjam-com/mcp/mcpjam-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mcpjam-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mcpjam-com/well-known/mcpjam-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpjam-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpjam-com/hosts/mcpjam-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpjam-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpjam-com/vendors/mcpjam-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpjam-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/mcpjam-com/packages/mcpjam-com-packages.yml
  title: ''
  type: Packages
  url: packages/mcpjam-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.mcpjam.com/features/sdk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mcpjam.com/for/developers
- group: auth
  href: https://artifacts.apis.io/mcpjam-com/authentication/mcpjam-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcpjam-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.mcpjam.com
- group: auth
  href: https://artifacts.apis.io/mcpjam-com/security/mcpjam-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpjam-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mcpjam.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mcpjam.com/reference/public-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mcpjam.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.mcpjam.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MCPJam
- group: operate
  title: ''
  type: Support
  url: https://www.mcpjam.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mcpjam.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mcpjam.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.mcpjam.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mcpjam.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mcpjam.com/changelog/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mcpjam.com/sdk/quickstart
created: '2026-12-09'
description: 'MCPJam builds testing, debugging and evaluation tooling for Model Context Protocol (MCP) servers, MCP apps and ChatGPT apps: an open-source Inspector, a CLI and SDK, a hosted app with evals, swarms and user testing, a public REST API (preview) for saved MCP servers and eval runs, and a hosted OAuth-protected MCP server that lets agents drive MCPJam itself.'
image: https://www.mcpjam.com/mcpjam-home-og-1200x630.png
json_schemas:
- name: EvalCaseCreateRequest
  property_count: 22
  slug: mcpjam-com-eval-case-create-request
- name: EvalRunCreateRequest
  property_count: 24
  slug: mcpjam-com-eval-run-create-request
- name: EvalRun
  property_count: 34
  slug: mcpjam-com-eval-run
- name: EvalSuiteCreateRequest
  property_count: 10
  slug: mcpjam-com-eval-suite-create-request
- name: EvalSuiteUpdateRequest
  property_count: 10
  slug: mcpjam-com-eval-suite-update-request
- name: ProjectCapabilities
  property_count: 10
  slug: mcpjam-com-project-capabilities
jsonld:
- class_count: 120
  name: Mcpjam Com Context
  property_count: 431
  slug: mcpjam-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mcpjam.com requiring OAuth.
  name: MCPJam MCP server
  slug: mcpjam-mcp-server
modified: '2026-12-09'
name: MCPJam
nav: Providers
network: true
overview: 'MCPJam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Agent API, Catalog API, Chat sessions API, and 24 more. Tagged areas include Company, MCP, Testing, Evaluation, and Developer Tools.


  The MCPJam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MCPJam''s developer surface includes CLI, changelog, authentication, documentation, API reference, pricing, engineering blog, and 37 more developer resources.'
plans:
- name: MCPJam Plans Pricing
  plan_count: 4
  slug: mcpjam-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: MCPJam Rate Limits
  slug: mcpjam-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: MCPJam API Rules
  rule_count: 67
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 17
  slug: mcpjam-com-rules
score:
  band: exemplar
  composite: 74.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 68.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.25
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
    contract_quality: 86.6
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: MCPJam Authentication
  slug: mcpjam-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MCPJam Domain Security
  slug: mcpjam-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: MCPJam Trust Center
  slug: mcpjam-com-trust-center
  summary_line: SOC 2 (in progress)
skill_count: 2
skills:
- name: mcpjam-com-inspect-server
  slug: mcpjam-com-inspect-server
  url: https://artifacts.apis.io/mcpjam-com/skills/mcpjam-com-inspect-server.md
- name: mcpjam-com-run-eval-suite
  slug: mcpjam-com-run-eval-suite
  url: https://artifacts.apis.io/mcpjam-com/skills/mcpjam-com-run-eval-suite.md
slug: mcpjam-com
tags:
- Company
- MCP
- Testing
- Evaluation
- Developer Tools
- AI Agents
website: https://www.mcpjam.com
---
