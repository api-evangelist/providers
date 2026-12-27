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
  href: https://artifacts.apis.io/chinese-medicine-online/security/chinese-medicine-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinese-medicine-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.tcmmooc.com/
- group: company
  title: ''
  type: CorporateWebsite
  url: http://www.tcmlive.com/
- group: company
  title: ''
  type: About
  url: http://www.tcmmooc.com/page/aboutus
- group: operate
  title: ''
  type: ContactUs
  url: http://www.tcmmooc.com/page/contactus
- group: operate
  title: ''
  type: Support
  url: http://www.tcmmooc.com/page/kefu
- group: start
  title: ''
  type: SignUp
  url: http://www.tcmmooc.com/register/registerForm
- group: start
  title: ''
  type: Login
  url: http://www.tcmmooc.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: http://www.tcmmooc.com/page/useragreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://www.tcmmooc.com/page/privacy
- group: company
  title: ''
  type: News
  url: http://www.tcmlive.com/pages/news.html
- group: company
  title: ''
  type: Careers
  url: http://www.tcmlive.com/pages/recruit.html
- group: other
  title: ''
  type: MobileAppiOS
  url: https://apps.apple.com/cn/app/id1032928764
- group: other
  title: ''
  type: MobileAppAndroid
  url: https://a.app.qq.com/o/simple.jsp?pkgname=com.tcmopen.tcmmooc
- group: commercial
  href: https://artifacts.apis.io/chinese-medicine-online/terms/chinese-medicine-online-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chinese-medicine-online-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chinese-medicine-online/privacy/chinese-medicine-online-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chinese-medicine-online-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chinese-medicine-online/eligibility/chinese-medicine-online-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chinese-medicine-online-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chinese-medicine-online/data-license/chinese-medicine-online-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chinese-medicine-online-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: 中医在线 ships a TCM course web platform, an iOS/Android app and an AI/SaaS clinic product line, but its only backend route (http://www.tcmmooc.com/api) answers with a PHP "Whoops" error page, every spec and /.well-known/ path 404s on both tcmmooc.com and the corporate site tcmlive.com, and a POST to /mcp returns the same soft-404 error page as a nonsense control path — there is no developer portal, SDK, webhook surface or published contract anywhere on the company's public surface.
  evidence:
  - status: 404
    url: http://www.tcmmooc.com/openapi.json
  - status: 404
    url: http://www.tcmmooc.com/.well-known/agent-card.json
  - status: 500
    url: http://www.tcmmooc.com/api
  - status: 404
    url: http://www.tcmlive.com/openapi.json
  - status: 200
    url: http://www.tcmlive.com/pages/saas.html
  - status: 200
    url: https://equityzen.com/company/chinesemedicineonline/
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: Chinese Medicine Online (中医在线) is a Beijing-based traditional Chinese medicine (TCM) continuing-education and academic-exchange platform, founded in 2015 and operated by Beijing Universe In Nutshell Technology Co., Ltd. (北京果壳宇宙教育科技有限公司) on behalf of the Beijing TCM Online Education Center (北京中医在线教育中心). Through its web platform at tcmmooc.com and its iOS/Android app, it publishes recorded and live video continuing-education courses from national TCM masters and senior practitioners, runs the 经方学社 (Classical Formulas Society) learning community and 精医社 membership, livestreams academic conferences, and sells course material through a paid knowledge marketplace. The company states a catalogue of roughly 19,600 courses from 3,900+ TCM experts and around 4 million registered users, the majority of them licensed practitioners. It has since extended into AI and SaaS for grassroots clinics, including the "Yi Yin" (伊尹) TCM classical-reasoning large language model launched in Songxian,
  Henan in September 2025, and clinic workflow tooling (prescription, patient and follow-up management). The platform is delivered strictly as an end-user web and mobile product — it publishes no public API, SDK, developer portal or machine-readable contract of any kind.
image: https://is1-ssl.mzstatic.com/image/thumb/Purple112/v4/4a/e6/36/4ae6364b-437a-5d4d-ad52-9728aa9930e6/AppIcon-0-0-1x_U007emarketing-0-0-0-7-0-0-sRGB-0-0-0-GLES2_U002c0-512MB-85-220-0-0.png/512x512bb.jpg
layout: provider
modified: '2026-08-09'
name: Chinese Medicine Online
nav: Providers
network: true
overview: 'Chinese Medicine Online is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Traditional Chinese Medicine, Healthcare, Medical Education, Continuing Medical Education, and E-Learning.


  Chinese Medicine Online''s developer surface includes support, signup flow, product news, and 15 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 14.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.18
  coverage:
    artifact_dirs: 7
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chinese-medicine-online/chinese-medicine-online-2026-09-02T145039.png
security:
- kind: domain-security
  name: Chinese Medicine Online Domain Security
  slug: chinese-medicine-online-domain-security
  summary_line: TLSv1.2 · DMARC
slug: chinese-medicine-online
tags:
- Traditional Chinese Medicine
- Healthcare
- Medical Education
- Continuing Medical Education
- E-Learning
- Artificial Intelligence
- China
- Software-as-a-Service
- Company
website: http://www.tcmmooc.com/
---
