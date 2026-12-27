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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://celus.io
- group: start
  title: ''
  type: SignUp
  url: https://app.celus.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.celus.io
- group: company
  title: ''
  type: Blog
  url: https://www.celus.io/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.celus.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/celus/security/celus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celus-domain-security.yml
- group: other
  href: https://artifacts.apis.io/celus/privacy/celus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/celus-privacy-policy.yml
created: '2026-07-17'
description: CELUS GmbH is a Munich-based electronics design automation company building an AI-driven, cloud design platform that automates the early stages of printed circuit board (PCB) engineering. The CELUS Design Platform turns high-level product requirements into schematics, part selections and layout-ready outputs in minutes rather than days by combining AI-powered component search with its proprietary CUBO component knowledge base, then handing off EDA-compatible files to tools like Altium and KiCad. Founded by Alexander and Tobias Pohl and backed by Earlybird and Speedinvest, CELUS targets hardware engineers and manufacturers pursuing digital transformation of the electronics design workflow. The platform is a closed SaaS product accessed through app.celus.io; as of this enrichment pass CELUS publishes no public developer API, OpenAPI specification, or developer portal.
image: https://www.celus.io/favicon.ico
layout: provider
modified: '2026-07-18'
name: Celus
nav: Providers
network: true
overview: 'Celus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electronics, EDA, PCB Design, and Design Automation.


  Celus'' developer surface includes signup flow, engineering blog, and 5 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/celus/celus-2026-07-25T204912.png
security:
- kind: domain-security
  name: Celus Domain Security
  slug: celus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: celus
tags:
- Company
- Electronics
- EDA
- PCB Design
- Design Automation
- Artificial Intelligence
- Hardware
- Engineering
website: https://celus.io
---
