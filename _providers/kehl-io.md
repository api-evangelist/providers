---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    error_semantics: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Local gRPC service (nestweaver.daemon.v1.NestWeaverDaemon, 82 RPCs) exposed by the NestWeaver daemon over a local unix socket, used by the nestweaver CLI and tools to index repositories and Obsidian v
  name: NestWeaver Daemon gRPC API
  slug: nestweaver-daemon-grpc
- description: Local MCP server (stdio JSON-RPC) shipped in the nestweaver npm package that lets agents such as Claude Code, Cursor, VS Code/Copilot, Gemini CLI, Codex and Cline query symbols, callers, impact and li
  name: NestWeaver MCP Server
  slug: nestweaver-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/kehl-io/plans/kehl-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kehl-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/kehl-io/cli/kehl-io-cli.yml
  title: ''
  type: CLI
  url: cli/kehl-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/kehl-io/changelog/kehl-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kehl-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/kehl-io/conventions/kehl-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kehl-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kehl-io/authentication/kehl-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kehl-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/kehl-io/lifecycle/kehl-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kehl-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kehl-io/errors/kehl-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kehl-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kehl-io/conformance/kehl-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kehl-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kehl-io/mcp/kehl-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kehl-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/kehl-io/hosts/kehl-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kehl-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/kehl-io/integrations/kehl-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/kehl-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kehl-io/vendors/kehl-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kehl-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/kehl-io/packages/kehl-io-packages.yml
  title: ''
  type: SDKs
  url: packages/kehl-io-packages.yml
- group: build
  href: https://artifacts.apis.io/kehl-io/packages/kehl-io-packages.yml
  title: ''
  type: Packages
  url: packages/kehl-io-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Kehl-io/nestweaver/releases
- group: auth
  href: https://artifacts.apis.io/kehl-io/security/kehl-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kehl-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nestweaver.kehl.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nestweaver.kehl.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nestweaver.kehl.io/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nestweaver.kehl.io/mcp-tools/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kehl-io/nestweaver
- group: operate
  title: ''
  type: Support
  url: https://github.com/Kehl-io/nestweaver/issues
- group: company
  title: ''
  type: Blog
  url: https://kehl.io/writing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kehl.io/privacy
created: '2026-12-25'
description: NestWeaver is an open source (MIT) code intelligence tool for AI agents, built in Rust and published by Kory Kehl (kehl.io). It parses a repository with Tree-sitter into a persistent code knowledge graph of symbols, calls and cross-file references, then uses Personalized PageRank to return token-budget-sized, task-relevant context instead of raw files. It is distributed as the nestweaver npm package and exposes the graph through a CLI, a local graph web UI and a local MCP server whose tools let agents such as Claude Code query symbols, callers, impact (blast radius) and linked Markdown/Obsidian documentation.
image: https://nestweaver.kehl.io/og/default.png
layout: provider
mcp_servers:
- description: Official local MCP server shipped in the MIT-licensed nestweaver npm package. Started with `nestweaver mcp --db <path>` as a stdio JSON-RPC server (or auto-registered with `nestweaver setup` for Claud
  name: NestWeaver MCP Server
  slug: nestweaver-mcp-server
modified: '2026-12-25'
name: NestWeaver
nav: Providers
network: true
overview: 'NestWeaver is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Code Intelligence, Knowledge Graph, AI Agents, and MCP.


  NestWeaver''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, support, and 17 more developer resources.'
plans:
- name: NestWeaver Plans Pricing
  plan_count: 1
  slug: kehl-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: NestWeaver Rate Limits
  slug: kehl-io-rate-limits
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 35.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 62.8
    discoverability: 56.7
    operational_transparency: 19.0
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
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NestWeaver Authentication
  slug: kehl-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NestWeaver Domain Security
  slug: kehl-io-domain-security
  summary_line: TLSv1.3
slug: kehl-io
tags:
- Company
- Code Intelligence
- Knowledge Graph
- AI Agents
- MCP
- Developer Tools
- Open Source
- CLI
website: https://nestweaver.kehl.io/
---
