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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Astrada Agentic Access
  operation_count: 50
  slug: astrada-agentic-access
  summary_line: 50 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Manage connected bank accounts. Bank accounts are created automatically when a bank link enrollment is completed.
  name: Astrada Bank Accounts API
  phrasing_intents:
  - id: DeleteBankAccount
    intent: Delete a bank account
    question: How do I delete a bank account and its transactions?
  - id: GetBankAccount
    intent: Get a bank account
    question: What are the details of a specific bank account?
  - id: UpdateBankAccount
    intent: Link cards to a bank account
    question: How do I link cards to a bank account for transaction matching?
  - id: LinkEnrolledCards
    intent: Link enrolled cards to bank accounts
    question: How do I match enrolled cards to bank accounts by mask?
  - id: ListBankAccounts
    intent: List bank accounts
    question: Which bank accounts belong to a subaccount?
  - id: RefreshBankAccount
    intent: Refresh a bank account
    question: How do I pull fresh data for a bank account?
  phrasing_ops: 6
  slug: astrada-bank-accounts-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Manage bank enrollment links. A bank link represents an invitation for a user to connect their bank account via Plaid.
  name: Astrada Bank Links API
  phrasing_intents:
  - id: CreateBankLink
    intent: Create a bank link
    question: How do I start a bank enrollment for a customer?
  - id: ListBankLinks
    intent: List bank links
    question: Which bank links have I created?
  - id: DeleteBankLink
    intent: Delete a bank link
    question: How do I disconnect a customer's bank account?
  - id: GetBankLink
    intent: Get a bank link
    question: What state is my bank link in?
  - id: PatchBankLink
    intent: Complete a bank link
    question: How do I mark a bank link as completed?
  - id: SyncBankLink
    intent: Sync a bank link's transactions
    question: How do I force a fresh fetch of a bank link's transactions?
  - id: UpdateBankLinkWebhook
    intent: Update a bank link's webhook
    question: How do I change where bank link events are delivered?
  phrasing_ops: 7
  slug: astrada-bank-links-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Manage bank subscriptions (Plaid connections). A subscription represents an active connection to a financial institution.
  name: Astrada Bank Subscriptions API
  phrasing_intents:
  - id: GetBankSubscription
    intent: Get a bank subscription
    question: What is the connection state of one bank subscription?
  - id: GetBankSubscriptionByConnection
    intent: Get a bank subscription by connection ID
    question: How do I find the bank subscription for a Plaid item ID?
  - id: ListBankSubscriptions
    intent: List bank subscriptions
    question: Which bank connections are active on my account?
  - id: UpdateBankSubscriptionWebhook
    intent: Change a bank subscription's webhook URL
    question: How do I get transaction events sent to a new webhook URL?
  phrasing_ops: 4
  slug: astrada-bank-subscriptions-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Access bank transactions synced from connected accounts. Transactions are ingested via Plaid and can be matched against card transactions.
  name: Astrada Bank Transactions API
  phrasing_intents:
  - id: GetBankTransaction
    intent: Get one bank transaction
    question: What is the match status of a specific bank transaction?
  - id: ListBankTransactions
    intent: List bank transactions for a card
    question: Which transactions were posted to a card?
  - id: TriggerBankTransactionWebhooks
    intent: Re-send bank transaction webhooks
    question: How do I re-send webhooks for transactions I missed?
  phrasing_ops: 3
  slug: astrada-bank-transactions-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: BIN Lookup
  name: Astrada Bin Lookup API
  phrasing_intents:
  - id: BinLookup
    intent: Look up card details from a BIN
    question: Which card network and issuing bank issued a given BIN?
  phrasing_ops: 1
  slug: astrada-bin-lookup-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Card resource
  name: Astrada Card API
  phrasing_intents:
  - id: GetCard
    intent: Get a card's details
    question: What details are stored on a card?
  - id: GetCardholder
    intent: Get a cardholder's details
    question: Who is the cardholder of a card?
  - id: UpdateCardholder
    intent: Update a cardholder's details
    question: Can I simulate cardholder data for testing?
  - id: ListCards
    intent: List cards
    question: Which cards are linked to my account?
  phrasing_ops: 4
  slug: astrada-card-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Card Subscription resource
  name: Astrada Card Subscription API
  phrasing_intents:
  - id: GetCardSubscription
    intent: Get a card subscription
    question: What are the details of a card subscription?
  - id: UpdateCardSubscription
    intent: Update a card subscription
    question: Can I change the data-sharing state of a card subscription?
  - id: ListCardSubscriptions
    intent: List card subscriptions
    question: Which card subscriptions does my account have?
  phrasing_ops: 3
  slug: astrada-card-subscription-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Card Verification
  name: Astrada Card Verification API
  phrasing_intents:
  - id: CardVerificationAttemptLockoutUnlock
    intent: Clear a card's verification attempt lockout
    question: How do I re-enable 3D Secure verification on a card that's been throttled by too many failed attempts?
  - id: CardVerificationList
    intent: List a card's 3D Secure verifications
    question: What 3D Secure verifications has a card had, most recent first?
  - id: GetCardVerification
    intent: Get a 3D Secure verification
    question: What is the current status of a specific 3D Secure verification?
  phrasing_ops: 3
  slug: astrada-card-verification-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Enrollment methods resource
  name: Astrada Enrollment Methods API
  phrasing_intents:
  - id: EnrollmentMethods
    intent: List enrollment methods for a BIN
    question: Which enrollment methods are available for a card BIN?
  phrasing_ops: 1
  slug: astrada-enrollment-methods-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Network bulk feed resource
  name: Astrada Network Bulk Feeds API
  phrasing_intents:
  - id: CreateNetworkBulkFeed
    intent: Register a network bulk enrollment feed
    question: How do I register a new bulk feed for a card network?
  - id: ListNetworkBulkFeeds
    intent: List network bulk enrollment feeds
    question: Which card networks have bulk enrollment feeds registered under my account?
  - id: GetNetworkBulkFeed
    intent: Get a network bulk feed
    question: What details are stored for one network bulk feed?
  phrasing_ops: 3
  slug: astrada-network-bulk-feeds-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Subaccount resource
  name: Astrada Subaccounts API
  phrasing_intents:
  - id: CreateSubaccount
    intent: Create a subaccount
    question: How do I create a subaccount with its own network and regional settings?
  - id: GetSubaccounts
    intent: List subaccounts
    question: Which subaccounts exist under my account?
  - id: GetSubaccount
    intent: Get a subaccount
    question: What configurations does a particular subaccount have?
  - id: UpdateSubaccount
    intent: Update a subaccount's configurations
    question: Can I change the name or verification policy of an existing subaccount?
  phrasing_ops: 4
  slug: astrada-subaccounts-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Access transaction matches between bank and card transactions, including confidence scores and match reasoning.
  name: Astrada Transaction Matches API
  phrasing_intents:
  - id: GetTransactionMatch
    intent: Get a transaction match
    question: How confident is a given transaction match?
  - id: ListTransactionMatches
    intent: List transaction matches
    question: Which bank transactions are matched to a card transaction?
  phrasing_ops: 2
  slug: astrada-transaction-matches-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Transaction messages resource
  name: Astrada Transaction Messages API
  phrasing_intents:
  - id: GetRawTransactionMessageById
    intent: Get the raw bytes of a transaction message
    question: Can I fetch the raw bytes of a transaction message by its ID?
  - id: GetTransactionMessageById
    intent: Get a parsed transaction message
    question: What type is a transaction message and what transactional data does it carry?
  phrasing_ops: 2
  slug: astrada-transaction-messages-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Transaction resource
  name: Astrada Transactions API
  phrasing_intents:
  - id: GetTransactionById
    intent: Get a transaction
    question: How do I look up one transaction by its ID?
  - id: GetTransactions
    intent: List transactions
    question: Which transactions have I processed?
  phrasing_ops: 2
  slug: astrada-transactions-api
- baseURL: https://api.astrada.co
  baseurl_source: declared
  description: Manage webhooks
  name: Astrada Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook
    question: How do I start receiving event notifications by webhook?
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured on my account?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop event notifications going to a webhook?
  - id: getWebhook
    intent: Get a webhook's configuration
    question: What URL and event types does a specific webhook use?
  - id: updateWebhook
    intent: Change a webhook's URL or event types
    question: Can I point an existing webhook at a new URL?
  phrasing_ops: 5
  slug: astrada-webhooks-api
artifact_total: 79
asyncapis:
- description: Webhook event surface for the Astrada API, generated from the documented Event Types and webhook delivery mechanics. Astrada delivers events via HTTP POST to registered HTTPS endpoints with at-least-o
  name: Astrada Webhook Events
  slug: astrada-events-asyncapi
- description: ''
  name: Astrada Webhooks
  slug: astrada-webhooks
collections:
- collection_type: postman
  name: Astrada bank-accounts API
  slug: postman-astrada-bank-accounts-api
- collection_type: postman
  name: Astrada bank-accounts bank-links API
  slug: postman-astrada-bank-links-api
- collection_type: postman
  name: Astrada bank-accounts bank-subscriptions API
  slug: postman-astrada-bank-subscriptions-api
- collection_type: postman
  name: Astrada bank-accounts bank-transactions API
  slug: postman-astrada-bank-transactions-api
- collection_type: postman
  name: Astrada bank-accounts bin-lookup API
  slug: postman-astrada-bin-lookup-api
- collection_type: postman
  name: Astrada bank-accounts card API
  slug: postman-astrada-card-api
- collection_type: postman
  name: Astrada bank-accounts card-subscription API
  slug: postman-astrada-card-subscription-api
- collection_type: postman
  name: Astrada bank-accounts card-verification API
  slug: postman-astrada-card-verification-api
- collection_type: postman
  name: Astrada bank-accounts enrollment-methods API
  slug: postman-astrada-enrollment-methods-api
- collection_type: postman
  name: Astrada bank-accounts network-bulk-feeds API
  slug: postman-astrada-network-bulk-feeds-api
- collection_type: postman
  name: Astrada bank-accounts subaccounts API
  slug: postman-astrada-subaccounts-api
- collection_type: postman
  name: Astrada bank-accounts transaction-matches API
  slug: postman-astrada-transaction-matches-api
- collection_type: postman
  name: Astrada bank-accounts transaction-messages API
  slug: postman-astrada-transaction-messages-api
- collection_type: postman
  name: Astrada bank-accounts transactions API
  slug: postman-astrada-transactions-api
- collection_type: postman
  name: Astrada bank-accounts webhooks API
  slug: postman-astrada-webhooks-api
- collection_type: open
  name: Astrada bank-accounts API
  slug: open-astrada-bank-accounts-api
- collection_type: open
  name: Astrada bank-accounts bank-links API
  slug: open-astrada-bank-links-api
- collection_type: open
  name: Astrada bank-accounts bank-subscriptions API
  slug: open-astrada-bank-subscriptions-api
- collection_type: open
  name: Astrada bank-accounts bank-transactions API
  slug: open-astrada-bank-transactions-api
- collection_type: open
  name: Astrada bank-accounts bin-lookup API
  slug: open-astrada-bin-lookup-api
- collection_type: open
  name: Astrada bank-accounts card API
  slug: open-astrada-card-api
- collection_type: open
  name: Astrada bank-accounts card-subscription API
  slug: open-astrada-card-subscription-api
- collection_type: open
  name: Astrada bank-accounts card-verification API
  slug: open-astrada-card-verification-api
- collection_type: open
  name: Astrada bank-accounts enrollment-methods API
  slug: open-astrada-enrollment-methods-api
- collection_type: open
  name: Astrada bank-accounts network-bulk-feeds API
  slug: open-astrada-network-bulk-feeds-api
- collection_type: open
  name: Astrada bank-accounts subaccounts API
  slug: open-astrada-subaccounts-api
- collection_type: open
  name: Astrada bank-accounts transaction-matches API
  slug: open-astrada-transaction-matches-api
- collection_type: open
  name: Astrada bank-accounts transaction-messages API
  slug: open-astrada-transaction-messages-api
- collection_type: open
  name: Astrada bank-accounts transactions API
  slug: open-astrada-transactions-api
- collection_type: open
  name: Astrada bank-accounts webhooks API
  slug: open-astrada-webhooks-api
common:
- group: design
  href: https://artifacts.apis.io/astrada/rules/astrada-rules.yml
  title: ''
  type: Spectral
  url: rules/astrada-rules.yml
- group: design
  href: https://artifacts.apis.io/astrada/json-ld/astrada-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/astrada-context.jsonld
- group: design
  href: https://artifacts.apis.io/astrada/vocabulary/astrada-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/astrada-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/astrada/hosts/astrada-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astrada-hosts.yml
- group: other
  href: https://artifacts.apis.io/astrada/vendors/astrada-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astrada-vendors.yml
- group: build
  href: https://artifacts.apis.io/astrada/packages/astrada-packages.yml
  title: ''
  type: SDKs
  url: packages/astrada-packages.yml
- group: build
  href: https://artifacts.apis.io/astrada/packages/astrada-packages.yml
  title: ''
  type: Packages
  url: packages/astrada-packages.yml
- group: other
  href: https://artifacts.apis.io/astrada/capabilities/astrada-capability-edges.yml
  title: Astrada Business Capability Map
  type: CapabilityMap
  url: capabilities/astrada-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/astrada/overlays/astrada-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/astrada-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/astrada/overview
- group: commercial
  href: https://artifacts.apis.io/astrada/terms/astrada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astrada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astrada/privacy/astrada-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astrada-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astrada/compliance/astrada-compliance.yml
  title: ''
  type: Attestations
  url: compliance/astrada-compliance.yml
- group: other
  href: https://artifacts.apis.io/astrada/eligibility/astrada-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astrada-eligibility.yml
- group: company
  title: ''
  type: Website
  url: https://astrada.co/
- group: start
  title: ''
  type: Portal
  url: https://docs.astrada.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.astrada.co/docs/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.astrada.co/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.astrada.co/docs/getting-started-1
- group: company
  title: ''
  type: Blog
  url: https://astrada.co/blog
- group: operate
  title: ''
  type: Support
  url: https://astrada.co/company/contact
- group: start
  title: ''
  type: SignUp
  url: https://astrada.co/company/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.astrada.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://astrada.co/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://astrada.co/legal
- group: auth
  title: ''
  type: Security
  url: https://astrada.co/security
- group: auth
  title: ''
  type: Compliance
  url: https://astrada.co/security
- group: auth
  href: https://artifacts.apis.io/astrada/authentication/astrada-authentication.yml
  title: ''
  type: Authentication
  url: authentication/astrada-authentication.yml
- group: auth
  href: https://artifacts.apis.io/astrada/scopes/astrada-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/astrada-scopes.yml
- group: design
  href: https://artifacts.apis.io/astrada/conventions/astrada-conventions.yml
  title: ''
  type: Conventions
  url: conventions/astrada-conventions.yml
- group: design
  href: https://artifacts.apis.io/astrada/errors/astrada-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/astrada-problem-types.yml
- group: build
  href: https://artifacts.apis.io/astrada/errors/astrada-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/astrada-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/astrada/lifecycle/astrada-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/astrada-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/astrada/changelog/astrada-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/astrada-changelog.yml
- group: start
  href: https://artifacts.apis.io/astrada/sandbox/astrada-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/astrada-sandbox.yml
- group: design
  href: https://artifacts.apis.io/astrada/components/astrada-components.yml
  title: ''
  type: Components
  url: components/astrada-components.yml
- group: design
  href: https://artifacts.apis.io/astrada/data-model/astrada-data-model.yml
  title: ''
  type: DataModel
  url: data-model/astrada-data-model.yml
- group: design
  href: https://artifacts.apis.io/astrada/conformance/astrada-conformance.yml
  title: ''
  type: Conformance
  url: conformance/astrada-conformance.yml
- group: docs
  href: https://artifacts.apis.io/astrada/asyncapi/astrada-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/astrada-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/astrada/asyncapi/astrada-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/astrada-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/astrada/mcp/astrada-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/astrada-mcp.yml
- group: agent
  href: https://artifacts.apis.io/astrada/llms/astrada-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astrada-llms.txt
- group: agent
  href: https://artifacts.apis.io/astrada/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/astrada/agentic-access/astrada-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/astrada-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/astrada/security/astrada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astrada-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/astrada/security/astrada-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/astrada-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/astrada/security/astrada-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/astrada-trust-center.yml
created: '2026-07-17'
description: Astrada is the data layer for autonomous finance, providing real-time, structured card transaction data pulled directly from the card networks rather than relying on delayed bank feeds. Its Transaction Data API lets expense management, travel, and accounting/ERP platforms enroll corporate cards (with 3DS cardholder verification), receive real-time transaction messages and enriched transactions, link bank accounts, and auto-reconcile card-to-bank activity. Founded in 2024 by Salman Syed (ex-Mastercard, Marqeta, Fidel API), Astrada is PCI DSS v4 Level 1 certified, a Mastercard Start Path and Visa Ventures portfolio company, and is backed by QED Investors.
image: https://files.readme.io/45785f4-brandmark-blue.svg
json_schemas:
- name: bank-account
  property_count: 19
  slug: astrada-bank-account
- name: bank-link
  property_count: 11
  slug: astrada-bank-link
- name: bank-subscription
  property_count: 11
  slug: astrada-bank-subscription
- name: bank-transaction
  property_count: 19
  slug: astrada-bank-transaction
- name: bin-lookup
  property_count: 7
  slug: astrada-bin-lookup
- name: card
  property_count: 11
  slug: astrada-card
- name: card-subscription
  property_count: 14
  slug: astrada-card-subscription
- name: card-verification
  property_count: 13
  slug: astrada-card-verification
- name: cardholder
  property_count: 8
  slug: astrada-cardholder
- name: create-subaccount-configurations
  property_count: 3
  slug: astrada-create-subaccount-configurations
- name: customer-enrollment-policy
  property_count: 3
  slug: astrada-customer-enrollment-policy
- name: link
  property_count: 8
  slug: astrada-link
- name: network-bulk-feeds
  property_count: 11
  slug: astrada-network-bulk-feeds
- name: raw-transaction-message
  property_count: 2
  slug: astrada-raw-transaction-message
- name: subaccount
  property_count: 10
  slug: astrada-subaccount
- name: transaction-match
  property_count: 12
  slug: astrada-transaction-match
- name: transaction-message
  property_count: 20
  slug: astrada-transaction-message
- name: transaction
  property_count: 18
  slug: astrada-transaction
- name: verification-policy
  property_count: 3
  slug: astrada-verification-policy
- name: webhook-event-types
  property_count: 0
  slug: astrada-webhook-event-types
- name: webhook
  property_count: 9
  slug: astrada-webhook
jsonld:
- class_count: 25
  name: Astrada Context
  property_count: 133
  slug: astrada-context
layout: provider
modified: '2026-07-18'
name: Astrada
nav: Providers
network: true
overview: 'Astrada publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Bank Accounts API, Bank Links API, Bank Subscriptions API, and 12 more. Tagged areas include Company, Fintech, Payments, Card Data, and Transaction Data.


  The Astrada catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Astrada''s developer surface includes developer portal, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 40 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Astrada API Rules
  rule_count: 67
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 13
  slug: astrada-rules
scopes:
- name: Astrada Scopes
  scope_count: 34
  slug: astrada-scopes
  summary_line: 34 scopes · implicit
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.13
      facet: regulatory
      mean: 19.5
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.39
  coverage:
    artifact_dirs: 45
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 71.6
    developer_ergonomics: 72.7
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/astrada/astrada-2026-07-25T201455.png
security:
- kind: authentication
  name: Astrada Authentication
  slug: astrada-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Astrada Domain Security
  slug: astrada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Astrada Vulnerability Disclosure
  slug: astrada-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Astrada Trust Center
  slug: astrada-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 3
skills:
- name: enroll-a-card-and-monitor-its-transactions
  slug: astrada-enroll-and-monitor-card
  url: https://artifacts.apis.io/astrada/skills/astrada-enroll-and-monitor-card.md
- name: link-a-bank-account-and-reconcile-card-transactions
  slug: astrada-link-bank-and-reconcile
  url: https://artifacts.apis.io/astrada/skills/astrada-link-bank-and-reconcile.md
- name: register-and-verify-astrada-webhooks
  slug: astrada-manage-webhooks
  url: https://artifacts.apis.io/astrada/skills/astrada-manage-webhooks.md
slug: astrada
tags:
- Company
- Fintech
- Payments
- Card Data
- Transaction Data
- Reconciliation
- Expense Management
- Data Infrastructure
website: https://astrada.co/
---
