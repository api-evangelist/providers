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
  url: https://www.deporprive.mx/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deporprive.mx/content/2-terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deporprive.mx/content/5-aviso-de-privacidad
- group: operate
  title: ''
  type: Support
  url: https://www.deporprive.mx/contactanos
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.deporprive.mx/content/12-preguntas-frecuentes
- group: auth
  href: https://artifacts.apis.io/deporpriv/security/deporpriv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deporpriv-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/deporpriv/terms/deporpriv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deporpriv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deporpriv/privacy/deporpriv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deporpriv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deporpriv/eligibility/deporpriv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deporpriv-eligibility.yml
created: '2026-07-17'
description: DeporPrivé is a Mexico-based sports e-commerce platform operating as a members-oriented "Sport Experience & Outlet" that runs flash sales and private, time-limited shopping events across more than 300 athletic brands including Adidas, Nike, and Salomon, with discounts reaching up to 70%. Founded in 2016 and headquartered in Mexico, the company curates footwear, apparel, and accessories for running, cycling, swimming, football, and general fitness, and has grown into one of the largest sport-specific online retailers in the country, fulfilling around 1,000 packages per day across multiple sales channels. It is tracked in the API Evangelist network as a portfolio company of 500 Global. No public developer program, API, or documentation surface has been identified for this consumer retail brand.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deporpriv.png
layout: provider
modified: '2026-07-18'
name: DeporPrivé
nav: Providers
network: true
overview: 'DeporPrivé is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Sports, and Mexico.


  DeporPrivé''s developer surface includes support and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deporpriv/deporpriv-2026-07-25T211735.png
security:
- kind: domain-security
  name: DeporPrivé Domain Security
  slug: deporpriv-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: deporpriv
tags:
- Company
- E-Commerce
- Retail
- Sports
- Mexico
- Flash Sales
- Consumer
website: https://www.deporprive.mx/
---
