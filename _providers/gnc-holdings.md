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
- group: other
  href: https://artifacts.apis.io/gnc-holdings/hosts/gnc-holdings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gnc-holdings-hosts.yml
- group: build
  href: https://artifacts.apis.io/gnc-holdings/integrations/gnc-holdings-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gnc-holdings-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gnc-holdings/vendors/gnc-holdings-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gnc-holdings-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gnc-holdings/security/gnc-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gnc-holdings-domain-security.yml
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
  checked: '2026-12-09'
  detail: GNC Holdings operates retail stores and its website provides no public API documentation or contracts.
  evidence:
  - status: 307
    url: https://www.gnc.com/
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


  GNC Holdings'' developer surface includes support, engineering blog, and 14 more developer resources.'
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
random_paper: 13
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  summary_line: TLSv1.3 · DMARC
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
