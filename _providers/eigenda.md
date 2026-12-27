---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.eigenda.xyz'', ''status'': 302, ''note'': ''declared website redirects to https://www.eigencloud.xyz/da — a different registrable domain (eigenda.xyz -> eigencloud.xyz), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    openapi_examples: documented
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
  score: 1.2
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: gRPC API exposed by the EigenDA Disperser. Rollups submit raw blobs to DisperseBlob, then poll GetBlobStatus until the blob is confirmed and dispersed across the operator set. v2 adds GetBlobCommitmen
  name: EigenDA Disperser API
  slug: disperser-api
- description: gRPC service that fans out chunk requests to EigenDA operator nodes and reconstructs the original blob from the retrieved chunks via the RetrieveBlob RPC.
  name: EigenDA Retriever API
  slug: retriever-api
- description: gRPC service exposing GetBlob, GetChunks, and GetValidatorChunks against blobs stored by the relay layer. Relays sit between rollups and validators and front the read path for posted blobs.
  name: EigenDA Relay API
  slug: relay-api
- description: gRPC service that handles operator registration via the Churn RPC. The Churner decides whether new operators may join the EigenDA operator set and which existing operators are evicted when the registe
  name: EigenDA Churner API
  slug: churner-api
- description: gRPC API served by EigenDA operator nodes. Validators receive chunk dispersals from the Disperser, sign aggregated attestations, and serve chunk retrieval. v2 introduces node_v2.proto and a separate s
  name: EigenDA Validator Node API
  slug: validator-node-api
artifact_total: 6
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Layr-Labs/eigenda/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Layr-Labs/eigenda/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/Layr-Labs/eigenda/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Layr-Labs/eigenda/blob/master/docs/contributing.md
- group: auth
  href: https://artifacts.apis.io/eigenda/security/eigenda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eigenda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eigenda.xyz
- group: company
  title: ''
  type: Website
  url: https://eigencloud.xyz/da
- group: start
  title: ''
  type: Portal
  url: https://docs.eigencloud.xyz/products/eigenda/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eigencloud.xyz/products/eigenda/api/disperser-v2-API/overview
- group: docs
  title: ''
  type: Documentation
  url: https://layr-labs.github.io/eigenda/
- group: company
  title: ''
  type: Blog
  url: https://www.blog.eigenlayer.xyz/intro-to-eigenda-hyperscale-data-availability-for-rollups/
- group: other
  title: ''
  type: BlobExplorer
  url: https://blobs.eigenda.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Layr-Labs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Layr-Labs/eigenda
- group: build
  title: EigenDA TypeScript SDK (beta)
  type: SDKs
  url: https://github.com/Layr-Labs/eigenda-sdk
- group: build
  title: EigenDA Rust Tooling
  type: SDKs
  url: https://github.com/Layr-Labs/eigenda-rs
- group: build
  title: EigenDA Rust Client
  type: SDKs
  url: https://github.com/Layr-Labs/eigenda-client-rs
- group: build
  title: EigenLayer Go SDK
  type: SDKs
  url: https://github.com/Layr-Labs/eigensdk-go
- group: build
  title: EigenLayer Rust SDK
  type: SDKs
  url: https://github.com/Layr-Labs/eigensdk-rs
- group: build
  title: EigenDA Proxy
  type: Tools
  url: https://github.com/Layr-Labs/eigenda-proxy
- group: build
  title: EigenDA Orbit SDK (Arbitrum Orbit fork)
  type: Tools
  url: https://github.com/Layr-Labs/eigenda-orbit-sdk
- group: build
  title: EigenDA Orbit Setup Script
  type: Tools
  url: https://github.com/Layr-Labs/eigenda-orbit-setup-script
- group: build
  title: Arbitrum Nitro for EigenDA
  type: Tools
  url: https://github.com/Layr-Labs/nitro
- group: build
  title: EigenDA Operator Setup Guide
  type: Tools
  url: https://github.com/Layr-Labs/eigenda-operator-setup
- group: build
  title: Hokulea (OP Stack EigenDA fault proofs)
  type: Tools
  url: https://github.com/Layr-Labs/hokulea
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/Layr-Labs/eigenda-examples
- group: operate
  title: ''
  type: Forums
  url: https://forum.eigenlayer.xyz/c/eigenda-research/36
- group: company
  title: ''
  type: Twitter
  url: https://x.com/eigen_da
- group: company
  title: ''
  type: Twitter
  url: https://x.com/eigenlayer
- group: operate
  title: ''
  type: Support
  url: mailto:eigenda-support@eigenlabs.org
- group: other
  title: ''
  type: Company
  url: https://www.eigenlabs.org
- group: other
  title: ''
  type: Whitepaper
  url: https://github.com/Layr-Labs/whitepaper
- group: commercial
  title: ''
  type: License
  url: https://github.com/Layr-Labs/eigenda/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/eigenda/terms/eigenda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eigenda-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/eigenda/data-license/eigenda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eigenda-data-license.yml
created: '2026-05-24'
description: EigenDA is a secure, high-throughput, decentralized data availability (DA) service built on top of Ethereum using EigenLayer restaking primitives. Developed by Eigen Labs and operated as the flagship product of EigenCloud, EigenDA accepts blobs of rollup data from rollup sequencers, erasure-codes them, distributes the chunks across a network of EigenLayer-restaked operators, and produces aggregate BLS signatures that anchor data availability on Ethereum L1. The service is positioned as a hyperscale DA layer for rollups, advertising 1 GB/s of design throughput and is secured by 4M+ ETH restaked through EigenLayer with validators that include Coinbase, Google, Nethermind, and Puffer. EigenDA is consumed today by rollups and chains including Celo, MegaETH, and Aevo, with integrations available for Arbitrum Orbit, OP Stack, Nitro, and the Sovereign SDK. The protocol exposes a gRPC API surface across a Disperser (blob ingest and status), Relays (blob and chunk retrieval), Retriever
  (reconstructive retrieval), Churner (operator registration), and Validator/Node endpoints. v2 of the protocol introduces a payment vault and the GetPaymentState RPC on the Disperser, replacing per-account static throughput reservations with a programmatic payments surface. The reference implementation is open source in Go (with a Rust client and SDKs in Rust and TypeScript), licensed Apache-2.0 / MIT, and developed in the open on GitHub.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eigenda.png
layout: provider
modified: '2026-05-24'
name: EigenDA
nav: Providers
network: true
overview: 'EigenDA is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Data Availability, Ethereum, Restaking, and EigenLayer.


  EigenDA''s developer surface includes developer portal, documentation, engineering blog, tooling, code examples, support, and 29 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 21.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.65
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 41.9
    discoverability: 62.5
    operational_transparency: 28.6
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eigenda/eigenda-2026-06-20T180522.png
security:
- kind: domain-security
  name: EigenDA Domain Security
  slug: eigenda-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eigenda
tags:
- Blockchain
- Data Availability
- Ethereum
- Restaking
- EigenLayer
- Rollup
- Layer 2
- Web3
- gRPC
- Decentralized Infrastructure
- KZG Commitments
- Cryptography
website: https://www.eigenda.xyz
---
