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
  - sandbox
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 5
  name: MV sistemas Agentic Access
  operation_count: 79
  slug: mv-sistemas-agentic-access
  summary_line: 79 operations · 40 acting · 5 human-in-the-loop
api_count: 18
apis:
- baseURL: https://api.globalhealth.mv/clinic-connect/api
  baseurl_source: contract
  description: Criação e atualização de status de agendamentos
  name: MV sistemas Agendamento API
  slug: mv-sistemas-agendamento-api
- baseURL: https://api.globalhealth.mv/clinic-connect/api
  baseurl_source: contract
  description: Listagem e filtros de Agendamento de performance
  name: MV sistemas Agendamento de performance API
  slug: mv-sistemas-agendamento-de-performance-api
- baseURL: https://api.globalhealth.mv/clinic-connect
  baseurl_source: contract
  description: Cadastro de atendimentos
  name: MV sistemas Atendimento API
  slug: mv-sistemas-atendimento-api
- baseURL: https://api.globalhealth.mv/hml/personal-health/api
  baseurl_source: contract
  description: The Attendance API from MV sistemas — 1 operation(s) for attendance.
  name: MV sistemas Attendance API
  slug: mv-sistemas-attendance-api
- baseURL: https://api.globalhealth.mv/patient-audit/api
  baseurl_source: contract
  description: The Auditoria API from MV sistemas — 2 operation(s) for auditoria.
  name: MV sistemas Auditoria API
  slug: mv-sistemas-auditoria-api
- baseURL: https://api.globalhealth.mv/prod/personal-hub-operadora-api
  baseurl_source: contract
  description: Geração de token temporário para fluxos que exigem validação adicional.
  name: MV sistemas Autenticação API
  slug: mv-sistemas-autentica-o-api
- baseURL: https://api.globalhealth.mv/prod/personal-hub-operadora-api
  baseurl_source: contract
  description: Consulta de dados cadastrais, carteirinhas por CPF e dependentes do titular.
  name: MV sistemas Beneficiário e carteira API
  slug: mv-sistemas-benefici-rio-e-carteira-api
- baseURL: https://api.globalhealth.mv/prod/personal-hub-operadora-api
  baseurl_source: contract
  description: Listas de estados, cidades, bairros, tipos de recurso e especialidades para filtros e formulários.
  name: MV sistemas Cadastros auxiliares API
  slug: mv-sistemas-cadastros-auxiliares-api
- baseURL: https://api.globalhealth.mv/clinic-connect/api
  baseurl_source: contract
  description: The Clínicas API from MV sistemas — 1 operation(s) for clínicas.
  name: MV sistemas Clínicas API
  slug: mv-sistemas-cl-nicas-api
- baseURL: https://api.globalhealth.mv/prod/shared-request-api
  baseurl_source: contract
  description: The Compartilhamento de Dados API from MV sistemas — 5 operation(s) for compartilhamento de dados.
  name: MV sistemas Compartilhamento de Dados API
  slug: mv-sistemas-compartilhamento-de-dados-api
- baseURL: https://api.globalhealth.mv/clinic-connect/api
  baseurl_source: contract
  description: The Conta API from MV sistemas — 1 operation(s) for conta.
  name: MV sistemas Conta API
  slug: mv-sistemas-conta-api
- baseURL: https://api.globalhealth.mv/clinic-connect/api
  baseurl_source: contract
  description: The Convênios API from MV sistemas — 2 operation(s) for convênios.
  name: MV sistemas Convênios API
  slug: mv-sistemas-conv-nios-api
- baseURL: https://api.globalhealth.mv/clinic-connect/api
  baseurl_source: contract
  description: Endpoints relacionados à busca de exames (TUSS)
  name: MV sistemas Exames API
  slug: mv-sistemas-exames-api
- baseURL: https://api.globalhealth.mv/prod/personal-hub-operadora-api
  baseurl_source: contract
  description: Histórico de interações com o relacionamento (call center).
  name: MV sistemas Financeiro e atendimento API
  slug: mv-sistemas-financeiro-e-atendimento-api
- baseURL: https://api.globalhealth.mv/health-insurance-store
  baseurl_source: contract
  description: Operações relacionadas ao cadastro de beneficiários.
  name: MV sistemas Gestão de Beneficiários API
  slug: mv-sistemas-gest-o-de-benefici-rios-api
- baseURL: https://api.globalhealth.mv/prod/event-checkin
  baseurl_source: contract
  description: The Gestão de Eventos API from MV sistemas — 5 operation(s) for gestão de eventos.
  name: MV sistemas Gestão de Eventos API
  slug: mv-sistemas-gest-o-de-eventos-api
- baseURL: https://api.globalhealth.mv/health-insurance-store
  baseurl_source: contract
  description: Operações relacionadas à gestão de pendências e exames.
  name: MV sistemas Gestão de Pendências API
  slug: mv-sistemas-gest-o-de-pend-ncias-api
- baseURL: https://api.globalhealth.mv/prod/personal-hub-operadora-api
  baseurl_source: contract
  description: Rede credenciada, guias e autorizações e acompanhamento de utilização do plano.
  name: MV sistemas Guias e utilização API
  slug: mv-sistemas-guias-e-utiliza-o-api
- baseURL: https://api.globalhealth.mv/available-appointments/api
  baseurl_source: declared
  description: The Horários Disponíveis API from MV sistemas — 1 operation(s) for horários disponíveis.
  name: MV sistemas Horários Disponíveis API
  slug: mv-sistemas-hor-rios-dispon-veis-api
- baseURL: https://api.globalhealth.mv/clinic-connect/api
  baseurl_source: contract
  description: The Importação de Dados API from MV sistemas — 1 operation(s) for importação de dados.
  name: MV sistemas Importação de Dados API
  slug: mv-sistemas-importa-o-de-dados-api
- baseURL: https://api.globalhealth.mv/prod/face-recognition
  baseurl_source: contract
  description: The Importação de dados biométricos API from MV sistemas — 3 operation(s) for importação de dados biométricos.
  name: MV sistemas Importação de dados biométricos API
  slug: mv-sistemas-importa-o-de-dados-biom-tricos-api
- baseURL: https://api.globalhealth.mv/prod/one-touch
  baseurl_source: contract
  description: The Movimentações de Visitantes API from MV sistemas — 2 operation(s) for movimentações de visitantes.
  name: MV sistemas Movimentações de Visitantes API
  slug: mv-sistemas-movimenta-es-de-visitantes-api
- baseURL: https://api.globalhealth.mv/hml
  baseurl_source: contract
  description: The News API from MV sistemas — 1 operation(s) for news.
  name: MV sistemas News API
  slug: mv-sistemas-news-api
- baseURL: https://api.globalhealth.mv/hml
  baseurl_source: contract
  description: The Notification API from MV sistemas — 2 operation(s) for notification.
  name: MV sistemas Notification API
  slug: mv-sistemas-notification-api
- baseURL: https://api.globalhealth.mv/prod/event-checkin
  baseurl_source: contract
  description: The Parametrização API from MV sistemas — 1 operation(s) for parametrização.
  name: MV sistemas Parametrização API
  slug: mv-sistemas-parametriza-o-api
- baseURL: https://api.globalhealth.mv/hml/personal-health/api
  baseurl_source: contract
  description: The Person API from MV sistemas — 1 operation(s) for person.
  name: MV sistemas Person API
  slug: mv-sistemas-person-api
- baseURL: https://api.globalhealth.mv/clinic-connect/api
  baseurl_source: contract
  description: The Planos Obstétricos API from MV sistemas — 1 operation(s) for planos obstétricos.
  name: MV sistemas Planos Obstétricos API
  slug: mv-sistemas-planos-obst-tricos-api
- baseURL: https://api.globalhealth.mv/hml/personal-health/api
  baseurl_source: contract
  description: The Presigned API from MV sistemas — 1 operation(s) for presigned.
  name: MV sistemas Presigned API
  slug: mv-sistemas-presigned-api
- baseURL: https://api.globalhealth.mv/clinic-connect/api
  baseurl_source: contract
  description: The Prestadores/Usuários API from MV sistemas — 1 operation(s) for prestadores/usuários.
  name: MV sistemas Prestadores/Usuários API
  slug: mv-sistemas-prestadores-usu-rios-api
- baseURL: https://api.globalhealth.mv/prod/one-touch
  baseurl_source: contract
  description: The Protocolo de Entrada API from MV sistemas — 2 operation(s) for protocolo de entrada.
  name: MV sistemas Protocolo de Entrada API
  slug: mv-sistemas-protocolo-de-entrada-api
- baseURL: https://api.globalhealth.mv/prod/face-recognition
  baseurl_source: contract
  description: The Protocolo de reconhecimento API from MV sistemas — 1 operation(s) for protocolo de reconhecimento.
  name: MV sistemas Protocolo de reconhecimento API
  slug: mv-sistemas-protocolo-de-reconhecimento-api
- baseURL: https://api.globalhealth.mv/prod/face-recognition
  baseurl_source: contract
  description: The Reconhecimento Facial API from MV sistemas — 2 operation(s) for reconhecimento facial.
  name: MV sistemas Reconhecimento Facial API
  slug: mv-sistemas-reconhecimento-facial-api
- baseURL: https://api.globalhealth.mv/clinic-connect/api
  baseurl_source: contract
  description: Endpoints relacionados à regulação clínica
  name: MV sistemas Regulação API
  slug: mv-sistemas-regula-o-api
- baseURL: https://api.globalhealth.mv/clinic-connect/api
  baseurl_source: contract
  description: The Serviços API from MV sistemas — 1 operation(s) for serviços.
  name: MV sistemas Serviços API
  slug: mv-sistemas-servi-os-api
- baseURL: https://api.globalhealth.mv/hml
  baseurl_source: contract
  description: The User API from MV sistemas — 1 operation(s) for user.
  name: MV sistemas User API
  slug: mv-sistemas-user-api
artifact_total: 78
asyncapis:
- description: ''
  name: Mv Sistemas Webhooks
  slug: mv-sistemas-webhooks
collections:
- collection_type: open
  name: Clinic Agenda Agendamento API
  slug: open-mv-sistemas-agendamento-api
- collection_type: open
  name: Clinic Agenda Agendamento Agendamento de performance API
  slug: open-mv-sistemas-agendamento-de-performance-api
- collection_type: open
  name: Clinic Agenda Agendamento Atendimento API
  slug: open-mv-sistemas-atendimento-api
- collection_type: open
  name: Clinic Agenda Agendamento Attendance API
  slug: open-mv-sistemas-attendance-api
- collection_type: open
  name: Clinic Agenda Agendamento Auditoria API
  slug: open-mv-sistemas-auditoria-api
- collection_type: open
  name: Clinic Agenda Agendamento Autenticação API
  slug: open-mv-sistemas-autentica-o-api
- collection_type: open
  name: Clinic Agenda Agendamento Beneficiário e carteira API
  slug: open-mv-sistemas-benefici-rio-e-carteira-api
- collection_type: open
  name: Clinic Agenda Agendamento Cadastros auxiliares API
  slug: open-mv-sistemas-cadastros-auxiliares-api
- collection_type: open
  name: Clinic Agenda Agendamento Clínicas API
  slug: open-mv-sistemas-cl-nicas-api
- collection_type: open
  name: Clinic Agenda Agendamento Compartilhamento de Dados API
  slug: open-mv-sistemas-compartilhamento-de-dados-api
- collection_type: open
  name: Clinic Agenda Agendamento Conta API
  slug: open-mv-sistemas-conta-api
- collection_type: open
  name: Clinic Agenda Agendamento Convênios API
  slug: open-mv-sistemas-conv-nios-api
- collection_type: open
  name: Clinic Agenda Agendamento Exames API
  slug: open-mv-sistemas-exames-api
- collection_type: open
  name: Clinic Agenda Agendamento Financeiro e atendimento API
  slug: open-mv-sistemas-financeiro-e-atendimento-api
- collection_type: open
  name: Clinic Agenda Agendamento Gestão de Beneficiários API
  slug: open-mv-sistemas-gest-o-de-benefici-rios-api
- collection_type: open
  name: Clinic Agenda Agendamento Gestão de Eventos API
  slug: open-mv-sistemas-gest-o-de-eventos-api
- collection_type: open
  name: Clinic Agenda Agendamento Gestão de Pendências API
  slug: open-mv-sistemas-gest-o-de-pend-ncias-api
- collection_type: open
  name: Clinic Agenda Agendamento Guias e utilização API
  slug: open-mv-sistemas-guias-e-utiliza-o-api
- collection_type: open
  name: Clinic Agenda Agendamento Horários Disponíveis API
  slug: open-mv-sistemas-hor-rios-dispon-veis-api
- collection_type: open
  name: Clinic Agenda Agendamento Importação de Dados API
  slug: open-mv-sistemas-importa-o-de-dados-api
- collection_type: open
  name: Clinic Agenda Agendamento Importação de dados biométricos API
  slug: open-mv-sistemas-importa-o-de-dados-biom-tricos-api
- collection_type: open
  name: Clinic Agenda Agendamento Movimentações de Visitantes API
  slug: open-mv-sistemas-movimenta-es-de-visitantes-api
- collection_type: open
  name: Clinic Agenda Agendamento News API
  slug: open-mv-sistemas-news-api
- collection_type: open
  name: Clinic Agenda Agendamento Notification API
  slug: open-mv-sistemas-notification-api
- collection_type: open
  name: Clinic Agenda Agendamento Parametrização API
  slug: open-mv-sistemas-parametriza-o-api
- collection_type: open
  name: Clinic Agenda Agendamento Person API
  slug: open-mv-sistemas-person-api
- collection_type: open
  name: Clinic Agenda Agendamento Planos Obstétricos API
  slug: open-mv-sistemas-planos-obst-tricos-api
- collection_type: open
  name: Clinic Agenda Agendamento Presigned API
  slug: open-mv-sistemas-presigned-api
- collection_type: open
  name: Clinic Agenda Agendamento Prestadores/Usuários API
  slug: open-mv-sistemas-prestadores-usu-rios-api
- collection_type: open
  name: Clinic Agenda Agendamento Protocolo de Entrada API
  slug: open-mv-sistemas-protocolo-de-entrada-api
- collection_type: open
  name: Clinic Agenda Agendamento Protocolo de reconhecimento API
  slug: open-mv-sistemas-protocolo-de-reconhecimento-api
- collection_type: open
  name: Clinic Agenda Agendamento Reconhecimento Facial API
  slug: open-mv-sistemas-reconhecimento-facial-api
- collection_type: open
  name: Clinic Agenda Agendamento Regulação API
  slug: open-mv-sistemas-regula-o-api
- collection_type: open
  name: Clinic Agenda Agendamento Serviços API
  slug: open-mv-sistemas-servi-os-api
- collection_type: open
  name: Clinic Agenda Agendamento User API
  slug: open-mv-sistemas-user-api
common:
- group: other
  href: https://artifacts.apis.io/mv-sistemas/capabilities/mv-sistemas-capability-edges.yml
  title: MV sistemas Business Capability Map
  type: CapabilityMap
  url: capabilities/mv-sistemas-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mv-sistemas/overlays/mv-sistemas-clinic-agenda-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mv-sistemas-clinic-agenda-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://mv.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.globalhealth.mv/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.globalhealth.mv/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.globalhealth.mv/
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.globalhealth.mv/#/inicio
- group: company
  title: ''
  type: Blog
  url: https://mv.com.br/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: http://globalhealth.mv/termos/checkin/
- group: auth
  href: https://artifacts.apis.io/mv-sistemas/authentication/mv-sistemas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mv-sistemas-authentication.yml
- group: design
  href: https://artifacts.apis.io/mv-sistemas/conventions/mv-sistemas-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mv-sistemas-conventions.yml
- group: design
  href: https://artifacts.apis.io/mv-sistemas/errors/mv-sistemas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mv-sistemas-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mv-sistemas/lifecycle/mv-sistemas-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mv-sistemas-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mv-sistemas/conformance/mv-sistemas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mv-sistemas-conformance.yml
- group: design
  href: https://artifacts.apis.io/mv-sistemas/data-model/mv-sistemas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mv-sistemas-data-model.yml
- group: start
  href: https://artifacts.apis.io/mv-sistemas/sandbox/mv-sistemas-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mv-sistemas-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/mv-sistemas/mcp/mv-sistemas-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mv-sistemas-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mv-sistemas/llms/mv-sistemas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mv-sistemas-llms.txt
- group: design
  href: https://artifacts.apis.io/mv-sistemas/asyncapi/mv-sistemas-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mv-sistemas-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mv-sistemas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mv-sistemas/agentic-access/mv-sistemas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mv-sistemas-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mv-sistemas/security/mv-sistemas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mv-sistemas-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mv-sistemas/terms/mv-sistemas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mv-sistemas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mv-sistemas/eligibility/mv-sistemas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mv-sistemas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mv-sistemas/ai-preferences/mv-sistemas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mv-sistemas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mv-sistemas/data-license/mv-sistemas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mv-sistemas-data-license.yml
created: '2026-07-17'
description: MV (MV Sistemas / MV Global Health) is a Brazilian healthcare technology company founded in 1987 in Recife, and one of Brazil's largest health-IT vendors. Its Global Health Conecta platform publishes a family of OpenAPI 3.0 integration APIs for hospitals, clinics, and health-plan operators — covering clinic scheduling and connectivity, clinical regulation, patient-care records, entry protocols, consent-based patient data sharing, events and check-in, beneficiary management, health-plan operator hubs, notifications, and facial-recognition biometrics. All APIs authenticate with an x-api-key header and require an active contract with MV Global Health.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mv-sistemas.png
layout: provider
modified: '2026-07-20'
name: MV sistemas
nav: Providers
network: true
overview: 'MV sistemas publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Agendamento API, Agendamento de performance API, Atendimento API, and 32 more. Tagged areas include Company, Healthcare, Health IT, Hospitals, and Clinics.


  The MV sistemas catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MV sistemas'' developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, sandbox, and 20 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: MV sistemas API Rules
  rule_count: 59
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 16
  slug: mv-sistemas-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 12.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.75
  coverage:
    artifact_dirs: 31
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 61.0
    developer_ergonomics: 51.7
    discoverability: 78.6
    operational_transparency: 7.1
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
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 62.9
      total: 35
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mv-sistemas/mv-sistemas-2026-08-07T184458.png
security:
- kind: authentication
  name: MV sistemas Authentication
  slug: mv-sistemas-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: MV sistemas Domain Security
  slug: mv-sistemas-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Schedule a clinic performance appointment
  slug: mv-sistemas-clinic-performance-scheduling
  url: https://artifacts.apis.io/mv-sistemas/skills/mv-sistemas-clinic-performance-scheduling.md
- name: Manage patient health pendencies
  slug: mv-sistemas-manage-health-pendencies
  url: https://artifacts.apis.io/mv-sistemas/skills/mv-sistemas-manage-health-pendencies.md
- name: Register and look up a beneficiary
  slug: mv-sistemas-register-lookup-beneficiary
  url: https://artifacts.apis.io/mv-sistemas/skills/mv-sistemas-register-lookup-beneficiary.md
slug: mv-sistemas
tags:
- Company
- Healthcare
- Health IT
- Hospitals
- Clinics
- Health Insurance
- FHIR
- Brazil
- Patient Data
- Scheduling
- Biometrics
website: https://mv.com.br/
---
