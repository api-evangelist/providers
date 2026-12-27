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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Access-controlled trading API for the Figure Markets exchange (EP3 matching engine on Provenance Blockchain) covering markets, trading, and account operations. Requires authentication; no public OpenA
  name: Figure Markets Exchange API
  slug: figure-markets-exchange-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.figuremarkets.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.figuremarkets.com/c/signup/personal
- group: start
  title: ''
  type: Login
  url: https://www.figuremarkets.com/c/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.figuremarkets.com/exchange/fees/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.figuremarkets.com/disclosures/
- group: company
  title: ''
  type: Blog
  url: https://www.figure.com/blog/tag/crypto/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/figuremarkets
- group: agent
  href: https://artifacts.apis.io/figure-markets/llms/figure-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/figure-markets-llms.txt
- group: auth
  href: https://artifacts.apis.io/figure-markets/security/figure-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/figure-markets-domain-security.yml
- group: design
  href: https://artifacts.apis.io/figure-markets/conformance/figure-markets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/figure-markets-conformance.yml
- group: other
  href: https://artifacts.apis.io/figure-markets/eligibility/figure-markets-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/figure-markets-eligibility.yml
created: '2026-07-17'
description: Figure Markets is a blockchain-native digital-asset marketplace built on the Provenance Blockchain that lets individuals and institutions trade, borrow against, and earn yield on crypto and real-world assets from a single account. Its exchange runs on Connamara's EP3 matching engine with FIX and REST APIs, offering a central limit order book for crypto (BTC, ETH, and more), equities, bonds, alternative assets, and YLDS, the first SEC-registered yielding stablecoin. Products include Figure Exchange (pro trading), crypto-backed loans, Democratized Prime (HELOC-backed yield), and self-custodied wallets, bridging traditional order-book finance with on-chain clearing and settlement. The company is backed by DCM Ventures. The trading API is served from api.figuremarkets.com and is access-controlled; no public OpenAPI is currently published.
image: https://www.datocms-assets.com/33246/1775661796-markets-logo-512.png
layout: provider
modified: '2026-07-19'
name: Figure Markets
nav: Providers
network: true
overview: 'Figure Markets is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Cryptocurrency, Digital Assets, and Exchange.


  Figure Markets'' developer surface includes signup flow, pricing, engineering blog, and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.6
      score: 17.0
      weight: 0.15
    base: 14.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 14.4
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/figure-markets/figure-markets-2026-07-25T214442.png
security:
- kind: domain-security
  name: Figure Markets Domain Security
  slug: figure-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: figure-markets
tags:
- Company
- Fintech
- Cryptocurrency
- Digital Assets
- Exchange
- Trading
- Blockchain
- Lending
- Stablecoins
- Provenance Blockchain
website: https://www.figuremarkets.com/
---
