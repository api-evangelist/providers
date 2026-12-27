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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 222
  human_in_the_loop: 16
  name: Volcano Agentic Access
  operation_count: 403
  slug: volcano-dev-agentic-access
  summary_line: 403 operations · 222 acting · 16 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.volcano.dev
  baseurl_source: declared
  description: REST control-plane and runtime API for Volcano projects, covering projects, functions and durable functions, frontends, databases, branches and migrations, authentication and auth admin, storage bucke
  name: Volcano API
  slug: volcano-api
- description: Hosted Model Context Protocol server that lets an AI agent read and operate one Volcano project, authenticated with the same project access token as the REST API; tool input schemas are generated from
  name: Volcano MCP Server
  slug: mcp
artifact_total: 16
common:
- group: commercial
  href: https://artifacts.apis.io/volcano-dev/plans/volcano-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/volcano-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/volcano-dev/agentic-access/volcano-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/volcano-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/volcano-dev/rate-limits/volcano-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/volcano-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/volcano-dev/rules/volcano-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/volcano-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/volcano-dev/json-ld/volcano-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/volcano-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/volcano-dev/vocabulary/volcano-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/volcano-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/volcano-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/volcano-dev/data-model/volcano-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/volcano-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/volcano-dev/cli/volcano-dev-cli.yml
  title: ''
  type: CLI
  url: cli/volcano-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/volcano-dev/changelog/volcano-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/volcano-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/volcano-dev/conventions/volcano-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/volcano-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/volcano-dev/conventions/volcano-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/volcano-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/volcano-dev/authentication/volcano-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/volcano-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/volcano-dev/errors/volcano-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/volcano-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/volcano-dev/conformance/volcano-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/volcano-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/volcano-dev/llms/volcano-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volcano-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/volcano-dev/mcp/volcano-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/volcano-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/volcano-dev/mcp/volcano-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/volcano-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/volcano-dev/hosts/volcano-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/volcano-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/volcano-dev/packages/volcano-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/volcano-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/volcano-dev/packages/volcano-dev-packages.yml
  title: ''
  type: Packages
  url: packages/volcano-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/volcano-dev/security/volcano-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volcano-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://volcano.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.volcano.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.volcano.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.volcano.dev/platform/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.volcano.dev/get-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://volcano.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://volcano.dev/signup
- group: start
  title: ''
  type: Login
  url: https://volcano.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://volcano.dev/legal/customer-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://volcano.dev/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://docs.volcano.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kong
- group: design
  title: ''
  type: Webhooks
  url: https://docs.volcano.dev/docs/platform/projects/notifications
- group: build
  title: Cookbooks
  type: Examples
  url: https://docs.volcano.dev/cookbooks
created: '2026-12-05'
description: Volcano is Kong's hosted cloud for agents and applications. It runs serverless functions in Node.js, Python and Ruby, durable functions that checkpoint and resume, managed PostgreSQL with row-level security and branching, user authentication, realtime, object storage, sandboxes, distributed locks and Next.js or static frontend hosting, all managed from the volcano CLI, JavaScript, Python and Ruby SDKs, a REST control-plane API described by a public OpenAPI document, and a hosted MCP server scoped to a single project. Not to be confused with the CNCF Volcano batch scheduler.
image: https://volcano.dev/opengraph-image?7371bd08ac693fd5
json_schemas:
- name: AuthConfig
  property_count: 52
  slug: volcano-dev-auth-config
- name: Frontend
  property_count: 22
  slug: volcano-dev-frontend
- name: Issue
  property_count: 23
  slug: volcano-dev-issue
- name: LavaflowRun
  property_count: 36
  slug: volcano-dev-lavaflow-run
- name: LavaflowSettings
  property_count: 11
  slug: volcano-dev-lavaflow-settings
- name: UpdateAuthConfigRequest
  property_count: 47
  slug: volcano-dev-update-auth-config-request
jsonld:
- class_count: 120
  name: Volcano Dev Context
  property_count: 275
  slug: volcano-dev-context
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol server that lets an AI agent operate one Volcano project, authenticated with the same project access token (pt-) as the REST API. Tool input schemas are generated from th
  name: Volcano MCP server
  slug: volcano-mcp-server
modified: '2026-12-05'
name: Volcano
nav: Providers
network: true
overview: 'Volcano publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Hosting, Serverless, Functions, and Database.


  The Volcano catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Volcano''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 29 more developer resources.'
plans:
- name: Volcano Plans Pricing
  plan_count: 3
  slug: volcano-dev-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 7
  name: Volcano Rate Limits
  slug: volcano-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Volcano API Rules
  rule_count: 62
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 14
  slug: volcano-dev-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.7
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.2
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Volcano Authentication
  slug: volcano-dev-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Volcano Domain Security
  slug: volcano-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: volcano-dev
tags:
- Company
- Hosting
- Serverless
- Functions
- Database
- PostgreSQL
- Authentication
- Real-Time
- Storage
- Sandbox
- AI Agents
- Developer Tools
website: https://volcano.dev
---
