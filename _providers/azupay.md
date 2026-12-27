---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Azupay Agentic Access
  operation_count: 37
  slug: azupay-agentic-access
  summary_line: 37 operations · 21 acting · 1 human-in-the-loop
api_count: 6
apis:
- baseURL: https://api.azupay.com.au/v1
  baseurl_source: declared
  description: Manage API keys for your clients.
  name: Azupay API Keys API
  phrasing_intents:
  - id: apiKeysProvision
    intent: Create API keys for a sub-merchant
    question: How do I generate new API keys for a sub-merchant?
  - id: getApiKeys
    intent: List API keys for a sub-merchant
    question: Which API keys have been provisioned for my sub-merchant?
  - id: getApiKey
    intent: Get one API key
    question: What permissions does a specific API key have?
  - id: updateApiKeys
    intent: Enable or disable an API key
    question: Can I deactivate an API key that leaked?
  - id: enableClientOAuth2
    intent: Enable OAuth2 for a client
    question: How do I turn on OAuth2 for a sub-merchant?
  - id: getClientOAuth2
    intent: Get a client's OAuth2 configuration
    question: What OAuth2 settings are configured for a sub-merchant?
  phrasing_ops: 6
  slug: azupay-api-keys-api
- baseURL: https://api.azupay.com.au/v1
  baseurl_source: declared
  description: Fetch transaction, billing and other reports.
  name: Azupay Billing and Transaction Reports API
  phrasing_intents:
  - id: getReport
    intent: List billing reports for a month or date range
    question: Which billing reports are available for a given month?
  - id: downloadReport
    intent: Get a download link for a billing report
    question: How do I download a billing report once I have its ID?
  phrasing_ops: 2
  slug: azupay-billing-and-transaction-reports-api
- baseURL: https://api.azupay.com.au/v1
  baseurl_source: declared
  description: Before you submit a Payment you can validate if the PayID or BSB account of the recipient exists and is eligible to receive payments.
  name: Azupay Check Accounts API
  phrasing_intents:
  - id: checkAccountDetails
    intent: Confirm a payee's BSB and account details
    question: How do I confirm a payee's BSB and account number match their name?
  - id: enquireAccount
    intent: Check if a BSB can receive NPP or PayTo payments
    question: Can I send an NPP or PayTo payment to this BSB?
  - id: checkPayID
    intent: Check a PayID's registration and payment status
    question: Is a PayID registered and able to accept NPP payments?
  phrasing_ops: 3
  slug: azupay-check-accounts-api
- baseURL: https://api.azupay.com.au/v1
  baseurl_source: declared
  description: Would let you manage clients
  name: Azupay Clients API
  phrasing_intents:
  - id: createClient
    intent: Create a sub-client
    question: How do I add a new sub-client to my account?
  - id: deleteClient
    intent: Disable a sub-client
    question: How do I disable a sub-client I no longer use?
  - id: getClientLowBalanceAlertEmailAddresses
    intent: Get a client's low balance alert emails
    question: Who gets emailed when a sub-client's balance runs low?
  - id: updateClientLowBalanceAlertEmailAddresses
    intent: Set a client's low balance alert emails
    question: How do I change who gets notified when a sub-client's balance is low?
  - id: getClientLowBalanceAlertThreshold
    intent: Get a client's low balance alert threshold
    question: At what balance does a sub-client start getting low balance alerts?
  - id: updateClientLowBalanceAlertThreshold
    intent: Set a client's low balance alert threshold
    question: How do I change the balance level that triggers low balance alerts?
  phrasing_ops: 6
  slug: azupay-clients-api
- baseURL: https://api.azupay.com.au/v1
  baseurl_source: declared
  description: Obtain current dollar balances for Azupay products
  name: Azupay Current Balances API
  phrasing_intents:
  - id: getBalance
    intent: Get my current account balance
    question: What is my current Azupay account balance?
  phrasing_ops: 1
  slug: azupay-current-balances-api
- baseURL: https://api.azupay.com.au/v1
  baseurl_source: declared
  description: This API allows you to request Payments using mandates.
  name: Azupay Payment Agreement API
  phrasing_intents:
  - id: createPaymentAgreement
    intent: Create a payment agreement
    question: How do I set up a recurring payment agreement?
  - id: createPaymentAgreementAmendment
    intent: Amend a payment agreement
    question: How do I change the terms of an existing payment agreement?
  - id: changeStatusOfPaymentAgreement
    intent: Change a payment agreement's status
    question: How do I activate or deactivate a payment agreement?
  - id: searchPaymentAgreement
    intent: Search payment agreements
    question: Which payment agreements match a contract?
  - id: createOrUpdatePaymentScheduler
    intent: Create or amend a payment agreement scheduler
    question: How do I set up a recurring schedule on a payment agreement?
  - id: getPaymentScheduler
    intent: Get a payment agreement's scheduler
    question: What schedule is a payment agreement on?
  phrasing_ops: 6
  slug: azupay-payment-agreement-api
- baseURL: https://api.azupay.com.au/v1
  baseurl_source: declared
  description: This API generates a link to a one-time UX experience that enables payers to create and approve a PayTo Agreement, facilitating the setup of recurring payments through the Payment Initiation API or ba
  name: Azupay Payment Agreement Request API
  phrasing_intents:
  - id: createPaymentAgreementRequest
    intent: Request a payment agreement
    question: How do I ask a customer to agree to a recurring payment?
  phrasing_ops: 1
  slug: azupay-payment-agreement-request-api
- baseURL: https://api.azupay.com.au/v1
  baseurl_source: declared
  description: This API allows you to make outbound payments to PayID or NPP enabled BSB accounts.
  name: Azupay Payment API
  phrasing_intents:
  - id: getPayment
    intent: Check a payment's status
    question: Has the payment I made to a PayID actually settled?
  - id: makePayment
    intent: Pay a PayID or BSB/Account Number
    question: How do I pay someone using their PayID?
  - id: searchPayment
    intent: Search payments
    question: Which payments have I made over a period?
  phrasing_ops: 3
  slug: azupay-payment-api
- baseURL: https://api.azupay.com.au/v1
  baseurl_source: declared
  description: This API allows you to initiate Payments using mandates.
  name: Azupay Payment Initiation API
  phrasing_intents:
  - id: getPaymentInitiation
    intent: Get a PayTo payment initiation
    question: How do I look up a PayTo payment initiation by its ID?
  - id: makePaymentInitiation
    intent: Initiate a PayTo payment
    question: How do I send a PayTo payment to a recipient?
  - id: refundPaymentInitation
    intent: Refund a PayTo payment
    question: How do I refund a PayTo payment?
  - id: searchPaymentInitiation
    intent: Search PayTo payment initiations
    question: Which PayTo payments match a search?
  phrasing_ops: 4
  slug: azupay-payment-initiation-api
- baseURL: https://api.azupay.com.au/v1
  baseurl_source: declared
  description: This API allows your customers to make payments using PayID on your website, mobile app or over the counter.
  name: Azupay Payment Request API
  phrasing_intents:
  - id: createPayIdPaymentRequest
    intent: Create a payment request for a PayID
    question: How do I ask a customer to pay me by PayID?
  - id: deletePaymentRequest
    intent: Delete a payment request and deregister its PayID
    question: How do I cancel a payment request and free up its PayID?
  - id: getPaymentRequest
    intent: Check whether a customer paid a payment request
    question: Has my customer paid the payment request I sent them?
  - id: refundPaymentRequest
    intent: Refund a settled payment request
    question: How do I refund money to a customer after their payment request settled?
  - id: searchPaymentRequest
    intent: Search payment requests
    question: Which payment requests have I sent?
  phrasing_ops: 5
  slug: azupay-payment-request-api
artifact_total: 72
asyncapis:
- description: ''
  name: Azupay Webhooks
  slug: azupay-webhooks
collections:
- collection_type: open
  name: Azupay Check Accounts API
  slug: open-azupay-check-accounts
- collection_type: open
  name: Azupay Configuration API
  slug: open-azupay-configuration
- collection_type: open
  name: Azupay Payment Agreement API
  slug: open-azupay-payment-agreement
- collection_type: open
  name: Azupay Payment Request API
  slug: open-azupay-payment-request
- collection_type: open
  name: Azupay Payment API
  slug: open-azupay-payment
- collection_type: open
  name: Azupay Reports & Balance API
  slug: open-azupay-reports
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azupay/overview
- group: design
  href: https://artifacts.apis.io/azupay/rules/azupay-rules.yml
  title: ''
  type: Spectral
  url: rules/azupay-rules.yml
- group: design
  href: https://artifacts.apis.io/azupay/json-ld/azupay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/azupay-context.jsonld
- group: design
  href: https://artifacts.apis.io/azupay/vocabulary/azupay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/azupay-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/azupay/well-known/azupay-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/azupay-status-security.txt
- group: agent
  href: https://artifacts.apis.io/azupay/well-known/azupay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/azupay-well-known.yml
- group: other
  href: https://artifacts.apis.io/azupay/hosts/azupay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azupay-hosts.yml
- group: other
  href: https://artifacts.apis.io/azupay/vendors/azupay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/azupay-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/azupay/plans/azupay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/azupay-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/azupay/capabilities/azupay-capability-edges.yml
  title: Azupay Business Capability Map
  type: CapabilityMap
  url: capabilities/azupay-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/azupay/overlays/azupay-payment-request-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/azupay-payment-request-overlay.yaml
- group: other
  href: https://artifacts.apis.io/azupay/overlays/azupay-payment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/azupay-payment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/azupay/overlays/azupay-payment-agreement-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/azupay-payment-agreement-overlay.yaml
- group: other
  href: https://artifacts.apis.io/azupay/overlays/azupay-check-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/azupay-check-accounts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/azupay/overlays/azupay-reports-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/azupay-reports-overlay.yaml
- group: other
  href: https://artifacts.apis.io/azupay/overlays/azupay-configuration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/azupay-configuration-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/azupay/security/azupay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azupay-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/azupay/agentic-access/azupay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/azupay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/azupay/authentication/azupay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/azupay-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://azupay.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.azupay.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.azupay.com.au/docs/getting-started-1
- group: docs
  title: ''
  type: APIReference
  url: https://developer.azupay.com.au/reference/createpayidpaymentrequest
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.azupay.com.au/docs/getting-started-1
- group: start
  title: ''
  type: SignUp
  url: https://developer.azupay.com.au/docs/signing-up
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.azupay.com.au/changelog
- group: design
  title: ''
  type: Webhooks
  url: https://developer.azupay.com.au/docs/webhooks
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcentre.azupay.com.au/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azupay.com.au/
- group: commercial
  title: ''
  type: Pricing
  url: https://azupay.com.au/pricing
- group: company
  title: ''
  type: Blog
  url: https://azupay.com.au/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azupay.com.au/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://azupay.com.au/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://dashboard.azupay.com.au/
- group: auth
  href: https://artifacts.apis.io/azupay/scopes/azupay-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/azupay-scopes.yml
- group: design
  href: https://artifacts.apis.io/azupay/conventions/azupay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/azupay-conventions.yml
- group: design
  href: https://artifacts.apis.io/azupay/conventions/azupay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/azupay-conventions.yml
- group: design
  href: https://artifacts.apis.io/azupay/lifecycle/azupay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/azupay-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.azupay.com.au/docs/getting-started-1
- group: design
  href: https://artifacts.apis.io/azupay/errors/azupay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/azupay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/azupay/conformance/azupay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/azupay-conformance.yml
- group: design
  href: https://artifacts.apis.io/azupay/data-model/azupay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/azupay-data-model.yml
- group: start
  href: https://artifacts.apis.io/azupay/sandbox/azupay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/azupay-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/azupay/changelog/azupay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/azupay-changelog.yml
- group: design
  href: https://artifacts.apis.io/azupay/components/azupay-components.yml
  title: ''
  type: Components
  url: components/azupay-components.yml
- group: design
  href: https://artifacts.apis.io/azupay/asyncapi/azupay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/azupay-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/azupay/llms/azupay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azupay-llms.txt
- group: agent
  href: https://artifacts.apis.io/azupay/mcp/azupay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/azupay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/azupay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/azupay/terms/azupay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azupay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azupay/privacy/azupay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azupay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azupay/eligibility/azupay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azupay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/azupay/data-license/azupay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azupay-data-license.yml
created: '2026-07-24'
description: 'Azupay is an Australian real-time payments company that moves money over the New Payments Platform (NPP), the account-to-account rails operated by Australian Payments Plus. It is API-first: merchants and platforms embed Azupay to receive payments via PayID (AzupayId), send outbound payments to a PayID or BSB/account number (AzupayOut), and collect recurring or on-demand debits through PayTo mandates and payment agreements (AzupayTo). Azupay also offers Confirmation of Payee (CoP) account checks and PayID enquiry to reduce misdirected-payment and fraud risk, batch/file (ABA and SFTP) processing for bulk payouts and collections, reporting, balance management, sub-client and API-key management, and hosted UX apps (Pay by Bank, Disbursements, Subscriptions). Its public developer portal documents a REST API at api.azupay.com.au/v1 with a UAT environment, authenticated by API key (secret and distributable keys in the Authorization header) with OAuth 2.0 client-credentials available
  as an additional server-to-server option, plus webhooks for asynchronous payment status. Home market is Australia; the surface is genuinely self-serve and documented, though production access and some capabilities (sub-clients, OAuth2) are enabled per client by Azupay.'
finops:
- has_sources: true
  method: derived
  name: Azupay Finops
  primary_unit: ''
  service_category: ''
  slug: azupay-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccountCheckObj
  property_count: 6
  slug: azupay-account-check-obj
- name: AccountCheckResponseObj
  property_count: 6
  slug: azupay-account-check-response-obj
- name: AccountStatusExtraForPayIdObj
  property_count: 1
  slug: azupay-account-status-extra-for-pay-id-obj
- name: AccountStatusObj
  property_count: 1
  slug: azupay-account-status-obj
- name: ApiKeyUpdateObj
  property_count: 1
  slug: azupay-api-key-update-obj
- name: apiKeysProvisionObj
  property_count: 2
  slug: azupay-api-keys-provision-obj
- name: apiKeysProvisionResponseObj
  property_count: 5
  slug: azupay-api-keys-provision-response-obj
- name: BalanceObj
  property_count: 1
  slug: azupay-balance-obj
- name: BSBEnquiryObj
  property_count: 1
  slug: azupay-bsbenquiry-obj
- name: ClientObj
  property_count: 1
  slug: azupay-client-obj
- name: EnableOAuth2ResponseObj
  property_count: 6
  slug: azupay-enable-oauth2-response-obj
- name: GetApiKeyResponseObj
  property_count: 4
  slug: azupay-get-api-key-response-obj
- name: GetOAuth2ResponseObj
  property_count: 5
  slug: azupay-get-oauth2-response-obj
- name: LowBalanceEmailAddresses
  property_count: 1
  slug: azupay-low-balance-email-addresses
- name: LowBalanceThreshold
  property_count: 1
  slug: azupay-low-balance-threshold
- name: nextPageIdResponse
  property_count: 0
  slug: azupay-next-page-id-response
- name: PayIDEnquiryObj
  property_count: 5
  slug: azupay-pay-idenquiry-obj
- name: PaymentAgreementAmendmentObj
  property_count: 1
  slug: azupay-payment-agreement-amendment-obj
- name: PaymentAgreementAmendmentStatusObj
  property_count: 1
  slug: azupay-payment-agreement-amendment-status-obj
- name: PaymentAgreementObj
  property_count: 1
  slug: azupay-payment-agreement-obj
- name: PaymentAgreementRequestObj
  property_count: 1
  slug: azupay-payment-agreement-request-obj
- name: PaymentAgreementRequestStatusObj
  property_count: 1
  slug: azupay-payment-agreement-request-status-obj
- name: PaymentAgreementSearchObj
  property_count: 1
  slug: azupay-payment-agreement-search-obj
- name: PaymentAgreementStatusObj
  property_count: 1
  slug: azupay-payment-agreement-status-obj
- name: PaymentInitiationObj
  property_count: 1
  slug: azupay-payment-initiation-obj
- name: PaymentInitiationSearchObj
  property_count: 1
  slug: azupay-payment-initiation-search-obj
- name: PaymentInitiationSearchResponseObj
  property_count: 3
  slug: azupay-payment-initiation-search-response-obj
- name: PaymentInitiationStatusObj
  property_count: 1
  slug: azupay-payment-initiation-status-obj
- name: PaymentObj
  property_count: 1
  slug: azupay-payment-obj
- name: PaymentRequestObj
  property_count: 1
  slug: azupay-payment-request-obj
- name: PaymentRequestSearchObj
  property_count: 1
  slug: azupay-payment-request-search-obj
- name: PaymentRequestSearchResponseObj
  property_count: 2
  slug: azupay-payment-request-search-response-obj
- name: PaymentRequestStatusObj
  property_count: 1
  slug: azupay-payment-request-status-obj
- name: PaymentSchedulerResponse
  property_count: 2
  slug: azupay-payment-scheduler-response
- name: PaymentSearchObj
  property_count: 1
  slug: azupay-payment-search-obj
- name: PaymentSearchResponseObj
  property_count: 2
  slug: azupay-payment-search-response-obj
- name: PaymentStatusObj
  property_count: 1
  slug: azupay-payment-status-obj
- name: recordCount
  property_count: 0
  slug: azupay-record-count
- name: ReportLinkModel
  property_count: 1
  slug: azupay-report-link-model
- name: ReportListModel
  property_count: 2
  slug: azupay-report-list-model
- name: SetLowBalanceEmailAddresses
  property_count: 1
  slug: azupay-set-low-balance-email-addresses
- name: SetLowBalanceThreshold
  property_count: 1
  slug: azupay-set-low-balance-threshold
jsonld:
- class_count: 49
  name: Azupay Context
  property_count: 80
  slug: azupay-context
layout: provider
modified: '2026-07-24'
name: Azupay
nav: Providers
network: true
overview: 'Azupay publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including API Keys API, Billing and Transaction Reports API, Check Accounts API, and 7 more. Tagged areas include Payments, Australia, Real-Time Payments, Account-to-Account, and New Payments Platform.


  The Azupay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Azupay''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, changelog, pricing, and 46 more developer resources.'
plans:
- name: Azupay Plans Pricing
  plan_count: 3
  slug: azupay-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Azupay Rate Limits
  slug: azupay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Azupay API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: azupay-rules
scopes:
- name: Azupay Scopes
  scope_count: 1
  slug: azupay-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 20.4
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 58.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.09
  coverage:
    artifact_dirs: 48
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 69.1
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 54.1
    discoverability: 89.3
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 63.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/azupay/azupay-2026-07-25T202124.png
security:
- kind: authentication
  name: Azupay Authentication
  slug: azupay-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Azupay Domain Security
  slug: azupay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: azupay-confirmation-of-payee
  slug: azupay-confirmation-of-payee
  url: https://artifacts.apis.io/azupay/skills/azupay-confirmation-of-payee.md
- name: azupay-payto-agreement-and-debit
  slug: azupay-payto-agreement-and-debit
  url: https://artifacts.apis.io/azupay/skills/azupay-payto-agreement-and-debit.md
- name: azupay-receive-payid-payment
  slug: azupay-receive-payid-payment
  url: https://artifacts.apis.io/azupay/skills/azupay-receive-payid-payment.md
- name: azupay-send-payment
  slug: azupay-send-payment
  url: https://artifacts.apis.io/azupay/skills/azupay-send-payment.md
slug: azupay
tags:
- Payments
- Australia
- Real-Time Payments
- Account-to-Account
- New Payments Platform
- PayID
- PayTo
- Money Transfer
- Confirmation of Payee
- Open Banking
website: https://azupay.com.au/
---
