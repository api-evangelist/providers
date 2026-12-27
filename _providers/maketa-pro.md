---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Maketa Agentic Access
  operation_count: 16
  slug: maketa-pro-agentic-access
  summary_line: 16 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://maketa.pro/maketa/api
  baseurl_source: declared
  description: 'Автономные ИИ-агенты: песочная регистрация и свои доски'
  name: Maketa Agent API
  slug: maketa-pro-agent-api
- baseURL: https://maketa.pro/maketa/api
  baseurl_source: declared
  description: Доски (создание, сохранение, чтение)
  name: Maketa Boards API
  slug: maketa-pro-boards-api
- baseURL: https://maketa.pro/maketa/api
  baseurl_source: declared
  description: 'Проектные ключи mk_pk_ (постоянный headless-доступ к одной доске, push-only: POST /screen/push и push-инструменты MCP; хранятся как sha256)'
  name: Maketa Keys API
  slug: maketa-pro-keys-api
- baseURL: https://maketa.pro/maketa/api
  baseurl_source: declared
  description: Служебное
  name: Maketa Misc API
  slug: maketa-pro-misc-api
- baseURL: https://maketa.pro/maketa/api
  baseurl_source: declared
  description: Экраны из кода и ветки
  name: Maketa Screens API
  slug: maketa-pro-screens-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/maketa-pro/capabilities/maketa-pro-capability-edges.yml
  title: Maketa Business Capability Map
  type: CapabilityMap
  url: capabilities/maketa-pro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/maketa-pro/agentic-access/maketa-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maketa-pro-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/maketa-pro/rules/maketa-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/maketa-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/maketa-pro/json-ld/maketa-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maketa-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/maketa-pro/vocabulary/maketa-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maketa-pro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/maketa-pro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/maketa-pro/data-model/maketa-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maketa-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/maketa-pro/errors/maketa-pro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maketa-pro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maketa-pro/conformance/maketa-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maketa-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maketa-pro/llms/maketa-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maketa-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/maketa-pro/well-known/maketa-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maketa-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/maketa-pro/hosts/maketa-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maketa-pro-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maketa.pro/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://maketa.pro/docs/
- group: auth
  href: https://artifacts.apis.io/maketa-pro/authentication/maketa-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maketa-pro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/maketa-pro/security/maketa-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maketa-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maketa.pro/
created: '2026-11-17'
description: Maketa is a no‑code screen constructor for application prototypes, allowing users to design interactive mockups without programming or design skills. The platform offers AI‑assisted screen generation, fixed‑price plans, and free drawing capabilities, targeting rapid prototyping and client communication. It provides a clickable prototype that can serve as a functional specification or a shareable link for stakeholders.
image: https://maketa.pro/img/maketa-og.png
json_schemas:
- name: Doc
  property_count: 4
  slug: maketa-pro-doc
- name: PatchRequest
  property_count: 5
  slug: maketa-pro-patch-request
- name: Screen
  property_count: 13
  slug: maketa-pro-screen
jsonld:
- class_count: 11
  name: Maketa Pro Context
  property_count: 66
  slug: maketa-pro-context
layout: provider
modified: '2026-11-17'
name: Maketa
nav: Providers
network: true
overview: 'Maketa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent API, Boards API, Keys API, and 2 more. Tagged areas include No-Code, Prototyping, Screen-Constructor, AI-assisted, and Mockup.


  The Maketa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Maketa''s developer surface includes API reference, authentication, and 15 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Maketa API Rules
  rule_count: 58
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 3
  slug: maketa-pro-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 32.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/maketa-pro/maketa-pro-2026-12-08T225849.png
security:
- kind: authentication
  name: Maketa Authentication
  slug: maketa-pro-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Maketa Domain Security
  slug: maketa-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 2
skills:
- name: maketa-pro-key-management
  slug: maketa-pro-key-management
  url: https://artifacts.apis.io/maketa-pro/skills/maketa-pro-key-management.md
- name: maketa-pro-push-code-screen-branch
  slug: maketa-pro-push-code-screen-branch
  url: https://artifacts.apis.io/maketa-pro/skills/maketa-pro-push-code-screen-branch.md
slug: maketa-pro
tags:
- No-Code
- Prototyping
- Screen-Constructor
- AI-assisted
- Mockup
website: https://maketa.pro/
---
