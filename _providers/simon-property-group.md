---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ShopSimon is Simon's e-commerce platform integrating online and offline retail. The ShopSimon Retailer Hub provides APIs for sellers to integrate product listings, inventory data, and order management
  name: ShopSimon Retailer API
  slug: shopsimon
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/simon-property-group/plans/simon-property-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simon-property-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simon-property-group/rate-limits/simon-property-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simon-property-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simon-property-group/finops/simon-property-group-finops.yml
  title: ''
  type: FinOps
  url: finops/simon-property-group-finops.yml
- group: auth
  href: https://artifacts.apis.io/simon-property-group/security/simon-property-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simon-property-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simon-property-group/security/simon-property-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simon-property-group-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simon-property-group
- group: company
  title: ''
  type: Website
  url: https://www.simon.com
- group: company
  title: ''
  type: Website
  url: https://www.simonpropertygroup.com
- group: start
  title: ''
  type: Business Portal
  url: https://business.simon.com
- group: other
  title: ''
  type: ShopSimon
  url: https://www.shopsimon.com
- group: operate
  title: ''
  type: Seller Support
  url: https://sellersupport.shopsimon.com
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.simon.com
- group: other
  title: ''
  type: Innovation Group
  url: https://www.simonpropertygroup.com/simon-innovation-group
- group: operate
  title: ''
  type: Contact
  url: https://www.simon.com/contact
- group: other
  title: ''
  type: Annual Report
  url: https://investors.simon.com/financial-information/annual-reports
- group: company
  title: ''
  type: News
  url: https://investors.simon.com/news-releases
created: '2026-03-24'
description: 'Simon Property Group is the largest retail real estate investment trust (REIT) in the United States, owning, developing, and managing premier shopping, dining, entertainment, and mixed-use destinations. Simon''s portfolio includes an interest in 254 properties: traditional malls, premium outlets, Mills centers, lifestyle centers, and other retail properties in North America, Europe, and Asia. The company operates ShopSimon, an e-commerce platform, and Simon Innovation Group to advance retail technology innovation. Simon had trailing twelve-month revenue of approximately $6.36 billion as of 2025 and a market capitalization of approximately $67 billion.'
finops:
- has_sources: true
  method: generated
  name: Simon Property Group Finops
  primary_unit: ''
  service_category: Commercial Real Estate
  slug: simon-property-group-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simon-property-group.png
jsonld:
- class_count: 43
  name: Simon Property Group Context
  property_count: 0
  slug: simon-property-group-context
layout: provider
modified: '2026-05-02'
name: Simon Property Group
nav: Providers
network: true
overview: 'Simon Property Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Commercial Real Estate, E-Commerce, Fortune 500, Malls, and Outlet Centers.


  The Simon Property Group catalog on APIs.io includes 1 JSON-LD context.


  Simon Property Group''s developer surface includes product news and 15 more developer resources.'
plans:
- name: Simon Property Group Plans Pricing
  plan_count: 1
  slug: simon-property-group-plans-pricing
press:
- date: ''
  title: Simon® Takes Holiday Shopping to a New Level Thanks to AI
  url: https://investors.simon.com/news-releases/news-release-details/simonr-takes-holiday-shopping-new-level-thanks-ai/
- date: ''
  title: Simon Property Group has explored converting some mall ...
  url: https://www.instagram.com/p/DYShBdMFr7N/
- date: ''
  title: 'Simon Property Group - The #1 mall company in the US ...'
  url: https://quividi.com/global-case-studies/simon-property-group/
- date: ''
  title: Simon Property Group Announces the Passing of David ...
  url: https://www.prnewswire.com/news-releases/simon-property-group-announces-the-passing-of-david-simon-302722043.html
- date: ''
  title: 'Simon Property Group''s AI Strategy: Analysis of ...'
  url: https://www.klover.ai/simon-property-group-ai-strategy-analysis-of-dominance-in-real-estate-ai/
random_paper: 18
rate_limits:
- limit_count: 1
  name: Simon Property Group Rate Limits
  slug: simon-property-group-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 16.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simon-property-group/simon-property-group-2026-06-20T193930.png
security:
- kind: domain-security
  name: Simon Property Group Domain Security
  slug: simon-property-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Simon Property Group Vulnerability Disclosure
  slug: simon-property-group-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: simon-property-group
tags:
- Commercial Real Estate
- E-Commerce
- Fortune 500
- Malls
- Outlet Centers
- Real Estate
- REIT
- Retail
website: https://www.simon.com
---
