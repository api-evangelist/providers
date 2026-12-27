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
  href: https://artifacts.apis.io/crabi/security/crabi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crabi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crabi.com
- group: start
  title: ''
  type: SignUp
  url: https://cotizador.crabi.com/quoter/contract/data/vehicle-info
- group: start
  title: ''
  type: Login
  url: https://login.crabi.com/log-in
- group: operate
  title: ''
  type: Support
  url: https://crabi.com/preguntas-frecuentes
- group: company
  title: ''
  type: Blog
  url: https://crabi.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crabi.com/legal/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crabi.com/avisodeprivacidad
- group: commercial
  href: https://artifacts.apis.io/crabi/terms/crabi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crabi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crabi/privacy/crabi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crabi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crabi/eligibility/crabi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crabi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crabi/data-license/crabi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crabi-data-license.yml
created: '2026-07-17'
description: Crabi is a Mexican digital auto-insurance company (insurtech) offering fully online vehicle policies purchasable in about fifteen minutes from a mobile device. Coverage spans material damage, theft, third-party civil liability, medical expenses, and roadside and legal assistance across 27 Mexican states, sold and serviced through its mobile apps, online quoter (cotizador), and customer login portal. The company is regulated in Mexico by the CNSF and CONDUSEF and is a portfolio company of 500 Global. Crabi publishes no public developer API, documentation, or SDKs; this profile captures its identity and public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crabi.png
layout: provider
modified: '2026-07-18'
name: Crabi
nav: Providers
network: true
overview: 'Crabi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Auto Insurance, and Mexico.


  Crabi''s developer surface includes signup flow, support, engineering blog, and 9 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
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
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crabi/crabi-2026-07-25T210628.png
security:
- kind: domain-security
  name: Crabi Domain Security
  slug: crabi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crabi
tags:
- Company
- Insurance
- Insurtech
- Auto Insurance
- Mexico
- Financial Services
- Fintech
- Mobile
website: https://crabi.com
---
