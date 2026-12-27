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
  href: https://artifacts.apis.io/ababa/plans/ababa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ababa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ababa/rate-limits/ababa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ababa-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/ababa/security/ababa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ababa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hr.ababa.co.jp/
- group: company
  title: ''
  type: Blog
  url: https://hr.ababa.co.jp/article
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hr.ababa.co.jp/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ababa.co.jp/terms_of_service
- group: other
  title: ''
  type: SecondaryMarket
  url: https://equityzen.com/company/ababa
- group: agent
  href: https://artifacts.apis.io/ababa/llms/ababa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ababa-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ababa/terms/ababa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ababa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ababa/privacy/ababa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ababa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ababa/eligibility/ababa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ababa-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ababa/data-license/ababa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ababa-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: 'ABABA runs two real first-party hosts — a Bubble.io end-user application at ababa.co.jp whose robots.txt is Disallow:/ for every user agent, and an undocumented Go API at api.ababa.co.jp (AWS ap-northeast-1, permissive CORS, /health 200) that backs it — but the company publishes no developer program at all: every OpenAPI/Swagger/GraphQL/agent-card/apis.json path on all three hosts 404s against a clean negative control, api./docs./developer subdomains either 404 or do not resolve, and the corporate site''s own sitemap lists only company, article, whitepaper, news, privacy and job-posting-policy routes with nothing developer-facing.'
  evidence:
  - status: 404
    url: https://api.ababa.co.jp/openapi.json
  - status: 404
    url: https://api.ababa.co.jp/graphql
  - status: 404
    url: https://api.ababa.co.jp/docs
  - status: 200
    url: https://api.ababa.co.jp/health
  - status: 404
    url: https://api.ababa.co.jp/.well-known/agent-card.json
  - status: 404
    url: https://api.ababa.co.jp/.well-known/ababa-negative-control-7f3ab91c.json
  - status: 404
    url: https://ababa.co.jp/openapi.json
  - status: 404
    url: https://ababa.co.jp/apis.json
  - status: 404
    url: https://ababa.co.jp/llms.txt
  - status: 200
    url: https://ababa.co.jp/robots.txt
  - status: 200
    url: https://hr.ababa.co.jp/sitemap-static.xml
  - status: 200
    url: https://hr.ababa.co.jp/zzz-does-not-exist-9f3a
  reason: no-developer-program
  state: none
created: '2026-09-05'
description: 'ABABA (株式会社ABABA) is a Tokyo-based Japanese HR technology company operating a new-graduate direct-recruiting platform built on an unusual premise: only students who have already reached the FINAL interview stage at another company may register, and each submits evidence of that selection history, so every candidate in the database arrives pre-qualified by someone else''s hiring bar. Employers then scout those near-miss finalists into abbreviated selection flows — the company reports that 94% of adopting employers waive the entry sheet or the first interview for an ABABA candidate. A second product, REALME, runs AI mock interviews and matching. Founded 19 October 2020 and led by co-representatives Shunki Kubo (CEO) and Tatsuya Nakai, ABABA raised a 1.25 billion yen Series B in March 2025 led by DBJ Capital (1.82 billion yen total to date) and reported passing 3,000 cumulative adopting companies in November 2025. The product ships purely as an end-user web application: ABABA
  publishes no developer portal, API documentation, SDK, webhook catalog or machine-readable specification of any kind.'
image: https://storage.googleapis.com/production-os-assets/assets/d1928efe-3d67-4bc2-ba43-8608be43531f
layout: provider
modified: '2026-09-05'
name: ABABA
nav: Providers
network: true
overview: 'ABABA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Recruiting, Talent Acquisition, and HR Technology.


  ABABA''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: ABABA Plans Pricing
  plan_count: 0
  slug: ababa-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: ABABA Rate Limits
  slug: ababa-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.64
      facet: regulatory
      mean: 18.8
      score: 7.9
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.61
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ababa/ababa-2026-10-11T092356.png
security:
- kind: domain-security
  name: ABABA Domain Security
  slug: ababa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ababa
tags:
- Company
- Human Resources
- Recruiting
- Talent Acquisition
- HR Technology
- Job Search
- Artificial Intelligence
- Japan
- Software-as-a-Service
website: https://hr.ababa.co.jp/
---
