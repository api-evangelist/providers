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
- description: API for HADL investment portfolio application
  name: HADL API
  slug: hadl-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/hadl-app/changelog/hadl-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hadl-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/hadl-app/llms/hadl-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hadl-app-llms.txt
- group: other
  href: https://artifacts.apis.io/hadl-app/hosts/hadl-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hadl-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.hadl.app/terms-of-use
- group: company
  title: ''
  type: Newsroom
  url: https://hadl.app/press
- group: start
  title: ''
  type: Login
  url: https://hadl.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.hadl.app/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hadl.app/
- group: auth
  href: https://artifacts.apis.io/hadl-app/security/hadl-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hadl-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hadl.app/
created: '2026-11-10'
description: Реальная доходность по каждой покупке, будущие дивиденды и купоны, ИИ-разбор портфеля. Счета всех брокеров и криптобирж — в одном портфеле, один токен на все. При продаже сам выбираешь, какие покупки закрыть. Полный доступ — от 83 ₽ в месяц. HADL предоставляет приложение для учета инвестиций, объединяя данные со всех финансовых счетов, позволяя анализировать доходность, дивиденды и использовать искусственный интеллект для разбора портфеля. Это решение помогает инвесторам принимать обоснованные решения и оптимизировать свои вложения.
image: https://hadl.app/img/og-image.jpg
layout: provider
modified: '2026-11-10'
name: HADL
nav: Providers
network: true
overview: 'HADL is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  HADL''s developer surface includes changelog, documentation, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 13.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hadl-app/hadl-app-2026-12-08T213726.png
security:
- kind: domain-security
  name: HADL Domain Security
  slug: hadl-app-domain-security
  summary_line: TLSv1.2 · DNSSEC
slug: hadl-app
tags:
- Company
website: https://hadl.app/
---
