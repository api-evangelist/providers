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
  - '{''url'': ''https://www.smartwallet.dev'', ''status'': 308, ''note'': ''declared website redirects to https://www.base.org/ — a different registrable domain (smartwallet.dev -> base.org), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Base Agentic Access
  operation_count: 1
  slug: base-l2-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Standard Ethereum JSON-RPC endpoint for Base Mainnet (chain ID 8453). Supports eth_*, net_*, web3_*, and Optimism-specific extensions for fee estimation and L1 messaging. The public endpoint is rate-l
  name: Base Mainnet JSON-RPC
  slug: mainnet-rpc
- description: Public JSON-RPC endpoint for the Base Sepolia testnet (chain ID 84532) used for development, contract deployment, and integration testing.
  name: Base Sepolia JSON-RPC
  slug: sepolia-rpc
- description: Pre-confirmation JSON-RPC endpoint exposing Flashblocks — sub-block streams of ordered transactions that allow apps to react to pending state with sub-second latency.
  name: Base Flashblocks RPC
  slug: flashblocks-rpc
- description: Canonical cross-chain bridge between Ethereum L1 and Base L2 for depositing and withdrawing ETH and ERC-20 tokens, secured by the OP Stack bridge contracts.
  name: Base Bridge
  slug: bridge
- description: Cross-chain bridge enabling asset transfers between Base and Solana, integrated into the Base ecosystem app surface.
  name: Base / Solana Bridge
  slug: solana-bridge
- description: Base Account (formerly Coinbase Smart Wallet) is an ERC-4337 smart contract wallet with passkey sign-in, sub-accounts, session keys, sponsored transactions via paymaster, and SDK + React component int
  name: Base Account / Smart Wallet
  slug: account
- description: React component library and TypeScript SDK (@coinbase/onchainkit) for building onchain apps on Base — wallet, identity, transaction, swap, checkout, fund, and NFT components with built-in Smart Wallet
  name: OnchainKit
  slug: onchainkit
- description: Etherscan-family block explorer for Base Mainnet and Sepolia with a public contract / transaction / address API.
  name: BaseScan Block Explorer
  slug: basescan-explorer
- description: Blockscout-powered open-source block explorer for Base with REST and GraphQL APIs.
  name: Base Blockscout Block Explorer
  slug: blockscout-explorer
- baseURL: https://mainnet.base.org
  baseurl_source: declared
  description: Ethereum JSON-RPC 2.0 endpoint
  name: Base JSON-RPC API
  slug: base-l2-json-rpc-api
artifact_total: 19
collections:
- collection_type: open
  name: Base JSON-RPC API
  slug: open-base-l2-json-rpc-api
- collection_type: open
  name: Base JSON-RPC API
  slug: open-base-l2
common:
- group: commercial
  href: https://artifacts.apis.io/base-l2/plans/base-l2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/base-l2-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/base-l2/rate-limits/base-l2-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/base-l2-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/base-l2/finops/base-l2-finops.yml
  title: ''
  type: FinOps
  url: finops/base-l2-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/coinbase/onchainkit/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/coinbase/onchainkit/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/coinbase/onchainkit/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/base-l2/agentic-access/base-l2-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/base-l2-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/base-l2/security/base-l2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/base-l2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.base.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.base.org
- group: build
  title: ''
  type: GitHub
  url: https://github.com/base-org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/base
- group: operate
  title: ''
  type: Status
  url: https://status.base.org
- group: other
  title: ''
  type: Bridge
  url: https://bridge.base.org
- group: other
  title: ''
  type: Ecosystem
  url: https://www.base.org/ecosystem
- group: company
  title: ''
  type: Twitter
  url: https://x.com/base
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/buildonbase
- group: company
  title: ''
  type: Blog
  url: https://base.mirror.xyz
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.base.org/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/base/skills
created: '2026-05-23'
description: Base is Coinbase's Ethereum Layer 2 network built on the OP Stack and part of the Optimism Superchain. It exposes a standard Ethereum JSON-RPC interface for smart contracts and dApps, plus higher-level developer surfaces including Base Account (Smart Wallet, Sub Accounts, passkeys, paymaster-sponsored transactions), OnchainKit React components, Mini Apps, the canonical Bridge to Ethereum, and a Solana cross- chain bridge. Block exploration is available through BaseScan and Blockscout.
finops:
- has_sources: false
  method: generated
  name: Base Finops
  primary_unit: ''
  service_category: API
  slug: base-l2-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/base-l2.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.base.org over HTTP; 3 tools listed.
  name: Base MCP Server
  slug: base-l2
modified: '2026-05-23'
name: Base
nav: Providers
network: true
overview: 'Base publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including JSON-RPC API, and 9 more. Tagged areas include Layer 2, Ethereum, OP Stack, Superchain, and JSON-RPC.


  The Base catalog on APIs.io includes 1 Spectral governance ruleset.


  Base''s developer surface includes documentation, GitHub presence, status page, engineering blog, and 16 more developer resources.'
plans:
- name: Base Plans Pricing
  plan_count: 1
  slug: base-l2-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Base Rate Limits
  slug: base-l2-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Base API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: base-l2-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    - against: base
      contribution: -0.61
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.35
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 56.0
    developer_ergonomics: 20.2
    discoverability: 75.0
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 25.0
  previous_composite: 27.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/base-l2/base-l2-2026-06-20T173043.png
security:
- kind: domain-security
  name: Base Domain Security
  slug: base-l2-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: base-l2
tags:
- Layer 2
- Ethereum
- OP Stack
- Superchain
- JSON-RPC
- Smart Wallet
- Bridge
- Base
website: https://www.base.org
---
