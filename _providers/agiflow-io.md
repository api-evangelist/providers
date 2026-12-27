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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server that gives an authorized AI assistant scoped tools for Agiflow projects, work units, tasks and comments, artifacts, vault entries, members and workflow locks, plus prompt skil
  name: Agiflow MCP Server
  slug: agiflow-mcp
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/agiflow-io/integrations/agiflow-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agiflow-io-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/agiflow-io/plans/agiflow-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agiflow-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/agiflow-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/agiflow-io/cli/agiflow-io-cli.yml
  title: ''
  type: CLI
  url: cli/agiflow-io-cli.yml
- group: design
  href: https://artifacts.apis.io/agiflow-io/conventions/agiflow-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agiflow-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agiflow-io/authentication/agiflow-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agiflow-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agiflow-io/scopes/agiflow-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agiflow-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/agiflow-io/lifecycle/agiflow-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agiflow-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agiflow-io/errors/agiflow-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agiflow-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agiflow-io/conformance/agiflow-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agiflow-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agiflow-io/llms/agiflow-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agiflow-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/agiflow-io/mcp/agiflow-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agiflow-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agiflow-io/well-known/agiflow-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agiflow-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agiflow-io/hosts/agiflow-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agiflow-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/agiflow-io/vendors/agiflow-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agiflow-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/agiflow-io/packages/agiflow-io-packages.yml
  title: ''
  type: SDKs
  url: packages/agiflow-io-packages.yml
- group: build
  href: https://artifacts.apis.io/agiflow-io/packages/agiflow-io-packages.yml
  title: ''
  type: Packages
  url: packages/agiflow-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://agiflow.io/
- group: docs
  title: ''
  type: Documentation
  url: https://agiflow.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://agiflow.io/docs/features/ai-skills
- group: start
  title: ''
  type: GettingStarted
  url: https://agiflow.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://agiflow.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgiFlow
- group: commercial
  title: ''
  type: Pricing
  url: https://agiflow.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://agiflow.io/auth
- group: start
  title: ''
  type: Login
  url: https://agiflow.io/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agiflow.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agiflow.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://agiflow.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agiflow.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/agiflow-io/security/agiflow-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agiflow-io-domain-security.yml
created: '2026-12-24'
description: 'Agiflow (Agiflow IO) is a commercial AI project board: people and the external AI assistants they already use -- ChatGPT, Claude, Cursor, Codex, Claude Code -- share tasks, work units, comments, artifacts, encrypted vault entries and workflow locks on one board. It exposes the board to assistants through a hosted, OAuth-protected remote MCP server at agiflow.io/api/v1/mcp with organization, project, work-unit and task scoped endpoints, a first-party agiflow-cli, and open-source developer MCP servers (one-mcp, scaffold-mcp, architect-mcp). Not to be confused with Akiflow.'
image: https://agiflow.io/bk-assets/b3f4a251f1aa1f0f9fa223b533a8884bc645f6f477103db1123ea083234ce7e8.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at agiflow.io over streamable HTTP requiring OAuth; 50 tools listed.
  name: Agiflow MCP server
  slug: agiflow-mcp-server
modified: '2026-12-24'
name: Agiflow
nav: Providers
network: true
overview: 'Agiflow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management, MCP, AI Agents, and Task Management.


  Agiflow''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: Agiflow Plans Pricing
  plan_count: 2
  slug: agiflow-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Agiflow Rate Limits
  slug: agiflow-io-rate-limits
scopes:
- name: Agiflow Scopes
  scope_count: 9
  slug: agiflow-io-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    base: 34.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.4
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Agiflow Authentication
  slug: agiflow-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Agiflow Domain Security
  slug: agiflow-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 10
skills:
- name: backlog-grooming
  slug: agiflow-io-backlog-grooming
  url: https://artifacts.apis.io/agiflow-io/skills/agiflow-io-backlog-grooming.md
- name: daily-standup
  slug: agiflow-io-daily-standup
  url: https://artifacts.apis.io/agiflow-io/skills/agiflow-io-daily-standup.md
- name: getting-started
  slug: agiflow-io-getting-started
  url: https://artifacts.apis.io/agiflow-io/skills/agiflow-io-getting-started.md
- name: orchestrate
  slug: agiflow-io-orchestrate
  url: https://artifacts.apis.io/agiflow-io/skills/agiflow-io-orchestrate.md
- name: project-plan
  slug: agiflow-io-project-plan
  url: https://artifacts.apis.io/agiflow-io/skills/agiflow-io-project-plan.md
- name: refine-task
  slug: agiflow-io-refine-task
  url: https://artifacts.apis.io/agiflow-io/skills/agiflow-io-refine-task.md
- name: review-work
  slug: agiflow-io-review-work
  url: https://artifacts.apis.io/agiflow-io/skills/agiflow-io-review-work.md
- name: run-task
  slug: agiflow-io-run-task
  url: https://artifacts.apis.io/agiflow-io/skills/agiflow-io-run-task.md
- name: run-work
  slug: agiflow-io-run-work
  url: https://artifacts.apis.io/agiflow-io/skills/agiflow-io-run-work.md
- name: triage
  slug: agiflow-io-triage
  url: https://artifacts.apis.io/agiflow-io/skills/agiflow-io-triage.md
slug: agiflow-io
tags:
- Company
- Project Management
- MCP
- AI Agents
- Task Management
- Productivity
- Collaboration
website: https://agiflow.io/
---
