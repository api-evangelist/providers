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
  href: https://artifacts.apis.io/brown-forman/security/brown-forman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brown-forman-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Brown-Forman
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brown-forman
- group: company
  title: ''
  type: Website
  url: https://www.brown-forman.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.brown-forman.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brown-forman.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brown-forman.com/legal/terms-of-use/
- group: company
  title: ''
  type: Blog
  url: https://www.brown-forman.com/news/
created: '2026-03-23'
description: Brown-Forman Corporation is one of the largest American-owned spirits and wine companies in the world, established in 1870 and headquartered in Louisville, Kentucky. The company produces, bottles, imports, exports, markets, and sells a wide variety of alcoholic beverages under brands including Jack Daniel's, Woodford Reserve, Old Forester, Herradura, El Jimador, Slane Irish Whiskey, Benriach, Chambord, Diplomático, and Ford's Gin. Brown-Forman is traded on the NYSE under tickers BF.A and BF.B.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brown-forman.png
layout: provider
modified: '2026-04-21'
name: Brown-Forman
nav: Providers
network: true
overview: 'Brown-Forman is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Beverages, Consumer Goods, Gin, RTD, and RUM.


  Brown-Forman''s developer surface includes engineering blog and 7 more developer resources.'
press:
- date: ''
  title: LEADING TRADE ASSOCIATION EXPLORES ARITFICIAL ...
  url: https://www.prnewswire.com/news-releases/leading-trade-association-explores-aritficial-intelligence-in-the-alcohol-marketplace-302364667.html
- date: ''
  title: How Brown-Forman Is Evolving to Win the Digital Shelf
  url: https://consumergoods.com/glass-box-models-and-ai-fueled-creative-how-brown-forman-evolving-win-digital-shelf
- date: ''
  title: Leading Trade Association Explores Artificial Intelligence ...
  url: https://www.nabca.org/news-release/leading-trade-association-explores-artificial-intelligence-alcohol-marketplace
- date: ''
  title: Brown-Forman's Post
  url: https://www.linkedin.com/posts/brown-forman_brownforman-announces-chief-information-activity-7019380445414899713-HFxi
- date: ''
  title: Pernod Ricard Confirms Discussions With Brown-Forman
  url: https://aijourn.com/pernod-ricard-confirms-discussions-with-brown-forman/
random_paper: 0
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.13
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brown-forman/brown-forman-2026-06-20T173721.png
security:
- kind: domain-security
  name: Brown-Forman Domain Security
  slug: brown-forman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brown-forman
tags:
- Beverages
- Consumer Goods
- Gin
- RTD
- RUM
- Spirits
- Tequila
- Whiskey
- Fortune 1000
- Food and Beverage
website: https://www.brown-forman.com
---
