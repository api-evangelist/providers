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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 70
  human_in_the_loop: 1
  name: Tribe Payments Agentic Access
  operation_count: 102
  slug: tribe-payments-agentic-access
  summary_line: 102 operations · 70 acting · 1 human-in-the-loop
api_count: 15
apis:
- description: Program Manager API (v1.2) for card issuers to interact with Tribe's ISAAC issuer-processing platform - issuing cards, managing programs and cardholders, and processing card transactions. Documented i
  name: Issuer Processor - Program Manager API (PM API)
  slug: issuer-program-manager-api
- description: Transaction Authorization Interface (v1.2) that sends webhook messages to issuers with the latest information about card-transaction status changes and system events on Tribe's ISAAC platform. Documen
  name: Issuer Processor - Transaction Authorization Interface (TAI API)
  slug: issuer-transaction-authorization-api
- description: Acquirer API (ACAPI, v1) for Tribe's acquiring-processor platform, covering acquirer-side transaction processing and settlement. Documented in the Tribe developer portal; no downloadable OpenAPI is pu
  name: Acquiring Processor - Acquirer API (ACAPI)
  slug: acquirer-api
- description: Merchant API (MAPI, v1) for onboarding and managing merchants on Tribe's acquiring-processor platform. Documented in the Tribe developer portal as Markdown; no downloadable OpenAPI is published for th
  name: Acquiring Processor - Merchant API (MAPI)
  slug: acquirer-merchant-api
- description: Terminal API (TAPI, v2) for integrating physical payment terminals with Tribe's acquiring-processor platform. Documented in the Tribe developer portal; no downloadable OpenAPI is published for the cur
  name: Acquiring Processor - Terminal API (TAPI)
  slug: acquirer-terminal-api
- description: Tokenization API (TOKAPI, v1) for tokenizing card data within Tribe's acquiring-processor platform. Documented in the Tribe developer portal; no downloadable OpenAPI is published for the current versi
  name: Acquiring Processor - Tokenization API (TOKAPI)
  slug: acquirer-tokenization-api
- description: Payment Services API (v1) for Tribe's Bank Connect / Banking-as-a-Service product, enabling fintechs to embed banking and payment services. Documented in the Tribe developer portal; no downloadable Op
  name: Bank Connect - Payment Services API
  slug: bank-connect-payment-services-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The 3DS authentication required API from Tribe Payments — 1 operation(s) for 3ds authentication required.
  name: Tribe Payments 3DS authentication required API
  slug: tribe-payments-3ds-authentication-required-api
- baseURL: '%tpp_api_url%/tpp/v2'
  baseurl_source: spec
  description: Endpoints for confirming funds in the account.
  name: Tribe Payments Account API
  slug: tribe-payments-account-api
- description: The Accounts API from Tribe Payments — 4 operation(s) for accounts.
  name: Tribe Payments Accounts API
  slug: tribe-payments-accounts-api
- description: The App API from Tribe Payments — 4 operation(s) for app.
  name: Tribe Payments App API
  slug: tribe-payments-app-api
- baseURL: '%bank_api_url%/bank/v2'
  baseurl_source: spec
  description: The Authorization API from Tribe Payments — 3 operation(s) for authorization.
  name: Tribe Payments Authorization API
  slug: tribe-payments-authorization-api
- baseURL: '%tpp_api_url%/tpp/v2'
  baseurl_source: spec
  description: Endpoints for executing bulk payments.
  name: Tribe Payments Bulk payments API
  slug: tribe-payments-bulk-payments-api
- baseURL: '%tpp_api_url%/tpp/v2'
  baseurl_source: spec
  description: Some supported ASPSPs provide a more direct approach to some actions. Instead of retrieving prior user consent, actions can be executed directly, followed by an SCA confirmation in the next step. [Dir
  name: Tribe Payments Direct payments API
  slug: tribe-payments-direct-payments-api
- baseURL: '%tpp_api_url%/tpp/v2'
  baseurl_source: spec
  description: Endpoints for executing direct payments (without acquiring previous consent).
  name: Tribe Payments Direct payments without Bank API
  slug: tribe-payments-direct-payments-without-bank-api
- baseURL: /
  baseurl_source: spec
  description: The Event Data API from Tribe Payments — 6 operation(s) for event data.
  name: Tribe Payments Event Data API
  slug: tribe-payments-event-data-api
- description: The Funds API from Tribe Payments — 1 operation(s) for funds.
  name: Tribe Payments Funds API
  slug: tribe-payments-funds-api
- baseURL: '%tpp_api_url%/tpp/v2'
  baseurl_source: spec
  description: Endpoints for confirming funds in the account.
  name: Tribe Payments Funds confirmation API
  slug: tribe-payments-funds-confirmation-api
- baseURL: '%tpp_api_url%/tpp/v2'
  baseurl_source: spec
  description: Endpoints for interacting with the general data.
  name: Tribe Payments General API
  slug: tribe-payments-general-api
- baseURL: /
  baseurl_source: spec
  description: The Health Check API from Tribe Payments — 1 operation(s) for health check.
  name: Tribe Payments Health Check API
  slug: tribe-payments-health-check-api
- description: The Host API from Tribe Payments — 5 operation(s) for host.
  name: Tribe Payments Host API
  slug: tribe-payments-host-api
- baseURL: '%bank_api_url%/bank/v2'
  baseurl_source: spec
  description: The Performance API from Tribe Payments — 1 operation(s) for performance.
  name: Tribe Payments Performance API
  slug: tribe-payments-performance-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Prepare API from Tribe Payments — 1 operation(s) for prepare.
  name: Tribe Payments Prepare API
  slug: tribe-payments-prepare-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Prepare error API from Tribe Payments — 1 operation(s) for prepare error.
  name: Tribe Payments Prepare error API
  slug: tribe-payments-prepare-error-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Prepare success API from Tribe Payments — 1 operation(s) for prepare success.
  name: Tribe Payments Prepare success API
  slug: tribe-payments-prepare-success-api
- description: The Processor API from Tribe Payments — 5 operation(s) for processor.
  name: Tribe Payments Processor API
  slug: tribe-payments-processor-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Status API from Tribe Payments — 1 operation(s) for status.
  name: Tribe Payments Status API
  slug: tribe-payments-status-api
- baseURL: /
  baseurl_source: spec
  description: The User Actions Trigger API from Tribe Payments — 1 operation(s) for user actions trigger.
  name: Tribe Payments User Actions Trigger API
  slug: tribe-payments-user-actions-trigger-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Authorize API from Tribe Payments, for authorize.
  name: Tribe Payments Authorize API
  slug: tribe-payments-authorize-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Cancel API from Tribe Payments, for cancel.
  name: Tribe Payments Cancel API
  slug: tribe-payments-cancel-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Cancel recurring API from Tribe Payments, for cancel recurring.
  name: Tribe Payments Cancel recurring API
  slug: tribe-payments-cancel-recurring-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Capture API from Tribe Payments, for capture.
  name: Tribe Payments Capture API
  slug: tribe-payments-capture-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Credit API from Tribe Payments, for credit.
  name: Tribe Payments Credit API
  slug: tribe-payments-credit-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Disputes API from Tribe Payments, for disputes.
  name: Tribe Payments Disputes API
  slug: tribe-payments-disputes-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Incremental authorize API from Tribe Payments, for incremental authorize.
  name: Tribe Payments Incremental authorize API
  slug: tribe-payments-incremental-authorize-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Order Status API from Tribe Payments, for order status.
  name: Tribe Payments Order Status API
  slug: tribe-payments-order-status-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The P2P API from Tribe Payments, for p2p.
  name: Tribe Payments P2P API
  slug: tribe-payments-p2p-api
- baseURL: '%bank_api_url%/bank/v2'
  baseurl_source: spec
  description: The Payment API from Tribe Payments, for payment.
  name: Tribe Payments Payment API
  slug: tribe-payments-payment-api
- description: The Payments API from Tribe Payments, for payments.
  name: Tribe Payments Payments API
  slug: tribe-payments-payments-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Pre authorize API from Tribe Payments, for pre authorize.
  name: Tribe Payments Pre authorize API
  slug: tribe-payments-pre-authorize-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Process API from Tribe Payments, for process.
  name: Tribe Payments Process API
  slug: tribe-payments-process-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Processing accounts API from Tribe Payments, for processing accounts.
  name: Tribe Payments Processing accounts API
  slug: tribe-payments-processing-accounts-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Refund API from Tribe Payments, for refund.
  name: Tribe Payments Refund API
  slug: tribe-payments-refund-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Sale API from Tribe Payments, for sale.
  name: Tribe Payments Sale API
  slug: tribe-payments-sale-api
- baseURL: http://127.0.0.1:10010/v3
  baseurl_source: spec
  description: The Transactions API from Tribe Payments, for transactions.
  name: Tribe Payments Transactions API
  slug: tribe-payments-transactions-api
artifact_total: 149
asyncapis:
- description: ''
  name: Tribe Payments Webhooks
  slug: tribe-payments-webhooks
collections:
- collection_type: open
  name: Bank Webhooks API
  slug: open-tribe-payments-obb-bank-api-webhooks
- collection_type: open
  name: 'Open Banking: Bank API'
  slug: open-tribe-payments-obb-bank-api
- collection_type: open
  name: Payment Webhooks
  slug: open-tribe-payments-obb-tpp-api-webhooks
- collection_type: open
  name: 'Open Banking: TPP API v2'
  slug: open-tribe-payments-obb-tpp-api
- collection_type: open
  name: Merchant API Credit Card Callback
  slug: open-tribe-payments-trb-cc-api-merchant-api-credit-card-callback-v3
- collection_type: open
  name: Merchant API Credit Card
  slug: open-tribe-payments-trb-cc-api-merchant-api-credit-card-v3
- collection_type: open
  name: Merchant API Credit Card Token
  slug: open-tribe-payments-trb-cc-token-api-merchant-api-credit-card-token-v3
- collection_type: open
  name: Merchant API Credit Card Token Webhook
  slug: open-tribe-payments-trb-cc-token-api-merchant-api-credit-card-token-webhook-v3
- collection_type: open
  name: Merchant API HPP
  slug: open-tribe-payments-trb-hpp-api-merchant-api-hpp-v3
- collection_type: open
  name: Merchant API HPP Webhook
  slug: open-tribe-payments-trb-hpp-api-merchant-api-hpp-webhook-v3
- collection_type: open
  name: Device Directory API
  slug: open-tribe-payments-trb-isac-pos-tdd-device-api-openapi-device-directory-api-v3
- collection_type: open
  name: Merchant API
  slug: open-tribe-payments-trb-report-api-merchant-api-report-callback-v3
- collection_type: open
  name: Merchant API Report
  slug: open-tribe-payments-trb-report-api-merchant-api-report-v3
- collection_type: open
  name: API Collection
  slug: open-tribe-payments-trb-risk-monitor-client-api-webhooks
- collection_type: open
  name: API Collection
  slug: open-tribe-payments-trb-risk-monitor-client-api
common:
- group: design
  href: https://artifacts.apis.io/tribe-payments/rules/tribe-payments-rules.yml
  title: ''
  type: Spectral
  url: rules/tribe-payments-rules.yml
- group: design
  href: https://artifacts.apis.io/tribe-payments/json-ld/tribe-payments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tribe-payments-context.jsonld
- group: design
  href: https://artifacts.apis.io/tribe-payments/vocabulary/tribe-payments-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tribe-payments-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/tribe-payments/well-known/tribe-payments-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tribe-payments-support-security.txt
- group: auth
  href: https://artifacts.apis.io/tribe-payments/well-known/tribe-payments-customer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tribe-payments-customer-security.txt
- group: agent
  href: https://artifacts.apis.io/tribe-payments/well-known/tribe-payments-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tribe-payments-well-known.yml
- group: other
  href: https://artifacts.apis.io/tribe-payments/hosts/tribe-payments-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tribe-payments-hosts.yml
- group: build
  href: https://artifacts.apis.io/tribe-payments/integrations/tribe-payments-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tribe-payments-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tribe-payments/vendors/tribe-payments-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tribe-payments-vendors.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.tribepayments.com/news/rss.xml
- group: other
  href: https://artifacts.apis.io/tribe-payments/capabilities/tribe-payments-capability-edges.yml
  title: Tribe Payments Business Capability Map
  type: X-CapabilityMap
  url: capabilities/tribe-payments-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tribe-payments/agentic-access/tribe-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tribe-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tribe-payments/security/tribe-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tribe-payments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tribe-payments/authentication/tribe-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tribe-payments-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tribepayments.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.tribepayments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.tribepayments.com/
- group: docs
  title: ''
  type: APIReference
  url: https://doc.tribepayments.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tribepayments.com/product-updates
- group: company
  title: ''
  type: Blog
  url: https://www.tribepayments.com/news
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tribepayments.com/
- group: operate
  title: ''
  type: Support
  url: https://www.tribepayments.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.tribepayments.com/knowledge-hub
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tribepayments.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tribepayments/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.tribepayments.com/docs/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://www.tribepayments.com/contact-us
- group: auth
  title: ''
  type: Compliance
  url: https://www.tribepayments.com/why-tribe
- group: design
  href: https://artifacts.apis.io/tribe-payments/conventions/tribe-payments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tribe-payments-conventions.yml
- group: design
  href: https://artifacts.apis.io/tribe-payments/conventions/tribe-payments-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tribe-payments-conventions.yml
- group: design
  href: https://artifacts.apis.io/tribe-payments/errors/tribe-payments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tribe-payments-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tribe-payments/lifecycle/tribe-payments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tribe-payments-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tribe-payments/conformance/tribe-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tribe-payments-conformance.yml
- group: design
  href: https://artifacts.apis.io/tribe-payments/asyncapi/tribe-payments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tribe-payments-webhooks.yml
- group: start
  href: https://artifacts.apis.io/tribe-payments/sandbox/tribe-payments-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tribe-payments-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tribe-payments/data-model/tribe-payments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tribe-payments-data-model.yml
- group: design
  href: https://artifacts.apis.io/tribe-payments/components/tribe-payments-components.yml
  title: ''
  type: Components
  url: components/tribe-payments-components.yml
- group: agent
  href: https://artifacts.apis.io/tribe-payments/mcp/tribe-payments-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tribe-payments-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tribe-payments/llms/tribe-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tribe-payments-llms.txt
- group: agent
  href: https://artifacts.apis.io/tribe-payments/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/tribe-payments/overlays/tribe-payments-obb-tpp-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tribe-payments-obb-tpp-api-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tribe-payments/privacy/tribe-payments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tribe-payments-privacy-policy.yml
coverage:
  checked: '2026-12-19'
  detail: Developer portal provides documentation but no downloadable OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://doc.tribepayments.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-24'
description: Tribe Payments is a London, United Kingdom-based payments technology company and issuer/acquirer processor that gives banks, acquirers, and fintechs a modular, API-driven platform to launch card and payment products without building core processing in-house. Built around its ISAAC processing engine, Tribe spans card issuing (issuer processing), merchant acquiring and a payment gateway, POS/SoftPOS terminal management, tokenization, fraud and risk monitoring, 3D Secure, digital wallets, Open Banking (PSD2 account-to-account payment initiation and account information), and Bank Connect / Banking-as-a-Service. Tribe positions itself as developer-led, publishing an extensive public API reference at doc.tribepayments.com; sandbox access is granted on request rather than through fully open self-service signup. Its home market is the United Kingdom, where PSD2/Open Banking and the Faster Payments and Bacs rails operated by Pay.UK anchor a dense cluster of API-native payment providers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: 3DS-submit
  property_count: 4
  slug: tribe-payments-3-dssubmit
- name: AccountBalanceList
  property_count: 1
  slug: tribe-payments-account-balance-list
- name: AccountBalanceRequest
  property_count: 1
  slug: tribe-payments-account-balance-request
- name: AccountBalanceResponse
  property_count: 1
  slug: tribe-payments-account-balance-response
- name: AccountListResponse
  property_count: 1
  slug: tribe-payments-account-list-response
- name: AccountRequest
  property_count: 1
  slug: tribe-payments-account-request
- name: AccountResponse
  property_count: 1
  slug: tribe-payments-account-response
- name: Account
  property_count: 8
  slug: tribe-payments-account
- name: AccountTransactionsRequest
  property_count: 6
  slug: tribe-payments-account-transactions-request
- name: AccountTransactionsResponse
  property_count: 2
  slug: tribe-payments-account-transactions-response
- name: Amount
  property_count: 2
  slug: tribe-payments-amount
- name: authorize
  property_count: 5
  slug: tribe-payments-authorize-2
- name: authorize
  property_count: 4
  slug: tribe-payments-authorize
- name: Bank
  property_count: 6
  slug: tribe-payments-bank
- name: BulkPayment
  property_count: 4
  slug: tribe-payments-bulk-payment
- name: cancel
  property_count: 1
  slug: tribe-payments-cancel-2
- name: cancel-recurring
  property_count: 1
  slug: tribe-payments-cancel-recurring-2
- name: cancel-recurring
  property_count: 3
  slug: tribe-payments-cancel-recurring
- name: cancel
  property_count: 3
  slug: tribe-payments-cancel
- name: capture
  property_count: 1
  slug: tribe-payments-capture-2
- name: capture
  property_count: 3
  slug: tribe-payments-capture
- name: CreateDeviceRequest
  property_count: 3
  slug: tribe-payments-create-device-request
- name: CreateTerminalRequest
  property_count: 2
  slug: tribe-payments-create-terminal-request
- name: credit
  property_count: 4
  slug: tribe-payments-credit-2
- name: credit
  property_count: 3
  slug: tribe-payments-credit
- name: DailyPerformanceRequest
  property_count: 3
  slug: tribe-payments-daily-performance-request
- name: DailyPerformanceResponse
  property_count: 1
  slug: tribe-payments-daily-performance-response
- name: Device
  property_count: 7
  slug: tribe-payments-device
- name: disputes
  property_count: 2
  slug: tribe-payments-disputes-2
- name: disputes
  property_count: 3
  slug: tribe-payments-disputes
- name: Event.EventDataResponseDto
  property_count: 11
  slug: tribe-payments-event-event-data-response-dto
- name: FundsConfirmationRequest
  property_count: 2
  slug: tribe-payments-funds-confirmation-request
- name: FundsConfirmationResponse
  property_count: 1
  slug: tribe-payments-funds-confirmation-response
- name: HostCreate
  property_count: 2
  slug: tribe-payments-host-create
- name: Host
  property_count: 5
  slug: tribe-payments-host
- name: incremental-authorize
  property_count: 1
  slug: tribe-payments-incremental-authorize-2
- name: incremental-authorize
  property_count: 4
  slug: tribe-payments-incremental-authorize
- name: InitAuthorizationRequest
  property_count: 1
  slug: tribe-payments-init-authorization-request
- name: InitAuthorizationResponse
  property_count: 4
  slug: tribe-payments-init-authorization-response
- name: NextLinks
  property_count: 1
  slug: tribe-payments-next-links
- name: order-status
  property_count: 1
  slug: tribe-payments-order-status-2
- name: order-status
  property_count: 4
  slug: tribe-payments-order-status
- name: p2p
  property_count: 6
  slug: tribe-payments-p2p-2
- name: p2p
  property_count: 4
  slug: tribe-payments-p2p
- name: PaymentBulkRequest
  property_count: 6
  slug: tribe-payments-payment-bulk-request
- name: PaymentResponse
  property_count: 3
  slug: tribe-payments-payment-response
- name: PaymentSingleRequest
  property_count: 11
  slug: tribe-payments-payment-single-request
- name: PaymentStatusRequest
  property_count: 2
  slug: tribe-payments-payment-status-request
- name: PaymentStatusResponse
  property_count: 1
  slug: tribe-payments-payment-status-response
- name: pre-authorize
  property_count: 5
  slug: tribe-payments-pre-authorize-2
- name: pre-authorize
  property_count: 4
  slug: tribe-payments-pre-authorize
- name: prepare-error
  property_count: 4
  slug: tribe-payments-prepare-error
- name: prepare
  property_count: 4
  slug: tribe-payments-prepare
- name: process
  property_count: 6
  slug: tribe-payments-process-2
- name: process
  property_count: 4
  slug: tribe-payments-process
- name: processing-accounts
  property_count: 0
  slug: tribe-payments-processing-accounts-2
- name: processing-accounts
  property_count: 3
  slug: tribe-payments-processing-accounts
- name: refund
  property_count: 1
  slug: tribe-payments-refund-2
- name: refund
  property_count: 3
  slug: tribe-payments-refund
- name: Success response
  property_count: 1
  slug: tribe-payments-response-success
- name: RevokeTokenRequest
  property_count: 1
  slug: tribe-payments-revoke-token-request
- name: RevokeTokenResponse
  property_count: 1
  slug: tribe-payments-revoke-token-response
- name: sale
  property_count: 5
  slug: tribe-payments-sale-2
- name: sale
  property_count: 4
  slug: tribe-payments-sale
- name: SaveConsentRequest
  property_count: 5
  slug: tribe-payments-save-consent-request
- name: SaveConsentResponse
  property_count: 3
  slug: tribe-payments-save-consent-response
- name: SinglePayment
  property_count: 10
  slug: tribe-payments-single-payment
- name: status
  property_count: 3
  slug: tribe-payments-status
- name: TerminalActivateRequest
  property_count: 1
  slug: tribe-payments-terminal-activate-request
- name: TerminalActivatedResponse
  property_count: 6
  slug: tribe-payments-terminal-activated-response
- name: TerminalAppResponse
  property_count: 6
  slug: tribe-payments-terminal-app-response
- name: Terminal
  property_count: 7
  slug: tribe-payments-terminal
- name: TransactionStatus
  property_count: 1
  slug: tribe-payments-transaction-status
- name: transactions
  property_count: 3
  slug: tribe-payments-transactions-2
- name: transactions
  property_count: 6
  slug: tribe-payments-transactions
- name: UpdateDeviceRequest
  property_count: 3
  slug: tribe-payments-update-device-request
- name: Webhook.EventDataSummaryPayloadDto
  property_count: 6
  slug: tribe-payments-webhook-event-data-summary-payload-dto
- name: Webhook.RecurringActionPayloadDto
  property_count: 7
  slug: tribe-payments-webhook-recurring-action-payload-dto
- name: Webhook.SystemActionPayloadDto
  property_count: 7
  slug: tribe-payments-webhook-system-action-payload-dto
- name: Webhook.UserActionPayloadDto
  property_count: 8
  slug: tribe-payments-webhook-user-action-payload-dto
jsonld:
- class_count: 120
  name: Tribe Payments Context
  property_count: 159
  slug: tribe-payments-context
layout: provider
modified: '2026-10-06'
name: Tribe Payments
nav: Providers
network: true
overview: 'Tribe Payments publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including 3DS authentication required API, Account API, Accounts API, and 42 more. Tagged areas include Payments, United Kingdom, Issuer Processor, Card Issuing, and Acquiring.


  The Tribe Payments catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tribe Payments'' developer surface includes authentication, documentation, API reference, changelog, engineering blog, support, getting-started guide, and 35 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Tribe Payments API Rules
  rule_count: 53
  severity_counts:
    error: 30
    hint: 0
    info: 9
    warn: 14
  slug: tribe-payments-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 19.5
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.19
  coverage:
    artifact_dirs: 38
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.6
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 65.6
    developer_ergonomics: 31.9
    discoverability: 80.4
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 38
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: berlin-group-nextgenpsd2
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 39.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tribe-payments/tribe-payments-2026-08-17T082436.png
security:
- kind: authentication
  name: Tribe Payments Authentication
  slug: tribe-payments-authentication
  summary_line: apiKey/http · 8 schemes
- kind: domain-security
  name: Tribe Payments Domain Security
  slug: tribe-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: authorize-and-capture-a-card-payment
  slug: tribe-payments-card-authorize-and-capture
- name: pull-a-transaction-order-status-report
  slug: tribe-payments-pull-transaction-report
- name: submit-and-act-on-a-fraud-risk-event
  slug: tribe-payments-submit-risk-event
slug: tribe-payments
tags:
- Payments
- United Kingdom
- Issuer Processor
- Card Issuing
- Acquiring
- Payment Gateway
- Payment Processing
- Open Banking
- Account-to-Account
- Banking as a Service
- Fraud Prevention
- Point-of-Sale
website: https://www.tribepayments.com/
---
