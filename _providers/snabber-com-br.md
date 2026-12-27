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
    event_surface_described: false
    idempotency: verified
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
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Snabber Agentic Access
  operation_count: 29
  slug: snabber-com-br-agentic-access
  summary_line: 29 operations · 16 acting
api_count: 1
apis:
- baseURL: https://snabber.com.br
  baseurl_source: declared
  description: Faturas de cartão de crédito
  name: Snabber Cartão de crédito API
  slug: snabber-com-br-cart-o-de-cr-dito-api
- baseURL: https://snabber.com.br
  baseurl_source: declared
  description: Categorias de transação
  name: Snabber Categorias API
  slug: snabber-com-br-categorias-api
- baseURL: https://snabber.com.br
  baseurl_source: declared
  description: Contas bancárias, cartão de crédito e investimento
  name: Snabber Contas API
  slug: snabber-com-br-contas-api
- baseURL: https://snabber.com.br
  baseurl_source: declared
  description: Criar, editar e excluir dados exige que o dono da chave ligue as permissões "Permitir criar/editar" (`write`) e "Permitir excluir" (`delete`) na tela de Integrações — toda chave nasce só com leitura —
  name: Snabber Escrita e desfazer API
  slug: snabber-com-br-escrita-e-desfazer-api
- baseURL: https://snabber.com.br
  baseurl_source: declared
  description: Dados de investimentos (aportes/resgates, posições)
  name: Snabber Investimentos API
  slug: snabber-com-br-investimentos-api
- baseURL: https://snabber.com.br
  baseurl_source: declared
  description: Contas a pagar e orçamento do mês
  name: Snabber Planejamento API
  slug: snabber-com-br-planejamento-api
- baseURL: https://snabber.com.br
  baseurl_source: declared
  description: Transações financeiras (receitas e despesas)
  name: Snabber Transações API
  slug: snabber-com-br-transa-es-api
- baseURL: https://snabber.com.br
  baseurl_source: declared
  description: Descoberta dos workspaces que a chave de API está autorizada a acessar
  name: Snabber Workspaces API
  slug: snabber-com-br-workspaces-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/snabber-com-br/capabilities/snabber-com-br-capability-edges.yml
  title: Snabber Business Capability Map
  type: CapabilityMap
  url: capabilities/snabber-com-br-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/snabber-com-br/agentic-access/snabber-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snabber-com-br-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/snabber-com-br/plans/snabber-com-br-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snabber-com-br-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snabber-com-br/rules/snabber-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/snabber-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/snabber-com-br/json-ld/snabber-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snabber-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/snabber-com-br/vocabulary/snabber-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snabber-com-br-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/snabber-com-br/data-model/snabber-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snabber-com-br-data-model.yml
- group: design
  href: https://artifacts.apis.io/snabber-com-br/conventions/snabber-com-br-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/snabber-com-br-conventions.yml
- group: design
  href: https://artifacts.apis.io/snabber-com-br/conventions/snabber-com-br-conventions.yml
  title: ''
  type: Conventions
  url: conventions/snabber-com-br-conventions.yml
- group: design
  href: https://artifacts.apis.io/snabber-com-br/errors/snabber-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snabber-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snabber-com-br/conformance/snabber-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snabber-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snabber-com-br/llms/snabber-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snabber-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/snabber-com-br/well-known/snabber-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snabber-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/snabber-com-br/hosts/snabber-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snabber-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/snabber-com-br/vendors/snabber-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snabber-com-br-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://snabber.com.br/login
- group: company
  title: ''
  type: Blog
  url: https://snabber.com.br/blog
- group: auth
  href: https://artifacts.apis.io/snabber-com-br/authentication/snabber-com-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snabber-com-br-authentication.yml
- group: auth
  href: https://artifacts.apis.io/snabber-com-br/security/snabber-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snabber-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snabber.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://snabber.com.br/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://snabber.com.br/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snabber.com.br/termos-de-servico
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snabber.com.br/politica-privacidade
created: '2026-11-24'
description: Snabber is a Brazilian fintech offering personal and small business financial management tools. It integrates Open Finance, provides AI-driven insights, transaction tracking, budgeting, and multi‑account aggregation. Operated by SNABBER TECNOLOGIA LTDA (CNPJ 69.879.713/0001-73) in Curitiba, it serves over 700,000 users with features like automated reporting, AI agents, and API access for developers.
image: https://snabber.com.br/img/Logo_Fundo_Roxo.png
json_schemas:
- name: AccountInput
  property_count: 11
  slug: snabber-com-br-account-input
- name: AccountPatch
  property_count: 9
  slug: snabber-com-br-account-patch
- name: CreditCardInvoice
  property_count: 10
  slug: snabber-com-br-credit-card-invoice
- name: RealtimeBalance
  property_count: 2
  slug: snabber-com-br-realtime-balance
- name: RecurrenceUpdateInput
  property_count: 11
  slug: snabber-com-br-recurrence-update-input
- name: TransactionInput
  property_count: 9
  slug: snabber-com-br-transaction-input
jsonld:
- class_count: 43
  name: Snabber Com Br Context
  property_count: 131
  slug: snabber-com-br-context
layout: provider
modified: '2026-11-24'
name: Snabber
nav: Providers
network: true
overview: 'Snabber publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Cartão de crédito API, Categorias API, Contas API, and 5 more. Tagged areas include Fintech, Personal Finance, Open Finance, Artificial Intelligence, and Brazil.


  The Snabber catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Snabber''s developer surface includes engineering blog, authentication, documentation, pricing, and 20 more developer resources.'
plans:
- name: Snabber Plans Pricing
  plan_count: 5
  slug: snabber-com-br-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Snabber API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 7
  slug: snabber-com-br-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 0.0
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
  previous_composite: 45.6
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
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Snabber Authentication
  slug: snabber-com-br-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Snabber Domain Security
  slug: snabber-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snabber-com-br
tags:
- Fintech
- Personal Finance
- Open Finance
- Artificial Intelligence
- Brazil
website: https://snabber.com.br/
---
