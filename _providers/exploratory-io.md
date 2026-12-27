---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Remote MCP server that reads notes, dashboards, charts, analytics and data published on exploratory.io, queries datasets server-side, and creates, updates and deletes private Pages. Streamable HTTP, O
  name: Exploratory Server MCP
  slug: exploratory-server-mcp
- description: Local MCP plugin installed by Exploratory Desktop into AI tools (Claude Code, Codex, Antigravity, Cursor, GitHub Copilot) to read and, when allowed, create and edit data frames, wrangling steps, chart
  name: Exploratory Desktop MCP
  slug: exploratory-desktop-mcp
- description: The expl command for reading published Exploratory Server content (expl server ...) and operating Exploratory Desktop projects from a terminal, script or AI agent, with --json output and documented ex
  name: Exploratory CLI
  slug: exploratory-cli
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/exploratory-io/rate-limits/exploratory-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exploratory-io-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/exploratory-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/exploratory-io/cli/exploratory-io-cli.yml
  title: ''
  type: CLI
  url: cli/exploratory-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/exploratory-io/changelog/exploratory-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/exploratory-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/exploratory-io/conventions/exploratory-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exploratory-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/exploratory-io/authentication/exploratory-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exploratory-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/exploratory-io/scopes/exploratory-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/exploratory-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/exploratory-io/errors/exploratory-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/exploratory-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/exploratory-io/llms/exploratory-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exploratory-io-llms.txt
- group: other
  href: https://artifacts.apis.io/exploratory-io/a2a/exploratory-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/exploratory-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/exploratory-io/mcp/exploratory-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exploratory-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/exploratory-io/well-known/exploratory-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exploratory-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/exploratory-io/hosts/exploratory-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exploratory-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/exploratory-io/integrations/exploratory-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/exploratory-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/exploratory-io/vendors/exploratory-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/exploratory-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/exploratory-io/packages/exploratory-io-packages.yml
  title: ''
  type: SDKs
  url: packages/exploratory-io-packages.yml
- group: build
  href: https://artifacts.apis.io/exploratory-io/packages/exploratory-io-packages.yml
  title: ''
  type: Packages
  url: packages/exploratory-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://exploratory.io/reference/
- group: auth
  href: https://artifacts.apis.io/exploratory-io/security/exploratory-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exploratory-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exploratory.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exploratory.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://exploratory.io/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://exploratory.io/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://exploratory.io/pricing
- group: start
  title: ''
  type: Login
  url: https://exploratory.io/login
- group: operate
  title: ''
  type: Support
  url: https://exploratory.io/plan/help
- group: operate
  title: ''
  type: Community
  url: https://community.exploratory.io/
- group: company
  title: ''
  type: Newsroom
  url: https://community.exploratory.io/c/news/12
- group: company
  title: ''
  type: Blog
  url: https://blog.exploratory.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exploratory.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exploratory.io/privacy/
- group: auth
  title: ''
  type: Security
  url: https://exploratory.io/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exploratory-io
created: '2026-12-25'
description: 'Exploratory (Exploratory, Inc., exploratory.io) makes a data analysis product: Exploratory Desktop, an R-backed desktop app for wrangling, visualizing and modeling data, and Exploratory Server, where notes, dashboards, charts, analytics and data are published. Agents reach it through the Exploratory Server MCP server at exploratory.io/mcp (OAuth 2.1 or exp_pat_ API keys), a local Exploratory Desktop MCP plugin, and the expl command-line tool published on npm as @exploratory/cli. It publishes no REST API.'
image: https://exploratory.io/media/top-thumb.png
layout: provider
mcp_servers:
- description: Remote MCP server at exploratory.io over streamable HTTP requiring OAuth; 172 tools listed.
  name: Exploratory MCP Server
  slug: exploratory-server
modified: '2026-12-25'
name: Exploratory
nav: Providers
network: true
overview: 'Exploratory is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Analytics, Data Visualization, Business Intelligence, and R.


  Exploratory''s developer surface includes CLI, changelog, authentication, API reference, documentation, getting-started guide, pricing, and 26 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 2
  name: Exploratory Rate Limits
  slug: exploratory-io-rate-limits
scopes:
- name: Exploratory Scopes
  scope_count: 2
  slug: exploratory-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 35.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.88
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 81.7
    operational_transparency: 47.6
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Exploratory Authentication
  slug: exploratory-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Exploratory Domain Security
  slug: exploratory-io-domain-security
  summary_line: DMARC
skill_count: 1
skills:
- name: exploratory
  slug: exploratory-io-exploratory
  url: https://artifacts.apis.io/exploratory-io/skills/exploratory-io-exploratory.md
slug: exploratory-io
tags:
- Company
- Data Analytics
- Data Visualization
- Business Intelligence
- R
- MCP
- CLI
- AI Agents
website: https://exploratory.io/
---
