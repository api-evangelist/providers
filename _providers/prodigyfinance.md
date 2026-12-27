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
  href: https://artifacts.apis.io/prodigyfinance/security/prodigyfinance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prodigyfinance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prodigyfinance.com/
- group: operate
  title: ''
  type: Support
  url: https://support.prodigyfinance.com/hc/en-us/
- group: company
  title: ''
  type: Blog
  url: https://prodigyfinance.com/study-centre/
- group: start
  title: ''
  type: SignUp
  url: https://accounts.prodigyfinance.com/customers/create-account
- group: start
  title: ''
  type: Login
  url: https://accounts.prodigyfinance.com/
- group: auth
  title: ''
  type: Security
  url: https://prodigyfinance.com/legal/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prodigyfinance.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prodigyfinance.com/legal/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/prodigyfinance/terms/prodigyfinance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prodigyfinance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prodigyfinance/privacy/prodigyfinance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prodigyfinance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prodigyfinance/eligibility/prodigyfinance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prodigyfinance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prodigyfinance/ai-preferences/prodigyfinance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prodigyfinance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prodigyfinance/data-license/prodigyfinance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prodigyfinance-data-license.yml
created: '2026-07-17'
description: Prodigy Finance is a fintech lender providing collateral-free, no-cosigner postgraduate education loans to international master's students at top business, engineering, and STEM schools worldwide. Founded in 2007 and headquartered in London, it uses a borderless, forward-looking credit model based on a borrower's projected future earnings rather than local credit history, funding students from more than 150 countries. Prodigy Finance operates consumer web and mobile (iOS/Android) applications, an accounts portal, and a customer help center, but publishes no public developer API, SDKs, or developer portal at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prodigyfinance.png
layout: provider
modified: '2026-07-20'
name: Prodigy Finance
nav: Providers
network: true
overview: 'Prodigy Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Student Loans, and Education Finance.


  Prodigy Finance''s developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.22
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prodigyfinance/prodigyfinance-2026-09-02T152114.png
security:
- kind: domain-security
  name: Prodigy Finance Domain Security
  slug: prodigyfinance-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prodigyfinance
tags:
- Company
- Fintech
- Lending
- Student Loans
- Education Finance
- Financial Services
website: https://prodigyfinance.com/
---
