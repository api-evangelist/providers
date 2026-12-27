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
  href: https://artifacts.apis.io/mision-admision/security/mision-admision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mision-admision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://misionadmision.com
- group: company
  title: ''
  type: Blog
  url: https://blog.misionadmision.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.misionadmision.com/compra.html
- group: start
  title: ''
  type: SignUp
  url: https://www.misionadmision.com/registro.html
- group: start
  title: ''
  type: Login
  url: https://www.misionadmision.com/iniciar-sesion.html
- group: operate
  title: ''
  type: Support
  url: https://www.misionadmision.com/equipo.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.misionadmision.com/aviso-de-privacidad.html
- group: other
  href: https://artifacts.apis.io/mision-admision/privacy/mision-admision-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mision-admision-privacy-policy.yml
created: '2026-07-17'
description: Misión Admisión is a Mexican education-technology company based in Mérida that prepares high school and university applicants for standardized admission exams such as EXANI I, EXANI II, PAA, and the UNAM, IPN, and UAM entrance tests. Its consumer web platform (misionadmision.com) delivers self-paced online courses, video lessons, interactive study capsules, thousands of practice questions, full-length exam simulators, live virtual and in-person classes, and the physical Sputnik smartbook guides. Founded in 2001 and online since 2015, the company is a seed-stage portfolio company of 500 Global. It is a consumer-facing EdTech platform and publishes no public developer API surface at this time; this profile is maintained in the API Evangelist network for tracking and enrichment.
image: https://www.misionadmision.com
layout: provider
modified: '2026-07-20'
name: Mision Admision
nav: Providers
network: true
overview: 'Mision Admision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Exam Preparation, and E-Learning.


  Mision Admision''s developer surface includes engineering blog, pricing, signup flow, support, and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 18.4
      score: 4.8
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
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
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mision-admision/mision-admision-2026-08-07T183740.png
security:
- kind: domain-security
  name: Mision Admision Domain Security
  slug: mision-admision-domain-security
  summary_line: TLSv1.3
slug: mision-admision
tags:
- Company
- Education
- EdTech
- Exam Preparation
- E-Learning
- Mexico
- Consumer
website: https://misionadmision.com
---
