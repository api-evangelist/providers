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
  href: https://artifacts.apis.io/firstjobme/security/firstjobme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstjobme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firstjob.me
- group: company
  title: ''
  type: Blog
  url: https://blog.firstjob.me/
- group: start
  title: ''
  type: SignUp
  url: https://firstjob.me/usuarios/registro/nueva_cuenta
- group: operate
  title: ''
  type: Support
  url: https://firstjob.me/contacto
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.firstjob.me/terminos-de-uso-y-condiciones.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.firstjob.me/politicas-privacidad.pdf
- group: commercial
  href: https://artifacts.apis.io/firstjobme/terms/firstjobme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/firstjobme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/firstjobme/privacy/firstjobme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/firstjobme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/firstjobme/eligibility/firstjobme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/firstjobme-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/firstjobme/ai-preferences/firstjobme-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/firstjobme-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/firstjobme/data-license/firstjobme-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/firstjobme-data-license.yml
created: '2026-07-17'
description: FirstJob (firstjob.me) is a Latin American employment platform founded in Chile in 2012 to improve working conditions for young professionals by connecting students and early-career candidates (0-2 years of experience) with entry-level jobs and internships at large employers. The platform lists 1,200+ active opportunities across engineering, administration, operations, and technology, maintains an employer directory, and runs networking events and webinars. It also operates related initiatives including Employers For Youth (EFY) and Best Internship Experiences (BIE) employer-ranking programs. FirstJob is a consumer-facing web platform used by more than 500,000 young professionals; it does not currently publish a public developer API, OpenAPI/Swagger specification, SDKs, or a developer portal. It was surfaced as a portfolio company of 500 Global and added to the API Evangelist network.
image: https://cdn.firstjob.me/asset-web/header_fj.png
layout: provider
modified: '2026-07-19'
name: Firstjob.me
nav: Providers
network: true
overview: 'Firstjob.me is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Recruiting, Employment, and Careers.


  Firstjob.me''s developer surface includes engineering blog, signup flow, support, and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 14.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/firstjobme/firstjobme-2026-07-25T214620.png
security:
- kind: domain-security
  name: Firstjob.me Domain Security
  slug: firstjobme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: firstjobme
tags:
- Company
- Job
- Recruiting
- Employment
- Careers
- Internships
- Human Resources
- Latin America
- Chile
website: https://firstjob.me
---
