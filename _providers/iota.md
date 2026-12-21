---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 94
  human_in_the_loop: 1
  name: IOTA Agentic Access
  operation_count: 138
  slug: iota-agentic-access
  summary_line: 138 operations · 94 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'GraphQL RPC interface for the IOTA blockchain, providing an alternative to the JSON-RPC API. Supports querying transaction blocks, objects, checkpoints, events, and on-chain state using GraphQL query '
  name: IOTA GraphQL API
  slug: iota-graphql-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: The auth API from IOTA — 2 operation(s) for auth.
  name: IOTA Auth API
  slug: iota-auth-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: The chains API from IOTA — 18 operation(s) for chains.
  name: IOTA Chains API
  slug: iota-chains-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: 'Coin and balance queries: balances, coins list, metadata, supply'
  name: IOTA Coin Query API
  slug: iota-coin-query-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: The corecontracts API from IOTA — 18 operation(s) for corecontracts.
  name: IOTA Corecontracts API
  slug: iota-corecontracts-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: Indexer-exclusive methods for advanced queries, events, dynamic fields, IOTA Names
  name: IOTA Extended API
  slug: iota-extended-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: Governance, staking, validator, epoch, and system state queries
  name: IOTA Governance API
  slug: iota-governance-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: The Health API from IOTA — 1 operation(s) for health.
  name: IOTA Health API
  slug: iota-health-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: The metrics API from IOTA — 3 operation(s) for metrics.
  name: IOTA Metrics API
  slug: iota-metrics-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: 'Move smart contract introspection: modules, functions, structs'
  name: IOTA Move Utils API
  slug: iota-move-utils-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: The node API from IOTA — 11 operation(s) for node.
  name: IOTA Node API
  slug: iota-node-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: 'Core read operations: objects, checkpoints, transactions, events, protocol config'
  name: IOTA Read API
  slug: iota-read-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: The requests API from IOTA — 1 operation(s) for requests.
  name: IOTA Requests API
  slug: iota-requests-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: Build unsigned transactions for transfers, staking, Move calls (unsafe_ prefix)
  name: IOTA Transaction Builder API
  slug: iota-transaction-builder-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: The users API from IOTA — 4 operation(s) for users.
  name: IOTA Users API
  slug: iota-users-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: Transaction execution, dry run, and dev inspection
  name: IOTA Write API
  slug: iota-write-api
- baseURL: https://api.mainnet.iota.cafe:443
  baseurl_source: declared
  description: The Ws API from IOTA — 1 operation(s) for ws.
  name: IOTA Ws API
  slug: iota-ws-api
artifact_total: 59
collections:
- collection_type: open
  name: Wasp auth API
  slug: open-iota-auth-api
- collection_type: open
  name: Wasp auth chains API
  slug: open-iota-chains-api
- collection_type: open
  name: Wasp auth Coin Query API
  slug: open-iota-coin-query-api
- collection_type: open
  name: Wasp auth corecontracts API
  slug: open-iota-corecontracts-api
- collection_type: open
  name: Wasp auth Extended API
  slug: open-iota-extended-api
- collection_type: open
  name: Wasp auth Governance API
  slug: open-iota-governance-api
- collection_type: open
  name: Wasp auth Health API
  slug: open-iota-health-api
- collection_type: open
  name: Wasp auth metrics API
  slug: open-iota-metrics-api
- collection_type: open
  name: Wasp auth Move Utils API
  slug: open-iota-move-utils-api
- collection_type: open
  name: Wasp auth node API
  slug: open-iota-node-api
- collection_type: open
  name: IOTA JSON-RPC
  slug: open-iota-openrpc
- collection_type: open
  name: Wasp auth Read API
  slug: open-iota-read-api
- collection_type: open
  name: Wasp auth requests API
  slug: open-iota-requests-api
- collection_type: open
  name: Wasp auth Transaction Builder API
  slug: open-iota-transaction-builder-api
- collection_type: open
  name: Wasp auth users API
  slug: open-iota-users-api
- collection_type: open
  name: Wasp auth Write API
  slug: open-iota-write-api
- collection_type: open
  name: Wasp auth Ws API
  slug: open-iota-ws-api
common:
- group: other
  href: https://artifacts.apis.io/iota/capabilities/iota-capability-edges.yml
  title: IOTA Business Capability Map
  type: CapabilityMap
  url: capabilities/iota-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/iotaledger/iota/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/iotaledger/iota/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/iotaledger/iota/blob/develop/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/iotaledger/iota/blob/develop/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/iotaledger/iota/blob/develop/LICENSE
- group: agent
  href: https://artifacts.apis.io/iota/agentic-access/iota-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iota-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/iota/security/iota-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iota-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/iota/authentication/iota-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iota-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.iota.org/
- group: start
  title: ''
  type: Portal
  url: https://docs.iota.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iota.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.iota.org/developer/getting-started
- group: docs
  title: IOTA JSON-RPC API Reference
  type: APIReference
  url: https://docs.iota.org/iota-api-ref
- group: auth
  title: Public endpoints require no API key; load balanced and rate limited
  type: Authentication
  url: https://docs.iota.org/developer/network-overview
- group: build
  title: IOTA TypeScript SDK
  type: SDKs
  url: https://docs.iota.org/developer/ts-sdk/
- group: build
  title: IOTA Rust SDK
  type: SDKs
  url: https://github.com/iotaledger/iota/tree/develop/crates/iota-sdk
- group: build
  title: IOTA GraphQL RPC
  type: SDKs
  url: https://docs.iota.org/developer/references/iota-api
- group: build
  title: IOTA CLI
  type: CLI
  url: https://docs.iota.org/developer/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iotaledger
- group: build
  title: IOTA Core Repository
  type: GitHubRepository
  url: https://github.com/iotaledger/iota
- group: other
  title: IOTA Explorer (Mainnet)
  type: Explorer
  url: https://explorer.iota.org/
- group: other
  title: IOTA Testnet Faucet
  type: Faucet
  url: https://faucet.testnet.iota.cafe
- group: company
  title: ''
  type: Blog
  url: https://blog.iota.org/
- group: other
  title: IOTA Network Overview (Mainnet, Testnet, Devnet)
  type: NetworkOverview
  url: https://docs.iota.org/developer/network-overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iota.org/privacy-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iota.org/privacy-policy
- group: operate
  href: https://artifacts.apis.io/iota/rate-limits/iota-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iota-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/iota/plans/iota-plans.yml
  title: ''
  type: Plans
  url: plans/iota-plans.yml
- group: commercial
  href: https://artifacts.apis.io/iota/finops/iota-finops.yml
  title: ''
  type: FinOps
  url: finops/iota-finops.yml
- group: docs
  href: https://artifacts.apis.io/iota/openapi/_original/iota-jsonrpc-openapi.json
  title: IOTA JSON-RPC OpenAPI 3.0 (75 methods, derived from OpenRPC)
  type: OpenAPI
  url: openapi/_original/iota-jsonrpc-openapi.json
- group: docs
  href: https://artifacts.apis.io/iota/openapi/_original/iota-evm-wasp-openapi.yaml
  title: IOTA EVM WASP Node REST API OpenAPI 3.0 (59 paths)
  type: OpenAPI
  url: openapi/_original/iota-evm-wasp-openapi.yaml
- group: other
  href: https://artifacts.apis.io/iota/openapi/iota-openrpc.json
  title: IOTA JSON-RPC OpenRPC Specification (source)
  type: OpenRPC
  url: openapi/iota-openrpc.json
- group: design
  href: https://artifacts.apis.io/iota/json-ld/iota-context.jsonld
  title: IOTA JSON-LD Context
  type: JSONLDContext
  url: json-ld/iota-context.jsonld
- group: docs
  href: https://artifacts.apis.io/iota/graphql/iota-graphql.md
  title: IOTA GraphQL RPC Schema and Docs
  type: GraphQL
  url: graphql/iota-graphql.md
- group: commercial
  href: https://artifacts.apis.io/iota/terms/iota-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iota-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iota/privacy/iota-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iota-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/iota/data-license/iota-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iota-data-license.yml
created: '2026-06-14'
description: IOTA is an open-source distributed ledger technology built to bring real-world applications on-chain. It is the first internet-scale programmable blockchain platform powered by the Move programming language with horizontal scaling, feeless transactions, and a unique parallel transaction processing model. IOTA exposes a JSON-RPC 2.0 API over HTTP and a GraphQL RPC for querying objects, checkpoints, transactions, coins, events, and on-chain state on Mainnet, Testnet, and Devnet networks. The platform targets trade and supply chains, decentralized finance, digital identity, real-world asset tokenization, and product lifecycle management.
features:
- description: Standard JSON-RPC 2.0 protocol over HTTP POST to IOTA full nodes and indexers
  name: JSON-RPC 2.0 over HTTP
- description: GraphQL interface as an alternative to JSON-RPC for flexible on-chain data queries
  name: GraphQL RPC
- description: Mainnet (production), Testnet (testing), and Devnet (development) environments with faucets
  name: Three Network Environments
- description: Asset-oriented Move programming language for type-safe, resource-oriented smart contracts
  name: Move Smart Contracts
- description: Ethereum-compatible EVM Layer 2 chain enabling Solidity contract deployment and tooling reuse
  name: EVM Layer 2
- description: Public endpoints are open and require no API key for development and testing use
  name: No Authentication Required
- description: All list endpoints support cursor-based pagination for efficient data traversal
  name: Cursor-based Pagination
- description: Binary Canonical Serialization (BCS) support alongside JSON for efficient data transfer
  name: BCS Binary Encoding
finops:
- has_sources: true
  method: generated
  name: IOTA Finops
  primary_unit: transaction / request
  service_category: Blockchain Infrastructure
  slug: iota-finops
  template: false
graphqls:
- description: The IOTA GraphQL RPC provides a flexible, typed interface for querying on-chain state on the IOTA blockchain. It serves as an alternative to the JSON-RPC 2.0 API and is served by the IOTA indexer. The
  name: IOTA GraphQL API
  slug: iota-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iota.png
jsonld:
- class_count: 1
  name: Iota Context
  property_count: 30
  slug: iota-context
layout: provider
modified: '2026-06-14'
name: IOTA
nav: Providers
network: true
overview: 'IOTA publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Auth API, Chains API, Coin Query API, and 14 more. Tagged areas include Blockchain, Distributed Ledger, Web3, DeFi, and Cryptocurrency.


  The IOTA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IOTA''s developer surface includes authentication, developer portal, documentation, getting-started guide, API reference, CLI, engineering blog, and 31 more developer resources.'
plans:
- name: IOTA Plans
  plan_count: 3
  slug: iota-plans
random_paper: 29
rate_limits:
- limit_count: 4
  name: IOTA Rate Limits
  slug: iota-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: IOTA API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 7
  slug: iota-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: base
      contribution: 3.82
      facet: open_source
      score: 86.5
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.05
  coverage:
    artifact_dirs: 26
    catalog_earned: 58.5
    catalog_earned_first_party: 0.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 58.9
    developer_ergonomics: 76.7
    discoverability: 73.2
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 86.5
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 43.8
      derived: 0
      marker_coverage: 0.0
      total: 16
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/iota/iota-2026-06-20T183535.png
security:
- kind: authentication
  name: IOTA Authentication
  slug: iota-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IOTA Domain Security
  slug: iota-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: iota
tags:
- Blockchain
- Distributed Ledger
- Web3
- DeFi
- Cryptocurrency
- Move
- Tangle
use_cases:
- description: Query coin balances, object states, and submit transactions for decentralized finance apps on IOTA
  name: DeFi Application Backend
- description: Track real-world assets and product lifecycle data on the IOTA distributed ledger
  name: Supply Chain Traceability
- description: Manage decentralized identifiers (DIDs) and verifiable credentials on-chain
  name: Digital Identity
- description: Tokenize and manage traditional financial assets bridged to IOTA using Move smart contracts
  name: Real-World Asset Tokenization
- description: Query checkpoints, transaction blocks, and events for real-time analytics and data pipelines
  name: Blockchain Analytics
- description: Check coin balances, fetch transaction history, build and submit signed transactions
  name: Wallet Development
- description: Introspect Move modules, deploy packages, and interact with on-chain programs via Move Utils
  name: Smart Contract Development
- description: Deploy existing Solidity smart contracts on IOTA EVM Layer 2 using standard Ethereum tooling
  name: EVM dApp Migration
website: https://www.iota.org/
---
