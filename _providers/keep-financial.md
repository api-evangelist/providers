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
  href: https://artifacts.apis.io/keep-financial/security/keep-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keep-financial-domain-security.yml
- group: company
  title: Keep Financial Website
  type: Website
  url: https://keepfinancial.com
- group: company
  title: Blog
  type: Blog
  url: https://keepfinancial.com/blog
- group: start
  title: Sign In
  type: SignUp
  url: https://app.keepfinancial.com/sign-in
- group: operate
  title: Help Center
  type: Support
  url: https://docs.keepfinancial.com/knowledge
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://keepfinancial.com/legal-and-compliance
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://keepfinancial.com/legal-and-compliance
- group: auth
  title: Security & Compliance
  type: TrustCenter
  url: https://keepfinancial.com/security-and-compliance
- group: commercial
  href: https://artifacts.apis.io/keep-financial/terms/keep-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/keep-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/keep-financial/privacy/keep-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keep-financial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/keep-financial/eligibility/keep-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/keep-financial-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/keep-financial/data-license/keep-financial-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/keep-financial-data-license.yml
created: '2026-07-17'
description: Keep Financial Technologies, Inc. is a compensation technology company that provides a vesting cash bonus platform. Employers deliver upfront cash to employees that is earned (vests) over a customizable time period with a legally enforceable right to repayment, automating signing bonuses, retention bonuses, annual and performance bonuses, spot bonuses, tuition reimbursement, M&A retention packages, and severance. The platform serves compensation, HR, finance, legal, and executive leaders across healthcare, construction, logistics, technology, retail, hospitality, manufacturing, and other industries. Keep Financial was added to the API Evangelist network as an a16z portfolio company; it operates a SaaS web application and does not currently publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keep-financial.png
layout: provider
modified: '2026-07-19'
name: Keep Financial
nav: Providers
network: true
overview: 'Keep Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Compensation, and Human Resources.


  Keep Financial''s developer surface includes engineering blog, signup flow, support, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.8
      score: 15.4
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keep-financial/keep-financial-2026-07-25T223548.png
security:
- kind: domain-security
  name: Keep Financial Domain Security
  slug: keep-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keep-financial
tags:
- Company
- Financial Services
- Fintech
- Compensation
- Human Resources
- Employee Benefits
- HR Technology
- Bonuses
website: https://keepfinancial.com
---
