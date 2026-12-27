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
  url: https://www.51job.com/
- group: company
  title: ''
  type: AboutUs
  url: https://we.51job.com/pc/aboutus
- group: operate
  title: ''
  type: Support
  url: https://help.51job.com/home.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.51job.com/bo/service.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.51job.com/bo/private.php
- group: auth
  href: https://artifacts.apis.io/51job/security/51job-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/51job-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/51job/terms/51job-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/51job-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/51job/privacy/51job-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/51job-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/51job/eligibility/51job-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/51job-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/51job/ai-preferences/51job-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/51job-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/51job/data-license/51job-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/51job-data-license.yml
created: '2026-07-17'
description: 51job (前程无忧) is one of China's largest online recruitment and human resource services platforms, operated by 51job, Inc. Founded in 1998 and headquartered in Shanghai, the company connects job seekers and employers through its flagship 51job.com website and mobile apps, alongside enterprise hiring services (ehire.51job.com), campus recruitment, HR outsourcing, training, and assessment offerings. Formerly listed on NASDAQ under the ticker JOBS, 51job was taken private in 2022 by an investor consortium that included DCM, Ocean Link, and company management. 51job does not publish a public developer API or open platform; partner and applicant-tracking integrations (for example via SAP SuccessFactors Recruiting Posting) are arranged through its sales and support teams under contract. This profile was surfaced as a portfolio company of dcm-ventures and enriched from 51job's public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/51job.png
layout: provider
modified: '2026-07-17'
name: 51job
nav: Providers
network: true
overview: '51job is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Recruiting, Human Resources, and Job Search.


  51job''s developer surface includes support and 10 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 18.8
      score: 8.5
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/51job/51job-2026-07-25T181217.png
security:
- kind: domain-security
  name: 51job Domain Security
  slug: 51job-domain-security
  summary_line: TLSv1.2
slug: 51job
tags:
- Company
- Enterprise
- Recruiting
- Human Resources
- Job Search
- Hiring
- China
- Staffing
website: https://www.51job.com/
---
