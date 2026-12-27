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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/treehouse-foods/security/treehouse-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treehouse-foods-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/treehouse-foods
- group: design
  href: https://artifacts.apis.io/treehouse-foods/json-ld/treehouse-foods-context.jsonld
  title: TreeHouse Foods JSON-LD Context
  type: JSONLD
  url: json-ld/treehouse-foods-context.jsonld
- group: design
  href: https://artifacts.apis.io/treehouse-foods/vocabulary/treehouse-foods-vocabulary.yml
  title: TreeHouse Foods Vocabulary
  type: Vocabulary
  url: vocabulary/treehouse-foods-vocabulary.yml
- group: company
  title: TreeHouse Foods Website
  type: Website
  url: https://www.treehousefoods.com
- group: company
  title: About TreeHouse Foods
  type: About
  url: https://www.treehousefoods.com/company/about-us/default.aspx
- group: company
  title: TreeHouse Foods Investors
  type: InvestorRelations
  url: https://www.treehousefoods.com/investors/investor-overview/default.aspx
- group: other
  title: Annual Reports
  type: AnnualReport
  url: https://www.treehousefoods.com/investors/financials/annual-reports/default.aspx
- group: other
  title: SEC Filings
  type: SECFilings
  url: https://www.treehousefoods.com/investors/financials/sec-filings/default.aspx
- group: other
  title: 'Stock Information (NYSE: THS)'
  type: StockInformation
  url: https://www.treehousefoods.com/investors/stock-information/default.aspx
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.treehousefoods.com/privacy-policy/default.aspx
- group: other
  href: https://artifacts.apis.io/treehouse-foods/privacy/treehouse-foods-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/treehouse-foods-privacy-policy.yml
created: '2026-03-24'
description: TreeHouse Foods is one of the largest manufacturers of private label packaged foods and beverages in North America, producing snack and convenience foods for retail grocery and foodservice customers. The company is publicly traded on the NYSE (THS) and is headquartered in Oak Brook, Illinois. TreeHouse Foods produces over 1,600 SKUs across snacking, beverage, and meal preparation categories.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/treehouse-foods.png
jsonld:
- class_count: 25
  name: Treehouse Foods Context
  property_count: 0
  slug: treehouse-foods-context
layout: provider
modified: '2026-05-03'
name: TreeHouse Foods
nav: Providers
network: true
overview: 'TreeHouse Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Food Manufacturing, Fortune 1000, Consumer Packaged Goods, Private Label, and Retail.


  The TreeHouse Foods catalog on APIs.io includes 1 JSON-LD context.'
press:
- date: ''
  title: Investindustrial to take TreeHouse Foods private for $2.9B
  url: https://www.linkedin.com/posts/drew-f-74947b117_treehouse-foods-stock-pumps-23-on-investindustrial-activity-7393753085560602624-i9XH
- date: ''
  title: Treehouse Foods | THS Stock Price, Company Overview & ...
  url: https://www.forbes.com/companies/treehouse-foods/
- date: ''
  title: TreeHouse Foods To Go Private In $2.9 Billion Sale ...
  url: https://stocktwits.com/news-articles/markets/equity/why-did-treehouse-food-stock-surge-20-percent-pre-markte-today/cLPcKxcRE2P
- date: ''
  title: TreeHouse Foods and Investindustrial Announce Definitive ...
  url: https://www.prnewswire.com/news-releases/treehouse-foods-and-investindustrial-announce-definitive-acquisition-agreement-for-a-total-enterprise-value-of-2-9-billion-302609950.html
- date: ''
  title: Investindustrial Completes Acquisition of TreeHouse Foods
  url: https://www.stocktitan.net/news/THS/investindustrial-completes-acquisition-of-tree-house-e2404f5eln85.html
random_paper: 4
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.7
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/treehouse-foods/treehouse-foods-2026-10-11T131148.png
security:
- kind: domain-security
  name: TreeHouse Foods Domain Security
  slug: treehouse-foods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: treehouse-foods
tags:
- Food Manufacturing
- Fortune 1000
- Consumer Packaged Goods
- Private Label
- Retail
website: https://www.treehousefoods.com
---
