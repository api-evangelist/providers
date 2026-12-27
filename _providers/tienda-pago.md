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
  href: https://artifacts.apis.io/tienda-pago/security/tienda-pago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tienda-pago-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tiendapago.com
- group: start
  title: ''
  type: SignUp
  url: https://onboarding.tiendapago.net/es-MX/auth
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tiendapago.com/es-MX/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tiendapago.com/es-MX/contract
- group: commercial
  href: https://artifacts.apis.io/tienda-pago/terms/tienda-pago-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tienda-pago-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tienda-pago/privacy/tienda-pago-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tienda-pago-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tienda-pago/eligibility/tienda-pago-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tienda-pago-eligibility.yml
created: '2026-07-17'
description: 'Tienda Pago is a fintech lender providing working capital and short-term inventory financing to small retailers - bodegas, convenience stores, bars and restaurants - across Mexico and Peru. Operating as a non-regulated financial entity (SOFOM E.N.R.), it offers three core products: LanaYa instant cash deposits, buy-now-pay-later 7-day terms for buying inventory from distributors, and no-upfront-cash mobile phone top-up (recargas). The platform reports serving over 80,000 businesses and more than 18 million families through mobile apps and a web onboarding portal. It is backed by QED Investors. No public API, developer portal, or SDK surface has been identified.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tienda-pago.png
layout: provider
modified: '2026-07-21'
name: Tienda Pago
nav: Providers
network: true
overview: 'Tienda Pago is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lending, Fintech, Payments, and Working Capital.


  Tienda Pago''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.03
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    - peru
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.0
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
screenshot: https://apis.io/screenshots/tienda-pago/tienda-pago-2026-09-02T163721.png
security:
- kind: domain-security
  name: Tienda Pago Domain Security
  slug: tienda-pago-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tienda-pago
tags:
- Company
- Lending
- Fintech
- Payments
- Working Capital
- Buy Now Pay Later
- Mexico
- Peru
- Small Business
website: https://tiendapago.com
---
