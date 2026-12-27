---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 3
  name: Cash App Agentic Access
  operation_count: 100
  slug: cash-app-agentic-access
  summary_line: 100 operations · 56 acting · 3 human-in-the-loop
api_count: 12
apis:
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Add Cash App Pay To Your Site API from Cash App — 0 operation(s) for add cash app pay to your site.
  name: Cash App Add Cash App Pay To Your Site API
  slug: cash-app-add-cash-app-pay-to-your-site-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The balances API from Cash App — 2 operation(s) for balances.
  name: Cash App Balances API
  phrasing_intents:
  - id: list-balances
    intent: List a customer's balances
    question: What does a customer have in their checking balance right now?
  - id: retrieve-balance
    intent: Get a balance by ID
    question: How do I look up one balance by its ID?
  phrasing_ops: 2
  slug: cash-app-balances-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Billing Agreements (Deprecated) API from Cash App — 0 operation(s) for billing agreements (deprecated).
  name: Cash App Billing Agreements (Deprecated) API
  slug: cash-app-billing-agreements-deprecated-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The brands API from Cash App — 2 operation(s) for brands.
  name: Cash App Brands API
  phrasing_intents:
  - id: list-brands
    intent: List network brands
    question: Which brands are available in the network?
  - id: create-brand
    intent: Create a brand with an idempotency key
    question: How do I create a new brand without worrying about duplicate requests?
  - id: upsert-brand
    intent: Create or update a brand
    question: How do I create a brand I've never listed?
  - id: retrieve-brand
    intent: Get a brand by ID
    question: What details are stored for a specific brand?
  - id: update-brand
    intent: Update a brand
    question: How do I change a brand's details?
  phrasing_ops: 5
  slug: cash-app-brands-api
- baseURL: https://api.cash.app/customer-request/v1
  baseurl_source: contract
  description: The Customer Request API API from Cash App — 0 operation(s) for customer request api.
  name: Cash App Customer Request API
  slug: cash-app-customer-request-api-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The customers API from Cash App — 5 operation(s) for customers.
  name: Cash App Customers API
  phrasing_intents:
  - id: list-customers
    intent: List customers who authorized my app
    question: Which Cash App users have authorized my app to take action on their behalf?
  - id: retrieve-customer
    intent: Get a customer's profile
    question: What profile details are stored for a customer?
  - id: retrieve-customer-grant
    intent: Get a customer's grant
    question: What does a specific customer grant allow my app to do?
  - id: list-customer-grants
    intent: List a customer's grants
    question: Which grants has a customer approved?
  - id: revoke-customer-grant
    intent: Revoke a customer's grant
    question: Can I stop my app from using a grant a customer approved?
  phrasing_ops: 5
  slug: cash-app-customers-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The disputes API from Cash App — 8 operation(s) for disputes.
  name: Cash App Disputes API
  phrasing_intents:
  - id: retrieve-dispute
    intent: List disputes by date range
    question: How do I list disputes opened within a date range?
  - id: receive-dispute
    intent: Get a dispute by ID
    question: How do I get the details of one dispute?
  - id: respond-to-dispute
    intent: Submit evidence for a dispute
    question: How do I submit evidence to fight a chargeback?
  - id: accept-dispute
    intent: Accept a dispute
    question: How do I accept a chargeback and lose it?
  - id: upload-file
    intent: Upload a file for a dispute
    question: How do I upload a document as dispute evidence?
  - id: retrieve-file
    intent: Get a dispute file by ID
    question: How do I download a file I uploaded for a dispute?
  - id: list-disputes
    intent: List disputes for a merchant
    question: How do I list all disputes filed against my merchant?
  - id: getDisputesByDisputeId
    intent: Get a dispute by ID (legacy)
    question: How do I fetch a dispute using the older disputes path?
  phrasing_ops: 15
  slug: cash-app-disputes-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Grants Afterpay API from Cash App — 0 operation(s) for grants afterpay.
  name: Cash App Grants Afterpay API
  slug: cash-app-grants-afterpay-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The merchants API from Cash App — 2 operation(s) for merchants.
  name: Cash App Merchants API
  phrasing_intents:
  - id: list-merchants
    intent: List merchants
    question: Which merchants have a given reference ID?
  - id: create-merchant
    intent: Create a merchant
    question: How do I create a new merchant with an idempotency key?
  - id: upsert-merchant
    intent: Create or update a merchant
    question: How do I create a merchant if it doesn't exist yet?
  - id: retrieve-merchant
    intent: Get a merchant
    question: How do I look up a merchant by its merchant ID?
  - id: update-merchant
    intent: Update a merchant
    question: How do I change a merchant's details?
  phrasing_ops: 5
  slug: cash-app-merchants-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Network API API from Cash App — 0 operation(s) for network api.
  name: Cash App Network API
  slug: cash-app-network-api-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The payments API from Cash App — 6 operation(s) for payments.
  name: Cash App Payments API
  phrasing_intents:
  - id: list-payments
    intent: List payments
    question: How do I list payments made by a customer?
  - id: create-payment
    intent: Create a payment from a customer to a merchant
    question: How do I charge a customer for a purchase?
  - id: retrieve-payment
    intent: Get a payment by ID
    question: How do I look up one payment by its ID?
  - id: create-payment-authorization
    intent: Authorize more funds on a payment
    question: How do I ask a customer for more money on an existing payment?
  - id: capture-payment
    intent: Capture a payment
    question: How do I collect the money from a customer's payment?
  - id: void-payment
    intent: Void an authorized payment
    question: How do I cancel a payment before it is captured?
  - id: void-payment-by-idempotency-key
    intent: Void a payment by its idempotency key
    question: Can I void a payment using the idempotency key I used to create it?
  - id: getV2Payments
    intent: List payments with order details
    question: How do I list payments along with their order details?
  phrasing_ops: 18
  slug: cash-app-payments-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The payouts API from Cash App — 2 operation(s) for payouts.
  name: Cash App Payouts API
  phrasing_intents:
  - id: list-payouts
    intent: List payouts to customers
    question: Which payouts have I sent to a particular customer?
  - id: create-payout
    intent: Send a payout to a customer
    question: How do I send money to a customer's Cash App account?
  - id: retrieve-payout
    intent: Get a payout
    question: What is the status of a payout I sent?
  phrasing_ops: 3
  slug: cash-app-payouts-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The refunds API from Cash App — 5 operation(s) for refunds.
  name: Cash App Refunds API
  phrasing_intents:
  - id: list-refunds
    intent: List refunds
    question: Which refunds have been issued to a particular customer?
  - id: create-refund
    intent: Issue a refund to a customer
    question: How do I refund money to a customer who paid me?
  - id: retrieve-refund
    intent: Get a refund
    question: What is the status of a specific refund?
  - id: capture-refund
    intent: Finalize a refund
    question: How do I finalize a refund so it settles?
  - id: void-refund
    intent: Void an authorized refund
    question: How do I cancel a refund that hasn't settled yet?
  - id: void-refund-by-idempotency-key
    intent: Void a refund using its idempotency key
    question: Can I void a refund when I lost its ID but kept the idempotency key?
  phrasing_ops: 6
  slug: cash-app-refunds-api
- baseURL: https://api.cash.app/management/v1
  baseurl_source: contract
  description: The requestChains API from Cash App — 1 operation(s) for requestchains.
  name: Cash App Request Chains API
  phrasing_intents:
  - id: create-request-chain
    intent: Run a sequence of requests as chains
    question: How do I run several requests in one call, grouped into chains?
  phrasing_ops: 1
  slug: cash-app-requestchains-api
- baseURL: https://api.cash.app/customer-request/v1
  baseurl_source: contract
  description: The requests API from Cash App — 2 operation(s) for requests.
  name: Cash App Requests API
  phrasing_intents:
  - id: create-request
    intent: Request an action on a customer account
    question: How do I ask Cash App to perform an action on a customer's account?
  - id: retrieve-request
    intent: Get a customer account request
    question: What is the status of a customer account request?
  - id: update-request
    intent: Update a pending customer account request
    question: Can I change a customer account request that is still pending?
  phrasing_ops: 3
  slug: cash-app-requests-api
- baseURL: https://api.cash.app/management/v1
  baseurl_source: contract
  description: The Webhooks API from Cash App — 3 operation(s) for webhooks.
  name: Cash App Webhooks API
  phrasing_intents:
  - id: list-webhook-endpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are configured for my Cash App account?
  - id: create-webhook-endpoint
    intent: Create a webhook endpoint
    question: How do I start receiving Cash App events at my own endpoint?
  - id: retrieve-webhook-endpoint
    intent: Get a webhook endpoint
    question: What URL and settings does a specific webhook endpoint have?
  - id: update-webhook-endpoint
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook endpoint?
  - id: delete-webhook-endpoint
    intent: Delete a webhook endpoint
    question: How do I stop events being sent to an endpoint I no longer use?
  - id: list-webhook-events
    intent: List webhook delivery events
    question: Which events has a webhook endpoint received, and did they succeed?
  phrasing_ops: 6
  slug: cash-app-webhooks-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Billing Agreements API from Cash App — 8 operation(s) for billing agreements.
  name: Cash App Billing Agreements API
  phrasing_intents:
  - id: start-billing-agreement-approval
    intent: Start an approval for a billing agreement
    question: How do I start the approval process for a new billing agreement?
  - id: create-billing-agreement
    intent: Create a billing agreement from an order token
    question: How do I turn a billing agreement approval token into a billing agreement?
  - id: alias-billing-agreement
    intent: Create an alias for a billing agreement
    question: How do I create a payment schedule widget alias for an old billing agreement?
  - id: cancel-billing-agreement-alt
    intent: Cancel a billing agreement by request body
    question: Is there a request-body version of the billing agreement cancel endpoint?
  - id: retrieve-billing-agreement-offers
    intent: Get offers for a billing agreement
    question: What installment offers are available for a billing agreement?
  - id: retrieve-billing-agreement
    intent: Look up a billing agreement by token
    question: Can I get the details of a billing agreement using its token instead of a path parameter?
  - id: start-billing-agreement-link
    intent: Start the headless billing agreement link flow
    question: How do I start the headless billing agreement link flow for a consumer?
  - id: get-billing-agreement
    intent: Get a billing agreement's details
    question: What are the details of a billing agreement?
  phrasing_ops: 9
  slug: cash-app-billing-agreements-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Checkouts API from Cash App — 2 operation(s) for checkouts.
  name: Cash App Checkouts API
  phrasing_intents:
  - id: create-checkout-1
    intent: Create a checkout
    question: How do I create a checkout for a customer?
  - id: get-checkout
    intent: Get an incomplete checkout
    question: Can I fetch an incomplete checkout by its token?
  phrasing_ops: 2
  slug: cash-app-checkouts-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Configuration API from Cash App — 2 operation(s) for configuration.
  name: Cash App Configuration API
  phrasing_intents:
  - id: get-configuration
    intent: Get the merchant's payment limits
    question: What is the minimum and maximum amount I can charge a customer?
  - id: get-configuration-mappings
    intent: Retrieve my Cash App Pay brand ID
    question: How do I find my Cash App Pay brand ID for setting up Pay on file?
  phrasing_ops: 2
  slug: cash-app-configuration-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Grants API from Cash App — 8 operation(s) for grants.
  name: Cash App Grants API
  phrasing_intents:
  - id: start-grant-approval
    intent: Start a new grant approval
    question: How do I kick off the approval process for a new grant?
  - id: create-grant
    intent: Create a grant from an approval token
    question: How do I turn a grant approval token into an actual grant?
  - id: get-grant
    intent: Retrieve a grant by ID
    question: How do I look up a grant's details from its ID?
  - id: revoke-grant
    intent: Revoke a grant
    question: How do I make a grant unusable so it can't be used anymore?
  - id: alias-grant
    intent: Create an alias for a grant
    question: How do I create an alias for a grant so the payment schedule widget can load it?
  - id: start-billing-agreement-link
    intent: Start the headless grant link flow
    question: How do I start the headless flow for a consumer to approve a grant?
  - id: retrieve-grant
    intent: Retrieve a Cash App Pay customer grant
    question: How do I fetch a Cash App Pay customer grant by the customer's ID?
  - id: postV2GrantsRevoke
    intent: Revoke a Cash App Pay customer grant
    question: How do I revoke a Cash App Pay customer grant by its customer and grant ID?
  phrasing_ops: 8
  slug: cash-app-grants-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Orders API from Cash App — 1 operation(s) for orders.
  name: Cash App Orders API
  phrasing_intents:
  - id: create-grant
    intent: Create an order for a grant purchase
    question: How do I start a purchase of a grant through the on-file process?
  phrasing_ops: 1
  slug: cash-app-orders-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Ping API from Cash App — 1 operation(s) for ping.
  name: Cash App Ping API
  phrasing_intents:
  - id: ping
    intent: Check service availability
    question: Is the Cash App service up and reachable right now?
  phrasing_ops: 1
  slug: cash-app-ping-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Recurring Payments API from Cash App — 2 operation(s) for recurring payments.
  name: Cash App Recurring Payments API
  phrasing_intents:
  - id: capture-full-recurring-payment
    intent: Authorize and capture a recurring payment
    question: Can I charge a recurring payment and capture it in one step?
  - id: auth
    intent: Authorize a recurring payment
    question: Can I authorize a recurring payment without capturing it right away?
  phrasing_ops: 2
  slug: cash-app-recurring-payments-api
- baseURL: https://api.cash.app/management/v1
  baseurl_source: contract
  description: The API Keys API from Cash App — 2 operation(s) for api keys.
  name: Cash App API Keys API
  phrasing_intents:
  - id: list-api-keys
    intent: List my API keys
    question: Which API keys have I created?
  - id: create-api-key
    intent: Create an API key
    question: How do I get a secret to sign my Pay API requests?
  - id: retrieve-api-key
    intent: Get an API key
    question: What scopes and expiry does a given API key have?
  - id: delete-api-key
    intent: Delete an API key
    question: How do I revoke an API key so it stops working?
  phrasing_ops: 4
  slug: cash-app-api-keys-api
- baseURL: https://api.cash.app/network/v1
  baseurl_source: declared
  description: The Fee Plans API from Cash App — 2 operation(s) for fee plans.
  name: Cash App Fee Plans API
  phrasing_intents:
  - id: retrieve-fee-plan
    intent: Get a network fee plan
    question: What does a specific network fee plan charge?
  - id: list-fee-plans
    intent: List network fee plans
    question: Which network fee plans exist for my client?
  phrasing_ops: 2
  slug: cash-app-fee-plans-api
artifact_total: 143
asyncapis:
- description: ''
  name: Cash App Webhooks
  slug: cash-app-webhooks
collections:
- collection_type: postman
  name: Billing Agreements (Deprecated)
  slug: postman-cash-app-billing-agreements-deprecated-openapi
- collection_type: postman
  name: Checkouts
  slug: postman-cash-app-checkouts-openapi
- collection_type: postman
  name: Configuration
  slug: postman-cash-app-configuration-openapi
- collection_type: postman
  name: Customer Request API
  slug: postman-cash-app-customer-request-api-openapi
- collection_type: postman
  name: Disputes
  slug: postman-cash-app-disputes-openapi
- collection_type: postman
  name: Grants - Afterpay
  slug: postman-cash-app-grants-afterpay-openapi
- collection_type: postman
  name: Add Cash App Pay to Your Site
  slug: postman-cash-app-grants-cash-app-pay-openapi
- collection_type: postman
  name: Management API
  slug: postman-cash-app-management-api-openapi
- collection_type: postman
  name: Network API
  slug: postman-cash-app-network-api-openapi
- collection_type: postman
  name: Orders
  slug: postman-cash-app-orders-openapi
- collection_type: postman
  name: Payments
  slug: postman-cash-app-payments-openapi
- collection_type: postman
  name: Service Status
  slug: postman-cash-app-service-status-openapi
- collection_type: open
  name: Billing Agreements (Deprecated)
  slug: open-cash-app-billing-agreements-deprecated
- collection_type: open
  name: Checkouts
  slug: open-cash-app-checkouts
- collection_type: open
  name: Configuration
  slug: open-cash-app-configuration
- collection_type: open
  name: Customer Request API
  slug: open-cash-app-customer-request-api
- collection_type: open
  name: Disputes
  slug: open-cash-app-disputes
- collection_type: open
  name: Grants - Afterpay
  slug: open-cash-app-grants-afterpay
- collection_type: open
  name: Add Cash App Pay to Your Site
  slug: open-cash-app-grants-cash-app-pay
- collection_type: open
  name: Management API
  slug: open-cash-app-management-api
- collection_type: open
  name: Network API
  slug: open-cash-app-network-api
- collection_type: open
  name: Orders
  slug: open-cash-app-orders
- collection_type: open
  name: Payments
  slug: open-cash-app-payments
- collection_type: open
  name: Service Status
  slug: open-cash-app-service-status
common:
- group: design
  href: https://artifacts.apis.io/cash-app/rules/cash-app-rules.yml
  title: ''
  type: Spectral
  url: rules/cash-app-rules.yml
- group: design
  href: https://artifacts.apis.io/cash-app/json-ld/cash-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cash-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/cash-app/vocabulary/cash-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cash-app-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/cash-app/well-known/cash-app-afterpay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cash-app-afterpay-security.txt
- group: other
  href: https://artifacts.apis.io/cash-app/hosts/cash-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cash-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/cash-app/integrations/cash-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cash-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cash-app/vendors/cash-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cash-app-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://cash.app/press
- group: start
  title: ''
  type: Login
  url: https://cash.app/login
- group: company
  title: ''
  type: Blog
  url: https://cash.app/press
- group: other
  href: https://artifacts.apis.io/cash-app/capabilities/cash-app-capability-edges.yml
  title: Cash App Business Capability Map
  type: CapabilityMap
  url: capabilities/cash-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cash-app/skills/cash-app-accept-payment.md
  title: ''
  type: AgentSkill
  url: skills/cash-app-accept-payment.md
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cash.app/cash-app-pay-partner-api/api-reference/network-api/list-brands
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cash-app/overview
- group: agent
  href: https://artifacts.apis.io/cash-app/agentic-access/cash-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cash-app-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cash-app/security/cash-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cash-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cash-app/security/cash-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cash-app-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cash-app/authentication/cash-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cash-app-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cash.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cash.app/home
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cash.app/cash-app-pay-partner-api/guides/welcome
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cashapp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cash.app/legal/us/en-us/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cash.app/legal/us/en-us/privacy
- group: operate
  title: ''
  type: Support
  url: https://cash.app/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cash.app
- group: operate
  title: ''
  type: DeprecationPolicy
  url: https://developers.cash.app/cash-app-pay-partner-api/guides/technical-guides/api-fundamentals/requests/api-versioning
- group: design
  href: https://artifacts.apis.io/cash-app/lifecycle/cash-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cash-app-lifecycle.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cash.app/cash-app-pay-partner-api/guides/pay-kit-sdk/pay-kit-web-overview/getting-started
- group: start
  title: ''
  type: Signup
  url: https://developers.cash.app/cash-app-pay-partner-api/guides/partnerships/partner-with-cash-app-pay
- group: build
  title: ''
  type: PostmanCollection
  url: https://developers.cash.app/cash-app-pay-partner-api/guides/technical-guides/sandbox/postman-collection
- group: operate
  href: https://artifacts.apis.io/cash-app/changelog/cash-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cash-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cash-app/security/cash-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cash-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/cash-app/well-known/cash-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cash-app-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cash-app/well-known/cash-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cash-app-security.txt
- group: build
  href: https://artifacts.apis.io/cash-app/packages/cash-app-packages.yml
  title: ''
  type: Packages
  url: packages/cash-app-packages.yml
- group: build
  href: https://artifacts.apis.io/cash-app/packages/cash-app-packages.yml
  title: ''
  type: SDKs
  url: packages/cash-app-packages.yml
- group: agent
  href: https://artifacts.apis.io/cash-app/mcp/cash-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cash-app-mcp.yml
- group: build
  href: https://artifacts.apis.io/cash-app/mcp/cash-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cash-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cash-app/llms/cash-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cash-app-llms.txt
- group: design
  href: https://artifacts.apis.io/cash-app/conformance/cash-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cash-app-conformance.yml
- group: design
  href: https://artifacts.apis.io/cash-app/errors/cash-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cash-app-problem-types.yml
- group: build
  href: https://artifacts.apis.io/cash-app/errors/cash-app-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/cash-app-decline-codes.yml
- group: auth
  href: https://artifacts.apis.io/cash-app/scopes/cash-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cash-app-scopes.yml
- group: start
  href: https://artifacts.apis.io/cash-app/sandbox/cash-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cash-app-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cash-app/conventions/cash-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cash-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/cash-app/conventions/cash-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cash-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/cash-app/components/cash-app-components.yml
  title: ''
  type: Components
  url: components/cash-app-components.yml
- group: design
  href: https://artifacts.apis.io/cash-app/data-model/cash-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cash-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/cash-app/asyncapi/cash-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cash-app-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cash-app/skills/_index.yml
  title: ''
  type: AgentSkills
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/cash-app/overlays/cash-app-network-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cash-app-network-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cash-app/overlays/cash-app-customer-request-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cash-app-customer-request-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cash-app/overlays/cash-app-management-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cash-app-management-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cash-app/overlays/cash-app-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cash-app-payments-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/cash-app/terms/cash-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cash-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cash-app/privacy/cash-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cash-app-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/cash-app/deprecation/cash-app-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/cash-app-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/cash-app/eligibility/cash-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cash-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cash-app/ai-preferences/cash-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cash-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cash-app/data-license/cash-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cash-app-data-license.yml
created: '2026-07-23'
description: Cash App is a consumer mobile-first financial services platform operated by Block, Inc. (formerly Square, Inc.), a publicly traded company. Cash App is not itself a chartered bank; its banking, card, and lending features are delivered through partner institutions (deposit accounts and the Cash App Card are issued by partner banks, historically Sutton Bank and Lincoln Savings Bank; brokerage and bitcoin services run through Block subsidiaries). Its public developer surface is a merchant/PSP payment-acceptance product, not a consumer-permissioned data-access API - Cash App Pay lets partners and payment service providers charge customers directly from their Cash App balance or linked funding source, and the Afterpay (Cash App Afterpay) buy-now-pay-later product is offered through the same portal. Block runs a real, public first-party developer portal at developers.cash.app (built on Fern) that publishes downloadable OpenAPI 3.1 specifications for the Cash App Pay Partner API (Customer
  Request, Network, and Management APIs on api.cash.app) and the Afterpay Global API (on global-api.afterpay.com). Consumer-side account data is reached by third parties through aggregators (e.g. Plaid) rather than a first-party FDX data-access API; no FDX participation or CFPB Section 1033 data-rights posture is documented in the developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: apiKeys_create-api-key_Response_201
  property_count: 2
  slug: cash-app-api-keys-create-api-key-response-201
- name: apiKeys_delete-api-key_Response_200
  property_count: 0
  slug: cash-app-api-keys-delete-api-key-response-200
- name: apiKeys_list-api-keys_Response_200
  property_count: 2
  slug: cash-app-api-keys-list-api-keys-response-200
- name: ApiKeysPostRequestBodyContentApplicationJsonSchemaApiKey
  property_count: 2
  slug: cash-app-api-keys-post-request-body-content-application-json-schema-api-key
- name: apiKeys_retrieve-api-key_Response_200
  property_count: 1
  slug: cash-app-api-keys-retrieve-api-key-response-200
- name: AuthorizePayment
  property_count: 10
  slug: cash-app-authorize-payment
- name: Balances_list-balances_Response_200
  property_count: 2
  slug: cash-app-balances-list-balances-response-200
- name: Balances_retrieve-balance_Response_200
  property_count: 1
  slug: cash-app-balances-retrieve-balance-response-200
- name: BillingAgreementApprovalRequest
  property_count: 4
  slug: cash-app-billing-agreement-approval-request
- name: BillingAgreementApprovalResponse
  property_count: 3
  slug: cash-app-billing-agreement-approval-response
- name: BillingAgreementResponse
  property_count: 11
  slug: cash-app-billing-agreement-response
- name: BrandsBrandIdPatchRequestBodyContentApplicationJsonSchemaBrand
  property_count: 5
  slug: cash-app-brands-brand-id-patch-request-body-content-application-json-schema-brand
- name: Brands_list-brands_Response_200
  property_count: 2
  slug: cash-app-brands-list-brands-response-200
- name: BrandsPostRequestBodyContentApplicationJsonSchemaBrand
  property_count: 5
  slug: cash-app-brands-post-request-body-content-application-json-schema-brand
- name: BrandsPutRequestBodyContentApplicationJsonSchemaBrand
  property_count: 5
  slug: cash-app-brands-put-request-body-content-application-json-schema-brand
- name: Brands_retrieve-brand_Response_200
  property_count: 1
  slug: cash-app-brands-retrieve-brand-response-200
- name: Checkout-Request
  property_count: 13
  slug: cash-app-checkout-request
- name: ConfigurationMappings
  property_count: 2
  slug: cash-app-configuration-mappings
- name: Contact
  property_count: 9
  slug: cash-app-contact
- name: CreateAgreementRequest
  property_count: 3
  slug: cash-app-create-agreement-request
- name: CreateGrantRequest
  property_count: 3
  slug: cash-app-create-grant-request
- name: CreateOrderResponse
  property_count: 3
  slug: cash-app-create-order-response
- name: Customers_list-customer-grants_Response_200
  property_count: 2
  slug: cash-app-customers-list-customer-grants-response-200
- name: Customers_list-customers_Response_200
  property_count: 2
  slug: cash-app-customers-list-customers-response-200
- name: Customers_retrieve-customer-grant_Response_200
  property_count: 1
  slug: cash-app-customers-retrieve-customer-grant-response-200
- name: Customers_retrieve-customer_Response_200
  property_count: 1
  slug: cash-app-customers-retrieve-customer-response-200
- name: Customers_revoke-customer-grant_Response_200
  property_count: 1
  slug: cash-app-customers-revoke-customer-grant-response-200
- name: dispute
  property_count: 17
  slug: cash-app-dispute
- name: DisputesDisputeIdEvidenceFilePostRequestBodyContentMultipartFormDataSchemaRequest
  property_count: 2
  slug: cash-app-disputes-dispute-id-evidence-file-post-request-body-content-multipart-form-data-schema-request
- name: DisputesDisputeIdEvidenceTextPostRequestBodyContentApplicationJsonSchemaEvidence
  property_count: 3
  slug: cash-app-disputes-dispute-id-evidence-text-post-request-body-content-application-json-schema-evidence
- name: Disputes_list-dispute-evidence_Response_200
  property_count: 2
  slug: cash-app-disputes-list-dispute-evidence-response-200
- name: Disputes_list-disputes_Response_200
  property_count: 2
  slug: cash-app-disputes-list-disputes-response-200
- name: evidence
  property_count: 11
  slug: cash-app-evidence
- name: Fee Plans_list-fee-plans_Response_200
  property_count: 2
  slug: cash-app-fee-plans-list-fee-plans-response-200
- name: Fee Plans_retrieve-fee-plan_Response_200
  property_count: 1
  slug: cash-app-fee-plans-retrieve-fee-plan-response-200
- name: get-checkout_Response_200
  property_count: 16
  slug: cash-app-get-checkout-response-200
- name: GrantAliasRequest
  property_count: 2
  slug: cash-app-grant-alias-request
- name: GrantApprovalRequest
  property_count: 3
  slug: cash-app-grant-approval-request
- name: GrantApprovalResponse
  property_count: 3
  slug: cash-app-grant-approval-response
- name: GrantStartResponse
  property_count: 4
  slug: cash-app-grant-start-response
- name: IdempotencyKey
  property_count: 0
  slug: cash-app-idempotency-key
- name: Item
  property_count: 9
  slug: cash-app-item
- name: LinkStartResponse
  property_count: 4
  slug: cash-app-link-start-response
- name: Merchant-limit
  property_count: 5
  slug: cash-app-merchant-limit
- name: Merchants_list-merchants_Response_200
  property_count: 2
  slug: cash-app-merchants-list-merchants-response-200
- name: MerchantsMerchantIdPatchRequestBodyContentApplicationJsonSchemaMerchant
  property_count: 11
  slug: cash-app-merchants-merchant-id-patch-request-body-content-application-json-schema-merchant
- name: MerchantsPostRequestBodyContentApplicationJsonSchemaMerchant
  property_count: 10
  slug: cash-app-merchants-post-request-body-content-application-json-schema-merchant
- name: MerchantsPutRequestBodyContentApplicationJsonSchemaMerchant
  property_count: 10
  slug: cash-app-merchants-put-request-body-content-application-json-schema-merchant
- name: Merchants_retrieve-merchant_Response_200
  property_count: 1
  slug: cash-app-merchants-retrieve-merchant-response-200
- name: OffersResponse
  property_count: 3
  slug: cash-app-offers-response
- name: OrderRequest
  property_count: 15
  slug: cash-app-order-request
- name: PaymentAuth
  property_count: 11
  slug: cash-app-payment-auth
- name: Payment
  property_count: 11
  slug: cash-app-payment
- name: PaymentsPostRequestBodyContentApplicationJsonSchemaPayment
  property_count: 8
  slug: cash-app-payments-post-request-body-content-application-json-schema-payment
- name: Payouts_create-payout_Response_201
  property_count: 1
  slug: cash-app-payouts-create-payout-response-201
- name: Payouts_list-payouts_Response_200
  property_count: 2
  slug: cash-app-payouts-list-payouts-response-200
- name: PayoutsPostRequestBodyContentApplicationJsonSchemaPayout
  property_count: 9
  slug: cash-app-payouts-post-request-body-content-application-json-schema-payout
- name: Payouts_retrieve-payout_Response_200
  property_count: 1
  slug: cash-app-payouts-retrieve-payout-response-200
- name: RecurringPaymentRequest
  property_count: 17
  slug: cash-app-recurring-payment-request
- name: Refund
  property_count: 6
  slug: cash-app-refund
- name: Refunds_capture-refund_Response_200
  property_count: 1
  slug: cash-app-refunds-capture-refund-response-200
- name: Refunds_list-refunds_Response_200
  property_count: 2
  slug: cash-app-refunds-list-refunds-response-200
- name: RefundsPostRequestBodyContentApplicationJsonSchemaRefund
  property_count: 7
  slug: cash-app-refunds-post-request-body-content-application-json-schema-refund
- name: Refunds_retrieve-refund_Response_200
  property_count: 1
  slug: cash-app-refunds-retrieve-refund-response-200
- name: Refunds_void-refund-by-idempotency-key_Response_200
  property_count: 1
  slug: cash-app-refunds-void-refund-by-idempotency-key-response-200
- name: requestChains_create-request-chain_Response_201
  property_count: 1
  slug: cash-app-request-chains-create-request-chain-response-201
- name: RequestChainsPostRequestBodyContentApplicationJsonSchemaChainsItems
  property_count: 2
  slug: cash-app-request-chains-post-request-body-content-application-json-schema-chains-items
- name: RequestChainsPostRequestBodyContentApplicationJsonSchemaRequestsItems
  property_count: 6
  slug: cash-app-request-chains-post-request-body-content-application-json-schema-requests-items
- name: Requests_create-request_Response_201
  property_count: 1
  slug: cash-app-requests-create-request-response-201
- name: RequestsPostRequestBodyContentApplicationJsonSchemaRequest
  property_count: 6
  slug: cash-app-requests-post-request-body-content-application-json-schema-request
- name: RequestsRequestIdPatchRequestBodyContentApplicationJsonSchemaRequest
  property_count: 3
  slug: cash-app-requests-request-id-patch-request-body-content-application-json-schema-request
- name: Requests_retrieve-request_Response_200
  property_count: 1
  slug: cash-app-requests-retrieve-request-response-200
- name: Requests_update-request_Response_200
  property_count: 1
  slug: cash-app-requests-update-request-response-200
- name: RetrieveGrantRequest
  property_count: 2
  slug: cash-app-retrieve-grant-request
- name: update-payment-by-order-id_Response_201
  property_count: 11
  slug: cash-app-update-payment-by-order-id-response-201
- name: WebhookEndpointsPostRequestBodyContentApplicationJsonSchemaWebhookEndpoint
  property_count: 6
  slug: cash-app-webhook-endpoints-post-request-body-content-application-json-schema-webhook-endpoint
- name: WebhookEndpointsWebhookEndpointIdPatchRequestBodyContentApplicationJsonSchemaWebhookEndpoint
  property_count: 6
  slug: cash-app-webhook-endpoints-webhook-endpoint-id-patch-request-body-content-application-json-schema-webhook-endpoint
- name: webhooks_list-webhook-endpoints_Response_200
  property_count: 2
  slug: cash-app-webhooks-list-webhook-endpoints-response-200
- name: webhooks_list-webhook-events_Response_200
  property_count: 2
  slug: cash-app-webhooks-list-webhook-events-response-200
- name: webhooks_retrieve-webhook-endpoint_Response_200
  property_count: 1
  slug: cash-app-webhooks-retrieve-webhook-endpoint-response-200
jsonld:
- class_count: 120
  name: Cash App Context
  property_count: 166
  slug: cash-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.cash.app over HTTP; 1 tool listed.
  name: Cash App MCP Server
  slug: cash-app-developers-docs
modified: '2026-10-06'
name: Cash App
nav: Providers
network: true
overview: 'Cash App publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Add Cash App Pay To Your Site API, Balances API, Billing Agreements (Deprecated) API, and 22 more. Tagged areas include Financial Services, Payments, United States, Fintech, and Neobank.


  The Cash App catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cash App''s developer surface includes engineering blog, API reference, authentication, documentation, support, getting-started guide, signup flow, and 54 more developer resources.'
plans:
- name: Cash App Plans Pricing
  plan_count: 0
  slug: cash-app-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Cash App Rate Limits
  slug: cash-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Cash App API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 3
  slug: cash-app-rules
scopes:
- name: Cash App Scopes
  scope_count: 4
  slug: cash-app-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.11
      facet: regulatory
      mean: 19.5
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.29
  coverage:
    artifact_dirs: 46
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 76.2
    discoverability: 81.7
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 28.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cash-app/cash-app-2026-07-25T204719.png
security:
- kind: authentication
  name: Cash App Authentication
  slug: cash-app-authentication
  summary_line: apiKey/http/hmac-signature · 2 schemes
- kind: domain-security
  name: Cash App Domain Security
  slug: cash-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cash App Vulnerability Disclosure
  slug: cash-app-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
skill_count: 3
skills:
- name: cash-app-accept-payment
  slug: cash-app-accept-payment
  url: https://artifacts.apis.io/cash-app/skills/cash-app-accept-payment.md
- name: cash-app-provision-keys-and-webhooks
  slug: cash-app-provision-keys-and-webhooks
  url: https://artifacts.apis.io/cash-app/skills/cash-app-provision-keys-and-webhooks.md
- name: cash-app-refund-payment
  slug: cash-app-refund-payment
  url: https://artifacts.apis.io/cash-app/skills/cash-app-refund-payment.md
slug: cash-app
tags:
- Financial Services
- Payments
- United States
- Fintech
- Neobank
- Buy Now Pay Later
- Payment Acceptance
- Digital Wallet
- Consumer Finance
website: https://cash.app/
---
