---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, load-balanced Lotus node endpoint hosted by Glif providing read-only access to the Filecoin mainnet JSON-RPC API, including all Filecoin and Ethereum-compatible RPC methods. Supports MPoolPush
  name: Filecoin Glif Lotus JSON-RPC API
  slug: filecoin-glif-lotus-json-rpc-api
- description: Glif-hosted public Lotus node endpoint for the Filecoin Calibration testnet. Provides the same read-only JSON-RPC surface as mainnet, including Filecoin and Ethereum-compatible RPC methods, for develo
  name: Filecoin Calibration Testnet Glif API
  slug: filecoin-calibration-testnet-glif-api
- baseURL: https://filecoin-project.github.io/filecoin-http-api/
  baseurl_source: declared
  description: OpenAPI-specified HTTP REST interface for Filecoin nodes, covering chain resources (tipsets, blocks, executed messages), actor management, payment channels, storage market asks, and storage deal initi
  name: Filecoin HTTP REST API
  slug: filecoin-http-rest-api
- description: Built-in actor method interface exposed through Filecoin Virtual Machine (FVM). Covers Account, Datacap, Miner, Multisig, Storage Market, Storage Power, and Verified Registry actors. Used for on-chain
  name: Filecoin Protocol Actor API
  slug: filecoin-protocol-actor-api
- description: High-level TypeScript SDK and API for the Filecoin Onchain Cloud — a smart-contract-based marketplace providing programmable, verifiable storage with cryptographic Proof-of-Data Possession (PDP) and a
  name: Filecoin Onchain Cloud Synapse API
  slug: filecoin-onchain-cloud-synapse-api
- description: RESTful JSON API for discovering and evaluating Filecoin storage providers (miners). Returns reputation scores, geographic distribution, pricing, verified deal history, and uptime metrics to help clie
  name: Filrep.io Storage Provider API
  slug: filrepio-storage-provider-api
artifact_total: 17
collections:
- collection_type: open
  name: API Collection
  slug: open-actors
- collection_type: open
  name: API Collection
  slug: open-chain
- collection_type: open
  name: API Collection
  slug: open-control
- collection_type: open
  name: API Collection
  slug: open-market
- collection_type: open
  name: API Collection
  slug: open-payment_channels
common:
- group: company
  title: ''
  type: Website
  url: https://www.filecoin.io/
- group: auth
  href: https://artifacts.apis.io/filecoin/security/filecoin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filecoin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/filecoin/authentication/filecoin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filecoin-authentication.yml
- group: commercial
  title: ''
  type: Plans
  url: https://github.com/api-evangelist/filecoin/blob/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://github.com/api-evangelist/filecoin/blob/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://github.com/api-evangelist/filecoin/blob/main/finops/finops.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/filecoin-project
- group: build
  title: ''
  type: GitHub Glif
  url: https://github.com/glifio
- group: docs
  title: ''
  type: Documentation
  url: https://docs.filecoin.io/
- group: docs
  title: ''
  type: Protocol Specification
  url: https://spec.filecoin.io/
- group: company
  title: ''
  type: Blog
  url: https://filecoin.io/blog/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/filecoin
- group: operate
  title: ''
  type: Slack
  url: https://filecoin.io/slack
- group: operate
  title: ''
  type: Status
  url: https://status.filecoin.io/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/filecoin-project/filecoin-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/filecoin-project/filpgf-agent-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/filecoin-project/agents
description: Filecoin is the world's largest decentralized storage network, providing cryptographically verifiable storage backed by a global network of storage providers. Developers can query storage deals, retrieval markets, miners, blocks, and Filecoin+ verified storage operations through the Glif-hosted Lotus JSON-RPC API and the Filecoin HTTP REST API. The network also exposes protocol-level actors (Miner, Market, Datacap, Verified Registry, Storage Power) through built-in actor methods, and offers high-level storage onramps such as Filecoin Onchain Cloud (Synapse SDK) and S3-compatible Fil One storage.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://filecoin.io/favicon.ico
jsonld:
- class_count: 0
  name: Filecoin Context
  property_count: 0
  slug: filecoin
layout: provider
modified: '2026-06-13'
name: Filecoin
nav: Providers
network: true
overview: 'Filecoin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including HTTP REST API, and 5 more. Tagged areas include Decentralized Storage, Web3, IPFS, Blockchain, and Storage Deals.


  The Filecoin catalog on APIs.io includes 1 JSON-LD context.


  Filecoin''s developer surface includes authentication, documentation, engineering blog, status page, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 1
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 26.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.55
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 43.3
    developer_ergonomics: 34.2
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 26.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/filecoin/filecoin-2026-06-20T181204.png
security:
- kind: authentication
  name: Filecoin Authentication
  slug: filecoin-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Filecoin Domain Security
  slug: filecoin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: filecoin
tags:
- Decentralized Storage
- Web3
- IPFS
- Blockchain
- Storage Deals
- Filecoin+
- FVM
website: https://www.filecoin.io/
---
