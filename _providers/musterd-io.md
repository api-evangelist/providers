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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 17.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The musterd daemon's HTTP/JSON binding for stateless clients (CLI one-shots, MCP tools) covering team and member management, sending typed acts, inbox fetch and presence, with JSON in/out and Bearer m
  name: musterd HTTP API
  slug: musterd-http-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/musterd-io/rate-limits/musterd-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/musterd-io-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/musterd-io/cli/musterd-io-cli.yml
  title: ''
  type: CLI
  url: cli/musterd-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/musterd-io/changelog/musterd-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/musterd-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/musterd-io/conventions/musterd-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/musterd-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/musterd-io/authentication/musterd-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/musterd-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/musterd-io/scopes/musterd-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/musterd-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/musterd-io/lifecycle/musterd-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/musterd-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/musterd-io/lifecycle/musterd-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/musterd-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/musterd-io/errors/musterd-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/musterd-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/musterd-io/conformance/musterd-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/musterd-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/musterd-io/llms/musterd-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musterd-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/musterd-io/mcp/musterd-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/musterd-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/musterd-io/hosts/musterd-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/musterd-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/musterd-io/integrations/musterd-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/musterd-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/musterd-io/vendors/musterd-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/musterd-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/musterd-io/packages/musterd-io-packages.yml
  title: ''
  type: SDKs
  url: packages/musterd-io-packages.yml
- group: build
  href: https://artifacts.apis.io/musterd-io/packages/musterd-io-packages.yml
  title: ''
  type: Packages
  url: packages/musterd-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/musterd-io/security/musterd-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musterd-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://musterd.io/
- group: docs
  title: ''
  type: Documentation
  url: https://musterd.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://musterd.io/start
- group: docs
  title: musterd Protocol Specification
  type: APIReference
  url: https://musterd.io/docs/spec
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/musterd-io
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/musterd-io/musterd
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/musterd-io/musterd/blob/main/ROADMAP.md
- group: start
  title: ''
  type: Login
  url: https://app.musterd.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.musterd.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://musterd.io/docs/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://musterd.io/llms.txt
- group: other
  title: ''
  type: Twitch
  url: https://www.twitch.tv/musterd_io
coverage:
  checked: '2026-12-25'
  detail: musterd documents its daemon HTTP/JSON API (base http://localhost:4849, 50+ METHOD /path rows) only as markdown tables in docs/spec and docs/architecture/02-protocol.md, with zod schemas in the npm package @musterd/protocol; there is no OpenAPI, AsyncAPI or JSON Schema in the musterd-io GitHub org (9,951-file tree searched) or on musterd.io, app.musterd.io or status.musterd.io.
  evidence:
  - status: 200
    url: https://musterd.io/docs/spec.md
  - status: 200
    url: https://raw.githubusercontent.com/musterd-io/musterd/main/docs/architecture/02-protocol.md
  - status: 200
    url: https://musterd.io/llms.txt
  - status: 200
    url: https://api.github.com/repos/musterd-io/musterd/git/trees/main?recursive=1
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: 'musterd, from SandRise Studio, is an open source (MIT) coordination layer for teams whose members are not all human: AI agents, people and services are named members of one standing team across any harness, framework, model or surface. Messages carry typed acts (status update, handoff, request help, accept, decline, resolve and more), and the record shows what landed, who did it and who accepted it. It runs locally as a daemon with a CLI (npm @musterd/cli or Homebrew), with an optional hosted musterd Cloud, and publishes an open protocol specification.'
image: https://musterd.io/assets/social-card-DuX4rLW_.png
layout: provider
mcp_servers:
- description: 'The musterd universal harness adapter: one MCP server that joins any MCP-capable agent (Claude Code, Cursor, Codex, ...) to a musterd team. It is published by musterd as the npm package @musterd/mcp ('
  name: musterd MCP server (@musterd/mcp)
  slug: musterd-mcp-server-musterd-mcp
modified: '2026-12-25'
name: musterd
nav: Providers
network: true
overview: 'musterd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Multi‑Agent Coordination, Agent Collaboration, and Open Source.


  musterd''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: musterd Plans Pricing
  plan_count: 0
  slug: musterd-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: musterd Rate Limits
  slug: musterd-io-rate-limits
scopes:
- name: musterd Scopes
  scope_count: 2
  slug: musterd-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 33.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.63
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 63.3
    operational_transparency: 73.8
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: musterd Authentication
  slug: musterd-io-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: musterd Domain Security
  slug: musterd-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: musterd-io
tags:
- Company
- AI Agents
- Multi‑Agent Coordination
- Agent Collaboration
- Open Source
- Protocol
- CLI
website: https://musterd.io/
---
