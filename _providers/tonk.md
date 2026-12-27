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
    cli: quarter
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
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://tonk.xyz/updates
- group: company
  title: ''
  type: BlogRSS
  url: https://tonk.xyz/rss.xml
- group: company
  title: ''
  type: Website
  url: https://tonk.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tonk.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://tonk-labs.github.io/tonk
- group: start
  title: ''
  type: GettingStarted
  url: https://tonk-labs.github.io/tonk/quickstart.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tonk-labs
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/cHqkYpRE
- group: build
  href: https://artifacts.apis.io/tonk/packages/tonk-packages.yml
  title: ''
  type: Packages
  url: packages/tonk-packages.yml
- group: build
  href: https://artifacts.apis.io/tonk/packages/tonk-packages.yml
  title: ''
  type: SDKs
  url: packages/tonk-packages.yml
- group: build
  href: https://artifacts.apis.io/tonk/cli/tonk-cli.yml
  title: ''
  type: CLI
  url: cli/tonk-cli.yml
- group: agent
  href: https://artifacts.apis.io/tonk/mcp/tonk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tonk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tonk/llms/tonk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tonk-llms.txt
- group: auth
  href: https://artifacts.apis.io/tonk/security/tonk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tonk-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tonk-labs/tonk
created: '2026-07-17'
description: Tonk, built by Tonk Labs, is an open-source containerized format, host environment, and protocol for multiplayer, local-first software you keep and share like files. A .tonk bundle packages an application together with its data into a single self-contained file that runs anywhere, works offline, and stays under user control. It is built on a document-based virtual file system using Automerge CRDTs, a browser/WebAssembly runtime compiled from Rust, and peer-to-peer synchronization through WebSocket relays. Tonk ships first-party npm client libraries, a CLI, a sync relay, an authentication library, and an MCP worker rather than a hosted REST API. Backed by Electric Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tonk.png
layout: provider
mcp_servers:
- description: First-party Model Context Protocol (MCP) worker service published by Tonk Labs under the @tonk npm scope. It provides MCP support for the Tonk + Obsidian integration (exposing Tonk-managed knowledge/d
  name: Tonk MCP Server
  slug: tonk-mcp
modified: '2026-10-06'
name: Tonk
nav: Providers
network: true
overview: 'Tonk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Local-First, CRDT, and Collaboration.


  Tonk''s developer surface includes engineering blog, documentation, getting-started guide, support, CLI, and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 17.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 55.1
    discoverability: 55.0
    operational_transparency: 4.8
  previous_composite: 15.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tonk/tonk-2026-09-02T163903.png
security:
- kind: domain-security
  name: Tonk Domain Security
  slug: tonk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tonk
tags:
- Company
- Developer Tools
- Local-First
- CRDT
- Collaboration
- Open Source
- Data Sync
- WebAssembly
website: https://tonk.xyz/
---
