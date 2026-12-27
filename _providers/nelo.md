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
  href: https://artifacts.apis.io/nelo/security/nelo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nelo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nelo.mx
- group: operate
  title: ''
  type: Support
  url: https://nelo.mx/es/preguntas-frecuentes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nelo.mx/es/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nelo.mx/es/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/nelo/terms/nelo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nelo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nelo/privacy/nelo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nelo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nelo/eligibility/nelo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nelo-eligibility.yml
created: '2026-07-17'
description: 'Nelo is a Mexican fintech offering consumer credit that lets shoppers buy now and pay later in bi-weekly installments (quincenas). Its mobile app (iOS and Android) provides instant credit approval, an in-app marketplace (Tienda Nelo), bill payment for utilities such as CFE, water, gas and internet, phone recharges, cash withdrawals, and a premium Nelo VIP tier with a physical credit card. Backed by Homebrew, Nelo operates primarily as a consumer mobile product and, as of this enrichment pass, publishes no public developer API, developer portal, or API documentation. Sector: fintech / buy-now-pay-later (BNPL).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nelo.png
layout: provider
modified: '2026-07-20'
name: Nelo
nav: Providers
network: true
overview: 'Nelo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Buy Now Pay Later, Consumer Credit, and Payments.


  Nelo''s developer surface includes support and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.85
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 9.8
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
screenshot: https://apis.io/screenshots/nelo/nelo-2026-08-07T184825.png
security:
- kind: domain-security
  name: Nelo Domain Security
  slug: nelo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nelo
tags:
- Company
- Fintech
- Buy Now Pay Later
- Consumer Credit
- Payments
- Mexico
- Mobile App
website: https://www.nelo.mx
---
