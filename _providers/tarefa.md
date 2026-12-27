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
  href: https://artifacts.apis.io/tarefa/security/tarefa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tarefa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tarefa.co
- group: start
  title: ''
  type: SignUp
  url: https://tarefa.co/registro/
- group: start
  title: ''
  type: Login
  url: https://tarefa.co/accounts/login
- group: commercial
  title: ''
  type: Pricing
  url: https://tarefa.co/memberships/
created: '2026-07-17'
description: Tarefa (tarefa.co) is an online study companion — "tu compañero de estudio" — for Spanish-speaking university and high-school students, offering structured learning paths, solved exercises ("ejercicios resueltos"), video tutorials, and practice materials across mathematics (calculus, differential equations, probability and statistics, numerical methods), physics (electromagnetism, Newtonian mechanics, energy), and chemistry (inorganic, organic, gas laws, atomic structure, electrochemistry). It is a subscription-based B2C EdTech platform backed by 500 Global. Tarefa exposes no public developer API or documentation at this time; this profile captures its public web surface and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tarefa.png
layout: provider
modified: '2026-07-21'
name: Tarefa
nav: Providers
network: true
overview: 'Tarefa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Online Courses.


  Tarefa''s developer surface includes signup flow, pricing, and 3 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.05
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tarefa/tarefa-2026-09-02T162539.png
security:
- kind: domain-security
  name: Tarefa Domain Security
  slug: tarefa-domain-security
  summary_line: TLSv1.3
slug: tarefa
tags:
- Company
- Education
- EdTech
- E-Learning
- Online Courses
- STEM
- Mathematics
- Physics
- Chemistry
- Latin America
- Spanish
website: https://tarefa.co
---
