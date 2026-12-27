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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ann Taylor and LOFT (formerly Ascena brands, now owned by Sycamore Partners) operate e-commerce platforms with standard retail APIs for product catalog, order management, loyalty programs, and custome
  name: Ann Taylor / LOFT E-Commerce Platform
  slug: ann-taylor-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/ascena-retail-group/plans/ascena-retail-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ascena-retail-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ascena-retail-group/rate-limits/ascena-retail-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ascena-retail-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ascena-retail-group/finops/ascena-retail-group-finops.yml
  title: ''
  type: FinOps
  url: finops/ascena-retail-group-finops.yml
- group: auth
  href: https://artifacts.apis.io/ascena-retail-group/security/ascena-retail-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ascena-retail-group-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ascena-retail-group-inc-
- group: start
  title: Ann Taylor Website
  type: Portal
  url: https://www.anntaylor.com/
- group: start
  title: LOFT Website
  type: Portal
  url: https://www.loft.com/
created: '2024-12-03'
description: Ascena Retail Group was a specialty apparel retailer that operated multiple women's and tween-girl clothing brands through retail stores, outlets, and e-commerce. The company operated brands including Ann Taylor, LOFT, Lane Bryant, Catherines, Cacique, and others. Ascena filed for Chapter 11 bankruptcy in July 2020 and sold off its brands. Ann Taylor and LOFT were acquired by Sycamore Partners in 2020 and continue to operate. Lane Bryant and Catherines were also sold to new owners. The company did not expose a public developer API during its operation. Current API resources, if any, exist under the successor brand owners.
features:
- description: Ascena operated multiple fashion brands targeting different women's and tween demographics through retail stores, outlet locations, and e-commerce channels.
  name: Multi-Brand Retail Operations
- description: Brand-specific loyalty and rewards programs for frequent shoppers across Ann Taylor, LOFT, Lane Bryant, and other brands.
  name: Loyalty Programs
- description: Integrated in-store and online shopping experiences across all Ascena brands, including ship-from-store and buy-online-pickup-in-store.
  name: Omnichannel Commerce
finops:
- has_sources: true
  method: generated
  name: Ascena Retail Group Finops
  primary_unit: ''
  service_category: Retail / Apparel
  slug: ascena-retail-group-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ascena-retail-group.png
integrations:
- description: Ann Taylor and LOFT were acquired by Sycamore Partners in 2020 following Ascena's bankruptcy filing.
  name: Sycamore Partners
layout: provider
modified: '2026-04-19'
name: Ascena Retail Group
nav: Providers
network: true
overview: 'Ascena Retail Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Fashion, Apparel, and E-Commerce.


  Ascena Retail Group''s developer surface includes developer portal and 6 more developer resources.'
plans:
- name: Ascena Retail Group Plans Pricing
  plan_count: 1
  slug: ascena-retail-group-plans-pricing
press:
- date: ''
  title: 'Ascena Retail Group: A Case For Community And Finding ...'
  url: https://www.cshub.com/case-studies/case-studies/ascena-retail-group-a-case-for-community-and-finding-strength-in-numbers
- date: ''
  title: Justice Extends Relationship with First Insight
  url: https://www.firstinsight.com/press-releases/justice-extends-relationship-2018
- date: ''
  title: ascena Retail Group, Inc. To Acquire ANN INC. For $47 ...
  url: https://www.prnewswire.com/news-releases/ascena-retail-group-inc-to-acquire-ann-inc-for-47-per-share-in-accretive-transaction-300084673.html
- date: ''
  title: ascena retail group, Belk Join Profitect for Executive Panel on ...
  url: https://www.einpresswire.com/article/426784812/ascena-retail-group-belk-join-profitect-for-executive-panel-on-artificial-intelligence-machine-learning-prescriptive-analytics-at-nrf-2018
- date: ''
  title: Ascena Retail Group ICT Spend & Tech Priorities - GlobalData
  url: https://www.globaldata.com/company-profile/ascena-retail-group-inc/premium-data/ict-spend-tech-priorities/?scalar=true&pid=77422&sid=27
random_paper: 27
rate_limits:
- limit_count: 1
  name: Ascena Retail Group Rate Limits
  slug: ascena-retail-group-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 10.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 9.1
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
screenshot: https://apis.io/screenshots/ascena-retail-group/ascena-retail-group-2026-06-20T172457.png
security:
- kind: domain-security
  name: Ascena Retail Group Domain Security
  slug: ascena-retail-group-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: ascena-retail-group
tags:
- Retail
- Fashion
- Apparel
- E-Commerce
use_cases:
- description: Customers shop for women's and tween apparel across Ascena brand stores and e-commerce platforms.
  name: Fashion Retail Shopping
- description: Repeat customers earn and redeem rewards points through brand loyalty programs.
  name: Loyalty and Rewards
website: https://www.anntaylor.com/
---
