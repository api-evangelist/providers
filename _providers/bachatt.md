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
  url: https://blog.bachatt.app/feed/
- group: company
  title: ''
  type: Website
  url: https://www.bachatt.app/
- group: operate
  title: ''
  type: Support
  url: https://www.bachatt.app/help/customer-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bachatt.app/policies/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bachatt.app/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bachatt/security/bachatt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bachatt-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bachatt/terms/bachatt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bachatt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bachatt/privacy/bachatt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bachatt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bachatt/eligibility/bachatt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bachatt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bachatt/ai-preferences/bachatt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bachatt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bachatt/data-license/bachatt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bachatt-data-license.yml
created: '2026-07-17'
description: Bachatt is a daily savings and investments mobile app operated by Trusave Fintech Private Limited, designed for India's underserved and self-employed population. As an AMFI-registered mutual fund distributor, Bachatt lets users save from as little as INR 100/day and invest in liquid mutual funds (Insta Fund) with instant withdrawal, curated mutual fund baskets (Bachatt Wealth), gold and silver mutual funds, fixed deposits, and access instant personal and business loans (Insta Loans) up to INR 5 lakhs. The company partners with major AMCs including SBI, ICICI Prudential, Axis, and HDFC and delivers everything through a single UPI-powered mobile application on Android and iOS. Bachatt is backed by Accel. This profile is maintained in the API Evangelist network; Bachatt is a consumer fintech app and does not currently publish a public developer API.
image: https://bachatt.app/opengraph-image?04d4ffe7c4ed5604
layout: provider
modified: '2026-10-06'
name: Bachatt
nav: Providers
network: true
overview: 'Bachatt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Savings, Mutual Funds, and Investment.


  Bachatt''s developer surface includes support and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 10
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/bachatt/bachatt-2026-07-25T202206.png
security:
- kind: domain-security
  name: Bachatt Domain Security
  slug: bachatt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bachatt
tags:
- Company
- Fintech
- Savings
- Mutual Funds
- Investment
- Lending
- India
- Consumer Finance
website: https://www.bachatt.app/
---
