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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: ObraAberta Agentic Access
  operation_count: 38
  slug: obraaberta-com-br-agentic-access
  summary_line: 38 operations · 10 acting
api_count: 1
apis:
- baseURL: https://obraaberta.com.br/api/v1
  baseurl_source: declared
  description: Cadastro, obras e reputação (ISE).
  name: ObraAberta Construtoras API
  slug: obraaberta-com-br-construtoras-api
- baseURL: https://obraaberta.com.br/api/v1
  baseurl_source: declared
  description: Bases abertas incorporadas e fontes utilizadas.
  name: ObraAberta Dados API
  slug: obraaberta-com-br-dados-api
- baseURL: https://obraaberta.com.br/api/v1
  baseurl_source: declared
  description: Produtos canônicos, ofertas de parceiros, preços, disponibilidade, ingestão e métricas comerciais.
  name: ObraAberta Metabuscador API
  slug: obraaberta-com-br-metabuscador-api
- baseURL: https://obraaberta.com.br/api/v1
  baseurl_source: declared
  description: Integração server-to-server sandbox para lojistas e fabricantes.
  name: ObraAberta Partner API
  slug: obraaberta-com-br-partner-api-api
- baseURL: https://obraaberta.com.br/api/v1
  baseurl_source: declared
  description: Obras publicadas, linha do tempo, avaliações e entorno.
  name: ObraAberta Projetos API
  slug: obraaberta-com-br-projetos-api
- baseURL: https://obraaberta.com.br/api/v1
  baseurl_source: declared
  description: Descoberta, disponibilidade e especificação.
  name: ObraAberta Sistema API
  slug: obraaberta-com-br-sistema-api
- baseURL: https://obraaberta.com.br/api/v1
  baseurl_source: declared
  description: Contratações e fornecedores publicados pelo condomínio; exportação privada por chave escopada.
  name: ObraAberta Transparência condominial API
  slug: obraaberta-com-br-transpar-ncia-condominial-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/obraaberta-com-br/capabilities/obraaberta-com-br-capability-edges.yml
  title: ObraAberta Business Capability Map
  type: CapabilityMap
  url: capabilities/obraaberta-com-br-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/obraaberta-com-br/agentic-access/obraaberta-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/obraaberta-com-br-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/obraaberta-com-br/rules/obraaberta-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/obraaberta-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/obraaberta-com-br/json-ld/obraaberta-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/obraaberta-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/obraaberta-com-br/vocabulary/obraaberta-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/obraaberta-com-br-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/obraaberta-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/obraaberta-com-br/data-model/obraaberta-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/obraaberta-com-br-data-model.yml
- group: build
  href: https://artifacts.apis.io/obraaberta-com-br/cli/obraaberta-com-br-cli.yml
  title: ''
  type: CLI
  url: cli/obraaberta-com-br-cli.yml
- group: design
  href: https://artifacts.apis.io/obraaberta-com-br/conventions/obraaberta-com-br-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/obraaberta-com-br-conventions.yml
- group: design
  href: https://artifacts.apis.io/obraaberta-com-br/conventions/obraaberta-com-br-conventions.yml
  title: ''
  type: Conventions
  url: conventions/obraaberta-com-br-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://obraaberta.com.br/contato
- group: design
  href: https://artifacts.apis.io/obraaberta-com-br/errors/obraaberta-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/obraaberta-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/obraaberta-com-br/conformance/obraaberta-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/obraaberta-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/obraaberta-com-br/llms/obraaberta-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obraaberta-com-br-llms.txt
- group: build
  href: https://artifacts.apis.io/obraaberta-com-br/mcp/obraaberta-com-br-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/obraaberta-com-br-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/obraaberta-com-br/mcp/obraaberta-com-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/obraaberta-com-br-mcp.yml
- group: auth
  href: https://artifacts.apis.io/obraaberta-com-br/well-known/obraaberta-com-br-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/obraaberta-com-br-security.txt
- group: agent
  href: https://artifacts.apis.io/obraaberta-com-br/well-known/obraaberta-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/obraaberta-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/obraaberta-com-br/hosts/obraaberta-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obraaberta-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/obraaberta-com-br/vendors/obraaberta-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/obraaberta-com-br-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://obraaberta.com.br/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://obraaberta.com.br/pricing
- group: auth
  href: https://artifacts.apis.io/obraaberta-com-br/scopes/obraaberta-com-br-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/obraaberta-com-br-scopes.yml
- group: auth
  href: https://artifacts.apis.io/obraaberta-com-br/authentication/obraaberta-com-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/obraaberta-com-br-authentication.yml
- group: auth
  href: https://artifacts.apis.io/obraaberta-com-br/security/obraaberta-com-br-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/obraaberta-com-br-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/obraaberta-com-br/security/obraaberta-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obraaberta-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obraaberta.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://obraaberta.com.br/developers
- group: docs
  title: ''
  type: Documentation
  url: https://obraaberta.com.br/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://obraaberta.com.br/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://obraaberta.com.br/planos
- group: company
  title: ''
  type: Blog
  url: https://obraaberta.com.br/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obraaberta.com.br/privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obraaberta.com.br/documentos-legais
- group: operate
  title: ''
  type: Support
  url: https://obraaberta.com.br/contato
created: '2026-11-19'
description: ObraAberta is a Brazilian transparency portal that aggregates and publishes detailed information about construction projects, allowing buyers, condominiums, contractors, and suppliers to research, monitor, and participate in each stage of a work. The platform provides searchable databases of ongoing and completed works, supplier listings, and tools for users to register, follow projects, and access legal documents, fostering informed decision‑making in the construction market.
image: https://obraaberta.com.br/brand/obraaberta-social-card.png
json_schemas:
- name: Construtora
  property_count: 12
  slug: obraaberta-com-br-construtora
- name: Erro
  property_count: 6
  slug: obraaberta-com-br-erro
- name: Job
  property_count: 8
  slug: obraaberta-com-br-job
- name: Obra
  property_count: 35
  slug: obraaberta-com-br-obra
- name: ServicosProximos
  property_count: 8
  slug: obraaberta-com-br-servicos-proximos
- name: Timeline
  property_count: 2
  slug: obraaberta-com-br-timeline
jsonld:
- class_count: 16
  name: Obraaberta Com Br Context
  property_count: 96
  slug: obraaberta-com-br-context
layout: provider
mcp_servers:
- description: Remote MCP server at obraaberta.com.br.
  name: ObraAberta MCP Server
  slug: obraaberta-com-br-mcp-yml
modified: '2026-11-19'
name: ObraAberta
nav: Providers
network: true
overview: 'ObraAberta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Construtoras API, Dados API, Metabuscador API, and 4 more. Tagged areas include Construction, Transparency, Brazil, Real Estate, and Public Data.


  The ObraAberta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ObraAberta''s developer surface includes CLI, pricing, authentication, documentation, API reference, getting-started guide, engineering blog, and 28 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: ObraAberta API Rules
  rule_count: 68
  severity_counts:
    error: 55
    hint: 0
    info: 5
    warn: 8
  slug: obraaberta-com-br-rules
scopes:
- name: ObraAberta Scopes
  scope_count: 2
  slug: obraaberta-com-br-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.2
      facet: regulatory
      mean: 13.3
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.57
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 66.9
    discoverability: 85.0
    operational_transparency: 14.3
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
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ObraAberta Authentication
  slug: obraaberta-com-br-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: ObraAberta Domain Security
  slug: obraaberta-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ObraAberta Vulnerability Disclosure
  slug: obraaberta-com-br-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: obraaberta-com-br-create-sandbox-and-upload-products
  slug: obraaberta-com-br-create-sandbox-and-upload-products
  url: https://artifacts.apis.io/obraaberta-com-br/skills/obraaberta-com-br-create-sandbox-and-upload-products.md
- name: obraaberta-com-br-get-project-details
  slug: obraaberta-com-br-get-project-details
  url: https://artifacts.apis.io/obraaberta-com-br/skills/obraaberta-com-br-get-project-details.md
- name: obraaberta-com-br-publish-and-report-marketplace
  slug: obraaberta-com-br-publish-and-report-marketplace
  url: https://artifacts.apis.io/obraaberta-com-br/skills/obraaberta-com-br-publish-and-report-marketplace.md
slug: obraaberta-com-br
tags:
- Construction
- Transparency
- Brazil
- Real Estate
- Public Data
website: https://obraaberta.com.br/
---
