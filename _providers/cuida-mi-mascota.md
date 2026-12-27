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
  url: https://cuidamimascota.com.mx
- group: company
  title: ''
  type: Blog
  url: https://blog.cuidamimascota.com
- group: start
  title: ''
  type: SignUp
  url: https://cuidamimascota.com.mx/registro
- group: start
  title: ''
  type: Login
  url: https://cuidamimascota.com.mx/ingresar
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cuidamimascota.com.mx/tyc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cuidamimascota.com.mx/aviso-privacidad
- group: auth
  href: https://artifacts.apis.io/cuida-mi-mascota/security/cuida-mi-mascota-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuida-mi-mascota-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cuida-mi-mascota/terms/cuida-mi-mascota-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cuida-mi-mascota-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cuida-mi-mascota/privacy/cuida-mi-mascota-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cuida-mi-mascota-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cuida-mi-mascota/eligibility/cuida-mi-mascota-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cuida-mi-mascota-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cuida-mi-mascota/data-license/cuida-mi-mascota-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cuida-mi-mascota-data-license.yml
created: '2026-07-17'
description: Cuida Mi Mascota (CuidaMiMascota SAPI de CV) is a Mexican pet-care marketplace that connects pet owners with vetted, trusted caregivers for boarding (hospedaje), daycare, in-home visits, and dog walking across cities in Mexico. Delivered primarily as consumer iOS and Android mobile apps, the platform has served more than 250,000 pet owners and lets caregivers register to offer services. It is a 500 Global portfolio company. The company exposes no public API, developer portal, or SDK today; this profile is maintained in the API Evangelist network as a company lead with identity and domain-security signals captured for discovery.
image: https://s3.amazonaws.com/cmm-assets/front/static/global/og-image.jpg
layout: provider
modified: '2026-07-18'
name: Cuida Mi Mascota
nav: Providers
network: true
overview: 'Cuida Mi Mascota is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pets, Pet Care, Marketplace, and Mobile.


  Cuida Mi Mascota''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.54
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cuida-mi-mascota/cuida-mi-mascota-2026-07-25T210913.png
security:
- kind: domain-security
  name: Cuida Mi Mascota Domain Security
  slug: cuida-mi-mascota-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cuida-mi-mascota
tags:
- Company
- Pets
- Pet Care
- Marketplace
- Mobile
- Consumer
- Mexico
- Two-Sided Marketplace
website: https://cuidamimascota.com.mx
---
