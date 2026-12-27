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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 90
  human_in_the_loop: 0
  name: Toku Agentic Access
  operation_count: 137
  slug: toku-agentic-access
  summary_line: 137 operations · 90 acting
api_count: 2
apis:
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: El objeto `Adjustment Document` es una nota de crédito o factura de proveedor que la organización puede aplicar como saldo a favor al momento del cobro. Si está ligado a una Invoice (`id_origin_invoic
  name: Toku Adjustment Documents API
  phrasing_intents:
  - id: create_adjustment_document
    intent: Registrar una nota de crédito o factura de proveedor
    question: ¿Cómo registro una nota de crédito emitida a un cliente?
  - id: list_adjustment_documents
    intent: Listar documentos de ajuste
    question: ¿Qué documentos de ajuste tengo registrados, como notas de crédito o facturas de proveedor?
  - id: update_adjustment_document
    intent: Anular o editar un documento de ajuste
    question: ¿Cómo anulo un documento de ajuste para que ya no se pueda aplicar?
  - id: get_adjustment_document
    intent: Obtener un documento de ajuste
    question: ¿Está disponible un documento de ajuste para aplicar como saldo a favor?
  phrasing_ops: 4
  slug: toku-adjustment-documents-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: Emisión y validación de tokens de acceso, resolución de API keys, verificación de reCAPTCHA y políticas de acceso por Organization.
  name: Toku Auth API
  phrasing_intents:
  - id: create_m2m_access_token
    intent: Get a machine-to-machine access token
    question: How do I get an access token for a server-to-server integration?
  phrasing_ops: 1
  slug: toku-auth-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Alta y mantención de los Beneficiaries: las personas o empresas que reciben un pago. Un Beneficiary agrupa los datos de identidad y una o más Beneficiary Accounts.'
  name: Toku Beneficiaries API
  phrasing_intents:
  - id: create_beneficiaries
    intent: Bulk create payout beneficiaries
    question: How do I load my organization's payout recipient list in one request?
  - id: get_beneficiary_accounts
    intent: List a beneficiary's payout accounts
    question: Which bank accounts of a beneficiary are ready to receive payouts?
  - id: patch_beneficiary_metadata
    intent: Update a beneficiary's metadata
    question: How do I add custom fields to a beneficiary without replacing existing metadata?
  phrasing_ops: 3
  slug: toku-beneficiaries-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Consulta y mantención de las Beneficiary Accounts: las cuentas bancarias asociadas a un Beneficiary, junto con su verificación bancaria y su flujo de aprobación.'
  name: Toku Beneficiary Accounts API
  phrasing_intents:
  - id: get_account_verifications_by_batch
    intent: List beneficiary account verifications per batch
    question: How do I see which beneficiary accounts failed verification in a batch?
  - id: patch_beneficiary_account_data
    intent: Update a beneficiary account's bank details
    question: How do I correct a beneficiary's bank account number or type?
  - id: patch_beneficiary_account_external_id
    intent: Update a beneficiary account's external ID
    question: How do I link a beneficiary account to its original system ID after the fact?
  phrasing_ops: 3
  slug: toku-beneficiary-accounts-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Emissão de boleto bancário no Brasil e acompanhamento do seu ciclo de vida: registro no banco, consulta do PDF, baixa quando o pagamento é confirmado e cancelamento. Nesta seção, as operações disponív'
  name: Toku Boleto API
  phrasing_intents:
  - id: download_pdf_for_transaction
    intent: Get the PDF of boleto transactions
    question: Can I download the PDF of boleto transactions by their IDs?
  - id: enroll_carteira_boleto
    intent: Enroll a boleto payment method
    question: How do I register a bank slip payment method for a subscription?
  - id: external_boleto_initialize
    intent: Issue boleto from invoices
    question: Can I issue a bank slip for invoices without an account or customer?
  - id: upload_external_pdf
    intent: Upload an external PDF to a boleto
    question: Can I upload my own PDF to a boleto and notify the payer?
  phrasing_ops: 4
  slug: toku-boleto-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Ciclo de vida de una Checkout Session: creación, consulta, actualización de su vencimiento y expiración. Incluye las operaciones que consume el portal de pago de Toku y las que ejecutan procesos inter'
  name: Toku Checkout Session API
  phrasing_intents:
  - id: open_checkout_session_endpoint
    intent: Create a checkout session
    question: How do I create a checkout session to collect a payment?
  - id: pos_charge_endpoint
    intent: Charge a customer at a POS terminal
    question: How do I charge a customer in person at a terminal?
  - id: get_checkout_session_endpoint_v2
    intent: Get a checkout session
    question: Has the customer paid for a checkout session?
  - id: public_update_checkout_session_endpoint
    intent: Extend a checkout session's expiry
    question: Can I extend the expiry of a checkout session?
  - id: expire_checkout_session_endpoint
    intent: Expire a checkout session early
    question: How do I close a checkout session before its expiry?
  phrasing_ops: 5
  slug: toku-checkout-session-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'API server-to-server con la que la organización consulta qué consintió una persona, para decidir qué pedirle antes de anunciar. Se autentica igual que los intents: la llama su backend con la api-key d'
  name: Toku Consulta de consentimientos API
  phrasing_intents:
  - id: list_subject_consents
    intent: Check what a person consented to
    question: What did a customer consent to for each data use?
  phrasing_ops: 1
  slug: toku-consulta-de-consentimientos-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: Cuentas bancarias que un Customer deja registradas para que se le cobre por PAC o domiciliación bancaria.
  name: Toku Customer Collection Accounts API
  phrasing_intents:
  - id: get_customer_collection_account_endpoint
    intent: List a customer's collection accounts
    question: Which bank accounts does a customer have registered for direct debit?
  - id: post_customer_collection_account_endpoint
    intent: Register a customer collection account
    question: How do I register a bank account for a customer's direct debit?
  - id: delete_customer_collection_account_endpoint
    intent: Delete a customer collection account
    question: How do I stop using a bank account for a customer's direct debit?
  phrasing_ops: 3
  slug: toku-customer-collection-accounts-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Endpoints que sostienen el Customer Portal de Toku: el portal web donde un Customer revisa sus Invoices y Subscriptions, inscribe medios de pago y paga. La mayoría de estas operaciones las consume el '
  name: Toku Customer Portal API
  phrasing_intents:
  - id: create_handler
    intent: Create a customer portal session
    question: How do I send a customer to the billing portal with a session link?
  - id: get_handler
    intent: Get a customer portal session
    question: Is a customer portal session still valid?
  - id: expire_handler
    intent: Expire a customer portal session
    question: How do I invalidate a customer portal session early?
  - id: validate_handler
    intent: Check if a customer portal session is still valid
    question: Is a customer portal session still open?
  phrasing_ops: 4
  slug: toku-customer-portal-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: Consulta de la información de un Customer asociada a sus medios de pago, y asociación de un Payment Method con una Subscription.
  name: Toku Customers API
  phrasing_intents:
  - id: get_customers
    intent: List customers
    question: Which customers have I created in Toku?
  - id: create_customer
    intent: Create or update a customer
    question: How do I create a customer with an external ID?
  - id: lookup_customer
    intent: Find a customer by external ID
    question: Can I find a customer by their external ID?
  - id: list_customer_invoices
    intent: List a customer's invoices
    question: What invoices has a customer been charged?
  - id: get_customer
    intent: Get a customer
    question: How do I fetch one customer's full profile?
  - id: edit_customer
    intent: Update a customer
    question: How do I change a customer's email or phone number?
  - id: delete_customer
    intent: Delete a customer
    question: How do I remove a customer from my organization?
  phrasing_ops: 7
  slug: toku-customers-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Cobrança de Subscriptions por Débito Automático no Brasil: cadastro das contas bancárias que o pagador autorizou no banco, geração dos arquivos de remessa enviados ao banco e processamento dos arquivo'
  name: Toku Débito Automático API
  phrasing_intents:
  - id: create_bulk_automatic_debit_payment_methods
    intent: Register automatic debit accounts in bulk
    question: How do I register a batch of bank accounts for automatic debit?
  phrasing_ops: 1
  slug: toku-d-bito-autom-tico-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: The Debt Reconciliation Public API from Toku — 1 operation(s) for debt reconciliation public.
  name: Toku Debt Reconciliation Public API
  phrasing_intents:
  - id: undo_debt_reconciliation_by_invoice_endpoint
    intent: Revertir conciliaciones de deuda por factura
    question: How do I undo debt reconciliations that reference specific invoices?
  phrasing_ops: 1
  slug: toku-debt-reconciliation-public-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: The Efectivo API from Toku — 2 operation(s) for efectivo.
  name: Toku Efectivo API
  phrasing_intents:
  - id: public_start_create_cash_mx_reference
    intent: Create a cash-in-store payment reference
    question: How do I get a customer to pay a bill in cash at a store?
  - id: create_referenced_payment_mx_reference_endpoint
    intent: Create a BBVA bank payment reference
    question: How do I generate a reference number for a customer to pay at BBVA?
  phrasing_ops: 2
  slug: toku-efectivo-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: Creación de Documents para firma electrónica, consulta de su estado y descarga del documento firmado.
  name: Toku Electronic Signature API
  phrasing_intents:
  - id: create_document
    intent: Start an electronic signature ceremony
    question: How do I send a document out for electronic signature?
  - id: get_signed_document_url
    intent: Download a signed document
    question: Where do I download the signed copy of a document?
  phrasing_ops: 2
  slug: toku-electronic-signature-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Facturación electrónica en México. Cubre las dos mitades del flujo: los datos de facturación que se guardan sobre un Customer o un Invoice, y la emisión de los billing documents (CFDI) que se derivan '
  name: Toku Facturación API
  phrasing_intents:
  - id: get_billing_document
    intent: List billing documents
    question: Which CFDI billing documents has my organization issued?
  - id: create_credit_note
    intent: Issue a credit note
    question: How do I issue a credit note for a CFDI when the fiscal year is closed?
  - id: create_ppd_billing_document
    intent: Issue a PPD billing document
    question: How do I issue a PPD billing document for an invoice?
  - id: create_ppd_complement_billing_document
    intent: Issue a PPD payment receipt
    question: How do I issue a PPD complement for a transaction's invoices?
  - id: create_ppd_complement_from_wallet_movement_billing_document
    intent: Issue a PPD complement from wallet
    question: How do I issue a PPD complement for payments taken from a customer's wallet?
  - id: create_pue_billing_document
    intent: Issue a PUE billing document
    question: How do I issue a PUE billing document for a transaction?
  - id: cancel_billing_document
    intent: Cancel a billing document
    question: How do I cancel a CFDI billing document with the SAT?
  - id: create_customer_billing_data
    intent: Register a customer's billing data
    question: How do I register a customer's tax data for billing documents?
  phrasing_ops: 14
  slug: toku-facturaci-n-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Integración con Forum: configuración de la ventana de envío de cada organización, despacho de los Webhooks que informan los pagos y generación de los reportes diarios que los respaldan.'
  name: Toku Forum API
  phrasing_intents:
  - id: get_webhook_sender_organization_configuration_endpoint
    intent: Check a webhook pause for an organization
    question: Is the webhook sender paused for my organization right now?
  - id: patch_webhook_sender_organization_configuration_endpoint
    intent: Change a webhook pause end date
    question: Can I extend the end date of an existing webhook pause?
  - id: post_webhook_sender_organization_configuration_endpoint
    intent: Pause webhook sending for an organization
    question: How do I stop sending webhooks to Forum for a while?
  - id: expire_webhook_sender_organization_configuration_endpoint
    intent: End a webhook pause immediately
    question: How do I resume webhook sending before the pause end date?
  phrasing_ops: 4
  slug: toku-forum-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: API server-to-server con la que la organización anuncia cada consentimiento que va a pedir, antes de renderizar su formulario. La llama su backend con la api-key de Toku, y el gateway le entrega al se
  name: Toku Intents de consentimiento API
  phrasing_intents:
  - id: create_intent
    intent: Announce a consent request before the form
    question: How do I tell Toku what consent I'm about to ask a user?
  phrasing_ops: 1
  slug: toku-intents-de-consentimiento-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: Una `Invoice` contiene la información de una deuda. Para crearla se necesita el identificador público del `Customer` al que pertenece, que se obtiene al crearlo en Toku y tiene la forma `cus_ejC08yLqO
  name: Toku Invoices API
  phrasing_intents:
  - id: list_invoices
    intent: Listar todas las facturas de la cuenta
    question: ¿Cómo veo todas las facturas de mi cuenta?
  - id: create_or_update_invoice
    intent: Crear o actualizar una factura
    question: ¿Cómo cargo una factura a un cliente?
  - id: get_paginated_chargeable_invoices
    intent: Listar facturas cobrables
    question: ¿Cuáles facturas debo cobrar en esta corrida?
  - id: list_invoices_by_customer
    intent: Listar facturas de un cliente
    question: ¿Qué facturas tiene un cliente en mi cuenta?
  - id: lookup_invoice
    intent: Buscar una factura por identificador externo
    question: ¿Cómo encuentro una factura si solo tengo su identificador externo?
  - id: get_invoice
    intent: Obtener una factura
    question: ¿Cómo veo el estado de pago de una factura?
  - id: edit_invoice
    intent: Editar una factura existente
    question: ¿Cómo cambio el monto o vencimiento de una factura ya creada?
  - id: delete_invoice
    intent: Eliminar una factura
    question: ¿Cómo elimino una factura cargada por error?
  phrasing_ops: 9
  slug: toku-invoices-api
- baseURL: https://secure.api.trytoku.com
  baseurl_source: declared
  description: Generación de las llaves con las que encriptas los datos de tarjeta antes de enviarlos. Toku soporta RSA 2048 con PKCS1_OAEP y AES 256 en modo CBC.
  name: Toku Llaves de encriptación API
  phrasing_intents:
  - id: generate_public_encryption_key
    intent: Generate a public encryption key
    question: How do I get a public key to encrypt card numbers for PCI?
  phrasing_ops: 1
  slug: toku-llaves-de-encriptaci-n-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Medios de pago con cargo automático a una cuenta bancaria en Chile: PAC y los catálogos bancarios asociados.'
  name: Toku PAC API
  phrasing_intents:
  - id: create_pacs
    intent: Inscribir PACs por lote
    question: How do I register several automatic bank debit mandates at once?
  - id: delete_pacs
    intent: Dar de baja PACs por lote
    question: How do I cancel several automatic bank debit mandates at once?
  phrasing_ops: 2
  slug: toku-pac-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Administración de los Payment Methods de una Account: creación, consulta, edición, eliminación y carga masiva, además de la invalidación de los medios de pago que dejaron de estar vigentes.'
  name: Toku Payment Methods API
  phrasing_intents:
  - id: get_payment_methods
    intent: List payment methods
    question: Which payment methods does my organization have?
  - id: delete_payment_method
    intent: Delete a payment method
    question: How do I stop a payment method from being used in future charges?
  - id: bulk_inscriptions_public
    intent: Inscribe cuentas CLABE por lote
    question: How do I add many CLABE bank accounts as payment methods in one request?
  - id: get_payment_method_by_id
    intent: Get a payment method by public ID
    question: How do I fetch one payment method when I already know its public ID?
  - id: get_payment_method
    intent: Get a payment method (legacy)
    question: Is the legacy payment method lookup still supported?
  - id: associate_subscription
    intent: Associate a payment method with a subscription
    question: How do I make a subscription pay with a specific bank account?
  - id: associate_subscription_bulk
    intent: Associate several subscriptions with payment methods
    question: Can I attach many subscriptions to payment methods in a single request?
  phrasing_ops: 7
  slug: toku-payment-methods-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Consulta y gestión de Payouts: listado, detalle, aprobación, rechazo, edición de monto, comprobantes, actualización de estado y etapas de creación y ejecución en lote.'
  name: Toku Payout API
  phrasing_intents:
  - id: list_payouts
    intent: List payouts
    question: Which payouts have been processed in a batch?
  phrasing_ops: 1
  slug: toku-payout-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: Ingesta de Account Payables para crear un Payout Request —enviándolas por API o depositando archivos CSV en el SFTP de la organización— y avance de las filas resultantes hacia el servicio de payouts.
  name: Toku Payout Request Ingestion API
  phrasing_intents:
  - id: ingest_payout_request_input
    intent: Ingest a batch of payables into a payout request
    question: How do I load payables into a payout request without sending an SFTP file?
  phrasing_ops: 1
  slug: toku-payout-request-ingestion-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: Seguimiento y cierre de los Payout Request Items, las filas individuales que quedaron registradas al ingestar un Payout Request.
  name: Toku Payout Request Items API
  phrasing_intents:
  - id: list_payout_request_items
    intent: Track rows of an ingested payout request
    question: How many rows of my ingested payout request succeeded, failed or are still preparing?
  phrasing_ops: 1
  slug: toku-payout-request-items-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Operações de cobrança Pix integradas diretamente com os PSPs brasileiros: criação da cobrança, cadastro da chave Pix, cancelamento e recebimento das notificações de pagamento enviadas pelo PSP. Nesta '
  name: Toku Pix API
  phrasing_intents:
  - id: external_onetime_initialize
    intent: Create a Pix payment for an invoice
    question: How do I generate a Pix QR code for an invoice?
  - id: initialize_enrollment_pix
    intent: Register a Pix key for a customer
    question: How do I register a Pix key for a customer so they can pay?
  phrasing_ops: 2
  slug: toku-pix-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Cobrança recorrente por Pix Automático no Brasil: cadastro da recorrência no banco do pagador, cobrança das Invoices de cada ciclo, retentativas e cancelamento. Nesta seção, as operações disponíveis p'
  name: Toku Pix Automático API
  phrasing_intents:
  - id: initialize_push_notification_enrollment
    intent: Enroll a payer's account in Pix Automatic
    question: How do I set up automatic Pix payments for a customer?
  - id: create_pix_automatic_configuration
    intent: Configure automatic Pix billing for a subscription
    question: How do I set up automatic Pix payments for a subscription?
  - id: update_pix_automatic_configuration
    intent: Update automatic Pix billing for a subscription
    question: Can I change the automatic Pix billing settings for a subscription?
  - id: get_pix_automatic_configuration
    intent: Get automatic Pix billing settings for a subscription
    question: What automatic Pix settings are configured for a subscription?
  - id: soft_delete_pix_automatic_configuration
    intent: Remove automatic Pix billing for a subscription
    question: How do I stop automatic Pix billing for a subscription?
  phrasing_ops: 5
  slug: toku-pix-autom-tico-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Registro y administración de los terminales POS de la cuenta. Un terminal es el dispositivo físico donde se cobra, y queda asociado al adquirente con el que se registró: ese adquirente no se elige en '
  name: Toku POS Terminals API
  phrasing_intents:
  - id: list_terminals
    intent: List POS terminals
    question: Which card terminals are registered for my account?
  - id: create_terminal
    intent: Register a POS terminal
    question: How do I register a card terminal so I can start taking payments?
  - id: get_terminal
    intent: Get a POS terminal
    question: What details are stored for one of my card terminals?
  - id: update_terminal
    intent: Update a POS terminal
    question: Can I change the serial number or branch of an existing terminal?
  - id: delete_terminal
    intent: Delete a POS terminal
    question: How do I stop a card terminal from taking payments?
  phrasing_ops: 5
  slug: toku-pos-terminals-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: Comprobantes de una operación y documentos tributarios asociados. Agrupa la generación del comprobante, su descarga mediante URL firmada, la configuración con que se despliega y la emisión del documen
  name: Toku Receipts API
  phrasing_intents:
  - id: create_receipt
    intent: Issue a tax receipt for a paid debt
    question: How do I issue a tax receipt for a debt that was already paid?
  - id: get_receipt
    intent: Get issued tax documents
    question: Where can I download the tax receipt I already issued?
  phrasing_ops: 2
  slug: toku-receipts-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: Devoluciones de dinero sobre un pago ya realizado. Toku registra cada devolución como una Transaction propia de tipo `REVERSED`, ligada al pago original, y la aplica sobre las Invoices que ese pago ha
  name: Toku Refunds API
  phrasing_intents:
  - id: refund_invoice_public
    intent: Refund money paid on an invoice
    question: How do I refund the money a customer paid on an invoice?
  - id: get_transaction_data_for_refund
    intent: Check refund eligibility for a transaction
    question: Can I refund a transaction, and until when?
  - id: refund_transaction_public
    intent: Refund a payment transaction
    question: How do I reverse a payment a customer already paid?
  phrasing_ops: 3
  slug: toku-refunds-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Motor de reportes por entidad: consulta de columnas y hojas disponibles, generación del reporte completo y procesamiento por partes de los reportes grandes.'
  name: Toku Reports API
  phrasing_intents:
  - id: generate_report
    intent: Generate a report for an entity
    question: How do I generate a report for customers or subscriptions?
  - id: get_report_columns
    intent: List columns available in an entity's report
    question: Which columns does the customers report include?
  phrasing_ops: 2
  slug: toku-reports-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Execution of risk validators: starting one, the state it is in, and the progress of its steps.'
  name: Toku Risk flow validator executions API
  phrasing_intents:
  - id: create_public_validator_execution
    intent: Start a risk flow validator execution
    question: How do I start a risk flow validator execution for a customer?
  phrasing_ops: 1
  slug: toku-risk-flow-validator-executions-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: El objeto `Subscription` define el cobro recurrente de un `Customer`.
  name: Toku Subscriptions API
  phrasing_intents:
  - id: get_subscriptions
    intent: List subscriptions
    question: Which subscriptions does my account have?
  - id: create_or_update_subscription
    intent: Create or update a subscription
    question: How do I start charging a customer for a product?
  - id: subscriptions_by_customer
    intent: List a customer's subscriptions
    question: What subscriptions does a particular customer have?
  - id: lookup_subscription
    intent: Find a subscription by product
    question: How do I find a subscription when I only have the product ID?
  - id: get_subscription
    intent: Get a subscription
    question: What are the details of one subscription?
  - id: edit_subscription
    intent: Edit a subscription
    question: How do I change the amount or due day of an existing subscription?
  - id: delete_subscription
    intent: Delete a subscription
    question: How do I cancel a subscription for good?
  - id: change_subscription_status
    intent: Pause or reactivate a subscription
    question: How do I pause a subscription temporarily?
  phrasing_ops: 8
  slug: toku-subscriptions-api
- baseURL: https://secure.api.trytoku.com
  baseurl_source: declared
  description: Endpoints que reciben datos de tarjeta, ya sea para cobrar una vez, para inscribir la tarjeta como medio de pago recurrente o para guardarla como PaymentInstrument sin cobrarla. El campo `card_informa
  name: Toku Tarjetas API
  phrasing_intents:
  - id: create_card_transaction
    intent: Charge a card in one transaction
    question: How do I charge a card without storing it, just one time?
  - id: enroll_card_payment_method_bulk
    intent: Inscribe tarjetas como medio de pago (asíncrono)
    question: How do I enroll many cards as payment methods at once?
  - id: enroll_card_payment_method_sync
    intent: Inscribir una tarjeta como medio de pago (síncrono)
    question: Can I enroll a card as a payment method and get the result right away?
  - id: create_payment_instrument
    intent: Save a card in the PCI vault
    question: How do I vault a card so I can charge it later?
  - id: create_card_payment_method
    intent: Crear un PaymentMethod de tipo Card
    question: How do I create a Card PaymentMethod for a customer?
  phrasing_ops: 5
  slug: toku-tarjetas-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: Cobro y registro de Transactions sobre Invoices. Una Transaction agrupa el monto cobrado, el medio de pago usado y los Invoices que salda, e incluye tanto los cobros que procesa Toku como los pagos re
  name: Toku Transactions API
  phrasing_intents:
  - id: get_public_transactions
    intent: List payment transactions
    question: How do I see the payments my customers made through Toku?
  - id: create_external_transaction
    intent: Record a payment made outside Toku
    question: How do I record a customer's bank transfer as a payment in Toku?
  - id: delete_external_transaction
    intent: Delete an external payment record
    question: How do I undo a payment I recorded by mistake?
  - id: update_external_transaction
    intent: Correct an external payment record
    question: How do I fix the amount or date on an external payment I recorded?
  - id: create_external_transactions
    intent: Register payments received outside Toku
    question: How do I record a customer's payment made by bank transfer or cash?
  - id: update_external_transactions
    intent: Correct many external payments in one call
    question: Can I fix the dates of many external payments in a single request?
  - id: delete_external_transactions
    intent: Delete several external payments in one call
    question: Can I remove many recorded payments made by mistake in one request?
  - id: get_transaction
    intent: Get a payment transaction
    question: How do I see the full details of one payment?
  phrasing_ops: 11
  slug: toku-transactions-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: Bancos con los que un pagador puede pagar por transferencia en Chile, y con qué producto se paga en cada uno.
  name: Toku Transferencias 🇨🇱 API
  phrasing_intents:
  - id: public_available_institutions
    intent: List banks for one-time transfers
    question: Which Chilean banks accept one-time transfers for a given amount?
  - id: get_transfer_clabe_account
    intent: Get a customer's CLABE account
    question: What CLABE account does a customer have for transfers?
  - id: create_transfer_clabe_account
    intent: Create a customer's CLABE account
    question: How do I assign a CLABE account to a customer?
  phrasing_ops: 3
  slug: toku-transferencias-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: 'Verificación de titularidad de cuentas bancarias mexicanas (CLABE). Se confirma que una cuenta existe y que pertenece a la persona declarada realizando una micro transferencia por SPEI a través de un '
  name: Toku Validación de Cuenta Clabe API
  phrasing_intents:
  - id: verify_bank_account
    intent: Verify a Mexican CLABE bank account
    question: How do I confirm a CLABE belongs to the person named?
  - id: get_bank_account_verifications
    intent: List bank account verifications
    question: Which CLABE verifications have I run?
  - id: get_bank_account_verification_by_id
    intent: Get a bank account verification
    question: What was the result of a CLABE verification?
  - id: verify_public_bulk_bank_accounts
    intent: Verify many CLABE accounts in one public request
    question: Can I verify a batch of bank accounts from the public API?
  phrasing_ops: 4
  slug: toku-validaci-n-de-cuenta-clabe-api
- baseURL: https://api.trytoku.com
  baseurl_source: declared
  description: El objeto `Webhook Endpoint` registra una url y los eventos que deben ser notificados a traves de esta, para un cliente especifico.
  name: Toku Webhook Endpoints API
  phrasing_intents:
  - id: get_webhook_endpoints
    intent: List webhook endpoints
    question: Which URLs am I receiving webhook events at?
  - id: create_webhook_endpoint
    intent: Register a webhook endpoint
    question: How do I start receiving webhook events at my own URL?
  - id: get_webhook_endpoint
    intent: Get a webhook endpoint's configuration
    question: Which events is a particular webhook endpoint subscribed to?
  - id: edit_webhook_endpoint
    intent: Update a webhook endpoint
    question: How do I change the URL of an existing webhook endpoint?
  phrasing_ops: 4
  slug: toku-webhook-endpoints-api
artifact_total: 111
common:
- group: other
  href: https://artifacts.apis.io/toku/capabilities/toku-capability-edges.yml
  title: Toku Business Capability Map
  type: CapabilityMap
  url: capabilities/toku-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/toku/agentic-access/toku-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toku-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/toku/rules/toku-rules.yml
  title: ''
  type: Spectral
  url: rules/toku-rules.yml
- group: design
  href: https://artifacts.apis.io/toku/json-ld/toku-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toku-context.jsonld
- group: design
  href: https://artifacts.apis.io/toku/vocabulary/toku-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toku-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/toku/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/toku/data-model/toku-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toku-data-model.yml
- group: design
  href: https://artifacts.apis.io/toku/conventions/toku-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/toku-conventions.yml
- group: design
  href: https://artifacts.apis.io/toku/conventions/toku-conventions.yml
  title: ''
  type: Conventions
  url: conventions/toku-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trytoku.com/
- group: design
  href: https://artifacts.apis.io/toku/errors/toku-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toku-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toku/conformance/toku-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toku-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toku/llms/toku-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toku-llms.txt
- group: agent
  href: https://artifacts.apis.io/toku/mcp/toku-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/toku-mcp.yml
- group: agent
  href: https://artifacts.apis.io/toku/well-known/toku-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toku-well-known.yml
- group: other
  href: https://artifacts.apis.io/toku/hosts/toku-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toku-hosts.yml
- group: other
  href: https://artifacts.apis.io/toku/vendors/toku-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toku-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trytoku.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/toku/authentication/toku-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toku-authentication.yml
- group: auth
  href: https://artifacts.apis.io/toku/security/toku-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/toku-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/toku/security/toku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toku-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trytoku.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trytoku.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.trytoku.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trytoku.com/
- group: operate
  title: ''
  type: Support
  url: https://trytoku.com/support
- group: company
  title: ''
  type: Blog
  url: https://trytoku.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://trytoku.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trytoku.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trytoku.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://trytoku.com/signup
- group: other
  href: https://artifacts.apis.io/toku/compliance/toku-compliance.yml
  title: ''
  type: Attestations
  url: compliance/toku-compliance.yml
created: '2026-10-29'
description: Toku is a Chile‑based fintech platform that provides B2B payment and collection solutions powered by intelligent AI agents. The platform automates invoicing, executes payments, reconciles transactions, and reduces delinquency, enabling businesses to increase cash flow and streamline financial operations. Backed by Gradient Ventures, Toku serves enterprises across Latin America.
image: https://trytoku.com/og/home.jpg
json_schemas:
- name: AdjustmentDocumentResponse
  property_count: 11
  slug: toku-adjustment-document-response
- name: AdjustmentDocumentWithStatusResponse
  property_count: 12
  slug: toku-adjustment-document-with-status-response
- name: BeneficiariesRequest
  property_count: 1
  slug: toku-beneficiaries-request
- name: BeneficiaryAccountByBeneficiaryResponse
  property_count: 7
  slug: toku-beneficiary-account-by-beneficiary-response
- name: BeneficiaryAccountsVerificationsByBatchResponse
  property_count: 2
  slug: toku-beneficiary-accounts-verifications-by-batch-response
- name: BeneficiaryResponse
  property_count: 14
  slug: toku-beneficiary-response
- name: BillingDocumentResponse
  property_count: 25
  slug: toku-billing-document-response
- name: BoletoPdf
  property_count: 3
  slug: toku-boleto-pdf
- name: BulkInitializeTransactionResponse
  property_count: 1
  slug: toku-bulk-initialize-transaction-response
- name: BulkPacResultResponse
  property_count: 6
  slug: toku-bulk-pac-result-response
- name: CheckoutSessionRequestV2Decryption
  property_count: 20
  slug: toku-checkout-session-request-v2-decryption
- name: CreateAdjustmentDocumentPayload
  property_count: 8
  slug: toku-create-adjustment-document-payload
- name: CreateBeneficiariesResponse
  property_count: 13
  slug: toku-create-beneficiaries-response
- name: CreateBulkAutomaticDebitPaymentMethodPayload
  property_count: 3
  slug: toku-create-bulk-automatic-debit-payment-method-payload
- name: CreateCustomerBillingDataPayload
  property_count: 8
  slug: toku-create-customer-billing-data-payload
- name: CreateCustomerPortalSessionPayload
  property_count: 10
  slug: toku-create-customer-portal-session-payload
- name: CreateDocumentPayload
  property_count: 14
  slug: toku-create-document-payload
- name: CreateDocumentResponse
  property_count: 2
  slug: toku-create-document-response
- name: CreateInvoiceBillingDataPayload
  property_count: 7
  slug: toku-create-invoice-billing-data-payload
- name: CreateOrUpdateCustomerPayload
  property_count: 24
  slug: toku-create-or-update-customer-payload
- name: CreateOrUpdateCustomerResponse
  property_count: 17
  slug: toku-create-or-update-customer-response
- name: CreateOrUpdateInvoicePayload
  property_count: 18
  slug: toku-create-or-update-invoice-payload
- name: CreatedCheckoutSessionResponse
  property_count: 29
  slug: toku-created-checkout-session-response
- name: CustomerBillingDataResponse
  property_count: 8
  slug: toku-customer-billing-data-response
- name: CustomerCollectionAccountCreatePayload
  property_count: 7
  slug: toku-customer-collection-account-create-payload
- name: CustomerCollectionAccountResponse
  property_count: 7
  slug: toku-customer-collection-account-response
- name: CustomerPortalSessionResponse
  property_count: 15
  slug: toku-customer-portal-session-response
- name: Customer
  property_count: 17
  slug: toku-customer
- name: EnrollCarteiraBoletoPayload
  property_count: 7
  slug: toku-enroll-carteira-boleto-payload
- name: EnrollCarteiraBoletoResponse
  property_count: 1
  slug: toku-enroll-carteira-boleto-response
- name: ExternalBoletoPdfPayload
  property_count: 3
  slug: toku-external-boleto-pdf-payload
- name: ExternalInitializeTransactionPayload
  property_count: 2
  slug: toku-external-initialize-transaction-payload
- name: GetInvoiceBillingDataResponse
  property_count: 8
  slug: toku-get-invoice-billing-data-response
- name: GetSignedDocumentUrlResponse
  property_count: 1
  slug: toku-get-signed-document-url-response
- name: IntentCreateRequest
  property_count: 2
  slug: toku-intent-create-request
- name: IntentCreatedResponse
  property_count: 3
  slug: toku-intent-created-response
- name: InvoiceBillingDataResponse
  property_count: 7
  slug: toku-invoice-billing-data-response
- name: Invoice
  property_count: 24
  slug: toku-invoice
- name: ListAdjustmentDocumentsResponse
  property_count: 2
  slug: toku-list-adjustment-documents-response
- name: ListInvoices
  property_count: 2
  slug: toku-list-invoices
- name: M2MLoginPayload
  property_count: 2
  slug: toku-m2-mlogin-payload
- name: M2MLoginResponse
  property_count: 3
  slug: toku-m2-mlogin-response
- name: PaginatedResponse[GetCustomerResponse]
  property_count: 2
  slug: toku-paginated-response-get-customer-response
- name: PatchBeneficiaryAccountDataPayload
  property_count: 3
  slug: toku-patch-beneficiary-account-data-payload
- name: PatchBeneficiaryAccountExternalIdPayload
  property_count: 1
  slug: toku-patch-beneficiary-account-external-id-payload
- name: PatchBeneficiaryAccountResponse
  property_count: 3
  slug: toku-patch-beneficiary-account-response
- name: PatchBeneficiaryMetadataPayload
  property_count: 1
  slug: toku-patch-beneficiary-metadata-payload
- name: PaymentMethodsCreatedResponse
  property_count: 1
  slug: toku-payment-methods-created-response
- name: PublicCashMxReferenceRequest
  property_count: 4
  slug: toku-public-cash-mx-reference-request
- name: PublicCashMxResponse
  property_count: 2
  slug: toku-public-cash-mx-response
- name: PublicCheckoutSessionResponse
  property_count: 28
  slug: toku-public-checkout-session-response
- name: ReferencedPaymentMxReferenceCreateInput
  property_count: 4
  slug: toku-referenced-payment-mx-reference-create-input
- name: ReferencedPaymentMxReferenceCreateResponse
  property_count: 4
  slug: toku-referenced-payment-mx-reference-create-response
- name: SubjectConsentResponse
  property_count: 4
  slug: toku-subject-consent-response
- name: UndoDebtReconciliationByInvoiceRequest
  property_count: 1
  slug: toku-undo-debt-reconciliation-by-invoice-request
- name: UndoDebtReconciliationsByInvoiceResponse
  property_count: 1
  slug: toku-undo-debt-reconciliations-by-invoice-response
- name: UpdateAdjustmentDocumentPayload
  property_count: 3
  slug: toku-update-adjustment-document-payload
- name: UpdateCustomerPayload
  property_count: 24
  slug: toku-update-customer-payload
- name: UpdateInvoicePayload
  property_count: 19
  slug: toku-update-invoice-payload
- name: UpdateWebhookEndpointPayload
  property_count: 5
  slug: toku-update-webhook-endpoint-payload
- name: ValidateCustomerPortalSessionResponse
  property_count: 4
  slug: toku-validate-customer-portal-session-response
- name: VoidInvoicePayload
  property_count: 2
  slug: toku-void-invoice-payload
- name: WebhookEndpointPayload
  property_count: 5
  slug: toku-webhook-endpoint-payload
- name: WebhookEndpoint
  property_count: 7
  slug: toku-webhook-endpoint
- name: WebhookSenderOrganizationConfigurationResponse
  property_count: 1
  slug: toku-webhook-sender-organization-configuration-response
- name: WebhookSenderOrganizationConfiguration
  property_count: 1
  slug: toku-webhook-sender-organization-configuration
jsonld:
- class_count: 120
  name: Toku Context
  property_count: 260
  slug: toku-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.trytoku.com.
  name: Toku MCP Server
  slug: toku-mcp-yml
modified: '2026-10-29'
name: Toku
nav: Providers
network: true
overview: 'Toku publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Adjustment Documents API, Auth API, Beneficiaries API, and 34 more. Tagged areas include Fintech, Payments, B2B, Automation, and Chile.


  The Toku catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Toku''s developer surface includes getting-started guide, authentication, documentation, API reference, support, engineering blog, pricing, and 25 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Toku API Rules
  rule_count: 15
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 2
  slug: toku-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 19.5
      score: 15.6
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 43.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.58
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 81.9
    developer_ergonomics: 49.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 37
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/toku/toku-2026-11-03T144842.png
security:
- kind: authentication
  name: Toku Authentication
  slug: toku-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Toku Domain Security
  slug: toku-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Toku Trust Center
  slug: toku-trust-center
  summary_line: PCI DSS
skill_count: 1
skills:
- name: create-card-transaction
  slug: toku-create-card-transaction
  url: https://artifacts.apis.io/toku/skills/toku-create-card-transaction.md
slug: toku
tags:
- Fintech
- Payments
- B2B
- Automation
- Chile
website: https://trytoku.com/
---
