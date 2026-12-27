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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 36.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public JSON-RPC 2.0 interface to Nervos CKB nodes for querying chain state (blocks, transactions, cells), submitting signed transactions, and subscribing to new-tip events over WebSocket. Unauthentica
  name: CKB JSON-RPC API
  slug: ckb-json-rpc-api
artifact_total: 5
asyncapis:
- description: ''
  name: Nervos Ckb Subscriptions
  slug: nervos-ckb-subscriptions
common:
- group: company
  title: ''
  type: Website
  url: https://nervos.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nervos.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nervos.org/docs/getting-started/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/nervosnetwork/ckb/blob/master/rpc/README.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nervosnetwork
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/nervosnetwork/ckb/releases
- group: build
  href: https://artifacts.apis.io/nervos/packages/nervos-packages.yml
  title: ''
  type: Packages
  url: packages/nervos-packages.yml
- group: build
  href: https://artifacts.apis.io/nervos/packages/nervos-packages.yml
  title: ''
  type: SDKs
  url: packages/nervos-packages.yml
- group: build
  href: https://artifacts.apis.io/nervos/cli/nervos-cli.yml
  title: ''
  type: CLI
  url: cli/nervos-cli.yml
- group: agent
  href: https://artifacts.apis.io/nervos/mcp/nervos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nervos-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nervos/llms/nervos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nervos-llms.txt
- group: agent
  href: https://artifacts.apis.io/nervos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/nervos/authentication/nervos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nervos-authentication.yml
- group: design
  href: https://artifacts.apis.io/nervos/conventions/nervos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nervos-conventions.yml
- group: design
  href: https://artifacts.apis.io/nervos/lifecycle/nervos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nervos-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nervos/lifecycle/nervos-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nervos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nervos/conformance/nervos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nervos-conformance.yml
- group: start
  href: https://artifacts.apis.io/nervos/sandbox/nervos-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nervos-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/nervos/well-known/nervos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nervos-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nervos/security/nervos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nervos-domain-security.yml
- group: design
  href: https://artifacts.apis.io/nervos/errors/nervos-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nervos-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nervos/asyncapi/nervos-ckb-subscriptions.yml
  title: ''
  type: Webhooks
  url: asyncapi/nervos-ckb-subscriptions.yml
- group: operate
  href: https://artifacts.apis.io/nervos/changelog/nervos-changelog.yml
  title: CKB node releases (structured)
  type: ChangeLog
  url: changelog/nervos-changelog.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nervosnetwork/ai-test-agent
created: '2026-07-17'
description: Nervos is the organization behind Nervos CKB (Common Knowledge Base), a proof-of-work layer 1 blockchain built around the Cell Model - a flexible, UTXO-like state model - and CKB-VM, a RISC-V virtual machine for on-chain scripts. Developers interact with the network through a public JSON-RPC 2.0 API (HTTP, TCP, and WebSocket subscriptions), official SDKs for JavaScript/TypeScript (CCC), Rust, Go, and Java, and CLI tooling (ckb-cli, OffCKB). The docs surface first-class AI resources including an llms.txt map, agent instructions, packaged CKB Dev Skills, and a CKB AI MCP server. Nervos was surfaced as a portfolio company of Multicoin Capital and enriched from its public developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nervos.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ckbdev.com over HTTP.
  name: Nervos MCP Server
  slug: ckb-ai
modified: '2026-07-20'
name: Nervos
nav: Providers
network: true
overview: 'Nervos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, Layer 1, and JSON-RPC.


  The Nervos catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Nervos'' developer surface includes documentation, getting-started guide, API reference, changelog, CLI, authentication, sandbox, and 17 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 37.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.32
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 37.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nervos/nervos-2026-10-11T191448.png
security:
- kind: authentication
  name: Nervos Authentication
  slug: nervos-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Nervos Domain Security
  slug: nervos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nervos
tags:
- Company
- Web3
- Blockchain
- Layer 1
- JSON-RPC
- Smart Contracts
- Web3 Infrastructure
- Developer Tools
- Cryptocurrency
website: https://nervos.org
---
