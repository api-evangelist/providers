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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
    mcp_server: false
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
  score: 5.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/brokk/security/brokk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brokk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brokk.ai
- group: docs
  title: ''
  type: Documentation
  url: https://brokkai.github.io/bifrost/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BrokkAi
- group: company
  title: ''
  type: Blog
  url: https://brokk.ai/blog/
- group: build
  href: https://artifacts.apis.io/brokk/packages/brokk-packages.yml
  title: ''
  type: Packages
  url: packages/brokk-packages.yml
- group: build
  href: https://artifacts.apis.io/brokk/packages/brokk-packages.yml
  title: ''
  type: SDKs
  url: packages/brokk-packages.yml
- group: agent
  href: https://artifacts.apis.io/brokk/mcp/brokk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brokk-mcp.yml
- group: build
  href: https://artifacts.apis.io/brokk/cli/brokk-cli.yml
  title: ''
  type: CLI
  url: cli/brokk-cli.yml
- group: design
  href: https://artifacts.apis.io/brokk/components/brokk-components.yml
  title: ''
  type: Components
  url: components/brokk-components.yml
- group: agent
  href: https://artifacts.apis.io/brokk/llms/brokk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brokk-llms.txt
- group: agent
  href: https://artifacts.apis.io/brokk/well-known/brokk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brokk-well-known.yml
- group: operate
  href: https://artifacts.apis.io/brokk/changelog/brokk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brokk-changelog.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/brokkai/brokk-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/brokkai/mjolnir
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/brokkai/bifrost
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/brokkai/slopcop
created: '2026-07-17'
description: Brokk (Brokk, Inc.) builds AI tooling for large codebases. Rather than a hosted REST API, Brokk ships open-source developer tools centered on "bifrost" — a Tree-sitter-backed multi-language static-analysis engine that gives coding agents structured code intelligence (symbols, definitions, references, call graphs, usage analysis) across 12 languages. Bifrost runs as a CLI, a workspace-aware language server (LSP), and a stdio MCP server, and is published to crates.io (brokk-bifrost) and PyPI (brokk-bifrost-searchtools). The company, founded by Jonathan Ellis (Apache Cassandra / DataStax) and backed by Mayfield, also ships the core Brokk application, the brokk-cli launcher, and Agent Client Protocol (ACP) tooling (anvil, mjolnir).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brokk.png
layout: provider
mcp_servers:
- description: Brokk ships an official MCP (Model Context Protocol) server as part of "bifrost", its multi-language static-analysis engine. It runs as a local stdio server that exposes structured code-analysis tools
  name: Brokk MCP Server
  slug: bifrost
modified: '2026-07-18'
name: Brokk
nav: Providers
network: true
overview: 'Brokk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Developer Tools, Code Analysis, and Static Analysis.


  Brokk''s developer surface includes documentation, engineering blog, CLI, changelog, and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 14.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brokk/brokk-2026-07-25T203947.png
security:
- kind: domain-security
  name: Brokk Domain Security
  slug: brokk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brokk
tags:
- Company
- Artificial Intelligence
- Developer Tools
- Code Analysis
- Static Analysis
- MCP
- Coding Agents
- LSP
- Rust
website: https://brokk.ai
---
