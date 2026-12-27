---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Conta Azul Agentic Access
  operation_count: 49
  slug: conta-azul-agentic-access
  summary_line: 49 operations · 20 acting
api_count: 9
apis:
- description: 'REST/JSON API for the Conta Azul ERP, organized by functional area (Financeiro, Cobranças, Baixas, Vendas, Pessoas, Produtos, Serviços, Notas Fiscais, Contratos), secured with OAuth 2.0 Authorization '
  name: Conta Azul API
  slug: conta-azul-api
- baseURL: https://api-v2.contaazul.com
  baseurl_source: declared
  description: The Categorias API from Conta Azul — 2 operation(s) for categorias.
  name: Conta Azul Categorias API
  phrasing_intents:
  - id: searchCategories
    intent: List financial transaction categories
    question: Which categories are used to classify income and expenses?
  - id: getDefaultCategoryConfig
    intent: Get the default category mapping
    question: Which category is suggested by default for each transaction type?
  phrasing_ops: 2
  slug: conta-azul-categorias-api
- baseURL: https://api-v2.contaazul.com
  baseurl_source: declared
  description: The Centro De Custo API from Conta Azul — 1 operation(s) for centro de custo.
  name: Conta Azul Centro De Custo API
  phrasing_intents:
  - id: searchCostCenters
    intent: List cost centers
    question: Which cost centers exist in Conta Azul?
  - id: createCostCenter
    intent: Create a cost center
    question: How do I create a new cost center for a department?
  phrasing_ops: 2
  slug: conta-azul-centro-de-custo-api
- baseURL: https://api-v2.contaazul.com
  baseurl_source: declared
  description: The Conta Financeira API from Conta Azul — 2 operation(s) for conta financeira.
  name: Conta Azul Conta Financeira API
  phrasing_intents:
  - id: searchFinancialAccounts
    intent: List financial accounts
    question: Which bank accounts, cards and savings accounts does my company have?
  - id: searchBalanceByFinancialAccountId
    intent: Get the current balance of a financial account
    question: What is the current balance of a specific bank account?
  phrasing_ops: 2
  slug: conta-azul-conta-financeira-api
- baseURL: https://api-v2.contaazul.com
  baseurl_source: declared
  description: The Contratos API from Conta Azul — 4 operation(s) for contratos.
  name: Conta Azul Contratos API
  phrasing_intents:
  - id: listarContratos
    intent: List contracts by date range
    question: Which contracts were created between two dates?
  - id: criarContrato
    intent: Create a recurring contract
    question: How do I set up a contract that renews automatically?
  - id: obterProximoNumeroContrato
    intent: Get the next available contract number
    question: What contract number will be assigned to my next contract?
  - id: obterContratoPorID
    intent: Get a contract's details
    question: How do I see all the details of one contract?
  - id: removerContrato
    intent: Permanently delete a contract
    question: Can I delete a contract and all its associated sales?
  - id: encerrarContrato
    intent: End an active contract
    question: How do I stop a contract from generating new charges?
  phrasing_ops: 6
  slug: conta-azul-contratos-api
- baseURL: https://api-v2.contaazul.com
  baseurl_source: declared
  description: The Financeiro API from Conta Azul — 14 operation(s) for financeiro.
  name: Conta Azul Financeiro API
  phrasing_intents:
  - id: criarBaixa
    intent: Post a payment against a receivable
    question: How do I record a payment made on an invoice?
  - id: listarBaixas
    intent: List the payments made against a receivable
    question: Which payments have been posted against a particular receivable?
  - id: atualizarBaixa
    intent: Edit a payment made on a parcela
    question: Can I change the date or account of an existing baixa?
  - id: deletarBaixa
    intent: Delete a payment made on a parcela
    question: Can I remove a payment made against a parcela?
  - id: buscarBaixa
    intent: Get a payment made against a parcela
    question: How can I check the details of one payment I made on a parcela?
  - id: buscarCobrancaPorId
    intent: Get a receivable
    question: What are the details of a specific receivable?
  - id: deletarCobrancaPorId
    intent: Delete a receivable
    question: Can I cancel an invoice I created by mistake?
  - id: criarCobranca
    intent: Create a new receivable bill
    question: How do I generate a new bank collection for an installment?
  phrasing_ops: 19
  slug: conta-azul-financeiro-api
- baseURL: https://api-v2.contaazul.com
  baseurl_source: declared
  description: The Orcamentos API from Conta Azul — 2 operation(s) for orcamentos.
  name: Conta Azul Orcamentos API
  phrasing_intents:
  - id: listarOrcamentosPorFiltros
    intent: List quotations
    question: How do I list quotations issued to a particular customer?
  - id: criarOrcamento
    intent: Create a quotation
    question: How do I create a new quotation for a customer?
  - id: excluirOrcamentosEmLote
    intent: Delete quotations in bulk
    question: How do I remove several quotations at once?
  - id: obterOrcamentoPorID
    intent: Get a quotation
    question: How do I view the details of one quotation?
  phrasing_ops: 4
  slug: conta-azul-orcamentos-api
- baseURL: https://api-v2.contaazul.com
  baseurl_source: declared
  description: The Produto API from Conta Azul — 4 operation(s) for produto.
  name: Conta Azul Produto API
  phrasing_intents:
  - id: getProductsByFilter
    intent: List products
    question: Which products are in stock right now?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product with its dimensions and stock?
  - id: deleteProduct
    intent: Delete a product
    question: How do I permanently remove a product?
  - id: deactivateProducts
    intent: Deactivate several products
    question: Can I deactivate a batch of products at once?
  phrasing_ops: 4
  slug: conta-azul-produto-api
- baseURL: https://api-v2.contaazul.com
  baseurl_source: declared
  description: The Protocolo API from Conta Azul — 1 operation(s) for protocolo.
  name: Conta Azul Protocolo API
  phrasing_intents:
  - id: buscarProtocoloPorId
    intent: Get a financial event protocol
    question: How do I check the details of a financial event protocol?
  phrasing_ops: 1
  slug: conta-azul-protocolo-api
- baseURL: https://api-v2.contaazul.com
  baseurl_source: declared
  description: The Venda API from Conta Azul — 8 operation(s) for venda.
  name: Conta Azul Venda API
  phrasing_intents:
  - id: listVendedores
    intent: List salespeople
    question: Which salespeople are registered in Conta Azul?
  - id: getVendaById
    intent: Get a sale by ID
    question: How do I fetch one sale's full details by its ID?
  - id: editSale
    intent: Update an existing sale
    question: Can I edit a sale that was already created in Conta Azul?
  - id: searchVendas
    intent: Search sales
    question: How do I find sales created between two dates?
  - id: createVenda
    intent: Create a sale
    question: How do I create a new sale in Conta Azul from my system?
  - id: printVendaPdf
    intent: Get a sale as a PDF
    question: How do I get a printable PDF of a sale?
  - id: deleteVendasBatch
    intent: Delete sales in bulk
    question: Can I delete several sales at once?
  - id: getVendaItens
    intent: List the items of a sale
    question: What products or services are on a sale?
  phrasing_ops: 9
  slug: conta-azul-venda-api
artifact_total: 59
collections:
- collection_type: open
  name: Baixas v1 API
  slug: open-conta-azul-v1-api
common:
- group: agent
  href: https://artifacts.apis.io/conta-azul/agentic-access/conta-azul-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/conta-azul-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/conta-azul/finops/conta-azul-finops.yml
  title: ''
  type: FinOps
  url: finops/conta-azul-finops.yml
- group: design
  href: https://artifacts.apis.io/conta-azul/rules/conta-azul-rules.yml
  title: ''
  type: Spectral
  url: rules/conta-azul-rules.yml
- group: design
  href: https://artifacts.apis.io/conta-azul/json-ld/conta-azul-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/conta-azul-context.jsonld
- group: design
  href: https://artifacts.apis.io/conta-azul/vocabulary/conta-azul-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/conta-azul-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/conta-azul/a2a/conta-azul-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/conta-azul-a2a.yml
- group: other
  href: https://artifacts.apis.io/conta-azul/hosts/conta-azul-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conta-azul-hosts.yml
- group: build
  href: https://artifacts.apis.io/conta-azul/integrations/conta-azul-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/conta-azul-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/conta-azul/vendors/conta-azul-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conta-azul-vendors.yml
- group: build
  href: https://artifacts.apis.io/conta-azul/packages/conta-azul-packages.yml
  title: ''
  type: SDKs
  url: packages/conta-azul-packages.yml
- group: commercial
  href: https://artifacts.apis.io/conta-azul/plans/conta-azul-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conta-azul-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/conta-azul/rate-limits/dvpj-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dvpj-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://contaazul.com/blog/
- group: other
  href: https://artifacts.apis.io/conta-azul/capabilities/conta-azul-capability-edges.yml
  title: Conta Azul Business Capability Map
  type: CapabilityMap
  url: capabilities/conta-azul-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/conta-azul/overlays/conta-azul-acquittance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/conta-azul-acquittance-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/conta-azul/security/conta-azul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conta-azul-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.contaazul.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.contaazul.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.contaazul.com/docs/financial-apis-openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.contaazul.com/guide
- group: auth
  href: https://artifacts.apis.io/conta-azul/authentication/conta-azul-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conta-azul-authentication.yml
- group: auth
  href: https://artifacts.apis.io/conta-azul/scopes/conta-azul-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/conta-azul-scopes.yml
- group: agent
  href: https://artifacts.apis.io/conta-azul/well-known/conta-azul-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/conta-azul-well-known.yml
- group: design
  href: https://artifacts.apis.io/conta-azul/conventions/conta-azul-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conta-azul-conventions.yml
- group: design
  href: https://artifacts.apis.io/conta-azul/errors/conta-azul-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/conta-azul-problem-types.yml
- group: design
  href: https://artifacts.apis.io/conta-azul/lifecycle/conta-azul-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conta-azul-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.contaazul.com
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.contaazul.com/migration
- group: operate
  href: https://artifacts.apis.io/conta-azul/changelog/conta-azul-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conta-azul-changelog.yml
- group: design
  href: https://artifacts.apis.io/conta-azul/data-model/conta-azul-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conta-azul-data-model.yml
- group: agent
  href: https://artifacts.apis.io/conta-azul/mcp/conta-azul-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/conta-azul-mcp.yml
- group: agent
  href: https://artifacts.apis.io/conta-azul/llms/conta-azul-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conta-azul-llms.txt
- group: design
  href: https://artifacts.apis.io/conta-azul/conformance/conta-azul-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conta-azul-conformance.yml
- group: build
  href: https://artifacts.apis.io/conta-azul/packages/conta-azul-packages.yml
  title: ''
  type: Packages
  url: packages/conta-azul-packages.yml
- group: agent
  href: https://artifacts.apis.io/conta-azul/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://ajuda.contaazul.com/hc/pt-br
- group: company
  title: ''
  type: Blog
  url: https://blog.contaazul.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ContaAzul
- group: commercial
  title: ''
  type: Pricing
  url: https://contaazul.com/planos/
- group: start
  title: ''
  type: SignUp
  url: https://developers-portal.contaazul.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contaazul.com/termos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contaazul.com/termos/privacidade/
- group: company
  title: ''
  type: Website
  url: https://contaazul.com
- group: other
  href: https://artifacts.apis.io/conta-azul/privacy/conta-azul-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conta-azul-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/conta-azul/deprecation/conta-azul-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/conta-azul-deprecation-policy.yml
created: '2026-07-17'
description: 'Conta Azul is a Brazilian cloud accounting, financial-management and ERP platform for small and medium businesses, backed by Ribbit Capital. Its Nova API (v2, api-v2.contaazul.com) exposes the ERP over REST/JSON with OAuth 2.0 (AWS Cognito) authorization: financial events (accounts payable and receivable), installments, cost centers, categories and DRE, financial accounts and balances, sales, charges, products/inventory, proposals, contracts and settlements (baixas). The legacy API was sunset in November 2025 in favor of this versioned, OpenAPI-documented platform.'
finops:
- has_sources: true
  method: derived
  name: Conta Azul Finops
  primary_unit: ''
  service_category: ''
  slug: conta-azul-finops
  template: true
image: https://contaazul.com/wp-content/themes/contaazul/assets/images/logo.svg
json_schemas:
- name: BaixaCriacaoResponseDTO
  property_count: 8
  slug: conta-azul-baixa-criacao-response-dto
- name: BaixaResponseDTO
  property_count: 17
  slug: conta-azul-baixa-response-dto
- name: Categoria
  property_count: 7
  slug: conta-azul-categoria
- name: CentroDeCustoResponse
  property_count: 3
  slug: conta-azul-centro-de-custo-response
- name: CentroDeCusto
  property_count: 4
  slug: conta-azul-centro-de-custo
- name: ConfiguracaoPadraoCategoria
  property_count: 4
  slug: conta-azul-configuracao-padrao-categoria
- name: ContaAPagar
  property_count: 14
  slug: conta-azul-conta-apagar
- name: ContaFinanceira
  property_count: 10
  slug: conta-azul-conta-financeira
- name: ContratoResumo
  property_count: 15
  slug: conta-azul-contrato-resumo
- name: ContratosFiltroResposta
  property_count: 2
  slug: conta-azul-contratos-filtro-resposta
- name: CriacaoCentroDeCustoRequest
  property_count: 2
  slug: conta-azul-criacao-centro-de-custo-request
- name: CriacaoProdutoRequest
  property_count: 9
  slug: conta-azul-criacao-produto-request
- name: CriacaoVendaRequest
  property_count: 12
  slug: conta-azul-criacao-venda-request
- name: CriacaoVendaResponse
  property_count: 14
  slug: conta-azul-criacao-venda-response
- name: CriarContrato
  property_count: 10
  slug: conta-azul-criar-contrato
- name: CriarOrcamento
  property_count: 10
  slug: conta-azul-criar-orcamento
- name: ExclusaoLoteOrcamento
  property_count: 1
  slug: conta-azul-exclusao-lote-orcamento
- name: ExclusaoLote
  property_count: 1
  slug: conta-azul-exclusao-lote
- name: ListagemDeProdutosPorFiltroResponse
  property_count: 2
  slug: conta-azul-listagem-de-produtos-por-filtro-response
- name: ListagemOrcamentosPorFiltro
  property_count: 2
  slug: conta-azul-listagem-orcamentos-por-filtro
- name: ObterVendaResponse
  property_count: 7
  slug: conta-azul-obter-venda-response
- name: Orcamento
  property_count: 14
  slug: conta-azul-orcamento
- name: ParcelaAtualizacaoRequest
  property_count: 11
  slug: conta-azul-parcela-atualizacao-request
- name: ParcelaAtualizacaoResponse
  property_count: 11
  slug: conta-azul-parcela-atualizacao-response
- name: Parcela
  property_count: 30
  slug: conta-azul-parcela
- name: ProdutoDesativadoResponse
  property_count: 2
  slug: conta-azul-produto-desativado-response
- name: ProdutoResponse
  property_count: 14
  slug: conta-azul-produto-response
- name: ProtocolResponseDTO
  property_count: 4
  slug: conta-azul-protocol-response-dto
- name: ResumoCriacaoContrato
  property_count: 3
  slug: conta-azul-resumo-criacao-contrato
- name: ResumoCriacaoOrcamento
  property_count: 1
  slug: conta-azul-resumo-criacao-orcamento
- name: SaldoAtualResponse
  property_count: 1
  slug: conta-azul-saldo-atual-response
- name: Totais
  property_count: 3
  slug: conta-azul-totais
- name: VendaParaEdicaoRequest
  property_count: 12
  slug: conta-azul-venda-para-edicao-request
- name: Vendedor
  property_count: 3
  slug: conta-azul-vendedor
jsonld:
- class_count: 120
  name: Conta Azul Context
  property_count: 210
  slug: conta-azul-context
layout: provider
modified: '2026-10-06'
name: Conta Azul
nav: Providers
network: true
overview: 'Conta Azul publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Categorias API, Centro De Custo API, Conta Financeira API, and 7 more. Tagged areas include Company, Fintech, Accounting, ERP, and Brazil.


  The Conta Azul catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Conta Azul''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, changelog, support, and 38 more developer resources.'
plans:
- name: Conta Azul Plans Pricing
  plan_count: 4
  slug: conta-azul-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Dvpj Rate Limits
  slug: dvpj-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Conta Azul API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 11
  slug: conta-azul-rules
scopes:
- name: Conta Azul Scopes
  scope_count: 3
  slug: conta-azul-scopes
  summary_line: 3 scopes · authorizationCode
- name: Dvpj Scopes
  scope_count: 3
  slug: dvpj-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 19.5
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.51
  coverage:
    artifact_dirs: 45
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 62.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/conta-azul/conta-azul-2026-07-25T210322.png
security:
- kind: authentication
  name: Conta Azul Authentication
  slug: conta-azul-authentication
  summary_line: oauth2/http · 2 schemes
- kind: authentication
  name: Dvpj Authentication
  slug: dvpj-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Conta Azul Domain Security
  slug: conta-azul-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: look-up-a-product-and-create-a-sale
  slug: conta-azul-create-sale
  url: https://artifacts.apis.io/conta-azul/skills/conta-azul-create-sale.md
- name: issue-a-charge-and-check-its-status
  slug: conta-azul-issue-charge
  url: https://artifacts.apis.io/conta-azul/skills/conta-azul-issue-charge.md
- name: record-a-receivable-and-settle-it
  slug: conta-azul-record-and-settle-receivable
  url: https://artifacts.apis.io/conta-azul/skills/conta-azul-record-and-settle-receivable.md
slug: conta-azul
tags:
- Company
- Fintech
- Accounting
- ERP
- Brazil
- Small Business
- Financial Management
- Invoicing
- Payments
website: https://contaazul.com
---
