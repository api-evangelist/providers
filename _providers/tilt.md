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
  url: https://www.tilt.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tilt.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tilt.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tilt.com/privacy
- group: auth
  href: https://artifacts.apis.io/tilt/security/tilt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tilt-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tilt/terms/tilt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tilt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tilt/privacy/tilt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tilt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tilt/eligibility/tilt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tilt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tilt/ai-preferences/tilt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tilt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tilt/data-license/tilt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tilt-data-license.yml
created: '2026-07-17'
description: Tilt is a consumer fintech mobile app for building and rebuilding credit. It offers cash advances of up to $400, a line of credit with potential limit increases, and three credit cards (Essentials, Motion, and Engage), evaluating applicants from real-time bank-linked financial data rather than credit history alone. The app adds credit-score monitoring with personalized tips, customizable budgeting and spend tracking, AI-assisted automatic savings, and on-time-payment rewards, for an $8/month subscription after a 14-day trial. Tilt is a consumer application with no public developer API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tilt.png
layout: provider
modified: '2026-07-21'
name: Tilt
nav: Providers
network: true
overview: 'Tilt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Credit Building, and Lending.


  Tilt''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.21
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tilt/tilt-2026-09-02T163748.png
security:
- kind: domain-security
  name: Tilt Domain Security
  slug: tilt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tilt
tags:
- Company
- Fintech
- Financial Services
- Credit Building
- Lending
- Cash Advance
- Credit Cards
- Personal Finance
- Consumer Finance
website: https://www.tilt.com/
---
