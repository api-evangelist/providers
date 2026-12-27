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
  band: agent-aware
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
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Contalink Agentic Access
  operation_count: 13
  slug: contalink-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 1
apis:
- baseURL: https://794lol2h95.execute-api.us-east-1.amazonaws.com/prod
  baseurl_source: declared
  description: Obtiene la balanza de comprobación según los parámetros enviados
  name: Contalink Balanza de comprobación API
  phrasing_intents:
  - id: getAccountingTrialBalance
    intent: Get a trial balance
    question: How do I get a trial balance for a date range?
  phrasing_ops: 1
  slug: contalink-balanza-de-comprobaci-n-api
- baseURL: https://794lol2h95.execute-api.us-east-1.amazonaws.com/prod
  baseurl_source: declared
  description: Carga un documento fiscal al sistema
  name: Contalink Cargar un documento fiscal API
  phrasing_intents:
  - id: postInvoicesUpload
    intent: Upload a fiscal document
    question: How do I upload a Spanish fiscal invoice to Contalink?
  phrasing_ops: 1
  slug: contalink-cargar-un-documento-fiscal-api
- baseURL: https://794lol2h95.execute-api.us-east-1.amazonaws.com/prod
  baseurl_source: declared
  description: Realiza la conciliación por medio del UUID de la factura proporcionada.
  name: Contalink Conciliación API
  phrasing_intents:
  - id: postConciliationCreate
    intent: Conciliar un pago de factura
    question: ¿Cómo concilio un pago de factura con el monto, banco, forma de pago y fecha?
  phrasing_ops: 1
  slug: contalink-conciliaci-n-api
- baseURL: https://794lol2h95.execute-api.us-east-1.amazonaws.com/prod
  baseurl_source: declared
  description: Obtiene un listado de los documentos fiscales que correspondan a los filtros enviados
  name: Contalink Listado de documentos fiscales API
  phrasing_intents:
  - id: getInvoicesList
    intent: List fiscal documents for a company
    question: How do I get the fiscal invoices issued or received by a company?
  phrasing_ops: 1
  slug: contalink-listado-de-documentos-fiscales-api
- baseURL: https://794lol2h95.execute-api.us-east-1.amazonaws.com/prod
  baseurl_source: declared
  description: Gestiona altas y bajas de los movimientos que se dan en los bancos, tarjetas, cajas, etc.
  name: Contalink Movimientos bancarios API
  phrasing_intents:
  - id: postTreasuryBankTransactions
    intent: Record a bank transaction
    question: How do I record a deposit into a bank account?
  - id: deleteTreasuryBankTransactionsById
    intent: Delete a bank transaction
    question: Can I delete a bank transaction I recorded by mistake?
  - id: getTreasuryBankTransactionsById
    intent: Get a bank transaction
    question: What details are stored for one bank transaction?
  phrasing_ops: 3
  slug: contalink-movimientos-bancarios-api
- baseURL: https://794lol2h95.execute-api.us-east-1.amazonaws.com/prod
  baseurl_source: declared
  description: Gestiona altas, bajas y cambios de las pólizas manuales.
  name: Contalink Pólizas manuales API
  phrasing_intents:
  - id: postAccountingManualAccountingPolicy
    intent: Create a manual accounting policy
    question: How do I record a manual journal entry in Contalink?
  - id: deleteAccountingManualAccountingPolicyByPolicyid
    intent: Delete a manual accounting policy
    question: Can I remove a manual policy from the books?
  - id: getAccountingManualAccountingPolicyByPolicyid
    intent: Get a manual accounting policy
    question: What entries make up a manual policy?
  - id: patchAccountingManualAccountingPolicyByPolicyid
    intent: Edit a manual accounting policy
    question: How do I correct the entries in a manual policy?
  phrasing_ops: 4
  slug: contalink-p-lizas-manuales-api
- baseURL: https://794lol2h95.execute-api.us-east-1.amazonaws.com/prod
  baseurl_source: declared
  description: Obtiene el saldo de una cuenta contable
  name: Contalink Saldo de una cuenta API
  phrasing_intents:
  - id: getAccountingGetAccountBalanceByAccountnumber
    intent: Get a ledger account's balance
    question: What is the balance of a ledger account as of a given date?
  phrasing_ops: 1
  slug: contalink-saldo-de-una-cuenta-api
- baseURL: https://794lol2h95.execute-api.us-east-1.amazonaws.com/prod
  baseurl_source: declared
  description: Valida los status de vigencia y pago de un documento fiscal
  name: Contalink Status de documentos fiscales API
  phrasing_intents:
  - id: getInvoicesCheckStatusByUuid
    intent: Check the status of a fiscal document
    question: Has my fiscal invoice been accepted or rejected?
  phrasing_ops: 1
  slug: contalink-status-de-documentos-fiscales-api
artifact_total: 25
collections:
- collection_type: open
  name: API Contalink Balanza de comprobación API
  slug: open-contalink-balanza-de-comprobaci-n-api
- collection_type: open
  name: API Contalink Balanza de comprobación Cargar un documento fiscal API
  slug: open-contalink-cargar-un-documento-fiscal-api
- collection_type: open
  name: API Contalink Balanza de comprobación Conciliación API
  slug: open-contalink-conciliaci-n-api
- collection_type: open
  name: API Contalink Balanza de comprobación Listado de documentos fiscales API
  slug: open-contalink-listado-de-documentos-fiscales-api
- collection_type: open
  name: API Contalink Balanza de comprobación Movimientos bancarios API
  slug: open-contalink-movimientos-bancarios-api
- collection_type: open
  name: API Contalink Balanza de comprobación Pólizas manuales API
  slug: open-contalink-p-lizas-manuales-api
- collection_type: open
  name: API Contalink Balanza de comprobación Saldo de una cuenta API
  slug: open-contalink-saldo-de-una-cuenta-api
- collection_type: open
  name: API Contalink Balanza de comprobación Status de documentos fiscales API
  slug: open-contalink-status-de-documentos-fiscales-api
common:
- group: commercial
  href: https://artifacts.apis.io/contalink/plans/contalink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contalink-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/contalink/capabilities/contalink-capability-edges.yml
  title: Contalink Business Capability Map
  type: CapabilityMap
  url: capabilities/contalink-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/contalink/skills/contalink-post-manual-policy.md
  title: ''
  type: AgentSkill
  url: skills/contalink-post-manual-policy.md
- group: agent
  href: https://artifacts.apis.io/contalink/mcp/contalink-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/contalink-mcp.yml
- group: other
  href: https://artifacts.apis.io/contalink/overlays/contalink-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/contalink-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://contalink.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.contalink.com
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.contalink.com
- group: docs
  title: ''
  type: Documentation
  url: https://tutoriales.contalink.com/es/
- group: start
  title: ''
  type: GettingStarted
  url: https://tutoriales.contalink.com/es/articles/8569647-configuracion-api
- group: operate
  title: ''
  type: Support
  url: https://tutoriales.contalink.com/es/
- group: company
  title: ''
  type: Blog
  url: https://www.contalink.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.contalink.com/precios
- group: start
  title: ''
  type: SignUp
  url: https://contalink.com/empezarahora
- group: start
  title: ''
  type: Login
  url: https://app.contalink.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contalink.com/terms-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Contalink
- group: operate
  title: ''
  type: StatusPage
  url: https://estatus.contalink.com/
- group: design
  href: https://artifacts.apis.io/contalink/lifecycle/contalink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contalink-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/contalink/well-known/contalink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contalink-well-known.yml
- group: auth
  href: https://artifacts.apis.io/contalink/security/contalink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contalink-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/contalink/llms/contalink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contalink-llms.txt
- group: agent
  href: https://artifacts.apis.io/contalink/agentic-access/contalink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contalink-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/contalink/privacy/contalink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contalink-privacy-policy.yml
created: '2026-07-17'
description: 'Contalink is a Mexican cloud accounting and payroll platform ("contabilidad en la nube") built for independent accountants, accounting firms (despachos) and SMEs. It automates repetitive Mexican fiscal work — bulk CFDI download and classification, electronic accounting, DIOT preparation, treasury and bank reconciliation, invoicing (facturación) and payroll (nómina) with digital stamping — across multiple companies and users. Contalink also exposes a REST API that lets external systems read and post accounting data: trial balance (balanza de comprobación), account balances, manual accounting policies (pólizas manuales), invoice reconciliation (conciliación), bank transactions (movimientos bancarios) and CFDI fiscal-document listing, upload and status checks. The API authenticates with a per-company API key sent in the Authorization header. Backed by 500 Global.'
finops:
- has_sources: true
  method: derived
  name: Contalink Finops
  primary_unit: suscripción
  service_category: ''
  slug: contalink-finops
  template: false
image: https://www.contalink.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Contalink
nav: Providers
network: true
overview: 'Contalink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Balanza de comprobación API, Cargar un documento fiscal API, Conciliación API, and 5 more. Tagged areas include Company, Accounting, Bookkeeping, Payroll, and Tax.


  The Contalink catalog on APIs.io includes 1 Spectral governance ruleset.


  Contalink''s developer surface includes API reference, documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Contalink Plans Pricing
  plan_count: 3
  slug: contalink-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Contalink API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: contalink-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 18.8
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.1
  coverage:
    artifact_dirs: 29
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 64.5
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/contalink/contalink-2026-07-25T210322.png
security:
- kind: authentication
  name: Contalink Authentication
  slug: contalink-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Contalink Domain Security
  slug: contalink-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: Post a manual accounting policy and check the balance
  slug: contalink-post-manual-policy
  url: https://artifacts.apis.io/contalink/skills/contalink-post-manual-policy.md
- name: Reconcile an invoice payment against a bank movement
  slug: contalink-reconcile-invoice-payment
  url: https://artifacts.apis.io/contalink/skills/contalink-reconcile-invoice-payment.md
- name: Upload a CFDI and verify its status
  slug: contalink-upload-and-verify-cfdi
  url: https://artifacts.apis.io/contalink/skills/contalink-upload-and-verify-cfdi.md
slug: contalink
tags:
- Company
- Accounting
- Bookkeeping
- Payroll
- Tax
- Fintech
- Invoicing
- CFDI
- Mexico
- Software-as-a-Service
website: https://contalink.com
---
