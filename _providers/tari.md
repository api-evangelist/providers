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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Self-hosted gRPC interfaces (proto3, package tari.rpc) to a Tari base node and wallet, for querying the chain and controlling a wallet. Servers run locally on the operator's node rather than at a sing
  name: Tari Base Node & Wallet gRPC
  slug: tari-base-node-wallet-grpc
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://tari.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rfc.tari.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rfc.tari.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://tari.com/integration-guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tari-project
- group: company
  title: ''
  type: Blog
  url: https://tari.com/updates
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/tari-project/tari/releases
- group: other
  href: https://artifacts.apis.io/tari/grpc/_index.yml
  title: gRPC service index
  type: Protobuf
  url: grpc/_index.yml
- group: build
  href: https://artifacts.apis.io/tari/packages/tari-packages.yml
  title: ''
  type: Packages
  url: packages/tari-packages.yml
- group: build
  href: https://artifacts.apis.io/tari/packages/tari-packages.yml
  title: ''
  type: SDKs
  url: packages/tari-packages.yml
- group: build
  href: https://artifacts.apis.io/tari/cli/tari-cli.yml
  title: ''
  type: CLI
  url: cli/tari-cli.yml
- group: agent
  href: https://artifacts.apis.io/tari/mcp/tari-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tari-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tari/llms/tari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tari-llms.txt
- group: design
  href: https://artifacts.apis.io/tari/conformance/tari-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tari-conformance.yml
- group: design
  href: https://artifacts.apis.io/tari/conventions/tari-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tari-conventions.yml
- group: design
  href: https://artifacts.apis.io/tari/lifecycle/tari-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tari-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/tari/security/tari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tari-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tari/well-known/tari-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tari-well-known.yml
created: '2026-07-17'
description: 'Tari is an open-source, proof-of-work blockchain protocol designed to be private by default (confidential transactions) and accessible to everyday users. Its Tari Universe application lets people mine XTM tokens by contributing compute, and the protocol has grown to hundreds of thousands of active miners. For developers, exchanges, and dApp builders, Tari exposes self-hosted Base Node and Wallet interfaces over gRPC (proto3, package tari.rpc): the Base Node service queries headers, blocks, mempool, network constants, block templates for miners, and PayRef payment-reference lookups, while the Wallet service handles balances, transfers, fee estimation, one-sided and atomic-swap transactions, transaction history, and a live transaction-event stream. A Layer-2 (Ootle) adds smart-contract templates via the tari-cli. Official TypeScript SDKs (tari.js, typescript-bindings, wallet JSON-RPC client) and Rust crates support integration. Tari is backed by Canaan Partners, Multicoin Capital,
  Pantera Capital, and Trinity Ventures.'
image: https://tari.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Tari
nav: Providers
network: true
overview: 'Tari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Cryptocurrency, Protocol, and gRPC.


  Tari''s developer surface includes documentation, getting-started guide, engineering blog, changelog, CLI, and 13 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 19.5
      score: 8.3
      weight: 0.15
    base: 27.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.56
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 25.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tari/tari-2026-09-02T162544.png
security:
- kind: domain-security
  name: Tari Domain Security
  slug: tari-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tari
tags:
- Company
- Blockchain
- Cryptocurrency
- Protocol
- gRPC
- Wallets
- Mining
- Privacy
- Web3
website: https://tari.com
---
