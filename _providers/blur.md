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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://blur.io/blog
- group: auth
  href: https://artifacts.apis.io/blur/security/blur-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blur-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blur/security/blur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blur.io
- group: other
  title: ''
  type: Foundation
  url: https://blur.foundation
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blur.foundation
- group: other
  title: ''
  type: Governance
  url: https://gov.blur.foundation
- group: auth
  title: ''
  type: Tokenomics
  url: https://docs.blur.foundation/tokenomics
- group: other
  title: ''
  type: Contracts
  url: https://docs.blur.foundation/contracts
- group: other
  title: ''
  type: Metrics
  url: https://docs.blur.foundation/metrics
- group: other
  title: ''
  type: HolderAirdrop
  url: https://hold.blur.foundation
- group: other
  title: ''
  type: BrandAssets
  url: https://blur.gitbook.io/blur-foundation/UB7gUEpwmYsMGrZHwZFm/brand-assets
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drive.google.com/file/d/1MruZnfSInUcz71z6UYoHaDA2rOiWYSgI/view
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/blur_io
- group: company
  title: ''
  type: TwitterFoundation
  url: https://twitter.com/blurfoundation
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/blurdao
- group: build
  title: ''
  type: GitHub
  url: https://github.com/blur-io
- group: start
  title: ''
  type: OperatorFilterRegistry
  url: https://github.com/blur-io/operator-filter-registry
- group: commercial
  href: https://artifacts.apis.io/blur/terms/blur-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blur-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blur/eligibility/blur-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blur-eligibility.yml
created: '2026-05-24'
description: Blur is a New York-based NFT marketplace and aggregator built for professional traders on Ethereum, founded by the pseudonymous "Pacman" (Tieshun Roquerre) in October 2022 and backed by Paradigm and Standard Crypto. The flagship product, blur.io, offers zero marketplace fees, multi-marketplace sweeping, bulk listing/bidding, real-time mempool reveal sniping, and a portfolio-grade analytics surface that aggregates liquidity from OpenSea, X2Y2, LooksRare, and other Seaport-compatible venues. Blur also operates Blend, a peer-to-peer perpetual NFT lending protocol designed by Paradigm researchers that powers ETH-against-NFT borrowing and Buy-Now-Pay-Later flows without oracles or fixed expiries — Blend has captured the dominant share of NFT lending volume on Ethereum. The BLUR token, distributed via multi-season airdrop campaigns, governs the Blur DAO through the Blur Foundation. The same team launched Blast, an Ethereum L2 with native yield, which now hosts its own NFT activity.
  Blur does not publish an official public developer API or SDK; on-chain integration happens via the deployed marketplace and Blend smart contracts (Seaport-compatible), and marketplace data is reached through third-party indexers such as Bitquery, SimpleHash, and Alchemy rather than a Blur-operated REST or GraphQL endpoint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blur.png
layout: provider
modified: '2026-10-06'
name: Blur
nav: Providers
network: true
overview: 'Blur is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include NFT, NFT Marketplace, NFT Aggregator, NFT Lending, and Ethereum.


  Blur''s developer surface includes engineering blog, documentation, GitHub presence, and 17 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 12.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blur/blur-2026-06-20T173536.png
security:
- kind: domain-security
  name: Blur Domain Security
  slug: blur-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Blur Vulnerability Disclosure
  slug: blur-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: blur
tags:
- NFT
- NFT Marketplace
- NFT Aggregator
- NFT Lending
- Ethereum
- Web3
- Blockchain
- DeFi
- Smart Contracts
- Seaport
- Blend
- BLUR Token
- DAO
- Governance
- Blast L2
- Pro Trading
website: https://blur.io
---
