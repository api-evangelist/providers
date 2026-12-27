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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/infokmv-ru/llms/infokmv-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infokmv-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/infokmv-ru/mcp/infokmv-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/infokmv-ru-mcp.yml
- group: agent
  href: https://artifacts.apis.io/infokmv-ru/well-known/infokmv-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infokmv-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/infokmv-ru/hosts/infokmv-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infokmv-ru-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://infokmv.ru/kmv/news/
- group: auth
  href: https://artifacts.apis.io/infokmv-ru/security/infokmv-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infokmv-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infokmv.ru/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite the site being publicly accessible.
  evidence:
  - status: 405
    url: https://infokmv.ru/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: КМВ INFO – новостной портал, посвящённый событиям в Кавминводе и Ставропольском крае. Сайт публикует свежие новости о ДТП, чрезвычайных происшествиях, отключениях электроэнергии, официальных заявлениях, афишах, ценах на бензин, вакансиях и местных магазинах. Информация распространяется через собственные каналы в мессенджерах MAX и Telegram, обеспечивая быстрый доступ к важным локальным сообщениям для жителей региона.
image: https://infokmv.ru/avatars/kmv%402x.webp
layout: provider
mcp_servers:
- description: Remote MCP server at infokmv.ru.
  name: КМВ INFO MCP Server
  slug: infokmv-ru-mcp-yml
modified: '2026-11-12'
name: КМВ INFO
nav: Providers
network: true
overview: КМВ INFO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include News, Regional, Russia, Transportation, and Community.
random_paper: 38
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 60.0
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
  previous_composite: 4.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infokmv-ru/infokmv-ru-2026-12-08T220617.png
security:
- kind: domain-security
  name: КМВ INFO Domain Security
  slug: infokmv-ru-domain-security
  summary_line: TLSv1.3 · DMARC
slug: infokmv-ru
tags:
- News
- Regional
- Russia
- Transportation
- Community
website: https://infokmv.ru/
---
