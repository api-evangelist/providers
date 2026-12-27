---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Ведар Agentic Access
  operation_count: 29
  slug: vedarai-ru-agentic-access
  summary_line: 29 operations · 4 acting
api_count: 1
apis:
- baseURL: https://vedarai.ru
  baseurl_source: declared
  description: 'Agent2Agent 1.0 (и 0.3): текст Кузьмичу или точный вызов инструмента'
  name: Ведар A2a API
  slug: vedarai-ru-a2a-api
- baseURL: https://vedarai.ru
  baseurl_source: declared
  description: Места, маршруты и туры одним каталогом
  name: Ведар Catalog API
  slug: vedarai-ru-catalog-api
- baseURL: https://vedarai.ru
  baseurl_source: declared
  description: Манифесты, визитки и каталоги
  name: Ведар Discovery API
  slug: vedarai-ru-discovery-api
- baseURL: https://vedarai.ru
  baseurl_source: declared
  description: Model Context Protocol по Streamable HTTP
  name: Ведар MCP API
  slug: vedarai-ru-mcp-api
- baseURL: https://vedarai.ru
  baseurl_source: declared
  description: Карточка места
  name: Ведар Places API
  slug: vedarai-ru-places-api
- baseURL: https://vedarai.ru
  baseurl_source: declared
  description: Статус дня, сейсмика, вулканы
  name: Ведар Safety API
  slug: vedarai-ru-safety-api
- baseURL: https://vedarai.ru
  baseurl_source: declared
  description: Туры операторов и их реальная занятость
  name: Ведар Tours API
  slug: vedarai-ru-tours-api
- baseURL: https://vedarai.ru
  baseurl_source: declared
  description: Погода
  name: Ведар Weather API
  slug: vedarai-ru-weather-api
artifact_total: 22
asyncapis:
- description: ''
  name: Vedarai Ru Webhooks
  slug: vedarai-ru-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vedarai-ru/capabilities/vedarai-ru-capability-edges.yml
  title: Ведар Business Capability Map
  type: CapabilityMap
  url: capabilities/vedarai-ru-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vedarai-ru/agentic-access/vedarai-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vedarai-ru-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vedarai-ru/plans/vedarai-ru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vedarai-ru-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vedarai-ru/rules/vedarai-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/vedarai-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/vedarai-ru/json-ld/vedarai-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vedarai-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/vedarai-ru/vocabulary/vedarai-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vedarai-ru-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vedarai-ru/asyncapi/vedarai-ru-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vedarai-ru-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vedarai-ru/data-model/vedarai-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vedarai-ru-data-model.yml
- group: auth
  href: https://artifacts.apis.io/vedarai-ru/security/vedarai-ru-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vedarai-ru-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/vedarai-ru/errors/vedarai-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vedarai-ru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vedarai-ru/conformance/vedarai-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vedarai-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vedarai-ru/llms/vedarai-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vedarai-ru-llms.txt
- group: other
  href: https://artifacts.apis.io/vedarai-ru/a2a/vedarai-ru-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vedarai-ru-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vedarai-ru/mcp/vedarai-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vedarai-ru-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vedarai-ru/well-known/vedarai-ru-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vedarai-ru-security.txt
- group: agent
  href: https://artifacts.apis.io/vedarai-ru/well-known/vedarai-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vedarai-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/vedarai-ru/hosts/vedarai-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vedarai-ru-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://vedarai.ru/help
- group: start
  title: ''
  type: SignUp
  url: https://vedarai.ru/register
- group: company
  title: ''
  type: Blog
  url: https://vedarai.ru/blog
- group: docs
  title: ''
  type: APIReference
  url: https://vedarai.ru/llms.txt
- group: auth
  href: https://artifacts.apis.io/vedarai-ru/security/vedarai-ru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vedarai-ru-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vedarai-ru/security/vedarai-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vedarai-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vedarai.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://vedarai.ru/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vedarai.ru/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vedarai.ru/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://vedarai.ru/plans
created: '2026-11-27'
description: Ведар – туристическая платформа, помогающая безопасно планировать поездки по Камчатке. С помощью AI‑помощника, офлайн‑карты, интеграции с МЧС и широкого каталога туров, сервис предоставляет информацию о маршрутах, местах, рыбалке и безопасности, позволяя туристам готовиться к экстремальным условиям и получать поддержку в реальном времени.
image: https://vedarai.ru/images/og/vedar-1200x630.jpg
json_schemas:
- name: A2ASendMessageRequest
  property_count: 2
  slug: vedarai-ru-a2-asend-message-request
- name: PlaceDetailResponse
  property_count: 2
  slug: vedarai-ru-place-detail-response
- name: SafetyStatusResponse
  property_count: 2
  slug: vedarai-ru-safety-status-response
- name: SeismicResponse
  property_count: 6
  slug: vedarai-ru-seismic-response
- name: VolcanicResponse
  property_count: 4
  slug: vedarai-ru-volcanic-response
- name: WeatherResponse
  property_count: 2
  slug: vedarai-ru-weather-response
jsonld:
- class_count: 54
  name: Vedarai Ru Context
  property_count: 113
  slug: vedarai-ru-context
layout: provider
mcp_servers:
- description: Remote MCP server at vedarai.ru.
  name: Ведар MCP Server
  slug: vedarai-ru-mcp-yml
modified: '2026-11-27'
name: Ведар
nav: Providers
network: true
overview: 'Ведар publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including A2a API, Catalog API, Discovery API, and 5 more. Tagged areas include Tours, SOS, and Kamchatka.


  The Ведар catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ведар''s developer surface includes support, signup flow, engineering blog, API reference, documentation, pricing, and 22 more developer resources.'
plans:
- name: Ведар Plans Pricing
  plan_count: 3
  slug: vedarai-ru-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Ведар API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 11
  slug: vedarai-ru-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.8
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Ведар Domain Security
  slug: vedarai-ru-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ведар Vulnerability Disclosure
  slug: vedarai-ru-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vedarai-ru
tags:
- Tours
- SOS
- Kamchatka
website: https://vedarai.ru/
---
