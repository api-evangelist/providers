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
api_count: 1
apis:
- description: API documentation referenced from the company's documentation site. No machine‑readable contract was found.
  name: MM7 API
  slug: mm7-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://www.mm7.ru/
- group: agent
  href: https://artifacts.apis.io/mm7-ru/llms/mm7-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mm7-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/mm7-ru/mcp/mm7-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mm7-ru-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mm7-ru/well-known/mm7-ru-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mm7-ru-www-security.txt
- group: auth
  href: https://artifacts.apis.io/mm7-ru/well-known/mm7-ru-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mm7-ru-security.txt
- group: agent
  href: https://artifacts.apis.io/mm7-ru/well-known/mm7-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mm7-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/mm7-ru/hosts/mm7-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mm7-ru-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://mm7.ru/news/
- group: docs
  title: ''
  type: Documentation
  url: https://help.mm7.ru/
- group: auth
  href: https://artifacts.apis.io/mm7-ru/security/mm7-ru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mm7-ru-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mm7-ru/security/mm7-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mm7-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mm7.ru/
coverage:
  checked: '2026-11-18'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://mm7.ru/company/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: ММ7 – IT‑компания, специализирующаяся на автоматизации бизнеса с использованием решений 1С. Основана в 2023 году, работает в России, предоставляя услуги по внедрению, сопровождению и аренде 1С, а также облачным сервисам. Компания имеет статус официального партнёра 1С и 1С‑Битрикс, сертифицирована и обслуживает клиентов по всей стране, предлагая решения от франчайзинга до интеграции с 1С‑Битрикс.
image: https://mm7.ru:443/upload/CAllcorp3/6b7/mn06q0zf8myi07v15khco86diqebvbnt.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mm7.ru requiring an API key.
  name: ММ7 MCP Server
  slug: mm7-ru-mcp-yml
modified: '2026-11-18'
name: ММ7
nav: Providers
network: true
overview: 'ММ7 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IT Services, 1C Solutions, Automation, Russia, and Software Development.


  ММ7''s developer surface includes documentation and 11 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 10.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 78.3
    operational_transparency: 9.5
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
  previous_composite: 10.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ММ7 Domain Security
  slug: mm7-ru-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ММ7 Vulnerability Disclosure
  slug: mm7-ru-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mm7-ru
tags:
- IT Services
- 1C Solutions
- Automation
- Russia
- Software Development
website: https://mm7.ru/
---
