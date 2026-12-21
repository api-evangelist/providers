---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Arbitrum Agentic Access
  operation_count: 1
  slug: arbitrum-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Public Ethereum JSON-RPC endpoint for Arbitrum One mainnet (chain ID 42161), the flagship optimistic rollup secured directly by Ethereum L1. Supports standard eth_* methods plus Arbitrum-specific prec
  name: Arbitrum One JSON-RPC
  slug: one-rpc
- description: Public Ethereum JSON-RPC endpoint for Arbitrum Nova (chain ID 42170), an AnyTrust chain with a Data Availability Committee for high-throughput, low-cost transactions suited to gaming and social apps.
  name: Arbitrum Nova JSON-RPC
  slug: nova-rpc
- description: Public Ethereum JSON-RPC endpoint for the Arbitrum Sepolia testnet (chain ID 421614).
  name: Arbitrum Sepolia JSON-RPC
  slug: sepolia-rpc
- description: Canonical cross-chain bridge for transferring ETH and ERC-20 tokens between Ethereum L1, Arbitrum One, Arbitrum Nova, and connected Orbit chains. Bridge operations and underlying token-bridge contract
  name: Arbitrum Bridge
  slug: bridge
- description: Official TypeScript SDK (@arbitrum/sdk) for cross-chain interactions — building L1-to-L2 and L2-to-L1 messages, deposit and withdrawal flows, retryable tickets, and gas estimation for Arbitrum chains.
  name: Arbitrum SDK
  slug: sdk
- description: Stylus lets developers write EVM-compatible smart contracts in Rust, C, and C++ that compile to WASM and run alongside Solidity contracts. The Rust SDK provides storage primitives, host I/O, and macro
  name: Stylus SDK (Rust)
  slug: stylus-sdk
- description: Open-source Nitro node implementation that runs Arbitrum One, Nova, and Orbit chains. Includes the sequencer, batch poster, validator, and a fork of go- ethereum patched for Arbitrum's execution layer
  name: Arbitrum Nitro
  slug: nitro
- description: TypeScript SDK and tooling for deploying and operating Orbit chains — custom Arbitrum L2 / L3 chains that settle to Arbitrum One, Nova, or other Orbit chains.
  name: Arbitrum Orbit SDK
  slug: orbit-sdk
- description: Etherscan-family block explorer for Arbitrum One, Nova, and Sepolia with a public REST API for contracts, transactions, and addresses.
  name: Arbiscan Block Explorer
  slug: arbiscan-explorer
- baseURL: https://arb1.arbitrum.io/rpc
  baseurl_source: declared
  description: Ethereum-compatible JSON-RPC 2.0 endpoint
  name: Arbitrum JSON-RPC API
  slug: arbitrum-json-rpc-api
artifact_total: 19
asyncapis:
- description: 'AsyncAPI description of the WebSocket surface that Arbitrum exposes from publicly documented endpoints. ## Important scope notes (from Arbitrum docs) Arbitrum''s public RPC endpoints — `arb1.arbitrum.i'
  name: Arbitrum Public WebSocket APIs
  slug: arbitrum-asyncapi
collections:
- collection_type: open
  name: Arbitrum JSON-RPC API
  slug: open-arbitrum-json-rpc-api
- collection_type: open
  name: Arbitrum JSON-RPC API
  slug: open-arbitrum
common:
- group: commercial
  href: https://artifacts.apis.io/arbitrum/plans/arbitrum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arbitrum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arbitrum/rate-limits/arbitrum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arbitrum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arbitrum/finops/arbitrum-finops.yml
  title: ''
  type: FinOps
  url: finops/arbitrum-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/OffchainLabs/token-bridge-contracts/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/OffchainLabs/token-bridge-contracts/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/OffchainLabs/token-bridge-contracts/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/arbitrum/agentic-access/arbitrum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arbitrum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arbitrum/security/arbitrum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arbitrum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arbitrum.io
- group: other
  title: ''
  type: Foundation
  url: https://arbitrum.foundation
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arbitrum.io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/OffchainLabs
- group: start
  title: ''
  type: Portal
  url: https://portal.arbitrum.io
- group: other
  title: ''
  type: Bridge
  url: https://bridge.arbitrum.io
- group: operate
  title: ''
  type: Status
  url: https://status.arbitrum.io
- group: company
  title: ''
  type: Twitter
  url: https://x.com/arbitrum
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/arbitrum
- group: company
  title: ''
  type: Blog
  url: https://medium.com/offchainlabs
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.arbitrum.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/arbitrum/terms/arbitrum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arbitrum-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/arbitrum/data-license/arbitrum-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arbitrum-data-license.yml
coverage:
  checked: '2026-12-19'
  detail: Developer docs at https://developer.arbitrum.io return 404 for /openapi.json, providing no machine‑readable spec.
  evidence:
  - status: 404
    url: https://developer.arbitrum.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: Arbitrum is the Ethereum Layer 2 rollup ecosystem from Offchain Labs. It includes Arbitrum One (general-purpose rollup secured by Ethereum), Arbitrum Nova (AnyTrust chain for high-throughput, low-cost apps), Arbitrum Sepolia (testnet), and Arbitrum Orbit (settlement framework for custom L2 / L3 chains). Developers interact via standard Ethereum JSON-RPC, the Stylus SDK for Rust / C / C++ smart contracts, the Arbitrum SDK for cross-chain messaging and bridging, and the Arbitrum Bridge for canonical asset transfer between Ethereum and Arbitrum chains.
finops:
- has_sources: false
  method: generated
  name: Arbitrum Finops
  primary_unit: ''
  service_category: API
  slug: arbitrum-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arbitrum.png
layout: provider
modified: '2026-05-29'
name: Arbitrum
nav: Providers
network: true
overview: 'Arbitrum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including One JSON-RPC, Nova JSON-RPC, Sepolia JSON-RPC, and 7 more. Tagged areas include Layer 2, Ethereum, Rollup, JSON-RPC, and Stylus.


  The Arbitrum catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Arbitrum''s developer surface includes documentation, GitHub presence, developer portal, status page, engineering blog, and 16 more developer resources.'
plans:
- name: Arbitrum Plans Pricing
  plan_count: 1
  slug: arbitrum-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Arbitrum Rate Limits
  slug: arbitrum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Arbitrum — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: arbitrum-asyncapi-spectral-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: base
      contribution: -0.93
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.88
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 57.5
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 25.0
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arbitrum/arbitrum-2026-06-20T172358.png
security:
- kind: domain-security
  name: Arbitrum Domain Security
  slug: arbitrum-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: arbitrum
tags:
- Layer 2
- Ethereum
- Rollup
- JSON-RPC
- Stylus
- Nitro
- Orbit
- Bridge
- Arbitrum
- Real-Time
website: https://arbitrum.io
---
