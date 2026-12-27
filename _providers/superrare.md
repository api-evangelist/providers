---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: SuperRare Agentic Access
  operation_count: 17
  slug: superrare-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 1
apis:
- description: SDK and CLI for programmatic management of rare.xyz creator profiles, storefronts, products, posts, social interactions, messages, analytics, and events. Uses OAuth device flow authentication with sco
  name: SuperRare Profile & Creator API
  slug: superrare-profile-creator-api
- description: 'Command-line interface and SDK for deploying ERC-721 NFT collections, minting tokens, managing reserve-price auctions, and querying tokens and collections on Ethereum Mainnet, Sepolia, Base, and Base '
  name: SuperRare Rare Protocol CLI
  slug: superrare-rare-protocol-cli
- description: Unified marketplace and auction house smart contract on Ethereum that enables reserve-price auctions, sale price listings, offer placement, and bid management for curated digital art NFTs. Supports no
  name: SuperRare Smart Contracts - The Bazaar
  slug: superrare-smart-contracts-the-bazaar
- description: SuperRare ERC-721 NFT asset contracts including shared minting contracts (SuperRareV1, SuperRareV2), creator-owned Sovereign minting contracts (Series), and curator-managed Space contracts. The Approv
  name: SuperRare Smart Contracts - Assets (ERC-721)
  slug: superrare-smart-contracts-assets-erc-721
- baseURL: https://api.superrare.com
  baseurl_source: declared
  conformant_ops: 1
  description: List, retrieve, and import NFT collections
  name: SuperRare Collections API
  slug: superrare-collections-api
- baseURL: https://api.superrare.com
  baseurl_source: declared
  description: Upload and process NFT media assets to IPFS
  name: SuperRare Media API
  slug: superrare-media-api
- baseURL: https://api.superrare.com
  baseurl_source: declared
  description: Generate and manage Merkle roots and proofs for batch operations
  name: SuperRare Merkle Roots API
  slug: superrare-merkle-roots-api
- baseURL: https://api.superrare.com
  baseurl_source: declared
  description: Retrieve token price data
  name: SuperRare Tokens API
  slug: superrare-tokens-api
- baseURL: https://api.superrare.com
  baseurl_source: declared
  description: Retrieve user profile information
  name: SuperRare Users API
  slug: superrare-users-api
- baseURL: https://beta.rare.xyz
  baseurl_source: declared
  conformant_ops: 3
  description: Search, retrieve, and manage NFT tokens and metadata
  name: SuperRare NF Ts API
  slug: superrare-nfts-api
artifact_total: 23
collections:
- collection_type: open
  name: SuperRare Marketplace Collections API
  slug: open-superrare-collections-api
- collection_type: open
  name: SuperRare Marketplace Collections Media API
  slug: open-superrare-media-api
- collection_type: open
  name: SuperRare Marketplace Collections Merkle Roots API
  slug: open-superrare-merkle-roots-api
- collection_type: open
  name: SuperRare Marketplace Collections NFTs API
  slug: open-superrare-nfts-api
- collection_type: open
  name: SuperRare Marketplace Collections Tokens API
  slug: open-superrare-tokens-api
- collection_type: open
  name: SuperRare Marketplace Collections Users API
  slug: open-superrare-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/superrare/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/superrare/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/superrare/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/superrare/pixura-contracts/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/superrare/pixura-contracts/releases
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/superrare/pixura-contracts/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/superrare/agentic-access/superrare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/superrare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/superrare/security/superrare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superrare-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.superrare.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superrare.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.superrare.com/
- group: operate
  title: ''
  type: Forums
  url: https://forum.rare.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superrare
- group: company
  title: ''
  type: Website
  url: https://superrare.com/
- group: company
  title: ''
  type: Blog
  url: https://superrare.com/magazine
- group: other
  title: ''
  type: Marketplace
  url: https://superrare.com/explore
- group: other
  title: ''
  type: Governance
  url: https://docs.superrare.com/
- group: other
  title: ''
  type: WhitePaper
  url: https://docs.superrare.com/whitepapers/master
- group: commercial
  title: ''
  type: TermsOfService
  url: https://campaigns.superrare.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@rareprotocol/rare-cli
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@rareprotocol/rare-profile
created: '2026-06-13'
description: SuperRare is a premier digital art marketplace and auction house built on Ethereum for discovering, collecting, and trading unique single-edition digital artworks as NFTs. The platform provides REST APIs, a profile/creator SDK, smart contract interfaces, and a CLI for accessing artwork metadata, artist profiles, auction data, edition information, and sales history.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superrare.png
jsonld:
- class_count: 0
  name: Apis Context
  property_count: 0
  slug: apis
layout: provider
modified: '2026-06-13'
name: SuperRare
nav: Providers
network: true
overview: 'SuperRare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Collections API, Media API, Merkle Roots API, and 7 more. Tagged areas include NFT, Digital Art, Marketplace, Ethereum, and Blockchain.


  The SuperRare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SuperRare''s developer surface includes developer portal, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 25
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: SuperRare API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 3
  slug: superrare-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    - against: base
      contribution: -1.18
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 60.6
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/superrare/superrare-2026-06-20T194728.png
security:
- kind: domain-security
  name: SuperRare Domain Security
  slug: superrare-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: superrare
tags:
- NFT
- Digital Art
- Marketplace
- Ethereum
- Blockchain
- Auctions
- Collectibles
website: https://superrare.com/
---
