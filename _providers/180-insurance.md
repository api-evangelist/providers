---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: 180 Insurance Agentic Access
  operation_count: 33
  slug: 180-insurance-agentic-access
  summary_line: 33 operations · 20 acting
api_count: 1
apis:
- baseURL: https://sagas.staging.180s.com.br
  baseurl_source: declared
  description: The Cotações API from 180 Insurance — 2 operation(s) for cotações.
  name: 180 Insurance Cotações API
  phrasing_intents:
  - id: postSagasV1Cotacoes
    intent: Quote a product for a risk
    question: How do I get a quote for a product and risk combination?
  - id: getSagasV1CotacoesByIdCotacao
    intent: Get a quote
    question: What coverages and price did a quote return?
  phrasing_ops: 2
  slug: 180-insurance-cota-es-api
- baseURL: https://sagas.staging.180s.com.br
  baseurl_source: declared
  description: The Produtos API from 180 Insurance — 1 operation(s) for produtos.
  name: 180 Insurance Produtos API
  phrasing_intents:
  - id: getSagasV1Combos
    intent: List product configurations
    question: What product configurations are available?
  phrasing_ops: 1
  slug: 180-insurance-produtos-api
- baseURL: https://sagas.staging.180s.com.br
  baseurl_source: declared
  description: The Propostas API from 180 Insurance — 7 operation(s) for propostas.
  name: 180 Insurance Propostas API
  phrasing_intents:
  - id: getSagasV1BoletoByPaymentIntentId
    intent: Get the boleto PDF for a payment intent
    question: Where do I get the boleto for a payment intent?
  - id: getSagasV1DocumentosPropostasByIdPropostaProdutosByIdProduto
    intent: Get a proposal document
    question: Can I download the proposal document for a product?
  - id: postSagasV1Propostas
    intent: Issue a proposal from a quotation
    question: How do I issue a proposal from a quotation?
  - id: getSagasV1PropostasByIdProposta
    intent: Get a proposal's details
    question: What are the details of a proposal?
  - id: patchSagasV1PropostasByIdProposta
    intent: Update a proposal's products
    question: Can I change the products on an existing proposal?
  - id: patchSagasV1PropostasByIdPropostaClienteSegurado
    intent: Update the insured's details on a pending proposal
    question: Can I change the insured's details on a proposal that's still pending?
  - id: postSagasV1PropostasByIdPropostaReenviarComunicacaoByComunicacao
    intent: Re-send a proposal communication
    question: Can I resend the terms and conditions to the client?
  - id: postSagasV1PropostasByIdPropostaSolicitarCancelamento
    intent: Cancel a pending proposal
    question: Can I cancel a proposal that's still pending?
  phrasing_ops: 8
  slug: 180-insurance-propostas-api
- baseURL: https://sagas.staging.180s.com.br
  baseurl_source: declared
  description: The Renovações API from 180 Insurance — 3 operation(s) for renovações.
  name: 180 Insurance Renovações API
  phrasing_intents:
  - id: getSagasV1Renovacoes
    intent: List renewal applications
    question: Which renewal applications are waiting to be started?
  - id: getSagasV1RenovacoesByIdRenovacao
    intent: Get a renewal application
    question: What are the details of one renewal application?
  - id: postSagasV1RenovacoesByIdRenovacaoIniciar
    intent: Start a renewal application
    question: How do I start a renewal application that is available?
  phrasing_ops: 3
  slug: 180-insurance-renova-es-api
- baseURL: https://sagas.staging.180s.com.br
  baseurl_source: declared
  description: The Sinistros API from 180 Insurance — 8 operation(s) for sinistros.
  name: 180 Insurance Sinistros API
  phrasing_intents:
  - id: postSagasV1SinistrosWhitelabelGerarUrl
    intent: Generate a whitelabel sinistro management URL
    question: Can I get a temporary whitelabel link for a customer to manage their claim?
  - id: getSagasV1SinistrosByNumeroSinistro
    intent: Get a sinistro's details
    question: What is the current status and approved amount of a sinistro?
  - id: postSagasV1SinistrosByNumeroSinistroDadosPagamento
    intent: Submit payment details for a sinistro
    question: How do I record a beneficiary's bank details for a claim?
  - id: getSagasV1SinistrosByNumeroSinistroDocumentosByFileId
    intent: Download a sinistro document file
    question: How do I download an uploaded document for a sinistro?
  - id: getSagasV1SinistrosByNumeroSinistroDocumentosByFileIdDownloadUrl
    intent: Generate a download link for a sinistro document
    question: Can I get a pre-signed link to download a sinistro document?
  - id: postSagasV1SinistrosByNumeroSinistroEnviarDocumento
    intent: Generate an upload link for a sinistro document
    question: How do I get a link to upload a document for a sinistro?
  - id: postSagasV1SinistrosByNumeroSinistroSaldoDevedor
    intent: Update a sinistro's outstanding balance
    question: Can I adjust the remaining balance on a sinistro?
  - id: postSagasV1VendasByIdVendaAbrirSinistro
    intent: Open a sinistro for a policy
    question: How do I open a claim for a policy after an incident?
  phrasing_ops: 8
  slug: 180-insurance-sinistros-api
- baseURL: https://sagas.staging.180s.com.br
  baseurl_source: declared
  description: The Vendas API from 180 Insurance — 6 operation(s) for vendas.
  name: 180 Insurance Vendas API
  phrasing_intents:
  - id: getSagasV1DocumentosVendasByIdVendaProdutosByIdProduto
    intent: Get a customer's policy certificate
    question: How do I download the policy certificate issued to a customer?
  - id: postSagasV1ObterVenda
    intent: Find a sale by a unique key
    question: Can I look up a sale by its proposal ID instead of its sale ID?
  - id: postSagasV1Vendas
    intent: List a customer's sales
    question: Which sales are linked to a particular insured customer?
  - id: getSagasV1VendasByIdVenda
    intent: Get a sale and its related entities
    question: What are the details of one specific sale and its related entities?
  - id: postSagasV1VendasByIdVendaAlteracoes
    intent: Request changes to a sale after it's done
    question: Can a customer request changes to a sale after it has been concluded?
  - id: postSagasV1VendasByIdVendaSolicitarCancelamento
    intent: Cancel a sale
    question: How do I cancel a sale for a customer?
  phrasing_ops: 6
  slug: 180-insurance-vendas-api
- baseURL: https://sagas.staging.180s.com.br
  baseurl_source: declared
  description: The Webhooks API from 180 Insurance — 3 operation(s) for webhooks.
  name: 180 Insurance Webhooks API
  phrasing_intents:
  - id: getSagasV1Webhooks
    intent: List active webhook subscriptions
    question: Which webhook URLs am I currently subscribed to?
  - id: postSagasV1Webhooks
    intent: Subscribe a URL to Saga events
    question: How do I start receiving Saga webhooks at my own URL?
  - id: deleteSagasV1WebhooksByIdWebhook
    intent: Delete a webhook subscription
    question: How do I permanently stop Saga from sending webhooks to a URL?
  - id: patchSagasV1WebhooksByIdWebhook
    intent: Update a webhook subscription
    question: Can I temporarily pause webhooks to a URL without deleting it?
  - id: postSagasV1WebhooksByIdWebhookRotacionarChaveHmac
    intent: Rotate a webhook HMAC key
    question: How do I rotate the HMAC key on a webhook subscription?
  phrasing_ops: 5
  slug: 180-insurance-webhooks-api
artifact_total: 15
asyncapis:
- description: ''
  name: 180 Insurance Webhooks
  slug: 180-insurance-webhooks
common:
- group: other
  href: https://artifacts.apis.io/180-insurance/capabilities/180-insurance-capability-edges.yml
  title: 180 Insurance Business Capability Map
  type: CapabilityMap
  url: capabilities/180-insurance-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/180-insurance/agentic-access/180-insurance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/180-insurance-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/180-insurance/rules/180-insurance-rules.yml
  title: ''
  type: Spectral
  url: rules/180-insurance-rules.yml
- group: design
  href: https://artifacts.apis.io/180-insurance/vocabulary/180-insurance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/180-insurance-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/180-insurance/lifecycle/180-insurance-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/180-insurance-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/180-insurance/hosts/180-insurance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/180-insurance-hosts.yml
- group: other
  href: https://artifacts.apis.io/180-insurance/vendors/180-insurance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/180-insurance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/180-insurance/scopes/180-insurance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/180-insurance-scopes.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://180s.com.br/feed/
- group: company
  title: ''
  type: Website
  url: https://180s.com.br
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.180s.com.br/reference/introducao
- group: docs
  title: ''
  type: Documentation
  url: https://docs.180s.com.br/reference/introducao
- group: docs
  title: ''
  type: APIReference
  url: https://docs.180s.com.br/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.180s.com.br/reference/introducao
- group: company
  title: ''
  type: Blog
  url: https://180s.com.br/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://180s.com.br/condicoes-gerais/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://180s.com.br/wp-content/uploads/2026/03/Politica-de-Privacidade-180-Seguros-new.docx-1.pdf
- group: operate
  title: ''
  type: Support
  url: https://180s.com.br/contato/
- group: start
  title: ''
  type: SignUp
  url: https://180s.com.br/contato/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/180seg
- group: auth
  href: https://artifacts.apis.io/180-insurance/authentication/180-insurance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/180-insurance-authentication.yml
- group: design
  href: https://artifacts.apis.io/180-insurance/conventions/180-insurance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/180-insurance-conventions.yml
- group: design
  href: https://artifacts.apis.io/180-insurance/errors/180-insurance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/180-insurance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/180-insurance/asyncapi/180-insurance-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/180-insurance-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/180-insurance/mcp/180-insurance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/180-insurance-mcp.yml
- group: design
  href: https://artifacts.apis.io/180-insurance/lifecycle/180-insurance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/180-insurance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/180-insurance/conformance/180-insurance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/180-insurance-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://180s.com.br/tecnologia-180/
- group: design
  href: https://artifacts.apis.io/180-insurance/data-model/180-insurance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/180-insurance-data-model.yml
- group: start
  href: https://artifacts.apis.io/180-insurance/sandbox/180-insurance-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/180-insurance-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/180-insurance/well-known/180-insurance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/180-insurance-well-known.yml
- group: auth
  href: https://artifacts.apis.io/180-insurance/security/180-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/180-insurance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/180-insurance/llms/180-insurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/180-insurance-llms.txt
- group: agent
  href: https://artifacts.apis.io/180-insurance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/180-insurance/privacy/180-insurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/180-insurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/180-insurance/compliance/180-insurance-compliance.yml
  title: ''
  type: Attestations
  url: compliance/180-insurance-compliance.yml
created: '2026-07-17'
description: '180 Seguros (180 Insurance) is the first tech-native insurer in Brazil, an SUSEP-authorized insurtech that lets fintechs, digital banks, credit cooperatives and other financial and non-financial businesses embed insurance into their own products through a single API — the Sagas API. The platform covers the full insurance lifecycle: product/combo listing, quotation (cotação), proposal (proposta), sale/policy issuance (venda), endorsements, renewals (renovações) and claims (sinistros), plus HMAC-signed webhooks for real-time visibility. Authentication is OAuth2 client-credentials via Auth0, errors follow RFC 9457 problem-details, and the company publishes a security posture including AICPA SOC 2, LGPD and SUSEP Circular 638 compliance. 180 Seguros is backed by 8VC, Monashees, Dragoneer, Atlantico and Canary, and was added to the API Evangelist network as an 8VC portfolio company.'
image: https://files.readme.io/21b0f8e-small-180_seguros_logo.jpeg
layout: provider
modified: '2026-10-06'
name: 180 Insurance
nav: Providers
network: true
overview: '180 Insurance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cotações API, Produtos API, Propostas API, and 4 more. Tagged areas include Company, Insurtech, Insurance, Embedded Insurance, and Brazil.


  The 180 Insurance catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  180 Insurance''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 29 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: 180 Insurance API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 2
  slug: 180-insurance-rules
scopes:
- name: 180 Insurance Scopes
  scope_count: 0
  slug: 180-insurance-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 16.6
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.88
  coverage:
    artifact_dirs: 33
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 57.9
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/180-insurance/180-insurance-2026-07-25T181107.png
security:
- kind: authentication
  name: 180 Insurance Authentication
  slug: 180-insurance-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: 180 Insurance Domain Security
  slug: 180-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Quote to policy (cotação → proposta → venda)
  slug: 180-insurance-quote-to-policy
  url: https://artifacts.apis.io/180-insurance/skills/180-insurance-quote-to-policy.md
- name: Subscribe to and verify 180 Seguros webhooks
  slug: 180-insurance-webhook-subscription
  url: https://artifacts.apis.io/180-insurance/skills/180-insurance-webhook-subscription.md
slug: 180-insurance
tags:
- Company
- Insurtech
- Insurance
- Embedded Insurance
- Brazil
- Fintech
- Webhook
website: https://180s.com.br
---
