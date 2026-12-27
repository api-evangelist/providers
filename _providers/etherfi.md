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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 22
common:
- group: auth
  href: https://artifacts.apis.io/etherfi/security/etherfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etherfi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ether.fi
- group: other
  title: ''
  type: App
  url: https://app.ether.fi
- group: other
  title: ''
  type: Stake
  url: https://www.ether.fi/stake
- group: other
  title: ''
  type: Restake
  url: https://www.ether.fi/restake
- group: other
  title: ''
  type: Liquid
  url: https://www.ether.fi/liquid
- group: other
  title: ''
  type: Cash
  url: https://www.ether.fi/cash
- group: other
  title: ''
  type: Club
  url: https://www.ether.fi/the-club
- group: other
  title: ''
  type: Institutional
  url: https://www.ether.fi/institutional
- group: docs
  title: ''
  type: Documentation
  url: https://etherfi.gitbook.io/etherfi
- group: docs
  title: ''
  type: TechnicalDocumentation
  url: https://etherfi.gitbook.io/etherfi/ether.fi-whitepaper/technical-documentation
- group: other
  title: ''
  type: Contracts
  url: https://etherfi.gitbook.io/etherfi/contracts-and-integrations/contracts
- group: build
  title: ''
  type: Integrations
  url: https://etherfi.gitbook.io/etherfi/contracts-and-integrations/integrations
- group: other
  title: ''
  type: NodeOperators
  url: https://etherfi.gitbook.io/etherfi/node-operators/node-operators-guide
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.ether.fi
- group: other
  title: ''
  type: Governance
  url: https://governance.ether.fi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/etherfi-protocol
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/etherfi-protocol/smart-contracts
- group: auth
  title: ''
  type: BugBounty
  url: https://immunefi.com/bug-bounty/etherfi/
- group: other
  title: ''
  type: DefiLlama
  url: https://defillama.com/protocol/ether.fi
- group: other
  title: ''
  type: Dune
  url: https://dune.com/etherfi_team/etherfi
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ether_fi
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/ether-fi
- group: other
  title: ''
  type: Medium
  url: https://medium.com/etherfi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ether-fi
- group: company
  title: ''
  type: Blog
  url: https://medium.com/feed/etherfi
created: '2026-05-24'
description: 'ether.fi is a non-custodial, decentralized Ethereum liquid restaking protocol where stakers retain control of their validator keys. Users deposit ETH to mint eETH, a rebasing liquid restaking token (LRT), or wrap it into weETH, the non-rebasing ERC-20 used across DeFi and bridged cross-chain via LayerZero to networks including Arbitrum, Optimism, Base, Linea, Mode, Scroll, BNB Chain, Blast, Mantle, and Solana. Beyond ETH liquid restaking, ether.fi has expanded into eBTC (Bitcoin restaking) and eUSD (stablecoin restaking), Liquid auto- balancing strategy vaults, the ether.fi Cash non-custodial credit card with cashback, "The Club" membership tier program, and an AVS operator stack that runs services on EigenLayer, Symbiotic, and Karak. The protocol is governed by the ETHFI token via governance.ether.fi. ether.fi has no public REST API or developer SDK — its public surface is on-chain: open-source Solidity smart contracts on Ethereum mainnet (eETH, weETH, LiquidityPool, EtherFiNodesManager,
  EtherFiOracle, MembershipManager, ETHFI), cross-chain bridge contracts (weETH-cross-chain via LayerZero, ETHFI via Wormhole NTT), AVS operator contracts, plus operator tooling (etherfi-avs-operator, eigenpod-proofs-generation) and a public subgraph indexing protocol events. ether.fi is one of the largest LRT protocols by TVL with deep integrations across Aave, Pendle, Gearbox, Morpho, and other DeFi venues.'
features:
- Non-custodial Ethereum liquid restaking — stakers retain validator keys
- eETH rebasing liquid restaking token (LRT)
- weETH non-rebasing ERC-20 wrapped version of eETH used across DeFi
- eBTC Bitcoin restaking token
- eUSD stablecoin restaking token
- Liquid auto-balancing strategy vaults
- ether.fi Cash non-custodial Visa credit card with cashback
- The Club tiered membership and financial services program
- Native restaking integration with EigenLayer, Symbiotic, and Karak
- AVS operator infrastructure (etherfi-avs-operator) running services on top of restaked ETH
- Cross-chain weETH via LayerZero on Arbitrum, Optimism, Base, Linea, Mode, Scroll, BNB Chain, Blast, Mantle, Solana
- ETHFI governance token (cross-chain via Wormhole NTT)
- Membership NFTs and loyalty points program
- Distributed Validator Technology (DVT) via SSV Network
- EigenPod proof generation tooling (Go)
- EtherFiOracle off-chain oracle for validator state and rewards
- Public subgraph indexing protocol contract events
- Deep DeFi integrations with Aave, Pendle, Gearbox, Morpho, Curve, Balancer, Uniswap
- Audited by CertiK, Certora, Hats Finance, Nethermind, Omniscia, Solidified
- Open-source under MIT license on GitHub (etherfi-protocol)
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/etherfi.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ether.fi over HTTP.
  name: ether.fi MCP Server
  slug: etherfi
modified: '2026-05-24'
name: ether.fi
nav: Providers
network: true
overview: 'ether.fi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ethereum, Liquid Restaking, Liquid Staking, Restaking, and LRT.


  ether.fi''s developer surface includes documentation, engineering blog, and 24 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 9.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.28
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.7
    operational_transparency: 4.8
  previous_composite: 6.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/etherfi/etherfi-2026-06-20T180837.png
security:
- kind: domain-security
  name: ether.fi Domain Security
  slug: etherfi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: etherfi
tags:
- Ethereum
- Liquid Restaking
- Liquid Staking
- Restaking
- LRT
- EigenLayer
- Symbiotic
- Karak
- DeFi
- Smart Contracts
- eETH
- weETH
- eBTC
- eUSD
- ETHFI
- AVS
- LayerZero
- Cross-Chain
- Cash Card
- Liquid Vaults
- Open Source
website: https://www.ether.fi
---
