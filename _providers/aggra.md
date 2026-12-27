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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://moneytor.in/blog/
- group: company
  title: ''
  type: Website
  url: https://moneytor.in
- group: auth
  href: https://artifacts.apis.io/aggra/security/aggra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aggra-domain-security.yml
created: '2026-07-17'
description: Aggra Technologies Private Limited operates Moneytor, an autonomous, self-learning platform for stressed loan recovery. Founded in 2017 in Mumbai, India by Ayush Srivastava and Anubhav Singh, Moneytor delivers debt management, collections, enterprise collections software, and distressed-debt / portfolio purchase solutions to lenders. The SaaS platform applies machine learning and automation to digitize the collections process — automating settlements, offering borrowers customized repayment plans, orchestrating multi-channel borrower communications, tracking overdue accounts, sending automated reminders, and surfacing real-time reporting and analytics — helping lenders collect and liquidate their consumer loan portfolios. Backed by 500 Global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aggra.png
layout: provider
modified: '2026-10-06'
name: Aggra
nav: Providers
network: true
overview: 'Aggra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Debt Collection, Lending, and Collection.


  Aggra''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aggra/aggra-2026-07-25T195258.png
security:
- kind: domain-security
  name: Aggra Domain Security
  slug: aggra-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aggra
tags:
- Company
- Fintech
- Debt Collection
- Lending
- Collection
- Software-as-a-Service
- Machine Learning
- India
website: https://moneytor.in
---
