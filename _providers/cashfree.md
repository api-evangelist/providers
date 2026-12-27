---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Cashfree Payments Agentic Access
  operation_count: 40
  slug: cashfree-agentic-access
  summary_line: 40 operations · 20 acting · 1 human-in-the-loop
api_count: 4
apis:
- description: Core payment APIs including payment links, checkout, refunds, QR codes, and international payments.
  name: Cashfree Payments API
  slug: payments
- description: API for creating and managing recurring payment mandates using UPI AutoPay and eNACH, including subscription plans, customer mandates, and automated billing cycles.
  name: Cashfree Subscriptions API
  slug: subscriptions
- description: API for marketplace and SaaS platform operators to onboard sub-merchants, split payments, manage settlements to multiple vendors, and operate escrow arrangements.
  name: Cashfree Platforms API
  slug: platforms
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: The Authorize API from Cashfree Payments — 1 operation(s) for authorize.
  name: Cashfree Payments Authorize API
  phrasing_intents:
  - id: authorize-2
    intent: Get an authorization bearer token
    question: How do I get a bearer token to call the Cashfree APIs?
  phrasing_ops: 1
  slug: cashfree-authorize-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: The Beneficiary v2 API from Cashfree Payments — 1 operation(s) for beneficiary v2.
  name: Cashfree Payments Beneficiary v2 API
  phrasing_intents:
  - id: PayoutCreateBeneficiary
    intent: Add a beneficiary to my payout account
    question: How do I add a new beneficiary to my payout account?
  - id: PayoutFetchBeneficiary
    intent: Look up a beneficiary by ID or bank details
    question: How do I get the bank account and IFSC of a beneficiary?
  - id: PayoutDeleteBeneficiary
    intent: Remove a beneficiary from my payout account
    question: How do I remove a beneficiary from my payout account?
  phrasing_ops: 3
  slug: cashfree-beneficiary-v2-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: The CreateCashgram API from Cashfree Payments — 1 operation(s) for createcashgram.
  name: Cashfree Payments CreateCashgram API
  phrasing_intents:
  - id: create-cashgram1
    intent: Create a Cashgram
    question: How do I send a cashgram to a recipient's phone?
  phrasing_ops: 1
  slug: cashfree-createcashgram-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: The Deactivate Static KYC Link API from Cashfree Payments — 1 operation(s) for deactivate static kyc link.
  name: Cashfree Payments Deactivate Static KYC Link API
  phrasing_intents:
  - id: VrsDeactivateStaticKYCLink
    intent: Deactivate a static KYC link
    question: How do I deactivate a static KYC link I no longer need?
  phrasing_ops: 1
  slug: cashfree-deactivate-static-kyc-link-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: The DeactivateCashgram API from Cashfree Payments — 1 operation(s) for deactivatecashgram.
  name: Cashfree Payments DeactivateCashgram API
  phrasing_intents:
  - id: deactivate-cashgram1
    intent: Deactivate a Cashgram
    question: How do I deactivate a Cashgram that was sent by mistake?
  phrasing_ops: 1
  slug: cashfree-deactivatecashgram-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: Collection of APIs to handle disputes.
  name: Cashfree Payments Disputes API
  phrasing_intents:
  - id: PGFetchOrderDisputes
    intent: List disputes on an order
    question: Which chargebacks or disputes are open against a particular order?
  - id: PGFetchPaymentDisputes
    intent: List disputes on a payment
    question: What disputes exist against a specific payment?
  - id: PGFetchDisputeByID
    intent: Get a dispute
    question: What are the details of a specific dispute?
  - id: PGAcceptDisputeByID
    intent: Accept a dispute
    question: Can I accept a chargeback and close it?
  - id: PGUploadDisputesDocuments
    intent: Submit evidence for a dispute
    question: How do I fight a chargeback by uploading evidence?
  phrasing_ops: 5
  slug: cashfree-disputes-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: Collection of APIs to handle Easy-Split.
  name: Cashfree Payments Easy-Split API
  phrasing_intents:
  - id: PGESOrderRecon
    intent: Get vendor split and settlement details for orders
    question: How much of an order has each vendor been settled so far?
  phrasing_ops: 1
  slug: cashfree-easy-split-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: Collection of APIs to check eligible entities - payment methods, offers, affordability
  name: Cashfree Payments Eligibility API
  phrasing_intents:
  - id: PGEligibilityFetchPaymentMethods
    intent: Get payment methods eligible for a customer
    question: Which payment methods can I offer a customer based on their profile?
  phrasing_ops: 1
  slug: cashfree-eligibility-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: The Generate KYC Link API from Cashfree Payments — 1 operation(s) for generate kyc link.
  name: Cashfree Payments Generate KYC Link API
  phrasing_intents:
  - id: VrsGenerateKYCLink
    intent: Generate a KYC verification link
    question: How do I send a user a digital KYC form to verify their identity?
  phrasing_ops: 1
  slug: cashfree-generate-kyc-link-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: The Generate Static KYC Link API from Cashfree Payments — 1 operation(s) for generate static kyc link.
  name: Cashfree Payments Generate Static KYC Link API
  phrasing_intents:
  - id: VrsGenerateStaticKYCLink
    intent: Generate a static KYC link
    question: How do I send a user a link to verify their KYC information?
  phrasing_ops: 1
  slug: cashfree-generate-static-kyc-link-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: The Get KYC Link Status API from Cashfree Payments — 1 operation(s) for get kyc link status.
  name: Cashfree Payments Get KYC Link Status API
  phrasing_intents:
  - id: VrsGetKYCLinkStatus
    intent: Get the status of a KYC verification link
    question: Has the user completed the KYC verification form?
  phrasing_ops: 1
  slug: cashfree-get-kyc-link-status-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: The GetCashgramStatus API from Cashfree Payments — 1 operation(s) for getcashgramstatus.
  name: Cashfree Payments GetCashgramStatus API
  phrasing_intents:
  - id: get-cashgram-status1
    intent: Check a cashgram's status
    question: Has the cashgram I created been paid out yet?
  phrasing_ops: 1
  slug: cashfree-getcashgramstatus-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: Operation related to Name Match verification.
  name: Cashfree Payments Name Match API
  phrasing_intents:
  - id: VrsNameMatchVerification
    intent: Check whether two names match
    question: Do these two names match even with variations like nicknames or typos?
  phrasing_ops: 1
  slug: cashfree-name-match-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: Collection of APIs to handle orders.
  name: Cashfree Payments Orders API
  phrasing_intents:
  - id: PGCreateOrder
    intent: Create an order to collect payment
    question: How do I create an order to collect a customer's payment?
  - id: PGFetchOrder
    intent: Get an order's status
    question: Has my customer paid for an order?
  - id: PGTerminateOrder
    intent: Terminate an order
    question: How do I cancel an order that hasn't been paid?
  - id: PGFetchOrderExtendedData
    intent: Get extended order data
    question: Can I see the customer's address and cart details for an order?
  phrasing_ops: 4
  slug: cashfree-orders-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: Collection of APIs to handle payment links.
  name: Cashfree Payments Payment Links API
  phrasing_intents:
  - id: PGCreateLink
    intent: Create a payment link
    question: How do I create a payment link that collects a specific amount?
  - id: PGFetchLink
    intent: Get a payment link's details and status
    question: What is the status and expiry of a payment link I created?
  - id: PGCancelLink
    intent: Cancel a payment link
    question: How do I stop a payment link from accepting more payments?
  - id: PGLinkFetchOrders
    intent: List orders for a payment link
    question: Which payments have been made against a payment link?
  phrasing_ops: 4
  slug: cashfree-payment-links-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: Collection of APIs to handle payments.
  name: Cashfree Payments API
  phrasing_intents:
  - id: PGOrderFetchPayments
    intent: List payments on an order
    question: What payments have been made against an order?
  - id: PGOrderFetchPayment
    intent: Get one payment on an order
    question: How do I look up a single payment on an order by its payment ID?
  phrasing_ops: 2
  slug: cashfree-payments-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: Collection of APIs to handle refunds.
  name: Cashfree Payments Refunds API
  phrasing_intents:
  - id: PGOrderCreateRefund
    intent: Refund an amount on an order
    question: How do I refund part of a customer's order?
  - id: PGOrderFetchRefunds
    intent: List refunds on an order
    question: Which refunds have been processed against one of my orders?
  - id: PGOrderFetchRefund
    intent: Get one refund on an order
    question: What is the status of a specific refund on my order?
  phrasing_ops: 3
  slug: cashfree-refunds-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: Collection of APIs to handle settlements
  name: Cashfree Payments Settlement Reconciliation API
  phrasing_intents:
  - id: PGFetchSettlements
    intent: Get settlement details by ID, UTR or date range
    question: How do I look up a settlement by its UTR?
  phrasing_ops: 1
  slug: cashfree-settlement-reconciliation-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: Collection of APIs to handle settlements.
  name: Cashfree Payments Settlements API
  phrasing_intents:
  - id: PGOrderFetchSettlement
    intent: Get settlements for an order
    question: Which settlements have been paid out for a particular order?
  phrasing_ops: 1
  slug: cashfree-settlements-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: Collection of APIs to handle simulation.
  name: Cashfree Payments Simulation API
  phrasing_intents:
  - id: PGSimulatePayment
    intent: Simulate a payment
    question: How do I simulate a failed payment for a test order?
  - id: PGFetchSimulation
    intent: Get a simulated payment
    question: What status did a simulated payment end up with?
  phrasing_ops: 2
  slug: cashfree-simulation-api
- baseURL: https://api.cashfree.com
  baseurl_source: declared
  description: The Transfers v2 API from Cashfree Payments — 2 operation(s) for transfers v2.
  name: Cashfree Payments Transfers v2 API
  phrasing_intents:
  - id: PayoutInitiateTransfer
    intent: Send a standard payout transfer
    question: How do I send a single beneficiary a payout?
  - id: PayoutFetchTransfer
    intent: Check a standard payout transfer
    question: Has my standard payout transfer been credited yet?
  - id: PayoutInitiateBatchTransfer
    intent: Send a batch payout transfer
    question: How do I pay many beneficiaries in one batch?
  - id: PayoutFetchBatchTransfer
    intent: Check a batch payout transfer
    question: How do I check the status of a batch payout?
  phrasing_ops: 4
  slug: cashfree-transfers-v2-api
- baseURL: https://api.cashfree.com/pg
  baseurl_source: declared
  description: Collection of APIs to handle customers.
  name: Cashfree Payments Customers API
  slug: cashfree-customers-api
- baseURL: https://api.cashfree.com/pg
  baseurl_source: declared
  description: The Downtime API from Cashfree Payments — 1 operation(s) for downtime.
  name: Cashfree Payments Downtime API
  slug: cashfree-downtime-api
- baseURL: https://api.cashfree.com/pg
  baseurl_source: declared
  description: The Intellisense API from Cashfree Payments — 1 operation(s) for intellisense.
  name: Cashfree Payments Intellisense API
  slug: cashfree-intellisense-api
- baseURL: https://api.cashfree.com/pg
  baseurl_source: declared
  description: Collection of APIs to handle offers.
  name: Cashfree Payments Offers API
  slug: cashfree-offers-api
- baseURL: https://api.cashfree.com/pg
  baseurl_source: declared
  description: Collection of APIs to handle reconciliation.
  name: Cashfree Payments PG Reconciliation API
  slug: cashfree-pg-reconciliation-api
- baseURL: https://api.cashfree.com/pg
  baseurl_source: declared
  description: The Reconciliation API from Cashfree Payments — 1 operation(s) for reconciliation.
  name: Cashfree Payments Reconciliation API
  slug: cashfree-reconciliation-api
- baseURL: https://api.cashfree.com/pg
  baseurl_source: declared
  description: Collection of APIs to manage softPOS' agent and order.
  name: Cashfree Payments Soft POS API
  slug: cashfree-softpos-api
- baseURL: https://api.cashfree.com/pg
  baseurl_source: declared
  description: The Subscription API from Cashfree Payments — 20 operation(s) for subscription.
  name: Cashfree Payments Subscription API
  slug: cashfree-subscription-api
- baseURL: https://api.cashfree.com/pg
  baseurl_source: declared
  description: Collection of APIs to use Cashfree's token Vault. This helps you save cards and tokenize them in a PCI complaint manner. We support creation of network tokens which can be used across acquiring banks.
  name: Cashfree Payments Token Vault API
  slug: cashfree-token-vault-api
- baseURL: https://api.cashfree.com/pg
  baseurl_source: declared
  description: Collection of APIs for utility requirement.
  name: Cashfree Payments Utilities API
  slug: cashfree-utilities-api
artifact_total: 100
asyncapis:
- description: ''
  name: Cashfree Webhooks
  slug: cashfree-webhooks
collections:
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize API
  slug: open-cashfree-authorize-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Beneficiary v2 API
  slug: open-cashfree-beneficiary-v2-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize CreateCashgram API
  slug: open-cashfree-createcashgram-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Deactivate Static KYC Link API
  slug: open-cashfree-deactivate-static-kyc-link-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize DeactivateCashgram API
  slug: open-cashfree-deactivatecashgram-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Disputes API
  slug: open-cashfree-disputes-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Easy-Split API
  slug: open-cashfree-easy-split-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Eligibility API
  slug: open-cashfree-eligibility-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Generate KYC Link API
  slug: open-cashfree-generate-kyc-link-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Generate Static KYC Link API
  slug: open-cashfree-generate-static-kyc-link-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Get KYC Link Status API
  slug: open-cashfree-get-kyc-link-status-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize GetCashgramStatus API
  slug: open-cashfree-getcashgramstatus-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Name Match API
  slug: open-cashfree-name-match-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Orders API
  slug: open-cashfree-orders-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Payment Links API
  slug: open-cashfree-payment-links-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Payments API
  slug: open-cashfree-payments-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Refunds API
  slug: open-cashfree-refunds-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Settlement Reconciliation API
  slug: open-cashfree-settlement-reconciliation-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Settlements API
  slug: open-cashfree-settlements-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Simulation API
  slug: open-cashfree-simulation-api
- collection_type: open
  name: Cashfree Payment Gateway APIs Authorize Transfers v2 API
  slug: open-cashfree-transfers-v2-api
common:
- group: design
  href: https://artifacts.apis.io/cashfree/rules/cashfree-rules.yml
  title: ''
  type: Spectral
  url: rules/cashfree-rules.yml
- group: design
  href: https://artifacts.apis.io/cashfree/rules/cashfree-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cashfree-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cashfree/json-ld/cashfree-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cashfree-context.jsonld
- group: design
  href: https://artifacts.apis.io/cashfree/vocabulary/cashfree-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cashfree-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cashfree/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cashfree/asyncapi/cashfree-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cashfree-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cashfree/data-model/cashfree-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cashfree-data-model.yml
- group: build
  href: https://artifacts.apis.io/cashfree/cli/cashfree-cli.yml
  title: ''
  type: CLI
  url: cli/cashfree-cli.yml
- group: design
  href: https://artifacts.apis.io/cashfree/conventions/cashfree-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cashfree-conventions.yml
- group: design
  href: https://artifacts.apis.io/cashfree/conventions/cashfree-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cashfree-conventions.yml
- group: design
  href: https://artifacts.apis.io/cashfree/errors/cashfree-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cashfree-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cashfree/conformance/cashfree-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cashfree-conformance.yml
- group: other
  href: https://artifacts.apis.io/cashfree/overlays/cashfree-authorize-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cashfree-authorize-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cashfree/llms/cashfree-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cashfree-llms.txt
- group: other
  href: https://artifacts.apis.io/cashfree/a2a/cashfree-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cashfree-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cashfree/well-known/cashfree-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cashfree-well-known.yml
- group: other
  href: https://artifacts.apis.io/cashfree/hosts/cashfree-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cashfree-hosts.yml
- group: build
  href: https://artifacts.apis.io/cashfree/integrations/cashfree-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cashfree-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cashfree/vendors/cashfree-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cashfree-vendors.yml
- group: build
  href: https://artifacts.apis.io/cashfree/packages/cashfree-packages.yml
  title: ''
  type: SDKs
  url: packages/cashfree-packages.yml
- group: build
  href: https://artifacts.apis.io/cashfree/packages/cashfree-packages.yml
  title: ''
  type: Packages
  url: packages/cashfree-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cashfree.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cashfree.com/privacypolicy/
- group: start
  title: ''
  type: Login
  url: https://merchant.cashfree.com/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cashfree.com/one-click-onboarding/
- group: other
  href: https://artifacts.apis.io/cashfree/capabilities/cashfree-capability-edges.yml
  title: Cashfree Payments Business Capability Map
  type: CapabilityMap
  url: capabilities/cashfree-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cashfree/agentic-access/cashfree-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cashfree-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cashfree/security/cashfree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cashfree-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cashfree/authentication/cashfree-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cashfree-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cashfree.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cashfree.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/cashfree
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/cashfree
- group: company
  title: ''
  type: Blog
  url: https://www.cashfree.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cashfree.com/payment-gateway-charges/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cashfree.com/
- group: other
  title: ''
  type: X
  url: https://x.com/gocashfree
- group: start
  title: ''
  type: DevPortal
  url: https://www.cashfree.com/devstudio
- group: operate
  title: ''
  type: Support
  url: https://www.cashfree.com/support/
- group: operate
  title: ''
  type: Contact
  url: https://www.cashfree.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/cashfree/plans/cashfree-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cashfree-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/cashfree/finops/cashfree-finops.yml
  title: ''
  type: FinOps
  url: finops/cashfree-finops.yml
- group: design
  href: https://artifacts.apis.io/cashfree/vocabulary/cashfree-vocabulary.json
  title: ''
  type: Vocabulary
  url: vocabulary/cashfree-vocabulary.json
- group: docs
  href: https://artifacts.apis.io/cashfree/json-schema/cashfree-payment-gateway-schemas.json
  title: ''
  type: JSONSchema
  url: json-schema/cashfree-payment-gateway-schemas.json
- group: docs
  href: https://artifacts.apis.io/cashfree/json-schema/cashfree-payouts-schemas.json
  title: ''
  type: JSONSchema
  url: json-schema/cashfree-payouts-schemas.json
- group: docs
  href: https://artifacts.apis.io/cashfree/json-schema/cashfree-verification-schemas.json
  title: ''
  type: JSONSchema
  url: json-schema/cashfree-verification-schemas.json
- group: design
  href: https://artifacts.apis.io/cashfree/json-ld/cashfree-provider.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cashfree-provider.jsonld
- group: start
  title: ''
  type: DeveloperPortal
  url: https://merchant.cashfree.com/merchants/pg/developers/api-keys
- group: docs
  title: ''
  type: APIReference
  url: https://www.cashfree.com/docs/api-reference/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cashfree.com/
- group: company
  title: ''
  type: Website
  url: https://www.cashfree.com:443/
created: '2026-06-13'
description: Cashfree Payments is an Indian payment gateway and banking platform providing REST APIs for payment links, subscriptions, payouts, refunds, QR codes, and banking payouts across UPI, credit and debit cards, net banking, and international payment methods. It serves over one million businesses with RBI authorisation as a Payment Aggregator and Prepaid Payment Instrument provider.
examples:
- key_count: 3
  name: Cashfree Payments Payment Gateway Examples
  slug: cashfree-payment-gateway-examples
- key_count: 3
  name: Cashfree Payments Payouts Examples
  slug: cashfree-payouts-examples
- key_count: 3
  name: Cashfree Payments Verification Examples
  slug: cashfree-verification-examples
finops:
- has_sources: false
  method: generated
  name: Cashfree Payments Finops
  primary_unit: ''
  service_category: ''
  slug: cashfree-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cashfree.png
json_schemas:
- name: Create Beneficiary success response
  property_count: 6
  slug: cashfree-beneficiary
- name: Batch Transfer V2
  property_count: 2
  slug: cashfree-create-batch-transfer-request
- name: Batch Transfer V2 Response
  property_count: 3
  slug: cashfree-create-batch-transfer-response
- name: Create Beneficiary request body
  property_count: 4
  slug: cashfree-create-beneficiary-request
- name: Standard Transfer V2
  property_count: 7
  slug: cashfree-create-transfer-request
- name: Standard Transfer V2 Response
  property_count: 12
  slug: cashfree-create-transfer-response
- name: DisputesEntityMerchantAccepted
  property_count: 15
  slug: cashfree-disputes-entity-merchant-accepted
- name: DisputesEntity
  property_count: 16
  slug: cashfree-disputes-entity
- name: EligibilityPaymentMethodsEntity
  property_count: 4
  slug: cashfree-eligibility-payment-methods-entity
- name: Batch Transfer Status V2 Response
  property_count: 4
  slug: cashfree-fetch-batch-transfer-response
- name: inline_response_200_10
  property_count: 3
  slug: cashfree-inline-response-200-10
- name: inline_response_200_11
  property_count: 4
  slug: cashfree-inline-response-200-11
- name: inline_response_200_8
  property_count: 4
  slug: cashfree-inline-response-200-8
- name: inline_response_200_9
  property_count: 3
  slug: cashfree-inline-response-200-9
- name: LinkEntity
  property_count: 19
  slug: cashfree-link-entity
- name: OrderEntity
  property_count: 17
  slug: cashfree-order-entity
- name: OrderExtendedDataEntity
  property_count: 11
  slug: cashfree-order-extended-data-entity
- name: PaymentEntity
  property_count: 21
  slug: cashfree-payment-entity
- name: Cashfree Cashfree Payment Gateway APIs Schemas
  property_count: 0
  slug: cashfree-payment-gateway-schemas
- name: PaymentLinkOrderEntity
  property_count: 15
  slug: cashfree-payment-link-order-entity
- name: Cashfree Cashfree Payout APIs Schemas
  property_count: 0
  slug: cashfree-payouts-schemas
- name: RefundEntity
  property_count: 23
  slug: cashfree-refund-entity
- name: SettlementsEntity
  property_count: 18
  slug: cashfree-settlement-entity
- name: SimulationResponse
  property_count: 4
  slug: cashfree-simulation-response
- name: v1_createCashgram_body
  property_count: 8
  slug: cashfree-v1-create-cashgram-body
- name: v1_deactivateCashgram_body
  property_count: 1
  slug: cashfree-v1-deactivate-cashgram-body
- name: Cashfree Cashfree Verification API's. Schemas
  property_count: 0
  slug: cashfree-verification-schemas
jsonld:
- class_count: 120
  name: Cashfree Context
  property_count: 293
  slug: cashfree-context
- class_count: 224
  name: Cashfree Payment Gateway Context
  property_count: 0
  slug: cashfree-payment-gateway
- class_count: 19
  name: Cashfree Payouts Context
  property_count: 0
  slug: cashfree-payouts
- class_count: 0
  name: Cashfree Provider Context
  property_count: 0
  slug: cashfree-provider
- class_count: 149
  name: Cashfree Verification Context
  property_count: 0
  slug: cashfree-verification
layout: provider
modified: '2026-09-16'
name: Cashfree Payments
nav: Providers
network: true
overview: 'Cashfree Payments publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Authorize API, Beneficiary v2 API, CreateCashgram API, and 31 more. Tagged areas include Payments, Payouts, UPI, India, and Payment Gateway.


  The Cashfree Payments catalog on APIs.io includes 1 event-driven AsyncAPI specification, 5 JSON-LD contexts, and 2 Spectral governance rulesets.


  Cashfree Payments'' developer surface includes CLI, getting-started guide, authentication, documentation, engineering blog, pricing, support, and 44 more developer resources.'
plans:
- name: Cashfree Payments Plans Pricing
  plan_count: 3
  slug: cashfree-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Cashfree Payments Rate Limits
  slug: cashfree-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Cashfree Payments — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: cashfree-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: Cashfree Payments API Rules
  rule_count: 78
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 22
  slug: cashfree-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 19.5
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.63
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 73.8
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cashfree/cashfree-2026-06-20T174035.png
security:
- kind: authentication
  name: Cashfree Payments Authentication
  slug: cashfree-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: Cashfree Payments Domain Security
  slug: cashfree-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: cashfree-beneficiary-v2-lifecycle
  slug: cashfree-beneficiary-v2-lifecycle
  url: https://artifacts.apis.io/cashfree/skills/cashfree-beneficiary-v2-lifecycle.md
slug: cashfree
tags:
- Payments
- Payouts
- UPI
- India
- Payment Gateway
- Subscription
- Refunds
- QR Codes
- Net Banking
- Identity Verification
- Fintech
- Gateways
website: https://www.cashfree.com/
---
