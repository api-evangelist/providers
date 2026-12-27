---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: LooksRare Agentic Access
  operation_count: 10
  slug: looksrare-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- description: Retrieve token and order activity events from the LooksRare marketplace including LIST, SALE, OFFER, CANCEL_LIST, and CANCEL_OFFER event types. GET /v2/events supports filtering by collection address,
  name: LooksRare Events API
  slug: events-api
- description: 'Retrieve NFT token metadata including token details, collection information, and token attributes for any token indexed by LooksRare. GET /v1/tokens accepts a collection contract address and token ID '
  name: LooksRare Tokens API
  slug: tokens-api
- description: Retrieve collection-level data for NFT collections indexed on LooksRare. Endpoints return Collection objects including logoURI, bannerURI, and collection statistics. The /v2/collections/seaport endpoi
  name: LooksRare Collections API
  slug: collections-api
- baseURL: https://api.looksrare.org/api
  baseurl_source: declared
  description: Retrieve NFT collection-level metadata, statistics, and integration eligibility.
  name: LooksRare Collections API
  slug: looksrare-collections-api
- baseURL: https://api.looksrare.org/api
  baseurl_source: declared
  description: Retrieve token and order activity events from the LooksRare marketplace, including listings, sales, offers, and cancellations.
  name: LooksRare Events API
  slug: looksrare-events-api
- baseURL: https://api.looksrare.org/api
  baseurl_source: declared
  description: Read and write NFT maker orders in the LooksRare V2 off-chain order book. Supports both standard (specific token) and collection-wide strategies for asks (listings) and bids (offers).
  name: LooksRare Orders API
  slug: looksrare-orders-api
- baseURL: https://api.looksrare.org/api
  baseurl_source: declared
  description: Endpoints specific to the LooksRare Seaport integration, enabling Seaport-compatible orders and events while earning LooksRare rewards.
  name: LooksRare Seaport API
  slug: looksrare-seaport-api
- baseURL: https://api.looksrare.org/api
  baseurl_source: declared
  description: Retrieve NFT token metadata including collection information and on-chain attribute traits.
  name: LooksRare Tokens API
  slug: looksrare-tokens-api
artifact_total: 21
collections:
- collection_type: open
  name: LooksRare Public Collections API
  slug: open-looksrare-collections-api
- collection_type: open
  name: LooksRare Public Collections Events API
  slug: open-looksrare-events-api
- collection_type: open
  name: LooksRare Public Collections Orders API
  slug: open-looksrare-orders-api
- collection_type: open
  name: LooksRare Public Collections Seaport API
  slug: open-looksrare-seaport-api
- collection_type: open
  name: LooksRare Public Collections Tokens API
  slug: open-looksrare-tokens-api
common:
- group: agent
  href: https://artifacts.apis.io/looksrare/agentic-access/looksrare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/looksrare-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/looksrare/security/looksrare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/looksrare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/looksrare/authentication/looksrare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/looksrare-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://looksrare.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.looksrare.org/developers/welcome
- group: start
  title: ''
  type: Portal
  url: https://looksrare.dev
- group: operate
  title: ''
  type: ChangeLog
  url: https://looksrare.dev/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LooksRare
- group: build
  title: LooksRare SDK v2 (TypeScript)
  type: SDKs
  url: https://github.com/LooksRare/sdk-v2
- group: build
  title: '@looksrare/sdk-v2 (npm)'
  type: SDKs
  url: https://www.npmjs.com/package/@looksrare/sdk-v2
- group: operate
  title: Developer Discord
  type: Discord
  url: https://discord.gg/LooksRareDevelopers
- group: company
  title: ''
  type: Twitter
  url: https://x.com/LooksRare
- group: company
  title: ''
  type: Blog
  url: https://docs.looksrare.org/blog
- group: docs
  title: LooksRare V2 Protocol Overview
  type: ProtocolDocs
  url: https://docs.looksrare.org/developers/protocol/looksrare-v2-protocol-overview
- group: commercial
  href: https://artifacts.apis.io/looksrare/plans/looksrare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/looksrare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/looksrare/rate-limits/looksrare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/looksrare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/looksrare/finops/looksrare-finops.yml
  title: ''
  type: FinOps
  url: finops/looksrare-finops.yml
- group: design
  href: https://artifacts.apis.io/looksrare/json-ld/looksrare.jsonld
  title: ''
  type: JSONLD
  url: json-ld/looksrare.jsonld
created: '2026-06-13'
description: LooksRare is a community-first NFT marketplace built on Ethereum that rewards traders, collectors, and creators with LOOKS token incentives. The platform operates an off-chain order book with on-chain settlement via the LooksRare V2 protocol (and Seaport integration), supporting standard and collection-wide orders for ERC-721 and ERC-1155 tokens. The public REST API exposes read and write access to orders, events (listings, sales, offers, cancellations), token metadata, and collection data across Ethereum Mainnet and the Sepolia testnet. API access is free with attribution; a mainnet API key is required for write operations such as order creation.
finops:
- has_sources: false
  method: generated
  name: LooksRare Finops
  primary_unit: ''
  service_category: API
  slug: looksrare-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/looksrare.png
jsonld:
- class_count: 62
  name: Looksrare Context
  property_count: 5
  slug: looksrare
layout: provider
modified: '2026-06-13'
name: LooksRare
nav: Providers
network: true
overview: 'LooksRare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Collections API, Events API, Orders API, and 5 more. Tagged areas include NFT, Marketplace, Ethereum, Web3, and Order.


  The LooksRare catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LooksRare''s developer surface includes authentication, documentation, developer portal, changelog, engineering blog, and 13 more developer resources.'
plans:
- name: LooksRare Plans Pricing
  plan_count: 2
  slug: looksrare-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: LooksRare Rate Limits
  slug: looksrare-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: LooksRare API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: looksrare-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.54
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 67.0
    developer_ergonomics: 44.2
    discoverability: 68.3
    operational_transparency: 26.2
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/looksrare/looksrare-2026-06-20T184713.png
security:
- kind: authentication
  name: LooksRare Authentication
  slug: looksrare-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LooksRare Domain Security
  slug: looksrare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: looksrare
tags:
- NFT
- Marketplace
- Ethereum
- Web3
- Order
- Collection
- Tokens
- Event
- ERC-721
- ERC-1155
- Seaport
- Community
website: https://looksrare.org
---
