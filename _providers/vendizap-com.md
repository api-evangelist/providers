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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Vendizap Agentic Access
  operation_count: 45
  slug: vendizap-com-agentic-access
  summary_line: 45 operations · 26 acting
api_count: 1
apis:
- baseURL: https://app.vendizap.com/api
  baseurl_source: declared
  description: 'Métodos utilizados para manutenção das categorias utilizadas nos produtos. ## Categoria | Nome | Tipo | Required | Descrição | | ------ | ----------- | -------- | -------------------------------------'
  name: Vendizap Categorias API
  slug: vendizap-com-categorias-api
- baseURL: https://app.vendizap.com/api
  baseurl_source: declared
  description: Métodos para gerenciar preços de atacado. Um preço de atacado aplica uma porcentagem de desconto sobre o preço unitário do produto ou sobre o total do pedido, conforme faixas de quantidade ou de valor
  name: Vendizap Descontos Progressivos API
  slug: vendizap-com-descontos-progressivos-api
- baseURL: https://app.vendizap.com/api
  baseurl_source: declared
  description: Métodos utilizados para atualização de estoque do produto.
  name: Vendizap Estoque API
  slug: vendizap-com-estoque-api
- baseURL: https://app.vendizap.com/api
  baseurl_source: declared
  description: Os pedidos gerados através do Vendizap serão notificados através da URL de Webhook cadastrada na integração através da plataforma. Desta forma, só será possível buscar o pedido completo através do **I
  name: Vendizap Pedidos API
  slug: vendizap-com-pedidos-api
- baseURL: https://app.vendizap.com/api
  baseurl_source: declared
  description: 'Métodos utilizados para dar manutenção nas combinações do produto. Uma combinação é a junção de todas as variações do produto, relacionando todas as variáveis entre si. Exemplo: Um produto que possua '
  name: Vendizap Produto Combinações API
  slug: vendizap-com-produto-combinacoes-api
- baseURL: https://app.vendizap.com/api
  baseurl_source: declared
  description: Métodos utilizados para dar manutenção nas variações vinculadas a um determinado produto. Veja a seção de **Produtos** para ver a descrição dos campos do objeto de variação do produto, pois deverá ser
  name: Vendizap Produto Variações API
  slug: vendizap-com-produto-variacoes-api
- baseURL: https://app.vendizap.com/api
  baseurl_source: declared
  description: Métodos utilizados para dar manutenção nas variáveis vinculadas a uma variação de um determinado produto. Veja a seção de **Produtos** para ver a descrição dos campos do objeto de variável da variação
  name: Vendizap Produto Variáveis API
  slug: vendizap-com-produto-variaveis-api
- baseURL: https://app.vendizap.com/api
  baseurl_source: declared
  description: 'Métodos utilizados para manutenção dos produtos. ## Produto | Nome | Tipo | Required | Descrição | | ------------ | ------------------- | -------- | ---------------------------------------------------'
  name: Vendizap Produtos API
  slug: vendizap-com-produtos-api
- baseURL: https://app.vendizap.com/api
  baseurl_source: declared
  description: Este endpoint retorna as informações do usuário autenticado.
  name: Vendizap Usuário API
  slug: vendizap-com-usuario-api
- baseURL: https://app.vendizap.com/api
  baseurl_source: declared
  description: Métodos utilizados para manutenção das variações utilizadas nos produtos. Uma variação pode ser entendida como um grupo que contém características que alteram o produto de acordo com essa classificaçã
  name: Vendizap Variações API
  slug: vendizap-com-variacoes-api
- baseURL: https://app.vendizap.com/api
  baseurl_source: declared
  description: Métodos utilizados para manutenção das variáveis pertencentes às variações. Uma variável pode ser entendida como uma característica que altera o produto ou um adicional, e pode ser vendida separadamen
  name: Vendizap Variáveis API
  slug: vendizap-com-variaveis-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/vendizap-com/capabilities/vendizap-com-capability-edges.yml
  title: Vendizap Business Capability Map
  type: CapabilityMap
  url: capabilities/vendizap-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vendizap-com/agentic-access/vendizap-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vendizap-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vendizap-com/plans/vendizap-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vendizap-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vendizap-com/rules/vendizap-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vendizap-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vendizap-com/json-ld/vendizap-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vendizap-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vendizap-com/vocabulary/vendizap-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vendizap-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vendizap-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vendizap-com/data-model/vendizap-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vendizap-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vendizap-com/errors/vendizap-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vendizap-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vendizap-com/conformance/vendizap-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vendizap-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vendizap-com/llms/vendizap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vendizap-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vendizap-com/well-known/vendizap-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vendizap-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vendizap-com/hosts/vendizap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vendizap-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vendizap.com/termos-de-uso
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vendizap.com/status/sistemas
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vendizap.com/politica-de-privacidade
- group: company
  title: ''
  type: Blog
  url: https://www.vendizap.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.vendizap.com/
- group: auth
  href: https://artifacts.apis.io/vendizap-com/authentication/vendizap-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vendizap-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vendizap-com/security/vendizap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vendizap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vendizap.com/
created: '2026-11-27'
description: Vendizap is a Brazilian SaaS platform that enables businesses to create digital catalogs and sell products directly through WhatsApp. It offers tools for inventory management, order processing, payment integration, and shipping calculation, allowing merchants to streamline sales and customer communication via a simple link or QR code. The service targets small to medium retailers, wholesalers, and entrepreneurs looking for an easy-to-use e‑commerce solution without building a traditional website.
image: https://www.vendizap.com/assets/img/seo.png
json_schemas:
- name: DescontoProgressivoCreate
  property_count: 11
  slug: vendizap-com-desconto-progressivo-create
- name: DescontoProgressivoPatch
  property_count: 11
  slug: vendizap-com-desconto-progressivo-patch
- name: DescontoProgressivo
  property_count: 13
  slug: vendizap-com-desconto-progressivo
- name: DescontoProgressivoUpdate
  property_count: 11
  slug: vendizap-com-desconto-progressivo-update
- name: PedidoNotaInput
  property_count: 12
  slug: vendizap-com-pedido-nota-input
- name: ProdutoPartialUpdate
  property_count: 17
  slug: vendizap-com-produto-partial-update
jsonld:
- class_count: 61
  name: Vendizap Com Context
  property_count: 116
  slug: vendizap-com-context
layout: provider
modified: '2026-11-27'
name: Vendizap
nav: Providers
network: true
overview: 'Vendizap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Categorias API, Descontos Progressivos API, Estoque API, and 8 more. Tagged areas include E-Commerce, WhatsApp commerce, and digital catalog.


  The Vendizap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vendizap''s developer surface includes engineering blog, API reference, authentication, and 18 more developer resources.'
plans:
- name: Vendizap Plans Pricing
  plan_count: 3
  slug: vendizap-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Vendizap API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 7
  slug: vendizap-com-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.0
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 22.7
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vendizap Authentication
  slug: vendizap-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Vendizap Domain Security
  slug: vendizap-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: vendizap-com-create-and-get-variation
  slug: vendizap-com-create-and-get-variation
  url: https://artifacts.apis.io/vendizap-com/skills/vendizap-com-create-and-get-variation.md
- name: vendizap-com-create-and-retrieve-product
  slug: vendizap-com-create-and-retrieve-product
  url: https://artifacts.apis.io/vendizap-com/skills/vendizap-com-create-and-retrieve-product.md
- name: vendizap-com-manage-categories
  slug: vendizap-com-manage-categories
  url: https://artifacts.apis.io/vendizap-com/skills/vendizap-com-manage-categories.md
- name: vendizap-com-manage-product-combinations
  slug: vendizap-com-manage-product-combinations
  url: https://artifacts.apis.io/vendizap-com/skills/vendizap-com-manage-product-combinations.md
- name: vendizap-com-product-variation-crud
  slug: vendizap-com-product-variation-crud
  url: https://artifacts.apis.io/vendizap-com/skills/vendizap-com-product-variation-crud.md
slug: vendizap-com
tags:
- E-Commerce
- WhatsApp commerce
- digital catalog
website: https://vendizap.com/
---
