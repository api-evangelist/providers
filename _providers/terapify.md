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
  url: https://terapify.com
- group: company
  title: ''
  type: Blog
  url: https://terapify.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.terapify.com/precios-de-psicologos-en-linea
- group: start
  title: ''
  type: Login
  url: https://terapify.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terapify.com/politica-de-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terapify.com/terminos-y-condiciones
- group: operate
  title: ''
  type: Support
  url: https://terapify.com/preguntas-frecuentes
- group: auth
  href: https://artifacts.apis.io/terapify/security/terapify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terapify-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/terapify/terms/terapify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/terapify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/terapify/privacy/terapify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terapify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/terapify/eligibility/terapify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/terapify-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/terapify/data-license/terapify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/terapify-data-license.yml
created: '2026-07-17'
description: Terapify is an online therapy platform for the Spanish-speaking market, connecting individuals in Mexico and Latin America with certified psychologists for private, secure video-call sessions. Founded in 2019 and backed by 500 Global and Y Combinator, the platform matches patients to therapists via a therapeutic-affinity test, offers individual and couples therapy, parent orientation, and workplace mental-health programs for companies, plus mindfulness, yoga, and breathing resources. It operates as a consumer web and mobile (iOS/Android) product and publishes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terapify.png
layout: provider
modified: '2026-07-21'
name: Terapify
nav: Providers
network: true
overview: 'Terapify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Therapy, Telehealth, and Healthcare.


  Terapify''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.63
  coverage:
    artifact_dirs: 10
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
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/terapify/terapify-2026-09-02T163124.png
security:
- kind: domain-security
  name: Terapify Domain Security
  slug: terapify-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: terapify
tags:
- Company
- Mental Health
- Therapy
- Telehealth
- Healthcare
- Psychology
- Wellness
- Mexico
website: https://terapify.com
---
