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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Sudrel Agentic Access
  operation_count: 98
  slug: sudrel-com-br-agentic-access
  summary_line: 98 operations · 48 acting
api_count: 1
apis:
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: Informações da sua conta e do consumo no ciclo atual de Recebidas. A chave de teste também lê estas rotas. Erros no formato NestJS (veja [Erros e status HTTP](#tag/erros-e-status-http)).
  name: Sudrel Conta API
  slug: sudrel-com-br-conta-api
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: Quando a SEFAZ da UF da empresa cai, a nota pode esperar ou sair em contingência. **A regra que vale sempre:** só vai para a contingência a nota que com certeza nunca chegou à SEFAZ. A nota que foi en
  name: Sudrel Contingência da NF-e API
  slug: sudrel-com-br-conting-ncia-da-nf-e-api
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: NFS-e, NF-e e CT-e em que a empresa é tomadora (`RECEBIDA`) ou prestadora (`EMITIDA`), capturados do Ambiente de Dados Nacional e da SEFAZ, com os eventos de cada um (cancelamento, substituição, manif
  name: Sudrel Documentos API
  slug: sudrel-com-br-documentos-api
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: 'A DC-e acompanha o transporte de bens de quem **não emite nota fiscal**: pessoa física e empresa que não é contribuinte do ICMS. Clínica que manda equipamento para conserto, escritório que devolve mat'
  name: Sudrel Emissão de DC-e API
  slug: sudrel-com-br-emiss-o-de-dc-e-api
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: '**Todas as UFs.** A emissão funciona em qualquer estado: a Sudrel prepara a UF da sua empresa em minutos, a partir do cadastro, sem ação sua. Onde o texto cita a Bahia, é a UF dos exemplos e das regra'
  name: Sudrel Emissão de NF-e API
  slug: sudrel-com-br-emiss-o-de-nf-e-api
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: '**Todas as UFs.** A emissão funciona em qualquer estado: a Sudrel prepara a UF da sua empresa em minutos, a partir do cadastro, sem ação sua. Onde o texto cita a Bahia, é a UF dos exemplos e das regra'
  name: Sudrel Emissão de NFC-e API
  slug: sudrel-com-br-emiss-o-de-nfc-e-api
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: 'Emita NFS-e pelo mesmo motor da planilha e do painel: mesma validação, mesma fila, mesma recuperação de falha técnica. A nota emitida pela API aparece no painel, com a origem "API". **Você manda sempr'
  name: Sudrel Emissão de NFS-e API
  slug: sudrel-com-br-emiss-o-de-nfs-e-api
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: 'Até 50 mil notas numa chamada em JSON, ou 200 mil pela planilha do painel, com resultado por linha. Mesmo motor da emissão avulsa e da planilha. Mande sempre `referencia` em cada item: é o que torna s'
  name: Sudrel Emissão em lote API
  slug: sudrel-com-br-emiss-o-em-lote-api
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: 'CNPJs da conta: cadastro, certificado A1, pausa, remoção e a [prontidão](#tag/prontidão) para emitir. A chave de teste lê as empresas, mas não cria nem altera (403). O `id` de cada empresa é o `empres'
  name: Sudrel Empresas API
  slug: sudrel-com-br-empresas-api
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: 'O log de eventos da conta: todo evento, com ou sem webhook, em ordem. Leia com `GET /v1/eventos?apos=<cursor>` e guarde o `proximo_cursor` de cada resposta (ele vem mesmo quando a página está vazia). '
  name: Sudrel Eventos API
  slug: sudrel-com-br-eventos-api
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: '### Cadastro de produtos `POST /v1/produtos` cadastra o produto da empresa com o seu código (SKU). A validação acontece no cadastro, não na nota: | Recusa | Tabela oficial | |---|---| | `ncm_inexisten'
  name: Sudrel Produtos e motor fiscal API
  slug: sudrel-com-br-produtos-e-motor-fiscal-api
- baseURL: https://api.sudrel.com.br/api
  baseurl_source: declared
  description: '### Implementação mínima Toda entrega é um `POST` no seu endereço, com corpo `{ "tipo", "dados" }`: ```http POST /webhooks/sudrel HTTP/1.1 Content-Type: application/json X-Sudrel-Event: NFSE_AUTORIZAD'
  name: Sudrel Webhooks API
  slug: sudrel-com-br-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Sudrel Com Br Webhooks
  slug: sudrel-com-br-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sudrel-com-br/capabilities/sudrel-com-br-capability-edges.yml
  title: Sudrel Business Capability Map
  type: CapabilityMap
  url: capabilities/sudrel-com-br-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sudrel-com-br/agentic-access/sudrel-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sudrel-com-br-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sudrel-com-br/rules/sudrel-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/sudrel-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/sudrel-com-br/json-ld/sudrel-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sudrel-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/sudrel-com-br/vocabulary/sudrel-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sudrel-com-br-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sudrel-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sudrel-com-br/asyncapi/sudrel-com-br-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sudrel-com-br-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sudrel-com-br/data-model/sudrel-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sudrel-com-br-data-model.yml
- group: build
  href: https://artifacts.apis.io/sudrel-com-br/cli/sudrel-com-br-cli.yml
  title: ''
  type: CLI
  url: cli/sudrel-com-br-cli.yml
- group: operate
  href: https://artifacts.apis.io/sudrel-com-br/changelog/sudrel-com-br-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sudrel-com-br-changelog.yml
- group: design
  href: https://artifacts.apis.io/sudrel-com-br/conventions/sudrel-com-br-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sudrel-com-br-conventions.yml
- group: design
  href: https://artifacts.apis.io/sudrel-com-br/conventions/sudrel-com-br-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sudrel-com-br-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sudrel-com-br/authentication/sudrel-com-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sudrel-com-br-authentication.yml
- group: design
  href: https://artifacts.apis.io/sudrel-com-br/errors/sudrel-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sudrel-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sudrel-com-br/conformance/sudrel-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sudrel-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sudrel-com-br/llms/sudrel-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sudrel-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/sudrel-com-br/well-known/sudrel-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sudrel-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/sudrel-com-br/hosts/sudrel-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sudrel-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/sudrel-com-br/vendors/sudrel-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sudrel-com-br-vendors.yml
- group: build
  href: https://artifacts.apis.io/sudrel-com-br/packages/sudrel-com-br-packages.yml
  title: ''
  type: Packages
  url: packages/sudrel-com-br-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://sudrel.com.br/status
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@sudrel/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sudrel.com.br/privacidade
- group: start
  title: ''
  type: Login
  url: https://sudrel.com.br/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://sudrel.com.br/docs/guias/changelog
- group: company
  title: ''
  type: Blog
  url: https://sudrel.com.br/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://sudrel.com.br/docs/en/guias/inicio-rapido-de-nf-e
- group: docs
  title: ''
  type: APIReference
  url: https://sudrel.com.br/docs
- group: auth
  href: https://artifacts.apis.io/sudrel-com-br/security/sudrel-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sudrel-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sudrel.com.br/
created: '2026-11-26'
description: Sudrel provides a platform for receiving, issuing, and monitoring electronic invoices (NF-e, NFS-e, NFC-e) across Brazil. It offers APIs for invoice emission via spreadsheets, direct API calls, or AI integration, supporting high-volume batches and real-time monitoring. The service targets businesses such as accountants, clinics, retailers, and agencies, delivering compliance tools, validation, and a developer portal with SDKs and webhooks.
image: https://sudrel.com.br/opengraph-image
json_schemas:
- name: DceEntrada
  property_count: 8
  slug: sudrel-com-br-dce-entrada
- name: NfeEntrada
  property_count: 24
  slug: sudrel-com-br-nfe-entrada
- name: Nfe
  property_count: 32
  slug: sudrel-com-br-nfe
- name: NfseEntrada
  property_count: 10
  slug: sudrel-com-br-nfse-entrada
- name: Nfse
  property_count: 30
  slug: sudrel-com-br-nfse
- name: ProdutoEntrada
  property_count: 15
  slug: sudrel-com-br-produto-entrada
jsonld:
- class_count: 59
  name: Sudrel Com Br Context
  property_count: 262
  slug: sudrel-com-br-context
layout: provider
modified: '2026-11-26'
name: Sudrel
nav: Providers
network: true
overview: 'Sudrel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Conta API, Contingência da NF-e API, Documentos API, and 9 more. Tagged areas include Finance, Invoicing, Brazil, and Software-as-a-Service.


  The Sudrel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sudrel''s developer surface includes CLI, changelog, authentication, engineering blog, getting-started guide, API reference, and 24 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Sudrel API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 12
  slug: sudrel-com-br-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.08
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 50.6
    discoverability: 64.3
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sudrel Authentication
  slug: sudrel-com-br-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sudrel Domain Security
  slug: sudrel-com-br-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: sudrel-com-br-create-and-list-empresas
  slug: sudrel-com-br-create-and-list-empresas
  url: https://artifacts.apis.io/sudrel-com-br/skills/sudrel-com-br-create-and-list-empresas.md
- name: sudrel-com-br-emitir-nfce
  slug: sudrel-com-br-emitir-nfce
  url: https://artifacts.apis.io/sudrel-com-br/skills/sudrel-com-br-emitir-nfce.md
- name: sudrel-com-br-emitir-nfe
  slug: sudrel-com-br-emitir-nfe
  url: https://artifacts.apis.io/sudrel-com-br/skills/sudrel-com-br-emitir-nfe.md
- name: sudrel-com-br-emitir-nfse
  slug: sudrel-com-br-emitir-nfse
  url: https://artifacts.apis.io/sudrel-com-br/skills/sudrel-com-br-emitir-nfse.md
- name: sudrel-com-br-webhook-management
  slug: sudrel-com-br-webhook-management
  url: https://artifacts.apis.io/sudrel-com-br/skills/sudrel-com-br-webhook-management.md
slug: sudrel-com-br
tags:
- Finance
- Invoicing
- Brazil
- Software-as-a-Service
website: https://sudrel.com.br/
---
