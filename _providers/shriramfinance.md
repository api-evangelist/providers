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
  url: https://www.shriramfinance.in
- group: company
  title: ''
  type: About
  url: https://www.shriramfinance.in/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.shriramfinance.in/articles
- group: operate
  title: ''
  type: Support
  url: https://www.shriramfinance.in/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shriramfinance.in/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shriramfinance.in/privacy-policy
- group: auth
  href: https://artifacts.apis.io/shriramfinance/security/shriramfinance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shriramfinance-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/shriramfinance/terms/shriramfinance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shriramfinance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shriramfinance/privacy/shriramfinance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shriramfinance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shriramfinance/eligibility/shriramfinance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shriramfinance-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/shriramfinance/data-license/shriramfinance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shriramfinance-data-license.yml
created: '2026-07-17'
description: Shriram Finance Limited is one of India's largest retail non-banking financial companies (NBFC), with roughly Rs 3.02 lakh crore in assets under management and 3,225 branches nationwide. It offers commercial-vehicle, two-wheeler, used-car, personal, business and gold loans, fixed deposits and fixed investment plans, general and life insurance distribution, Bharat BillPay (BBPS) bill payments, and UPI through its Shriram One app. The company runs consumer web and mobile products but publishes no public developer API, developer portal, or OpenAPI specification; a partner portal and a lending-service-provider program serve authorized business partners only.
image: https://www.shriramfinance.in/media_1629469c2476817d47678a31aa59ade8b4529fcbd.svg
layout: provider
modified: '2026-07-21'
name: Shriram Finance
nav: Providers
network: true
overview: 'Shriram Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, NBFC, Lending, and Insurance.


  Shriram Finance''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shriramfinance/shriramfinance-2026-09-02T155330.png
security:
- kind: domain-security
  name: Shriram Finance Domain Security
  slug: shriramfinance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: shriramfinance
tags:
- Company
- Financial Services
- NBFC
- Lending
- Insurance
- Fixed Deposits
- Bill Payments
- UPI
- Payments
- India
website: https://www.shriramfinance.in
---
