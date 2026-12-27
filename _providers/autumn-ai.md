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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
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
    event_surface_described: false
    idempotency: false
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
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 2
  name: Autumn AI Agentic Access
  operation_count: 25
  slug: autumn-ai-agentic-access
  summary_line: 25 operations · 15 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: A stateless Streamable HTTP MCP server that exposes Autumn research tasks, task rows, credits and team management as tools to ChatGPT, Claude, Cursor, Codex and other MCP clients, authenticated with O
  name: Autumn Hosted MCP
  slug: autumn-hosted-mcp
- baseURL: https://api.autumn.ai
  baseurl_source: declared
  description: Account balance.
  name: Autumn AI Credits API
  slug: autumn-ai-credits-api
- baseURL: https://api.autumn.ai
  baseurl_source: declared
  description: Rows a task produced.
  name: Autumn AI Outputs API
  slug: autumn-ai-outputs-api
- baseURL: https://api.autumn.ai
  baseurl_source: declared
  description: Start, continue, execute, stop and read tasks.
  name: Autumn AI Tasks API
  slug: autumn-ai-tasks-api
- baseURL: https://api.autumn.ai
  baseurl_source: declared
  description: Read team usage and manage team membership.
  name: Autumn AI Team API
  slug: autumn-ai-team-api
- baseURL: https://api.autumn.ai
  baseurl_source: declared
  description: Attach a CSV or text file to a task.
  name: Autumn AI Uploads API
  slug: autumn-ai-uploads-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/autumn-ai/agentic-access/autumn-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autumn-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/autumn-ai/rate-limits/autumn-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autumn-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autumn-ai/plans/autumn-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autumn-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autumn-ai/rules/autumn-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/autumn-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/autumn-ai/json-ld/autumn-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autumn-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/autumn-ai/vocabulary/autumn-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autumn-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autumn-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autumn-ai/data-model/autumn-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autumn-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/autumn-ai/cli/autumn-ai-cli.yml
  title: ''
  type: CLI
  url: cli/autumn-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/autumn-ai/conventions/autumn-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autumn-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/autumn-ai/security/autumn-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autumn-ai-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/autumn-ai/lifecycle/autumn-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/autumn-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autumn-ai/lifecycle/autumn-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autumn-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autumn-ai/errors/autumn-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/autumn-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/autumn-ai/errors/autumn-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autumn-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autumn-ai/conformance/autumn-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autumn-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autumn-ai/llms/autumn-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autumn-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/autumn-ai/a2a/autumn-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/autumn-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/autumn-ai/mcp/autumn-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/autumn-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autumn-ai/mcp/autumn-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autumn-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/autumn-ai/well-known/autumn-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autumn-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/autumn-ai/hosts/autumn-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autumn-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/autumn-ai/integrations/autumn-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/autumn-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autumn-ai/vendors/autumn-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autumn-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/autumn-ai/packages/autumn-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/autumn-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/autumn-ai/packages/autumn-ai-packages.yml
  title: ''
  type: Packages
  url: packages/autumn-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.autumn.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.autumn.ai
- group: auth
  href: https://artifacts.apis.io/autumn-ai/authentication/autumn-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autumn-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.autumn.ai/
- group: auth
  href: https://artifacts.apis.io/autumn-ai/security/autumn-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autumn-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.autumn.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.autumn.ai/docs/api-routes
- group: start
  title: ''
  type: GettingStarted
  url: https://www.autumn.ai/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AutumnHQ
- group: start
  title: ''
  type: Login
  url: https://platform.autumn.ai
- group: start
  title: ''
  type: SignUp
  url: https://platform.autumn.ai/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://www.autumn.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autumn.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autumn.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.autumn.ai/resources
- group: operate
  title: ''
  type: FAQ
  url: https://www.autumn.ai/docs/faq
created: '2026-12-09'
description: 'Autumn AI (Autumn AI, Inc., autumn.ai) is a people and company intelligence platform that runs research agents over the open web: given a goal it plans, searches, scrapes incorporation filings, news, code, job posts and social profiles, cross-checks facts and returns structured output rows with a source behind every value. Developers reach it through the Task API at api.autumn.ai, a hosted Streamable HTTP MCP server, the @autumnai/cli npm CLI and a published agent skill. It is a separate company from useautumn.com, the billing software.'
image: https://www.autumn.ai/opengraph-image?0d447056d343d4f6
json_schemas:
- name: CreditsResponse
  property_count: 10
  slug: autumn-ai-credits-response
- name: DirectTaskRequest
  property_count: 16
  slug: autumn-ai-direct-task-request
- name: PromptRequest
  property_count: 15
  slug: autumn-ai-prompt-request
- name: TaskListItem
  property_count: 16
  slug: autumn-ai-task-list-item
- name: Task
  property_count: 30
  slug: autumn-ai-task
- name: TaskState
  property_count: 27
  slug: autumn-ai-task-state
jsonld:
- class_count: 21
  name: Autumn Ai Context
  property_count: 92
  slug: autumn-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.autumn.ai over streamable HTTP requiring OAuth; 15 tools listed.
  name: Autumn Hosted MCP
  slug: autumn-hosted-mcp
modified: '2026-12-09'
name: Autumn AI
nav: Providers
network: true
overview: 'Autumn AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Credits API, Outputs API, Tasks API, and 3 more. Tagged areas include Company, People Search, Company Data, Data Enrichment, and Research Agents.


  The Autumn AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Autumn AI''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, signup flow, pricing, and 35 more developer resources.'
plans:
- name: Autumn AI Plans Pricing
  plan_count: 6
  slug: autumn-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 6
  name: Autumn AI Rate Limits
  slug: autumn-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Autumn AI API Rules
  rule_count: 72
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 11
  slug: autumn-ai-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.03
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 82.7
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 65.0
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
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Autumn AI Authentication
  slug: autumn-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Autumn AI Domain Security
  slug: autumn-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Autumn AI Trust Center
  slug: autumn-ai-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: autumnai
  slug: autumn-ai-autumnai-provider-skill
  url: https://artifacts.apis.io/autumn-ai/skills/autumn-ai-autumnai-provider-skill.md
- name: autumn-ai-enrich-uploaded-csv
  slug: autumn-ai-enrich-uploaded-csv
  url: https://artifacts.apis.io/autumn-ai/skills/autumn-ai-enrich-uploaded-csv.md
- name: autumn-ai-run-research-task
  slug: autumn-ai-run-research-task
  url: https://artifacts.apis.io/autumn-ai/skills/autumn-ai-run-research-task.md
slug: autumn-ai
tags:
- Company
- People Search
- Company Data
- Data Enrichment
- Research Agents
- Sales Prospecting
- Artificial Intelligence
- MCP
website: https://www.autumn.ai/
---
