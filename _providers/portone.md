---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
- acting_count: 87
  human_in_the_loop: 2
  name: PortOne Agentic Access
  operation_count: 147
  slug: portone-agentic-access
  summary_line: 147 operations · 87 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Legacy V1 (Iamport) REST API on api.iamport.kr — token-authenticated (POST /users/getToken with imp_key/imp_secret) payment lookup, cancellation, non-authenticated and scheduled payments, virtual acco
  name: PortOne REST API (V1, legacy Iamport)
  slug: portone-rest-api-v1
- baseURL: https://api.portone.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Banks API from PortOne — 1 operation(s) for banks.
  name: PortOne Banks API
  phrasing_intents:
  - id: getBankInfos
    intent: List bank information
    question: Which Korean banks and their names can I use for payments?
  phrasing_ops: 1
  slug: portone-banks-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Billing Keys API from PortOne — 4 operation(s) for billing keys.
  name: PortOne Billing Keys API
  phrasing_intents:
  - id: getBillingKeyInfos
    intent: List billing keys
    question: Which saved card keys have I issued?
  - id: issueBillingKey
    intent: Issue a billing key
    question: How do I issue a saved card key for a customer?
  - id: confirmBillingKey
    intent: Confirm a billing key issue
    question: How do I approve a billing key that is waiting for manual approval?
  - id: confirmBillingKeyIssueAndPay
    intent: Confirm billing key and first payment
    question: How do I approve a billing key issue and charge the first amount in one step?
  - id: getBillingKeyInfo
    intent: Get a billing key
    question: What are the details of one billing key?
  - id: deleteBillingKey
    intent: Delete a billing key
    question: How do I remove a saved card key?
  phrasing_ops: 6
  slug: portone-billing-keys-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Cash Receipts API from PortOne — 1 operation(s) for cash receipts.
  name: PortOne Cash Receipts API
  phrasing_intents:
  - id: getCashReceipts
    intent: List cash receipts
    question: How do I see all the cash receipts issued for a store?
  - id: issueCashReceipt
    intent: Issue a cash receipt
    question: How do I issue a cash receipt for a completed payment?
  phrasing_ops: 2
  slug: portone-cash-receipts-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Checkout Profiles API from PortOne — 1 operation(s) for checkout profiles.
  name: PortOne Checkout Profiles API
  phrasing_intents:
  - id: evaluateCheckoutProfile
    intent: List payment methods available in a checkout profile
    question: Which payment methods can a customer use in a checkout profile for a given amount and country?
  phrasing_ops: 1
  slug: portone-checkout-profiles-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Identity Verifications API from PortOne — 5 operation(s) for identity verifications.
  name: PortOne Identity Verifications API
  phrasing_intents:
  - id: confirmIdentityVerification
    intent: Confirm an identity verification
    question: How do I confirm an identity verification that failed?
  - id: resendIdentityVerification
    intent: Resend an SMS identity verification
    question: Can I resend the SMS code for an identity verification?
  - id: sendIdentityVerification
    intent: Send an identity verification
    question: How do I send an SMS or app-based identity verification?
  - id: getIdentityVerification
    intent: Get one identity verification
    question: What is the status of a specific identity verification?
  - id: getIdentityVerifications
    intent: List identity verification attempts
    question: What identity verification attempts have been recorded?
  phrasing_ops: 5
  slug: portone-identity-verifications-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Kakaopay API from PortOne — 1 operation(s) for kakaopay.
  name: PortOne Kakaopay API
  phrasing_intents:
  - id: getKakaopayPaymentOrder
    intent: Check a KakaoPay order
    question: Has a customer's KakaoPay order been placed yet?
  phrasing_ops: 1
  slug: portone-kakaopay-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Login API from PortOne — 1 operation(s) for login.
  name: PortOne Login API
  phrasing_intents:
  - id: loginViaApiSecret
    intent: Get an API token from an API secret
    question: How do I get an API token using my API secret?
  phrasing_ops: 1
  slug: portone-login-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Payment Events By Cursor API from PortOne — 1 operation(s) for payment events by cursor.
  name: PortOne Payment Events By Cursor API
  phrasing_intents:
  - id: getAllPaymentEventsByCursor
    intent: List payment events by cursor
    question: How do I pull all payment events in a date range using a cursor?
  phrasing_ops: 1
  slug: portone-payment-events-by-cursor-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Payment Gateways API from PortOne — 1 operation(s) for payment gateways.
  name: PortOne Payment Gateways API
  phrasing_intents:
  - id: getPgCardPromotions
    intent: List card promotions for a channel
    question: Which card promotions are available for a given channel and amount?
  phrasing_ops: 1
  slug: portone-payment-gateways-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Payment Reconciliations API from PortOne — 2 operation(s) for payment reconciliations.
  name: PortOne Payment Reconciliations API
  phrasing_intents:
  - id: getPaymentReconciliationSettlementVatReport
    intent: Get the VAT report by settlement date
    question: How do I get the VAT report for a settlement date?
  - id: getPaymentReconciliationTransactionVatReport
    intent: Get the VAT report by transaction date
    question: How do I get the VAT report for a transaction date?
  phrasing_ops: 2
  slug: portone-payment-reconciliations-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Payment Schedules API from PortOne — 2 operation(s) for payment schedules.
  name: PortOne Payment Schedules API
  phrasing_intents:
  - id: getPaymentSchedule
    intent: Get one scheduled payment
    question: How do I look up a single recurring payment schedule?
  - id: getPaymentSchedules
    intent: List scheduled payments
    question: Which recurring payments have I scheduled?
  - id: revokePaymentSchedules
    intent: Cancel scheduled payments
    question: How do I cancel recurring payments scheduled on a billing key?
  phrasing_ops: 3
  slug: portone-payment-schedules-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Payment Sessions API from PortOne — 3 operation(s) for payment sessions.
  name: PortOne Payment Sessions API
  phrasing_intents:
  - id: createPaymentSession
    intent: Create a hosted checkout session
    question: How do I generate a hosted checkout page for a customer?
  - id: getPaymentSession
    intent: Get a payment session
    question: Can I look up a payment session by its ID?
  - id: closePaymentSession
    intent: Close a payment session
    question: How do I invalidate a hosted checkout session?
  phrasing_ops: 3
  slug: portone-payment-sessions-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Payments API from PortOne — 18 operation(s) for payments.
  name: PortOne Payments API
  phrasing_intents:
  - id: payWithBillingKey
    intent: Pay a customer with a billing key
    question: How do I charge a customer using a billing key they already saved?
  - id: cancelPayment
    intent: Cancel a payment
    question: How do I refund part of a payment?
  - id: stopPaymentCancellation
    intent: Cancel a pending payment cancellation
    question: How do I stop a payment cancellation that is still pending?
  - id: capturePayment
    intent: Capture a payment manually
    question: How do I capture a payment that was authorized but not yet captured?
  - id: cancelCashReceiptByPaymentId
    intent: Cancel a cash receipt
    question: How do I cancel a cash receipt I issued by mistake?
  - id: getCashReceiptByPaymentId
    intent: Get a cash receipt
    question: What is the cash receipt number for a payment?
  - id: confirmPayment
    intent: Confirm an authenticated payment
    question: How do I confirm a payment that was waiting for manual approval?
  - id: confirmEscrow
    intent: Confirm an escrow purchase
    question: How do I confirm an escrow payment so the buyer gets the goods?
  phrasing_ops: 19
  slug: portone-payments-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Payments By Cursor API from PortOne — 1 operation(s) for payments by cursor.
  name: PortOne Payments By Cursor API
  phrasing_intents:
  - id: getAllPaymentsByCursor
    intent: List payments in a date range (cursor)
    question: How do I list every payment made in a date range using cursor pagination?
  phrasing_ops: 1
  slug: portone-payments-by-cursor-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Paymentwall API from PortOne — 1 operation(s) for paymentwall.
  name: PortOne Paymentwall API
  phrasing_intents:
  - id: confirmPaymentwallDelivery
    intent: Confirm delivery for a paymentwall transaction
    question: How do I confirm delivery for a paymentwall transaction?
  phrasing_ops: 1
  slug: portone-paymentwall-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Platform API from PortOne — 44 operation(s) for platform.
  name: PortOne Platform API
  phrasing_intents:
  - id: getPlatformAccountTransfers
    intent: List account transfers
    question: How do I see the account transfers made to my platform?
  - id: archivePlatformAdditionalFeePolicy
    intent: Archive an additional fee policy
    question: How do I archive an additional fee policy?
  - id: recoverPlatformAdditionalFeePolicy
    intent: Restore an archived additional fee policy
    question: How do I restore an archived additional fee policy?
  - id: getPlatformAdditionalFeePolicySchedule
    intent: View a fee policy's scheduled update
    question: When is a scheduled update to my additional fee policy going to apply?
  - id: rescheduleAdditionalFeePolicy
    intent: Reschedule a fee policy's update
    question: How do I move up the date a scheduled fee policy change takes effect?
  - id: scheduleAdditionalFeePolicy
    intent: Schedule an additional fee policy update
    question: How do I schedule an update to an additional fee policy for a later date?
  - id: cancelPlatformAdditionalFeePolicySchedule
    intent: Cancel a fee policy's scheduled update
    question: How do I cancel a scheduled change to an additional fee policy?
  - id: getPlatformAdditionalFeePolicy
    intent: Get an additional fee policy
    question: How do I view one additional fee policy?
  phrasing_ops: 66
  slug: portone-platform-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Promotions API from PortOne — 1 operation(s) for promotions.
  name: PortOne Promotions API
  phrasing_intents:
  - id: getPromotion
    intent: Get a promotion
    question: How do I look up one promotion by its ID?
  phrasing_ops: 1
  slug: portone-promotions-api
- baseURL: https://api.portone.io
  baseurl_source: declared
  description: The Token API from PortOne — 1 operation(s) for token.
  name: PortOne Token API
  phrasing_intents:
  - id: refreshToken
    intent: Refresh a token with its refresh token
    question: How do I get a new access token when my current one expires?
  phrasing_ops: 1
  slug: portone-token-api
- baseURL: https://api.iamport.kr
  baseurl_source: declared
  description: The B2B API from PortOne — 26 operation(s) for b2b.
  name: PortOne B2B API
  phrasing_intents:
  - id: getB2bBulkTaxInvoice
    intent: Get a bulk tax invoice
    question: How do I look up a bulk tax invoice by its ID?
  - id: getB2bBusinessInfos
    intent: Look up business registration info
    question: How do I check the registration details of several companies at once?
  - id: getB2bCounterpartyCertificateRegistrationUrl
    intent: Get a URL to register a business certificate
    question: Where do I send a business's certificate for registration?
  - id: validateB2bCounterpartyCertificate
    intent: Validate a business certificate
    question: How do I check that a company's uploaded certificate is valid?
  - id: getB2bCounterpartyCertificate
    intent: Get a business's certificate
    question: What certificate has a company uploaded?
  - id: getB2bCounterparty
    intent: Look up a business partner
    question: How do I find a business partner by its ID?
  - id: deleteB2bCounterparty
    intent: Delete a business partner
    question: How do I remove a business partner from my B2B system?
  - id: updateB2bCounterparty
    intent: Update a business partner's details
    question: How do I change a business partner's address or contact?
  phrasing_ops: 31
  slug: portone-b2-b-api
artifact_total: 72
asyncapis:
- description: ''
  name: Portone Webhooks
  slug: portone-webhooks
collections:
- collection_type: postman
  name: PortOne B2b API
  slug: postman-portone-b2b-api
- collection_type: postman
  name: PortOne B2b Banks API
  slug: postman-portone-banks-api
- collection_type: postman
  name: PortOne B2b Billing Keys API
  slug: postman-portone-billing-keys-api
- collection_type: postman
  name: PortOne B2b Cash Receipts API
  slug: postman-portone-cash-receipts-api
- collection_type: postman
  name: PortOne B2b Checkout Profiles API
  slug: postman-portone-checkout-profiles-api
- collection_type: postman
  name: PortOne B2b Identity Verifications API
  slug: postman-portone-identity-verifications-api
- collection_type: postman
  name: PortOne B2b Kakaopay API
  slug: postman-portone-kakaopay-api
- collection_type: postman
  name: PortOne B2b Login API
  slug: postman-portone-login-api
- collection_type: postman
  name: PortOne B2b Payment Events By Cursor API
  slug: postman-portone-payment-events-by-cursor-api
- collection_type: postman
  name: PortOne B2b Payment Gateways API
  slug: postman-portone-payment-gateways-api
- collection_type: postman
  name: PortOne B2b Payment Reconciliations API
  slug: postman-portone-payment-reconciliations-api
- collection_type: postman
  name: PortOne B2b Payment Schedules API
  slug: postman-portone-payment-schedules-api
- collection_type: postman
  name: PortOne B2b Payment Sessions API
  slug: postman-portone-payment-sessions-api
- collection_type: postman
  name: PortOne B2b Payments API
  slug: postman-portone-payments-api
- collection_type: postman
  name: PortOne B2b Payments By Cursor API
  slug: postman-portone-payments-by-cursor-api
- collection_type: postman
  name: PortOne B2b Paymentwall API
  slug: postman-portone-paymentwall-api
- collection_type: postman
  name: PortOne B2b Platform API
  slug: postman-portone-platform-api
- collection_type: postman
  name: PortOne B2b Promotions API
  slug: postman-portone-promotions-api
- collection_type: postman
  name: PortOne B2b Token API
  slug: postman-portone-token-api
- collection_type: open
  name: PortOne B2b API
  slug: open-portone-b2b-api
- collection_type: open
  name: PortOne B2b Banks API
  slug: open-portone-banks-api
- collection_type: open
  name: PortOne B2b Billing Keys API
  slug: open-portone-billing-keys-api
- collection_type: open
  name: PortOne B2b Cash Receipts API
  slug: open-portone-cash-receipts-api
- collection_type: open
  name: PortOne B2b Checkout Profiles API
  slug: open-portone-checkout-profiles-api
- collection_type: open
  name: PortOne B2b Identity Verifications API
  slug: open-portone-identity-verifications-api
- collection_type: open
  name: PortOne B2b Kakaopay API
  slug: open-portone-kakaopay-api
- collection_type: open
  name: PortOne B2b Login API
  slug: open-portone-login-api
- collection_type: open
  name: PortOne B2b Payment Events By Cursor API
  slug: open-portone-payment-events-by-cursor-api
- collection_type: open
  name: PortOne B2b Payment Gateways API
  slug: open-portone-payment-gateways-api
- collection_type: open
  name: PortOne B2b Payment Reconciliations API
  slug: open-portone-payment-reconciliations-api
- collection_type: open
  name: PortOne B2b Payment Schedules API
  slug: open-portone-payment-schedules-api
- collection_type: open
  name: PortOne B2b Payment Sessions API
  slug: open-portone-payment-sessions-api
- collection_type: open
  name: PortOne B2b Payments API
  slug: open-portone-payments-api
- collection_type: open
  name: PortOne B2b Payments By Cursor API
  slug: open-portone-payments-by-cursor-api
- collection_type: open
  name: PortOne B2b Paymentwall API
  slug: open-portone-paymentwall-api
- collection_type: open
  name: PortOne B2b Platform API
  slug: open-portone-platform-api
- collection_type: open
  name: PortOne B2b Promotions API
  slug: open-portone-promotions-api
- collection_type: open
  name: PortOne B2b Token API
  slug: open-portone-token-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.portone.io/rss.xml
- group: other
  href: https://artifacts.apis.io/portone/capabilities/portone-capability-edges.yml
  title: PortOne Business Capability Map
  type: CapabilityMap
  url: capabilities/portone-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/portone/overview
- group: agent
  href: https://artifacts.apis.io/portone/agentic-access/portone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/portone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/portone/security/portone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/portone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/portone/security/portone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/portone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/portone/security/portone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/portone/authentication/portone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/portone-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/portone-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/portoneglobal
- group: company
  title: ''
  type: Website
  url: https://portone.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.portone.io/
- group: commercial
  href: https://artifacts.apis.io/portone/plans/portone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/portone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/portone/rate-limits/portone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/portone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/portone/finops/portone-finops.yml
  title: ''
  type: FinOps
  url: finops/portone-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://developers.portone.io/opi/ko/support/release-note
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.portone.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.portone.io/opi/ko/quick-guide/payment
- group: operate
  title: ''
  type: Support
  url: https://developers.portone.io/opi/ko/support/contact
- group: start
  title: ''
  type: SignUp
  url: https://admin.portone.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terms.portone.io/
- group: build
  href: https://artifacts.apis.io/portone/packages/portone-packages.yml
  title: ''
  type: Packages
  url: packages/portone-packages.yml
- group: build
  href: https://artifacts.apis.io/portone/packages/portone-packages.yml
  title: ''
  type: SDKs
  url: packages/portone-packages.yml
- group: build
  href: https://artifacts.apis.io/portone/cli/portone-cli.yml
  title: ''
  type: CLI
  url: cli/portone-cli.yml
- group: agent
  href: https://artifacts.apis.io/portone/mcp/portone-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/portone-mcp.yml
- group: agent
  href: https://artifacts.apis.io/portone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/portone/llms/portone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portone-llms.txt
- group: other
  href: https://artifacts.apis.io/portone/overlays/portone-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/portone-overlay.yaml
- group: design
  href: https://artifacts.apis.io/portone/conventions/portone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/portone-conventions.yml
- group: design
  href: https://artifacts.apis.io/portone/conventions/portone-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/portone-conventions.yml
- group: design
  href: https://artifacts.apis.io/portone/errors/portone-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/portone-problem-types.yml
- group: build
  href: https://artifacts.apis.io/portone/errors/portone-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/portone-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/portone/conformance/portone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portone-conformance.yml
- group: design
  href: https://artifacts.apis.io/portone/data-model/portone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/portone-data-model.yml
- group: start
  href: https://artifacts.apis.io/portone/sandbox/portone-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/portone-sandbox.yml
- group: design
  href: https://artifacts.apis.io/portone/lifecycle/portone-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/portone-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://iamport.github.io/service-status/
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.portone.io/api/backward-compatibility
- group: operate
  href: https://artifacts.apis.io/portone/changelog/portone-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/portone-changelog.yml
- group: design
  href: https://artifacts.apis.io/portone/asyncapi/portone-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/portone-webhooks.yml
- group: other
  href: https://artifacts.apis.io/portone/compliance/portone-compliance.yml
  title: ''
  type: Attestations
  url: compliance/portone-compliance.yml
created: '2026-07-17'
description: PortOne (formerly Iamport) is a Korea-based payment orchestration platform that lets online businesses integrate one API to reach 100+ Korean and global payment methods and PSPs. The V2 REST API (api.portone.io) covers payments, billing keys, scheduled/recurring payments, identity verification, cash receipts, B2B tax invoices, and partner settlement, with the legacy V1 API still served at api.iamport.kr.
finops:
- has_sources: true
  method: derived
  name: PortOne Finops
  primary_unit: subscription
  service_category: ''
  slug: portone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/portone.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 8 tools listed.
  name: PortOne MCP Server
  slug: portone-mcp-server
modified: '2026-10-06'
name: PortOne
nav: Providers
network: true
overview: 'PortOne publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Banks API, Billing Keys API, Cash Receipts API, and 17 more. Tagged areas include Payments, Payment Orchestration, Fintech, South Korea, and Billing.


  The PortOne catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PortOne''s developer surface includes authentication, documentation, engineering blog, getting-started guide, support, signup flow, CLI, and 34 more developer resources.'
plans:
- name: PortOne Plans Pricing
  plan_count: 5
  slug: portone-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: PortOne Rate Limits
  slug: portone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: PortOne API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 14
  slug: portone-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.69
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 62.7
    developer_ergonomics: 82.0
    discoverability: 71.7
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/portone/portone-2026-08-17T081325.png
security:
- kind: authentication
  name: PortOne Authentication
  slug: portone-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: PortOne Domain Security
  slug: portone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PortOne Vulnerability Disclosure
  slug: portone-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PortOne Trust Center
  slug: portone-trust-center
  summary_line: PCI DSS, ISMS
skill_count: 3
skills:
- name: Run Korean identity verification with PortOne
  slug: portone-identity-verification
  url: https://artifacts.apis.io/portone/skills/portone-identity-verification.md
- name: Look up and cancel a PortOne payment
  slug: portone-lookup-and-cancel-payment
  url: https://artifacts.apis.io/portone/skills/portone-lookup-and-cancel-payment.md
- name: Charge a customer on file with a PortOne billing key
  slug: portone-recurring-billing
  url: https://artifacts.apis.io/portone/skills/portone-recurring-billing.md
slug: portone
tags:
- Payments
- Payment Orchestration
- Fintech
- South Korea
- Billing
- Identity Verification
website: https://portone.io/
---
