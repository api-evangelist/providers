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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documentation hosted on NetX developer portal, but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  name: Scientific Games API
  slug: scientific-games-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/scientific-games/well-known/scientific-games-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scientific-games-well-known.yml
- group: other
  href: https://artifacts.apis.io/scientific-games/hosts/scientific-games-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scientific-games-hosts.yml
- group: other
  href: https://artifacts.apis.io/scientific-games/vendors/scientific-games-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scientific-games-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.netx.net/
- group: auth
  href: https://artifacts.apis.io/scientific-games/security/scientific-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scientific-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scientificgames.com/
- group: other
  title: ''
  type: Company
  url: https://www.scientificgames.com/company/
- group: other
  title: ''
  type: Products
  url: https://www.scientificgames.com/products/
- group: company
  title: ''
  type: News
  url: https://www.scientificgames.com/news/
- group: other
  title: ''
  type: Insights
  url: https://www.scientificgames.com/insights/
- group: other
  title: ''
  type: Responsibility
  url: https://www.scientificgames.com/responsibility/
- group: company
  title: ''
  type: Careers
  url: https://www.scientificgames.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.scientificgames.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scientific-games-lottery/
- group: other
  title: ''
  type: GameGallery
  url: https://scientificgames.netx.net/portals/game-gallery/
- group: other
  title: ''
  type: ParentCompany
  url: https://bbuc.brookfield.com/
- group: other
  title: ''
  type: ProductPage
  url: https://www.scientificgames.com/products/games/
- group: other
  title: ''
  type: ProductPage
  url: https://www.scientificgames.com/products/technologies/
- group: other
  title: ''
  type: ProductPage
  url: https://www.scientificgames.com/products/digital/
- group: other
  title: ''
  type: ProductPage
  url: https://www.scientificgames.com/products/sports-betting/
- group: other
  title: ''
  type: ProductPage
  url: https://www.scientificgames.com/products/partner-services/
created: '2026-05-23'
description: 'Scientific Games is the global lottery company serving government-sponsored lotteries on six continents in 50+ countries with instant scratch games, draw-based and terminal-generated games, iLottery and mobile platforms, Central Gaming Systems (CGS), retail point-of-sale technology, sports betting solutions, loyalty/CRM, analytics, and managed/partner services. The company traces to Scientific Games Holdings (founded 1973) and was merged into Scientific Games Corporation in 2001 alongside the WMS, Bally and NYX/OpenBet acquisitions. In April 2022 the lottery business was carved out and sold to Brookfield Business Partners for $6.05 billion, taking Scientific Games private; the residual gaming and digital businesses were renamed Light & Wonder (NASDAQ/ASX: LNW), and the social casino subsidiary SciPlay (spun off via IPO in 2019) was reabsorbed and later sits within Light & Wonder. Today Scientific Games operates as an independent, Brookfield-owned, pure-play lottery technology
  and services company headquartered in Atlanta, Georgia, with instant ticket manufacturing in Alpharetta and Montreal. Scientific Games does not publish a developer portal, OpenAPI specifications, or public SDKs; customer integrations are delivered under direct contract with government lottery operators.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scientific-games.png
layout: provider
modified: '2026-07-25'
name: Scientific Games
nav: Providers
network: true
overview: 'Scientific Games is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Lottery, Lottery Technology, I Lottery, Instant Tickets, and Sports Betting.


  Scientific Games'' developer surface includes documentation, product news, and 19 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 13.3
      score: 7.8
      weight: 0.15
    base: 7.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 29.0
    catalog_earned_first_party: 0.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scientific-games/scientific-games-2026-06-20T193542.png
security:
- kind: domain-security
  name: Scientific Games Domain Security
  slug: scientific-games-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scientific-games
tags:
- Lottery
- Lottery Technology
- I Lottery
- Instant Tickets
- Sports Betting
- Government Lottery
- Gaming Systems
- Retail Technology
website: https://www.scientificgames.com/
---
