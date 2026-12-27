---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: cnpj.ai Agentic Access
  operation_count: 36
  slug: cnpj-ai-agentic-access
  summary_line: 36 operations
api_count: 4
apis:
- baseURL: https://api.cnpj.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Catálogo API from cnpj.ai — 1 operation(s) for catálogo.
  name: cnpj.ai Catálogo API
  slug: cnpj-ai-cat-logo-api
- baseURL: https://api.cnpj.ai
  baseurl_source: declared
  description: The Consulta de CNPJ API from cnpj.ai — 1 operation(s) for consulta de cnpj.
  name: cnpj.ai Consulta de CNPJ API
  slug: cnpj-ai-consulta-de-cnpj-api
- baseURL: https://api.cnpj.ai
  baseurl_source: declared
  description: The empresas API from cnpj.ai — 4 operation(s) for empresas.
  name: cnpj.ai Empresas API
  slug: cnpj-ai-empresas-api
- baseURL: https://api.cnpj.ai
  baseurl_source: declared
  description: The empresas — fontes API from cnpj.ai — 14 operation(s) for empresas — fontes.
  name: cnpj.ai empresas — fontes API
  slug: cnpj-ai-empresas-fontes-api
- baseURL: https://api.cnpj.ai
  baseurl_source: declared
  description: The estabelecimentos API from cnpj.ai — 2 operation(s) for estabelecimentos.
  name: cnpj.ai Estabelecimentos API
  slug: cnpj-ai-estabelecimentos-api
- baseURL: https://api.cnpj.ai
  baseurl_source: declared
  description: The estabelecimentos — fontes API from cnpj.ai — 14 operation(s) for estabelecimentos — fontes.
  name: cnpj.ai estabelecimentos — fontes API
  slug: cnpj-ai-estabelecimentos-fontes-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/cnpj-ai/capabilities/cnpj-ai-capability-edges.yml
  title: cnpj.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/cnpj-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cnpj-ai/agentic-access/cnpj-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cnpj-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cnpj-ai/rate-limits/cnpj-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cnpj-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cnpj-ai/plans/cnpj-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cnpj-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cnpj-ai/rules/cnpj-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cnpj-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cnpj-ai/json-ld/cnpj-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cnpj-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/cnpj-ai/vocabulary/cnpj-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cnpj-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cnpj-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cnpj-ai/data-model/cnpj-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cnpj-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/cnpj-ai/conventions/cnpj-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cnpj-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/cnpj-ai/lifecycle/cnpj-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cnpj-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cnpj-ai/errors/cnpj-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cnpj-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cnpj-ai/conformance/cnpj-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cnpj-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/cnpj-ai/overlays/cnpj-ai-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cnpj-ai-v1-overlay.yaml
- group: build
  href: https://artifacts.apis.io/cnpj-ai/mcp/cnpj-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cnpj-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cnpj-ai/mcp/cnpj-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cnpj-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/cnpj-ai/hosts/cnpj-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cnpj-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cnpj-ai/integrations/cnpj-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cnpj-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cnpj-ai/vendors/cnpj-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cnpj-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cnpj-ai/authentication/cnpj-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cnpj-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cnpj-ai/security/cnpj-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cnpj-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cnpj.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cnpj.ai/api
- group: docs
  title: ''
  type: Documentation
  url: https://cnpj.ai/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.cnpj.ai/v2/docs
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/48690591-d35c1a9b-61f9-4eaf-a0d5-839272732ff8?action=collection%2Ffork&source=rip_markdown
- group: start
  title: ''
  type: Login
  url: https://cnpj.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cnpj.ai/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cnpj.ai/privacidade
- group: commercial
  href: https://artifacts.apis.io/cnpj-ai/terms/cnpj-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cnpj-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cnpj-ai/privacy/cnpj-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cnpj-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cnpj-ai/eligibility/cnpj-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cnpj-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cnpj-ai/ai-preferences/cnpj-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cnpj-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cnpj-ai/data-license/cnpj-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cnpj-ai-data-license.yml
created: '2026-11-04'
description: cnpj.ai is a free Brazilian company-data service that publishes the Receita Federal open CNPJ dataset — company registrations, establishments, partner/shareholder structures (quadro societário) and Simples Nacional status — enriched with 14 other official public sources such as PGFN, CGU (CEIS, CNEP, CEPIM, leniency agreements), MTE, Ibama, ANTT, PNCP and BNDES. It offers a website for searching and exploring companies by state and municipality, a corporate ownership graph (grafo.cnpj.ai), a free key-based JSON REST API (api.cnpj.ai, v1 and v2) and a remote MCP server (mcp.cnpj.ai) for connecting AI assistants such as Claude and Cursor.
image: https://cnpj.ai/static/site-og.png
json_schemas:
- name: CatalogoFontes
  property_count: 4
  slug: cnpj-ai-catalogo-fontes
- name: RespostaCNPJ
  property_count: 2
  slug: cnpj-ai-resposta-cnpj
- name: Resposta[DadosEmpresa]
  property_count: 2
  slug: cnpj-ai-resposta-dados-empresa
- name: Resposta[DadosEstabelecimento]
  property_count: 2
  slug: cnpj-ai-resposta-dados-estabelecimento
- name: Resposta[EmpresaFullV2]
  property_count: 2
  slug: cnpj-ai-resposta-empresa-full-v2
- name: Resposta[EstabelecimentoFullV2]
  property_count: 2
  slug: cnpj-ai-resposta-estabelecimento-full-v2
- name: Resposta[Pagina[Estabelecimento]]
  property_count: 2
  slug: cnpj-ai-resposta-pagina-estabelecimento
- name: Resposta[PaginaFonte[AcordoLeniencia]]
  property_count: 2
  slug: cnpj-ai-resposta-pagina-fonte-acordo-leniencia
- name: Resposta[PaginaFonte[CadastroEmpregador]]
  property_count: 2
  slug: cnpj-ai-resposta-pagina-fonte-cadastro-empregador
- name: Resposta[PaginaFonte[HabilitacaoAduaneira]]
  property_count: 2
  slug: cnpj-ai-resposta-pagina-fonte-habilitacao-aduaneira
- name: Resposta[PaginaFonte[InscricaoPGFN]]
  property_count: 2
  slug: cnpj-ai-resposta-pagina-fonte-inscricao-pgfn
- name: Resposta[PaginaFonte[ParticipacaoPNCP]]
  property_count: 2
  slug: cnpj-ai-resposta-pagina-fonte-participacao-pncp
- name: Resposta[Pagina[Socio]]
  property_count: 2
  slug: cnpj-ai-resposta-pagina-socio
jsonld:
- class_count: 81
  name: Cnpj Ai Context
  property_count: 261
  slug: cnpj-ai-context
layout: provider
mcp_servers:
- description: Official remote MCP server published by cnpj.ai (MCP Registry name ai.cnpj/mcp, v0.1.1, status active). Streamable HTTP, OAuth 2.1 (login with a cnpj.ai account) or a cnpj.ai API key sent as Authoriza
  name: cnpj.ai MCP server
  slug: cnpj-ai-mcp-server
modified: '2026-11-04'
name: cnpj.ai
nav: Providers
network: true
overview: 'cnpj.ai publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Catálogo API, Consulta de CNPJ API, Empresas API, and 3 more. Tagged areas include Company, Company Data, Brazil, CNPJ, and Open Data.


  The cnpj.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  cnpj.ai''s developer surface includes authentication, documentation, API reference, and 31 more developer resources.'
plans:
- name: cnpj.ai Plans Pricing
  plan_count: 1
  slug: cnpj-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: cnpj.ai Rate Limits
  slug: cnpj-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: cnpj.ai API Rules
  rule_count: 52
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 8
  slug: cnpj-ai-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.65
      facet: regulatory
      mean: 13.3
      score: 17.6
      weight: 0.15
    base: 52.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.78
  coverage:
    artifact_dirs: 32
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 69.7
    developer_ergonomics: 43.6
    discoverability: 73.3
    operational_transparency: 19.0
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
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: cnpj.ai Authentication
  slug: cnpj-ai-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: cnpj.ai Domain Security
  slug: cnpj-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: cnpj-ai-compliance-screen
  slug: cnpj-ai-compliance-screen
  url: https://artifacts.apis.io/cnpj-ai/skills/cnpj-ai-compliance-screen.md
- name: cnpj-ai-list-partners-and-establishments
  slug: cnpj-ai-list-partners-and-establishments
  url: https://artifacts.apis.io/cnpj-ai/skills/cnpj-ai-list-partners-and-establishments.md
- name: cnpj-ai-lookup-company
  slug: cnpj-ai-lookup-company
  url: https://artifacts.apis.io/cnpj-ai/skills/cnpj-ai-lookup-company.md
slug: cnpj-ai
tags:
- Company
- Company Data
- Brazil
- CNPJ
- Open Data
- Public Records
- Business Registry
- Compliance
- MCP
website: https://cnpj.ai/
---
