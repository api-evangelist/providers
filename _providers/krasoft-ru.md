---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for searching tenders, contracts and related procurement data.
  name: Krasoft Procurement API
  slug: procurement
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/krasoft-ru/plans/krasoft-ru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/krasoft-ru-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/krasoft-ru/mcp/krasoft-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/krasoft-ru-mcp.yml
- group: agent
  href: https://artifacts.apis.io/krasoft-ru/well-known/krasoft-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/krasoft-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/krasoft-ru/hosts/krasoft-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/krasoft-ru-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://krasoft.ru/news
- group: start
  title: ''
  type: Login
  url: http://lk.krasoft.ru/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zakupki.krasoft.ru/developers
- group: auth
  href: https://artifacts.apis.io/krasoft-ru/security/krasoft-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krasoft-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://krasoft.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://zakupki.krasoft.ru/integratsiya-api
created: '2026-11-14'
description: ИАС "Закупки" – платформа для государственных закупок в сфере медицины и медицинских изделий. Предлагает аналитические отчёты, автоматизированный мониторинг тендеров, инструменты контроля и бизнес‑интеллигенс, помогая компаниям принимать решения, снижать риски и оптимизировать расходы. Более 15 000 пользователей ежедневно используют сервис для анализа более 50 млн объявлений, получая полную картину рынка в реальном времени.
image: https://static.tildacdn.com/tild3530-3136-4633-b466-303637616362/Slice_1.png
layout: provider
mcp_servers:
- description: Remote MCP server at zakupki.krasoft.ru.
  name: ИАС "Закупки" MCP Server
  slug: krasoft-ru-mcp-yml
modified: '2026-11-14'
name: ИАС "Закупки"
nav: Providers
network: true
overview: 'ИАС "Закупки" is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Procurement, Analytics, Healthcare, Platform, and Russia.


  ИАС "Закупки"''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: ИАС "Закупки" Plans Pricing
  plan_count: 3
  slug: krasoft-ru-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 17.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 70.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/krasoft-ru/krasoft-ru-2026-12-08T223447.png
security:
- kind: domain-security
  name: ИАС "Закупки" Domain Security
  slug: krasoft-ru-domain-security
  summary_line: TLSv1.3
slug: krasoft-ru
tags:
- Procurement
- Analytics
- Healthcare
- Platform
- Russia
website: https://krasoft.ru/
---
