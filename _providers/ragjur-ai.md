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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: RAGJur Agentic Access
  operation_count: 38
  slug: ragjur-ai-agentic-access
  summary_line: 38 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.ragjur.ai
  baseurl_source: declared
  description: Alertas jurimétricos
  name: RAGJur Alertas API
  slug: ragjur-ai-alertas-api
- baseURL: https://api.ragjur.ai
  baseurl_source: declared
  description: Busca textual, híbrida, similaridade e clusters
  name: RAGJur Busca API
  slug: ragjur-ai-busca-api
- baseURL: https://api.ragjur.ai
  baseurl_source: declared
  description: Classificação direcional em massa
  name: RAGJur Classificação API
  slug: ragjur-ai-classifica-o-api
- baseURL: https://api.ragjur.ai
  baseurl_source: declared
  description: Monitoramento do Diário de Justiça Eletrônico Nacional
  name: RAGJur DJEN API
  slug: ragjur-ai-djen-api
- baseURL: https://api.ragjur.ai
  baseurl_source: declared
  description: Recursos generativos fundamentados no índice
  name: RAGJur IA API
  slug: ragjur-ai-ia-api
- baseURL: https://api.ragjur.ai
  baseurl_source: declared
  description: Métricas estatísticas por tema, turma e relator (ver https://docs.ragjur.ai/jurimetria)
  name: RAGJur Jurimetria API
  slug: ragjur-ai-jurimetria-api
- baseURL: https://api.ragjur.ai
  baseurl_source: declared
  description: Health e metadados
  name: RAGJur Sistema API
  slug: ragjur-ai-sistema-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/ragjur-ai/capabilities/ragjur-ai-capability-edges.yml
  title: RAGJur Business Capability Map
  type: CapabilityMap
  url: capabilities/ragjur-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ragjur-ai/agentic-access/ragjur-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ragjur-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ragjur-ai/rules/ragjur-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ragjur-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ragjur-ai/json-ld/ragjur-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ragjur-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ragjur-ai/vocabulary/ragjur-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ragjur-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ragjur-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ragjur-ai/data-model/ragjur-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ragjur-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ragjur-ai/changelog/ragjur-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ragjur-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ragjur-ai/authentication/ragjur-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ragjur-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/ragjur-ai/lifecycle/ragjur-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ragjur-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ragjur-ai/lifecycle/ragjur-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ragjur-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ragjur-ai/errors/ragjur-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ragjur-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ragjur-ai/conformance/ragjur-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ragjur-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ragjur-ai/llms/ragjur-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ragjur-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ragjur-ai/hosts/ragjur-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ragjur-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ragjur-ai/vendors/ragjur-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ragjur-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ragjur.ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://ragjur.ai/docs/changelog
- group: auth
  href: https://artifacts.apis.io/ragjur-ai/scopes/ragjur-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ragjur-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ragjur-ai/security/ragjur-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ragjur-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ragjur.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://ragjur.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.ragjur.ai/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://ragjur.ai/precos
- group: operate
  title: ''
  type: Support
  url: https://ragjur.ai/suporte
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ragjur.ai/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ragjur.ai/privacidade
created: '2026-11-22'
description: RAGJur provides jurimetria and AI-powered legal search over 120 million Brazilian court decisions. It offers a REST API with hybrid BM25 and embedding search, citation verification, and real-time results. The platform includes documentation, pricing, support, and compliance pages, and integrates with legal tech partners.
image: https://ragjur.ai/og-image.png
json_schemas:
- name: AlertaInput
  property_count: 8
  slug: ragjur-ai-alerta-input
- name: Documento
  property_count: 20
  slug: ragjur-ai-documento
- name: Julgado
  property_count: 22
  slug: ragjur-ai-julgado
- name: MonitorDjenInput
  property_count: 11
  slug: ragjur-ai-monitor-djen-input
- name: PeriodoTaxa
  property_count: 7
  slug: ragjur-ai-periodo-taxa
- name: SimilaridadeResposta
  property_count: 4
  slug: ragjur-ai-similaridade-resposta
jsonld:
- class_count: 10
  name: Ragjur Ai Context
  property_count: 60
  slug: ragjur-ai-context
layout: provider
modified: '2026-11-22'
name: RAGJur
nav: Providers
network: true
overview: 'RAGJur publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Alertas API, Busca API, Classificação API, and 4 more. Tagged areas include Legal Tech, Artificial Intelligence, Search, Brazil, and Jurimetria.


  The RAGJur catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RAGJur''s developer surface includes changelog, authentication, documentation, API reference, pricing, support, and 21 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 120
  extends:
  - spectral:oas
  name: RAGJur API Rules
  rule_count: 79
  severity_counts:
    error: 65
    hint: 0
    info: 4
    warn: 10
  slug: ragjur-ai-rules
scopes:
- name: RAGJur Scopes
  scope_count: 1
  slug: ragjur-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 23.8
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RAGJur Authentication
  slug: ragjur-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: RAGJur Domain Security
  slug: ragjur-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ragjur-ai-alertas-workflow
  slug: ragjur-ai-alertas-workflow
  url: https://artifacts.apis.io/ragjur-ai/skills/ragjur-ai-alertas-workflow.md
- name: ragjur-ai-analyze-jurimetria
  slug: ragjur-ai-analyze-jurimetria
  url: https://artifacts.apis.io/ragjur-ai/skills/ragjur-ai-analyze-jurimetria.md
- name: ragjur-ai-batch-classify
  slug: ragjur-ai-batch-classify
  url: https://artifacts.apis.io/ragjur-ai/skills/ragjur-ai-batch-classify.md
slug: ragjur-ai
tags:
- Legal Tech
- Artificial Intelligence
- Search
- Brazil
- Jurimetria
website: https://ragjur.ai/
---
