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
  url: https://koltin.mx
- group: company
  title: ''
  type: Blog
  url: https://koltin.mx/blog
- group: operate
  title: ''
  type: Support
  url: https://koltin.mx/faqs-sobre-koltin
- group: start
  title: ''
  type: SignUp
  url: https://koltin.mx/contrata
- group: start
  title: ''
  type: Login
  url: https://clientes.koltin.mx/members/login
- group: commercial
  title: ''
  type: Pricing
  url: https://koltin.mx/contrata
- group: commercial
  title: ''
  type: TermsOfService
  url: https://koltin.mx/terminos-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koltin.mx/aviso-privacidad
- group: company
  title: ''
  type: About
  url: https://koltin.mx/nosotros
- group: company
  title: ''
  type: Careers
  url: https://koltin.mx/cultura-y-vacantes
- group: agent
  href: https://artifacts.apis.io/koltin/llms/koltin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koltin-llms.txt
- group: auth
  href: https://artifacts.apis.io/koltin/security/koltin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koltin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/koltin/terms/koltin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/koltin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/koltin/privacy/koltin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/koltin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/koltin/eligibility/koltin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/koltin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/koltin/ai-preferences/koltin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/koltin-ai-preferences.yml
created: '2026-07-17'
description: 'Koltin is a Mexican health membership company serving older adults, aimed at people aged roughly 50 to 84 and at the adult children who want to protect their parents and grandparents. Koltin is explicit that it is not an insurer and does not sell traditional policies: it packages access to private medical care, preventive follow-up, and financial protection against costly illness or accident into a membership. The membership pairs a major-medical expense insurance product operated and issued by BBVA Seguros Salud with preventive medicine — longevity assessments, an integrated medical check-up, video consultations, and continuous follow-up — plus a social community program (painting, tai chi, film discussion, dance). It operates across CDMX, Estado de Mexico, Guadalajara, Monterrey, Queretaro, Puebla, Guanajuato, Cuernavaca, Merida, and Veracruz, and publishes a member portal, a hospital network directory, and an extensive Spanish-language blog on aging and preventive health.
  Koltin is a 500 Global portfolio company. It publishes no public developer portal, API documentation, or machine-readable API specification; it does publish a first-party llms.txt describing the site for language models.'
image: https://cdn.prod.website-files.com/62d19c19ebf29a2ab38f9ed2/69122f4e9a99b3775ef10b5d_Open%20grap%20website%20images.png
layout: provider
modified: '2026-07-19'
name: Koltin
nav: Providers
network: true
overview: 'Koltin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Insurance, and Preventive Medicine.


  Koltin''s developer surface includes engineering blog, support, signup flow, pricing, and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.21
  coverage:
    artifact_dirs: 11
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 16.2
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
screenshot: https://apis.io/screenshots/koltin/koltin-2026-07-25T224132.png
security:
- kind: domain-security
  name: Koltin Domain Security
  slug: koltin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: koltin
tags:
- Company
- Health
- Healthcare
- Insurance
- Preventive Medicine
- Senior Care
- Membership
- Mexico
website: https://koltin.mx
---
