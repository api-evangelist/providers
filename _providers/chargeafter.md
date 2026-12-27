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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.4
  scored_at: '2026-12-26'
api_count: 13
apis:
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The Accounts API from ChargeAfter — 10 operation(s) for accounts.
  name: ChargeAfter Accounts API
  phrasing_intents:
  - id: postV2AccountsCharge
    intent: Charge a customer's approved account
    question: How do I charge a customer's approved account using its account token?
  - id: postV2Accounts
    intent: Create a new account
    question: How do I create a new account for a consumer?
  - id: putV2AccountsLookupAccountId
    intent: Look up an account by card or account details
    question: How do I find an account using the customer's credit card details?
  - id: postV2AccountsConfirmation
    intent: Confirm an application and cart for an account
    question: How do I confirm an application and cart for an account token?
  - id: getV2AccountsByAccountTokenCreditcard
    intent: Get a customer's credit card details
    question: What card details are on file for a customer's account?
  - id: getV2AccountsByAccountTokenCredit
    intent: Get a customer's credit limit and balance
    question: What is the credit limit and balance on a customer's account?
  - id: getV2AccountsByAccountToken
    intent: Get a customer's account details
    question: What are the details of a customer's account?
  - id: getV2AccountsLookupLenderAccountId
    intent: Look up a lender account by personal account number
    question: How do I find a lender's account from a customer's personal account number?
  phrasing_ops: 10
  slug: chargeafter-accounts-api
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The ApplicationsV3 API from ChargeAfter — 2 operation(s) for applicationsv3.
  name: ChargeAfter Applications V3 API
  phrasing_intents:
  - id: getV2CheckoutApplicationsByApplicationIdStatus
    intent: Check a checkout application's status
    question: Has the customer finished the checkout flow for my application?
  - id: getV2CheckoutApplicationsByApplicationIdToken
    intent: Get a token to resume a checkout application
    question: How do I resume the checkout flow for a customer's application?
  phrasing_ops: 2
  slug: chargeafter-applicationsv3-api
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The Charges API from ChargeAfter — 8 operation(s) for charges.
  name: ChargeAfter Charges API
  phrasing_intents:
  - id: postV2PostSaleCharges
    intent: Authorize a payment
    question: How do I capture a customer's card before shipping their order?
  - id: getV2PostSaleChargesByChargeid
    intent: Get a charge's details
    question: What are the current details of a charge I authorized?
  - id: patchV2PostSaleChargesByChargeid
    intent: Update a charge
    question: Can I change the merchant order ID on a charge?
  - id: postV2PostSaleChargesByChargeidSettles
    intent: Settle a charge
    question: How do I transfer the funds from an authorized charge to my account?
  - id: postV2PostSaleChargesByChargeidRefunds
    intent: Refund a settled charge
    question: How do I refund a customer for returned goods?
  - id: postV2PostSaleChargesByChargeidVoids
    intent: Void an authorized charge
    question: How do I cancel a charge before it settles?
  - id: postV2PostSaleChargesVoidsAsync
    intent: Void an authorized charge by token
    question: Can I void a charge without knowing its charge ID, using only the confirmation token?
  - id: postV2PostSaleChargesByChargeidTransactionsSynthetic
    intent: Create a synthetic transaction
    question: Can I record a transaction without contacting the lender?
  phrasing_ops: 9
  slug: chargeafter-charges-api
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The Checkout API from ChargeAfter — 2 operation(s) for checkout.
  name: ChargeAfter Checkout API
  phrasing_intents:
  - id: postV2CheckoutAccounts
    intent: Look up or create a checkout account
    question: How do I get offers for a consumer at checkout?
  - id: postV2CheckoutApplicationsByApplicationIdAccounts
    intent: Look up offers for an application's account
    question: How do I get offers for a consumer using a specific application?
  phrasing_ops: 2
  slug: chargeafter-checkout-api
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The Consumer Management API from ChargeAfter — 3 operation(s) for consumer management.
  name: ChargeAfter Consumer Management API
  phrasing_intents:
  - id: getV2PostSaleConsumersByConsumerid
    intent: Get a post-sale consumer's info
    question: What details are available for a consumer I added after the sale?
  - id: getV2PostSaleConsumersByConsumeridLegalInfo
    intent: Get a post-sale consumer's legal info
    question: What legal information does a lender hold for a post-sale consumer?
  - id: postV2PostSaleConsumersByConsumeridCharges
    intent: Charge a post-sale consumer
    question: How do I charge a consumer after the sale?
  phrasing_ops: 3
  slug: chargeafter-consumer-management-api
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The ConsumersV2 API from ChargeAfter — 4 operation(s) for consumersv2.
  name: ChargeAfter Consumers V2 API
  phrasing_intents:
  - id: getV2ConsumersByConsumerId
    intent: Get a consumer's details
    question: What are the details of a consumer I have in my system?
  - id: getV2ConsumersByConsumerIdAccounts
    intent: List a consumer's accounts
    question: Which accounts belong to a consumer?
  - id: postV2ConsumersCreditLookup
    intent: Check a consumer's available credit
    question: How much credit is available to a customer based on partial information?
  - id: postV2ConsumersConsumerDetails
    intent: Look up a consumer's accounts and get an account token
    question: How do I find a consumer's accounts and create an account token in one call?
  phrasing_ops: 4
  slug: chargeafter-consumersv2-api
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The Fundings API from ChargeAfter — 1 operation(s) for fundings.
  name: ChargeAfter Fundings API
  phrasing_intents:
  - id: getV2PostSaleFundingsReport
    intent: Get the post-sale funding report
    question: How do I pull the post-sale funding report for a date range?
  phrasing_ops: 1
  slug: chargeafter-fundings-api
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The Lenders API from ChargeAfter — 7 operation(s) for lenders.
  name: ChargeAfter Lenders API
  phrasing_intents:
  - id: putApiDisputesLenders
    intent: Open a dispute with supporting documents
    question: How do I open a dispute with the evidence documents attached in one request?
  - id: postApiDisputesLendersByIdResolve
    intent: Resolve a dispute
    question: How do I resolve a dispute in my favour?
  - id: postApiDisputesLendersByIdReopen
    intent: Reopen a resolved dispute
    question: How do I reopen a dispute that was already resolved?
  - id: putApiDisputesLendersByIdReverse
    intent: Reverse a chargeback
    question: How do I cancel a chargeback I already reversed?
  - id: postApiDisputesLendersByIdUpdate
    intent: Add notes or documents to a dispute
    question: How do I attach more evidence to a dispute?
  - id: putApiDisputesLendersByIdAssign
    intent: Assign a dispute to a party
    question: How do I hand a dispute over to the merchant?
  - id: getApiDisputesLendersById
    intent: Get a dispute's details
    question: What are the details of a dispute?
  phrasing_ops: 7
  slug: chargeafter-lenders-api
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The Links API from ChargeAfter — 3 operation(s) for links.
  name: ChargeAfter Links API
  phrasing_intents:
  - id: postV2OmniLinkConsumerApplication
    intent: Generate an application link for a consumer
    question: How do I get a consumer to apply for a buy-now-pay-later loan through ChargeAfter?
  - id: postV2OmniLinkConsumerCheckout
    intent: Generate a checkout link for a consumer
    question: How do I send a consumer to pay with installments instead of one payment?
  - id: getV2OmniLinkConsumerByLinkId
    intent: Get a consumer link's data
    question: What consumer context does a given application link point to?
  phrasing_ops: 3
  slug: chargeafter-links-api
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The Orders API from ChargeAfter — 1 operation(s) for orders.
  name: ChargeAfter Orders API
  phrasing_intents:
  - id: getV2PostSaleOrdersByOrderId
    intent: Get the charge ID for a post-sale order
    question: How do I find the charge ID for a post-sale order?
  phrasing_ops: 1
  slug: chargeafter-orders-api
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The SessionsV3 API from ChargeAfter — 1 operation(s) for sessionsv3.
  name: ChargeAfter Sessions V3 API
  phrasing_intents:
  - id: postV3Session
    intent: Create a checkout session
    question: How do I start a checkout session with a cart and checkout details?
  phrasing_ops: 1
  slug: chargeafter-sessionsv3-api
- baseURL: https://api.chargeafter.com
  baseurl_source: declared
  description: The Transactions API from ChargeAfter — 2 operation(s) for transactions.
  name: ChargeAfter Transactions API
  phrasing_intents:
  - id: getV2PostSaleTransactionsLookup
    intent: Look up a post-sale transaction by merchant ID
    question: How do I find a post-sale transaction using my own transaction ID?
  - id: getV2PostSaleTransactionsById
    intent: Get a post-sale transaction by ID
    question: What does a post-sale transaction record contain when I know its transaction ID?
  phrasing_ops: 2
  slug: chargeafter-transactions-api
artifact_total: 34
asyncapis:
- description: ''
  name: Chargeafter Notifications Webhooks
  slug: chargeafter-notifications-webhooks
collections:
- collection_type: open
  name: Chargeafter Accounts API
  slug: open-chargeafter-accounts-api
- collection_type: open
  name: Chargeafter Applications V3 API
  slug: open-chargeafter-applicationsv3-api
- collection_type: open
  name: Charge Charges API
  slug: open-chargeafter-charges-api
- collection_type: open
  name: Distribution Checkout API
  slug: open-chargeafter-checkout-api
- collection_type: open
  name: Consumers Management Consumer Management API
  slug: open-chargeafter-consumer-management-api
- collection_type: open
  name: Chargeafter Consumers V2 API
  slug: open-chargeafter-consumersv2-api
- collection_type: open
  name: Funding Fundings API
  slug: open-chargeafter-fundings-api
- collection_type: open
  name: Disputes Management Lenders API
  slug: open-chargeafter-lenders-api
- collection_type: open
  name: OmniLink Links API
  slug: open-chargeafter-links-api
- collection_type: open
  name: Charge Orders API
  slug: open-chargeafter-orders-api
- collection_type: open
  name: Checkout Management Sessions V3 API
  slug: open-chargeafter-sessionsv3-api
- collection_type: open
  name: Charge Transactions API
  slug: open-chargeafter-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/chargeafter/capabilities/chargeafter-capability-edges.yml
  title: ChargeAfter Business Capability Map
  type: CapabilityMap
  url: capabilities/chargeafter-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/chargeafter/overlays/chargeafter-charge-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chargeafter-charge-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://chargeafter.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.chargeafter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chargeafter.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chargeafter.com/reference/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chargeafter.com/docs/getting-started-for-ecomm
- group: operate
  title: ''
  type: Support
  url: https://chargeafter.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://chargeafter.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chargeafter
- group: start
  title: ''
  type: Login
  url: https://operate.chargeafter.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chargeafter.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://chargeafter.statuspage.io/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.chargeafter.com/reference/api-changes-guidelines
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.chargeafter.com/changelog
- group: operate
  href: https://artifacts.apis.io/chargeafter/changelog/chargeafter-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chargeafter-changelog.yml
- group: design
  href: https://artifacts.apis.io/chargeafter/lifecycle/chargeafter-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chargeafter-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/chargeafter/authentication/chargeafter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chargeafter-authentication.yml
- group: design
  href: https://artifacts.apis.io/chargeafter/conventions/chargeafter-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chargeafter-conventions.yml
- group: design
  href: https://artifacts.apis.io/chargeafter/conventions/chargeafter-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chargeafter-conventions.yml
- group: design
  href: https://artifacts.apis.io/chargeafter/errors/chargeafter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chargeafter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chargeafter/errors/chargeafter-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/chargeafter-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chargeafter/data-model/chargeafter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chargeafter-data-model.yml
- group: design
  href: https://artifacts.apis.io/chargeafter/conformance/chargeafter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chargeafter-conformance.yml
- group: build
  href: https://artifacts.apis.io/chargeafter/packages/chargeafter-packages.yml
  title: ''
  type: Packages
  url: packages/chargeafter-packages.yml
- group: build
  href: https://artifacts.apis.io/chargeafter/packages/chargeafter-packages.yml
  title: ''
  type: SDKs
  url: packages/chargeafter-packages.yml
- group: design
  href: https://artifacts.apis.io/chargeafter/components/chargeafter-components.yml
  title: ''
  type: Components
  url: components/chargeafter-components.yml
- group: start
  href: https://artifacts.apis.io/chargeafter/sandbox/chargeafter-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chargeafter-sandbox.yml
- group: design
  href: https://artifacts.apis.io/chargeafter/asyncapi/chargeafter-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chargeafter-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/chargeafter/well-known/chargeafter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chargeafter-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://docs.chargeafter.com/.well-known/api-catalog
- group: agent
  href: https://artifacts.apis.io/chargeafter/llms/chargeafter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chargeafter-llms.txt
- group: agent
  href: https://artifacts.apis.io/chargeafter/mcp/chargeafter-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chargeafter-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chargeafter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/chargeafter/security/chargeafter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chargeafter-domain-security.yml
- group: other
  href: https://artifacts.apis.io/chargeafter/privacy/chargeafter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chargeafter-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/chargeafter/deprecation/chargeafter-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/chargeafter-deprecation-policy.yml
created: '2026-08-09'
description: ChargeAfter is an embedded lending and point-of-sale financing platform that connects merchants to an independent network of 40+ lenders, returning personalized consumer financing offers at checkout across online, in-store, and call-center channels. Merchants integrate through a client-side JavaScript SDK (Apply, Checkout, and promotional widgets), through ecommerce plugins for Shopify, Magento 2, WooCommerce, BigCommerce, NopCommerce, Shopware and Miva, or directly against a bearer-authenticated REST API that covers sessions and offers, application status, accounts, charges (settle, refund, void, delivery), consumer lookup, funding reconciliation reports, omni-link generation, and lender dispute management. The merchant back office is Operate, and event notifications are delivered as webhooks.
image: https://chargeafter.com/wp-content/uploads/2025/08/OG-Images.png
layout: provider
mcp_servers:
- description: ChargeAfter's WordPress marketing site (chargeafter.com, WP Engine) publishes a Model Context Protocol endpoint with full RFC 8414 + RFC 9728 discovery. This is a content/site MCP server — it is NOT a
  name: ChargeAfter MCP Server
  slug: chargeafter-wordpress-mcp
modified: '2026-08-09'
name: ChargeAfter
nav: Providers
network: true
overview: 'ChargeAfter publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, Applications V3 API, Charges API, and 9 more. Tagged areas include Financial Services, Payments, Lending, Buy Now Pay Later, and Embedded Finance.


  The ChargeAfter catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ChargeAfter''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 30 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ChargeAfter API Rules
  rule_count: 63
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 9
  slug: chargeafter-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 19.5
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.28
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 63.2
    developer_ergonomics: 66.9
    discoverability: 90.0
    operational_transparency: 52.4
  previous_composite: 50.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 58.3
      total: 12
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chargeafter/chargeafter-2026-08-17T080818.png
security:
- kind: authentication
  name: ChargeAfter Authentication
  slug: chargeafter-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: ChargeAfter Domain Security
  slug: chargeafter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: ChargeAfter ecommerce checkout financing
  slug: chargeafter-ecommerce-checkout-financing
  url: https://artifacts.apis.io/chargeafter/skills/chargeafter-ecommerce-checkout-financing.md
- name: ChargeAfter funding reconciliation
  slug: chargeafter-funding-reconciliation
  url: https://artifacts.apis.io/chargeafter/skills/chargeafter-funding-reconciliation.md
- name: ChargeAfter lender dispute management
  slug: chargeafter-lender-dispute-management
  url: https://artifacts.apis.io/chargeafter/skills/chargeafter-lender-dispute-management.md
- name: ChargeAfter OmniLink in-store and call-center financing
  slug: chargeafter-omnilink-instore-financing
  url: https://artifacts.apis.io/chargeafter/skills/chargeafter-omnilink-instore-financing.md
- name: ChargeAfter post-sale charge operations
  slug: chargeafter-post-sale-charge-operations
  url: https://artifacts.apis.io/chargeafter/skills/chargeafter-post-sale-charge-operations.md
slug: chargeafter
tags:
- Financial Services
- Payments
- Lending
- Buy Now Pay Later
- Embedded Finance
- Point-of-Sale
- E-Commerce
- Checkout
- Consumer Credit
- Retail
website: https://chargeafter.com/
---
