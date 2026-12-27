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
  href: https://artifacts.apis.io/aprende/security/aprende-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aprende-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aprende.com
- group: company
  title: ''
  type: Blog
  url: https://aprende.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://aprende.com/preguntas-frecuentes/
- group: start
  title: ''
  type: Login
  url: https://campus.aprende.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aprende.com/terminos-y-condiciones/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aprende.com/avisos-de-privacidad/
- group: commercial
  href: https://artifacts.apis.io/aprende/terms/aprende-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aprende-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aprende/privacy/aprende-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aprende-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aprende/eligibility/aprende-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aprende-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aprende/data-license/aprende-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aprende-data-license.yml
created: '2026-07-17'
description: Aprende (Aprende Institute) is an online vocational education platform delivering Spanish-language courses and diplomados to Hispanic entrepreneurs and professionals across the United States and Latin America. The platform offers on-demand, mobile-friendly training across six main areas — gastronomy, entrepreneurship, wellness, beauty, skilled trades, and hospitality/events — taught by expert instructors, and is backed by 500 Global. It operates as a consumer education company with no public developer API surface; this profile tracks its identity and web properties in the API Evangelist network.
image: https://aprende.com/wp-content/uploads/2020/09/favicon.png
layout: provider
modified: '2026-07-18'
name: Aprende
nav: Providers
network: true
overview: 'Aprende is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, E-Learning, Vocational Training, and Online Courses.


  Aprende''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aprende/aprende-2026-07-25T200859.png
security:
- kind: domain-security
  name: Aprende Domain Security
  slug: aprende-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aprende
tags:
- Company
- Education
- E-Learning
- Vocational Training
- Online Courses
- EdTech
- Spanish
- Latin America
website: https://aprende.com
---
