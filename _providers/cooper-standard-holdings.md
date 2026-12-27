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
  href: https://artifacts.apis.io/cooper-standard-holdings/security/cooper-standard-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cooper-standard-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cooperstandard.com/
- group: company
  title: ''
  type: About
  url: https://www.cooperstandard.com/about
- group: other
  title: ''
  type: Products
  url: https://www.cooperstandard.com/products
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.cooperstandard.com/
- group: company
  title: ''
  type: News
  url: https://www.cooperstandard.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.cooperstandard.com/careers
- group: other
  title: ''
  type: Suppliers
  url: https://www.cooperstandard.com/Supplier_Public_Data
- group: operate
  title: ''
  type: Contact
  url: https://www.cooperstandard.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cooperstandard.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cooperstandard.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cooper-standard-automotive
- group: other
  href: https://artifacts.apis.io/cooper-standard-holdings/privacy/cooper-standard-holdings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cooper-standard-holdings-privacy-policy.yml
created: '2026-03-23'
description: Cooper Standard Holdings is a global automotive supplier headquartered in Northville, Michigan, that designs, engineers, manufactures, and sells sealing systems, fuel and brake delivery systems, and fluid transfer systems for global automotive original equipment manufacturers including Ford, General Motors, Stellantis, and Volkswagen. The company operates in approximately 20 countries with around 32,000 employees and is publicly traded on the New York Stock Exchange under the ticker CPS. Cooper Standard does not publish a public developer program or REST APIs. Its digital presence centers on corporate, investor, supplier, and careers websites.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cooper-standard-holdings.png
layout: provider
modified: '2026-04-28'
name: Cooper Standard Holdings
nav: Providers
network: true
overview: 'Cooper Standard Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Brake Systems, Components, Fluid Transfer, and Fuel Systems.


  Cooper Standard Holdings'' developer surface includes product news and 12 more developer resources.'
press:
- date: ''
  title: CS News
  url: https://ir.cooperstandard.com/press-releases?o=200
- date: ''
  title: Cooper Standard appoints Venkat as SVP and chief IT and ...
  url: https://www.investing.com/news/company-news/cooper-standard-appoints-venkat-as-svp-and-chief-it-and-ai-officer-93CH-4245777
- date: ''
  title: Cooper Standard Elevates Venkat to Senior Vice President ...
  url: https://www.prnewswire.com/news-releases/cooper-standard-elevates-venkat-to-senior-vice-president-chief-information-technology-and-ai-officer-302560998.html
- date: ''
  title: CS News
  url: https://ir.cooperstandard.com/press-releases?l=5&o=220
- date: ''
  title: Cooper-Standard Holdings Stock Price, News & Analysis
  url: https://www.stocktitan.net/overview/CPS/
random_paper: 3
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cooper-standard-holdings/cooper-standard-holdings-2026-06-20T175010.png
security:
- kind: domain-security
  name: Cooper Standard Holdings Domain Security
  slug: cooper-standard-holdings-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cooper-standard-holdings
tags:
- Automotive
- Brake Systems
- Components
- Fluid Transfer
- Fuel Systems
- Manufacturing
- OEM Supplier
- Sealing Systems
- Tier 1 Supplier
website: https://www.cooperstandard.com/
---
