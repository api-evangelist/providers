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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server for Antinuous Monitor, a pair model that watches a coding agent's session, blocks test tampering and steers it back to passing tests. The Monitor page says to add this URL to any MCP
  name: Antinuous Monitor MCP Server
  slug: antinuous-monitor-mcp
- description: Antinuous exposes its compute, orchestration, simulation and artifacts to outside agents. Per the platform page, Claude, ChatGPT, Claude Code, Codex, Cursor and other MCP clients connect to the Antinu
  name: Antinuous Platform (MCP and A2A)
  slug: antinuous-platform-agents
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/antinuous/plans/antinuous-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/antinuous-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/antinuous/cli/antinuous-cli.yml
  title: ''
  type: CLI
  url: cli/antinuous-cli.yml
- group: design
  href: https://artifacts.apis.io/antinuous/conventions/antinuous-conventions.yml
  title: ''
  type: Conventions
  url: conventions/antinuous-conventions.yml
- group: auth
  href: https://artifacts.apis.io/antinuous/authentication/antinuous-authentication.yml
  title: ''
  type: Authentication
  url: authentication/antinuous-authentication.yml
- group: auth
  href: https://artifacts.apis.io/antinuous/scopes/antinuous-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/antinuous-scopes.yml
- group: design
  href: https://artifacts.apis.io/antinuous/errors/antinuous-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/antinuous-error-codes.yml
- group: design
  href: https://artifacts.apis.io/antinuous/conformance/antinuous-conformance.yml
  title: ''
  type: Conformance
  url: conformance/antinuous-conformance.yml
- group: agent
  href: https://artifacts.apis.io/antinuous/llms/antinuous-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/antinuous-llms.txt
- group: other
  href: https://artifacts.apis.io/antinuous/hosts/antinuous-hosts.yml
  title: ''
  type: Hosts
  url: hosts/antinuous-hosts.yml
- group: build
  href: https://artifacts.apis.io/antinuous/integrations/antinuous-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/antinuous-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/antinuous/vendors/antinuous-vendors.yml
  title: ''
  type: Vendors
  url: vendors/antinuous-vendors.yml
- group: build
  href: https://artifacts.apis.io/antinuous/packages/antinuous-packages.yml
  title: ''
  type: SDKs
  url: packages/antinuous-packages.yml
- group: build
  href: https://artifacts.apis.io/antinuous/packages/antinuous-packages.yml
  title: ''
  type: Packages
  url: packages/antinuous-packages.yml
- group: auth
  href: https://artifacts.apis.io/antinuous/security/antinuous-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antinuous-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://antinuous.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://antinuous.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://antinuous.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://antinuous.com/app
- group: company
  title: ''
  type: Blog
  url: https://antinuous.com/research
- group: build
  title: ''
  type: CLI
  url: https://antinuous.com/cli
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/antinuous
- group: commercial
  title: ''
  type: TermsOfService
  url: https://antinuous.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://antinuous.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.antinuous.com/mcp
  - status: 401
    url: https://antinuous.com/mcp
  - status: 200
    url: https://www.antinuous.com/
  reason: partner-login
  state: gated
created: '2026-12-09'
description: 'Antinuous, Inc. builds infrastructure to run autonomous research, experiments, and simulations. Its platform is built in four layers: elastic compute that gives each run its own computer and splits large jobs across many workers, orchestration of agent swarms that divide a question across agents, simulation using its own and established kernels and solvers across engineering, science, medicine, finance and earth science, and artifacts returned as notebooks, sheets, charts, decks, CAD models and protein structures with each value linked to its source. It offers a web app, a terminal CLI, and Antinuous Monitor, a pair model that keeps agents aligned over long sessions. Backed by Y Combinator.'
image: https://antinuous.com/og/home.png
layout: provider
mcp_servers:
- description: ''
  name: Antinuous MCP Server
  slug: monitor
- description: ''
  name: Antinuous MCP Server
  slug: mcp
modified: '2026-12-09'
name: Antinuous
nav: Providers
network: true
overview: 'Antinuous is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Research, Simulation, and Compute.


  Antinuous'' developer surface includes CLI, authentication, pricing, signup flow, engineering blog, and 18 more developer resources.'
plans:
- name: Antinuous Plans Pricing
  plan_count: 4
  slug: antinuous-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Antinuous Rate Limits
  slug: antinuous-rate-limits
scopes:
- name: Antinuous Scopes
  scope_count: 4
  slug: antinuous-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 30.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.14
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Antinuous Authentication
  slug: antinuous-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Antinuous Domain Security
  slug: antinuous-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: antinuous
tags:
- Company
- AI Agents
- Research
- Simulation
- Compute
- Orchestration
- Experiments
- CLI
website: https://antinuous.com/
---
