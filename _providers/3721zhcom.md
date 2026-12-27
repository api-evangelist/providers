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
  href: https://artifacts.apis.io/3721zhcom/security/3721zhcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3721zhcom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/3721zhcom/llms/3721zhcom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3721zhcom-llms.txt
- group: commercial
  href: https://artifacts.apis.io/3721zhcom/plans/3721zhcom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/3721zhcom-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.3721zh.com/
- group: company
  title: ''
  type: About
  url: https://www.3721zh.com/aboutUS.html
- group: operate
  title: ''
  type: Support
  url: https://www.3721zh.com/contactUs.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://v.3721zh.com/zhkjgysys.html
- group: company
  title: ''
  type: Careers
  url: https://www.3721zh.com/joinUs.html
- group: other
  title: ''
  type: SecondaryMarket
  url: https://equityzen.com/company/3721zhcom
- group: other
  href: https://artifacts.apis.io/3721zhcom/privacy/3721zhcom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3721zhcom-privacy-policy.yml
coverage:
  checked: '2026-09-05'
  detail: 3721zh.com markets "API接口" (API interfaces) on its own About page as one delivery mode of its merchant SaaS and runs a live first-party gateway at gw.3721zh.com, but publishes no developer portal, reference or spec anywhere; the only route to an integration is the 商户入驻 merchant-onboarding lead form and the 400-720-0000 sales line.
  evidence:
  - status: 200
    url: https://www.3721zh.com/aboutUS.html
  - status: 200
    url: https://www.3721zh.com/merchantEntry.html
  - status: 400
    url: https://gw.3721zh.com/v2/api-docs
  - status: 404
    url: https://www.3721zh.com/openapi.json
  - status: 404
    url: https://www.3721zh.com/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-09-05'
description: 3721zh.com is the public domain of 转换商城 (Zhuanhuan Mall / "Conversion Mall"), the local-life private-domain e-commerce platform operated by 转换空间（上海）电子商务有限公司 (Zhuanhuan Space (Shanghai) E-Commerce Co., Ltd.), founded in 2018 and headquartered in Shanghai, China. It bundles a free-to-merchant SaaS with a branded-goods supply chain, fulfilment, and private-domain traffic build-out and agency operation, so catering, property-management, beauty, hotel, foot-bath, tea-house, education and retail-chain merchants can turn in-store spend into equivalent-value goods, vouchers, coupons and memberships. Company materials list WeCom, WeCom communities, WeChat mini programs, API interfaces and private deployment as the delivery modes of that service system. As of the 2026-09-05 probe the company publishes no developer portal, API reference or machine-readable contract; integration is arranged through its onboarding forms and a sales conversation.
image: https://zhkj1-1392913282.cos.ap-shanghai.myqcloud.com/nHelp/zh_logo.png
layout: provider
modified: '2026-09-05'
name: 3721zh.com
nav: Providers
network: true
overview: '3721zh.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Software-as-a-Service, and Marketing.


  3721zh.com''s developer surface includes support and 9 more developer resources.'
plans:
- name: 3721zh.com Plans Pricing
  plan_count: 0
  slug: 3721zhcom-plans-pricing
random_paper: 30
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.66
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3721zhcom/3721zhcom-2026-10-11T092046.png
security:
- kind: domain-security
  name: 3721zh.com Domain Security
  slug: 3721zhcom-domain-security
  summary_line: TLSv1.2 · DMARC
slug: 3721zhcom
tags:
- Company
- E-Commerce
- Retail
- Software-as-a-Service
- Marketing
- Loyalty
- Supply Chain
- Food and Beverage
- Local Commerce
- Private Domain Traffic
- WeChat Mini Programs
- China
website: https://www.3721zh.com/
---
