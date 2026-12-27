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
  url: http://www.jobtoday.com
- group: operate
  title: ''
  type: Support
  url: https://help.jobtoday.com/en/
- group: company
  title: ''
  type: Blog
  url: https://jobtoday.com/us/blog-us/
- group: start
  title: ''
  type: SignUp
  url: https://jobtoday.com/us/landings/hire
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobtoday.com/us/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobtoday.com/us/legal/privacy
- group: auth
  href: https://artifacts.apis.io/jobtoday/security/jobtoday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobtoday-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/jobtoday/terms/jobtoday-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jobtoday-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jobtoday/privacy/jobtoday-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jobtoday-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jobtoday/eligibility/jobtoday-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jobtoday-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jobtoday/ai-preferences/jobtoday-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jobtoday-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jobtoday/data-license/jobtoday-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jobtoday-data-license.yml
created: '2026-07-17'
description: JobToday is a mobile-first hiring marketplace that connects job seekers directly with employers for fast, chat-based hiring, primarily across service industries such as hospitality, retail, and customer service. Founded in 2015 and headquartered in Luxembourg (JobToday S.A.), the app lets employers post jobs and message candidates directly, with the company reporting that roughly 70% of matches happen within 24 hours. JobToday operates across 20+ countries including the UK, US, Spain, Mexico, and France, and reports tens of millions of job seekers and hundreds of thousands of hiring businesses. It is backed by Accel. JobToday is a consumer mobile product and does not publish a public developer API.
image: https://cdn.jobtoday.com/pics/share-pict-1200x630@2x.jpg
layout: provider
modified: '2026-07-19'
name: JobToday
nav: Providers
network: true
overview: 'JobToday is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Job, Recruiting, and Hiring.


  JobToday''s developer surface includes support, engineering blog, signup flow, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 18.8
      score: 13.0
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - luxembourg
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobtoday/jobtoday-2026-10-11T190912.png
security:
- kind: domain-security
  name: JobToday Domain Security
  slug: jobtoday-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jobtoday
tags:
- Company
- Consumer
- Job
- Recruiting
- Hiring
- Marketplace
- Employment
- Staffing
- Mobile
website: http://www.jobtoday.com
---
