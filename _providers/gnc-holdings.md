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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/gnc-holdings/security/gnc-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gnc-holdings-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gnc-holdings/llms/gnc-holdings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gnc-holdings-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.gnc.com/
- group: company
  title: ''
  type: About
  url: https://www.gnc.com/about-gnc/about-us.html
- group: operate
  title: ''
  type: Support
  url: https://www.gnc.com/help-center.html
- group: company
  title: ''
  type: Blog
  url: https://www.gnc.com/learn
- group: operate
  title: ''
  type: Press Releases
  url: https://www.gnc.com/learn/newsroom
- group: other
  title: ''
  type: Stores
  url: https://stores.gnc.com/
- group: company
  title: ''
  type: Careers
  url: https://myjobs.adp.com/gnc/cx
- group: other
  title: ''
  type: Affiliate
  url: https://www.gnc.com/affiliate.html
- group: other
  title: ''
  type: Franchise
  url: https://gncfranchising.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gnc.com/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gnc.com/help/safety-security-privacy.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gnc
coverage:
  checked: '2026-09-12'
  detail: GNC is a physical-goods supplement retailer with no developer surface of any kind — api.gnc.com and developer.gnc.com do not resolve, none of the 3,819 URLs in its own sitemap is a developer or API page, and every /.well-known/ path plus /apis.json, /openapi.json and /llms.txt returns 404 on www.gnc.com, stores.gnc.com and gncfranchising.com; its storefront runs on Salesforce Commerce Cloud and its store locator on Yext, but neither vendor contract is published by GNC.
  evidence:
  - status: 404
    url: https://www.gnc.com/apis.json
  - status: 404
    url: https://www.gnc.com/llms.txt
  - status: 404
    url: https://www.gnc.com/.well-known/agent-card.json
  - status: 404
    url: https://www.gnc.com/.well-known/api-catalog
  - status: 404
    url: https://stores.gnc.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-03-24'
description: GNC Holdings, LLC (General Nutrition Centers) is an American specialty retailer of health, wellness, and performance products including vitamins, minerals, herbal supplements, sports nutrition, diet, and energy products. Founded in 1935 and headquartered in Pittsburgh, Pennsylvania, GNC is a wholly owned subsidiary of Harbin Pharmaceutical Group following its 2020 acquisition. The company operates owned and franchised retail locations, online stores, and retail partnerships across approximately 50 countries.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gnc-holdings.png
layout: provider
modified: '2026-09-12'
name: GNC Holdings
nav: Providers
network: true
overview: 'GNC Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Diet, Health, Nutrition, Retail, and Sports Nutrition.


  GNC Holdings'' developer surface includes support, engineering blog, and 12 more developer resources.'
press:
- date: ''
  title: GNC Becomes First Major Retailer to Launch GLP-1 ...
  url: https://www.prnewswire.com/news-releases/gnc-becomes-first-major-retailer-to-launch-glp-1-support-program-302129429.html
- date: ''
  title: GNC Holdings Inc.
  url: https://www.nytimes.com/topic/company/gnc-holdings-inc
- date: ''
  title: GNC reports sale of substantially of its assets to Harbin ...
  url: https://www.torys.com/work/2020/10/gnc-reports-sale-of-substantially-of-its-assets-to-harbin-pharmaceutical
- date: ''
  title: XBRL Viewer
  url: https://www.sec.gov/ix?doc=/Archives/edgar/data/1502034/000119312520144118/d882272d8k.htm
- date: ''
  title: Nutrient Content Market Hits New High | Major Giants GNC
  url: https://www.openpr.com/news/4412307/nutrient-content-market-hits-new-high-major-giants-gnc
random_paper: 17
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gnc-holdings/gnc-holdings-2026-06-20T181935.png
security:
- kind: domain-security
  name: GNC Holdings Domain Security
  slug: gnc-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gnc-holdings
tags:
- Diet
- Health
- Nutrition
- Retail
- Sports Nutrition
- Supplements
- Vitamins
- Wellness
- Fortune 1000
website: https://www.gnc.com/
---
