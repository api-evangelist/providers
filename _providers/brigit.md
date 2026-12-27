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
  href: https://artifacts.apis.io/brigit/security/brigit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brigit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellobrigit.com/
- group: company
  title: ''
  type: About
  url: https://www.hellobrigit.com/about
- group: operate
  title: ''
  type: Support
  url: https://help.hellobrigit.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.hellobrigit.com/learn
- group: start
  title: ''
  type: SignUp
  url: https://app.hellobrigit.com/signup/email
- group: start
  title: ''
  type: Login
  url: https://app.hellobrigit.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://help.hellobrigit.com/hc/en-us/articles/360034832191
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellobrigit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellobrigit.com/privacy
- group: commercial
  href: https://artifacts.apis.io/brigit/terms/brigit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brigit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brigit/privacy/brigit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brigit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brigit/eligibility/brigit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brigit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brigit/ai-preferences/brigit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brigit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brigit/data-license/brigit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brigit-data-license.yml
created: '2026-07-17'
description: Brigit is a consumer financial technology company whose mobile app helps people manage everyday money with instant cash advances of up to $500 with no credit check, interest, or late fees, a Credit Builder account, and a Finance Helper for budgeting, spending analysis, bill tracking, and overdraft prediction. The app also bundles identity-theft protection and a deals-and-offers marketplace, and is offered on paid monthly subscription tiers. Brigit reports more than 12 million users. This API Evangelist profile is a company lead surfaced from venture-capital portfolios (Canaan Partners, DCM Ventures, Lightspeed Venture Partners); Brigit is a direct-to-consumer app and does not currently publish a public developer API, so this record is enriched at the identity and web-property level.
image: https://www.hellobrigit.com/wp-content/uploads/2023/09/BannerBackground-Credit-2.png
layout: provider
modified: '2026-07-18'
name: Brigit
nav: Providers
network: true
overview: 'Brigit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Consumer Finance, and Cash Advance.


  Brigit''s developer surface includes support, engineering blog, signup flow, pricing, and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.6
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
screenshot: https://apis.io/screenshots/brigit/brigit-2026-07-25T203859.png
security:
- kind: domain-security
  name: Brigit Domain Security
  slug: brigit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brigit
tags:
- Company
- Financial Services
- Fintech
- Consumer Finance
- Cash Advance
- Credit Building
- Personal Finance
- Budgeting
- Mobile App
website: https://hellobrigit.com/
---
