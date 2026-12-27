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
- group: agent
  href: https://artifacts.apis.io/360leiliang/llms/360leiliang-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/360leiliang-llms.txt
- group: auth
  href: https://artifacts.apis.io/360leiliang/security/360leiliang-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/360leiliang-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.360leiliang.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.360leiliang.com/userAgreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.360leiliang.com/privacyPolicy.html
- group: commercial
  href: https://artifacts.apis.io/360leiliang/terms/360leiliang-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/360leiliang-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/360leiliang/privacy/360leiliang-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/360leiliang-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/360leiliang/eligibility/360leiliang-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/360leiliang-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/360leiliang/ai-preferences/360leiliang-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/360leiliang-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/360leiliang/data-license/360leiliang-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/360leiliang-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: '360leiliang runs a lace and textile-trim storefront, not a platform: the site has no /developers, /docs or API-reference path (its 200s on /docs, /api-docs, /redoc and /graphql all return the 102,881-byte storefront homepage verbatim), GitHub user and repository search for the name return zero results, no registry carries a client library, and api.360leiliang.com — the private backend for its own web and mobile clients, fronted by an Aliyun ALB and identifying itself as "EZmvc 1.1.9" — 404s every OpenAPI, Swagger, GraphQL and /.well-known/ path probed.'
  evidence:
  - status: 404
    url: https://api.360leiliang.com/openapi.json
  - status: 404
    url: https://api.360leiliang.com/v3/api-docs
  - status: 404
    url: https://api.360leiliang.com/swagger-ui.html
  - status: 404
    url: https://www.360leiliang.com/.well-known/api-catalog
  - status: 404
    url: https://www.360leiliang.com/llms.txt
  - status: 200
    url: https://api.github.com/search/repositories?q=360leiliang
  - status: 200
    url: https://www.360leiliang.com/
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: 360leiliang (辅布司 / "Fubusi") is a Chinese S2B self-operated business-to-business e-commerce platform for textile trim and accessories — principally lace, embroidery and knitted narrow fabrics in nylon, polyester, rayon and cotton — sold by the yard to garment manufacturers. The storefront and companion mobile app are owned and operated by 福建东南西北网络科技有限公司 (Fujian Dongnanxibei Network Technology Co., Ltd.) of Mawei District, Fuzhou, Fujian, China; the company was founded in 2014. 360leiliang.com lists per-pattern finished-goods and greige pricing, image-based product lookup, stock and made-to-order availability, and Alipay/WeChat checkout. As of this profile it publishes no public developer program, API documentation, machine-readable contract or SDK; api.360leiliang.com is the private backend for its own clients. It consumes third-party APIs — WeChat login, Alipay, JPush, Vivo/Huawei push — rather than producing one.
image: https://www.360leiliang.com/statics/css/images/logo.png
layout: provider
modified: '2026-09-05'
name: 360leiliang
nav: Providers
network: true
overview: 360leiliang is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Textiles, Lace, Fabric, Apparel, and Manufacturing.
random_paper: 30
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/360leiliang/360leiliang-2026-10-11T092048.png
security:
- kind: domain-security
  name: 360leiliang Domain Security
  slug: 360leiliang-domain-security
  summary_line: TLSv1.2
slug: 360leiliang
tags:
- Textiles
- Lace
- Fabric
- Apparel
- Manufacturing
- B2B Marketplace
- E-Commerce
- Supply Chain
- China
- Company
website: https://www.360leiliang.com/
---
