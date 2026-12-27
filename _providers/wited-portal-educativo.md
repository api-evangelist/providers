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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.wited.com
- group: start
  title: ''
  type: Login
  url: https://app.wited.com/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://pagos.wited.com/reforzamiento?plan=pro-1&modalidad=mensual
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wited.com/cl/reforzamiento/
- group: operate
  title: ''
  type: Support
  url: https://ayuda.wited.com/es/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wited.com/cl/terminos-y-condiciones-de-uso/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wited.com/cl/politicas-privacidad/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Wited
- group: agent
  href: https://artifacts.apis.io/wited-portal-educativo/llms/wited-portal-educativo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wited-portal-educativo-llms.txt
- group: agent
  href: https://artifacts.apis.io/wited-portal-educativo/well-known/wited-portal-educativo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wited-portal-educativo-well-known.yml
- group: other
  href: https://artifacts.apis.io/wited-portal-educativo/well-known/wited-portal-educativo-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/wited-portal-educativo-robots.txt
- group: auth
  href: https://artifacts.apis.io/wited-portal-educativo/security/wited-portal-educativo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wited-portal-educativo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/wited-portal-educativo/terms/wited-portal-educativo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wited-portal-educativo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wited-portal-educativo/privacy/wited-portal-educativo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wited-portal-educativo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wited-portal-educativo/eligibility/wited-portal-educativo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wited-portal-educativo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wited-portal-educativo/ai-preferences/wited-portal-educativo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wited-portal-educativo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wited-portal-educativo/data-license/wited-portal-educativo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wited-portal-educativo-data-license.yml
created: '2026-07-17'
description: Wited (formerly Portal Educativo) is a Chilean edtech company backed by 500 Global that delivers online academic support and homeschooling across Latin America. Its two products - Reforzamiento (tutoring, homework help, and exam prep for K-12 students in traditional schools) and Colegio Online (a complete online school for homeschoolers) - combine curriculum-aligned courses, interactive exercises, the Max AI tutoring chatbot, live teacher support (Profes Express), and a parent progress dashboard. Wited operates in Chile, Mexico, Colombia, Panama, Argentina, Brazil, Spain, and the United States. The consumer platform runs at app.wited.com against a private backend (api.wited.com); the company publishes no public developer program or API.
image: https://www.wited.com/wp-content/uploads/2024/01/Wited-2025.svg
layout: provider
modified: '2026-07-21'
name: Wited (Portal Educativo)
nav: Providers
network: true
overview: 'Wited (Portal Educativo) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Tutoring, and Homeschooling.


  Wited (Portal Educativo)''s developer surface includes signup flow, pricing, support, and 14 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.7
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wited-portal-educativo/wited-portal-educativo-2026-09-02T170842.png
security:
- kind: domain-security
  name: Wited (Portal Educativo) Domain Security
  slug: wited-portal-educativo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wited-portal-educativo
tags:
- Company
- Education
- EdTech
- Tutoring
- Homeschooling
- E-Learning
- Chile
- Latin America
- K-12
website: https://www.wited.com
---
