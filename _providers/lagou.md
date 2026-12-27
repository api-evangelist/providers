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
- group: company
  title: ''
  type: Website
  url: https://lagou.com
- group: company
  title: ''
  type: About
  url: https://www.lagou.com/about.html
- group: start
  title: ''
  type: SignUp
  url: https://easy.lagou.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lagou.com/privacy.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lagou.com/policy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lagou-Frontend
- group: build
  href: https://artifacts.apis.io/lagou/packages/lagou-packages.yml
  title: ''
  type: Packages
  url: packages/lagou-packages.yml
- group: auth
  href: https://artifacts.apis.io/lagou/security/lagou-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lagou-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lagou/llms/lagou-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lagou-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lagou/terms/lagou-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lagou-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lagou/privacy/lagou-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lagou-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lagou/eligibility/lagou-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lagou-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lagou/ai-preferences/lagou-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lagou-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lagou/data-license/lagou-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lagou-data-license.yml
created: '2026-07-17'
description: Lagou (拉勾招聘) is a Chinese online recruitment platform operated by Beijing Lagou Network Technology Co., Ltd., focused on hiring for the internet and technology sector. It matches software engineers, product managers, designers and other digital-economy professionals with employers across major Chinese cities, publishing verified job listings alongside a browseable directory of hiring companies. Around the core job board it runs Lagou Enterprise (easy.lagou.com) for employer-side recruiting, Lagou Campus (xiaoyuan.lagou.com) for graduate hiring, and Lagou Education (kaiwu.lagou.com) for professional-skills courses. Lagou was surfaced through the Qiming Venture Partners portfolio. It publishes no public API, developer portal or API documentation — open.lagou.com carries a "Lagou Open Platform" title but serves only a stub page — so this profile captures the company's public web and security surface rather than an API surface.
image: https://www.lgstatic.com/lg-mobileidt-fed/images/asset/custom/list/img/download_logo_new.png
layout: provider
modified: '2026-07-19'
name: Lagou
nav: Providers
network: true
overview: 'Lagou is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Job, Hiring, and Human Resources.


  Lagou''s developer surface includes signup flow and 13 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lagou/lagou-2026-07-25T224503.png
security:
- kind: domain-security
  name: Lagou Domain Security
  slug: lagou-domain-security
  summary_line: TLSv1.2
slug: lagou
tags:
- Company
- Recruiting
- Job
- Hiring
- Human Resources
- Talent
- Careers
- Employment
- Education
- China
website: https://lagou.com
---
