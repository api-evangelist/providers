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
- description: MCP JSON-RPC endpoint providing catalog of MCP servers.
  name: MCP Catalog RPC
  slug: mcp-catalog-rpc
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/mcp-catalog-ru/llms/mcp-catalog-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcp-catalog-ru-llms.txt
- group: auth
  href: https://artifacts.apis.io/mcp-catalog-ru/well-known/mcp-catalog-ru-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mcp-catalog-ru-security.txt
- group: agent
  href: https://artifacts.apis.io/mcp-catalog-ru/well-known/mcp-catalog-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcp-catalog-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcp-catalog-ru/hosts/mcp-catalog-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcp-catalog-ru-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://mcp-catalog.ru/categories/security
- group: build
  title: ''
  type: SDKs
  url: https://mcp-catalog.ru/servers/2s-io/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atomno-mcp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp-catalog.ru/servers/vertexstudio/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://mcp-catalog.ru/servers/proofpane/releases
- group: auth
  href: https://artifacts.apis.io/mcp-catalog-ru/security/mcp-catalog-ru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcp-catalog-ru-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcp-catalog-ru/security/mcp-catalog-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcp-catalog-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcp-catalog.ru/
- group: company
  title: ''
  type: Blog
  url: https://mcp-catalog.ru/blog
- group: docs
  title: ''
  type: APIReference
  url: https://mcp-catalog.ru/api/catalog.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcp-catalog.ru/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcp-catalog.ru/privacy
coverage:
  checked: '2026-11-18'
  detail: Provider's documentation pages are JavaScript-rendered and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://mcp-catalog.ru/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Каталог MCP-серверов по-русски – это открытый каталог, собирающий и описывающий более 3000 MCP‑серверов, поддерживаемых в России. Он предоставляет русскоязычные описания, ссылки на исходный код и документацию, а также категории, туториалы и сравнения, помогая разработчикам быстро находить и интегрировать нужные серверы для баз данных, CRM, финансов, AI‑моделей и других сервисов.
image: https://mcp-catalog.ru/opengraph-image?0c112b98d2688e8e
layout: provider
modified: '2026-11-18'
name: Каталог MCP-серверов по-русски
nav: Providers
network: true
overview: 'Каталог MCP-серверов по-русски is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Catalog, Russian, MCP, and Open Source.


  Каталог MCP-серверов по-русски''s developer surface includes changelog, engineering blog, API reference, and 13 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Каталог MCP-серверов по-русски Domain Security
  slug: mcp-catalog-ru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Каталог MCP-серверов по-русски Vulnerability Disclosure
  slug: mcp-catalog-ru-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mcp-catalog-ru
tags:
- Company
- Catalog
- Russian
- MCP
- Open Source
website: https://mcp-catalog.ru/
---
