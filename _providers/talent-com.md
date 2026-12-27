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
api_count: 1
apis:
- description: Provides job search, salary, tax calculator and employer tools via HTTP endpoints.
  name: Talent.com API
  slug: talent-com-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/talent-com/hosts/talent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/talent-com/vendors/talent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/talent-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.talent.com:443/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.talent.com:443/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://employers.talent.com/resources/news
- group: company
  title: ''
  type: Blog
  url: https://blog.talent.com
- group: auth
  href: https://artifacts.apis.io/talent-com/security/talent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.talent.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.talent.com/api-docs
- group: commercial
  href: https://artifacts.apis.io/talent-com/terms/talent-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/talent-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/talent-com/privacy/talent-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/talent-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/talent-com/eligibility/talent-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/talent-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/talent-com/ai-preferences/talent-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/talent-com-ai-preferences.yml
coverage:
  checked: '2026-10-27'
  detail: API documentation pages return HTML shells without machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://www.talent.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Talent.com is a global job search platform that aggregates millions of job listings from employers, recruiters, and staffing agencies worldwide. It helps job seekers find opportunities across various industries and locations, offering tools such as salary calculators, tax calculators, and personalized job alerts. The site also provides services for employers to post jobs and reach a broad audience.
image: https://cdn-static.talent.com/img/others/talent_meta_img.png
layout: provider
modified: '2026-10-27'
name: Talent.com
nav: Providers
network: true
overview: 'Talent.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job Search, Recruiting, Employment, and Technology.


  Talent.com''s developer surface includes engineering blog, documentation, API reference, and 11 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/talent-com/talent-com-2026-11-03T144311.png
security:
- kind: domain-security
  name: Talent.com Domain Security
  slug: talent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: talent-com
tags:
- Company
- Job Search
- Recruiting
- Employment
- Technology
website: https://talent.com/
---
