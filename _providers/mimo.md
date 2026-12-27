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
  url: https://www.mimohq.com
- group: commercial
  title: ''
  type: Pricing
  url: https://mimohq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://mimohq.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://support.mimohq.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mimohq.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://info.mimohq.com/hubfs/Mimo%20Terms%20of%20Service%20(03.03.26)%20.docx.pdf
- group: start
  title: ''
  type: Login
  url: https://app.mimohq.com
- group: auth
  href: https://artifacts.apis.io/mimo/security/mimo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mimo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mimo/terms/mimo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mimo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mimo/privacy/mimo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mimo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mimo/eligibility/mimo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mimo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mimo/ai-preferences/mimo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mimo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mimo/data-license/mimo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mimo-data-license.yml
created: '2026-07-17'
description: Mimo (short for "Money In, Money Out") is a London- and Stockholm-based B2B fintech that gives small and medium-sized businesses a single platform to manage, understand and control their cash flow. Founded in 2023, Mimo bundles supplier payments, invoice collection, multi-currency accounts, access to working capital and automated bookkeeping, and has grown to offer an AI "Associate" that automates recurring accounting workflows such as financial close, bank reconciliation, accounts payable and payroll for finance teams and accounting firms. Mimo integrates with accounting tools such as Xero. It is backed by Northzone, Seedcamp, Cocoa Ventures, Project A and others, and has secured a $125M+ embedded-funding partnership with Froda. This profile is a company record in the API Evangelist network; Mimo currently publishes no public developer API surface.
image: https://framerusercontent.com/assets/qPLbV2LpprVkXvoQrHSjb1cvn8.png
layout: provider
modified: '2026-07-20'
name: Mimo
nav: Providers
network: true
overview: 'Mimo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Cash Flow Management, and Accounting.


  Mimo''s developer surface includes pricing, engineering blog, support, and 10 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 15.0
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
screenshot: https://apis.io/screenshots/mimo/mimo-2026-08-07T172920.png
security:
- kind: domain-security
  name: Mimo Domain Security
  slug: mimo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mimo
tags:
- Company
- Fintech
- Payments
- Cash Flow Management
- Accounting
- Bookkeeping
- Small Business
- B2B
website: https://www.mimohq.com
---
