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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Manifold Agentic Access
  operation_count: 2
  slug: manifold-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: Open-source Solidity smart contract framework for deploying ERC721 and ERC1155 creator-owned NFT contracts. Provides minting, metadata modification, transfer, burn, and on-chain royalty configuration.
  name: Manifold Creator Core Smart Contracts
  slug: creator-core-contracts
- description: REST API backing Manifold's Client SDK, providing product instance data and purchase preparation information for minting dApps. Used to fetch Edition and BlindMint product details, validate eligibilit
  name: Manifold Studio Apps API
  slug: studio-apps-api
- description: On-chain smart contract registry that serves as a single source of truth for NFT royalties across all major marketplaces. Provides setRoyaltyLookupAddress() to override per-contract royalty destinatio
  name: Manifold Royalty Registry
  slug: royalty-registry
- description: Smart contract system powering Manifold Gallery listings and Marketplace Widgets. Supports Auction Listings (single NFT with bidding, configurable floor price, minimum bid increment, and extension int
  name: Manifold Marketplace Contracts
  slug: marketplace-contracts
- description: JavaScript widget library for embedding NFT minting and claim flows into any website or dApp. Served from claims.manifoldxyz.dev, current version 1.16.1. Configured via data-widget (claim type) and da
  name: Manifold Claim Widgets
  slug: claim-widgets
- baseURL: https://github.com/manifoldxyz/creator-core-solidity
  baseurl_source: declared
  description: Exchange a one-time authorization code for a long-lived access token allowing server-side access to private user data.
  name: Manifold Authorization Code Grant API
  slug: manifold-authorization-code-grant-api
- baseURL: https://github.com/manifoldxyz/creator-core-solidity
  baseurl_source: declared
  description: Validate a wallet signature session token to confirm a user's wallet address server-side.
  name: Manifold Signature Grant API
  slug: manifold-signature-grant-api
artifact_total: 16
collections:
- collection_type: open
  name: Manifold OAuth2 Authentication Authorization Code Grant API
  slug: open-manifold-authorization-code-grant-api
- collection_type: open
  name: Manifold OAuth2 Authentication Authorization Code Grant Signature Grant API
  slug: open-manifold-signature-grant-api
common:
- group: agent
  href: https://artifacts.apis.io/manifold/agentic-access/manifold-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/manifold-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/manifold/security/manifold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manifold-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manifold.xyz
- group: other
  title: ''
  type: Studio
  url: https://studio.manifold.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.manifold.xyz
- group: docs
  title: ''
  type: DeveloperDocs
  url: https://docs.manifold.xyz/manifold-for-developers
- group: build
  title: ''
  type: GitHub
  url: https://github.com/manifoldxyz
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.manifold.xyz/en/
- group: company
  title: ''
  type: Blog
  url: https://manifoldxyz.substack.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/manifoldxyz
- group: other
  title: ''
  type: ContractAddresses
  url: https://docs.manifold.xyz/contracts
- group: docs
  title: ''
  type: DocsIndex
  url: https://docs.manifold.xyz/llms.txt
- group: commercial
  href: https://artifacts.apis.io/manifold/plans/manifold-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/manifold-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/manifold/rate-limits/manifold-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/manifold-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/manifold/finops/manifold-finops.yml
  title: ''
  type: FinOps
  url: finops/manifold-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/manifoldxyz/manifold-ai
created: '2026-06-13'
description: Manifold is an NFT creator tools platform that empowers artists and developers to deploy their own creator-owned smart contracts, mint NFTs, and build custom on-chain experiences without relying on platform-specific custody. Founded in 2021, Manifold provides a no-code studio (Manifold Studio) for ERC721 and ERC1155 contract deployment, open-source Creator Core smart contracts, a Royalty Registry adopted by all major NFT marketplaces, and a Client SDK for building custom minting dApps. The platform supports Ethereum Mainnet, Base, Optimism, Shape, Apechain, and Sepolia testnet. Manifold also exposes server-side authentication APIs (Signature Grant and Authorization Code Grant via oauth2.manifoldxyz.dev), a Studio Apps REST API (apps.api.manifoldxyz.dev) for product and minting data, open-source Solidity extension contracts for custom mint mechanics, and a Marketplace contract powering auction and fixed-price listings. Gas fees are the only cost for creators; Manifold charges
  no platform fees or royalties on sales.
finops:
- has_sources: false
  method: generated
  name: Manifold Finops
  primary_unit: ''
  service_category: Blockchain / Web3 Developer Tools
  slug: manifold-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/manifold.png
json_schemas:
- name: Manifold OAuth2 Authentication API Schemas
  property_count: 0
  slug: manifold-oauth2-authentication
layout: provider
modified: '2026-06-13'
name: Manifold
nav: Providers
network: true
overview: 'Manifold publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authorization Code Grant API, Signature Grant API, and 5 more. Tagged areas include NFT, Creator Tools, Smart Contracts, Blockchain, and Web3.


  The Manifold catalog on APIs.io includes 1 Spectral governance ruleset.


  Manifold''s developer surface includes documentation, GitHub presence, engineering blog, and 13 more developer resources.'
plans:
- name: Manifold Plans Pricing
  plan_count: 1
  slug: manifold-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Manifold Rate Limits
  slug: manifold-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Manifold — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: manifold-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.99
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 56.0
    developer_ergonomics: 27.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/manifold/manifold-2026-06-20T184923.png
security:
- kind: domain-security
  name: Manifold Domain Security
  slug: manifold-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: manifold
tags:
- NFT
- Creator Tools
- Smart Contracts
- Blockchain
- Web3
- Ethereum
- ERC-721
- ERC-1155
- Royalties
- Marketplace
- Minting
- OpenSea
- Base
- Optimism
website: https://manifold.xyz
---
