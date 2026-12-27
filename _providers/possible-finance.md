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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.possiblefinance.com
- group: company
  title: ''
  type: Blog
  url: https://www.possiblefinance.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.possiblefinance.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://app.possiblefinance.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.possiblefinance.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.possiblefinance.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.possiblefinance.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/possible-finance/security/possible-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/possible-finance-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/possible-finance/terms/possible-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/possible-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/possible-finance/privacy/possible-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/possible-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/possible-finance/eligibility/possible-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/possible-finance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/possible-finance/ai-preferences/possible-finance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/possible-finance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/possible-finance/data-license/possible-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/possible-finance-data-license.yml
created: '2026-07-17'
description: Possible Finance is a consumer fintech company offering small-dollar installment loans and credit-building products through a mobile app. Its core products are the Possible Loan (up to $500 with flexible repayment schedules), the Possible Advance (up to $300 drawn against a future paycheck), and Bill & Rent Reporting that builds credit history by reporting on-time payments to the credit bureaus. The company charges no late fees or penalty charges and uses AI-driven underwriting based on real banking activity rather than FICO scores, serving borrowers who are underserved by traditional credit. Possible Finance operates as a Delaware Public Benefit Corporation and is backed by Union Square Ventures. It is a mobile-app, consumer-facing product with no public developer API surface; this profile captures its identity and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/possible-finance.png
layout: provider
modified: '2026-07-20'
name: Possible Finance
nav: Providers
network: true
overview: 'Possible Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Consumer Lending, Credit Building, and Personal Finance.


  Possible Finance''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/possible-finance/possible-finance-2026-09-02T151824.png
security:
- kind: domain-security
  name: Possible Finance Domain Security
  slug: possible-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: possible-finance
tags:
- Company
- Fintech
- Consumer Lending
- Credit Building
- Personal Finance
- Mobile App
- Financial Services
- Public Benefit Corporation
website: https://www.possiblefinance.com
---
