---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: NexIP Agentic Access
  operation_count: 64
  slug: nexip-ru-agentic-access
  summary_line: 64 operations · 28 acting
api_count: 1
apis:
- baseURL: https://nexip.ru
  baseurl_source: declared
  description: Тариф, подписка и платежи пользователя.
  name: NexIP Billing API
  slug: nexip-ru-billing-api
- baseURL: https://nexip.ru
  baseurl_source: declared
  description: Сравнение сайтов и метрик.
  name: NexIP Comparisons API
  slug: nexip-ru-comparisons-api
- baseURL: https://nexip.ru
  baseurl_source: declared
  description: Мониторы, проверки и инциденты.
  name: NexIP Monitoring API
  slug: nexip-ru-monitoring-api
- baseURL: https://nexip.ru
  baseurl_source: declared
  description: Уведомления и настройки доставки.
  name: NexIP Notifications API
  slug: nexip-ru-notifications-api
- baseURL: https://nexip.ru
  baseurl_source: declared
  description: Публичные данные IP, доменов и сайтов.
  name: NexIP Public Entities API
  slug: nexip-ru-public-entities-api
- baseURL: https://nexip.ru
  baseurl_source: declared
  description: Создание и управление отчётами.
  name: NexIP Reports API
  slug: nexip-ru-reports-api
- baseURL: https://nexip.ru
  baseurl_source: declared
  description: Полные SEO-аудиты сайтов.
  name: NexIP SEO Audit API
  slug: nexip-ru-seo-audit-api
- baseURL: https://nexip.ru
  baseurl_source: declared
  description: Состояние REST API.
  name: NexIP System API
  slug: nexip-ru-system-api
- baseURL: https://nexip.ru
  baseurl_source: declared
  description: Диагностические инструменты NexIP.
  name: NexIP Tools API
  slug: nexip-ru-tools-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/nexip-ru/capabilities/nexip-ru-capability-edges.yml
  title: NexIP Business Capability Map
  type: CapabilityMap
  url: capabilities/nexip-ru-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nexip-ru/agentic-access/nexip-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexip-ru-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nexip-ru/plans/nexip-ru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexip-ru-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nexip-ru/rules/nexip-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/nexip-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/nexip-ru/json-ld/nexip-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nexip-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/nexip-ru/vocabulary/nexip-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexip-ru-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nexip-ru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nexip-ru/data-model/nexip-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexip-ru-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexip-ru/conventions/nexip-ru-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nexip-ru-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexip-ru/conventions/nexip-ru-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexip-ru-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexip-ru/errors/nexip-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexip-ru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexip-ru/conformance/nexip-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexip-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nexip-ru/llms/nexip-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexip-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexip-ru/well-known/nexip-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexip-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexip-ru/hosts/nexip-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexip-ru-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://nexip.ru/api/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexip.ru/terms
- group: operate
  title: ''
  type: Support
  url: https://nexip.ru/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexip.ru/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nexip.ru/pricing
- group: start
  title: ''
  type: Login
  url: https://nexip.ru/login
- group: company
  title: ''
  type: Blog
  url: https://nexip.ru/blog
- group: auth
  href: https://artifacts.apis.io/nexip-ru/authentication/nexip-ru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexip-ru-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nexip-ru/security/nexip-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexip-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexip.ru/
- group: docs
  title: ''
  type: APIReference
  url: https://nexip.ru/openapi.json
- group: agent
  title: ''
  type: llms
  url: https://nexip.ru/llms.txt
created: '2026-11-19'
description: 'nexip-ru is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://nexip.ru/theme-assets/nexip-aero/img/nexip-social-1200x630.png
json_schemas:
- name: CheckoutInput
  property_count: 0
  slug: nexip-ru-checkout-input
- name: ComparisonPreviousInput
  property_count: 1
  slug: nexip-ru-comparison-previous-input
- name: EntityRefreshInput
  property_count: 2
  slug: nexip-ru-entity-refresh-input
- name: GenericSuccess
  property_count: 3
  slug: nexip-ru-generic-success
- name: NotificationPreferencesInput
  property_count: 2
  slug: nexip-ru-notification-preferences-input
- name: ToolRequest
  property_count: 0
  slug: nexip-ru-tool-request
jsonld:
- class_count: 7
  name: Nexip Ru Context
  property_count: 16
  slug: nexip-ru-context
layout: provider
modified: '2026-11-19'
name: NexIP
nav: Providers
network: true
overview: 'NexIP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Billing API, Comparisons API, Monitoring API, and 6 more. Tagged areas include Company.


  The NexIP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NexIP''s developer surface includes support, pricing, engineering blog, authentication, API reference, and 22 more developer resources.'
plans:
- name: NexIP Plans Pricing
  plan_count: 4
  slug: nexip-ru-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: NexIP API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: nexip-ru-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 27.3
    discoverability: 55.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NexIP Authentication
  slug: nexip-ru-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: NexIP Domain Security
  slug: nexip-ru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: run-tool
  slug: nexip-ru-run-tool
  url: https://artifacts.apis.io/nexip-ru/skills/nexip-ru-run-tool.md
slug: nexip-ru
tags:
- Company
website: https://nexip.ru/
---
