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
artifact_total: 17
common:
- group: auth
  href: https://artifacts.apis.io/chicos-fas/security/chicos-fas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chicos-fas-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chico-s-fas-inc
- group: company
  title: Chicos
  type: Website
  url: https://www.chicos.com
- group: other
  title: ''
  type: CorporateSite
  url: https://www.chicosfas.com
- group: other
  title: KnitWell Group
  type: ParentOrganization
  url: https://knitwellgroup.com
- group: other
  title: White House Black Market
  type: BrandSite
  url: https://www.whitehouseblackmarket.com
- group: other
  title: Soma
  type: BrandSite
  url: https://www.soma.com
- group: company
  title: ''
  type: Careers
  url: https://jobs.chicos.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.chicosfas.com
- group: company
  title: ''
  type: Newsroom
  url: https://newsroom.chicosfas.com
- group: other
  title: ''
  type: Sustainability
  url: https://www.chicosfas.com/corporate-responsibility
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chicos.com/store/privacy_policy.jsp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chicos.com/store/terms_conditions.jsp
- group: other
  title: Chicos Rewards
  type: LoyaltyProgram
  url: https://www.chicos.com/store/rewards.jsp
- group: other
  title: Brands
  type: Brands
  url: ''
- group: company
  title: Partnerships
  type: Partnerships
  url: ''
created: '2026-03-23'
description: Chico's FAS, Inc. is an American women's specialty retailer headquartered in Fort Myers, Florida, operating and franchising stores and websites under the Chico's, White House Black Market, and Soma brands. The company is a leading omni-channel specialty retailer of private branded sophisticated, casual-to-dressy clothing, intimates, sleepwear, and related accessories, with more than 1,400 retail and outlet stores in the United States and a substantial e-commerce footprint. Chico's FAS is part of the KnitWell Group portfolio. Chico's FAS does not currently publish a public consumer-facing developer API; partner integrations are coordinated through corporate channels and the loyalty/credit card partnership with Synchrony and Mastercard.
features:
- name: Omni-Channel Retail
- name: E-Commerce Storefronts
- name: Brick-and-Mortar Boutiques
- name: Outlet Stores
- name: Loyalty Rewards Program
- name: Co-Branded Credit Card (Synchrony/Mastercard)
- name: Buy Online Pickup in Store
- name: Style Connect Personal Stylists
- name: Mobile Apps
- name: Catalog Marketing
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chicos-fas.png
layout: provider
modified: '2026-04-23'
name: Chico's FAS
nav: Providers
network: true
overview: Chico's FAS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Apparel, Chicos, E-Commerce, Fort Myers, and Intimates.
press:
- date: ''
  title: Chico's FAS, Inc. Reports Second Quarter Results
  url: https://retail-today.com/chicos-fas-inc-reports-second-quarter-results-2/
- date: ''
  title: 'Press Release: Chico''s FAS, Inc. Announces Innovation ...'
  url: https://www.bounteous.com/insights/2022/08/09/chicos-fas-inc-announces-innovation-driven-partnership-bounteous/
- date: ''
  title: Chico's FAS partners with First Insight
  url: https://www.firstinsight.com/press-releases/chicos-fas-partners-with-first-insight
- date: ''
  title: Chico's FAS Sold to Private Equity Firm, CEO to Depart
  url: https://www.mytotalretail.com/article/chicos-fas-sold-to-private-equity-firm-ceo-molly-langenstein-to-depart/
- date: ''
  title: Sycamore Partners Completes Acquisition of Chico's FAS, ...
  url: https://www.prnewswire.com/news-releases/sycamore-partners-completes-acquisition-of-chicos-fas-inc-302027189.html
random_paper: 32
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.78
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chicos-fas/chicos-fas-2026-06-20T174307.png
security:
- kind: domain-security
  name: Chico's FAS Domain Security
  slug: chicos-fas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chicos-fas
tags:
- Apparel
- Chicos
- E-Commerce
- Fort Myers
- Intimates
- KnitWell Group
- Loyalty
- Omnichannel
- Retail
- Soma
- Specialty Retail
- Sleepwear
- Women
- White House Black Market
- Fortune 1000
use_cases:
- name: Women's Apparel Retail
- name: Intimates and Sleepwear Retail
- name: Loyalty and Customer Retention
- name: Omni-Channel Order Management
- name: Personalized Styling Services
- name: Vendor and Wholesale Partnerships
website: https://www.chicos.com
---
