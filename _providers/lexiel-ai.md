---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Lexiel Agentic Access
  operation_count: 24
  slug: lexiel-ai-agentic-access
  summary_line: 24 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.lexiel.ai
  baseurl_source: declared
  description: Calendario, plazos y eventos
  name: Lexiel Agenda API
  slug: lexiel-ai-agenda-api
- baseURL: https://api.lexiel.ai
  baseurl_source: declared
  description: Métricas de rendimiento y benchmarks del mercado
  name: Lexiel Analítica API
  slug: lexiel-ai-anal-tica-api
- baseURL: https://api.lexiel.ai
  baseurl_source: declared
  description: Conversaciones con la IA jurídica de Lexiel
  name: Lexiel Chat IA API
  slug: lexiel-ai-chat-ia-api
- baseURL: https://api.lexiel.ai
  baseurl_source: declared
  description: Gestión de clientes y contactos
  name: Lexiel Clientes API
  slug: lexiel-ai-clientes-api
- baseURL: https://api.lexiel.ai
  baseurl_source: declared
  description: Subida, procesamiento y búsqueda de documentos
  name: Lexiel Documentos API
  slug: lexiel-ai-documentos-api
- baseURL: https://api.lexiel.ai
  baseurl_source: declared
  description: Gestión de expedientes judiciales y extrajudiciales
  name: Lexiel Expedientes API
  slug: lexiel-ai-expedientes-api
- baseURL: https://api.lexiel.ai
  baseurl_source: declared
  description: Facturas, presupuestos y registro de tiempos
  name: Lexiel Facturación API
  slug: lexiel-ai-facturaci-n-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/lexiel-ai/capabilities/lexiel-ai-capability-edges.yml
  title: Lexiel Business Capability Map
  type: CapabilityMap
  url: capabilities/lexiel-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lexiel-ai/agentic-access/lexiel-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lexiel-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lexiel-ai/plans/lexiel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lexiel-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lexiel-ai/rules/lexiel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lexiel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lexiel-ai/json-ld/lexiel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lexiel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/lexiel-ai/vocabulary/lexiel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lexiel-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lexiel-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lexiel-ai/data-model/lexiel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lexiel-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lexiel-ai/changelog/lexiel-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lexiel-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/lexiel-ai/errors/lexiel-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lexiel-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lexiel-ai/conformance/lexiel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lexiel-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lexiel-ai/llms/lexiel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexiel-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/lexiel-ai/well-known/lexiel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lexiel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lexiel-ai/hosts/lexiel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lexiel-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lexiel.ai/es/terminos
- group: auth
  title: ''
  type: Security
  url: https://lexiel.ai/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lexiel.ai/es/privacidad
- group: start
  title: ''
  type: Login
  url: https://app.lexiel.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lexiel.ai/es/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://lexiel.ai/es/changelog
- group: company
  title: ''
  type: Blog
  url: https://lexiel.ai/es/blog
- group: auth
  href: https://artifacts.apis.io/lexiel-ai/authentication/lexiel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lexiel-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lexiel-ai/security/lexiel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexiel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lexiel.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://lexiel.ai/es
- group: commercial
  title: ''
  type: Pricing
  url: https://lexiel.ai/es/precios/particular
created: '2026-11-15'
description: Lexiel provides an AI‑powered legal assistant platform for law firms and professionals. It offers automated document drafting, case management, and compliance tools, leveraging verified jurisprudence from Spanish courts. Users can access a free trial, subscription plans, and a knowledge academy. The service targets citizens, freelancers, lawyers, and enterprises across Spain and Latin America.
image: https://lexiel.ai/es/opengraph-image
json_schemas:
- name: CaseCreate
  property_count: 9
  slug: lexiel-ai-case-create
- name: Case
  property_count: 11
  slug: lexiel-ai-case
- name: CaseUpdate
  property_count: 5
  slug: lexiel-ai-case-update
- name: Document
  property_count: 14
  slug: lexiel-ai-document
- name: InvoiceCreate
  property_count: 5
  slug: lexiel-ai-invoice-create
- name: Invoice
  property_count: 11
  slug: lexiel-ai-invoice
jsonld:
- class_count: 13
  name: Lexiel Ai Context
  property_count: 45
  slug: lexiel-ai-context
layout: provider
modified: '2026-11-15'
name: Lexiel
nav: Providers
network: true
overview: 'Lexiel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agenda API, Analítica API, Chat IA API, and 4 more. Tagged areas include Legal Tech, Artificial Intelligence, Automation, Spain, and Latin America.


  The Lexiel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lexiel''s developer surface includes changelog, engineering blog, authentication, documentation, pricing, and 21 more developer resources.'
plans:
- name: Lexiel Plans Pricing
  plan_count: 7
  slug: lexiel-ai-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Lexiel API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: lexiel-ai-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.57
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lexiel-ai/lexiel-ai-2026-12-08T224519.png
security:
- kind: authentication
  name: Lexiel Authentication
  slug: lexiel-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lexiel Domain Security
  slug: lexiel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lexiel-ai
tags:
- Legal Tech
- Artificial Intelligence
- Automation
- Spain
- Latin America
website: https://lexiel.ai/
---
