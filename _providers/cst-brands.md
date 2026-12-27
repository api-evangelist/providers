---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: company
  title: ''
  type: Website
  url: https://www.cst-brands.com
- group: company
  title: Alimentation Couche-Tard (Acquirer)
  type: AcquirerWebsite
  url: https://corporate.couche-tard.com/
- group: company
  title: Circle K (Successor Brand)
  type: BrandWebsite
  url: https://www.circlek.com/
created: '2026-03-24'
description: CST Brands was an independent retailer of motor fuels and convenience merchandise headquartered in San Antonio, Texas, operating under the Corner Store and other brands. CST Brands was acquired by Alimentation Couche-Tard in 2017 and integrated into the Circle K convenience store network. The company does not currently expose a public developer API; this repository exists for historical reference and to track any future API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cst-brands.png
layout: provider
modified: '2026-04-28'
name: CST Brands
nav: Providers
network: true
overview: CST Brands is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Convenience Retail, Fuel Retail, Acquired, and Historical.
press:
- date: ''
  title: Press Releases
  url: https://www.ftc.gov/news-events/news/press-releases?initialSessionID=133-7900993-3289430&page=130
- date: ''
  title: Canada's Couche-Tard to buy Texas-based CST Brands in ...
  url: https://www.reuters.com/article/business/canadas-couche-tard-to-buy-texas-based-cst-brands-in-44-billion-deal-idUSKCN10X11Z/
- date: ''
  title: CST Brands Investor Slams $4.4B Takeover By Couche-Tard
  url: https://www.law360.com/articles/846110/cst-brands-investor-slams-4-4b-takeover-by-couche-tard
- date: ''
  title: CST Brands Inc. On CreditWatch Negative Following
  url: https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/1572628
- date: ''
  title: Couche-Tard Announces Definitive Merger Agreement with ...
  url: https://www.prnewswire.com/news-releases/couche-tard-announces-definitive-merger-agreement-with-cst-brands-inc-590890761.html
random_paper: 9
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.67
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 1.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: cst-brands
tags:
- Convenience Retail
- Fuel Retail
- Acquired
- Historical
website: https://www.cst-brands.com
---
