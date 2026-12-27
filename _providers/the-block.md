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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Request-only REST API for searching and retrieving current and historical crypto news coverage from The Block, returned as JSON filtered by keyword, topic, article length, and publication date (up to '
  name: The Block News API
  slug: the-block-news-api
- description: Access to The Block's web3 fundraising and deals database - company and investor profiles and deal-level funding data. Licensed to Block Pro subscribers; no public OpenAPI is published.
  name: The Block Deals / Funding API
  slug: the-block-deals-api
- description: Programmatic access to The Block's library of proprietary blockchain and ecosystem datasets and charts. Licensed to Block Pro subscribers; no public OpenAPI is published.
  name: The Block Ecosystems / Data API
  slug: the-block-ecosystems-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.theblock.co/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.theblock.co/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.theblock.co
- group: start
  title: ''
  type: Portal
  url: https://www.theblock.pro/
- group: company
  title: ''
  type: Blog
  url: https://www.theblock.co/latest
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheBlockCrypto
- group: start
  title: ''
  type: SignUp
  url: https://go.theblock.co/pro-demo-request
- group: start
  title: ''
  type: Login
  url: https://www.theblock.pro/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theblock.co/terms-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theblock.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/the-block/security/the-block-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-block-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/the-block/terms/the-block-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-block-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-block/privacy/the-block-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-block-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-block/eligibility/the-block-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-block-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/the-block/ai-preferences/the-block-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/the-block-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/the-block/data-license/the-block-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-block-data-license.yml
created: '2026-07-17'
description: The Block is a New York-based digital-assets research, analysis, and news brand founded in 2018, covering cryptocurrency, blockchain, and Web3 markets. Its subscription platform, The Block Pro, packages breaking news, in-depth research, proprietary datasets, and venture-funding intelligence for professional investors, funds, and enterprises. The Block Pro also exposes a set of license-gated APIs - a real-time News API (REST, request-only, JSON), a Deals/Funding API, an Ecosystems/Data API, and a WebSocket news stream - available only to organizations holding a Block Pro subscription. The APIs have no public developer portal or OpenAPI definition; access and technical documentation are arranged through The Block's client-services team.
image: https://avatars.githubusercontent.com/u/44381976?v=4
layout: provider
modified: '2026-10-06'
name: The Block
nav: Providers
network: true
overview: 'The Block is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Digital Assets, News, and Market Data.


  The Block''s developer surface includes engineering blog, developer portal, signup flow, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.62
      facet: regulatory
      mean: 20.6
      score: 16.5
      weight: 0.15
    base: 18.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-block/the-block-2026-09-02T163324.png
security:
- kind: domain-security
  name: The Block Domain Security
  slug: the-block-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: the-block
tags:
- Company
- Cryptocurrency
- Digital Assets
- News
- Market Data
- Research
- Web3
- Blockchain
- Financial Data
- Media
website: https://www.theblock.co
---
