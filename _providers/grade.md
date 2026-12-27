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
  href: https://artifacts.apis.io/grade/security/grade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usegrade.com
- group: company
  title: ''
  type: Blog
  url: https://usegrade.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.usegrade.com/
- group: start
  title: ''
  type: Login
  url: https://app.usegrade.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usegrade.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usegrade.com/privacy
- group: start
  title: ''
  type: Demo
  url: https://usegrade.com/booking
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/usegrade
- group: company
  title: ''
  type: Twitter
  url: https://x.com/usegrade
- group: commercial
  href: https://artifacts.apis.io/grade/terms/grade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grade/privacy/grade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grade-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grade/eligibility/grade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grade-eligibility.yml
created: '2026-07-17'
description: 'Grade is the API for performance-based payroll, letting companies pay workers, creators, contractors, and AI agents based on results rather than hours worked. Companies push performance signals into Grade via webhooks or direct API calls (task completed, milestone hit, content published, views tracked, invoice processed), and Grade runs them against configurable payout rules — flat fees, tiered commissions, threshold bonuses, or blended structures — handling the math, de-duplication, and approval workflows automatically. Grade tracks every post across platforms, approves and distributes bulk payouts in one click, and handles compliance end to end: KYC verification, tax-form collection, DAC7 reporting, worker classification, and merchant-of-record services. Payouts reach 190+ countries via local bank transfers, PayPal, Wise, Payoneer, Revolut, Airtm, and USDT, with no separate creator account required. Grade (YC W26) is based in San Francisco and has paid out $10M+ to date.'
image: https://usegrade.com/social-card-thumbnail.png
layout: provider
modified: '2026-07-19'
name: Grade
nav: Providers
network: true
overview: 'Grade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payroll, Payments, Payouts, and Compliance.


  Grade''s developer surface includes engineering blog, signup flow, and 11 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 19.5
      score: 10.8
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grade/grade-2026-07-25T220154.png
security:
- kind: domain-security
  name: Grade Domain Security
  slug: grade-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: grade
tags:
- Company
- Payroll
- Payments
- Payouts
- Compliance
- Creator Economy
- Fintech
- Contractors
- Merchant of Record
website: https://usegrade.com
---
