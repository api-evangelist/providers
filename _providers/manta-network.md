---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: EVM-compatible Ethereum JSON-RPC endpoint for the Manta Pacific Layer-2 rollup (chain ID 169, currency ETH). Serves standard eth_* JSON-RPC methods; a WebSocket endpoint and public block explorers are
  name: Manta Pacific (EVM JSON-RPC)
  slug: manta-pacific-evm-json-rpc
- description: Substrate/Polkadot parachain JSON-RPC endpoint (WebSocket) for Manta Atlantic (Polkadot Para ID 2104, native token MANTA), focused on on-chain ZK identity and privacy. The Calamari canary network runs
  name: Manta Atlantic (Substrate JSON-RPC)
  slug: manta-atlantic-substrate-json-rpc
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://manta.network
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.manta.network/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.manta.network/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.manta.network/docs/manta-pacific/JSON-RPC%20Nodes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.manta.network/docs/manta-pacific/Quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/manta-network
- group: company
  title: ''
  type: Blog
  url: https://mantanetwork.medium.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.manta.network/docs/concepts/Roadmap
- group: agent
  href: https://artifacts.apis.io/manta-network/well-known/manta-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manta-network-well-known.yml
- group: design
  href: https://artifacts.apis.io/manta-network/conformance/manta-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/manta-network-conformance.yml
- group: build
  href: https://artifacts.apis.io/manta-network/packages/manta-network-packages.yml
  title: ''
  type: Packages
  url: packages/manta-network-packages.yml
- group: build
  href: https://artifacts.apis.io/manta-network/packages/manta-network-packages.yml
  title: ''
  type: SDKs
  url: packages/manta-network-packages.yml
- group: agent
  href: https://artifacts.apis.io/manta-network/llms/manta-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manta-network-llms.txt
- group: start
  href: https://artifacts.apis.io/manta-network/sandbox/manta-network-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/manta-network-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/manta-network/security/manta-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manta-network-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/manta-network/cc-remote-approval
created: '2026-07-17'
description: Manta Network is a modular Layer-2 blockchain ecosystem for zero-knowledge (ZK) applications, comprising two complementary networks. Manta Pacific is an EVM-compatible Ethereum Layer-2 rollup built on the Optimism OP Stack that uses Celestia for modular data availability, giving developers low-gas deployment of ZK applications through the standard Ethereum JSON-RPC interface (chain ID 169). Manta Atlantic is a Polkadot parachain (Para ID 2104) focused on on-chain ZK identity and privacy, exposed through Substrate/Polkadot JSON-RPC over WebSocket. Developers build with familiar EVM tooling, deploy against a public Sepolia testnet and faucet, and interact with the network via public RPC endpoints, block explorers, and native bridges. Manta Network is backed by Polychain Capital and other investors.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/manta-network.png
layout: provider
modified: '2026-07-20'
name: Manta Network
nav: Providers
network: true
overview: 'Manta Network is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Layer 2, Blockchain, Ethereum, and EVM.


  Manta Network''s developer surface includes documentation, API reference, getting-started guide, engineering blog, sandbox, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 22.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 59.8
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 21.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manta-network/manta-network-2026-07-25T230055.png
security:
- kind: domain-security
  name: Manta Network Domain Security
  slug: manta-network-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: manta-network
tags:
- Company
- Layer 2
- Blockchain
- Ethereum
- EVM
- Zero Knowledge
- Polkadot
- Web3
- Modular Blockchain
- JSON-RPC
website: https://manta.network
---
