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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Public Ethereum JSON-RPC endpoint for Arbitrum One (chain ID 42161), the flagship Arbitrum Layer 2 rollup. Supports the standard Ethereum JSON-RPC method set plus Arbitrum-specific precompiles and the
  name: Arbitrum One JSON-RPC
  slug: arbitrum-one-json-rpc
- description: Public Ethereum JSON-RPC endpoint for Arbitrum Nova (chain ID 42170), the AnyTrust chain optimized for low-cost, high-throughput applications.
  name: Arbitrum Nova JSON-RPC
  slug: arbitrum-nova-json-rpc
- description: Public Ethereum JSON-RPC endpoint for the Arbitrum Sepolia testnet (chain ID 421614) for development and testing.
  name: Arbitrum Sepolia JSON-RPC
  slug: arbitrum-sepolia-json-rpc
artifact_total: 4
common:
- group: operate
  title: ''
  type: Support
  url: https://offchain.io/contact
- group: company
  title: ''
  type: Website
  url: https://offchain.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arbitrum.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.arbitrum.io/welcome/arbitrum-gentle-introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.arbitrum.io/build-decentralized-apps/reference/rpc-methods
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arbitrum.io/build-decentralized-apps/quickstart-solidity-remix
- group: company
  title: ''
  type: Blog
  url: https://offchain.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OffchainLabs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://offchain.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://offchain.io/privacy
- group: agent
  href: https://artifacts.apis.io/offchain-labs/llms/offchain-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offchain-labs-llms.txt
- group: build
  href: https://artifacts.apis.io/offchain-labs/packages/offchain-labs-packages.yml
  title: ''
  type: Packages
  url: packages/offchain-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/offchain-labs/packages/offchain-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/offchain-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/offchain-labs/cli/offchain-labs-cli.yml
  title: ''
  type: CLI
  url: cli/offchain-labs-cli.yml
- group: auth
  href: https://artifacts.apis.io/offchain-labs/security/offchain-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offchain-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/offchain-labs/terms/offchain-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/offchain-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/offchain-labs/privacy/offchain-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/offchain-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/offchain-labs/eligibility/offchain-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/offchain-labs-eligibility.yml
created: '2026-07-17'
description: Offchain Labs (now operating as "Offchain") is the research-and-engineering company behind Arbitrum, one of the leading Ethereum Layer 2 scaling ecosystems, and Prysm, an Ethereum consensus client that powers a large share of the network. Its technology stack includes Arbitrum Nitro (the rollup node software), Arbitrum Stylus (a framework for writing smart contracts in Rust, C, and C++ compiled to WebAssembly), the Arbitrum Orbit / Arbitrum chains SDK for launching app-specific chains, and BoLD for permissionless dispute resolution. For developers the surface is Ethereum JSON-RPC endpoints for Arbitrum One, Nova, and Sepolia, plus first-party TypeScript, Rust, Go, and Solidity SDKs, the cargo-stylus CLI, and extensive documentation at docs.arbitrum.io.
image: https://offchain.io/favicon.ico
layout: provider
modified: '2026-07-20'
name: Offchain Labs
nav: Providers
network: true
overview: 'Offchain Labs is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Ethereum, Layer 2, and Arbitrum.


  Offchain Labs'' developer surface includes support, documentation, API reference, getting-started guide, engineering blog, CLI, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 26.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.13
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 25.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/offchain-labs/offchain-labs-2026-08-07T190016.png
security:
- kind: domain-security
  name: Offchain Labs Domain Security
  slug: offchain-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: offchain-labs
tags:
- Company
- Blockchain
- Ethereum
- Layer 2
- Arbitrum
- Scaling
- Rollup
- Smart Contracts
- Web3
- JSON-RPC
- Infrastructure
website: https://offchain.io
---
