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
    rate_limit_signal: documented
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aeon-life/plans/aeon-life-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aeon-life-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aeon-life/rate-limits/aeon-life-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aeon-life-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/aeon-life/security/aeon-life-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeon-life-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aeon-life/llms/aeon-life-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aeon-life-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.aeonlife.com.cn/
- group: company
  title: ''
  type: About
  url: https://www.aeonlife.com.cn/about/companyprofile/index.shtml
- group: operate
  title: ''
  type: Support
  url: https://www.aeonlife.com.cn/customer/index.shtml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aeonlife.com.cn/footer/law/index.shtml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aeonlife.com.cn/footer/privacy/index.shtml
- group: start
  title: ''
  type: SignUp
  url: https://www.aeonlife.com.cn/einsurance/front/page/register.html
- group: start
  title: ''
  type: Login
  url: https://www.aeonlife.com.cn/einsurance/front/page/login.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.aeonlife.com.cn/news/index.shtml
- group: company
  title: ''
  type: Careers
  url: https://www.aeonlife.com.cn/join/index.shtml
- group: auth
  title: ''
  type: X-InformationDisclosure
  url: https://www.aeonlife.com.cn/info/index.shtml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/aeon-life-stock
- group: commercial
  href: https://artifacts.apis.io/aeon-life/terms/aeon-life-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aeon-life-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aeon-life/privacy/aeon-life-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aeon-life-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aeon-life/eligibility/aeon-life-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aeon-life-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aeon-life/data-license/aeon-life-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aeon-life-data-license.yml
coverage:
  checked: '2026-09-10'
  detail: Aeon Life Insurance Company, Ltd. (百年人寿) is a Chinese retail life insurer whose only public surface is a Chinese-language corporate site and insurance mall; api., open. and developer.aeonlife.com.cn have no DNS record at all, and the one machine-readable host it does run — the group flexible-benefits gateway o2o.aeonlife.com.cn — answers every path, documented or not, with the same JSON envelope {"resultCode":"-3","resultMsg":"…认证失败"} and publishes no reference of any kind.
  evidence:
  - status: 404
    url: https://www.aeonlife.com.cn/openapi.json
  - status: 404
    url: https://www.aeonlife.com.cn/.well-known/agent-card.json
  - status: 404
    url: https://www.aeonlife.com.cn/llms.txt
  - status: 404
    url: https://o2o.aeonlife.com.cn/v3/api-docs
  - status: 200
    url: https://o2o.aeonlife.com.cn/o2o/login
  reason: no-developer-program
  state: none
created: '2026-09-10'
description: Aeon Life Insurance Company, Ltd. (百年人寿保险股份有限公司, "AEON LIFE") is a Chinese life insurer headquartered in Dalian, Liaoning, established on 1 June 2009 with registered capital of RMB 7.9048 billion. Its licensed scope covers life, health and personal accident insurance and other personal-insurance lines, reinsurance of those lines, and regulated insurance-fund investment business, sold across twenty provinces and municipalities including Dalian, Liaoning, Beijing, Hubei, Hebei, Henan, Jiangsu, Shandong, Sichuan, Guangdong, Zhejiang and Chongqing. Its public web presence is a Chinese-language corporate site with an online insurance mall, claims and policy-service sections, and the information-disclosure pages Chinese insurance regulation requires. The company publishes no developer portal, no API documentation and no machine-readable API contract; its group flexible-benefits platform (o2o.aeonlife.com.cn) and e-insurance customer portal both sit behind logins.
image: https://www.aeonlife.com.cn/images/common/logo_aeon.png
layout: provider
modified: '2026-09-10'
name: Aeon Life
nav: Providers
network: true
overview: 'Aeon Life is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Life Insurance, Health Insurance, and Financial Services.


  Aeon Life''s developer surface includes support, signup flow, and 17 more developer resources.'
plans:
- name: Aeon Life Plans Pricing
  plan_count: 0
  slug: aeon-life-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Aeon Life Rate Limits
  slug: aeon-life-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 14.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aeon-life/aeon-life-2026-10-11T092924.png
security:
- kind: domain-security
  name: Aeon Life Domain Security
  slug: aeon-life-domain-security
  summary_line: TLSv1.2 · DMARC
slug: aeon-life
tags:
- Company
- Insurance
- Life Insurance
- Health Insurance
- Financial Services
- China
- Consumer
website: https://www.aeonlife.com.cn/
---
