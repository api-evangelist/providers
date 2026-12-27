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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Read-only HTTP API returning the latest stETH staking APR and a 7-day simple moving average APR. Used by integrators, dashboards, and DeFi protocols to display Lido's current annualized yield. The Lid
  name: Lido APR API
  slug: lido-apr-api
- description: Read-only HTTP API returning a per-address stETH reward history including USD/EUR/GBP fiat conversions, with options to filter to rewards-only, sort, paginate, and choose archival rate sources. Used b
  name: Lido Reward History API
  slug: lido-reward-history-api
- description: Read-only HTTP API for the Lido stETH withdrawal queue. Returns estimated finalization times for one or more withdrawal request IDs, and can forecast the expected wait time for a hypothetical withdraw
  name: Lido Withdrawals API
  slug: lido-withdrawals-api
- description: Service that exposes node operator validator keys from each Lido staking module (Curated, Simple DVT, CSM) for use by deposit security infrastructure, validator monitoring, and integrators. Open-sourc
  name: Lido Keys API
  slug: lido-keys-api
- description: GraphQL subgraph deployed to The Graph Decentralized Network that indexes Lido smart-contract events — rewards distribution, oracle reports, stETH transfers and submissions, node operator keys — and e
  name: Lido Subgraph (GraphQL)
  slug: lido-subgraph
- baseURL: https://gateway-arbitrum.network.thegraph.com
  baseurl_source: declared
  description: The APR for Eth and stEth API from Lido — 8 operation(s) for apr for eth and steth.
  name: Lido APR for Eth and stEth API
  slug: lido-apr-for-eth-and-steth-api
- baseURL: https://gateway-arbitrum.network.thegraph.com
  baseurl_source: declared
  description: The Estimate API from Lido — 1 operation(s) for estimate.
  name: Lido Estimate API
  slug: lido-estimate-api
- baseURL: https://gateway-arbitrum.network.thegraph.com
  baseurl_source: declared
  description: The NFT API from Lido — 2 operation(s) for nft.
  name: Lido NFT API
  slug: lido-nft-api
- baseURL: https://gateway-arbitrum.network.thegraph.com
  baseurl_source: declared
  description: The Request Time API from Lido — 3 operation(s) for request time.
  name: Lido Request Time API
  slug: lido-request-time-api
- baseURL: https://gateway-arbitrum.network.thegraph.com
  baseurl_source: declared
  description: The Rewards API from Lido — 1 operation(s) for rewards.
  name: Lido Rewards API
  slug: lido-rewards-api
- baseURL: https://gateway-arbitrum.network.thegraph.com
  baseurl_source: declared
  description: The Swap rate for stETH and wstETH API from Lido — 2 operation(s) for swap rate for steth and wsteth.
  name: Lido Swap rate for stETH and wstETH API
  slug: lido-swap-rate-for-steth-and-wsteth-api
- baseURL: https://gateway-arbitrum.network.thegraph.com
  baseurl_source: declared
  description: The Validators API from Lido — 1 operation(s) for validators.
  name: Lido Validators API
  slug: lido-validators-api
artifact_total: 33
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/lidofinance/lido-keys-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/lidofinance/lido-keys-api/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/lidofinance/lido-keys-api/blob/develop/LICENSE
- group: auth
  href: https://artifacts.apis.io/lido/security/lido-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lido-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lido/security/lido-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lido-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lido.fi
- group: other
  title: ''
  type: StakingApp
  url: https://stake.lido.fi
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lido.fi
- group: start
  title: ''
  type: Portal
  url: https://docs.lido.fi/integrations/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lidofinance
- group: company
  title: ''
  type: Blog
  url: https://blog.lido.fi
- group: operate
  title: ''
  type: Forums
  url: https://research.lido.fi
- group: other
  title: ''
  type: Governance
  url: https://vote.lido.fi
- group: other
  title: ''
  type: Grants
  url: https://lego.lido.fi
- group: start
  title: ''
  type: NodeOperatorPortal
  url: https://operatorportal.lido.fi
- group: other
  title: ''
  type: Scorecard
  url: https://scorecard.lido.fi
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.lido.fi
- group: auth
  title: ''
  type: BugBounty
  url: https://immunefi.com/bug-bounty/lido/
- group: other
  title: ''
  type: Audits
  url: https://github.com/lidofinance/audits
- group: other
  title: Lido Core Contracts
  type: SmartContracts
  url: https://github.com/lidofinance/core
- group: other
  title: Community Staking Module
  type: SmartContracts
  url: https://github.com/lidofinance/community-staking-module
- group: other
  title: Dual Governance
  type: SmartContracts
  url: https://github.com/lidofinance/dual-governance
- group: other
  title: Lido L2 (wstETH bridges)
  type: SmartContracts
  url: https://github.com/lidofinance/lido-l2
- group: build
  title: Lido Ethereum SDK (TypeScript)
  type: SDKs
  url: https://github.com/lidofinance/lido-ethereum-sdk
- group: build
  title: '@lidofinance/lido-ethereum-sdk on npm'
  type: SDKs
  url: https://www.npmjs.com/package/@lidofinance/lido-ethereum-sdk
- group: build
  title: Lido Ethereum SDK Reference
  type: SDKs
  url: https://lidofinance.github.io/lido-ethereum-sdk/
- group: build
  title: Lido JS SDK (legacy)
  type: SDKs
  url: https://github.com/lidofinance/lido-js-sdk
- group: build
  title: Lido CLI
  type: CLI
  url: https://github.com/lidofinance/lido-cli
- group: build
  title: Lido Oracle (Python daemon)
  type: Tools
  url: https://github.com/lidofinance/lido-oracle
- group: build
  title: Ethereum Validators Monitoring
  type: Tools
  url: https://github.com/lidofinance/ethereum-validators-monitoring
- group: build
  title: Ethereum Head Watcher
  type: Tools
  url: https://github.com/lidofinance/ethereum-head-watcher
- group: build
  title: On-chain Monitoring
  type: Tools
  url: https://github.com/lidofinance/onchain-mon
- group: build
  title: Depositor Bot
  type: Tools
  url: https://github.com/lidofinance/depositor-bot
- group: build
  title: Lido Council Daemon
  type: Tools
  url: https://github.com/lidofinance/lido-council-daemon
- group: build
  title: Validator Ejector
  type: Tools
  url: https://github.com/lidofinance/validator-ejector
- group: build
  title: Easy Track (DAO motions)
  type: Tools
  url: https://github.com/lidofinance/easy-track
- group: build
  title: Diffyscan (GitHub vs Etherscan diff)
  type: Tools
  url: https://github.com/lidofinance/diffyscan
- group: build
  title: State Mate (contract state validator)
  type: Tools
  url: https://github.com/lidofinance/state-mate
- group: other
  title: Lido Subgraph
  type: Subgraph
  url: https://github.com/lidofinance/lido-subgraph
- group: design
  title: Lido UI Components
  type: UIComponents
  url: https://github.com/lidofinance/ui
- group: other
  title: Ethereum Staking Widget
  type: Widget
  url: https://github.com/lidofinance/ethereum-staking-widget
- group: other
  title: CSM Widget
  type: Widget
  url: https://github.com/lidofinance/csm-widget
- group: other
  title: Lido Frontend Template
  type: Template
  url: https://github.com/lidofinance/lido-frontend-template
- group: other
  title: Lido Improvement Proposals (LIPs)
  type: ImprovementProposals
  url: https://github.com/lidofinance/lido-improvement-proposals
- group: docs
  title: Deployed Contracts
  type: Documentation
  url: https://docs.lido.fi/deployed-contracts/
- group: docs
  title: Lido Contract
  type: Documentation
  url: https://docs.lido.fi/contracts/lido
- group: docs
  title: wstETH Contract
  type: Documentation
  url: https://docs.lido.fi/contracts/wsteth
- group: docs
  title: WithdrawalQueueERC721
  type: Documentation
  url: https://docs.lido.fi/contracts/withdrawal-queue-erc721
- group: docs
  title: StakingRouter
  type: Documentation
  url: https://docs.lido.fi/contracts/staking-router
- group: docs
  title: Community Staking Module
  type: Documentation
  url: https://docs.lido.fi/staking-modules/csm/intro
- group: docs
  title: Node Operator Guide
  type: Documentation
  url: https://docs.lido.fi/guides/node-operators/general-overview
- group: docs
  title: Oracle Operator Manual
  type: Documentation
  url: https://docs.lido.fi/guides/oracle-operator-manual
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/LidoFinance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lidofinance
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/lido
- group: other
  title: ''
  type: Telegram
  url: https://t.me/lidofinance
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@LidoFinance
- group: auth
  title: stETH (ERC-20)
  type: TokenContract
  url: https://etherscan.io/token/0xae7ab96520de3a18e5e111b5eaab095312d7fe84
- group: auth
  title: wstETH (ERC-20)
  type: TokenContract
  url: https://etherscan.io/token/0x7f39c581f595b53c5cb19bd0b3f8da6c935e2ca0
- group: auth
  title: LDO (governance)
  type: TokenContract
  url: https://etherscan.io/token/0x5a98fcbea516cf06857215779fd812ca3bef1b32
created: '2026-05-24'
description: 'Lido is the leading liquid staking protocol on Ethereum, allowing anyone to stake ETH without locking it or running validator infrastructure. Stakers deposit ETH and receive stETH — a rebasing ERC-20 that earns daily staking rewards — or its non-rebasing wrapped form wstETH used widely across DeFi. Lido is governed by the Lido DAO via the LDO token, Snapshot signaling, on-chain Aragon voting, and a Dual Governance timelock that gives stETH holders a dynamic veto over the DAO. The protocol''s validator set is delegated across multiple Staking Modules — the Curated Module (professional node operators), Simple DVT (distributed validator technology via Obol and SSV), the Community Staking Module (permissionless solo stakers backed by bonded stETH), and stVaults (modular tailored setups). At over $18B TVL and 8.8M+ ETH staked, Lido is the #1 liquid staking provider by total value locked. Lido previously operated on Polygon (stMATIC, sunset June 2025) and Solana (stSOL, sunset February
  2024); the protocol is now Ethereum-only. Lido publishes the open-source core smart contracts, a TypeScript SDK (`@lidofinance/lido-ethereum-sdk`), a Python oracle daemon, validator monitoring tooling, frontend widgets, and three public read-only HTTP APIs for protocol APR, reward history, and withdrawal queue timing.'
features:
- stETH liquid staking token — rebasing ERC-20 tracking 1 ETH 1:1, daily rewards via on-chain rebase
- wstETH wrapped non-rebasing ERC-20 used widely across DeFi (Aave, Maker, Curve, Balancer, etc.)
- Curated Staking Module — DAO-approved professional node operators
- Simple DVT Module — distributed validator technology powered by Obol and SSV
- Community Staking Module (CSM) — permissionless solo-staker module with bonded stETH
- stVaults — modular tailored validator setups
- Dual Governance — stETH holder veto with dynamic timelock over the LDO DAO
- Withdrawals (since Lido V2 / Shapella) via WithdrawalQueueERC721 NFTs
- Lido Oracle — Python daemon submitting consensus layer accounting reports
- Validator Ejector and Council Daemon for deposit security and forced exits
- Public read-only HTTP APIs for APR, reward history, and withdrawal queue
- Lido Ethereum SDK in TypeScript for staking, wrapping, withdrawals, rewards
- Lido CLI, Diffyscan, State Mate and Ethereum Validators Monitoring tooling
- Easy Track for delegated DAO motions and treasury operations
- LEGO grants program funding ecosystem and integration work
- Over $18B TVL and 8.8M+ ETH staked —
- Previously supported Polygon (stMATIC) and Solana (stSOL), both sunset
graphqls:
- description: Lido Finance exposes on-chain protocol data through a subgraph on The Graph protocol. The subgraph indexes Ethereum mainnet events from the Lido stETH contract, the Withdrawal Queue, the Node Operator
  name: Lido Finance GraphQL API
  slug: lido-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lido.png
layout: provider
modified: '2026-05-24'
name: Lido
nav: Providers
network: true
overview: 'Lido publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including APR for Eth and stEth API, Estimate API, NFT API, and 9 more. Tagged areas include Liquid Staking, Ethereum, Staking, DeFi, and stETH.


  The Lido catalog on APIs.io includes 1 Spectral governance ruleset.


  Lido''s developer surface includes documentation, developer portal, engineering blog, CLI, tooling, YouTube channel, and 54 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Lido API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 1
  slug: lido-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: base
      contribution: -1.0
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 35.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 49.9
    developer_ergonomics: 51.2
    discoverability: 69.6
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 25.0
  previous_composite: 33.8
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lido/lido-2026-06-20T184507.png
security:
- kind: domain-security
  name: Lido Domain Security
  slug: lido-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lido Vulnerability Disclosure
  slug: lido-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lido
tags:
- Liquid Staking
- Ethereum
- Staking
- DeFi
- stETH
- wstETH
- Validator
- Node Operators
- DAO
- Governance
- LDO
- Oracle
- Open Source
- Web3
- Smart Contracts
- Distributed Validator Technology
- Community Staking Module
website: https://lido.fi
---
