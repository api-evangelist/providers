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
  href: https://artifacts.apis.io/summer/security/summer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/summer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meetsummer.com/
- group: company
  title: ''
  type: Blog
  url: https://www.meetsummer.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.meetsummer.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.meetsummer.org/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meetsummer.com/utility/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meetsummer.com/utility/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/summer/terms/summer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/summer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/summer/privacy/summer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/summer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/summer/eligibility/summer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/summer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/summer/ai-preferences/summer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/summer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/summer/data-license/summer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/summer-data-license.yml
created: '2026-07-17'
description: Summer (Summer, PBC) is a financial wellness platform that helps individuals, employers, and government organizations manage student loan debt and education expenses. Summer connects members with 150+ federal and state loan programs to lower monthly payments, pursue loan forgiveness (including Public Service Loan Forgiveness), and build tax-advantaged education savings. It is delivered as an employee benefit and through public programs, offering debt optimization, college cost planning, tuition assistance, tax-favorable direct student-loan contributions, and retirement matching of loan payments. Summer reports over $2B in savings delivered and a 97% member satisfaction rate.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/summer.png
layout: provider
modified: '2026-07-21'
name: Summer
nav: Providers
network: true
overview: 'Summer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Wellness, Student Loans, Employee Benefits, and Fintech.


  Summer''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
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
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/summer/summer-2026-09-02T161120.png
security:
- kind: domain-security
  name: Summer Domain Security
  slug: summer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: summer
tags:
- Company
- Financial Wellness
- Student Loans
- Employee Benefits
- Fintech
- Education Finance
- Debt Management
- Retirement
website: https://www.meetsummer.com/
---
