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
  url: https://soyplenna.com
- group: company
  title: ''
  type: Blog
  url: https://soyplenna.com/blog
- group: operate
  title: ''
  type: Support
  url: https://soyplenna.com/faqs
- group: start
  title: ''
  type: Login
  url: https://portal.plenna.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soyplenna.com/footer/aviso-de-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soyplenna.com/footer/terminos-y-condiciones
- group: auth
  href: https://artifacts.apis.io/plenna/security/plenna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plenna-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/plenna/terms/plenna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plenna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plenna/privacy/plenna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plenna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plenna/eligibility/plenna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plenna-eligibility.yml
created: '2026-07-17'
description: Plenna is a women's healthcare provider operating a network of integrated medical clinics across Mexico City, redefining health for women across every life stage. Its services span gynecology, maternity and prenatal care, fertility, menopause, contraception, gynecological surgery, psychology, nutrition, laboratory studies, vaccines and lactation support, delivered across six physical clinics (Tlalpan, Coapa, Del Valle, Polanco, San Angel and Satelite) and through Portal Plenna, a patient portal and iOS/Android mobile app for scheduling appointments, virtual consultations, test results, prescriptions and pregnancy tracking. Plenna is a 500 Global portfolio company. It is surfaced in the API Evangelist network as a company profile; no public developer API surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plenna.png
layout: provider
modified: '2026-07-20'
name: Plenna
nav: Providers
network: true
overview: 'Plenna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Women''s Health, Femtech, and Telehealth.


  Plenna''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.37
  coverage:
    artifact_dirs: 8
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
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plenna/plenna-2026-09-02T151514.png
security:
- kind: domain-security
  name: Plenna Domain Security
  slug: plenna-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: plenna
tags:
- Company
- Healthcare
- Women's Health
- Femtech
- Telehealth
- Medical Clinics
- Mexico
- Digital Health
website: https://soyplenna.com
---
