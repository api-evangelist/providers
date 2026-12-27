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
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/whole-foods-market/security/whole-foods-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whole-foods-market-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whole-foods-market
- group: company
  title: ''
  type: Website
  url: https://www.wholefoodsmarket.com
- group: other
  title: ''
  type: ParentCompany
  url: https://www.amazon.com
- group: start
  title: ''
  type: SupplierPortal
  url: https://www.wholefoodsmarket.com/company-info/information-potential-suppliers
- group: build
  title: ''
  type: EDIIntegration
  url: https://www.stacksync.com/edi/whole-foods-market
- group: start
  title: ''
  type: VendorReportingPortal
  url: https://www.gocrisp.com/catalog/whole-foods-vendor-reporting-portal
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Whole_Foods_Market
- group: build
  title: ''
  type: Integrations
  url: https://www.wholefoodsmarket.com/app
created: '2026-03-24'
description: Whole Foods Market is an American multinational supermarket chain owned by Amazon, exclusively selling products free from hydrogenated fats and artificial colors, flavors, and preservatives. Acquired by Amazon in 2017, Whole Foods integrates with Amazon Prime for delivery, pickup, and member discounts. Supplier integrations are handled through EDI (Electronic Data Interchange) and the Whole Foods Supplier Portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whole-foods-market.png
json_schemas:
- name: Whole Foods Market EDI 850 Purchase Order
  property_count: 10
  slug: whole-foods-market-edi-850
- name: Whole Foods Market Product
  property_count: 18
  slug: whole-foods-market-product
jsonld:
- class_count: 28
  name: Whole Foods Market Context
  property_count: 5
  slug: whole-foods-market-context
layout: provider
modified: '2026-05-03'
name: Whole Foods Market
nav: Providers
network: true
overview: 'Whole Foods Market is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Grocery, Supermarket, Organic, Natural Foods, and Retail.


  The Whole Foods Market catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
press:
- date: ''
  title: Why Amazon's Whole Foods experiment may fail
  url: https://www.linkedin.com/posts/chriswaltonretail_amazons-whole-foods-market-foods-experiment-activity-7394378549425561600-p5rS
- date: ''
  title: Mill and Amazon team up to launch industry-first food ...
  url: https://www.prnewswire.com/news-releases/mill-and-amazon-team-up-to-launch-industry-first-food-waste-innovation-at-whole-foods-market-stores-302642994.html
- date: ''
  title: 'Amazon Buying Whole Foods Market: Inside A Game- ...'
  url: https://www.constellationr.com/insights/news/amazon-buying-whole-foods-market-inside-game-changing-move-retail
- date: ''
  title: Whole Foods to launch in-store food waste infrastructure
  url: https://www.grocerydive.com/news/whole-foods-market-amazon-mill-industries-in-store-on-site-food-waste-technology-sustainability/808122/
- date: ''
  title: Whole Foods Market and Amazon unite for one-stop ...
  url: https://www.aboutamazon.com/news/retail/whole-foods-household-essentials-amazon
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Whole Foods Market — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: whole-foods-market-jsonschema-spectral-rules
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 9.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.3
    catalog_earned_first_party: 0.0
    catalog_gap: 76.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/whole-foods-market/whole-foods-market-2026-06-20T201448.png
security:
- kind: domain-security
  name: Whole Foods Market Domain Security
  slug: whole-foods-market-domain-security
  summary_line: TLSv1.3 · DMARC
slug: whole-foods-market
tags:
- Grocery
- Supermarket
- Organic
- Natural Foods
- Retail
- Amazon
- Fortune 500
website: https://www.wholefoodsmarket.com
---
