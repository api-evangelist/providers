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
  url: https://www.refyne.co.in/
- group: company
  title: ''
  type: Blog
  url: https://www.refyne.co.in/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.refyne.co.in/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.refyne.co.in/faq
- group: start
  title: ''
  type: SignUp
  url: https://refyne.page.link/Kbj8
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.refyne.co.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.refyne.co.in/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/refyne
- group: auth
  href: https://artifacts.apis.io/refyne/security/refyne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/refyne-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/refyne/terms/refyne-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/refyne-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/refyne/privacy/refyne-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/refyne-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/refyne/eligibility/refyne-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/refyne-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/refyne/ai-preferences/refyne-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/refyne-ai-preferences.yml
created: '2026-07-17'
description: Refyne is an Indian financial wellness platform and the country's first earned wage access (EWA) provider, letting employees draw a portion of their already-earned salary before payday at 0% interest through their employer's payroll. Founded in 2020 and backed by QED Investors, Refyne serves 500+ organizations across 23 industries and more than 8 million employees, and operates additional products including RuPay credit cards, the MoneyGuru financial-literacy service, and an employee privilege/discount club. The company operates under RBI compliance and holds ISO 27001 and SOC 2 certifications. Refyne is primarily a B2B2C mobile and payroll-integrated platform and does not publish a public developer portal or API at this time; this profile captures its public identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/refyne.png
layout: provider
modified: '2026-07-21'
name: Refyne
nav: Providers
network: true
overview: 'Refyne is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Earned Wage Access, Financial Wellness, and Salary On-Demand.


  Refyne''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.63
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/refyne/refyne-2026-09-02T153237.png
security:
- kind: domain-security
  name: Refyne Domain Security
  slug: refyne-domain-security
  summary_line: TLSv1.3 · DMARC
slug: refyne
tags:
- Company
- Fintech
- Earned Wage Access
- Financial Wellness
- Salary On-Demand
- Payroll
- Lending
- India
website: https://www.refyne.co.in/
---
