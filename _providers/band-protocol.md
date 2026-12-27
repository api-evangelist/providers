---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: 'The BandChain REST API provides HTTP access to BandChain mainnet data including oracle scripts, data requests, price feeds, validator information, account balances, and all Cosmos SDK module queries. '
  name: BandChain REST API
  slug: bandchain-rest-api
- description: The BandChain gRPC API provides high-performance protocol buffer access to BandChain nodes for querying oracle data, submitting data requests, managing accounts, and interacting with all Cosmos SDK an
  name: BandChain gRPC API
  slug: bandchain-grpc-api
- description: The BandChain V3 Testnet REST API mirrors the mainnet REST API and provides a sandbox environment for developing and testing integrations with BandChain oracle services. Includes a faucet endpoint for
  name: BandChain Testnet REST API
  slug: bandchain-testnet-rest-api
- description: BandChain.js is a comprehensive TypeScript library for seamless interaction with BandChain and Cosmos SDK blockchains. It supports querying oracle scripts, price feeds, validators, and governance prop
  name: BandChain.js SDK
  slug: bandchain-js-sdk
- description: 'PyBand is a Python SDK that offers a comprehensive set of features for interacting with BandChain via gRPC. It enables querying oracle scripts, data sources, request results, account information, and '
  name: PyBand Python SDK
  slug: pyband-sdk
- description: Band VRF is a provably fair, verifiable random function for on-chain randomness. It allows smart contracts to request cryptographically secure random numbers from BandChain validators, suitable for NF
  name: Band VRF
  slug: band-vrf
- description: The Band Standard Dataset is an open standard for creating and accessing custom price feeds that deliver highly efficient and secure financial data directly to smart contracts. Developers can query re
  name: Band Standard Dataset
  slug: band-standard-dataset
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/band-protocol/plans/band-protocol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/band-protocol-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/band-protocol/rate-limits/band-protocol-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/band-protocol-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/band-protocol/finops/band-protocol-finops.yml
  title: ''
  type: FinOps
  url: finops/band-protocol-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.bandprotocol.com/rss/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bandprotocol/chain/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/bandprotocol/chain/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/bandprotocol/chain/blob/master/SECURITY.md
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/bandprotocol/chain/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/band-protocol/security/band-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/band-protocol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bandprotocol.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bandchain.org
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bandchain.org/develop/api-endpoints
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bandprotocol
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bandprotocol/chain
- group: other
  title: ''
  type: BlockExplorer
  url: https://www.cosmoscan.io/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/3t4bsY7
- group: other
  title: ''
  type: Telegram
  url: https://t.me/bandprotocol
- group: company
  title: ''
  type: Blog
  url: https://medium.com/bandprotocol
- group: commercial
  href: https://artifacts.apis.io/band-protocol/terms/band-protocol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/band-protocol-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/band-protocol/data-license/band-protocol-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/band-protocol-data-license.yml
created: '2026-06-13'
description: Band Protocol is a cross-chain data oracle platform that aggregates and connects real-world data and APIs to smart contracts. Built on BandChain, a high-performance Cosmos SDK blockchain, it enables developers to query price feeds, oracle scripts, data requests, and verifiable random numbers for use in decentralized applications across multiple blockchains.
finops:
- has_sources: true
  method: generated
  name: Band Protocol Finops
  primary_unit: ''
  service_category: Blockchain / Data Oracle
  slug: band-protocol-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/band-protocol.png
layout: provider
modified: '2026-10-06'
name: Band Protocol
nav: Providers
network: true
overview: 'Band Protocol is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Oracle, Data Feed, Price Feeds, and Cross-Chain.


  Band Protocol''s developer surface includes documentation, getting-started guide, engineering blog, and 17 more developer resources.'
plans:
- name: Band Protocol Plans Pricing
  plan_count: 3
  slug: band-protocol-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: Band Protocol Rate Limits
  slug: band-protocol-rate-limits
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: base
      contribution: 3.8
      facet: open_source
      score: 60.0
      weight: 0.1
    base: 22.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.4
    discoverability: 71.4
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 60.0
  previous_composite: 24.9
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
screenshot: https://apis.io/screenshots/band-protocol/band-protocol-2026-06-20T173037.png
security:
- kind: domain-security
  name: Band Protocol Domain Security
  slug: band-protocol-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: band-protocol
tags:
- Blockchain
- Oracle
- Data Feed
- Price Feeds
- Cross-Chain
- DeFi
- Cosmos
website: https://bandprotocol.com
---
