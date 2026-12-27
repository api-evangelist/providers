---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Alertas API from EditalMD — 3 operation(s) for alertas.
  name: EditalMD Alertas API
  phrasing_intents:
  - id: post_api_alertas
    intent: Create a purchase alert
    question: How do I get notified when a company buys a particular item?
  - id: get_api_alertas
    intent: List my purchase alerts
    question: Which purchase alerts do I have set up?
  - id: get_api_alertas_by_id
    intent: Get one purchase alert
    question: What are the settings of a specific alert?
  - id: patch_api_alertas_by_id
    intent: Pause, reactivate or change an alert
    question: How do I pause an alert without deleting it?
  - id: delete_api_alertas_by_id
    intent: Delete a purchase alert
    question: How do I delete an alert and its purchase history?
  - id: get_api_alertas_by_id_compras
    intent: List purchases matched by an alert
    question: Which purchases has a given alert already matched?
  phrasing_ops: 6
  slug: editalmd-alertas-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  conformant_ops: 0
  description: The Apis.json API from EditalMD — 1 operation(s) for apis.json.
  name: EditalMD Apis.json API
  phrasing_intents:
  - id: get_apis_json
    intent: Get the APIs.json index
    question: Where is the APIs.json index that APIs.io harvests?
  phrasing_ops: 1
  slug: editalmd-apis-json-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Busca API from EditalMD — 1 operation(s) for busca.
  name: EditalMD Busca API
  phrasing_intents:
  - id: get_api_busca
    intent: Search public procurement tenders by keyword
    question: How do I find public procurement tenders matching a keyword?
  phrasing_ops: 1
  slug: editalmd-busca-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  conformant_ops: 1
  description: The Cnaes API from EditalMD — 1 operation(s) for cnaes.
  name: EditalMD Cnaes API
  phrasing_intents:
  - id: get_api_cnaes
    intent: List CNAEs ranked by government suppliers
    question: Which CNAEs have the most suppliers in the government SICAF database?
  phrasing_ops: 1
  slug: editalmd-cnaes-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Compra API from EditalMD — 1 operation(s) for compra.
  name: EditalMD Compra API
  phrasing_intents:
  - id: get_api_compra_by_id
    intent: Get a procurement notice
    question: What are the proposal and challenge deadlines for a procurement notice?
  phrasing_ops: 1
  slug: editalmd-compra-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Credito API from EditalMD — 1 operation(s) for credito.
  name: EditalMD Credito API
  phrasing_intents:
  - id: post_api_credito
    intent: Top up prepaid credit
    question: How do I reload prepaid credit with a card?
  - id: get_api_credito
    intent: Check prepaid credit balance and recent movements
    question: How much prepaid credit do I have left?
  phrasing_ops: 2
  slug: editalmd-credito-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Documento API from EditalMD — 2 operation(s) for documento.
  name: EditalMD Documento API
  phrasing_intents:
  - id: get_api_documento_by_id_markdown
    intent: Get an edital's markdown with provenance
    question: How do I get an edital as markdown with its provenance hash?
  - id: post_api_documento_by_id_habilitacao
    intent: List an edital's eligibility requirements
    question: What does the edital require for eligibility?
  phrasing_ops: 2
  slug: editalmd-documento-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Dono API from EditalMD — 3 operation(s) for dono.
  name: EditalMD Dono API
  phrasing_intents:
  - id: post_api_dono
    intent: Create a dono token and webhook secret
    question: How do I get a dono token that opens alert and watch features?
  - id: get_api_dono
    intent: Get the dono's state
    question: Is my dono e-mail confirmed and what webhook secret do I have?
  - id: post_api_dono_segredo
    intent: Rotate the webhook secret
    question: How do I rotate the webhook signature secret?
  - id: post_api_dono_confirmar_email
    intent: Confirm the dono e-mail
    question: How do I confirm my dono e-mail with the 6-digit code?
  phrasing_ops: 4
  slug: editalmd-dono-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  conformant_ops: 1
  description: The Editalmd API from EditalMD — 1 operation(s) for editalmd.
  name: EditalMD Editalmd API
  phrasing_intents:
  - id: get_api
    intent: Get the API index and pricing
    question: What endpoints does the API offer and what does each one do?
  phrasing_ops: 1
  slug: editalmd-editalmd-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  conformant_ops: 0
  description: The Feed.json API from EditalMD — 1 operation(s) for feed.json.
  name: EditalMD Feed.json API
  phrasing_intents:
  - id: get_feed_json
    intent: Read the latest purchase feed
    question: What's the most recent feed of published purchases?
  phrasing_ops: 1
  slug: editalmd-feed-json-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Feed.xml API from EditalMD — 1 operation(s) for feed.xml.
  name: EditalMD Feed.xml API
  phrasing_intents:
  - id: get_feed_xml
    intent: Get the latest published purchases feed
    question: Where can I get the RSS feed of recently published purchases?
  phrasing_ops: 1
  slug: editalmd-feed-xml-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from EditalMD — 1 operation(s) for health.
  name: EditalMD Health API
  phrasing_intents:
  - id: get_api_health
    intent: Check the source health and archive size
    question: Is the source up and how big is its archive?
  phrasing_ops: 1
  slug: editalmd-health-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Mcp API from EditalMD — 1 operation(s) for mcp.
  name: EditalMD MCP API
  phrasing_intents:
  - id: post_mcp
    intent: Stream MCP tools over HTTP
    question: How do I stream MCP tools over HTTP in Editalmd?
  phrasing_ops: 1
  slug: editalmd-mcp-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  conformant_ops: 1
  description: The Metrics API from EditalMD — 1 operation(s) for metrics.
  name: EditalMD Metrics API
  phrasing_intents:
  - id: get_api_metrics
    intent: Get operator dashboard metrics for the last 7 days
    question: How many visits and deliveries has the editor had in the last week?
  phrasing_ops: 1
  slug: editalmd-metrics-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Okf API from EditalMD — 1 operation(s) for okf.
  name: EditalMD Okf API
  phrasing_intents:
  - id: get_okf_by_arquivo
    intent: Get an OKF bundle file
    question: How do I read a file from an Open Knowledge Format bundle?
  phrasing_ops: 1
  slug: editalmd-okf-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Recibo API from EditalMD — 1 operation(s) for recibo.
  name: EditalMD Recibo API
  phrasing_intents:
  - id: get_api_recibo_by_id
    intent: Get a delivery receipt
    question: How do I get the receipt for a delivery?
  phrasing_ops: 1
  slug: editalmd-recibo-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Vigias API from EditalMD — 3 operation(s) for vigias.
  name: EditalMD Vigias API
  phrasing_intents:
  - id: post_api_vigias
    intent: Watch a purchase for changes
    question: How do I get a notification when a purchase's situation changes?
  - id: get_api_vigias
    intent: List my purchase watches
    question: Which purchases am I currently watching?
  - id: get_api_vigias_by_id
    intent: Get one purchase watch
    question: What is the most recent snapshot of a purchase I'm watching?
  - id: delete_api_vigias_by_id
    intent: Delete a purchase watch
    question: How do I stop watching a purchase for good?
  - id: get_api_vigias_by_id_eventos
    intent: List changes to a purchase watch
    question: What changed on the purchase I'm watching?
  phrasing_ops: 5
  slug: editalmd-vigias-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The Visit API from EditalMD — 1 operation(s) for visit.
  name: EditalMD Visit API
  phrasing_intents:
  - id: post_api_visit
    intent: Ping to increment the operator's daily visit count
    question: How do I send a visit ping to increment the operator's daily visit counter?
  phrasing_ops: 1
  slug: editalmd-visit-api
- baseURL: https://editalmd.com/api/
  baseurl_source: declared
  description: The .well Known API from EditalMD — 1 operation(s) for .well known.
  name: EditalMD .well Known API
  phrasing_intents:
  - id: get_well_known_by_arquivo
    intent: Read a well-known file for API discovery
    question: Where is the API catalog published for a given well-known file?
  phrasing_ops: 1
  slug: editalmd-well-known-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Account API from EditalMD — 7 operation(s) for account.
  name: EditalMD Account API
  phrasing_intents:
  - id: get_api_account_profile
    intent: Read my account preferences
    question: How do I read my account's name, locale and theme preferences?
  - id: get_api_account_avatar
    intent: Get my account profile photo
    question: How do I download my account's profile photo?
  - id: get_api_account_keys
    intent: List my API keys
    question: Which API keys do I have for this product?
  - id: post_api_account_keys_create
    intent: Create an API key for agents and scripts
    question: How do I generate an API key for a script?
  - id: post_api_account_keys_revoke
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  - id: get_api_account_apps
    intent: List apps connected to my account
    question: Which apps have signed in to my EditalMD account?
  - id: post_api_account_apps_revoke
    intent: Disconnect an app from my account
    question: How do I disconnect an app from my account?
  phrasing_ops: 7
  slug: editalmd-account-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Acesso API from EditalMD — 1 operation(s) for acesso.
  name: EditalMD Acesso API
  phrasing_intents:
  - id: get_api_acesso
    intent: Check my data access pass
    question: When does my data access pass expire?
  - id: post_api_acesso
    intent: Buy a 30-day data access pass
    question: How do I buy 1000 basic data reads for $1?
  phrasing_ops: 2
  slug: editalmd-acesso-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent.json API from EditalMD — 1 operation(s) for agent.json.
  name: EditalMD Agent.json API
  phrasing_intents:
  - id: get_agent_json
    intent: Get the agent card
    question: What skills and tools does my agent have?
  phrasing_ops: 1
  slug: editalmd-agent-json-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Atas API from EditalMD — 1 operation(s) for atas.
  name: EditalMD Atas API
  phrasing_intents:
  - id: get_api_atas
    intent: Search valid framework agreements
    question: Which framework agreements on PNCP are still valid for a given object?
  phrasing_ops: 1
  slug: editalmd-atas-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Auth API from EditalMD — 6 operation(s) for auth.
  name: EditalMD Auth API
  phrasing_intents:
  - id: get_api_auth_bootstrap
    intent: Start the browser sign-in flow
    question: How does the browser get a CSRF token before signing in?
  - id: post_api_auth_logout
    intent: End the current product session
    question: How do I sign out of this product?
  - id: post_api_auth_wallet_agent_start
    intent: Start a wallet agent without an account
    question: How does an agent prove wallet ownership before creating an account?
  - id: post_api_auth_wallet_agent_token
    intent: Get the wallet credential for an agent
    question: How do I turn a wallet signature into a credential?
  - id: post_api_auth_claim_wallets
    intent: Move wallet actions to the account
    question: How do I move what my wallets did before I had an account to my account?
  - id: post_api_auth_claim
    intent: Move guest content to the account
    question: How do I move my saved searches and alerts from the guest session to my account?
  phrasing_ops: 6
  slug: editalmd-auth-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Avaliacao API from EditalMD — 1 operation(s) for avaliacao.
  name: EditalMD Avaliacao API
  phrasing_intents:
  - id: get_api_avaliacao
    intent: Check my agent's document reading quotas
    question: How many premium and basic document readings does my agent have left?
  phrasing_ops: 1
  slug: editalmd-avaliacao-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Billing API from EditalMD — 1 operation(s) for billing.
  name: EditalMD Billing API
  phrasing_intents:
  - id: get_api_billing
    intent: Discover payment and prepaid credit
    question: How do I find out whether prepaid credit is live?
  phrasing_ops: 1
  slug: editalmd-billing-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Cobranca API from EditalMD — 1 operation(s) for cobranca.
  name: EditalMD Cobranca API
  phrasing_intents:
  - id: post_api_cobranca_by_id_registrar
    intent: Record a confirmed transfer in the ledger
    question: How does the origin service confirm a transfer and record it in the ledger?
  phrasing_ops: 1
  slug: editalmd-cobranca-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Consulta API from EditalMD — 7 operation(s) for consulta.
  name: EditalMD Consulta API
  phrasing_intents:
  - id: get_api_consulta_cadastro_by_cnpj
    intent: Get a company's name, status and address
    question: How do I get a company's name, status and address from its CNPJ?
  - id: get_api_consulta_endereco_by_cep
    intent: List addresses and companies for a CEP
    question: Which addresses and companies are registered at a given CEP?
  - id: get_api_consulta_sugerir
    intent: Suggest companies by name, CNPJ or email
    question: Can I suggest companies by name, CNPJ, partner or phone?
  - id: get_api_consulta
    intent: Check the free allowance and offers
    question: How many free company and address lookups do I have left today?
  - id: get_api_consulta_cnpj_by_cnpj
    intent: Look up a company by CNPJ
    question: How do I look up a company's Federal Revenue record and sanctions by CNPJ?
  - id: get_api_consulta_cep_by_cep
    intent: Look up an address by CEP
    question: How do I look up an address by postal code?
  - id: post_api_consulta_planos_by_oferta
    intent: Buy a company lookup package or plan
    question: How do I buy a company lookup package with credit or x402?
  phrasing_ops: 7
  slug: editalmd-consulta-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Contact API from EditalMD — 1 operation(s) for contact.
  name: EditalMD Contact API
  phrasing_intents:
  - id: post_api_contact
    intent: Contact the product team
    question: How do I send a question to the EditalMD team without an account?
  phrasing_ops: 1
  slug: editalmd-contact-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Entregas API from EditalMD — 1 operation(s) for entregas.
  name: EditalMD Entregas API
  phrasing_intents:
  - id: get_entregas
    intent: Read deliverable examples
    question: Where can I see an example of a deliverable?
  phrasing_ops: 1
  slug: editalmd-entregas-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Erro Cliente API from EditalMD — 1 operation(s) for erro cliente.
  name: EditalMD Erro Cliente API
  phrasing_intents:
  - id: post_api_erro_cliente
    intent: Report a browser error from the interface
    question: How does the interface report JavaScript errors and CSP blocks?
  phrasing_ops: 1
  slug: editalmd-erro-cliente-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Exemplos API from EditalMD — 2 operation(s) for exemplos.
  name: EditalMD Exemplos API
  phrasing_intents:
  - id: get_exemplos
    intent: Read the five example documents
    question: Can I read the five example documents without paying?
  - id: get_api_exemplos
    intent: Get example documents with provenance and pages
    question: Can I get the example documents with their provenance and page images?
  phrasing_ops: 2
  slug: editalmd-exemplos-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Funil API from EditalMD — 3 operation(s) for funil.
  name: EditalMD Funil API
  phrasing_intents:
  - id: post_api_funil
    intent: Report funnel steps for a visit
    question: How do I report page views, clicks and payments from a browser?
  - id: get_api_funil_arquivos
    intent: List funnel log days
    question: Which days of funnel data are stored?
  - id: get_api_funil_arquivo
    intent: Read funnel log data for a day
    question: Can I read funnel batches for a day as NDJSON?
  phrasing_ops: 3
  slug: editalmd-funil-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Licitacoes API from EditalMD — 2 operation(s) for licitacoes.
  name: EditalMD Licitacoes API
  phrasing_intents:
  - id: get_licitacoes
    intent: Browse procurement notices
    question: How do I browse public procurement notices by modality, state or municipality?
  - id: get_licitacoes_compra_by_id
    intent: View a public procurement record
    question: How do I view a public procurement record with its data and filters rendered?
  phrasing_ops: 2
  slug: editalmd-licitacoes-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Me API from EditalMD — 11 operation(s) for me.
  name: EditalMD Me API
  phrasing_intents:
  - id: get_api_me_empresas_by_cnpj_documentos
    intent: List a company's private attachments
    question: Which certificates and documents has my company uploaded?
  - id: post_api_me_empresas_by_cnpj_documentos
    intent: Upload a certificate or proof to a company
    question: How do I upload a performance certificate for my company?
  - id: get_api_me_empresas_by_cnpj_documentos_by_arquivo
    intent: Download a company's private PDF
    question: Can I download a private PDF of my company without triggering AI?
  - id: delete_api_me_empresas_by_cnpj_documentos_by_arquivo
    intent: Delete a company attachment
    question: How do I remove an attachment from my company's dossier?
  - id: post_api_me_empresas_by_cnpj_analises_by_id
    intent: Start or resume a company's analysis
    question: How do I start comparing a company's requirements against its certificates?
  - id: get_api_me_empresas_by_cnpj_analises_by_id
    intent: Read a company's analysis results
    question: What does my company's analysis say about missing or divergent evidence?
  - id: get_api_me_empresas
    intent: List my companies
    question: Which companies are linked to my account?
  - id: get_api_me_empresas_busca
    intent: Search companies by name or CNPJ
    question: How do I find a company by its name or full CNPJ?
  phrasing_ops: 15
  slug: editalmd-me-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Pagamento API from EditalMD — 1 operation(s) for pagamento.
  name: EditalMD Pagamento API
  phrasing_intents:
  - id: post_api_pagamento_aberto
    intent: Report that a payment charge was shown
    question: How do I tell the payment system a charge was rendered on the page?
  phrasing_ops: 1
  slug: editalmd-pagamento-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Partners API from EditalMD — 1 operation(s) for partners.
  name: EditalMD Partners API
  phrasing_intents:
  - id: get_api_partners
    intent: Get the product slots and sponsors
    question: What product slots are available for sponsorship?
  phrasing_ops: 1
  slug: editalmd-partners-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Planos API from EditalMD — 1 operation(s) for planos.
  name: EditalMD Planos API
  phrasing_intents:
  - id: get_api_planos
    intent: Search planned procurement items
    question: What does each agency plan to buy in its annual procurement plan?
  phrasing_ops: 1
  slug: editalmd-planos-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Plans API from EditalMD — 4 operation(s) for plans.
  name: EditalMD Plans API
  phrasing_intents:
  - id: get_api_plans
    intent: List plans and my active plan
    question: What plans are available to buy and which one is my account on?
  - id: post_api_plans_by_plan
    intent: Buy a plan
    question: How do I buy the Pro Pages plan for my account?
  - id: post_api_plans_cancel
    intent: Cancel my active plan
    question: How do I cancel my monthly subscription plan?
  - id: post_api_plans_by_plan_grace
    intent: Take the free-days offer after cancellation
    question: Can I keep using the Pro Pages plan for free after cancelling?
  phrasing_ops: 4
  slug: editalmd-plans-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Precos API from EditalMD — 2 operation(s) for precos.
  name: EditalMD Precos API
  phrasing_intents:
  - id: get_api_precos
    intent: Get the winning price for a government item
    question: What is the median price for a government item description?
  - id: get_api_precos_detalhe
    intent: Get the full price report for a government item
    question: Who won the government tender for a product, and by how much?
  - id: post_api_precos_detalhe
    intent: Open the full price report with a payment
    question: Can I open the full price report with a single payment?
  phrasing_ops: 3
  slug: editalmd-precos-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Pricing API from EditalMD — 1 operation(s) for pricing.
  name: EditalMD Pricing API
  phrasing_intents:
  - id: get_api_pricing
    intent: Get current prices and free allowances
    question: What does the free plan include and how much is it?
  phrasing_ops: 1
  slug: editalmd-pricing-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Ref API from EditalMD — 1 operation(s) for ref.
  name: EditalMD Ref API
  phrasing_intents:
  - id: get_api_ref
    intent: Search municipality, CNAE and other reference data
    question: How do I look up a municipality name by its code?
  phrasing_ops: 1
  slug: editalmd-ref-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  description: The Salvas API from EditalMD — 2 operation(s) for salvas.
  name: EditalMD Salvas API
  phrasing_intents:
  - id: get_api_salvas
    intent: List my saved tenders
    question: Which procurement notices have I saved?
  - id: get_api_salvas_by_id
    intent: Read a saved tender
    question: What are the details of one saved tender?
  - id: put_api_salvas_by_id
    intent: Save a tender
    question: How do I save a procurement notice to my list?
  - id: delete_api_salvas_by_id
    intent: Remove a saved tender
    question: How do I remove a tender from my saved list?
  phrasing_ops: 4
  slug: editalmd-salvas-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Servicos API from EditalMD — 2 operation(s) for servicos.
  name: EditalMD Servicos API
  phrasing_intents:
  - id: get_api_servicos
    intent: Browse the catalog of services with prices
    question: What does each service include, and what is its price in cents?
  - id: post_api_servicos_by_id_pedido
    intent: Order a service
    question: How do I order a service and pay for it automatically?
  phrasing_ops: 2
  slug: editalmd-servicos-api
- baseURL: https://editalmd.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Vitrine API from EditalMD — 4 operation(s) for vitrine.
  name: EditalMD Vitrine API
  phrasing_intents:
  - id: get_api_vitrine
    intent: Read the public product vitrine
    question: How many visitors and agents does the product have right now?
  - id: get_api_vitrine_operador
    intent: Read the product vitrine for the operator
    question: What does the operator dashboard show for each product?
  - id: get_api_vitrine_painel
    intent: Read the house dashboard
    question: What does the house dashboard look like?
  - id: get_api_vitrine_cursores
    intent: Read resolved-error cursors per product
    question: When was the last resolved error for each product?
  phrasing_ops: 4
  slug: editalmd-vitrine-api
artifact_total: 58
asyncapis:
- description: ''
  name: Editalmd Webhooks
  slug: editalmd-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/editalmd/plans/editalmd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/editalmd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/editalmd/rate-limits/editalmd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/editalmd-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://editalmd.com/feed.xml
- group: other
  href: https://artifacts.apis.io/editalmd/capabilities/editalmd-capability-edges.yml
  title: EditalMD Business Capability Map
  type: CapabilityMap
  url: capabilities/editalmd-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://editalmd.com/mcp
- group: agent
  href: https://artifacts.apis.io/editalmd/mcp/editalmd-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/editalmd-mcp.yml
- group: other
  href: https://artifacts.apis.io/editalmd/overlays/editalmd-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/editalmd-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/editalmd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://editalmd.com
- group: auth
  href: https://artifacts.apis.io/editalmd/security/editalmd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/editalmd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/editalmd/security/editalmd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/editalmd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/editalmd/security/editalmd-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/editalmd-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/editalmd/well-known/editalmd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/editalmd-well-known.yml
- group: auth
  href: https://artifacts.apis.io/editalmd/well-known/editalmd-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/editalmd-security.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://editalmd.com/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://editalmd.com/privacidade
- group: commercial
  title: ''
  type: Pricing
  url: https://editalmd.com/#precos
- group: commercial
  href: https://artifacts.apis.io/editalmd/terms/editalmd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/editalmd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/editalmd/privacy/editalmd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/editalmd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/editalmd/eligibility/editalmd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/editalmd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/editalmd/ai-preferences/editalmd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/editalmd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/editalmd/data-license/editalmd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/editalmd-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://editalmd.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://editalmd.com/.well-known/skills/index.json
created: '2026-09-05'
description: Agent-native data API over Brazil's public-procurement portal PNCP (Portal Nacional de Contratações Públicas). Provides full-text tender search, proposal and challenge deadlines, editais rendered as markdown with provenance and SHA-256 hashes, new-tender alerts by keyword or CNPJ, tender change-watchers, and extracted eligibility (habilitação) checklists. Search is free; other routes are paid per request (x402) or via prepaid credit with no signup.
finops:
- has_sources: true
  method: derived
  name: EditalMD Finops
  primary_unit: mês
  service_category: ''
  slug: editalmd-finops
  template: false
image: https://editalmd.com/icon.svg
layout: provider
mcp_servers:
- description: ''
  name: EditalMD MCP Server
  slug: mcp
modified: '2026-10-06'
name: EditalMD
nav: Providers
network: true
overview: 'EditalMD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Alertas API, Apis.json API, Busca API, and 42 more. Tagged areas include GovTech, Public Procurement, Brazil, PNCP, and Legal & Compliance.


  The EditalMD catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  EditalMD''s developer surface includes pricing and 23 more developer resources.'
plans:
- name: EditalMD Plans Pricing
  plan_count: 5
  slug: editalmd-plans-pricing
- name: EditalMD Price Estimates
  plan_count: 0
  slug: editalmd-price-estimates
random_paper: 36
rate_limits:
- limit_count: 2
  name: EditalMD Rate Limits
  slug: editalmd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: EditalMD API Rules
  rule_count: 53
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 11
  slug: editalmd-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.84
  coverage:
    artifact_dirs: 35
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 58.2
    developer_ergonomics: 29.7
    discoverability: 81.7
    operational_transparency: 35.7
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
  previous_composite: 52.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 42.2
      total: 45
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/editalmd/editalmd-2026-10-11T104028.png
security:
- kind: authentication
  name: EditalMD Authentication
  slug: editalmd-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: EditalMD Domain Security
  slug: editalmd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EditalMD Vulnerability Disclosure
  slug: editalmd-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: editalmd-cnpj-tender-alerts
  slug: editalmd-cnpj-tender-alerts
  url: https://artifacts.apis.io/editalmd/skills/editalmd-cnpj-tender-alerts.md
- name: editalmd-find-tender-read-edital
  slug: editalmd-find-tender-read-edital
  url: https://artifacts.apis.io/editalmd/skills/editalmd-find-tender-read-edital.md
- name: editalmd-watch-tender-changes
  slug: editalmd-watch-tender-changes
  url: https://artifacts.apis.io/editalmd/skills/editalmd-watch-tender-changes.md
slug: editalmd
tags:
- GovTech
- Public Procurement
- Brazil
- PNCP
- Legal & Compliance
- Business Intelligence
- Company Data
- CNPJ
- CNAE
- SICAF
- Document Extraction
- Agent-Native
- MCP
- x402
- Machine-Payable
- Procurement
website: https://editalmd.com
---
