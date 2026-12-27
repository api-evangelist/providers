---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 26
apis:
- baseURL: https://m.51offer.com
  baseurl_source: declared
  conformant_ops: 6
  description: diy材料申请信息控制层
  name: 51offer Diym API
  slug: 51offer-diym-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  conformant_ops: 4
  description: 顾问控制层
  name: 51offer Ng Adviser API
  slug: 51offer-ngadviser-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: 大总管服务控制层
  name: 51offer Ng Alliance API
  slug: 51offer-ngalliance-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: 渠道限时兑换礼包相关控制层
  name: 51offer Ng Delivery Channel API
  slug: 51offer-ngdeliverychannel-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: Diy服务控制层
  name: 51offer Ng Diy API
  slug: 51offer-ngdiy-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: Diy申请支付服务控制
  name: 51offer Ngdiyapplypay API
  slug: 51offer-ngdiyapplypay-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: diy选校控制器
  name: 51offer Ngdiychoose School API
  slug: 51offer-ngdiychooseschool-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: diy定位通知服务
  name: 51offer Ngdiypositioningnotice API
  slug: 51offer-ngdiypositioningnotice-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: Diy选校控制器前置
  name: 51offer Ngdiyselectschool API
  slug: 51offer-ngdiyselectschool-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: diy单品页控制器
  name: 51offer Ngdiysinglepage API
  slug: 51offer-ngdiysinglepage-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: 双十二活动服务控制层
  name: 51offer Ng Double Twelve API
  slug: 51offer-ngdoubletwelve-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: Enroll Controller
  name: 51offer Ng Enroll API
  slug: 51offer-ngenroll-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: GPA计算器
  name: 51offer Ng Gpa Calc API
  slug: 51offer-nggpacalc-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: H5首页控制层
  name: 51offer Ng Home API
  slug: 51offer-nghome-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: 语培口语批改
  name: 51offer Ng Lan Correct API
  slug: 51offer-nglancorrect-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: 商城控制层
  name: 51offer Ng Mall API
  slug: 51offer-ngmall-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: 51品牌节支付优惠券
  name: 51offer Ng Pay Coupon API
  slug: 51offer-ngpaycoupon-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: 文章图片更新控制层
  name: 51offer Ng Pic API
  slug: 51offer-ngpic-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: 订单退款控制层
  name: 51offer Ngrefund API
  slug: 51offer-ngrefund-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: Sign Controller
  name: 51offer Ng Sign API
  slug: 51offer-ngsign-api
- baseURL: https://m.51offer.com
  baseurl_source: declared
  description: runway用户控制层
  name: 51offer Ng User Info API
  slug: 51offer-nguserinfo-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/51offer/overlays/51offer-horizon-site-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/51offer-horizon-site-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/51offer/security/51offer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/51offer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/51offer/authentication/51offer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/51offer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.51offer.com/
- group: company
  title: ''
  type: About
  url: https://www.51offer.com/aboutus/
- group: start
  title: ''
  type: SignUp
  url: https://account.51offer.com/register.html
- group: start
  title: ''
  type: Login
  url: https://account.51offer.com/login.html
- group: operate
  title: ''
  type: Support
  url: https://account.51offer.com/user/feedback.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.51offer.com/aboutus/contract.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.51offer.com/aboutus/protection.html
- group: company
  title: ''
  type: Blog
  url: https://51offer.github.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/51offer
- group: company
  title: ''
  type: Partners
  url: https://www.51offer.com/aboutus/cooperation.html
- group: build
  href: https://artifacts.apis.io/51offer/packages/51offer-packages.yml
  title: ''
  type: Packages
  url: packages/51offer-packages.yml
- group: design
  href: https://artifacts.apis.io/51offer/conventions/51offer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/51offer-conventions.yml
- group: design
  href: https://artifacts.apis.io/51offer/conformance/51offer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/51offer-conformance.yml
- group: design
  href: https://artifacts.apis.io/51offer/lifecycle/51offer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/51offer-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/51offer/plans/51offer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/51offer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/51offer/rate-limits/51offer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/51offer-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/51offer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/51offer/llms/51offer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/51offer-llms.txt
- group: agent
  href: https://artifacts.apis.io/51offer/mcp/51offer-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/51offer-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/51offer/terms/51offer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/51offer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/51offer/privacy/51offer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/51offer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/51offer/eligibility/51offer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/51offer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/51offer/ai-preferences/51offer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/51offer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/51offer/data-license/51offer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/51offer-data-license.yml
created: '2026-09-05'
description: 51offer (Shanghai Huizhi Business Consulting Co., Ltd. / 上海汇紫商务咨询有限公司) is a Shanghai-based one-stop online study-abroad platform for Chinese students applying to universities in the United Kingdom, Australia, the United States, New Zealand, Japan and Singapore. Its consumer surface covers DIY application filing, AI/big-data school and course matching, personal-statement and document services, language training (IELTS/TOEFL), adviser and channel-partner services, a study-abroad mall with online contract signing, payment and refund flows, a GPA calculator and a student content and community section. 51offer publishes no developer program, but its official site www.51offer.com serves a public, unauthenticated Swagger 1.2 API listing at /api-docs ("Horizon Site APIConfig List / 51offer官网所有开放接口清单") describing 24 controllers and several hundred JSON operations, and that listing is the machine-readable contract profiled here.
image: https://static.51offer.com/skin/common/images/favicon.ico
layout: provider
modified: '2026-09-05'
name: 51offer
nav: Providers
network: true
overview: '51offer publishes 26 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Diym API, Ng Adviser API, Ng Alliance API, and 18 more. Tagged areas include Company, Education, Study Abroad, Higher Education, and University Applications.


  The 51offer catalog on APIs.io includes 1 Spectral governance ruleset.


  51offer''s developer surface includes authentication, signup flow, support, engineering blog, and 23 more developer resources.'
plans:
- name: 51offer Plans Pricing
  plan_count: 0
  slug: 51offer-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: 51offer Rate Limits
  slug: 51offer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: 51offer API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 7
  slug: 51offer-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.4
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.83
  coverage:
    artifact_dirs: 29
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 28.7
    contract_governance: 18.2
    contract_quality: 18.4
    developer_ergonomics: 23.8
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 21
      marker_coverage: 100.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/51offer/51offer-2026-10-11T092141.png
security:
- kind: authentication
  name: 51offer Authentication
  slug: 51offer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: 51offer Domain Security
  slug: 51offer-domain-security
  summary_line: TLSv1.2
skill_count: 4
skills:
- name: 51offer-applicant-profile
  slug: 51offer-applicant-profile
  url: https://artifacts.apis.io/51offer/skills/51offer-applicant-profile.md
- name: 51offer-diy-school-selection
  slug: 51offer-diy-school-selection
  url: https://artifacts.apis.io/51offer/skills/51offer-diy-school-selection.md
- name: 51offer-entrance-refund
  slug: 51offer-entrance-refund
  url: https://artifacts.apis.io/51offer/skills/51offer-entrance-refund.md
- name: 51offer-gpa-calculation
  slug: 51offer-gpa-calculation
  url: https://artifacts.apis.io/51offer/skills/51offer-gpa-calculation.md
slug: 51offer
tags:
- Company
- Education
- Study Abroad
- Higher Education
- University Applications
- Students
- Language Training
- E-Commerce
- China
- Consulting
website: https://www.51offer.com/
---
