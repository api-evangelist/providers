---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/worky/plans/worky-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/worky-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.worky.mx/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.worky.mx/
- group: company
  title: ''
  type: Blog
  url: https://blog.worky.mx/
- group: operate
  title: ''
  type: Support
  url: https://support.worky.mx/hc/es-419
- group: commercial
  title: ''
  type: Pricing
  url: https://www.worky.mx/precios-y-planes
- group: start
  title: ''
  type: SignUp
  url: https://www.worky.mx/comprar-ahora
- group: start
  title: ''
  type: Login
  url: https://app.worky.mx/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.worky.mx/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.worky.mx/privacidad
- group: operate
  title: ''
  type: StatusPage
  url: https://status.worky.mx/
- group: design
  href: https://artifacts.apis.io/worky/lifecycle/worky-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/worky-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/worky/llms/worky-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worky-llms.txt
- group: design
  href: https://artifacts.apis.io/worky/conformance/worky-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worky-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.worky.mx/politica-de-seguridad-de-la-informaci%C3%B3n
- group: auth
  title: ''
  type: Security
  url: https://www.worky.mx/politica-de-seguridad-de-la-informaci%C3%B3n
- group: auth
  href: https://artifacts.apis.io/worky/security/worky-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/worky-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/worky/security/worky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worky-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/worky/terms/worky-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/worky-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/worky/privacy/worky-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/worky-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/worky/compliance/worky-compliance.yml
  title: ''
  type: Attestations
  url: compliance/worky-compliance.yml
- group: other
  href: https://artifacts.apis.io/worky/eligibility/worky-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/worky-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/worky/data-license/worky-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/worky-data-license.yml
created: '2026-07-17'
description: Worky is a Mexican HR and payroll SaaS platform for SMBs and mid-market companies that unifies operations, talent, and payroll in one system — from employee onboarding through CFDI 4.0 payroll stamping (timbrado) and salary dispersal — with direct IMSS, SUA, and INFONAVIT connectivity, digital time-clock and attendance, recruiting, performance reviews, people analytics, and an operational AI agent (SophIA). Backed by QED Investors. Worky publishes no public developer API; its backend at api.worky.mx is a private JWT-authenticated service.
image: https://www.worky.mx/hubfs/%5BWS%5D%20Assets/Im%C3%A1genes%20Website%202024/Thumbnails/thumbnail%20-%20home.png
layout: provider
modified: '2026-10-06'
name: Worky
nav: Providers
network: true
overview: 'Worky is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payroll, Human Resources, Mexico, and CFDI.


  Worky''s developer surface includes engineering blog, support, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Worky Plans Pricing
  plan_count: 6
  slug: worky-plans-pricing
random_paper: 12
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.75
      facet: regulatory
      mean: 18.8
      score: 23.8
      weight: 0.15
    base: 30.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.27
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 31.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/worky/worky-2026-09-02T170951.png
security:
- kind: domain-security
  name: Worky Domain Security
  slug: worky-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Worky Trust Center
  slug: worky-trust-center
  summary_line: trust center published
slug: worky
tags:
- Company
- Payroll
- Human Resources
- Mexico
- CFDI
- Attendance
- Recruiting
- Benefits
- Artificial Intelligence
website: https://www.worky.mx/
---
