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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://wuzzuf.net
- group: company
  title: BasharSoft (parent company)
  type: Website
  url: https://basharsoft.com
- group: company
  title: ''
  type: Blog
  url: https://wuzzuf.net/careers/
- group: operate
  title: ''
  type: Support
  url: https://wuzzuf.net/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wuzzuf.net/policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wuzzuf.net/policies
- group: commercial
  title: ''
  type: Pricing
  url: https://wuzzuf.net/pricing
- group: start
  title: ''
  type: SignUp
  url: https://wuzzuf.net/register
- group: start
  title: ''
  type: Login
  url: https://wuzzuf.net/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BasharSoft
- group: auth
  href: https://artifacts.apis.io/wuzzuf/security/wuzzuf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wuzzuf-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wuzzuf/llms/wuzzuf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wuzzuf-llms.txt
- group: commercial
  href: https://artifacts.apis.io/wuzzuf/terms/wuzzuf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wuzzuf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wuzzuf/privacy/wuzzuf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wuzzuf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wuzzuf/eligibility/wuzzuf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wuzzuf-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wuzzuf/ai-preferences/wuzzuf-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wuzzuf-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wuzzuf/data-license/wuzzuf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wuzzuf-data-license.yml
created: '2026-07-17'
description: Wuzzuf is Egypt's leading online recruitment platform, operated by Cairo-based BasharSoft and backed by investors including 500 Global. It connects millions of job seekers with tens of thousands of employers across Egypt and the Middle East, offering job search, applicant tracking, employer branding pages, and recruitment products for companies. Wuzzuf does not currently publish a public developer API, API documentation, or machine-readable API artifacts.
image: https://static.wuzzuf-data.net/js-og-img-f2c723fe34fc470a9ad785fe2b24d4fa.jpg
layout: provider
modified: '2026-07-21'
name: Wuzzuf
nav: Providers
network: true
overview: 'Wuzzuf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Recruiting, Careers, and Employment.


  Wuzzuf''s developer surface includes engineering blog, support, pricing, signup flow, and 13 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.68
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 15.7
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
screenshot: https://apis.io/screenshots/wuzzuf/wuzzuf-2026-09-02T171032.png
security:
- kind: domain-security
  name: Wuzzuf Domain Security
  slug: wuzzuf-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wuzzuf
tags:
- Company
- Job
- Recruiting
- Careers
- Employment
- Human Resources
- Egypt
website: https://wuzzuf.net
---
