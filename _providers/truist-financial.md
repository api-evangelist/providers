---
access_model:
  confidence: medium
  gated: partner
  gated_source:
  - x-api-posture
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Truist Financial Agentic Access
  operation_count: 11
  slug: truist-financial-agentic-access
  summary_line: 11 operations
api_count: 4
apis:
- description: The Truist Personal and Small Business Client Contact API provides access to client contact information associated with personal and small business accounts, including address, phone number, and email
  name: Truist Personal and Small Business Client Contact API
  slug: truist-personal-small-business-client-contact-api
- description: The Truist Commercial Account Transaction Image API provides access to check images and transaction document images associated with commercial account transactions. Developers can retrieve front and b
  name: Truist Commercial Account Transaction Image API
  slug: truist-commercial-account-transaction-image-api
- description: 'The Truist Open Banking API provides secure, FDX-compliant (Financial Data Exchange) access to consumer and small business financial data, enabling authorized fintech applications to retrieve account '
  name: Truist Open Banking API
  slug: truist-open-banking-api
- description: The Truist Association Services API provides banking and payment capabilities tailored for associations, non-profit organizations, and community groups. The API supports dues collection, payment proce
  name: Truist Association Services API
  slug: truist-association-services-api
- baseURL: https://api.truist.com/v1
  baseurl_source: declared
  description: Personal and small business account operations
  name: Truist Financial Accounts API
  phrasing_intents:
  - id: listPersonalAccounts
    intent: List personal and small business accounts
    question: Which personal and small business deposit accounts belong to me?
  - id: getPersonalAccount
    intent: Get a personal or small business account
    question: What type and ownership details does one of my personal accounts have?
  - id: getPersonalAccountBalances
    intent: Get balances for a personal account
    question: What is the current and available balance of one of my personal accounts?
  phrasing_ops: 3
  slug: truist-financial-accounts-api
- baseURL: https://api.truist.com/v1
  baseurl_source: declared
  description: Commercial banking account operations
  name: Truist Financial Commercial Accounts API
  phrasing_intents:
  - id: listCommercialAccounts
    intent: List commercial deposit accounts
    question: Which commercial deposit accounts does my organization hold?
  - id: getCommercialAccount
    intent: Get a commercial account
    question: What are the details of one commercial deposit account?
  - id: getCommercialAccountBalances
    intent: Get balances for a commercial account
    question: What is the current and available balance on a commercial account?
  - id: getCommercialAccountSummary
    intent: Summarize balances across commercial accounts
    question: What is my organization's total commercial balance across all accounts?
  phrasing_ops: 4
  slug: truist-financial-commercial-accounts-api
- baseURL: https://api.truist.com/v1
  baseurl_source: declared
  description: Commercial account transaction operations
  name: Truist Financial Commercial Transactions API
  phrasing_intents:
  - id: listCommercialTransactions
    intent: List a commercial account's transactions
    question: What ACH, wire and check transactions cleared in my commercial account last month?
  - id: getCommercialTransaction
    intent: Get a commercial transaction
    question: What are the details of one commercial transaction?
  phrasing_ops: 2
  slug: truist-financial-commercial-transactions-api
- baseURL: https://api.truist.com/v1
  baseurl_source: declared
  description: Personal and small business transaction operations
  name: Truist Financial Transactions API
  phrasing_intents:
  - id: listPersonalTransactions
    intent: List personal account transactions
    question: How do I see my personal account's posted and pending transactions?
  - id: getPersonalTransaction
    intent: Get a personal transaction
    question: How do I look up one transaction on my personal account?
  phrasing_ops: 2
  slug: truist-financial-transactions-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: Returns account balances for a specific account
  name: Truist Commercial Account Balance API
  phrasing_intents:
  - id: getAccountInfo
    intent: Get a commercial account's balance
    question: What is the balance on my commercial account as of a specific date?
  phrasing_ops: 1
  slug: truist-commercial-account-balance-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: Eligible accounts for Real Time Payment Credit Transfer
  name: Truist Credit Transfers Account List API
  phrasing_intents:
  - id: getEligibleCreditTransfer
    intent: List accounts eligible for credit transfers
    question: Which of my accounts can send credit transfers?
  phrasing_ops: 1
  slug: truist-credit-transfers-account-list-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: Credit Transfer Acknowledge for an inbound credit transfer
  name: Truist Credit Transfers Acknowledge API
  phrasing_intents:
  - id: createRtpPaymentAcknowledgment
    intent: Acknowledge an inbound credit transfer
    question: How do I confirm receipt of an incoming RTP credit transfer?
  phrasing_ops: 1
  slug: truist-credit-transfers-acknowledge-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: Credit Transfers for a Real Time Payment
  name: Truist Credit Transfers API
  phrasing_intents:
  - id: createRtpCreditTransfer
    intent: Send a real-time credit transfer
    question: How do I send money to another bank in real time?
  - id: getRealTimePaymentTransactions
    intent: List real-time credit transfers
    question: Which real-time payments have I sent or received on an account?
  - id: updatePaymentStatus
    intent: Cancel a credit transfer
    question: How do I cancel a real-time payment I sent?
  phrasing_ops: 3
  slug: truist-credit-transfers-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: Approvals for Real Time Payment Credit Transfer
  name: Truist Credit Transfers Approval/Reject API
  phrasing_intents:
  - id: createRtpCreditTransferApprove
    intent: Approve or reject credit transfers
    question: How do I approve a batch of real-time credit transfers?
  - id: getRealTimePaymentApprovals
    intent: List pending credit transfer approvals
    question: Which real-time credit transfers are waiting for my approval?
  phrasing_ops: 2
  slug: truist-credit-transfers-approval-reject-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: Manage Event Notification Subscriptions
  name: Truist Event Notification Subscriptions API
  phrasing_intents:
  - id: createNotificationSubscription
    intent: Subscribe a callback URL to notifications
    question: How do I get my app notified when certain events happen by registering a callback URL?
  - id: getNotificationSubscription
    intent: Get a notification subscription
    question: What callback URL and category does a notification subscription have?
  - id: deleteNotificationSubscription
    intent: Unsubscribe a callback URL from notifications
    question: How do I stop my app from receiving notifications by deleting its subscription?
  phrasing_ops: 3
  slug: truist-event-notification-subscriptions-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: Manage Event Notifications
  name: Truist Event Notifications API
  phrasing_intents:
  - id: publishNotification
    intent: Publish a notification to the event bus
    question: How do I publish a notification to the event bus?
  phrasing_ops: 1
  slug: truist-event-notifications-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: Get ATM and branch location info - latitude, longitude, address, phone and fax
  name: Truist Location Information API
  phrasing_intents:
  - id: searchForAll
    intent: Find nearby branches and ATMs
    question: Where are the nearest BB&T branches and ATMs to an address?
  - id: searchForBranches
    intent: Find nearby branches
    question: Which branches are closest to my address?
  - id: searchForATMs
    intent: Find nearby ATMs
    question: Where are the ATMs closest to a ZIP code?
  phrasing_ops: 3
  slug: truist-location-information-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: View account money movement details
  name: Truist Money Movement API
  phrasing_intents:
  - id: getAccountPaymentNetworks
    intent: List payment networks available to an account
    question: Which payment networks can I send money through from this account?
  phrasing_ops: 1
  slug: truist-money-movement-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: OAuth 2.0 authorize and token services
  name: Truist OAuth 2.0 API
  phrasing_intents:
  - id: authorize
    intent: Start the OAuth consent flow
    question: How do I get a customer's consent to share their data?
  - id: token
    intent: Exchange a code or refresh token for an access token
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 2
  slug: truist-oauth-2-0-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: Search and view customer or customers
  name: Truist Personal Information API
  phrasing_intents:
  - id: getAccountContact
    intent: Get an account's contact details
    question: How do I get the contact information for a specific account?
  - id: getCustomerInfo
    intent: Get the current customer's personal information
    question: What personal information is stored for the user I'm signed in as?
  phrasing_ops: 2
  slug: truist-personal-information-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: Manage recipients
  name: Truist Recipients API
  phrasing_intents:
  - id: createRecipient
    intent: Register a data recipient
    question: How do I register my application as a data recipient?
  - id: getRecipient
    intent: Get a registered recipient
    question: What redirect URIs and scopes does a registered recipient have?
  - id: updateRecipient
    intent: Update a registered recipient
    question: How do I change the redirect URIs or scope of an existing recipient?
  - id: deleteRecipient
    intent: Delete a registered recipient
    question: How do I unregister a data recipient?
  phrasing_ops: 4
  slug: truist-recipients-api
- baseURL: https://api.truist.com/commercial
  baseurl_source: declared
  description: Request a customer consent grant
  name: Truist User Consent API
  phrasing_intents:
  - id: getConsentGrant
    intent: Get a consent grant
    question: How do I look up a consent grant by its ID?
  - id: revokeConsentGrant
    intent: Revoke a consent grant
    question: How do I revoke a customer's consent grant?
  phrasing_ops: 2
  slug: truist-user-consent-api
artifact_total: 82
collections:
- collection_type: open
  name: Truist Commercial Account Transactions API
  slug: open-truist-commercial-account-transactions
- collection_type: open
  name: Truist Commercial Accounts API
  slug: open-truist-commercial-accounts
- collection_type: open
  name: Truist Commercial Account Transactions Accounts API
  slug: open-truist-financial-accounts-api
- collection_type: open
  name: Truist Commercial Account Transactions Accounts Commercial Accounts API
  slug: open-truist-financial-commercial-accounts-api
- collection_type: open
  name: Truist Commercial Account Transactions Accounts Commercial Transactions API
  slug: open-truist-financial-commercial-transactions-api
- collection_type: open
  name: Truist Commercial Account Accounts Transactions API
  slug: open-truist-financial-transactions-api
- collection_type: open
  name: Truist Personal and Small Business Accounts API
  slug: open-truist-personal-small-business-accounts
- collection_type: open
  name: Truist Personal and Small Business Transactions API
  slug: open-truist-personal-small-business-transactions
common:
- group: design
  href: https://artifacts.apis.io/truist-financial/rules/truist-financial-rules.yml
  title: ''
  type: Spectral
  url: rules/truist-financial-rules.yml
- group: design
  href: https://artifacts.apis.io/truist-financial/rules/truist-financial-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/truist-financial-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/truist-financial/json-ld/truist-financial-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/truist-financial-context.jsonld
- group: design
  href: https://artifacts.apis.io/truist-financial/vocabulary/truist-financial-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truist-financial-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/truist-financial/data-model/truist-financial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truist-financial-data-model.yml
- group: design
  href: https://artifacts.apis.io/truist-financial/errors/truist-financial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/truist-financial-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/truist-financial/well-known/truist-financial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truist-financial-well-known.yml
- group: other
  href: https://artifacts.apis.io/truist-financial/hosts/truist-financial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truist-financial-hosts.yml
- group: build
  href: https://artifacts.apis.io/truist-financial/integrations/truist-financial-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/truist-financial-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/truist-financial/vendors/truist-financial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truist-financial-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.truist.com/wealth/work-with-us/leadership
- group: other
  href: https://artifacts.apis.io/truist-financial/capabilities/truist-financial-capability-edges.yml
  title: Truist Financial Business Capability Map
  type: CapabilityMap
  url: capabilities/truist-financial-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/truist-financial/plans/truist-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truist-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truist-financial/rate-limits/truist-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truist-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/truist-financial/finops/truist-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/truist-financial-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.truist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.truist.com/api/working-with-truist
- group: docs
  title: ''
  type: APIReference
  url: https://developer.truist.com/api/view-api
- group: start
  title: ''
  type: SignUp
  url: https://developer.truist.com/signup
- group: start
  title: ''
  type: Login
  url: https://developer.truist.com/ui/login/1000
- group: operate
  title: ''
  type: Support
  url: https://www.truist.com/support
- group: design
  href: https://artifacts.apis.io/truist-financial/conformance/truist-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truist-financial-conformance.yml
- group: agent
  href: https://artifacts.apis.io/truist-financial/agentic-access/truist-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truist-financial-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/truist-financial/security/truist-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truist-financial-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/truist-financial/authentication/truist-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truist-financial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/truist-financial/scopes/truist-financial-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/truist-financial-scopes.yml
- group: company
  title: Truist Website
  type: Website
  url: https://www.truist.com
- group: start
  title: Developer Center
  type: Portal
  url: https://developer.truist.com/
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://developer.truist.com/api/working-with-truist
- group: auth
  title: Authentication
  type: Authentication
  url: https://developer.truist.com/api/working-with-truist
- group: start
  title: Open Banking Portal
  type: Portal
  url: https://truist-1132.my.site.com/truist/s/
- group: design
  title: Spectral Rules
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/truist-financial/refs/heads/main/rules/truist-financial-rules.yml
- group: company
  title: Investor Relations
  type: InvestorRelations
  url: https://investor.truist.com/
- group: company
  title: About Truist
  type: About
  url: https://www.truist.com/about-truist
- group: company
  title: Press Releases
  type: Blog
  url: https://ir.truist.com/news-releases
- group: company
  title: Truist on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/truistfinancial
- group: other
  title: Truist on X (Twitter)
  type: X
  url: https://twitter.com/Truist
- group: build
  title: Truist on GitHub
  type: GitHub
  url: https://github.com/truistbank
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.truist.com/privacy-security
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.truist.com/about-truist/terms-conditions
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.truist.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://media.truist.com/news-releases?pagetemplate=rss
- group: docs
  title: ''
  type: APIReference
  url: https://developer.truist.com/api/personal-and-small-business-accounts/documentation
coverage:
  checked: '2026-12-11'
  detail: Developer docs require authentication (HTTP 403).
  evidence:
  - status: 403
    url: https://developer.truist.com/api/commercial-accounts/overview
  reason: auth-required
  state: gated
created: '2026-03-21'
description: Truist Financial Corporation is a purpose-driven financial services company headquartered in Charlotte, North Carolina, formed by the merger of BB&T and SunTrust Banks in 2019. As one of the ten largest commercial banks in the United States, Truist offers a comprehensive suite of developer APIs through its Developer Center, enabling financial institutions, fintech companies, and enterprise clients to integrate banking capabilities into their applications. The platform covers personal and small business banking, commercial accounts, transactions, open banking, and association services, with OAuth 2.0 and API key authentication. Truist launched FDX-compliant open banking in 2026, partnering with Mastercard and Plaid to enable secure, tokenized financial data sharing for consumers and businesses.
examples:
- key_count: 2
  name: Truist Get Personal Account Balances Example
  slug: truist-get-personal-account-balances-example
- key_count: 2
  name: Truist List Commercial Accounts Example
  slug: truist-list-commercial-accounts-example
- key_count: 2
  name: Truist List Commercial Transactions Example
  slug: truist-list-commercial-transactions-example
- key_count: 2
  name: Truist List Personal Accounts Example
  slug: truist-list-personal-accounts-example
- key_count: 2
  name: Truist List Personal Transactions Example
  slug: truist-list-personal-transactions-example
features:
- 'Truist Financial: API access via partner / B2B contracts only'
- No public API pricing published — contact enterprise sales
- Truist banking APIs are commercial banking integrations available to enterprise treasury management customers.
finops:
- has_sources: true
  method: generated
  name: Truist Financial Finops
  primary_unit: ''
  service_category: Banking
  slug: truist-financial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/truist-financial.png
json_schemas:
- name: Commercial account eligible account list
  property_count: 4
  slug: bbandt-corp-account-detail
- name: Commercial Account List
  property_count: 1
  slug: bbandt-corp-account-list
- name: Payment acknowledgement request
  property_count: 1
  slug: bbandt-corp-acknowledge-payment-request
- name: Payment acknowledgement response
  property_count: 1
  slug: bbandt-corp-acknowledge-payment-response
- name: ATMs Entity
  property_count: 1
  slug: bbandt-corp-atms
- name: Branches Entity
  property_count: 1
  slug: bbandt-corp-branches
- name: Request definition for status update
  property_count: 2
  slug: bbandt-corp-cancel-payment-request
- name: Consent Grant entity
  property_count: 11
  slug: bbandt-corp-consent-grant
- name: Consent revocation request entity
  property_count: 2
  slug: bbandt-corp-consent-revocation-request
- name: Customer entity
  property_count: 5
  slug: bbandt-corp-customer
- name: All reported transactions
  property_count: 1
  slug: bbandt-corp-get-approvals-payment-response
- name: All or ATM Locations
  property_count: 1
  slug: bbandt-corp-locations
- name: MultipleRtpPaymentRequest.
  property_count: 1
  slug: bbandt-corp-multiple-rtp-payment-request
- name: Notification entity
  property_count: 8
  slug: bbandt-corp-notification
- name: Notification Subscription entity
  property_count: 6
  slug: bbandt-corp-notification-subscription
- name: Recipient Request
  property_count: 12
  slug: bbandt-corp-recipient-request
- name: Response definition for the RTP Transfer
  property_count: 1
  slug: bbandt-corp-rtp-response
- name: TokenRequest
  property_count: 6
  slug: bbandt-corp-token-request
- name: TokenResponse
  property_count: 8
  slug: bbandt-corp-token-response
- name: Transactions entity
  property_count: 2
  slug: bbandt-corp-transactions
- name: Request definition for status update
  property_count: 2
  slug: bbandt-corp-update-payment-request
- name: Succcessful response for payment update
  property_count: 2
  slug: bbandt-corp-update-payment-response
- name: AccountBalances
  property_count: 6
  slug: truist-financial-account-balances
- name: AccountListResponse
  property_count: 2
  slug: truist-financial-account-list-response
- name: Truist Account
  property_count: 9
  slug: truist-financial-account
- name: CommercialAccountBalances
  property_count: 9
  slug: truist-financial-commercial-account-balances
- name: CommercialAccountListResponse
  property_count: 2
  slug: truist-financial-commercial-account-list-response
- name: CommercialAccount
  property_count: 9
  slug: truist-financial-commercial-account
- name: CommercialAccountSummary
  property_count: 6
  slug: truist-financial-commercial-account-summary
- name: CommercialTransactionListResponse
  property_count: 4
  slug: truist-financial-commercial-transaction-list-response
- name: CommercialTransaction
  property_count: 17
  slug: truist-financial-commercial-transaction
- name: TransactionListResponse
  property_count: 4
  slug: truist-financial-transaction-list-response
- name: Truist Transaction
  property_count: 21
  slug: truist-financial-transaction
json_structures:
- name: Truist Financial Account Structure
  property_count: 0
  slug: truist-financial-account-structure
- name: Truist Financial Transaction Structure
  property_count: 0
  slug: truist-financial-transaction-structure
jsonld:
- class_count: 10
  name: Truist Financial Context
  property_count: 22
  slug: truist-financial-context
layout: provider
modified: '2026-05-19'
name: Truist Financial
nav: Providers
network: true
overview: 'Truist Financial publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Accounts API, Commercial Accounts API, Commercial Transactions API, and 18 more. Tagged areas include Banking, Financial Services, Open Banking, Commercial Banking, and Consumer Banking.


  The Truist Financial catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Truist Financial''s developer surface includes documentation, API reference, signup flow, support, authentication, developer portal, getting-started guide, and 36 more developer resources.'
plans:
- name: Truist Financial Plans Pricing
  plan_count: 1
  slug: truist-financial-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Truist Financial Rate Limits
  slug: truist-financial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Truist Financial — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: truist-financial-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Truist Financial API Rules
  rule_count: 12
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 8
  slug: truist-financial-rules
scopes:
- name: Truist Financial Scopes
  scope_count: 4
  slug: truist-financial-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 20.4
      score: 36.5
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 45.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.56
  coverage:
    artifact_dirs: 35
    catalog_earned: 73.0
    catalog_earned_first_party: 0.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 45.5
    contract_quality: 73.5
    developer_ergonomics: 27.9
    discoverability: 80.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fdx
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/truist-financial/truist-financial-2026-06-20T195759.png
security:
- kind: authentication
  name: Truist Financial Authentication
  slug: truist-financial-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Truist Financial Domain Security
  slug: truist-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: truist-financial
tags:
- Banking
- Financial Services
- Open Banking
- Commercial Banking
- Consumer Banking
- Payments
- Account
- Transaction
- Fortune 500
- Truist
- BB&T
website: https://www.truist.com
---
