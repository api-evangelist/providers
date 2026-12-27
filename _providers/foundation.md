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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API powered by The Graph protocol that indexes all Foundation NFT marketplace activity on Ethereum mainnet. Supports queries for NFTs, creators, collectors, auctions, bids, offers, buy-now lis
  name: Foundation Subgraph API
  slug: foundation-subgraph-api
- description: 'Ethereum smart contract interface for direct on-chain interaction with Foundation marketplace contracts. Supports minting NFTs, creating and bidding in auctions, placing and accepting offers, buy-now '
  name: Foundation Smart Contract API
  slug: foundation-smart-contract-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/foundation/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/foundation/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/foundation/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.foundation.app/
- group: operate
  title: ''
  type: Releases
  url: https://github.com/f8n/fnd-protocol/releases
- group: auth
  href: https://artifacts.apis.io/foundation/security/foundation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foundation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foundation/security/foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundation-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/f8n
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foundation.app/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foundation.app/privacy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/foundation
- group: company
  title: ''
  type: Blog
  url: https://foundation.app/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/foundationapp
created: '2026-06-13'
description: Foundation is a creator-focused NFT marketplace built on Ethereum that enables digital artists to mint, showcase, and auction unique digital artworks. The platform provides a GraphQL API via The Graph protocol for querying artwork, auctions, bids, collector profiles, offers, buy-now listings, and edition drop data. Foundation smart contracts remain live on Ethereum mainnet, and the subgraph continues to index on-chain activity for programmatic access.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: Foundation was a creator-focused NFT marketplace built on Ethereum that enabled digital artists to mint, showcase, and auction unique digital artworks. The platform exposed a GraphQL API via The Graph
  name: Foundation GraphQL API
  slug: foundation-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/foundation.png
layout: provider
modified: '2026-06-13'
name: Foundation
nav: Providers
network: true
overview: 'Foundation is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include NFT, Digital Art, Marketplace, Ethereum, and Web3.


  Foundation''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 39
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 24.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.86
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 23.9
  provenance: null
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foundation/foundation-2026-06-20T181453.png
security:
- kind: domain-security
  name: Foundation Domain Security
  slug: foundation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Foundation Vulnerability Disclosure
  slug: foundation-vulnerability-disclosure
  summary_line: no policy recorded
slug: foundation
tags:
- NFT
- Digital Art
- Marketplace
- Ethereum
- Web3
- Blockchain
- Creators
- Auctions
- Collectors
website: https://www.foundation.app/
---
