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
  href: https://artifacts.apis.io/fidu/security/fidu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fidu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fidu.la
- group: operate
  title: ''
  type: Support
  url: https://soporte.fidu.la/es/
- group: operate
  title: ''
  type: HelpCenter
  url: https://soporte.fidu.la/es/
- group: start
  title: ''
  type: Login
  url: https://app.fidu.la/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fidu.la/privacy-es.html
created: '2026-07-17'
description: Fidu is an operating system and financial-services platform for private K-12 schools across Spanish-speaking Latin America. Founded in 2022 and headquartered in Buenos Aires, Argentina, Fidu digitizes the academic, administrative, financial, and communication processes of educational institutions in a single platform. School administrators send tuition statements and pay slips to families, who then pay tuition directly through the Fidu mobile app, and a "Parent Copilot" AI layer handles 24/7 automated responses, content generation, and academic-data synchronization with school information systems. Fidu raised a $5M seed round led by NFX and Lightspeed Venture Partners and reports more than 1,000 institutions across 10 countries and over 500,000 active users. Fidu does not currently publish a public developer program, API reference, or OpenAPI definition; this profile captures the company's real public web properties only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fidu.png
layout: provider
modified: '2026-07-19'
name: Fidu
nav: Providers
network: true
overview: 'Fidu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Fintech, Education, and Payments.


  Fidu''s developer surface includes support and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.76
      facet: regulatory
      mean: 18.4
      score: 0.0
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.12
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fidu/fidu-2026-07-25T214421.png
security:
- kind: domain-security
  name: Fidu Domain Security
  slug: fidu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fidu
tags:
- Company
- EdTech
- Fintech
- Education
- Payments
- Schools
- Latin America
- Software-as-a-Service
website: https://fidu.la
---
