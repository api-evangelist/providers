---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://nuevometodo.com
- group: company
  title: ''
  type: Blog
  url: https://nuevometodo.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuevometodo.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuevometodo.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://nuevometodo.com/faq
- group: auth
  href: https://artifacts.apis.io/nuevo-m-todo/security/nuevo-m-todo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuevo-m-todo-domain-security.yml
created: '2026-07-17'
description: 'Nuevo Método (NUME) is an international digital-health and corporate-wellness platform, headquartered in Mexico City and operating across 17 countries in Latin America and Europe. It helps insurers and enterprises deliver personalized wellbeing benefits to employees, customers, and their families across three pillars: mental health (psychology sessions, mindfulness, meditation, sleep tracking), physical health (24/7 virtual medical consultations, fertility guidance, menstrual-cycle tracking, health workshops), and lifestyle (personal-finance courses, financial advisory, and inspirational talks). The company runs a fully remote workforce and reports measurable client outcomes such as improved sleep, productivity, and employee retention. Founded and led by Dr. Ingrid Briggiler (CEO). No public API or developer portal is currently published; this profile captures the company''s identity and probed domain-security posture.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nuevo-m-todo.png
layout: provider
modified: '2026-07-20'
name: Nuevo Método
nav: Providers
network: true
overview: 'Nuevo Método is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Corporate Wellness, Employee Benefits, and Mental Health.


  Nuevo Método''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 9.7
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
screenshot: https://apis.io/screenshots/nuevo-m-todo/nuevo-m-todo-2026-08-07T185720.png
security:
- kind: domain-security
  name: Nuevo Método Domain Security
  slug: nuevo-m-todo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nuevo-m-todo
tags:
- Company
- Digital Health
- Corporate Wellness
- Employee Benefits
- Mental Health
- Telehealth
- Insurance
- Latin America
website: https://nuevometodo.com
---
