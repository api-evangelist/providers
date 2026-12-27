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
  url: https://aivick.co.jp/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://aivick.co.jp/news/feed/
- group: auth
  href: https://artifacts.apis.io/aivick/security/aivick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivick-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aivick/llms/aivick-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aivick-llms.txt
- group: company
  title: ''
  type: Website
  url: https://aivick.co.jp
coverage:
  checked: 2026-09-21
  detail: No OpenAPI or other machine-readable contract found on the site or common API endpoints.
  evidence:
  - status: 404
    url: https://aivick.co.jp/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-21'
description: Aivick株式会社は、食とICTを融合し、個人の健康と豊かな暮らしを支える企業です。パーソナル栄養、ウェルネス支援、無添加食品の開発などを通じて、ITと食のテクノロジーで最適な食事提供を実現します。京都発の宅配食サービスやシステムインテグレーション事業を展開し、健康管理ソリューションを提供しています。
layout: provider
modified: '2026-10-06'
name: Aivick
nav: Providers
network: true
overview: 'Aivick is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Tech, Health, ICT, and Wellness.


  Aivick''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 4.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aivick/aivick-2026-10-11T093502.png
security:
- kind: domain-security
  name: Aivick Domain Security
  slug: aivick-domain-security
  summary_line: TLSv1.2 · DMARC
slug: aivick
tags:
- Company
- Food Tech
- Health
- ICT
- Wellness
website: https://aivick.co.jp
---
