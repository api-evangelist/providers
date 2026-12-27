---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: full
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 265
  human_in_the_loop: 3
  name: HEVN Inc Agentic Access
  operation_count: 453
  slug: hevn-inc-agentic-access
  summary_line: 453 operations · 265 acting · 3 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Activity API from Hevn Inc — 2 operation(s) for activity.
  name: Hevn Inc Activity API
  phrasing_intents:
  - id: get_activity_api_v1_activity_get
    intent: List recent account activity
    question: What recent activity has been recorded on my account?
  - id: get_activity_package_alias_api_v1_auth_activity_get
    intent: List recent authentication activity
    question: Which devices and IPs have been used to sign in to my account?
  phrasing_ops: 2
  slug: hevn-inc-activity-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The apps API from Hevn Inc — 10 operation(s) for apps.
  name: Hevn Inc Apps API
  phrasing_intents:
  - id: create_app_api_v1_apps_post
    intent: Create an API app
    question: How do I register a new API app?
  - id: list_apps_api_v1_apps_get
    intent: List my API apps
    question: Which API apps have I registered?
  - id: get_app_api_v1_apps__app_id__get
    intent: Get an API app's keys and permissions
    question: What keys and spend permissions does an app have?
  - id: delete_app_api_v1_apps__app_id__delete
    intent: Delete an API app
    question: How do I delete an API app?
  - id: update_app_access_api_v1_apps__app_id__access_put
    intent: Replace an API app's access
    question: Can I change which cards or banks an API app can access?
  - id: create_app_key_api_v1_apps__app_id__keys_post
    intent: Issue a new API key for an app
    question: How do I issue a new API key under an app?
  - id: delete_app_key_api_v1_apps__app_id__keys__key_id__delete
    intent: Revoke an API key
    question: How do I revoke an API key from an app?
  - id: get_app_activity_api_v1_apps__app_id__activity_get
    intent: List an app's recent notifications
    question: What notifications have my API app's keys produced recently?
  phrasing_ops: 12
  slug: hevn-inc-apps-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The apps-transfer API from Hevn Inc — 3 operation(s) for apps-transfer.
  name: Hevn Inc Apps Transfer API
  phrasing_intents:
  - id: transfer_api_v1_apps__app_id__transfer_post
    intent: Send USDC from an app's wallet (legacy)
    question: How do I send USDC from a specific app's wallet using the legacy app-id transfer route?
  - id: transfer_api_v1_apps_transfer_post
    intent: Send USDC from the calling app's wallet
    question: How does the current HEVN CLI send USDC from my app's wallet?
  - id: list_transfers_api_v1_apps_transfers_get
    intent: List transfers for the calling app
    question: What transfers has my app made?
  phrasing_ops: 3
  slug: hevn-inc-apps-transfer-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Balance API from Hevn Inc — 20 operation(s) for balance.
  name: Hevn Inc Balance API
  phrasing_intents:
  - id: get_balances_api_v1_balance_get
    intent: Get wallet balances (v1)
    question: How much OMNI, NEAR, EVM and Swipelux balance does my user have?
  - id: withdraw_onchain_api_v1_balance_withdraw_onchain_post
    intent: Withdraw from Swipelux to an onchain address
    question: How do I send funds from my Swipelux wallet to an external wallet address?
  - id: sweep_custodial_api_v1_balance_sweep_post
    intent: Sweep Swipelux balance to my Base wallet
    question: How do I move all my Swipelux funds into my Base smart wallet?
  - id: get_transaction_status_api_v1_balance_transaction_status__quote_id__get
    intent: Check a transaction's status by quote ID
    question: Has my cross-chain deposit or payout gone through yet?
  - id: get_oneclick_tokens_api_v1_balance_oneclick_tokens_get
    intent: List tokens for cross-chain swaps
    question: Which tokens can I swap across chains with 1click?
  - id: create_payin_quote_api_v1_balance_payin_quote_post
    intent: Quote a cross-chain deposit to Base USDC
    question: How much USDC will I get if I deposit from another chain into Base?
  - id: submit_payin_api_v1_balance_payin_submit_post
    intent: Submit a cross-chain deposit address
    question: How do I confirm a cross-chain deposit by its deposit address?
  - id: get_payout_quote_api_v1_balance_payout_quote_post
    intent: Quote a payout to a contact
    question: How much will a payout to a contact cost, and which payment channel is used?
  phrasing_ops: 20
  slug: hevn-inc-balance-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Banks API from Hevn Inc — 14 operation(s) for banks.
  name: Hevn Inc Banks API
  phrasing_intents:
  - id: pre_approve_bank_api_v1_bank__rail__pre_approve_post
    intent: Read KYC for a bank rail
    question: What KYC information does a bank rail need before I activate it?
  - id: activate_bank_api_v1_bank__rail__activate_post
    intent: Activate a bank rail
    question: How do I activate a bank rail so I can pay into it?
  - id: create_bank_payin_quote_api_v1_banks_payin_quote_post
    intent: Get a bank payin quote
    question: Can I pay money into my custodial wallet through a bank rail?
  - id: submit_bank_payin_quote_api_v1_banks_payin_quote_submit_post
    intent: Execute a pooled bank payin quote
    question: How do I actually pay money into my wallet using a bank payin quote?
  - id: cancel_bank_payin_quote_api_v1_banks_payin_quote__quote_id__cancel_post
    intent: Cancel a locally tracked bank payin quote
    question: How do I cancel a bank payin quote I created but haven't submitted?
  - id: activate_banks_api_v1_banks_activate_post
    intent: Activate several bank rails at once
    question: Can I activate multiple bank rails in a single request?
  - id: list_banks_api_v1_banks_get
    intent: List all bank rails
    question: Which bank rails are supported?
  - id: pre_approve_bank_package_alias_api_v1_accounts_bank__rail__pre_approve_post
    intent: Read KYC for a bank rail (account endpoint)
    question: Can I check a bank rail's KYC details through the account bank endpoint?
  phrasing_ops: 14
  slug: hevn-inc-banks-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Cards API from Hevn Inc — 28 operation(s) for cards.
  name: Hevn Inc Cards API
  phrasing_intents:
  - id: pre_approve_cards_api_v1_cards_pre_approve_post
    intent: Check KYC prerequisites before applying for cards
    question: What KYC fields does a user need before applying for a HEVN card?
  - id: register_for_cards_api_v1_cards_register_post
    intent: Register a user with the card provider
    question: How do I register a user with the card provider before issuing cards?
  - id: set_phone_number_api_v1_cards_phone_put
    intent: Set a user's phone number for verification
    question: How do I set a user's phone number for card verification?
  - id: send_phone_otp_api_v1_cards_phone_otp_post
    intent: Send an SMS OTP to verify a phone number
    question: How do I send a text message code to verify a user's phone number?
  - id: verify_phone_otp_api_v1_cards_phone_otp_verify_post
    intent: Verify a phone OTP and finalize the number
    question: How do I confirm a phone verification code and finish setting the number?
  - id: get_kyc_link_api_v1_cards_kyc_link_post
    intent: Get a link to complete KYC verification
    question: Where can a user complete KYC verification in the browser?
  - id: issue_card_api_v1_cards_post
    intent: Issue a new virtual or physical card
    question: How do I issue a new card for a user who has completed KYC?
  - id: get_cards_api_v1_cards_get
    intent: List a user's cards
    question: Which cards does a user have issued?
  phrasing_ops: 32
  slug: hevn-inc-cards-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Chat API from Hevn Inc — 8 operation(s) for chat.
  name: Hevn Inc Chat API
  phrasing_intents:
  - id: create_chat_api_v1_chat__chat_type__post
    intent: Get or create a chat
    question: How do I open a chat with the agent for a given chat type?
  - id: get_chat_messages_api_v1_chat__chat_type__messages_get
    intent: Read a chat's messages
    question: What has been said in a chat so far?
  - id: send_chat_message_api_v1_chat__chat_type__messages_post
    intent: Send a message to a chat
    question: How do I reply to a chat with the agent?
  - id: mark_chat_read_api_v1_chat__chat_type__read_post
    intent: Mark a chat as read
    question: How do I mark a chat as read?
  - id: stream_chat_api_v1_chat__chat_type__stream_get
    intent: Stream a chat in real time
    question: Can I get chat messages as they arrive?
  - id: create_chat_package_alias_api_v1_user_chat__chat_type__post
    intent: Get or create a chat (user endpoint)
    question: Is there a user-level endpoint for opening a chat?
  - id: get_chat_messages_package_alias_api_v1_user_chat__chat_type__messages_get
    intent: Read a chat's messages (user endpoint)
    question: What does the user-level chat endpoint return for a chat's messages?
  - id: send_chat_message_package_alias_api_v1_user_chat__chat_type__messages_post
    intent: Send a message to a chat (user endpoint)
    question: Is there a user-level way to send a chat message?
  phrasing_ops: 10
  slug: hevn-inc-chat-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The contracts API from Hevn Inc — 28 operation(s) for contracts.
  name: Hevn Inc Contracts API
  phrasing_intents:
  - id: create_contract_api_v1_documents_contracts_post
    intent: Create a contract
    question: How do I create a contract with a contractor and client email?
  - id: list_contracts_api_v1_documents_contracts_get
    intent: List my contracts
    question: Which contracts have I created?
  - id: attach_document_api_v1_documents_contracts__contract_id__attach_document_post
    intent: Attach a document to a contract
    question: How do I attach an existing document to a contract?
  - id: list_templates_api_v1_documents_contracts_templates_get
    intent: List fillable contract templates
    question: What fillable contract templates are available?
  - id: generate_scope_prefill_api_v1_documents_contracts_generate_scope_prefill_post
    intent: Generate a plain-text scope description
    question: Can I generate a plain-text scope of work from a role?
  - id: prepare_contract_document_api_v1_documents_contracts_prepare_document_post
    intent: Save prepared contract markdown as a document
    question: How do I save a prepared contract as a document?
  - id: preview_contract_document_api_v1_documents_contracts__contract_id__preview_document_get
    intent: Preview a contract's generated document
    question: How do I preview the generated document of a saved contract?
  - id: preview_contract_document_api_v1_documents_contracts__contract_id__preview_get
    intent: Preview a contract's generated document (legacy)
    question: Is there an older preview endpoint that renders a contract's generated document?
  phrasing_ops: 34
  slug: hevn-inc-contracts-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Devices API from Hevn Inc — 4 operation(s) for devices.
  name: Hevn Inc Devices API
  phrasing_intents:
  - id: list_devices_api_v1_devices_get
    intent: List the devices on my account
    question: Which devices are registered to my HEVN account?
  - id: update_push_token_api_v1_device_put
    intent: Set or unsubscribe a device's push token
    question: How do I register a device's push token for notifications?
  - id: list_devices_package_alias_api_v1_user_devices_get
    intent: List devices via the user path
    question: Is there a user-level endpoint for listing my devices?
  - id: update_push_token_package_alias_api_v1_user_device_put
    intent: Set a device's token via the user path
    question: Can I set a device's push token through the user device endpoint?
  phrasing_ops: 4
  slug: hevn-inc-devices-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Exports API from Hevn Inc — 8 operation(s) for exports.
  name: Hevn Inc Exports API
  phrasing_intents:
  - id: get_account_confirmation_pdf_api_v1_export_account_confirmation__bank_id__get
    intent: Download an account confirmation PDF
    question: Can I download the account confirmation PDF for a bank row?
  - id: get_account_statement_pdf_api_v1_export_account_statement__bank_id__get
    intent: Download an account statement PDF
    question: Can I download an account statement PDF for a bank?
  - id: get_transaction_receipt_pdf_api_v1_export_transaction_receipt__transaction_id__get
    intent: Get a transaction receipt download link
    question: Can I get a download link for a transaction receipt?
  - id: verify_document_api_v1_export_verify__doc_id__get
    intent: Verify a generated document
    question: Can I verify a generated PDF document by its ID?
  - id: get_account_confirmation_pdf_package_alias_api_v1_transactions_export_account_confirmation__bank_id__get
    intent: Download an account confirmation PDF (transactions path)
    question: Is there a transactions path to download an account confirmation?
  - id: get_account_statement_pdf_package_alias_api_v1_transactions_export_account_statement__bank_id__get
    intent: Download an account statement PDF (transactions path)
    question: Is there a transactions path to download an account statement?
  - id: get_transaction_receipt_pdf_package_alias_api_v1_transactions_export_transaction_receipt__transaction_id__get
    intent: Get a transaction receipt link (transactions path)
    question: Is there a transactions path to get a transaction receipt download link?
  - id: verify_document_package_alias_api_v1_transactions_export_verify__doc_id__get
    intent: Verify a generated document (transactions path)
    question: Is there a transactions path to verify a generated document?
  phrasing_ops: 8
  slug: hevn-inc-exports-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from Hevn Inc — 1 operation(s) for health.
  name: Hevn Inc Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the service health
    question: Is the HEVN service up right now?
  phrasing_ops: 1
  slug: hevn-inc-health-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Incorporate API from Hevn Inc — 4 operation(s) for incorporate.
  name: Hevn Inc Incorporate API
  phrasing_intents:
  - id: get_prices_api_v1_incorporate_prices_get
    intent: Get prices for incorporation services
    question: How much does it cost to incorporate a company in a given jurisdiction?
  - id: apply_incorporate_api_v1_incorporate_apply_post
    intent: Apply for company incorporation
    question: How do I apply for a company to be incorporated?
  - id: get_prices_package_alias_api_v1_kyb_incorporate_prices_get
    intent: Get prices for KYC incorporation services
    question: How much does KYC incorporation cost?
  - id: apply_incorporate_package_alias_api_v1_kyb_incorporate_apply_post
    intent: Apply for KYC incorporation
    question: Can I apply for incorporation through the KYB package?
  phrasing_ops: 4
  slug: hevn-inc-incorporate-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The invoices API from Hevn Inc — 14 operation(s) for invoices.
  name: Hevn Inc Invoices API
  phrasing_intents:
  - id: create_invoice_api_v1_documents_contracts_invoices_post
    intent: Create an invoice (v1 path)
    question: How do I create an invoice for a contractor and client through the v1 documents path?
  - id: list_invoices_api_v1_documents_contracts_invoices_get
    intent: List invoices (v1 path)
    question: Which invoices have I created under the v1 documents path?
  - id: create_uploaded_invoice_api_v1_documents_contracts_invoices_uploaded_post
    intent: Create an incoming invoice from a document (v1 path)
    question: How do I create an invoice from an uploaded document using the v1 documents path?
  - id: invoice_share_link_api_v1_documents_contracts_invoices_share_link_post
    intent: Generate an invoice share link (v1 path)
    question: How do I generate a shareable link for creating an invoice through the v1 documents path?
  - id: batch_invoicing_api_v1_documents_contracts_invoices_batch_invoicing_post
    intent: Generate invoices for several contracts (v1 path)
    question: How do I generate invoices for multiple contracts at once using the v1 documents path?
  - id: get_invoice_api_v1_documents_contracts_invoices__invoice_id__get
    intent: Get an invoice by ID
    question: How do I fetch one specific invoice from HEVN invoices?
  - id: update_invoice_api_v1_documents_contracts_invoices__invoice_id__put
    intent: Set an invoice's on-chain status (v1 path)
    question: How do I mark an invoice as paid on-chain through the v1 documents path?
  - id: create_invoice_from_contract_api_v1_documents_contracts__contract_id__create_invoice_post
    intent: Create an invoice from a contract
    question: Can I turn an open contract into an invoice?
  phrasing_ops: 18
  slug: hevn-inc-invoices-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The kyb API from Hevn Inc — 8 operation(s) for kyb.
  name: Hevn Inc Kyb API
  phrasing_intents:
  - id: save_kyb_draft_api_v1_b2b_kyb_draft_put
    intent: Save the B2B KYB draft
    question: How do I save the business and shareholder data for my B2B KYB draft?
  - id: get_kyb_draft_api_v1_b2b_kyb_draft_get
    intent: Get the B2B KYB draft
    question: What business and shareholder data is in my current B2B KYB draft?
  - id: upload_draft_document_api_v1_b2b_kyb_draft_documents_post
    intent: Upload a B2B KYB document
    question: How do I upload a company document for my B2B KYB draft?
  - id: submit_kyb_api_v1_b2b_kyb_submit_post
    intent: Submit the B2B KYB draft
    question: How do I submit my B2B KYB draft to a provider?
  - id: request_kyb_api_v1_b2b_kyb_request_post
    intent: Request B2B KYB verification
    question: How do I request KYB verification for my business?
  - id: save_kyb_draft_package_alias_api_v1_kyb_b2b_kyb_draft_put
    intent: Save the B2B KYB draft (package alias)
    question: How do I save B2B KYB data through the package alias path?
  - id: get_kyb_draft_package_alias_api_v1_kyb_b2b_kyb_draft_get
    intent: Get the B2B KYB draft (package alias)
    question: What does the B2B KYB draft contain when I fetch it through the package alias?
  - id: upload_draft_document_package_alias_api_v1_kyb_b2b_kyb_draft_documents_post
    intent: Upload a B2B KYB document (package alias)
    question: How do I upload a B2B KYB document through the package alias path?
  phrasing_ops: 10
  slug: hevn-inc-kyb-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The mcp API from Hevn Inc — 14 operation(s) for mcp.
  name: Hevn Inc MCP API
  phrasing_intents:
  - id: create_api_key_api_v1_mcp_api_key_post
    intent: Create an MCP API key (legacy path)
    question: How do I create a new MCP API key on the legacy MCP path?
  - id: list_api_keys_api_v1_mcp_api_key_get
    intent: List MCP API keys (legacy path)
    question: Which MCP API keys exist on the legacy MCP path?
  - id: delete_api_key_api_v1_mcp_api_key__key_id__delete
    intent: Delete an MCP API key (legacy path)
    question: How do I revoke an MCP API key on the legacy MCP path?
  - id: get_mcp_balance_api_v1_mcp_get_balance_get
    intent: Get USDC balance on Base (legacy path)
    question: What is my USDC balance on Base according to the legacy MCP path?
  - id: resolve_address_api_v1_mcp_resolve_address_get
    intent: Resolve a smart wallet by email (legacy path)
    question: How do I get a smart wallet address for a recipient email on the legacy MCP path?
  - id: transfer_api_v1_mcp_transfer_post
    intent: Transfer USDC through MCP (legacy path)
    question: How do I send USDC from my MCP wallet through the legacy MCP path?
  - id: transfer_to_user_api_v1_mcp_transfer_to_user_post
    intent: Transfer USDC to a user (legacy path)
    question: How do I send USDC to a user by email on the legacy MCP path?
  - id: list_transfers_api_v1_mcp_transfers_get
    intent: List MCP transfers (legacy path)
    question: Which transfers have I made through the legacy MCP path?
  phrasing_ops: 16
  slug: hevn-inc-mcp-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Merchant API from Hevn Inc — 6 operation(s) for merchant.
  name: Hevn Inc Merchant API
  phrasing_intents:
  - id: create_product_api_v1_merchant_products_post
    intent: Create a merchant product
    question: How do I add a new product to my merchant account?
  - id: list_products_api_v1_merchant_products_get
    intent: List merchant products
    question: Which products are available for my merchant account?
  - id: get_product_api_v1_merchant_products__product_id__get
    intent: Get a merchant product
    question: What are the details of one product?
  - id: update_product_api_v1_merchant_products__product_id__patch
    intent: Update a merchant product
    question: Can I change the price or description of an existing product?
  - id: deactivate_product_api_v1_merchant_products__product_id__delete
    intent: Deactivate a merchant product
    question: How do I stop a product from being sold?
  - id: list_product_payments_api_v1_merchant_products__product_id__payments_get
    intent: List payments for a merchant product
    question: Which payments have been made for a product?
  - id: create_product_package_alias_api_v1_transactions_merchant_products_post
    intent: Create a product via the transactions endpoint
    question: How do I create a product through the transactions package alias path?
  - id: list_products_package_alias_api_v1_transactions_merchant_products_get
    intent: List products via the transactions endpoint
    question: Can I list products through the transactions package alias path?
  phrasing_ops: 12
  slug: hevn-inc-merchant-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Public API from Hevn Inc — 8 operation(s) for public.
  name: Hevn Inc Public API
  phrasing_intents:
  - id: server_time_api_v1_public_time_get
    intent: Get the server time
    question: What time is the server right now?
  - id: join_waitlist_api_v1_public_waitlist_post
    intent: Join the product waitlist
    question: How do I get on the waitlist for a new product?
  - id: get_public_rate_api_v1_public_rates__currency__get
    intent: Get a public FX rate
    question: What is the current exchange rate for a currency?
  - id: invoice_user_details_api_v1_public_invoices_user_details_get
    intent: Get the user behind an invoice share key
    question: Who is the contractor behind an invoice share link?
  - id: get_public_invoice_api_v1_public_invoices__invoice_id__get
    intent: Get a public invoice
    question: Can I view a public invoice without logging in?
  - id: get_public_product_api_v1_public_products__product_id__get
    intent: Get a public product
    question: Can I see a product's details without logging in?
  - id: pay_product_api_v1_public_products__product_id__pay_post
    intent: Pay for a product with a one-click quote
    question: How do I pay for a product with a one-click quote?
  - id: submit_product_deposit_api_v1_public__payment_id__submit_post
    intent: Submit a deposit transaction hash
    question: How do I speed up settlement by submitting a deposit tx hash?
  phrasing_ops: 8
  slug: hevn-inc-public-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Root API from Hevn Inc — 1 operation(s) for root.
  name: Hevn Inc Root API
  phrasing_intents:
  - id: root__get
    intent: Get the root endpoint
    question: What is the root of the HEVN API?
  phrasing_ops: 1
  slug: hevn-inc-root-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The team API from Hevn Inc — 8 operation(s) for team.
  name: Hevn Inc Team API
  phrasing_intents:
  - id: send_team_invite_api_v1_team_invite_post
    intent: Send a team invite (v1)
    question: How do I invite someone to my team through the v1 endpoint?
  - id: list_available_spaces_api_v1_team_spaces_get
    intent: List team spaces (v1)
    question: Which team spaces am I a member of, v1?
  - id: list_team_api_v1_team_get
    intent: List team members (v1)
    question: Who are the members of my team, v1?
  - id: add_team_member_api_v1_team_post
    intent: Add a team member (v1)
    question: How do I add a teammate to my team with the v1 endpoint?
  - id: remove_team_member_api_v1_team__user_id__delete
    intent: Remove a team member (v1)
    question: How do I remove a teammate from my team with the v1 endpoint?
  - id: send_team_invite_package_alias_api_v1_user_team_invite_post
    intent: Send a team invite (user alias)
    question: How do I invite someone to my team through the user alias endpoint?
  - id: list_available_spaces_package_alias_api_v1_user_team_spaces_get
    intent: List team spaces (user alias)
    question: Which team spaces am I a member of, user alias?
  - id: list_team_package_alias_api_v1_user_team_get
    intent: List team members (user alias)
    question: Who are the members of my team, user alias?
  phrasing_ops: 10
  slug: hevn-inc-team-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The tee API from Hevn Inc — 3 operation(s) for tee.
  name: Hevn Inc Tee API
  phrasing_intents:
  - id: attestate_jwt_api_v1_auth_tee_attestate_jwt_post
    intent: Attest a Google JWT from a Nitro Enclave
    question: How does a client prove a Google JWT was verified inside a Nitro Enclave?
  - id: get_encryption_key_api_v1_auth_tee_encryption_key_get
    intent: Get the enclave's encryption public key
    question: What Curve25519 public key does the Nitro Enclave use for encryption?
  - id: get_google_certs_api_v1_auth_tee_google_certs_get
    intent: Get Google JWKS certs signed by the enclave
    question: How can I verify the Nitro Enclave's integrity?
  phrasing_ops: 3
  slug: hevn-inc-tee-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The tee-local API from Hevn Inc — 5 operation(s) for tee-local.
  name: Hevn Inc Tee Local API
  phrasing_intents:
  - id: get_public_key_api_v1_tee_public_key_get
    intent: Get the TEE public key
    question: Where do I get the ed25519 public key for the secure enclave?
  - id: attestate_jwt_api_v1_tee_attestate_jwt_post
    intent: Attest a Google JWT to the TEE
    question: How does the TEE verify a Google ID token and sign an attestation?
  - id: near_call_api_v1_tee_near_call_post
    intent: Call NEAR from the TEE
    question: How does the TEE execute a signed NEAR transaction?
  - id: get_public_key_package_alias_api_v1_auth_tee_public_key_get
    intent: Get the auth TEE public key
    question: Where is the public key for the auth TEE endpoint?
  - id: near_call_package_alias_api_v1_auth_tee_near_call_post
    intent: Call a NEAR package with a signer proof
    question: How does a mobile app call a NEAR smart contract using a near_wallet key?
  phrasing_ops: 5
  slug: hevn-inc-tee-local-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The User API from Hevn Inc — 21 operation(s) for user.
  name: Hevn Inc User API
  phrasing_intents:
  - id: update_user_kyc_data_api_v1_user_kyc_put
    intent: Create or update KYC profile data
    question: How do I submit my birth date and country for KYC verification?
  - id: get_current_user_api_v1_user_get
    intent: Get the current user's profile
    question: What profile details are stored for the user I'm signed in as?
  - id: submit_kyc_api_v1_user_kyc_link_post
    intent: Get a KYC verification link
    question: How do I get the link to verify my identity with Swipelux KYC?
  - id: get_kyc_status_api_v1_user_kyc_status_get
    intent: Check KYC verification status
    question: Has my KYC verification been approved yet?
  - id: geocode_address_api_v1_user_geo_get
    intent: Geocode an address
    question: How do I get structured address components for a place name?
  - id: track_user_event_api_v1_user_event_post
    intent: Track a user event for analytics
    question: How do I send an event like a login or button click to analytics?
  - id: get_user_settings_api_v1_user_settings_get
    intent: Get user settings
    question: What theme and notification settings are saved for my user?
  - id: update_settings_api_v1_user_settings_put
    intent: Update user settings
    question: How do I change my appearance theme or turn on developer mode?
  phrasing_ops: 23
  slug: hevn-inc-user-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Utils API from Hevn Inc — 10 operation(s) for utils.
  name: Hevn Inc Utils API
  phrasing_intents:
  - id: parse_iban_text_api_v1_utils_parse_iban_post
    intent: Extract an IBAN from plain text
    question: How do I pull a SEPA IBAN out of a messy bank statement text?
  - id: get_rate_api_v1_utils_rates__currency__get
    intent: Get FX rates for a currency
    question: What is the wirex card exchange rate for EUR?
  - id: get_bic_info_api_v1_utils_bic__bic__get
    intent: Look up a BIC (SWIFT) code
    question: Which bank and country does a SWIFT code belong to?
  - id: get_rtn_info_api_v1_utils_rtn__routing_number__get
    intent: Validate a US routing number
    question: Is this US ABA routing number valid?
  - id: validate_iban_api_v1_utils_iban__iban__get
    intent: Validate an IBAN and get bank info
    question: Is this IBAN valid and which bank does it belong to?
  - id: parse_iban_text_package_alias_api_v1_accounts_utils_parse_iban_post
    intent: Extract an IBAN from plain text (accounts package)
    question: Can the accounts package parse an IBAN from a bank statement?
  - id: get_rate_package_alias_api_v1_accounts_utils_rates__currency__get
    intent: Get FX rates for a currency (accounts package)
    question: What does the accounts package return for wirex card and swipelux bank transfer rates?
  - id: get_bic_info_package_alias_api_v1_accounts_utils_bic__bic__get
    intent: Look up a BIC (SWIFT) code (accounts package)
    question: Can the accounts package look up a SWIFT code?
  phrasing_ops: 10
  slug: hevn-inc-utils-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Wallet API from Hevn Inc — 14 operation(s) for wallet.
  name: Hevn Inc Wallet API
  phrasing_intents:
  - id: address_by_email_api_v1_wallet_address_by_email_get
    intent: Resolve a smart wallet address from an email
    question: How do I get a smart wallet address for a contact's email?
  - id: create_wallet_api_v1_wallet_post
    intent: Create a NEAR wallet for the user
    question: How do I create a NEAR wallet for my HEVN account?
  - id: import_wallet_api_v1_wallet_import_post
    intent: Import an external EVM wallet
    question: Can I track an external EVM wallet's balance in HEVN?
  - id: list_imported_wallets_api_v1_wallet_imported_get
    intent: List imported external wallets
    question: Which external wallets have I imported?
  - id: delete_imported_wallet_api_v1_wallet_imported__wallet_id__delete
    intent: Remove an imported wallet
    question: How do I stop tracking an imported wallet?
  - id: deploy_safe_msig_api_v1_wallet_deploy_safe_msig_post
    intent: Deploy a 2/2 Safe multisig
    question: Can I deploy a Safe multisig wallet with my passkey?
  - id: paymaster_raw_api_v1_wallet_paymaster_raw_post
    intent: Submit a pre-built UserOperation
    question: How do I push a fully built UserOperation through the backend?
  - id: execute_transaction_api_v1_wallet_execute_transaction_post
    intent: Execute a NEAR transaction
    question: How do I send a transaction on NEAR from my wallet?
  phrasing_ops: 14
  slug: hevn-inc-wallet-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Webhook API from Hevn Inc — 14 operation(s) for webhook.
  name: Hevn Inc Webhook API
  phrasing_intents:
  - id: webhook_kyc_api_v1_webhook_kyc_post
    intent: Log a KYC webhook payload
    question: How does HEVN log the body of a KYC webhook?
  - id: webhook_swipelux_api_v1_webhook_swipelux_post
    intent: Handle Swipelux webhooks
    question: How do I process Swipelux customer verification and transfer webhooks?
  - id: webhook_base_spend_permission_api_v1_webhook_base_spend_permission_post
    intent: Handle Base spend permission webhooks
    question: How does HEVN process Hook0 spend permission events?
  - id: webhook_cdp_api_v1_webhook_cdp_wallet_activity_post
    intent: Process Coinbase CDP transfer webhooks
    question: How does HEVN handle Coinbase CDP transfer webhooks?
  - id: webhook_align_api_v1_webhook_align_post
    intent: Process Align webhooks
    question: How do I process Align customer KYC and virtual account webhooks?
  - id: webhook_resend_api_v1_webhook_resend_post
    intent: Verify Resend email webhooks
    question: How do I verify Resend email webhooks with Svix signatures?
  - id: webhook_firma_api_v1_webhook_firma_post
    intent: Handle Firma e-signature webhooks
    question: How does HEVN process Firma e-signature webhooks?
  - id: webhook_wirex_cards_api_v1_webhook_wirex_v2_webhooks_cards_post
    intent: Handle Wirex card webhooks
    question: How do I process Wirex card webhooks?
  phrasing_ops: 14
  slug: hevn-inc-webhook-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Xero API from Hevn Inc — 10 operation(s) for xero.
  name: Hevn Inc Xero API
  phrasing_intents:
  - id: xero_connect_api_v1_xero_connect_get
    intent: Start the Xero connection flow
    question: How do I connect my Xero account to HEVN?
  - id: xero_callback_api_v1_xero_callback_get
    intent: Complete the Xero connection
    question: What happens after I log in to Xero during the connection?
  - id: xero_disconnect_api_v1_xero_disconnect_delete
    intent: Disconnect the Xero integration
    question: How do I disconnect my Xero account from HEVN?
  - id: xero_status_api_v1_xero_status_get
    intent: Check the Xero connection status
    question: Is my Xero account still connected?
  - id: xero_export_api_v1_xero_export_post
    intent: Export transactions to Xero
    question: How do I push my transactions into Xero as bank transactions?
  - id: xero_connect_package_alias_api_v1_transactions_xero_connect_get
    intent: Start the Xero connection (package alias)
    question: Is there a package alias endpoint for the Xero connection?
  - id: xero_callback_package_alias_api_v1_transactions_xero_callback_get
    intent: Complete the Xero connection (package alias)
    question: Does the package alias path handle the Xero callback?
  - id: xero_disconnect_package_alias_api_v1_transactions_xero_disconnect_delete
    intent: Disconnect Xero (package alias)
    question: Can I disconnect Xero through the transactions package path?
  phrasing_ops: 10
  slug: hevn-inc-xero-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: Create and manage business or individual customer accounts.
  name: Hevn Accounts API
  phrasing_intents:
  - id: create_client_clients_post
    intent: Provision a client account
    question: How do I provision a company account for a client?
  - id: list_clients_clients_get
    intent: List my clients
    question: Which of my clients have been provisioned?
  - id: read_client_client_get
    intent: Get a client account
    question: What are the details of a client account I provisioned?
  - id: update_client_client_patch
    intent: Update a client's phone and address
    question: How do I update a client's phone number?
  - id: read_balance_client_balance_get
    intent: Read a client's balances
    question: What balances does a client hold?
  - id: link_client_clients_link_post
    intent: Link an existing account
    question: How do I connect an existing account to a client?
  - id: create_connect_session_connect_sessions_post
    intent: Open a sign-in window
    question: How do I open the HEVN sign-in window for a payout?
  phrasing_ops: 7
  slug: hevn-inc-accounts-api
- baseURL: https://api.hevn.finance
  baseurl_source: declared
  description: The B2B API from Hevn — 10 operation(s) for b2b.
  name: Hevn B2B API
  phrasing_intents:
  - id: save_kyb_draft_api_v1_b2b_kyb_draft_put
    intent: Save B2B KYC draft data
    question: How do I save the business and shareholder data for a B2B KYC application?
  - id: get_kyb_draft_api_v1_b2b_kyb_draft_get
    intent: Get the current B2B KYC draft
    question: What business and shareholder data is in my B2B KYC draft?
  - id: upload_draft_document_api_v1_b2b_kyb_draft_documents_post
    intent: Upload a document to the B2B KYC draft
    question: How do I upload a document to a B2B KYC draft?
  - id: submit_kyb_api_v1_b2b_kyb_submit_post
    intent: Submit B2B KYC to a provider
    question: How do I submit my B2B KYC application to a provider?
  - id: request_kyb_api_v1_b2b_kyb_request_post
    intent: Request B2B KYC verification
    question: How do I request KYC verification for a B2B business?
  - id: list_uploaded_documents_legacy_api_v1_b2b_documents_get
    intent: List uploaded B2B documents (legacy)
    question: Which documents have I uploaded to the B2B KYC draft?
  - id: save_kyb_draft_package_alias_api_v1_kyb_b2b_kyb_draft_put
    intent: Save B2B KYC draft data (package alias)
    question: How do I save B2B KYC draft data through the package alias path?
  - id: get_kyb_draft_package_alias_api_v1_kyb_b2b_kyb_draft_get
    intent: Get the current B2B KYC draft (package alias)
    question: What does the B2B KYC draft contain through the package alias path?
  phrasing_ops: 12
  slug: hevn-inc-b2b-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The catalog API from Hevn — 2 operation(s) for catalog.
  name: Hevn Catalog API
  phrasing_intents:
  - id: list_chains_chains_get
    intent: List supported chains and tokens
    question: Which blockchains and tokens does the API support?
  - id: read_rate_rates_get
    intent: Get a market reference rate between two currencies
    question: What is the current market rate between two currencies?
  phrasing_ops: 2
  slug: hevn-inc-catalog-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: Create saved contacts and inspect their available payment channels.
  name: Hevn Contacts API
  phrasing_intents:
  - id: create_contact_contacts_post
    intent: Save a contact
    question: How do I save a new contact for payments?
  - id: list_contacts_contacts_get
    intent: List saved contacts
    question: Which saved contacts do I have on file?
  - id: read_contact_contacts__contactId__get
    intent: Retrieve a saved contact
    question: What details are stored for one saved contact?
  - id: update_contact_contacts__contactId__patch
    intent: Update a saved contact
    question: Can I change the address on an existing contact?
  - id: delete_contact_contacts__contactId__delete
    intent: Delete a saved contact
    question: How do I remove a contact from my list?
  - id: read_contact_capabilities_contacts__contactId__capabilities_get
    intent: Check a contact's payment capabilities
    question: Which payment methods can I send to a contact?
  phrasing_ops: 6
  slug: hevn-inc-contacts-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: Create, authorize and reconcile on-chain escrow agreements.
  name: Hevn Escrow API
  phrasing_intents:
  - id: create_escrow_escrow_post
    intent: Open an escrow
    question: How do I open an escrow for a digital asset?
  - id: list_escrows_escrow_get
    intent: List escrow agreements
    question: Which escrow agreements does my account operate?
  - id: read_escrow_escrow__escrowId__get
    intent: Read an escrow
    question: What balances and deadlines does an escrow have?
  - id: sync_escrow_escrow__escrowId__sync_post
    intent: Reconcile an escrow with the chain
    question: How do I reconcile an escrow with on-chain state?
  - id: prepare_escrow_action_escrow__escrowId__actions_post
    intent: Prepare an escrow action to sign
    question: How do I prepare a capture or release action on an escrow?
  - id: confirm_escrow_action_escrow__escrowId__actions__idempotencyKey__confirm_post
    intent: Submit a signature for an escrow action
    question: How do I sign off on an escrow action that's been prepared?
  phrasing_ops: 6
  slug: hevn-inc-escrow-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: Emulate funding and lifecycle events in the sandbox environment.
  name: Hevn Sandbox API
  slug: hevn-inc-sandbox-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: Quote, create, authorize and track incoming or outgoing transfers.
  name: Hevn Transfers API
  phrasing_intents:
  - id: create_payout_payouts_post
    intent: Create an outgoing transfer to a contact
    question: How do I send money to a contact without creating a contact first?
  - id: preview_payout_payouts_preview_post
    intent: Preview an outgoing transfer quote
    question: What would an outgoing transfer to a contact cost, including fees?
  - id: confirm_payout_payouts__payoutId__confirm_post
    intent: Authorize an outgoing transfer
    question: How do I sign and fund an outgoing transfer I already approved?
  - id: read_payout_payouts__payoutId__get
    intent: Retrieve an outgoing transfer
    question: Has my outgoing transfer been paid yet?
  - id: create_swap_swaps_post
    intent: Move money between my own accounts
    question: How do I move funds from one of my own accounts to another?
  - id: preview_swap_swaps_preview_post
    intent: Price a move between my own accounts
    question: What is the best route and price for moving money between two of my accounts?
  - id: confirm_swap_swaps__swapId__confirm_post
    intent: Authorize a move between my own accounts
    question: How do I sign and settle a swap between my own accounts?
  - id: read_swap_swaps__swapId__get
    intent: Retrieve a move between my own accounts
    question: Has my swap between my own accounts settled?
  phrasing_ops: 11
  slug: hevn-inc-transfers-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: Collect business-applicant and related-individual information, inspect requirements, and complete a verification submission for review.
  name: Hevn Verification API
  phrasing_intents:
  - id: write_kyb_client_kyb_put
    intent: Save business verification information
    question: How do I save the business applicant and its people into the verification submission?
  - id: read_kyb_client_kyb_get
    intent: Review the business verification submission
    question: What information is still missing from our business verification?
  - id: complete_kyb_client_kyb_complete_post
    intent: Submit the verification submission for review
    question: How do I send our business verification for compliance review?
  phrasing_ops: 3
  slug: hevn-inc-verification-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: Discover payment methods and create persistent receiving account details.
  name: Hevn virtual accounts API
  phrasing_intents:
  - id: list_rails_banks_get
    intent: List virtual accounts and payment methods
    question: Which virtual accounts and payment methods are available to my account?
  - id: open_rail_banks_post
    intent: Request a virtual account
    question: How do I open a virtual account for a payment method?
  - id: read_rail_banks__rail__get
    intent: Retrieve a virtual account
    question: What are the receiving details of a virtual account?
  - id: read_rail_requirements_banks__rail__requirements_get
    intent: Check what a virtual account still needs
    question: What still needs to be provided before a virtual account opens?
  - id: read_rail_rate_banks__rail__rate_get
    intent: Get a virtual account's conversion rate
    question: What conversion rate and fee does a virtual account charge?
  - id: read_rail_banks__product__get
    intent: Retrieve a virtual account by region
    question: How do I get a virtual account that delivers to a specific external account?
  - id: read_rail_rate_banks__product__rate_get
    intent: Get the receiving conversion rate for a product
    question: What is the indicative conversion rate for incoming payments on a particular product?
  phrasing_ops: 7
  slug: hevn-inc-virtual-accounts-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: Register addresses a client holds on supported networks to receive and pay USDC through, and open sub accounts of your own account that hold USDC or RD.
  name: HEVN Inc client accounts API
  phrasing_intents:
  - id: list_accounts_client_accounts_get
    intent: List a client's accounts
    question: Which external and sub accounts does a client hold?
  - id: create_account_client_accounts_post
    intent: Add an external account for a client
    question: How do I register a receiving address for a client on Base?
  - id: read_account_client_accounts__accountId__get
    intent: Retrieve one client account
    question: What are the details of one of a client's accounts?
  - id: archive_account_client_accounts__accountId__delete
    intent: Archive a client's external account
    question: How do I archive an external account and close its receiving accounts?
  phrasing_ops: 4
  slug: hevn-inc-client-accounts-api
- baseURL: https://api.hevn.finance
  baseurl_source: declared
  description: The 2 FA API from HEVN Inc, for 2 fa.
  name: HEVN Inc 2 FA API
  phrasing_intents:
  - id: get_totp_status_api_v1_user_2fa_status_get
    intent: Check whether 2FA is enabled
    question: Is two-factor authentication turned on for my account?
  - id: setup_totp_api_v1_user_2fa_setup_post
    intent: Generate a TOTP secret and QR code
    question: How do I set up two-factor authentication with a QR code?
  - id: activate_totp_api_v1_user_2fa_activate_post
    intent: Activate 2FA with the first code
    question: How do I turn on 2FA after scanning the QR code?
  - id: disable_totp_api_v1_user_2fa_delete
    intent: Disable 2FA with the current code
    question: How do I turn off two-factor authentication?
  - id: regenerate_recovery_codes_api_v1_user_2fa_recovery_codes_post
    intent: Regenerate recovery codes
    question: How do I get new recovery codes for 2FA?
  - id: get_totp_status_package_alias_api_v1_auth_user_2fa_status_get
    intent: Check 2FA status via the auth alias
    question: Is 2FA enabled on my account through the auth user path?
  - id: setup_totp_package_alias_api_v1_auth_user_2fa_setup_post
    intent: Generate a TOTP secret via the auth alias
    question: Can I set up 2FA through the auth user alias?
  - id: activate_totp_package_alias_api_v1_auth_user_2fa_activate_post
    intent: Activate 2FA via the auth alias
    question: How do I activate 2FA using the auth user alias?
  phrasing_ops: 10
  slug: hevn-inc-2-fa-api
- baseURL: https://api.hevn.finance
  baseurl_source: declared
  description: The Auth API from HEVN Inc, for auth.
  name: HEVN Inc Auth API
  phrasing_intents:
  - id: auth_start_api_v1_auth_start_post
    intent: Start email-based authentication
    question: How do I start a login by sending an email OTP?
  - id: auth_email_otp_api_v1_auth_email_otp_post
    intent: Verify the email OTP
    question: How do I confirm the six-digit code sent to my email?
  - id: auth_totp_api_v1_auth_totp_post
    intent: Verify a TOTP code
    question: How do I finish two-factor authentication with a TOTP code?
  - id: submit_signed_jwt_api_v1_auth_submit_signed_jwt_post
    intent: Submit a TEE-signed JWT attestation
    question: How do I prove my device is a trusted execution environment?
  - id: auth_complete_api_v1_auth_post
    intent: Complete the multi-step login
    question: How do I get a refresh token once all steps are done?
  - id: auth_privy_api_v1_auth_privy_post
    intent: Authenticate via a Privy embedded wallet
    question: How do I log in with my embedded wallet signature?
  - id: refresh_session_api_v1_auth_refresh_post
    intent: Exchange a refresh token for a session token
    question: How do I get a short-lived session token using a refresh token?
  - id: start_challenge_auth_challenge_post
    intent: Start a developer-key login challenge
    question: How do I start a login with a developer key and sign the challenge?
  phrasing_ops: 10
  slug: hevn-inc-auth-api
- baseURL: https://api.hevn.finance
  baseurl_source: declared
  description: The Documents API from HEVN Inc, for documents.
  name: HEVN Inc Documents API
  phrasing_intents:
  - id: list_uploaded_documents_legacy_api_v1_b2b_documents_get
    intent: List uploaded documents (legacy v1)
    question: How do I list uploaded documents on the older v1 B2B endpoint?
  - id: download_document_api_v1_documents_download__document_id__get
    intent: Download a document by signed token
    question: How do I download a document using its signed download token?
  - id: upload_document_api_v1_documents_upload_post
    intent: Upload a document to storage
    question: How do I upload a scanned document to storage and get its id?
  - id: list_uploaded_documents_api_v1_documents_get
    intent: List uploaded documents
    question: Which documents have I uploaded?
  - id: update_document_content_api_v1_documents__document_id__content_put
    intent: Save extracted content for a document
    question: How do I save the extracted fields from a document?
  - id: create_signing_document_api_v1_documents_create_post
    intent: Create a document for e-signing
    question: How do I create a document for electronic signing?
  - id: list_uploaded_documents_legacy_package_alias_api_v1_kyb_b2b_documents_get
    intent: List uploaded documents (legacy KYB)
    question: How do I list KYB uploaded documents on the legacy endpoint?
  - id: upload_document_documents_post
    intent: Upload a document to a slot
    question: How do I upload a file to a KYB slot and get its upload id?
  phrasing_ops: 9
  slug: hevn-inc-documents-api
- baseURL: https://api.hevn.finance/api/v1
  baseurl_source: declared
  description: The Transactions API from HEVN Inc, for transactions.
  name: HEVN Inc Transactions API
  phrasing_intents:
  - id: sync_transactions_transactions_sync_post
    intent: Refresh the ledger from bank sources
    question: How do I make a transfer made elsewhere show up in my ledger before I read it?
  - id: list_transactions_transactions_get
    intent: List transactions, newest first
    question: Can I list only the transactions that went into a particular bank account?
  - id: read_summary_transactions_summary_get
    intent: Get inflow and outflow totals
    question: How much money came in versus went out for a given tag?
  - id: export_transactions_transactions_export_get
    intent: Export transactions as CSV, XLSX or PDF
    question: Can I export transactions as a statement or confirmation?
  - id: read_transaction_transactions__transactionId__get
    intent: Get one transaction with counterparties
    question: How do I see the full details of one transaction, including counterparties?
  - id: export_transactions_api_v1_transactions_export_get
    intent: Export transactions as CSV or XLSX
    question: Can I export all my transactions as a CSV file?
  - id: get_transactions_api_v1_transactions_get
    intent: List my latest transactions
    question: What are my most recent transactions?
  - id: get_transactions_breakdown_api_v1_transactions_breakdown_get
    intent: Break down transaction volume by tag or type
    question: Which tags or transaction types make up most of my volume?
  phrasing_ops: 14
  slug: hevn-inc-transactions-api
artifact_total: 241
collections:
- collection_type: open
  name: HEVN 2FA API
  slug: open-hevn-inc-2fa-api
- collection_type: open
  name: HEVN 2FA Activity API
  slug: open-hevn-inc-activity-api
- collection_type: open
  name: HEVN 2FA apps API
  slug: open-hevn-inc-apps-api
- collection_type: open
  name: HEVN 2FA apps-transfer API
  slug: open-hevn-inc-apps-transfer-api
- collection_type: open
  name: HEVN 2FA auth API
  slug: open-hevn-inc-auth-api
- collection_type: open
  name: HEVN 2FA B2B API
  slug: open-hevn-inc-b2b-api
- collection_type: open
  name: HEVN 2FA Balance API
  slug: open-hevn-inc-balance-api
- collection_type: open
  name: HEVN 2FA Banks API
  slug: open-hevn-inc-banks-api
- collection_type: open
  name: HEVN 2FA Cards API
  slug: open-hevn-inc-cards-api
- collection_type: open
  name: HEVN 2FA Chat API
  slug: open-hevn-inc-chat-api
- collection_type: open
  name: HEVN 2FA contracts API
  slug: open-hevn-inc-contracts-api
- collection_type: open
  name: HEVN 2FA Devices API
  slug: open-hevn-inc-devices-api
- collection_type: open
  name: HEVN 2FA documents API
  slug: open-hevn-inc-documents-api
- collection_type: open
  name: HEVN 2FA Exports API
  slug: open-hevn-inc-exports-api
- collection_type: open
  name: HEVN 2FA Health API
  slug: open-hevn-inc-health-api
- collection_type: open
  name: HEVN 2FA Incorporate API
  slug: open-hevn-inc-incorporate-api
- collection_type: open
  name: HEVN 2FA invoices API
  slug: open-hevn-inc-invoices-api
- collection_type: open
  name: HEVN 2FA kyb API
  slug: open-hevn-inc-kyb-api
- collection_type: open
  name: HEVN 2FA mcp API
  slug: open-hevn-inc-mcp-api
- collection_type: open
  name: HEVN 2FA Merchant API
  slug: open-hevn-inc-merchant-api
- collection_type: open
  name: HEVN 2FA Public API
  slug: open-hevn-inc-public-api
- collection_type: open
  name: HEVN 2FA Root API
  slug: open-hevn-inc-root-api
- collection_type: open
  name: HEVN 2FA team API
  slug: open-hevn-inc-team-api
- collection_type: open
  name: HEVN 2FA tee API
  slug: open-hevn-inc-tee-api
- collection_type: open
  name: HEVN 2FA tee-local API
  slug: open-hevn-inc-tee-local-api
- collection_type: open
  name: HEVN 2FA Transactions API
  slug: open-hevn-inc-transactions-api
- collection_type: open
  name: HEVN 2FA User API
  slug: open-hevn-inc-user-api
- collection_type: open
  name: HEVN 2FA Utils API
  slug: open-hevn-inc-utils-api
- collection_type: open
  name: HEVN 2FA Wallet API
  slug: open-hevn-inc-wallet-api
- collection_type: open
  name: HEVN 2FA Webhook API
  slug: open-hevn-inc-webhook-api
- collection_type: open
  name: HEVN 2FA Xero API
  slug: open-hevn-inc-xero-api
common:
- group: build
  href: https://artifacts.apis.io/hevn-inc/mcp/hevn-inc-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hevn-inc-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hevn-inc/well-known/hevn-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hevn-inc-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hevn-inc/agentic-access/hevn-inc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hevn-inc-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hevn-inc/finops/hevn-inc-finops.yml
  title: ''
  type: FinOps
  url: finops/hevn-inc-finops.yml
- group: design
  href: https://artifacts.apis.io/hevn-inc/rules/hevn-inc-rules.yml
  title: ''
  type: Spectral
  url: rules/hevn-inc-rules.yml
- group: design
  href: https://artifacts.apis.io/hevn-inc/json-ld/hevn-inc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hevn-inc-context.jsonld
- group: design
  href: https://artifacts.apis.io/hevn-inc/vocabulary/hevn-inc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hevn-inc-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/hevn-inc/changelog/hevn-inc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hevn-inc-changelog.yml
- group: start
  href: https://artifacts.apis.io/hevn-inc/sandbox/hevn-inc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hevn-inc-sandbox.yml
- group: other
  href: https://artifacts.apis.io/hevn-inc/a2a/hevn-inc-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hevn-inc-a2a.yml
- group: other
  href: https://artifacts.apis.io/hevn-inc/hosts/hevn-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hevn-inc-hosts.yml
- group: build
  href: https://artifacts.apis.io/hevn-inc/integrations/hevn-inc-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hevn-inc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hevn-inc/vendors/hevn-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hevn-inc-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://gethevn.com/team/peter-volnov
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gethevn.com/developers/changelog
- group: company
  title: ''
  type: Blog
  url: https://gethevn.com/blog
- group: operate
  href: https://artifacts.apis.io/hevn-inc/rate-limits/hevn-inc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hevn-inc-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://gethevn.com/pricing
- group: commercial
  href: https://artifacts.apis.io/hevn-inc/plans/hevn-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hevn-inc-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hevn-inc/capabilities/hevn-inc-capability-edges.yml
  title: Hevn Inc Business Capability Map
  type: CapabilityMap
  url: capabilities/hevn-inc-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hevninc.mintlify.app/
- group: docs
  title: ''
  type: Documentation
  url: https://hevninc.mintlify.app/
- group: docs
  title: ''
  type: APIReference
  url: https://hevninc.mintlify.app/api-reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://hevninc.mintlify.app/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hevn-inc
- group: start
  title: ''
  type: SignUp
  url: https://app.gethevn.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gethevn.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gethevn.com/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://gethevn.com
- group: docs
  href: https://artifacts.apis.io/hevn-inc/openapi/_original/hevn-inc-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/hevn-inc-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/hevn-inc/llms/hevn-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hevn-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/hevn-inc/mcp/hevn-inc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hevn-inc-mcp.yml
- group: build
  href: https://artifacts.apis.io/hevn-inc/packages/hevn-inc-packages.yml
  title: ''
  type: Packages
  url: packages/hevn-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/hevn-inc/packages/hevn-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/hevn-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/hevn-inc/cli/hevn-inc-cli.yml
  title: ''
  type: CLI
  url: cli/hevn-inc-cli.yml
- group: auth
  href: https://artifacts.apis.io/hevn-inc/authentication/hevn-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hevn-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/hevn-inc/conventions/hevn-inc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hevn-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/hevn-inc/conventions/hevn-inc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hevn-inc-conventions.yml
- group: design
  href: https://artifacts.apis.io/hevn-inc/errors/hevn-inc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hevn-inc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hevn-inc/lifecycle/hevn-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hevn-inc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hevn-inc/conformance/hevn-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hevn-inc-conformance.yml
- group: other
  href: https://artifacts.apis.io/hevn-inc/overlays/hevn-inc-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hevn-inc-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/hevn-inc/data-model/hevn-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hevn-inc-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hevn-inc/security/hevn-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hevn-inc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hevn-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/hevn-inc/terms/hevn-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hevn-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hevn-inc/privacy/hevn-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hevn-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hevn-inc/eligibility/hevn-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hevn-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hevn-inc/ai-preferences/hevn-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hevn-inc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hevn-inc/data-license/hevn-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hevn-inc-data-license.yml
created: '2026-07-17'
description: 'HEVN Inc (Y Combinator S26) is a fintech platform that lets non-US companies operate in USD without a US entity. It opens named virtual business accounts with sponsor banks across the US, Europe, the UK, the UAE, Latin America, and Puerto Rico, issues zero-FX USD business cards, and moves money across ACH, SEPA, SWIFT, and UAE FTS rails as well as USDC stablecoin rails on Base. HEVN is agent-first: its REST API, first-party CLI (hevn-cli), and hosted MCP server expose account, contact, transfer, invoice, contract, card, and KYB operations to AI coding agents, guarded by per-API-key spend permissions and idempotency keys.'
finops:
- has_sources: true
  method: derived
  name: HEVN Inc Finops
  primary_unit: account plan
  service_category: ''
  slug: hevn-inc-finops
  template: false
image: https://app.gethevn.com/apple-touch-icon.png
json_schemas:
- name: AlignWebhookEvent
  property_count: 5
  slug: hevn-inc-align-webhook-event
- name: ApiAppDetailResponse
  property_count: 9
  slug: hevn-inc-api-app-detail-response
- name: ApiAppResponse
  property_count: 7
  slug: hevn-inc-api-app-response
- name: ApiKeyListResponse
  property_count: 10
  slug: hevn-inc-api-key-list-response
- name: AttestateJwtRequest
  property_count: 2
  slug: hevn-inc-app-routers-security-tee-attestate-jwt-request
- name: AttestateJwtResponse
  property_count: 5
  slug: hevn-inc-app-routers-security-tee-attestate-jwt-response
- name: AttestateJwtRequest
  property_count: 3
  slug: hevn-inc-app-routers-security-tee-local-attestate-jwt-request
- name: AttestateJwtResponse
  property_count: 5
  slug: hevn-inc-app-routers-security-tee-local-attestate-jwt-response
- name: ApiKeyResponse
  property_count: 7
  slug: hevn-inc-app-schemas-routers-apps-api-key-response
- name: ApiKeyCreateRequest
  property_count: 3
  slug: hevn-inc-app-schemas-routers-security-mcp-api-key-create-request
- name: ApiKeyResponse
  property_count: 10
  slug: hevn-inc-app-schemas-routers-security-mcp-api-key-response
- name: ChatResponse
  property_count: 7
  slug: hevn-inc-app-schemas-routers-user-user-chat-response
- name: AppTransferContext
  property_count: 5
  slug: hevn-inc-app-transfer-context
- name: AppTransferResponse
  property_count: 1
  slug: hevn-inc-app-transfer-response
- name: ApplyIncorporateRequest
  property_count: 3
  slug: hevn-inc-apply-incorporate-request
- name: ApproveContractRequest
  property_count: 3
  slug: hevn-inc-approve-contract-request
- name: AppsMeResponse
  property_count: 7
  slug: hevn-inc-apps-me-response
- name: AvailableSpacesResponse
  property_count: 1
  slug: hevn-inc-available-spaces-response
- name: BalanceResponse
  property_count: 4
  slug: hevn-inc-balance-response
- name: BankPayinQuoteRequest
  property_count: 3
  slug: hevn-inc-bank-payin-quote-request
- name: BankPayinQuoteResponse
  property_count: 13
  slug: hevn-inc-bank-payin-quote-response
- name: BankPayinQuoteSubmitResponse
  property_count: 4
  slug: hevn-inc-bank-payin-quote-submit-response
- name: BankPreApproveResponse
  property_count: 5
  slug: hevn-inc-bank-pre-approve-response
- name: BankResponse
  property_count: 20
  slug: hevn-inc-bank-response
- name: BanksListResponse
  property_count: 3
  slug: hevn-inc-banks-list-response
- name: BicInfoResponse
  property_count: 9
  slug: hevn-inc-bic-info-response
- name: CardDetailsResponse
  property_count: 3
  slug: hevn-inc-card-details-response
- name: CardResponse
  property_count: 10
  slug: hevn-inc-card-response
- name: CardRevealRequest
  property_count: 2
  slug: hevn-inc-card-reveal-request
- name: CardsListResponse
  property_count: 5
  slug: hevn-inc-cards-list-response
- name: CardsPreApproveResponse
  property_count: 4
  slug: hevn-inc-cards-pre-approve-response
- name: ChainListView
  property_count: 1
  slug: hevn-inc-chain-list-view
- name: ChallengeRequest
  property_count: 5
  slug: hevn-inc-challenge-request
- name: ChallengeResponse
  property_count: 3
  slug: hevn-inc-challenge-response
- name: ChallengeTokenRequest
  property_count: 3
  slug: hevn-inc-challenge-token-request
- name: ChatCreateRequest
  property_count: 1
  slug: hevn-inc-chat-create-request
- name: ChatMessageRequest
  property_count: 2
  slug: hevn-inc-chat-message-request
- name: ChatMessageResponse
  property_count: 7
  slug: hevn-inc-chat-message-response
- name: ClientAccountView
  property_count: 9
  slug: hevn-inc-client-account-view
- name: ClientBalanceView
  property_count: 4
  slug: hevn-inc-client-balance-view
- name: ClientCreateRequest
  property_count: 4
  slug: hevn-inc-client-create-request
- name: ClientExternalAccountRequest
  property_count: 4
  slug: hevn-inc-client-external-account-request
- name: ClientProfileRequest
  property_count: 2
  slug: hevn-inc-client-profile-request
- name: ClientResponse
  property_count: 12
  slug: hevn-inc-client-response
- name: ClientSubAccountRequest
  property_count: 3
  slug: hevn-inc-client-sub-account-request
- name: ContactCapabilitiesResponse
  property_count: 4
  slug: hevn-inc-contact-capabilities-response
- name: ContactCreateRequest
  property_count: 8
  slug: hevn-inc-contact-create-request
- name: ContactResponse
  property_count: 10
  slug: hevn-inc-contact-response
- name: ContactUpdateRequest
  property_count: 8
  slug: hevn-inc-contact-update-request
- name: ContractResponse
  property_count: 28
  slug: hevn-inc-contract-response
- name: CreateContractRequest
  property_count: 16
  slug: hevn-inc-create-contract-request
- name: CreateInvoiceFromContractRequest
  property_count: 6
  slug: hevn-inc-create-invoice-from-contract-request
- name: CreateInvoiceRequest
  property_count: 17
  slug: hevn-inc-create-invoice-request
- name: CreateUploadedInvoiceRequest
  property_count: 12
  slug: hevn-inc-create-uploaded-invoice-request
- name: DeviceResponse
  property_count: 8
  slug: hevn-inc-device-response
- name: DocumentDraftInfo
  property_count: 7
  slug: hevn-inc-document-draft-info
- name: DocumentResponse
  property_count: 5
  slug: hevn-inc-document-response
- name: DocumentUploadRequest
  property_count: 4
  slug: hevn-inc-document-upload-request
- name: DocumentVerifyResponse
  property_count: 5
  slug: hevn-inc-document-verify-response
- name: EncryptionKeyResponse
  property_count: 1
  slug: hevn-inc-encryption-key-response
- name: EscrowView
  property_count: 15
  slug: hevn-inc-escrow-view
- name: FirmaCreateDocumentRequest
  property_count: 4
  slug: hevn-inc-firma-create-document-request
- name: FirmaCreateDocumentResponse
  property_count: 7
  slug: hevn-inc-firma-create-document-response
- name: GenerateContractDocumentResponse
  property_count: 6
  slug: hevn-inc-generate-contract-document-response
- name: GoogleCertsResponse
  property_count: 3
  slug: hevn-inc-google-certs-response
- name: IbanInfoResponse
  property_count: 6
  slug: hevn-inc-iban-info-response
- name: ImportIbanSepaData
  property_count: 9
  slug: hevn-inc-import-iban-sepa-data
- name: ImportWalletRequest
  property_count: 6
  slug: hevn-inc-import-wallet-request
- name: InviteRequest
  property_count: 2
  slug: hevn-inc-invite-request
- name: InvoiceResponse
  property_count: 23
  slug: hevn-inc-invoice-response
- name: InvoiceShareLinkResponse
  property_count: 3
  slug: hevn-inc-invoice-share-link-response
- name: KybDocumentUpload
  property_count: 5
  slug: hevn-inc-kyb-document-upload
- name: KybDraftRequest
  property_count: 3
  slug: hevn-inc-kyb-draft-request
- name: KybDraftResponse
  property_count: 13
  slug: hevn-inc-kyb-draft-response
- name: KybSubmitResponse
  property_count: 4
  slug: hevn-inc-kyb-submit-response
- name: KycStatusResponse
  property_count: 11
  slug: hevn-inc-kyc-status-response
- name: McpTransactionResponse
  property_count: 6
  slug: hevn-inc-mcp-transaction-response
- name: McpTransferContext
  property_count: 5
  slug: hevn-inc-mcp-transfer-context
- name: NearCallRequest
  property_count: 3
  slug: hevn-inc-near-call-request
- name: NearCallResponse
  property_count: 2
  slug: hevn-inc-near-call-response
- name: NotificationListResponse
  property_count: 2
  slug: hevn-inc-notification-list-response
- name: OnchainWalletResponse
  property_count: 9
  slug: hevn-inc-onchain-wallet-response
- name: Page[ClientAccountView]
  property_count: 2
  slug: hevn-inc-page-client-account-view
- name: Page[ClientResponse]
  property_count: 2
  slug: hevn-inc-page-client-response
- name: Page[ContactResponse]
  property_count: 2
  slug: hevn-inc-page-contact-response
- name: Page[TransactionView]
  property_count: 2
  slug: hevn-inc-page-transaction-view
- name: ParseIbanTextRequest
  property_count: 1
  slug: hevn-inc-parse-iban-text-request
- name: PasskeyResponse
  property_count: 10
  slug: hevn-inc-passkey-response
- name: PayProductRequest
  property_count: 8
  slug: hevn-inc-pay-product-request
- name: PayinInstructionsView
  property_count: 13
  slug: hevn-inc-payin-instructions-view
- name: PaymasterRawRequest
  property_count: 1
  slug: hevn-inc-paymaster-raw-request
- name: PaymasterRawResponse
  property_count: 10
  slug: hevn-inc-paymaster-raw-response
- name: PaymentTransactionResponse
  property_count: 13
  slug: hevn-inc-payment-transaction-response
- name: PayoutCreateRequest
  property_count: 9
  slug: hevn-inc-payout-create-request
- name: PayoutQuoteDryRunRequest
  property_count: 5
  slug: hevn-inc-payout-quote-dry-run-request
- name: PayoutReadResponse
  property_count: 12
  slug: hevn-inc-payout-read-response
- name: PayoutResponse
  property_count: 10
  slug: hevn-inc-payout-response
- name: PayoutStatusResponse
  property_count: 7
  slug: hevn-inc-payout-status-response
- name: PlatformKybResponse
  property_count: 5
  slug: hevn-inc-platform-kyb-response
- name: PlatformKybSubmitResponse
  property_count: 4
  slug: hevn-inc-platform-kyb-submit-response
- name: PlatformKybWriteRequest
  property_count: 3
  slug: hevn-inc-platform-kyb-write-request
- name: PlatformKybWriteResponse
  property_count: 3
  slug: hevn-inc-platform-kyb-write-response
- name: PrepareContractDocumentResponse
  property_count: 5
  slug: hevn-inc-prepare-contract-document-response
- name: ProductCreateRequest
  property_count: 14
  slug: hevn-inc-product-create-request
- name: ProductResponse
  property_count: 19
  slug: hevn-inc-product-response
- name: ProductUpdateRequest
  property_count: 15
  slug: hevn-inc-product-update-request
- name: ProofTokenRequest
  property_count: 5
  slug: hevn-inc-proof-token-request
- name: PublicInvoiceResponse
  property_count: 16
  slug: hevn-inc-public-invoice-response
- name: PublicKeyResponse
  property_count: 1
  slug: hevn-inc-public-key-response
- name: PublicProductResponse
  property_count: 14
  slug: hevn-inc-public-product-response
- name: PushTokenRequest
  property_count: 2
  slug: hevn-inc-push-token-request
- name: RailListView
  property_count: 1
  slug: hevn-inc-rail-list-view
- name: RailRateView
  property_count: 4
  slug: hevn-inc-rail-rate-view-2
- name: RailRateView
  property_count: 4
  slug: hevn-inc-rail-rate-view
- name: RailRequirementsView
  property_count: 8
  slug: hevn-inc-rail-requirements-view
- name: RailView
  property_count: 15
  slug: hevn-inc-rail-view-2
- name: RailView
  property_count: 11
  slug: hevn-inc-rail-view
- name: RateResponse
  property_count: 3
  slug: hevn-inc-rate-response
- name: RateView
  property_count: 4
  slug: hevn-inc-rate-view
- name: RtnLiteInfoResponse
  property_count: 3
  slug: hevn-inc-rtn-lite-info-response
- name: SandboxCreditResponse
  property_count: 14
  slug: hevn-inc-sandbox-credit-response
- name: SandboxDepositRequest
  property_count: 5
  slug: hevn-inc-sandbox-deposit-request
- name: SandboxKybStatusRequest
  property_count: 2
  slug: hevn-inc-sandbox-kyb-status-request
- name: SandboxPayoutResponse
  property_count: 8
  slug: hevn-inc-sandbox-payout-response
- name: SandboxTreasuryResponse
  property_count: 5
  slug: hevn-inc-sandbox-treasury-response
- name: SessionResponse
  property_count: 3
  slug: hevn-inc-session-response
- name: SetCardLimitRequest
  property_count: 4
  slug: hevn-inc-set-card-limit-request
- name: StatusResponse
  property_count: 1
  slug: hevn-inc-status-response
- name: SubmitPayoutQuoteRequest
  property_count: 6
  slug: hevn-inc-submit-payout-quote-request
- name: SubmitPayoutQuoteResponse
  property_count: 5
  slug: hevn-inc-submit-payout-quote-response
- name: SwapReadResponse
  property_count: 10
  slug: hevn-inc-swap-read-response
- name: SwapResponse
  property_count: 10
  slug: hevn-inc-swap-response
- name: TeamAddRequest
  property_count: 1
  slug: hevn-inc-team-add-request
- name: TeamListResponse
  property_count: 1
  slug: hevn-inc-team-list-response
- name: TeamMemberResponse
  property_count: 7
  slug: hevn-inc-team-member-response
- name: TokenResponse
  property_count: 4
  slug: hevn-inc-token-response
- name: TotpActivateResponse
  property_count: 2
  slug: hevn-inc-totp-activate-response
- name: TotpDisableRequest
  property_count: 1
  slug: hevn-inc-totp-disable-request
- name: TotpSetupResponse
  property_count: 2
  slug: hevn-inc-totp-setup-response
- name: TotpStatusResponse
  property_count: 2
  slug: hevn-inc-totp-status-response
- name: TotpVerifyRequest
  property_count: 1
  slug: hevn-inc-totp-verify-request
- name: TransactionAttachment
  property_count: 4
  slug: hevn-inc-transaction-attachment
- name: TransactionBreakdownSeriesResponse
  property_count: 3
  slug: hevn-inc-transaction-breakdown-series-response
- name: TransactionDetailResponse
  property_count: 25
  slug: hevn-inc-transaction-detail-response
- name: TransactionDetailView
  property_count: 18
  slug: hevn-inc-transaction-detail-view
- name: TransactionSummaryView
  property_count: 8
  slug: hevn-inc-transaction-summary-view
- name: UniversalQuoteResponse
  property_count: 18
  slug: hevn-inc-universal-quote-response
- name: UniversalTransactionResponse
  property_count: 15
  slug: hevn-inc-universal-transaction-response
- name: UpdateContractRequest
  property_count: 6
  slug: hevn-inc-update-contract-request
- name: UploadedDocumentListResponse
  property_count: 1
  slug: hevn-inc-uploaded-document-list-response
- name: UserAddress
  property_count: 6
  slug: hevn-inc-user-address
- name: UserCreateRequest
  property_count: 13
  slug: hevn-inc-user-create-request
- name: UserResponse
  property_count: 22
  slug: hevn-inc-user-response
- name: WalletCreateRequest
  property_count: 4
  slug: hevn-inc-wallet-create-request
- name: WebhookAckResponse
  property_count: 1
  slug: hevn-inc-webhook-ack-response
- name: XeroExportRequest
  property_count: 5
  slug: hevn-inc-xero-export-request
- name: XeroExportResult
  property_count: 3
  slug: hevn-inc-xero-export-result
- name: XeroStatusResponse
  property_count: 2
  slug: hevn-inc-xero-status-response
jsonld:
- class_count: 120
  name: Hevn Inc Context
  property_count: 251
  slug: hevn-inc-context
layout: provider
mcp_servers:
- description: HEVN ships a first-party MCP server through its CLI. `hevn mcp install` wires the HEVN command surface into MCP coding agents (Claude Code, Codex, Cursor); `hevn mcp serve` runs the server. The MCP to
  name: HEVN Inc MCP Server
  slug: hevn
modified: '2026-10-06'
name: HEVN Inc
nav: Providers
network: true
overview: 'HEVN Inc publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Activity API, Apps API, Apps Transfer API, and 37 more. Tagged areas include Company, Financial Services, Fintech, Banking, and Payments.


  The HEVN Inc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HEVN Inc''s developer surface includes changelog, sandbox, engineering blog, pricing, documentation, API reference, getting-started guide, and 43 more developer resources.'
plans:
- name: HEVN Inc Plans Pricing
  plan_count: 3
  slug: hevn-inc-plans-pricing
- name: HEVN Inc Price Estimates
  plan_count: 0
  slug: hevn-inc-price-estimates
random_paper: 32
rate_limits:
- limit_count: 1
  name: HEVN Inc Rate Limits
  slug: hevn-inc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: HEVN Inc API Rules
  rule_count: 55
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 14
  slug: hevn-inc-rules
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 20.4
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 63.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.64
  coverage:
    artifact_dirs: 47
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 76.2
    discoverability: 78.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 20.0
      total: 40
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/hevn-inc/hevn-inc-2026-07-25T221107.png
security:
- kind: authentication
  name: HEVN Inc Authentication
  slug: hevn-inc-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: HEVN Inc Domain Security
  slug: hevn-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: transfer-usdc-with-an-mcp-agent
  slug: hevn-inc-agent-transfer-usdc
  url: https://artifacts.apis.io/hevn-inc/skills/hevn-inc-agent-transfer-usdc.md
- name: create-an-invoice-and-pay-it
  slug: hevn-inc-invoice-and-pay
  url: https://artifacts.apis.io/hevn-inc/skills/hevn-inc-invoice-and-pay.md
slug: hevn-inc
tags:
- Company
- Financial Services
- Fintech
- Banking
- Payments
- Stablecoins
- USDC
- Cross-Border Payments
- Business Accounts
- MCP
- Agents
website: https://gethevn.com
---
