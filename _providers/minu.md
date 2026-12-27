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
  url: http://minu.mx
- group: company
  title: ''
  type: Blog
  url: https://minu.mx/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://minu.mx/precios-planes-beneficios
- group: commercial
  title: ''
  type: TermsOfService
  url: https://minu.mx/tycos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://minu.mx/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://minu.mx/contacto
- group: start
  title: ''
  type: Login
  url: https://saas.minu.mx
- group: auth
  href: https://artifacts.apis.io/minu/security/minu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minu-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/minu/terms/minu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/minu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/minu/privacy/minu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/minu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/minu/eligibility/minu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/minu-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/minu/data-license/minu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/minu-data-license.yml
created: '2026-07-17'
description: Minu is Mexico's leading employee benefits and financial wellness platform, serving more than 2,000 companies and over 1 million workers. Its flagship product is Salary On-Demand (earned wage access), which lets employees withdraw wages they have already earned before payday, alongside a high-yield savings account, low-interest payroll loans, food and gas vouchers (vales de despensa y gasolina), a rewards card, a corporate expense card, telemedicine, insurance and assistance coverage, a discount club, and a financial-education program. Employers adopt Minu to reduce talent turnover and improve workforce financial wellness. Minu is a QED Investors portfolio company. As of this enrichment pass, Minu publishes no public API, developer portal, or SDK surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/minu.png
layout: provider
modified: '2026-07-20'
name: Minu
nav: Providers
network: true
overview: 'Minu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Earned Wage Access, Employee Benefits, and Financial Wellness.


  Minu''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 14.5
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
screenshot: https://apis.io/screenshots/minu/minu-2026-08-07T173002.png
security:
- kind: domain-security
  name: Minu Domain Security
  slug: minu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: minu
tags:
- Company
- Payments
- Earned Wage Access
- Employee Benefits
- Financial Wellness
- Fintech
- Payroll
- Mexico
website: http://minu.mx
---
