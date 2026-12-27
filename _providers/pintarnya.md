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
  type: BlogRSS
  url: https://pintarnya.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/pintarnya/security/pintarnya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pintarnya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pintarnya.com
- group: company
  title: ''
  type: About
  url: https://pintarnya.com/landing/about-us/
- group: company
  title: ''
  type: Blog
  url: https://pintarnya.com/blog
- group: operate
  title: ''
  type: Support
  url: https://pintarnya.com/landing/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://pintarnya.com/signup
- group: start
  title: ''
  type: Login
  url: https://pintarnya.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pintarnya.com/landing/termsandconditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pintarnya.com/landing/privacypolicy/
- group: commercial
  href: https://artifacts.apis.io/pintarnya/terms/pintarnya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pintarnya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pintarnya/privacy/pintarnya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pintarnya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pintarnya/eligibility/pintarnya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pintarnya-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pintarnya/data-license/pintarnya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pintarnya-data-license.yml
created: '2026-07-17'
description: Pintarnya is an Indonesian technology startup, launched in May 2022, that operates an employment and financial-services super-app for the country's blue-collar and entry-level workforce (education levels from elementary school through bachelor's degree, "SD-S1"). The platform aggregates tens of thousands of daily-updated job listings across 300+ Indonesian cities and pairs job search with Cari Cuan side-income tasks, Siap Kerja skill-building video courses, a CV builder, and an employer/recruiter posting product used by tens of thousands of companies. Pintarnya reports more than 10 million registered job seekers and is registered with Indonesia's Ministry of Labor (KEMNAKER). It is a consumer web and mobile product; no public developer API, OpenAPI description, or developer portal is published as of this profile.
image: https://pintarnya.com/landing/cover.png
layout: provider
modified: '2026-10-06'
name: Pintarnya
nav: Providers
network: true
overview: 'Pintarnya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Employment, Recruiting, and Financial Services.


  Pintarnya''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.92
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pintarnya/pintarnya-2026-09-02T151314.png
security:
- kind: domain-security
  name: Pintarnya Domain Security
  slug: pintarnya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pintarnya
tags:
- Company
- Job
- Employment
- Recruiting
- Financial Services
- Indonesia
- Marketplace
- Human Resources
website: https://pintarnya.com
---
