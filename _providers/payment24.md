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
  url: https://www.payment24.co.za/
- group: company
  title: ''
  type: Blog
  url: https://payment24.co.za/latest-news/
- group: operate
  title: ''
  type: Support
  url: https://payment24.co.za/frequently-asked-questions/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payment24.co.za/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payment24.co.za/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/payment24/security/payment24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payment24-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/payment24/terms/payment24-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payment24-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payment24/privacy/payment24-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payment24-privacy-policy.yml
created: '2026-07-17'
description: Payment24 is a white-label payment platform specializing in fuel and fleet payment solutions for oil companies, banks, and retailers, primarily across Africa. Its technology lets clients design and launch branded payment products under their own name — fuel payments and mobile payments, loyalty and rewards, POS terminals, electronic vouchers, B2B and B2C prepaid and store-account cards, EV charging payments, and wet-stock and fuel-in-tank management — alongside banking-grade issuing, acquiring, card management, and merchant management, plus fleet fuel management and telematics. Payment24 operates as a technology partner rather than a public self-serve API provider, so it publishes no open developer portal or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payment24.png
layout: provider
modified: '2026-07-20'
name: Payment24
nav: Providers
network: true
overview: 'Payment24 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fuel Payments, Fleet Management, and Prepaid Cards.


  Payment24''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.59
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.6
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
screenshot: https://apis.io/screenshots/payment24/payment24-2026-08-07T191646.png
security:
- kind: domain-security
  name: Payment24 Domain Security
  slug: payment24-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: payment24
tags:
- Company
- Payments
- Fuel Payments
- Fleet Management
- Prepaid Cards
- Loyalty
- Card Issuing
- Acquiring
- Point-of-Sale
- EV Charging
- Telematics
- Fintech
website: https://www.payment24.co.za/
---
