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
api_count: 1
apis:
- description: 'REST interface of the Transwarp Hippo distributed vector database. The published reference covers database and table operations, data writes, import/export (standalone mode), index operations, vector '
  name: Transwarp Hippo RESTful API
  slug: hippo-restful-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/transwarp/security/transwarp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transwarp-domain-security.yml
- group: build
  href: https://artifacts.apis.io/transwarp/packages/transwarp-packages.yml
  title: ''
  type: Packages
  url: packages/transwarp-packages.yml
- group: build
  href: https://artifacts.apis.io/transwarp/packages/transwarp-packages.yml
  title: ''
  type: SDKs
  url: packages/transwarp-packages.yml
- group: agent
  href: https://artifacts.apis.io/transwarp/well-known/transwarp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transwarp-well-known.yml
- group: agent
  href: https://artifacts.apis.io/transwarp/llms/transwarp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transwarp-llms.txt
- group: operate
  href: https://artifacts.apis.io/transwarp/changelog/transwarp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/transwarp-changelog.yml
- group: company
  title: ''
  type: Website
  url: https://www.transwarp.cn
- group: docs
  title: ''
  type: Documentation
  url: https://www.transwarp.cn/doc
- group: docs
  title: ''
  type: APIReference
  url: https://www.transwarp.cn/doc/hippo/2.0-CN/restful-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.transwarp.cn/doc/tdh-community-edition/2024.5/TDH-CE-QuickStartManual
- group: company
  title: ''
  type: Blog
  url: https://www.transwarp.cn/blog
- group: operate
  title: ''
  type: Support
  url: https://community.transwarp.cn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transwarp.cn/clause
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transwarp.cn/privacy
- group: commercial
  href: https://artifacts.apis.io/transwarp/terms/transwarp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transwarp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transwarp/privacy/transwarp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transwarp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transwarp/eligibility/transwarp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transwarp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/transwarp/ai-preferences/transwarp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/transwarp-ai-preferences.yml
created: '2026-07-17'
description: Transwarp Technology (星环科技) is a Shanghai-based enterprise big data and AI infrastructure software company backed by Qiming Venture Partners. Its self-hosted platform spans Transwarp Data Hub (TDH, including a free Community Edition) with the Inceptor SQL analytics engine, Slipstream real-time stream computing, Hyperbase wide-table store, StellarDB distributed graph database, TimeLyre time-series and Scope search engines, the ArgoDB analytical database, the Sophon AI platform (Base, MLDev, MLOps, LLMOps), the TDC data cloud, and the Hippo distributed vector database. Hippo exposes a documented RESTful API and Python API, with an official hippo-api client library published on PyPI.
image: https://community.transwarp.cn/_nuxt/logo.A4InilEF.png
layout: provider
modified: '2026-07-21'
name: Transwarp
nav: Providers
network: true
overview: 'Transwarp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Big Data, Database, Vector Search, and Artificial Intelligence.


  Transwarp''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, support, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 22.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 21.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transwarp/transwarp-2026-09-02T164138.png
security:
- kind: domain-security
  name: Transwarp Domain Security
  slug: transwarp-domain-security
  summary_line: TLSv1.3 · HSTS
slug: transwarp
tags:
- Company
- Big Data
- Database
- Vector Search
- Artificial Intelligence
- Data Analytics
- Graph Databases
- China
website: https://www.transwarp.cn
---
