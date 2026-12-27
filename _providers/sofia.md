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
  href: https://artifacts.apis.io/sofia/security/sofia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sofia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sofiasalud.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://cotiza.sofiasalud.com/
- group: start
  title: ''
  type: SignUp
  url: https://cotiza.sofiasalud.com/
- group: operate
  title: ''
  type: Support
  url: https://www.sofiasalud.com/otros/preguntas-frecuentes-sofia
- group: company
  title: ''
  type: Blog
  url: https://www.sofiasalud.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sofiasalud.com/otros/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sofiasalud.com/otros/aviso-de-privacidad
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/somossofia/
- group: commercial
  href: https://artifacts.apis.io/sofia/terms/sofia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sofia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sofia/privacy/sofia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sofia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sofia/eligibility/sofia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sofia-eligibility.yml
created: '2026-07-17'
description: Sofía is a 100% Mexican digital health insurance company that modernizes traditional medical coverage for enterprises, individuals, and families. Its plans combine zero-deductible major and minor medical care, preventive care with an assigned primary-care physician, and unlimited no-cost video consultations, all managed through a mobile app and an HR administrative portal. Sofía operates its own integrated medical network (SofíaMed) of hospitals and specialists, offers add-ons such as maternity, mental health, dental, and international coverage, and reimburses claims in an average of five business days. Backed by Ribbit Capital, Sofía positions insurance as a digital-first, member-centric health experience rather than a paper policy.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sofia.png
layout: provider
modified: '2026-07-21'
name: Sofia
nav: Providers
network: true
overview: 'Sofia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Insurance, Health Insurance, and Healthcare.


  Sofia''s developer surface includes pricing, signup flow, support, engineering blog, and 8 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 15.58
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
    access_clarity: 46.8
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
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sofia/sofia-2026-09-02T160050.png
security:
- kind: domain-security
  name: Sofia Domain Security
  slug: sofia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sofia
tags:
- Company
- Insurtech
- Insurance
- Health Insurance
- Healthcare
- Digital Health
- Mexico
- Consumer
website: https://www.sofiasalud.com/
---
