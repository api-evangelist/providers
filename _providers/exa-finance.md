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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/exa-finance/security/exa-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exa-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exa.market/
- group: start
  title: ''
  type: Portal
  url: https://exa.market/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exa.community/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.exa.community/getting-started/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exa-finance
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/EXA_Community
- group: agent
  href: https://artifacts.apis.io/exa-finance/llms/exa-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exa-finance-llms.txt
- group: agent
  href: https://artifacts.apis.io/exa-finance/well-known/exa-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exa-finance-well-known.yml
- group: design
  href: https://artifacts.apis.io/exa-finance/conformance/exa-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exa-finance-conformance.yml
- group: design
  href: https://artifacts.apis.io/exa-finance/data-model/exa-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exa-finance-data-model.yml
created: '2026-07-17'
description: 'EXA Finance is a French Web3 company, founded in 2021, that builds EXA Market — a peer-to-peer NFT and multi-asset marketplace on the Algorand blockchain. Because Algorand represents both fungible tokens and NFTs under the single ASA (Algorand Standard Asset) standard, the EXA Market protocol lets users bundle up to four assets into a "basket" and trade them in a single transaction, sell NFTs for any ASA rather than only the native ALGO token, make peer-to-peer offers, and run standard sales, normal and Dutch/reverse auctions, and multi-mints. Creators set an on-chain royalty fee of up to 15% globally against their creator address, payable in ALGO, USDC, USDT and other opted-in assets. The protocol is governed by the EXA token (ASA ID 1888888888) through the EXA Community DAO, whose EXRC/EXIP proposal lifecycle is modeled on Uniswap, dYdX, Tinyman and Blur. EXA raised a $2M seed round in January 2022 with Speedinvest, Lemniscap, Big Brain Holdings, Borderless Capital, Encode
  Club, Meld Ventures, 11-11 DG Partners and 0x Ventures. EXA Market publishes no public HTTP/REST API: its programmable surface is on-chain Algorand smart contracts (listing, offer and auction contracts, published as TEAL approval programs), reached through standard Algorand algod and indexer node APIs and the Algorand SDKs.'
image: https://exa.market/icon-256x256.png
layout: provider
modified: '2026-07-20'
name: Exa Finance
nav: Providers
network: true
overview: 'Exa Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Web3, NFT, and Marketplace.


  Exa Finance''s developer surface includes developer portal, documentation, getting-started guide, and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 14.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.81
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exa-finance/exa-finance-2026-07-25T213826.png
security:
- kind: domain-security
  name: Exa Finance Domain Security
  slug: exa-finance-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: exa-finance
tags:
- Company
- Blockchain
- Web3
- NFT
- Marketplace
- Algorand
- Smart Contracts
- Decentralized Finance
- Governance
- Digital Assets
website: https://exa.market/
---
