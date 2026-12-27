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
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ethereum-compatible JSON-RPC API for Quai Network in the `quai_` namespace. Query balances, code, storage and proofs; read blocks, headers and uncles; look up and send transactions (Protobuf-encoded);
  name: Quai Network JSON-RPC API
  slug: quai-network-json-rpc-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.qu.ai/feed.xml
- group: company
  title: ''
  type: Website
  url: https://qu.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.qu.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qu.ai/build/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.qu.ai/build/playground/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qu.ai/build/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dominant-strategies
- group: company
  title: ''
  type: Blog
  url: https://quainetwork.com/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/ngw88VXXnV
- group: other
  title: ''
  type: Grants
  url: https://docs.qu.ai/build/grants
- group: build
  title: ''
  type: Postman
  url: https://docs.qu.ai/build/apis/postman/setup
- group: agent
  href: https://artifacts.apis.io/quai-network/llms/quai-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quai-network-llms.txt
- group: build
  href: https://artifacts.apis.io/quai-network/packages/quai-network-packages.yml
  title: ''
  type: Packages
  url: packages/quai-network-packages.yml
- group: build
  href: https://artifacts.apis.io/quai-network/packages/quai-network-packages.yml
  title: ''
  type: SDKs
  url: packages/quai-network-packages.yml
- group: build
  href: https://artifacts.apis.io/quai-network/cli/quai-network-cli.yml
  title: ''
  type: CLI
  url: cli/quai-network-cli.yml
- group: auth
  href: https://artifacts.apis.io/quai-network/authentication/quai-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quai-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/quai-network/conventions/quai-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quai-network-conventions.yml
- group: design
  href: https://artifacts.apis.io/quai-network/errors/quai-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quai-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quai-network/lifecycle/quai-network-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quai-network-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/quai-network/conformance/quai-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quai-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quai-network/mcp/quai-network-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/quai-network-mcp.yml
- group: operate
  href: https://artifacts.apis.io/quai-network/changelog/quai-network-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quai-network-changelog.yml
- group: auth
  href: https://artifacts.apis.io/quai-network/security/quai-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quai-network-domain-security.yml
created: '2026-07-17'
description: 'Quai Network is a sharded, EVM-compatible proof-of-work Layer-1 blockchain built by Dominant Strategies, featuring two native assets: QUAI, a smart-contract account-model asset, and Qi, a UTXO-model privacy asset. Quai uses Proof-of-Entropy-Minima (PoEM) consensus with merged mining across a hierarchical structure of Prime, Region, and Zone chains braided into one network. For developers, Quai exposes an Ethereum-compatible JSON-RPC API in the `quai_` namespace (plus a GraphQL endpoint and Postman collection), the Quais SDK (a fork of Ethers v6) for JavaScript/TypeScript dApps and wallets, and the go-quai node/CLI for running nodes and miners. The canonical active zone is Cyprus-1 (chainId 9 on mainnet, 15000 on the Orchard testnet).'
image: https://avatars.githubusercontent.com/u/54382906?v=4
layout: provider
modified: '2026-10-06'
name: Quai Network
nav: Providers
network: true
overview: 'Quai Network is listed with 1 API on the [APIs.io](https://apis.io/) network: JSON-RPC API. Tagged areas include Company, Layer 1, Blockchain, Cryptocurrency, and Web3.


  Quai Network''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, authentication, and 16 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 25.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 74.4
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 24.6
  provenance:
    conformance: derived
    mcp: derived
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
screenshot: https://apis.io/screenshots/quai-network/quai-network-2026-09-02T152556.png
security:
- kind: authentication
  name: Quai Network Authentication
  slug: quai-network-authentication
  summary_line: none · 2 schemes
- kind: domain-security
  name: Quai Network Domain Security
  slug: quai-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quai-network
tags:
- Company
- Layer 1
- Blockchain
- Cryptocurrency
- Web3
- Smart Contracts
- EVM
- JSON-RPC
- Proof of Work
- Developer Tools
website: https://qu.ai
---
