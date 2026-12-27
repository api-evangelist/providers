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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cartesi/rollups-node/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/cartesi/rollups-node/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cartesi/rollups-node/blob/main/docs/code_of_conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cartesi/rollups-node/blob/main/docs/contributing.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/cartesi/rollups-node/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/cartesi/security/cartesi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartesi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cartesi.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cartesi.io
- group: other
  title: ''
  type: Architecture
  url: https://docs.cartesi.io/cartesi-rollups/2.0/getting-started/architecture
- group: other
  title: ''
  type: Concepts
  url: https://docs.cartesi.io/cartesi-rollups/2.0/getting-started/concepts
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cartesi.io/cartesi-rollups/2.0/api-reference
- group: other
  title: ''
  type: RollupHTTPAPI
  url: https://docs.cartesi.io/cartesi-rollups/2.0/api-reference/rollup/cartesi-rollup-http-api
- group: other
  title: ''
  type: InspectHTTPAPI
  url: https://docs.cartesi.io/cartesi-rollups/2.0/api-reference/inspect/inspect-state-http-api-for-cartesi-rollups
- group: other
  title: ''
  type: JSONRPCAPI
  url: https://docs.cartesi.io/cartesi-rollups/2.0/api-reference/jsonrpc/overview
- group: other
  title: ''
  type: CartesiMachine
  url: https://docs.cartesi.io/cartesi-machine
- group: build
  title: ''
  type: CLI
  url: https://docs.cartesi.io/get-started/cli-commands
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.cartesi.io/cartesi-rollups/2.0/tutorials/counter
- group: other
  title: ''
  type: Deployment
  url: https://docs.cartesi.io/cartesi-rollups/2.0/deployment/introduction
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cartesi
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cartesi/rollups-node
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cartesi/machine-emulator
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cartesi/rollups-contracts
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cartesi/dave
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cartesi/cli
- group: other
  title: ''
  type: Foundation
  url: https://cartesi.io/foundation
- group: company
  title: ''
  type: Blog
  url: https://cartesi.io/blog
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/cartesiproject
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/pfXMwXDDfW
- group: other
  title: ''
  type: Reddit
  url: https://www.reddit.com/r/cartesi
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Cartesiproject
created: '2026-05-24'
description: Cartesi is a Linux-based optimistic rollup protocol that lets developers build decentralized applications by running rich off-chain computation inside a sandboxed Linux virtual machine. The core of the stack is the Cartesi Machine, a deterministic RISC-V emulator that boots a real Linux userland so dApps can be written in any language (Rust, Go, Python, JavaScript/TypeScript, C++) using familiar libraries, then settle results on Ethereum and other EVM chains through Cartesi Rollups smart contracts. Cartesi Rollups 2.0 is the current major version, packaging an application-specific rollup as the combination of the Cartesi Machine, the Cartesi Rollups Node middleware (Rust + Go), and a set of Solidity rollup contracts that handle settlement, consensus, and data availability. The DAVE permissionless fraud-proof system provides Stage-2 trust minimization, while the Cartesi CLI (the successor to Sunodo) packages scaffolding, build, and local devnet workflows. Cartesi is stewarded
  by The Cartesi Foundation and the CTSI token governs the network. Cartesi is fully open source under Apache-2.0 and LGPL-3.0 licenses on github.com/cartesi; there is no proprietary SaaS product, but the Rollups Node ships several developer-facing surfaces — the Rollup HTTP API used by application backends, the Inspect HTTP API for read-only queries from frontends, a GraphQL reader for advance-state inputs / outputs / vouchers / notices / reports, and a JSON-RPC node API for operations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cartesi.png
layout: provider
modified: '2026-05-24'
name: Cartesi
nav: Providers
network: true
overview: 'Cartesi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Layer 2, Optimistic Rollups, Ethereum, and EVM.


  Cartesi''s developer surface includes documentation, API reference, CLI, GitHub presence, engineering blog, YouTube channel, and 24 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: base
      contribution: 5.12
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 13.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.16
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cartesi/cartesi-2026-06-20T174025.png
security:
- kind: domain-security
  name: Cartesi Domain Security
  slug: cartesi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cartesi
tags:
- Blockchain
- Layer 2
- Optimistic Rollups
- Ethereum
- EVM
- RISC-V
- Linux
- Virtual Machines
- Cartesi Machine
- Rollup
- Fraud Proofs
- DAVE
- Smart Contracts
- Decentralized Applications
- Web3
- Open Source
website: https://cartesi.io
---
