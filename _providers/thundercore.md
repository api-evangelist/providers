---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Ethereum-compatible JSON-RPC 2.0 API for the ThunderCore mainnet (chain ID 108, TT gas token). Supports the standard eth_/net_/web3_ method surface over HTTPS, with WebSocket endpoints for subscriptio
  name: ThunderCore Mainnet JSON-RPC API
  slug: thundercore-mainnet-json-rpc-api
- description: Ethereum-compatible JSON-RPC 2.0 API for the ThunderCore testnet (chain ID 18, TST gas token), with a faucet that dispenses TST every 86400 seconds for testing DApps without risking real assets.
  name: ThunderCore Testnet JSON-RPC API
  slug: thundercore-testnet-json-rpc-api
- description: Etherscan-compatible REST API (?module=&action=) and ETH RPC API exposed by the BlockScout block explorer for the ThunderCore mainnet — accounts, transactions, token balances, contract verification, a
  name: ThunderCore Explorer API (BlockScout)
  slug: thundercore-explorer-api-blockscout
- description: GraphQL query surface over official ThunderCore subgraphs (TTSwap DEX and TT Mining) served from ThunderCore's Graph node; third-party subgraph deployment is available on request via support@thunderco
  name: ThunderCore Subgraph GraphQL API
  slug: thundercore-subgraph-graphql-api
artifact_total: 8
asyncapis:
- description: GENERATED (not provider-published) AsyncAPI description of ThunderCore's documented WebSocket endpoints. ThunderCore publishes WebSocket URLs for mainnet and testnet and recommends WebSockets for havi
  name: ThunderCore WebSocket JSON-RPC event surface
  slug: thundercore-ws-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/thundercore/security/thundercore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thundercore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thundercore.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.developers.thundercore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developers.thundercore.com/
- group: docs
  title: ''
  type: APIReference
  url: https://explorer-mainnet.thundercore.com/eth-rpc-api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.developers.thundercore.com/deploying-on-thundercore
- group: operate
  title: ''
  type: Support
  url: https://help.thundercore.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://news.thundercore.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thundercore
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thundercore.com/documents/tc.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thundercore.com/privacy
- group: build
  title: Ethereum JSON-RPC collection (referenced as the JSON-RPC method reference by the ThunderCore docs)
  type: Postman
  url: https://documenter.getpostman.com/view/4117254/ethereum-json-rpc/RVu7CT5J?version=latest
- group: other
  title: ''
  type: Whitepaper
  url: https://docs.thundercore.com/thunder-whitepaper.pdf
- group: build
  href: https://artifacts.apis.io/thundercore/packages/thundercore-packages.yml
  title: ''
  type: Packages
  url: packages/thundercore-packages.yml
- group: build
  href: https://artifacts.apis.io/thundercore/packages/thundercore-packages.yml
  title: ''
  type: SDKs
  url: packages/thundercore-packages.yml
- group: agent
  href: https://artifacts.apis.io/thundercore/mcp/thundercore-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/thundercore-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thundercore/llms/thundercore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thundercore-llms.txt
- group: design
  href: https://artifacts.apis.io/thundercore/conformance/thundercore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thundercore-conformance.yml
- group: design
  href: https://artifacts.apis.io/thundercore/errors/thundercore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thundercore-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thundercore/lifecycle/thundercore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thundercore-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/thundercore/authentication/thundercore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thundercore-authentication.yml
- group: start
  href: https://artifacts.apis.io/thundercore/sandbox/thundercore-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/thundercore-sandbox.yml
- group: design
  href: https://artifacts.apis.io/thundercore/conventions/thundercore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thundercore-conventions.yml
- group: docs
  href: https://artifacts.apis.io/thundercore/asyncapi/thundercore-ws-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/thundercore-ws-asyncapi.yml
- group: operate
  href: https://artifacts.apis.io/thundercore/rate-limits/thundercore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thundercore-rate-limits.yml
created: '2026-07-17'
description: ThunderCore is an EVM-compatible layer-1 public blockchain with roughly one-second block times and single-block finality, using TT as its native gas token (chain ID 108). Its external protocol is Ethereum-compatible, so standard Ethereum JSON-RPC methods, wallets, and Solidity toolchains (Hardhat, Foundry, Truffle, Remix) work against the public RPC and WebSocket endpoints, alongside a BlockScout explorer API, official subgraphs on The Graph, a cross-chain bridge, and a public testnet with a faucet. Backed by Pantera Capital.
image: https://www.thundercore.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: ThunderCore
nav: Providers
network: true
overview: 'ThunderCore is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, EVM, and JSON-RPC.


  The ThunderCore catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  ThunderCore''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 18 more developer resources.'
random_paper: 27
rate_limits:
- limit_count: 4
  name: ThunderCore Rate Limits
  slug: thundercore-rate-limits
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    base: 37.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 74.4
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 37.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thundercore/thundercore-2026-08-17T082355.png
security:
- kind: authentication
  name: ThunderCore Authentication
  slug: thundercore-authentication
  summary_line: none/cryptographic-signature · 3 schemes
- kind: domain-security
  name: ThunderCore Domain Security
  slug: thundercore-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: thundercore
tags:
- Company
- Cryptocurrency
- Blockchain
- EVM
- JSON-RPC
- Web3
- Layer 1
- Real-Time
website: https://www.thundercore.com/
---
