---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Multi-chain REST API providing NFT metadata, ownership, transfers, floor prices, listings, bids, spam scores, and fungible token market prices across 80+ blockchains and testnets. Supports bulk lookup
  name: SimpleHash NFT & Token API
  slug: nft-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/simplehash/security/simplehash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simplehash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simplehash/security/simplehash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplehash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplehash.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.simplehash.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/simplehash
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simplehash/
- group: company
  title: ''
  type: Blog
  url: https://simplehash.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://simplehash.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://simplehash.betteruptime.com/
- group: other
  title: ''
  type: X
  url: https://x.com/SimpleHashInc
- group: commercial
  href: https://artifacts.apis.io/simplehash/plans/simplehash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplehash-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simplehash/rate-limits/simplehash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simplehash-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simplehash/finops/simplehash-finops.yml
  title: ''
  type: FinOps
  url: finops/simplehash-finops.yml
created: '2026-06-12'
description: NFT data API aggregating metadata, ownership, transfers, floor prices, and token market data across 80+ blockchains. Provides REST API, webhooks, and Kafka streaming used by wallets, marketplaces, and analytics platforms including Coinbase, Phantom, Ledger, and Uniswap. Indexes 3B+ tokens and NFTs with 99.999% uptime SLA.
finops:
- has_sources: false
  method: generated
  name: SimpleHash Finops
  primary_unit: ''
  service_category: ''
  slug: simplehash-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simplehash.png
jsonld:
- class_count: 29
  name: Simplehash Context
  property_count: 8
  slug: simplehash-context
layout: provider
modified: '2026-06-12'
name: SimpleHash
nav: Providers
network: true
overview: 'SimpleHash is listed with 1 API on the [APIs.io](https://apis.io/) network: NFT & Token API. Tagged areas include NFT, Blockchain, Web3, Cryptocurrency, and Tokens.


  The SimpleHash catalog on APIs.io includes 1 JSON-LD context.


  SimpleHash''s developer surface includes documentation, GitHub presence, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: SimpleHash Plans Pricing
  plan_count: 2
  slug: simplehash-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: SimpleHash Rate Limits
  slug: simplehash-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 19.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simplehash/simplehash-2026-06-20T193931.png
security:
- kind: domain-security
  name: SimpleHash Domain Security
  slug: simplehash-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SimpleHash Vulnerability Disclosure
  slug: simplehash-vulnerability-disclosure
  summary_line: no policy recorded
slug: simplehash
tags:
- NFT
- Blockchain
- Web3
- Cryptocurrency
- Tokens
- Metadata
- Multi-Chain
- Ethereum
- Solana
- Base
- Polygon
website: https://simplehash.com/
---
