---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.avonworldwide.com/news
- group: company
  title: ''
  type: Website
  url: https://www.avonworldwide.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avon/
- group: auth
  href: https://artifacts.apis.io/avon-products/security/avon-products-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avon-products-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/avon-products/plans/avon-products-plans-pricing.yml
  title: Plans and pricing
  type: Plans
  url: plans/avon-products-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/avon-products/rate-limits/avon-products-rate-limits.yml
  title: Rate limits
  type: RateLimits
  url: rate-limits/avon-products-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/avon-products/llms/avon-products-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/avon-products-llms.txt
coverage:
  checked: '2026-09-18'
  detail: Avon Products is a direct-selling beauty manufacturer whose corporate site avonworldwide.com has no developer, API or docs page; its old corporate domain avon-products.com is a GoDaddy for-sale parking page and developer.avon.com no longer resolves, while the only Avon-branded contract found — a Springfox Swagger at api.avon.com — is served by The Avon Company (Avon North America, LG H&H until Regent's September 2026 purchase), a separate company since 2016, and so is not this provider's.
  evidence:
  - status: 307
    url: https://www.avon-products.com/lander
  - status: 403
    url: https://www.avonworldwide.com/
  - status: 200
    url: https://api.avon.com/swagger-resources
  - status: 404
    url: https://www.linkedin.com/company/avon-products/
  reason: not-a-software-company
  state: none
created: '2026-01-01'
description: Avon Products is a global manufacturer and marketer of beauty and related products, primarily distributed through a network of independent sales representatives. Founded in 1886 and headquartered in Northampton, UK as Avon International, it was owned by Natura &Co from 2020 until Regent acquired it in January 2026; its corporate site is avonworldwide.com. The North American business (avon.com) was separated in 2016 and has been run as a distinct company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avon-products.png
layout: provider
modified: '2026-10-06'
name: Avon Products
nav: Providers
network: true
overview: 'Avon Products is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Beauty, E-Commerce, Retail, and Direct Sales.


  Avon Products'' developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: Avon Products Plans Pricing
  plan_count: 0
  slug: avon-products-plans-pricing
press:
- date: ''
  title: Avon Sells Guangzhou Manufacturing Site to LG
  url: https://www.cosmeticsandtoiletries.com/news/companies/news/21842509/avon-sells-guangzhou-manufacturing-site-to-lg
- date: ''
  title: Avon to bring AI into supply chain
  url: https://cosmeticsbusiness.com/avon-to-bring-ai-into-supply-chain
- date: ''
  title: Avon Products, Inc. Takes Steps to Address Debt and ...
  url: https://www.prnewswire.com/news-releases/avon-products-inc-takes-steps-to-address-debt-and-legacy-liabilities-in-us-court-process-302220491.html
- date: ''
  title: Avon's algorithm-powered app delivers personalized ...
  url: https://www.marketingdive.com/news/avons-algorithm-powered-app-delivers-personalized-makeup-tips/540925/
- date: ''
  title: Avon announces partnership to deliver global training ...
  url: https://www.newswire.ca/news-releases/avon-announces-partnership-to-deliver-global-training-platform-for-independent-sales-representatives-897384276.html
random_paper: 5
rate_limits:
- limit_count: 0
  name: Avon Products Rate Limits
  slug: avon-products-rate-limits
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.0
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
screenshot: https://apis.io/screenshots/avon-products/avon-products-2026-07-25T202009.png
security:
- kind: domain-security
  name: Avon Products Domain Security
  slug: avon-products-domain-security
  summary_line: TLSv1.3
slug: avon-products
tags:
- Fortune 500
- Beauty
- E-Commerce
- Retail
- Direct Sales
- Consumer Goods
website: https://www.avonworldwide.com
---
