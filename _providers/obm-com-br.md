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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OBM - Open Brazil Market Agentic Access
  operation_count: 42
  slug: obm-com-br-agentic-access
  summary_line: 42 operations
api_count: 1
apis:
- baseURL: https://api.obm.com.br
  baseurl_source: declared
  description: '# Ações e BDRs Use o código de negociação em maiúsculas: PETR4 em `/v1/equities/{ticker}` e AAPL34 em `/v1/bdrs/{ticker}`. A B3 fornece o histórico de negociação; dados societários e demonstrações usa'
  name: OBM - Open Brazil Market Ações API
  slug: obm-com-br-a-es-api
- baseURL: https://api.obm.com.br
  baseurl_source: declared
  description: '# BDRs Use o código de negociação em maiúsculas, como AAPL34. Preços e dados de listagem vêm da B3; o histórico acompanha o fechamento diário do recibo negociado no Brasil. O preço não corresponde à c'
  name: OBM - Open Brazil Market BDRs API
  slug: obm-com-br-bdrs-api
- baseURL: https://api.obm.com.br
  baseurl_source: declared
  description: Busque por nome, ticker ou CNPJ com `q`. A busca respeita o plano da chave.
  name: OBM - Open Brazil Market Busca API
  slug: obm-com-br-busca-api
- baseURL: https://api.obm.com.br
  baseurl_source: declared
  description: Consulte o plano e o uso agregado da sua chave em `/v1/me`.
  name: OBM - Open Brazil Market Conta API
  slug: obm-com-br-conta-api
- baseURL: https://api.obm.com.br
  baseurl_source: declared
  description: '# ETFs Use o código de negociação da B3 em maiúsculas, como BOVA11. Preços e listagem vêm da B3, com fechamento diário. A carteira vem da CVM e tem a data da última publicação, que costuma ser anterio'
  name: OBM - Open Brazil Market ETFs API
  slug: obm-com-br-etfs-api
- baseURL: https://api.obm.com.br
  baseurl_source: declared
  description: '# FIIs O código de negociação em maiúsculas identifica o fundo, como HGLG11. Preços vêm da B3 e são atualizados diariamente após a publicação do fechamento. Informes e dados dos imóveis usam documento'
  name: OBM - Open Brazil Market FIIs API
  slug: obm-com-br-fiis-api
- baseURL: https://api.obm.com.br
  baseurl_source: declared
  description: Consulte a origem dos dados e a cadência de publicação em `/v1/sources`.
  name: OBM - Open Brazil Market Fontes API
  slug: obm-com-br-fontes-api
- baseURL: https://api.obm.com.br
  baseurl_source: declared
  description: '# Fundos O identificador é o CNPJ com 14 dígitos, sem pontuação: `/v1/funds/08507696000159`. O identificador usado no endereço do site não funciona na API. A fonte é a CVM: cadastro de fundos e inform'
  name: OBM - Open Brazil Market Fundos API
  slug: obm-com-br-fundos-api
- baseURL: https://api.obm.com.br
  baseurl_source: declared
  description: '# Índices O identificador é o código B3 em maiúsculas, como IBOV. A B3 é a fonte de pontos e composição. Pontos acompanham os fechamentos diários; a composição muda nos rebalanceamentos publicados pel'
  name: OBM - Open Brazil Market Índices API
  slug: obm-com-br-ndices-api
- baseURL: https://api.obm.com.br
  baseurl_source: declared
  description: '# Renda fixa Consulte CRI, CRA, debêntures e Tesouro Direto em `/v1/bonds/{code}`. O código aceita maiúsculas e minúsculas; aliases de títulos fundidos devolvem 200 com o código canônico. Slugs antigo'
  name: OBM - Open Brazil Market Renda fixa API
  slug: obm-com-br-renda-fixa-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/obm-com-br/capabilities/obm-com-br-capability-edges.yml
  title: OBM - Open Brazil Market Business Capability Map
  type: CapabilityMap
  url: capabilities/obm-com-br-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/obm-com-br/agentic-access/obm-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/obm-com-br-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/obm-com-br/rules/obm-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/obm-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/obm-com-br/json-ld/obm-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/obm-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/obm-com-br/vocabulary/obm-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/obm-com-br-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/obm-com-br/data-model/obm-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/obm-com-br-data-model.yml
- group: design
  href: https://artifacts.apis.io/obm-com-br/errors/obm-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/obm-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/obm-com-br/conformance/obm-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/obm-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/obm-com-br/llms/obm-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obm-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/obm-com-br/well-known/obm-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/obm-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/obm-com-br/hosts/obm-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obm-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/obm-com-br/vendors/obm-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/obm-com-br-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://obm.com.br/status
- group: auth
  href: https://artifacts.apis.io/obm-com-br/authentication/obm-com-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/obm-com-br-authentication.yml
- group: auth
  href: https://artifacts.apis.io/obm-com-br/security/obm-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obm-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obm.com.br
- group: docs
  title: ''
  type: Documentation
  url: https://api.obm.com.br/openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.obm.com.br/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.obm.com.br/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://obm.com.br/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obm.com.br/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obm.com.br/privacidade
created: '2026-11-21'
description: OBM - Open Brazil Market provides open data on the Brazilian financial market, offering APIs for funds, equities, fixed income, ETFs, BDRs, and crypto assets. The platform aggregates official sources such as B3, CVM, and central bank data, delivering up-to-date pricing, historical series, and metadata for investors, analysts, and developers seeking transparent market information.
image: https://obm.com.br/opengraph-image?06d89fdb0b034740
json_schemas:
- name: BondEventListEnvelope
  property_count: 4
  slug: obm-com-br-bond-event-list-envelope
- name: BondListEnvelope
  property_count: 4
  slug: obm-com-br-bond-list-envelope
- name: BondPriceListEnvelope
  property_count: 4
  slug: obm-com-br-bond-price-list-envelope
- name: EtfDetailEnvelope
  property_count: 4
  slug: obm-com-br-etf-detail-envelope
- name: FundNAVListEnvelope
  property_count: 4
  slug: obm-com-br-fund-navlist-envelope
- name: ListedPriceListEnvelope
  property_count: 4
  slug: obm-com-br-listed-price-list-envelope
jsonld:
- class_count: 106
  name: Obm Com Br Context
  property_count: 332
  slug: obm-com-br-context
layout: provider
modified: '2026-11-21'
name: OBM - Open Brazil Market
nav: Providers
network: true
overview: 'OBM - Open Brazil Market publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Ações API, BDRs API, Busca API, and 7 more. Tagged areas include Company, Finance, Data, and Brazil.


  The OBM - Open Brazil Market catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OBM - Open Brazil Market''s developer surface includes authentication, documentation, API reference, engineering blog, and 18 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: OBM - Open Brazil Market API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: obm-com-br-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 41.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 39.5
    discoverability: 75.0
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
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: OBM - Open Brazil Market Authentication
  slug: obm-com-br-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OBM - Open Brazil Market Domain Security
  slug: obm-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: obm-com-br
tags:
- Company
- Finance
- Data
- Brazil
website: https://obm.com.br
---
