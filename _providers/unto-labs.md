---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_tool_quality: three_quarters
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: High-performance proto3 gRPC API (with gRPC-Web for browsers) for the Thru blockchain. QueryService exposes 24 read operations over accounts, blocks, transactions, events, state proofs, and node statu
  name: Thru gRPC API
  slug: thru-grpc-api
- description: Official hosted Model Context Protocol server on the Thru block explorer. Exposes eight read-only tools (get_block, get_transaction, get_account, list_account_transactions, list_recent_blocks, list_re
  name: Thru Explorer MCP Server
  slug: thru-explorer-mcp-server
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/unto-labs/security/unto-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unto-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://untolabs.com/
- group: company
  title: ''
  type: ProductWebsite
  url: https://thru.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thru.org/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thru.org
- group: start
  title: ''
  type: GettingStarted
  url: https://thru.org/docs/program-development/setting-up-thru-devkit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Unto-Labs
- group: operate
  title: ''
  type: Support
  url: https://t.me/thruxyz
- group: other
  title: ''
  type: XAccount
  url: https://x.com/thru_xyz
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/unto-labs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.thru.org
- group: operate
  href: https://artifacts.apis.io/unto-labs/changelog/unto-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unto-labs-changelog.yml
- group: agent
  href: https://artifacts.apis.io/unto-labs/llms/unto-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unto-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/unto-labs/mcp/unto-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unto-labs-mcp.yml
- group: build
  href: https://artifacts.apis.io/unto-labs/packages/unto-labs-packages.yml
  title: ''
  type: Packages
  url: packages/unto-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/unto-labs/packages/unto-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/unto-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/unto-labs/cli/unto-labs-cli.yml
  title: ''
  type: CLI
  url: cli/unto-labs-cli.yml
- group: design
  href: https://artifacts.apis.io/unto-labs/errors/unto-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/unto-labs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/unto-labs/conventions/unto-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unto-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/unto-labs/lifecycle/unto-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unto-labs-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/unto-labs/authentication/unto-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unto-labs-authentication.yml
- group: start
  href: https://artifacts.apis.io/unto-labs/sandbox/unto-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unto-labs-sandbox.yml
- group: design
  href: https://artifacts.apis.io/unto-labs/conformance/unto-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unto-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/unto-labs/components/unto-labs-components.yml
  title: ''
  type: Components
  url: components/unto-labs-components.yml
- group: design
  href: https://artifacts.apis.io/unto-labs/data-model/unto-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unto-labs-data-model.yml
- group: agent
  href: https://artifacts.apis.io/unto-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Unto Labs is the team behind Thru, a high-performance Layer 1 blockchain for ultra-low-latency, ultra-high-throughput applications, built around ThruVM — a novel virtual machine targeting the RISC-V architecture so programs are written in plain C rather than crypto-specific languages. Founded in late 2024 by Jump Crypto / Solana alums and backed by Framework Ventures and Electric Capital, Unto Labs publishes a public gRPC and gRPC-Web API on the Thru Alphanet, protobuf definitions, C/Rust/TypeScript SDKs, a first-party CLI, a hosted Explorer MCP server for AI agents, llms.txt documentation sets, and installable agent skills.
image: https://github.com/Unto-Labs.png
layout: provider
mcp_servers:
- description: Official hosted MCP server on the Thru block explorer. Lets AI agents inspect blocks, transactions, accounts, recent activity, search results, and on-chain program ABIs with live chain context. Tool r
  name: Thru Explorer MCP
  slug: thru-explorer
modified: '2026-07-21'
name: Unto Labs
nav: Providers
network: true
overview: 'Unto Labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Layer 1, and RISC-V.


  Unto Labs'' developer surface includes documentation, getting-started guide, support, changelog, CLI, authentication, sandbox, and 19 more developer resources.'
random_paper: 37
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 33.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.41
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 33.4
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unto-labs/unto-labs-2026-09-02T165002.png
security:
- kind: authentication
  name: Unto Labs Authentication
  slug: unto-labs-authentication
  summary_line: signature-based · 0 schemes
- kind: domain-security
  name: Unto Labs Domain Security
  slug: unto-labs-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Set up the Thru CLI, create an account, and fund it from the faucet
  slug: unto-labs-fund-and-create-account
  url: https://artifacts.apis.io/unto-labs/skills/unto-labs-fund-and-create-account.md
- name: Inspect Thru chain state with the Explorer MCP
  slug: unto-labs-inspect-chain-state
  url: https://artifacts.apis.io/unto-labs/skills/unto-labs-inspect-chain-state.md
slug: unto-labs
tags:
- Company
- Cryptocurrency
- Blockchain
- Layer 1
- RISC-V
- Virtual Machines
- gRPC
- Web3
- Infrastructure
website: https://untolabs.com/
---
