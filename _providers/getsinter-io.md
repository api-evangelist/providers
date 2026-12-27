---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: full
    consent_identity: signal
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
  score: 11.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local stdio Model Context Protocol server started with sinter serve, exposing Sinter's code graph to coding agents as tools for repository inventory, concept search, task context packets, symbol looku
  name: Sinter MCP Server
  slug: sinter-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/getsinter-io/cli/getsinter-io-cli.yml
  title: ''
  type: CLI
  url: cli/getsinter-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/getsinter-io/changelog/getsinter-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getsinter-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/getsinter-io/conventions/getsinter-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getsinter-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/shellfu/sinter/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/getsinter-io/security/getsinter-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getsinter-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/getsinter-io/mcp/getsinter-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getsinter-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/getsinter-io/hosts/getsinter-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getsinter-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getsinter-io/integrations/getsinter-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getsinter-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getsinter-io/vendors/getsinter-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getsinter-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/getsinter-io/packages/getsinter-io-packages.yml
  title: ''
  type: SDKs
  url: packages/getsinter-io-packages.yml
- group: build
  href: https://artifacts.apis.io/getsinter-io/packages/getsinter-io-packages.yml
  title: ''
  type: Packages
  url: packages/getsinter-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://getsinter.io/
- group: auth
  href: https://artifacts.apis.io/getsinter-io/security/getsinter-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsinter-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/shellfu/sinter#readme
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/shellfu/sinter
- group: operate
  title: ''
  type: Support
  url: https://github.com/shellfu/sinter/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/shellfu/sinter/blob/main/LICENSE-MIT
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/shellfu/sinter/releases
created: '2026-12-25'
description: 'Sinter is an open-source developer tool that gives coding agents structural memory of a codebase: a Rust CLI and a local stdio MCP server that index symbol relationships into a persistent graph, refresh it before every query (including uncommitted edits), and answer dependency, blast-radius, path and change-impact questions with source evidence on every edge. It is installed locally from crates.io, PyPI, a Homebrew tap or GitHub releases, registers itself with Claude Code, Cursor and Codex, and publishes no hosted HTTP API.'
image: https://getsinter.io/sinter-logo.png
layout: provider
mcp_servers:
- description: Persistent, evidence-backed code graph for coding agents.
  name: Sinter MCP Server
  slug: io-github-shellfu-sinter
modified: '2026-12-25'
name: Sinter
nav: Providers
network: true
overview: 'Sinter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Code Intelligence, Coding Agents, and MCP.


  Sinter''s developer surface includes CLI, changelog, documentation, support, and 14 more developer resources.'
plans:
- name: Sinter Plans Pricing
  plan_count: 0
  slug: getsinter-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Sinter Rate Limits
  slug: getsinter-io-rate-limits
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 15.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.83
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 56.7
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sinter Domain Security
  slug: getsinter-io-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Sinter Vulnerability Disclosure
  slug: getsinter-io-vulnerability-disclosure
  summary_line: contact published
slug: getsinter-io
tags:
- Company
- Developer Tools
- Code Intelligence
- Coding Agents
- MCP
- Open Source
- CLI
- Rust
website: https://getsinter.io/
---
