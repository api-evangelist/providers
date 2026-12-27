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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 23
common:
- group: company
  title: ''
  type: Blog
  url: https://www.brooksbrothers.com/blog/blog
- group: auth
  href: https://artifacts.apis.io/brooks-brothers/security/brooks-brothers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brooks-brothers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brooksbrothers.com/
- group: start
  title: ''
  type: Login
  url: https://www.brooksbrothers.com/login
- group: start
  title: ''
  type: Signup
  url: https://www.brooksbrothers.com/register
- group: other
  title: ''
  type: StoreLocator
  url: https://www.brooksbrothers.com/store-locator
- group: other
  title: ''
  type: Heritage
  url: https://www.brooksbrothers.com/our-heritage
- group: company
  title: ''
  type: Careers
  url: https://www.brooksbrothers.com/careers
- group: operate
  title: ''
  type: ContactUs
  url: https://www.brooksbrothers.com/customer-service
- group: other
  title: ''
  type: ParentCompany
  url: https://www.catalystbrands.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brooks-brothers
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: other
  title: ''
  type: History
  url: ''
created: '2026-05-23'
description: Brooks Brothers is a historic American clothier founded in 1818 in New York City by Henry Sands Brooks, defining classic American tailored menswear, womenswear, and boyswear. After filing Chapter 11 bankruptcy on July 8, 2020 amid the COVID-19 pandemic, the brand was acquired in September 2020 by SPARC Group, a joint venture of Authentic Brands Group and Simon Property Group. SPARC subsequently merged with JCPenney in January 2025 to form Catalyst Brands, the brand's current operating parent. Brooks Brothers operates roughly 150 retail stores plus an e-commerce presence at brooksbrothers.com.
features:
- description: Direct-to-consumer e-commerce storefront at brooksbrothers.com selling men's, women's, and boys' apparel and accessories.
  name: Online Storefront
- description: In-store made-to-measure suiting and shirting program for personalized fit and customization.
  name: Made to Measure Tailoring
- description: On-product monogramming service for shirts, accessories, and select apparel.
  name: Monogramming
- description: Locator for the brand's approximately 150 U.S. retail stores and remaining international locations.
  name: Store Locator
- description: Physical and digital gift card sales redeemable online and in-store.
  name: Gift Cards
- description: International order routing and shipping support for select markets.
  name: International Shopping
- description: Brooks Brothers customer rewards and membership program providing points and member-only benefits.
  name: Loyalty / Rewards
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brooks-brothers.png
integrations:
- description: Catalyst Brands is the current operating parent of Brooks Brothers, formed in January 2025 through the merger of SPARC Group and JCPenney.
  name: Catalyst Brands
- description: Authentic Brands Group is the brand owner of Brooks Brothers (acquired September 2020 via SPARC Group joint venture) and remains a Catalyst Brands shareholder.
  name: Authentic Brands Group
- description: Simon Property Group co-founded SPARC Group with Authentic Brands Group and acquired Brooks Brothers out of Chapter 11 in September 2020; remains a Catalyst Brands shareholder.
  name: Simon Property Group
- description: SPARC Group operated Brooks Brothers' retail and e-commerce business under license from Authentic Brands Group from 2020 until its January 2025 merger into Catalyst Brands.
  name: SPARC Group
- description: JCPenney merged with SPARC Group in January 2025 to form Catalyst Brands, joining Brooks Brothers in the same operating portfolio.
  name: JCPenney
- description: Sibling brand under the Catalyst Brands portfolio.
  name: Aéropostale
- description: Sibling brand under the Catalyst Brands portfolio.
  name: Lucky Brand
- description: Sibling brand under the Catalyst Brands portfolio.
  name: Nautica
- description: Third-party affiliate marketing network used for retail partner distribution.
  name: Rakuten Advertising
- description: Commission Junction affiliate program partner for retail partner distribution.
  name: CJ Affiliate
layout: provider
modified: '2026-10-06'
name: Brooks Brothers
nav: Providers
network: true
overview: 'Brooks Brothers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Fashion, Apparel, Menswear, and Luxury Clothing.


  Brooks Brothers'' developer surface includes engineering blog, signup flow, authentication, and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.62
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brooks-brothers/brooks-brothers-2026-06-20T173720.png
security:
- kind: domain-security
  name: Brooks Brothers Domain Security
  slug: brooks-brothers-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brooks-brothers
tags:
- Retail
- Fashion
- Apparel
- Menswear
- Luxury Clothing
use_cases:
- description: Classic American tailored clothing, dress shirts, suits, and accessories sold through stores and e-commerce.
  name: Tailored Menswear Retail
- description: Women's and boys' apparel collections extending the Brooks Brothers brand beyond its menswear core.
  name: Womenswear and Boyswear Retail
- description: Premium personalized tailoring program for suits, sport coats, and dress shirts.
  name: Made-to-Measure Suiting
- description: Brand licensing managed by Authentic Brands Group / Catalyst Brands for category and territory extensions.
  name: Heritage Brand Licensing
- description: Integrated brick-and-mortar plus e-commerce experience with buy-online / ship-from-store fulfillment.
  name: Omnichannel Retail
website: https://www.brooksbrothers.com/
---
