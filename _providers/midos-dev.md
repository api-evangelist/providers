---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol server for the MidOS curated knowledge library, exposing knowledge search, skill packs, EUREKA patterns, truth patches and semantic search as MCP tools (the docs catalog 85 tool
  name: MidOS MCP Server
  slug: midos-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/midos-dev/rate-limits/midos-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/midos-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/midos-dev/plans/midos-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/midos-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/midos-dev/cli/midos-dev-cli.yml
  title: ''
  type: CLI
  url: cli/midos-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/midos-dev/conventions/midos-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/midos-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/midos-dev/authentication/midos-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/midos-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/midos-dev/mcp/midos-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/midos-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/midos-dev/hosts/midos-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/midos-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/midos-dev/packages/midos-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/midos-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/midos-dev/packages/midos-dev-packages.yml
  title: ''
  type: Packages
  url: packages/midos-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/midos-dev/security/midos-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midos-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://midos.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MidOSresearch
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/MidOSresearch/midos
created: '2026-12-24'
description: MidOS (MidOS MCP Community Library, published by MidOSresearch) is an open-source, MIT-licensed curated knowledge layer for AI agents, delivered as a Model Context Protocol server. The midos-mcp Python package exposes knowledge, skill packs, validated patterns and semantic search as MCP tools for clients such as Claude Code, Cursor, Cline and Windsurf, running over stdio by default or Streamable HTTP and SSE transports when self-hosted.
image: https://avatars.githubusercontent.com/u/180098808?v=4
layout: provider
mcp_servers:
- description: Official MidOS MCP server (FastMCP) exposing the MidOS curated knowledge library — knowledge search, skill packs, protocols, EUREKA patterns, truth patches, semantic search and agent onboarding — as M
  name: MidOS MCP Server
  slug: midos-mcp-server
modified: '2026-12-24'
name: MidOS
nav: Providers
network: true
overview: 'MidOS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Knowledge Base, and Semantic Search.


  MidOS''s developer surface includes CLI, authentication, and 11 more developer resources.'
plans:
- name: MidOS Plans Pricing
  plan_count: 2
  slug: midos-dev-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: MidOS Rate Limits
  slug: midos-dev-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 68.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MidOS Authentication
  slug: midos-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MidOS Domain Security
  slug: midos-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: midos-dev
tags:
- Company
- MCP
- AI Agents
- Knowledge Base
- Semantic Search
- Skill Packs
- Developer Tools
- Open Source
website: https://midos.dev/
---
