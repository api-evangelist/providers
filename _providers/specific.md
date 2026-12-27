---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Specific control plane and CLI that builds, deploys and runs agent-defined infrastructure from a single specific.hcl file, spanning local development and production on Specific Cloud.
  name: Specific Platform
  slug: specific-platform
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://specific.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.specific.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.specific.dev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.specific.dev/quickstart
- group: company
  title: ''
  type: Blog
  url: https://specific.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://specific.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.specific.dev
- group: start
  title: ''
  type: Login
  url: https://dashboard.specific.dev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/specific-dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://specific.dev/changelog
- group: build
  href: https://artifacts.apis.io/specific/packages/specific-packages.yml
  title: ''
  type: Packages
  url: packages/specific-packages.yml
- group: build
  href: https://artifacts.apis.io/specific/packages/specific-packages.yml
  title: ''
  type: SDKs
  url: packages/specific-packages.yml
- group: build
  href: https://artifacts.apis.io/specific/cli/specific-cli.yml
  title: ''
  type: CLI
  url: cli/specific-cli.yml
- group: agent
  href: https://artifacts.apis.io/specific/mcp/specific-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/specific-mcp.yml
- group: agent
  href: https://artifacts.apis.io/specific/llms/specific-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/specific-llms.txt
- group: operate
  href: https://artifacts.apis.io/specific/changelog/specific-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/specific-changelog.yml
- group: auth
  href: https://artifacts.apis.io/specific/authentication/specific-authentication.yml
  title: ''
  type: Authentication
  url: authentication/specific-authentication.yml
- group: design
  href: https://artifacts.apis.io/specific/conventions/specific-conventions.yml
  title: ''
  type: Conventions
  url: conventions/specific-conventions.yml
- group: design
  href: https://artifacts.apis.io/specific/lifecycle/specific-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/specific-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/specific/well-known/specific-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/specific-well-known.yml
- group: auth
  href: https://artifacts.apis.io/specific/security/specific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/specific-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/specific/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/specific-dev/plugin
created: '2026-07-17'
description: Specific is an infrastructure-as-code platform built for coding agents, positioned as "AWS for coding agents." Any coding agent (Claude Code, Cursor, Codex) defines its whole system in a single specific.hcl file — services, managed Postgres, S3-compatible object storage, Redis, real-time Postgres sync (powered by Electric), Temporal workflows, crons, secrets, volumes, custom domains, preview environments and environments — then runs it locally with `specific dev` and ships it to production with `specific deploy`. Everything is reached through the Specific CLI and a hosted docs MCP server rather than proprietary SDKs, so agents can build backends from natural-language prompts and deploy production infrastructure in minutes.
image: https://specific.dev/opengraph-image?2b9073564a4e0222
layout: provider
mcp_servers:
- description: Official hosted MCP server that lets coding agents search and read the Specific documentation directly. Install commands are published for Claude Code, Cursor, Codex, and VS Code.
  name: Specific MCP Server
  slug: specific-docs
modified: '2026-07-21'
name: Specific
nav: Providers
network: true
overview: 'Specific is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Infrastructure as Code, Platform-as-a-Service, and Backend-as-a-Service.


  Specific''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, changelog, CLI, and 16 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 24.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.89
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 23.9
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/specific/specific-2026-09-02T160346.png
security:
- kind: authentication
  name: Specific Authentication
  slug: specific-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Specific Domain Security
  slug: specific-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: specific
  slug: specific-specific
  url: https://artifacts.apis.io/specific/skills/specific-specific.md
slug: specific
tags:
- Company
- Infrastructure
- Infrastructure as Code
- Platform-as-a-Service
- Backend-as-a-Service
- Coding Agents
- Deployment
- PostgreSQL
- Developer Tools
- Cloud
- CLI
- MCP
website: https://specific.dev
---
