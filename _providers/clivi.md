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
  type: Blog
  url: https://www.clivi.com.mx/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.clivi.com.mx/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.clivi.com.mx
- group: company
  title: ''
  type: Blog
  url: https://blog.clivi.com.mx
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clivi.com.mx/planes
- group: start
  title: ''
  type: SignUp
  url: https://join.clivi.com.mx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clivi.com.mx/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clivi.com.mx/aviso-de-privacidad
- group: agent
  href: https://artifacts.apis.io/clivi/llms/clivi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clivi-llms.txt
- group: auth
  href: https://artifacts.apis.io/clivi/security/clivi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clivi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/clivi/terms/clivi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clivi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clivi/privacy/clivi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clivi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clivi/eligibility/clivi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clivi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clivi/data-license/clivi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clivi-data-license.yml
created: '2026-07-17'
description: Clivi is Mexico's largest digital clinic for diabetes and obesity care, delivering fully online telehealth treatment that combines endocrinologists, internists, nutritionists, and psychologists with continuous glucose monitoring and GLP-1 medications (Ozempic, Wegovy, Mounjaro, Saxenda, Rybelsus). Founded in 2020 and based in Mexico City, Clivi serves patients nationwide through WhatsApp-based virtual care, home medication delivery via its Farmacia Clivi digital pharmacy, and tiered treatment plans (Clivi Pro, Plus, Total, and Zero). Backed by 500 Global and other investors, Clivi operates as a consumer healthtech service; it publishes no public developer API, but does expose an llms.txt content index for AI agents.
image: https://www.clivi.com.mx/clivi_tratamiento_obesidad.webp
layout: provider
modified: '2026-10-06'
name: Clivi
nav: Providers
network: true
overview: 'Clivi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Digital Health.


  Clivi''s developer surface includes engineering blog, pricing, signup flow, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.14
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clivi/clivi-2026-07-25T205636.png
security:
- kind: domain-security
  name: Clivi Domain Security
  slug: clivi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clivi
tags:
- Company
- Health
- Healthcare
- Telehealth
- Digital Health
- Diabetes
- Obesity
- GLP-1
- Mexico
website: https://www.clivi.com.mx
---
