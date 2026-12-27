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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 0
  name: Banco Inter Agentic Access
  operation_count: 112
  slug: banco-inter-agentic-access
  summary_line: 112 operations · 62 acting
api_count: 9
apis:
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Boletos API from Banco Inter — 5 operation(s) for boletos.
  name: Banco Inter Boletos API
  phrasing_intents:
  - id: incluirBoleto
    intent: Issue a boleto
    question: How do I issue a new boleto for a customer?
  - id: pesquisarBoletos
    intent: List boleto records
    question: How do I list boleto records issued between two dates?
  - id: consultarSumario
    intent: Summarize boleto records
    question: How do I get a summary of boleto records for a period?
  - id: consultarBoleto
    intent: Get a boleto record
    question: How do I get the full details of one boleto?
  - id: descarregarPdfBoleto
    intent: Download a boleto as PDF
    question: How do I download a boleto as a PDF?
  - id: baixarBoleto
    intent: Cancel a boleto
    question: How do I cancel a boleto?
  phrasing_ops: 6
  slug: banco-inter-boletos-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Cobrança API from Banco Inter — 7 operation(s) for cobrança.
  name: Banco Inter Cobrança API
  phrasing_intents:
  - id: pesquisaCobranca
    intent: List boleto cobranças
    question: Which boleto cobranças were issued between two dates?
  - id: emitirCobrancaAsync
    intent: Issue a boleto cobrança
    question: How do I issue a boleto cobrança with a due date and payer?
  - id: recuperarCobrancaDetalhada
    intent: Get a boleto cobrança
    question: What are the details of one boleto cobrança?
  - id: editarCobranca
    intent: Edit a boleto cobrança
    question: Can I change the due date of an issued boleto cobrança?
  - id: consultarAtualizacaoCobranca
    intent: Check a boleto cobrança edit
    question: Has my boleto cobrança edit finished processing?
  - id: obterPdfCobranca
    intent: Download a boleto cobrança as PDF
    question: Can I download a boleto cobrança as a PDF with its barcode?
  - id: cancelarCobranca
    intent: Cancel a boleto cobrança
    question: How do I cancel a boleto cobrança I issued?
  - id: consultarSumario
    intent: Summarize boleto cobranças
    question: What is the summary of boleto cobranças for a period?
  phrasing_ops: 9
  slug: banco-inter-cobran-a-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Cobrança com Vencimento API from Banco Inter — 4 operation(s) for cobrança com vencimento.
  name: Banco Inter Cobrança com Vencimento API
  phrasing_intents:
  - id: putCobvByTxid
    intent: Create a due-date payment
    question: How do I create a due-date payment with a due date?
  - id: patchCobvByTxid
    intent: Update a due-date payment
    question: How do I change the due date of a due-date payment?
  - id: getCobvByTxid
    intent: Get a due-date payment
    question: How do I look up a due-date payment by its txid?
  - id: getCobv
    intent: List due-date payments
    question: Which due-date payments were issued between two dates?
  - id: postCobvPagarByTxid
    intent: Pay a due-date payment (sandbox)
    question: How do I pay a due-date payment in the sandbox?
  - id: makePaymentCobCobv
    intent: Pay a due date charge with a QR code
    question: How do I pay a due date charge with a Pix QR code?
  phrasing_ops: 6
  slug: banco-inter-cobran-a-com-vencimento-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Cobrança com Vencimento em Lote API from Banco Inter — 4 operation(s) for cobrança com vencimento em lote.
  name: Banco Inter Cobrança com Vencimento em Lote API
  phrasing_intents:
  - id: lotecobvIdPut
    intent: Create or replace a batch of due-date bills
    question: How do I create a batch of due-date bill requests?
  - id: lotecobvIdPatch
    intent: Update specific bills in a due-date batch
    question: How do I fix a few bills inside a due-date batch?
  - id: lotecobvIdGet
    intent: Get a batch of due-date bills
    question: How do I look up a batch of due-date bill requests?
  - id: lotecobvIdSumarioGet
    intent: Summarize a due-date bill batch
    question: What's the summary of a due-date bill batch?
  - id: lotecobvIdSituacaoSituacaoGet
    intent: List due-date bills in a batch by status
    question: Which due-date bills in a batch are paid or pending?
  - id: lotecobvGet
    intent: List due-date bill batches
    question: What due-date bill batches exist?
  phrasing_ops: 6
  slug: banco-inter-cobran-a-com-vencimento-em-lote-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Cobrança Imediata API from Banco Inter — 4 operation(s) for cobrança imediata.
  name: Banco Inter Cobrança Imediata API
  phrasing_intents:
  - id: putCobByTxid
    intent: Create an immediate Pix charge with a txid
    question: How do I create an immediate Pix charge where I choose the txid?
  - id: patchCobByTxid
    intent: Update an immediate Pix charge
    question: How do I change the amount of an immediate Pix charge I already created?
  - id: getCobByTxid
    intent: Get a Pix immediate charge
    question: How do I look up one immediate Pix charge by its txid?
  - id: postCob
    intent: Create an immediate Pix charge
    question: How do I create a Pix charge that is paid immediately?
  - id: getCob
    intent: List immediate Pix charges
    question: Which immediate Pix charges were created between two dates?
  - id: postCobPagarByTxid
    intent: Pay an immediate Pix charge (sandbox)
    question: How do I pay an immediate Pix charge from the sandbox?
  - id: makePaymentCobCobv
    intent: Pay an immediate Pix charge via QR code (sandbox)
    question: Can I pay a Pix charge by scanning a QR code in the sandbox?
  phrasing_ops: 7
  slug: banco-inter-cobran-a-imediata-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: Esta seção apresenta os endpoints relacionados ao gerenciamento de cobranças associadas a uma recorrência. As cobranças só poderão ser geradas utilizando este endpoint após a recorrência ser autorizad
  name: Banco Inter Cobrança Recorrente API
  phrasing_intents:
  - id: cobrPost
    intent: Create a recurring payment
    question: How do I set up a recurring payment for a customer?
  - id: cobrGet
    intent: List recurring payments
    question: Which recurring payments were created between two dates?
  - id: cobrTxidRetentativaDataPost
    intent: Retry a failed recurring payment
    question: How do I retry a recurring payment that failed to settle?
  - id: cobrTxidGet
    intent: Get a recurring payment
    question: What is the status of a recurring payment?
  - id: cobrTxidPut
    intent: Create a recurring Pix charge
    question: How do I create a Pix automatic recurrence with my own txId?
  - id: cobrTxidPatch
    intent: Cancel a recurring payment
    question: How do I cancel a recurring payment before it settles?
  - id: changeStatusCobr
    intent: Change a recurring charge's status in sandbox
    question: How do I cancel a recurring Pix charge from outside the app in sandbox?
  - id: makePaymentCobr
    intent: Pay a recurring payment in sandbox
    question: How do I pay a recurring payment in the sandbox?
  phrasing_ops: 8
  slug: banco-inter-cobran-a-recorrente-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Extrato API from Banco Inter — 3 operation(s) for extrato.
  name: Banco Inter Extrato API
  phrasing_intents:
  - id: Extrato
    intent: Get a statement for a date range
    question: How do I pull my bank statement for a specific period?
  - id: ExtratoExport
    intent: Download a statement as PDF
    question: Can I download my statement as a PDF?
  - id: ExtratoComplete
    intent: Get a detailed enriched statement
    question: Can I see the full enriched statement with transaction details?
  phrasing_ops: 3
  slug: banco-inter-extrato-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Location API from Banco Inter — 3 operation(s) for location.
  name: Banco Inter Location API
  phrasing_intents:
  - id: postLoc
    intent: Create a PIX location
    question: How do I create a location for a PIX payload?
  - id: getLoc
    intent: List PIX locations
    question: Which PIX locations have been registered?
  - id: getLocById
    intent: Get a PIX location
    question: What is the configuration of a specific PIX location?
  - id: deleteLocByIdTxid
    intent: Unlink a PIX transaction from a location
    question: How do I unlink a PIX transaction from its location?
  phrasing_ops: 4
  slug: banco-inter-location-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: Esta seção apresenta os endpoints relacionados ao gerenciamento de payloads associadas a uma recorrência. ---
  name: Banco Inter Location da Recorrência API
  phrasing_intents:
  - id: addLocrec
    intent: Create a recurring payment location
    question: How do I register a location for recurring PIX payments?
  - id: findAllLocrec
    intent: List recurring payment locations
    question: Which recurring payment locations are set up for my PIX automatico?
  - id: findLocrecById
    intent: Get a recurring payment location
    question: What are the details of one recurring payment location?
  - id: deleteLocrec
    intent: Remove a recurring payment from a location
    question: How do I unlink a recurring payment from its location?
  phrasing_ops: 4
  slug: banco-inter-location-da-recorr-ncia-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Pagamento API from Banco Inter — 5 operation(s) for pagamento.
  name: Banco Inter Pagamento API
  phrasing_intents:
  - id: pagarBoleto
    intent: Pay a boleto
    question: How do I pay a boleto immediately or schedule it for a future date?
  - id: buscarInformacoesPagamentos
    intent: List boleto payments
    question: Which boleto payments have been made on my account?
  - id: pagamentosDarf
    intent: Pay a DARF
    question: How do I pay a DARF without a barcode?
  - id: buscarInformacoesPagamentoDarf
    intent: List DARF payments
    question: Which DARF payments have been made on my account?
  - id: pagamentosLote
    intent: Pay a batch of boleto payments
    question: How do I pay many boleto payments in one batch?
  - id: buscarInformacoesPagamentoLote
    intent: Get a batch of payments
    question: What is the status of a batch of payments I sent?
  - id: cancelarAgendamentoBoleto
    intent: Cancel a boleto payment
    question: How do I cancel a boleto payment I scheduled?
  phrasing_ops: 7
  slug: banco-inter-pagamento-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Pix API from Banco Inter — 3 operation(s) for pix.
  name: Banco Inter Pix API
  phrasing_intents:
  - id: getPixByE2eId
    intent: Consultar um Pix por seu código
    question: Como verifico um Pix recebido por seu código de transferência?
  - id: getPix
    intent: Listar Pix recebidos num período
    question: Quais Pix recebi entre duas datas?
  - id: putPixByE2eIdDevolucaoById
    intent: Solicitar uma devolução de um Pix
    question: Como devolvo parte de um Pix recebido?
  - id: getPixByE2eIdDevolucaoById
    intent: Consultar uma devolução de um Pix
    question: Como vejo os detalhes de uma devolução feita a um Pix?
  phrasing_ops: 4
  slug: banco-inter-pix-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Pix Pagamento API from Banco Inter — 2 operation(s) for pix pagamento.
  name: Banco Inter Pix Pagamento API
  phrasing_intents:
  - id: realizarPagamentoPix
    intent: Pay someone with Pix
    question: How do I send a Pix payment to someone's bank account?
  - id: consultarPagamentoPix
    intent: Check a Pix payment
    question: Has my Pix payment been executed?
  phrasing_ops: 2
  slug: banco-inter-pix-pagamento-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Proposta API from Banco Inter — 1 operation(s) for proposta.
  name: Banco Inter Proposta API
  phrasing_intents:
  - id: buscaRetornoAprovacao
    intent: Check whether a proposal was approved or rejected
    question: Has my proposal been approved or rejected yet?
  - id: registrarProposta
    intent: Register a new proposal and its items
    question: How do I register a new proposal with its items?
  phrasing_ops: 2
  slug: banco-inter-proposta-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Publicação API from Banco Inter — 2 operation(s) for publicação.
  name: Banco Inter Publicação API
  phrasing_intents:
  - id: getPublicationById
    intent: Get a forum publication
    question: How do I read one post by its ID?
  - id: createPublication
    intent: Create a forum publication
    question: How do I post a new message to the forum?
  - id: updatePublication
    intent: Edit a forum publication
    question: How do I edit an existing post?
  - id: deletePublication
    intent: Delete a forum publication
    question: How do I delete a post I no longer want?
  - id: getPublications
    intent: List forum publications
    question: How do I list all posts in the forum?
  phrasing_ops: 5
  slug: banco-inter-publica-o-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: Essa seção apresenta os endpoints relacionados ao gerenciamento de recorrências do Pix Automático. Para que as cobranças sejam geradas automaticamente para os clientes pagadores, devemos criar uma rec
  name: Banco Inter Recorrência API
  phrasing_intents:
  - id: recPost
    intent: Create a recurring payment
    question: How do I set up a recurring payment for a customer?
  - id: recGet
    intent: List recurring payments
    question: Which recurring payments have been set up for a given period?
  - id: recIdRecGet
    intent: Get a recurring payment
    question: What status and retry policy does a specific recurring payment have?
  - id: recIdRecPatch
    intent: Cancel or revise a recurring payment
    question: How do I cancel a recurring payment that the payer no longer wants?
  - id: changeStatusRec
    intent: Approve or cancel a sandbox recurring payment
    question: How do I approve a recurring payment in the sandbox?
  - id: makePaymentCobCobv
    intent: Pay a recurring QR code in sandbox
    question: How do I pay a recurring QR code in the sandbox?
  phrasing_ops: 6
  slug: banco-inter-recorr-ncia-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Saldo API from Banco Inter — 1 operation(s) for saldo.
  name: Banco Inter Saldo API
  phrasing_intents:
  - id: Saldo
    intent: Check a balance for a date
    question: What is my account balance on a specific date?
  phrasing_ops: 1
  slug: banco-inter-saldo-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: Esta seção apresenta os endpoints relacionados ao gerenciamento de solicitações de confirmação de recorrência, que equivalem às autorizações necessárias. Para que as recorrências tenham validade e pos
  name: Banco Inter Solicitar Recorrência API
  phrasing_intents:
  - id: postSolicRec
    intent: Send a push request to confirm a recurrency
    question: How do I get a payer to confirm a recurrency they already agreed to?
  - id: getSolicRec
    intent: Check a recurrency confirmation request
    question: Has the payer accepted or rejected my recurrency confirmation request?
  - id: patchSolicRec
    intent: Cancel a recurrency confirmation request
    question: Can I cancel a recurrency confirmation request before the payer acts?
  - id: changeStatusSolicRec
    intent: Accept or reject a recurring payment request
    question: How does the payer accept a recurring payment request?
  phrasing_ops: 4
  slug: banco-inter-solicitar-recorr-ncia-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Token API from Banco Inter — 1 operation(s) for token.
  name: Banco Inter Token API
  phrasing_intents:
  - id: Token
    intent: Get an OAuth token for Inter APIs
    question: How do I get an OAuth access token to call Inter's APIs?
  phrasing_ops: 1
  slug: banco-inter-token-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Upload de mídia API from Banco Inter — 1 operation(s) for upload de mídia.
  name: Banco Inter Upload de mídia API
  phrasing_intents:
  - id: generateMediaUploadUrl
    intent: Get a signed upload URL for a file
    question: How do I upload a photo or video to Inter?
  phrasing_ops: 1
  slug: banco-inter-upload-de-m-dia-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Webhook API from Banco Inter — 8 operation(s) for webhook.
  name: Banco Inter Webhook API
  phrasing_intents:
  - id: putWebhookBanking
    intent: Register a banking webhook
    question: How do I get payment callbacks sent to my own server?
  - id: getWebhookBanking
    intent: Get a registered banking webhook
    question: Which URL is my banking webhook registered to?
  - id: deleteWebhookBanking
    intent: Delete a banking webhook
    question: How do I stop receiving callbacks for a banking event type?
  - id: callbacksFilter
    intent: List callbacks for a banking webhook
    question: Which callback requests has my banking webhook received?
  - id: retryCallback
    intent: Re-send banking webhook callbacks
    question: How do I resend callbacks my banking webhook failed to send?
  - id: webhookPut
    intent: Register a boleto cobranca webhook
    question: How do I get boleto cobranca callbacks sent to my server?
  - id: webhookGet
    intent: Get the boleto cobranca webhook
    question: What URL is my boleto cobranca webhook registered to?
  - id: webhookDelete
    intent: Delete the boleto cobranca webhook
    question: How do I stop receiving boleto cobranca callbacks?
  phrasing_ops: 14
  slug: banco-inter-webhook-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: Esta seção apresenta os endpoints relacionados ao gerenciamento do serviço de notificações de cobranças recorrentes. ---
  name: Banco Inter Webhook de Cobranças Recorrentes API
  phrasing_intents:
  - id: addWebhookCobr
    intent: Register a webhook for recurring payments
    question: How do I start receiving callbacks when recurring payments are charged?
  - id: findWebhookCobr
    intent: Get the registered webhook URL
    question: Which URL is my webhook for recurring payments registered to?
  - id: deleteWebhookCobr
    intent: Remove the webhook for recurring payments
    question: How do I stop receiving callbacks for recurring payments?
  phrasing_ops: 3
  slug: banco-inter-webhook-de-cobran-as-recorrentes-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: The Webhook de Pix Cobrança API from Banco Inter — 3 operation(s) for webhook de pix cobrança.
  name: Banco Inter Webhook de Pix Cobrança API
  phrasing_intents:
  - id: webhookPut
    intent: Register a webhook for PIX cobrança callbacks
    question: How do I get notified when a PIX cobrança is paid?
  - id: webhookGet
    intent: Get a PIX cobrança webhook
    question: Which URL is my PIX cobrança webhook configured to?
  - id: webhookDelete
    intent: Delete a PIX cobrança webhook
    question: How do I stop receiving PIX cobrança callbacks?
  - id: callbacksFilter
    intent: List Pix callback receipts
    question: Which Pix callback receipts failed to send for a time window?
  - id: retryCallback
    intent: Re-send PIX cobrança callbacks
    question: My webhook missed a PIX cobrança callback, can I resend it?
  phrasing_ops: 5
  slug: banco-inter-webhook-de-pix-cobran-a-api
- baseURL: https://cdpj.partners.bancointer.com.br/oauth/v2
  baseurl_source: declared
  description: Esta seção apresenta os endpoints relacionados ao gerenciamento do serviço de notificações acerca de recorrências. ---
  name: Banco Inter Webhook de Recorrências API
  phrasing_intents:
  - id: addWebhookrec
    intent: Register a webhook for recurrency callbacks
    question: How do I get notified when recurring PIX payments are made?
  - id: findWebhookrec
    intent: Get the registered recurrency webhook
    question: Which URL is my app's recurrency webhook registered to?
  - id: deleteWebhookrec
    intent: Remove the recurrency webhook
    question: How do I stop receiving recurrency notifications?
  phrasing_ops: 3
  slug: banco-inter-webhook-de-recorr-ncias-api
artifact_total: 86
asyncapis:
- description: ''
  name: Banco Inter Webhooks
  slug: banco-inter-webhooks
common:
- group: other
  href: https://artifacts.apis.io/banco-inter/capabilities/banco-inter-capability-edges.yml
  title: Banco Inter Business Capability Map
  type: CapabilityMap
  url: capabilities/banco-inter-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/banco-inter/agentic-access/banco-inter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/banco-inter-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/banco-inter/rate-limits/banco-inter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/banco-inter-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/banco-inter/rules/banco-inter-rules.yml
  title: ''
  type: Spectral
  url: rules/banco-inter-rules.yml
- group: design
  href: https://artifacts.apis.io/banco-inter/json-ld/banco-inter-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/banco-inter-context.jsonld
- group: design
  href: https://artifacts.apis.io/banco-inter/vocabulary/banco-inter-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/banco-inter-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/banco-inter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/banco-inter/asyncapi/banco-inter-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/banco-inter-webhooks.yml
- group: design
  href: https://artifacts.apis.io/banco-inter/data-model/banco-inter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/banco-inter-data-model.yml
- group: operate
  href: https://artifacts.apis.io/banco-inter/changelog/banco-inter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/banco-inter-changelog.yml
- group: design
  href: https://artifacts.apis.io/banco-inter/conventions/banco-inter-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/banco-inter-conventions.yml
- group: design
  href: https://artifacts.apis.io/banco-inter/conventions/banco-inter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/banco-inter-conventions.yml
- group: design
  href: https://artifacts.apis.io/banco-inter/lifecycle/banco-inter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/banco-inter-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/banco-inter/errors/banco-inter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/banco-inter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/banco-inter/conformance/banco-inter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/banco-inter-conformance.yml
- group: other
  href: https://artifacts.apis.io/banco-inter/overlays/banco-inter-banking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/banco-inter-banking-overlay.yaml
- group: build
  href: https://artifacts.apis.io/banco-inter/mcp/banco-inter-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/banco-inter-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/banco-inter/well-known/banco-inter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/banco-inter-well-known.yml
- group: other
  href: https://artifacts.apis.io/banco-inter/hosts/banco-inter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banco-inter-hosts.yml
- group: other
  href: https://artifacts.apis.io/banco-inter/vendors/banco-inter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/banco-inter-vendors.yml
- group: build
  href: https://artifacts.apis.io/banco-inter/packages/banco-inter-packages.yml
  title: ''
  type: Packages
  url: packages/banco-inter-packages.yml
- group: auth
  href: https://artifacts.apis.io/banco-inter/authentication/banco-inter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/banco-inter-authentication.yml
- group: auth
  href: https://artifacts.apis.io/banco-inter/scopes/banco-inter-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/banco-inter-scopes.yml
- group: auth
  href: https://artifacts.apis.io/banco-inter/security/banco-inter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banco-inter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bancointer.com.br
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.inter.co/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.inter.co/docs/introducao/sobre-este-portal
- group: docs
  title: ''
  type: APIReference
  url: https://developers.inter.co/references/token
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.inter.co/changelog
- group: start
  title: ''
  type: Sandbox
  url: https://developers.inter.co/sandbox
- group: build
  title: ''
  type: SDKs
  url: https://developers.inter.co/docs/sdks/sdk-intro
- group: agent
  title: ''
  type: MCPServer
  url: https://developers.inter.co/docs/mcp/visao-geral
- group: operate
  title: ''
  type: FAQ
  url: https://developers.inter.co/duvidas-frequentes
- group: design
  title: ''
  type: ErrorCodes
  url: https://developers.inter.co/erros-status-code
- group: operate
  title: ''
  type: Support
  url: https://developers.inter.co/contacts
- group: operate
  title: ''
  type: Community
  url: https://comunidade.inter.co/developers
- group: operate
  title: ''
  type: HelpCenter
  url: https://ajuda.inter.co/
- group: company
  title: ''
  type: Blog
  url: https://blog-us.inter.co
- group: company
  title: ''
  type: Newsroom
  url: https://inter.co/news/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.inter.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inter-co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inter.co/politica-de-privacidade/
- group: auth
  title: ''
  type: Security
  url: https://inter.co/en/security/
- group: other
  href: https://artifacts.apis.io/banco-inter/privacy/banco-inter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/banco-inter-privacy-policy.yml
created: '2026-10-18'
description: 'Banco Inter (Inter&Co, Nasdaq: INTR) is a Brazilian digital bank and financial super app offering free digital checking accounts, payments, Pix, credit, investments, insurance and an international Global Account. Its Inter Empresas developer portal (developers.inter.co) documents business banking APIs secured with mTLS certificates and OAuth 2.0: statements (Extrato), balances (Saldos), payments, Pix Cobrança, Pix Pagamento, Pix Automático and boleto collection (Cobrança), plus webhooks, a sandbox environment, SDKs (Java, C#, Python, PHP), CNAB file tooling and an MCP server.'
image: https://developers.inter.co/img/inter-empresas-logo.svg
json_schemas:
- name: baixaBoletoRequest
  property_count: 1
  slug: banco-inter-baixa-boleto-request
- name: boletoResponse
  property_count: 25
  slug: banco-inter-boleto-response
- name: Boletos Consultados
  property_count: 7
  slug: banco-inter-boletos-page-response
- name: CallbackAttemptPage
  property_count: 5
  slug: banco-inter-callback-attempt-page
- name: Cobrança imediata gerada
  property_count: 12
  slug: banco-inter-cob-gerada
- name: Cobrança Recorrente Completa
  property_count: 14
  slug: banco-inter-cob-rcompleta
- name: Cobrança Recorrente Gerada
  property_count: 9
  slug: banco-inter-cob-rgerada
- name: Cobrança com vencimento gerada
  property_count: 12
  slug: banco-inter-cob-vgerada
- name: CobrancaDetalhadaResponseBody
  property_count: 4
  slug: banco-inter-cobranca-detalhada-response-body
- name: Cobranças Consultadas
  property_count: 7
  slug: banco-inter-cobrancas-response
- name: Devolução
  property_count: 6
  slug: banco-inter-devolucao
- name: GenerateUploadUrlRequest
  property_count: 1
  slug: banco-inter-generate-upload-url-request
- name: GenerateUploadUrlResponse
  property_count: 2
  slug: banco-inter-generate-upload-url-response
- name: incluiBoletoRequest
  property_count: 12
  slug: banco-inter-inclui-boleto-request
- name: incluiBoletoResponse
  property_count: 4
  slug: banco-inter-inclui-boleto-response
- name: InformacoesPagamento
  property_count: 17
  slug: banco-inter-informacoes-pagamento-darf
- name: InformacoesPagamento
  property_count: 16
  slug: banco-inter-informacoes-pagamento
- name: itemSumarioCobrancas
  property_count: 3
  slug: banco-inter-item-sumario-cobrancas
- name: ListaTransacoesCompletaScroll
  property_count: 4
  slug: banco-inter-lista-transacoes-completa-scroll
- name: Lote de solicitações de alteração ou criação de cobranças com vencimento
  property_count: 4
  slug: banco-inter-lote-cob-vconsultado
- name: ObterLoteResponse
  property_count: 7
  slug: banco-inter-obter-lote-response
- name: Operacao
  property_count: 3
  slug: banco-inter-operacao
- name: PagamentoPixResponse
  property_count: 4
  slug: banco-inter-pagamento-pix-response
- name: Location do Payload Completa
  property_count: 5
  slug: banco-inter-payload-location-completa
- name: Locations Consultadas
  property_count: 2
  slug: banco-inter-payload-location-consultadas
- name: Location do Payload Completa
  property_count: 3
  slug: banco-inter-payload-location-rec-gerada
- name: Location do Payload
  property_count: 4
  slug: banco-inter-payload-location
- name: Pix
  property_count: 8
  slug: banco-inter-pix
- name: Proposta
  property_count: 4
  slug: banco-inter-proposta
- name: PublicationPageResponse
  property_count: 3
  slug: banco-inter-publication-page-response
- name: PublicationRequestBody
  property_count: 6
  slug: banco-inter-publication-request-body
- name: PublicationResponse
  property_count: 13
  slug: banco-inter-publication-response
- name: Recorrência Completa
  property_count: 14
  slug: banco-inter-rec-completa
- name: Recorrência Gerada
  property_count: 10
  slug: banco-inter-rec-gerada
- name: Saldo
  property_count: 6
  slug: banco-inter-saldo
- name: Solicitação de Recorrência Completa
  property_count: 7
  slug: banco-inter-solic-rec-completa
- name: TokenRequest
  property_count: 4
  slug: banco-inter-token-request
- name: UpdateCobrancaResponseBody
  property_count: 3
  slug: banco-inter-update-cobranca-response-body
- name: UpdatePublicationRequestBody
  property_count: 3
  slug: banco-inter-update-publication-request-body
- name: Webhook Base
  property_count: 2
  slug: banco-inter-webhook-cob-rcompleto
- name: Webhook
  property_count: 3
  slug: banco-inter-webhook-completo
- name: Webhook Base
  property_count: 2
  slug: banco-inter-webhook-rec-completo
jsonld:
- class_count: 120
  name: Banco Inter Context
  property_count: 239
  slug: banco-inter-context
layout: provider
mcp_servers:
- description: ''
  name: Banco Inter MCP Server
  slug: visao-geral
modified: '2026-10-18'
name: Banco Inter
nav: Providers
network: true
overview: 'Banco Inter publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Boletos API, Cobrança API, Cobrança com Vencimento API, and 20 more. Tagged areas include Company, Banking, Fintech, Payments, and Pix.


  The Banco Inter catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Banco Inter''s developer surface includes changelog, authentication, documentation, API reference, sandbox, FAQ, support, and 37 more developer resources.'
plans:
- name: Banco Inter Plans Pricing
  plan_count: 0
  slug: banco-inter-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: Banco Inter Rate Limits
  slug: banco-inter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Banco Inter API Rules
  rule_count: 14
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 5
  slug: banco-inter-rules
scopes:
- name: Banco Inter Scopes
  scope_count: 2
  slug: banco-inter-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 20.4
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.13
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 28.6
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
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 95.7
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/banco-inter/banco-inter-2026-11-03T121535.png
security:
- kind: authentication
  name: Banco Inter Authentication
  slug: banco-inter-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Banco Inter Domain Security
  slug: banco-inter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 11
skills:
- name: check-balance-and-statement
  slug: banco-inter-check-balance-and-statement
  url: https://artifacts.apis.io/banco-inter/skills/banco-inter-check-balance-and-statement.md
- name: banco-inter-emitir-boleto
  slug: banco-inter-emitir-boleto
  url: https://artifacts.apis.io/banco-inter/skills/banco-inter-emitir-boleto.md
- name: issue-bolepix-charge
  slug: banco-inter-issue-bolepix-charge
  url: https://artifacts.apis.io/banco-inter/skills/banco-inter-issue-bolepix-charge.md
- name: banco-inter-manage-cobranca
  slug: banco-inter-manage-cobranca
  url: https://artifacts.apis.io/banco-inter/skills/banco-inter-manage-cobranca.md
- name: banco-inter-manage-webhook-configuration
  slug: banco-inter-manage-webhook-configuration
  url: https://artifacts.apis.io/banco-inter/skills/banco-inter-manage-webhook-configuration.md
- name: manage-webhooks
  slug: banco-inter-manage-webhooks
  url: https://artifacts.apis.io/banco-inter/skills/banco-inter-manage-webhooks.md
- name: obtain-access-token
  slug: banco-inter-obtain-access-token
  url: https://artifacts.apis.io/banco-inter/skills/banco-inter-obtain-access-token.md
- name: banco-inter-pagar-boleto
  slug: banco-inter-pagar-boleto
  url: https://artifacts.apis.io/banco-inter/skills/banco-inter-pagar-boleto.md
- name: pay-with-pix
  slug: banco-inter-pay-with-pix
  url: https://artifacts.apis.io/banco-inter/skills/banco-inter-pay-with-pix.md
- name: banco-inter-pix-payment
  slug: banco-inter-pix-payment
  url: https://artifacts.apis.io/banco-inter/skills/banco-inter-pix-payment.md
- name: setup-pix-automatico
  slug: banco-inter-setup-pix-automatico
  url: https://artifacts.apis.io/banco-inter/skills/banco-inter-setup-pix-automatico.md
slug: banco-inter
tags:
- Company
- Banking
- Fintech
- Payments
- Pix
- Brazil
- Digital Bank
- Open Banking
website: https://bancointer.com.br
---
