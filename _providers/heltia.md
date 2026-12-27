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
  url: https://www.getheltia.com
- group: company
  title: ''
  type: About
  url: https://www.getheltia.com/hakkimizda
- group: company
  title: ''
  type: Blog
  url: https://www.getheltia.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.getheltia.com/iletisim
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getheltia.com/belge/kisisel-veri-aydinlatma-metni
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getheltia.com/belge/kullanim-kosullari
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getheltia/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/getheltia/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@getheltia
- group: auth
  href: https://artifacts.apis.io/heltia/security/heltia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heltia-domain-security.yml
created: '2026-07-17'
description: Heltia is a Turkish digital mental-health and employee-wellbeing platform (an Employee Assistance Platform, EAP) that connects individuals and corporate employees with licensed psychologists and dietitians for online therapy, counseling and nutrition support. Its consumer app offers video sessions with experts, self-assessment tests (anxiety, depression, OCD, motivation) and an expert-reviewed blog, while its corporate products — Esenlik (wellbeing), Sağlık Yönetimi (health management) and brokerage — give employers measurable workforce mental-health programs. Backed by Northzone. Heltia does not currently publish a public developer API, SDK or documentation surface.
image: https://media.getheltia.com/web/heltia-logo.webp
layout: provider
modified: '2026-07-19'
name: Heltia
nav: Providers
network: true
overview: 'Heltia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Telehealth, and Employee Wellbeing.


  Heltia''s developer surface includes engineering blog, support, YouTube channel, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.11
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.1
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
screenshot: https://apis.io/screenshots/heltia/heltia-2026-07-25T220959.png
security:
- kind: domain-security
  name: Heltia Domain Security
  slug: heltia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heltia
tags:
- Company
- Healthcare
- Mental Health
- Telehealth
- Employee Wellbeing
- EAP
- Digital Health
- Therapy
- Nutrition
website: https://www.getheltia.com
---
