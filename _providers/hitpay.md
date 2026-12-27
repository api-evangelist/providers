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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: HitPay Agentic Access
  operation_count: 89
  slug: hitpay-agentic-access
  summary_line: 89 operations · 45 acting
api_count: 1
apis:
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Account Status API from HitPay — 1 operation(s) for account status.
  name: HitPay Account Status API
  phrasing_intents:
  - id: get-account-status
    intent: Check my merchant account status
    question: Is my HitPay merchant account active?
  phrasing_ops: 1
  slug: hitpay-account-status-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Balances API from HitPay — 3 operation(s) for balances.
  name: HitPay Balances API
  phrasing_intents:
  - id: get-balances
    intent: Get my wallet balances
    question: What's my current balance across all wallets?
  - id: get-balance-transactions
    intent: List balance transactions
    question: How do I see the transaction history for my cards balance?
  - id: export-transactions
    intent: Export balance breakdown
    question: Can I export my balance breakdown as a file?
  phrasing_ops: 3
  slug: hitpay-balances-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Beneficiaries API from HitPay — 3 operation(s) for beneficiaries.
  name: HitPay Beneficiaries API
  phrasing_intents:
  - id: get-schema
    intent: Get the beneficiary form schema for a country
    question: What beneficiary fields does the API expect for a payout to Malaysia?
  - id: create-beneficiary
    intent: Add a beneficiary for payouts
    question: How do I add a person or business to receive payouts in one country?
  - id: get-all-beneficiary
    intent: List beneficiaries
    question: Which beneficiaries have I saved for payouts?
  - id: update-beneficiary
    intent: Update a beneficiary's nickname or remark
    question: Can I change a beneficiary's nickname?
  - id: delete-beneficiary
    intent: Delete a beneficiary
    question: How do I remove a saved beneficiary?
  - id: get-beneficiary-detail
    intent: Get a beneficiary
    question: What details are saved for one beneficiary?
  phrasing_ops: 6
  slug: hitpay-beneficiaries-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Charge API from HitPay — 1 operation(s) for charge.
  name: HitPay Charge API
  phrasing_intents:
  - id: charge-the-saved-card
    intent: Charge a saved card
    question: How do I charge a card I saved for recurring billing?
  phrasing_ops: 1
  slug: hitpay-charge-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Charges API from HitPay — 4 operation(s) for charges.
  name: HitPay Charges API
  phrasing_intents:
  - id: export-charges
    intent: Export charges to a file
    question: Can I export my charges to a CSV for accounting?
  - id: get-all-charges
    intent: List charges
    question: Which charges have been captured in my account?
  - id: get-charge
    intent: Get a charge
    question: What are the details of a specific charge?
  - id: print-charge-receipt
    intent: Print a charge receipt on a terminal
    question: Can I print a receipt for a charge on my terminal?
  phrasing_ops: 4
  slug: hitpay-charges-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Customers API from HitPay — 2 operation(s) for customers.
  name: HitPay Customers API
  phrasing_intents:
  - id: get-all-customers
    intent: List all customers
    question: How do I get every customer registered with my business?
  - id: create-customer
    intent: Create a customer
    question: How do I add a new customer to my HitPay account?
  - id: get-customer-details
    intent: Get a customer's details
    question: What are the details of a specific customer?
  - id: update-customer
    intent: Update a customer's details
    question: How do I change a customer's phone number or remark?
  - id: delete-customer
    intent: Delete a customer
    question: How do I remove a customer from my account?
  phrasing_ops: 5
  slug: hitpay-customers-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Invoices API from HitPay — 2 operation(s) for invoices.
  name: HitPay Invoices API
  phrasing_intents:
  - id: delete-invoice
    intent: Delete an invoice
    question: How do I delete an invoice I sent by mistake?
  - id: update-the-invoice
    intent: Update an invoice
    question: Can I change the due date or amount on an existing invoice?
  - id: get-invoices
    intent: List invoices
    question: Which invoices are overdue or still pending?
  - id: create-invoice
    intent: Create an invoice
    question: How do I create an invoice for a customer?
  phrasing_ops: 4
  slug: hitpay-invoices-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Notifications API from HitPay — 1 operation(s) for notifications.
  name: HitPay Notifications API
  phrasing_intents:
  - id: get-notification-setting
    intent: Get the notification setting
    question: What notification settings are configured for my business?
  - id: update-notification-setting
    intent: Update the notification setting
    question: How do I turn on email receipts for customers?
  phrasing_ops: 2
  slug: hitpay-notifications-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Orders API from HitPay — 2 operation(s) for orders.
  name: HitPay Orders API
  phrasing_intents:
  - id: get-all-orders
    intent: List orders
    question: Which orders have been paid or canceled in a date range?
  - id: create-order
    intent: Create an order
    question: How do I create a draft order for a customer?
  - id: get-order
    intent: Get an order
    question: What are the details of one order?
  - id: update-the-order
    intent: Update an order
    question: Can I change the amount or remark on an existing order?
  - id: delete-order
    intent: Delete an order
    question: Can I delete an order that was created by mistake?
  phrasing_ops: 5
  slug: hitpay-orders-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Payment Requests API from HitPay — 4 operation(s) for payment requests.
  name: HitPay Payment Requests API
  phrasing_intents:
  - id: create-payment-request
    intent: Create a payment request
    question: How do I create a payment request to collect a customer's payment?
  - id: get-payment-requests
    intent: List payment requests
    question: Which payment requests have been created for my business?
  - id: update-payment-request
    intent: Update a payment request
    question: Can I change the amount or expiry of an existing payment request?
  - id: delete-payment-request
    intent: Delete a payment request
    question: Can I delete a payment request that hasn't been paid yet?
  - id: get-payment-status
    intent: Get a payment request's status
    question: Has a particular customer's payment request been paid yet?
  phrasing_ops: 5
  slug: hitpay-payment-requests-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Product Category API from HitPay — 1 operation(s) for product category.
  name: HitPay Product Category API
  phrasing_intents:
  - id: get-all-product-category
    intent: List product categories
    question: What product categories are set up for my business?
  phrasing_ops: 1
  slug: hitpay-product-category-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Products API from HitPay — 2 operation(s) for products.
  name: HitPay Products API
  phrasing_intents:
  - id: get-all-products
    intent: List products
    question: Which products are available in my store?
  - id: create-product
    intent: Create a product
    question: How do I add a new product with a price?
  - id: get-product
    intent: Get a product
    question: What are the details of a specific product?
  - id: update-product
    intent: Update a product
    question: How do I change a product's price?
  - id: delete-product
    intent: Delete a product
    question: How do I remove a product from my store?
  phrasing_ops: 5
  slug: hitpay-products-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Readers API from HitPay — 2 operation(s) for readers.
  name: HitPay Readers API
  phrasing_intents:
  - id: get-card-reader
    intent: List card readers
    question: Which card readers are connected to my account?
  - id: cancel-reader
    intent: Cancel a card reader
    question: How do I cancel a card reader I no longer use?
  phrasing_ops: 2
  slug: hitpay-readers-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Recurring Billing API from HitPay — 5 operation(s) for recurring billing.
  name: HitPay Recurring Billing API
  phrasing_intents:
  - id: create-a-recurring-billing
    intent: Start a recurring billing subscription
    question: How do I start a subscription for a customer without a plan?
  - id: get-all-recurring-billing
    intent: List recurring billing subscriptions
    question: Which of my customers have recurring billing subscriptions?
  - id: get-saved-card-details
    intent: Get a recurring billing's saved card
    question: Which card is saved on a recurring billing subscription?
  - id: update-recurring-billing
    intent: Change a recurring billing subscription
    question: Can I change the billing cycle of a subscription?
  - id: delete-a-recurring-billing-detail
    intent: Cancel a recurring billing subscription
    question: How do I cancel a customer's subscription?
  phrasing_ops: 5
  slug: hitpay-recurring-billing-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Refund API from HitPay — 2 operation(s) for refund.
  name: HitPay Refund API
  phrasing_intents:
  - id: refund
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: get-refund
    intent: Get a refund
    question: What is the status of a refund?
  phrasing_ops: 2
  slug: hitpay-refund-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Remitters API from HitPay — 2 operation(s) for remitters.
  name: HitPay Remitters API
  phrasing_intents:
  - id: get-remitters
    intent: List remitters
    question: Which remitters have I registered?
  - id: create-remitter
    intent: Register a remitter
    question: How do I register a sender for cross-border payments?
  - id: get-remitter
    intent: Get a remitter
    question: What details are on file for a remitter?
  - id: delete-remitter
    intent: Delete a remitter
    question: How do I remove a sender I no longer use?
  phrasing_ops: 4
  slug: hitpay-remitters-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Staffs API from HitPay — 2 operation(s) for staffs.
  name: HitPay Staffs API
  phrasing_intents:
  - id: get-all-staffs
    intent: List staff members
    question: Which staff members are in my account?
  - id: get-staff-detail
    intent: Get a staff member
    question: What is the name and role of a staff member?
  phrasing_ops: 2
  slug: hitpay-staffs-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Static Qr API from HitPay — 2 operation(s) for static qr.
  name: HitPay Static Qr API
  phrasing_intents:
  - id: get-static-qr
    intent: List all static QR codes
    question: Which static QR codes do I have for receiving payments?
  - id: create-static-qr
    intent: Create a static QR code
    question: How do I create a static QR code for a customer to scan?
  - id: get-static-qr-details
    intent: Get a static QR code
    question: What amount and payment method does a particular static QR code use?
  - id: update-static-qr
    intent: Update a static QR code
    question: Can I change the amount on a static QR code I already created?
  - id: delete-static-qr
    intent: Delete a static QR code
    question: How do I remove a static QR code I no longer use?
  phrasing_ops: 5
  slug: hitpay-static-qr-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Subscription Plan API from HitPay — 2 operation(s) for subscription plan.
  name: HitPay Subscription Plan API
  phrasing_intents:
  - id: get-all-subscription-plan
    intent: List subscription plans
    question: What subscription plans are available for my business?
  - id: create-subscription-plan
    intent: Create a subscription plan
    question: How do I create a monthly subscription plan for my product?
  - id: get-a-subscription-plan-detail
    intent: Get a subscription plan
    question: What amount and frequency does a particular subscription plan charge?
  - id: update-recurring-billing-plan
    intent: Update a subscription plan
    question: Can I change the amount of an existing subscription plan?
  - id: delete-subscription
    intent: Delete a subscription plan
    question: How do I remove a subscription plan I no longer offer?
  phrasing_ops: 5
  slug: hitpay-subscription-plan-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Transfers API from HitPay — 3 operation(s) for transfers.
  name: HitPay Transfers API
  phrasing_intents:
  - id: get-transfers
    intent: List beneficiary transfers
    question: How do I see all transfers made to a beneficiary?
  - id: create-transfer
    intent: Send a beneficiary transfer
    question: How do I pay a beneficiary through a beneficiary ID?
  - id: get-transfer-detail
    intent: Get a beneficiary transfer
    question: What are the details of one beneficiary transfer?
  - id: estimate-fee
    intent: Estimate a beneficiary transfer fee
    question: What fee will a beneficiary transfer cost?
  phrasing_ops: 4
  slug: hitpay-transfers-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Virtual Accounts API from HitPay — 2 operation(s) for virtual accounts.
  name: HitPay Virtual Accounts API
  phrasing_intents:
  - id: getV1VirtualAccounts
    intent: List virtual accounts
    question: Which virtual accounts does my business have?
  - id: postV1VirtualAccounts
    intent: Create a virtual account
    question: How do I get a virtual bank account for my business?
  - id: getV1VirtualAccountsByVirtualAccountId
    intent: Get a virtual account
    question: What are the details of one virtual account?
  phrasing_ops: 3
  slug: hitpay-virtual-accounts-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Webhook Events API from HitPay — 2 operation(s) for webhook events.
  name: HitPay Webhook Events API
  phrasing_intents:
  - id: get-webhook-events-list
    intent: List webhook events
    question: Which webhook events have been sent to my endpoint?
  - id: create-webhook-event
    intent: Create a webhook event
    question: How do I get paid-in notifications sent to my server automatically?
  - id: get-webhook-event
    intent: Get a webhook event
    question: What URL and event types does a given webhook event use?
  - id: update-webhook-event
    intent: Update a webhook event
    question: How do I change the URL a webhook posts to?
  - id: delete-webhook-event
    intent: Delete a webhook event
    question: How do I stop a webhook from sending notifications?
  phrasing_ops: 5
  slug: hitpay-webhook-events-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Location API from HitPay — 2 operation(s) for location.
  name: HitPay Location API
  phrasing_intents:
  - id: PublicGetLocations
    intent: List business locations
    question: Which store locations does my business have?
  - id: PublicCreateLocation
    intent: Create a store location
    question: How do I add a new store location for my business?
  - id: PublicGetLocation
    intent: Get a store location
    question: What address is stored for one of my locations?
  - id: PublicUpdateLocation
    intent: Update a store location's address
    question: How do I correct the address of an existing store location?
  - id: PublicUpdateLocationActive
    intent: Activate or deactivate a store location
    question: How do I close a store location without deleting it?
  - id: PublicDeleteLocation
    intent: Delete a store location
    question: How do I permanently remove a store location?
  phrasing_ops: 6
  slug: hitpay-location-api
- baseURL: https://api.hit-pay.com/v1
  baseurl_source: declared
  description: The Payouts API from HitPay — 3 operation(s) for payouts.
  name: HitPay Payouts API
  phrasing_intents:
  - id: list-payouts
    intent: List payouts to my bank
    question: How do I see the payouts my business has sent to its bank account?
  - id: mock-payout
    intent: Mock a payout for webhook testing
    question: Can I trigger a payout.created webhook without sending real money?
  - id: get-payout-details
    intent: Get a payout's details
    question: What amount and status does a specific payout have?
  - id: list-payout-charges
    intent: List charges settled by a payout
    question: Which charges were included in a particular payout?
  phrasing_ops: 4
  slug: hitpay-payouts-api
artifact_total: 88
asyncapis:
- description: ''
  name: Hitpay Events Webhooks
  slug: hitpay-events-webhooks
collections:
- collection_type: postman
  name: HitPay Account Status API
  slug: postman-hitpay-account-status-api
- collection_type: postman
  name: HitPay Account Status Balances API
  slug: postman-hitpay-balances-api
- collection_type: postman
  name: HitPay Account Status Beneficiaries API
  slug: postman-hitpay-beneficiaries-api
- collection_type: postman
  name: HitPay Account Status Charge API
  slug: postman-hitpay-charge-api
- collection_type: postman
  name: HitPay Account Status Charges API
  slug: postman-hitpay-charges-api
- collection_type: postman
  name: HitPay Account Status Customers API
  slug: postman-hitpay-customers-api
- collection_type: postman
  name: HitPay Account Status Invoices API
  slug: postman-hitpay-invoices-api
- collection_type: postman
  name: HitPay Account Status Notifications API
  slug: postman-hitpay-notifications-api
- collection_type: postman
  name: HitPay Account Status Orders API
  slug: postman-hitpay-orders-api
- collection_type: postman
  name: HitPay Account Status Payment Requests API
  slug: postman-hitpay-payment-requests-api
- collection_type: postman
  name: HitPay Account Status Product Category API
  slug: postman-hitpay-product-category-api
- collection_type: postman
  name: HitPay Account Status Products API
  slug: postman-hitpay-products-api
- collection_type: postman
  name: HitPay Account Status Readers API
  slug: postman-hitpay-readers-api
- collection_type: postman
  name: HitPay Account Status Recurring Billing API
  slug: postman-hitpay-recurring-billing-api
- collection_type: postman
  name: HitPay Account Status Refund API
  slug: postman-hitpay-refund-api
- collection_type: postman
  name: HitPay Account Status Refunds API
  slug: postman-hitpay-refunds-api
- collection_type: postman
  name: HitPay Account Status Remitters API
  slug: postman-hitpay-remitters-api
- collection_type: postman
  name: HitPay Account Status Staffs API
  slug: postman-hitpay-staffs-api
- collection_type: postman
  name: HitPay Account Status Static Qr API
  slug: postman-hitpay-static-qr-api
- collection_type: postman
  name: HitPay Account Status Subscription Plan API
  slug: postman-hitpay-subscription-plan-api
- collection_type: postman
  name: HitPay Account Status Subscription Plans API
  slug: postman-hitpay-subscription-plans-api
- collection_type: postman
  name: HitPay Account Status Transfers API
  slug: postman-hitpay-transfers-api
- collection_type: postman
  name: HitPay Account Status Virtual Accounts API
  slug: postman-hitpay-virtual-accounts-api
- collection_type: postman
  name: HitPay Account Status Webhook Events API
  slug: postman-hitpay-webhook-events-api
- collection_type: open
  name: HitPay Account Status API
  slug: open-hitpay-account-status-api
- collection_type: open
  name: HitPay Account Status Balances API
  slug: open-hitpay-balances-api
- collection_type: open
  name: HitPay Account Status Beneficiaries API
  slug: open-hitpay-beneficiaries-api
- collection_type: open
  name: HitPay Account Status Charge API
  slug: open-hitpay-charge-api
- collection_type: open
  name: HitPay Account Status Charges API
  slug: open-hitpay-charges-api
- collection_type: open
  name: HitPay Account Status Customers API
  slug: open-hitpay-customers-api
- collection_type: open
  name: HitPay Account Status Invoices API
  slug: open-hitpay-invoices-api
- collection_type: open
  name: HitPay Account Status Notifications API
  slug: open-hitpay-notifications-api
- collection_type: open
  name: HitPay Account Status Orders API
  slug: open-hitpay-orders-api
- collection_type: open
  name: HitPay Account Status Payment Requests API
  slug: open-hitpay-payment-requests-api
- collection_type: open
  name: HitPay Account Status Product Category API
  slug: open-hitpay-product-category-api
- collection_type: open
  name: HitPay Account Status Products API
  slug: open-hitpay-products-api
- collection_type: open
  name: HitPay Account Status Readers API
  slug: open-hitpay-readers-api
- collection_type: open
  name: HitPay Account Status Recurring Billing API
  slug: open-hitpay-recurring-billing-api
- collection_type: open
  name: HitPay Account Status Refund API
  slug: open-hitpay-refund-api
- collection_type: open
  name: HitPay Account Status Refunds API
  slug: open-hitpay-refunds-api
- collection_type: open
  name: HitPay Account Status Remitters API
  slug: open-hitpay-remitters-api
- collection_type: open
  name: HitPay Account Status Staffs API
  slug: open-hitpay-staffs-api
- collection_type: open
  name: HitPay Account Status Static Qr API
  slug: open-hitpay-static-qr-api
- collection_type: open
  name: HitPay Account Status Subscription Plan API
  slug: open-hitpay-subscription-plan-api
- collection_type: open
  name: HitPay Account Status Subscription Plans API
  slug: open-hitpay-subscription-plans-api
- collection_type: open
  name: HitPay Account Status Transfers API
  slug: open-hitpay-transfers-api
- collection_type: open
  name: HitPay Account Status Virtual Accounts API
  slug: open-hitpay-virtual-accounts-api
- collection_type: open
  name: HitPay Account Status Webhook Events API
  slug: open-hitpay-webhook-events-api
common:
- group: other
  href: https://artifacts.apis.io/hitpay/capabilities/hitpay-capability-edges.yml
  title: HitPay Business Capability Map
  type: CapabilityMap
  url: capabilities/hitpay-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hitpay/overview
- group: agent
  href: https://artifacts.apis.io/hitpay/agentic-access/hitpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hitpay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hitpay/security/hitpay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hitpay-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hitpay/security/hitpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hitpay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hitpay/security/hitpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hitpay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hitpay/authentication/hitpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hitpay-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hit-pay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hit-pay
- group: company
  title: ''
  type: Website
  url: https://www.hitpayapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hitpayapp.com/apis
- group: commercial
  href: https://artifacts.apis.io/hitpay/plans/hitpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hitpay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hitpay/rate-limits/hitpay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hitpay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hitpay/finops/hitpay-finops.yml
  title: ''
  type: FinOps
  url: finops/hitpay-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.hitpayapp.com/blog
- group: agent
  href: https://artifacts.apis.io/hitpay/mcp/hitpay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hitpay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hitpay/llms/hitpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hitpay-llms.txt
- group: build
  href: https://artifacts.apis.io/hitpay/packages/hitpay-packages.yml
  title: ''
  type: Packages
  url: packages/hitpay-packages.yml
- group: build
  href: https://artifacts.apis.io/hitpay/cli/hitpay-cli.yml
  title: ''
  type: CLI
  url: cli/hitpay-cli.yml
- group: start
  href: https://artifacts.apis.io/hitpay/sandbox/hitpay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hitpay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hitpay/conventions/hitpay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hitpay-conventions.yml
- group: operate
  href: https://artifacts.apis.io/hitpay/changelog/hitpay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hitpay-changelog.yml
- group: design
  href: https://artifacts.apis.io/hitpay/lifecycle/hitpay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hitpay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hitpay/conformance/hitpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hitpay-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.hitpayapp.com/security
- group: design
  href: https://artifacts.apis.io/hitpay/components/hitpay-components.yml
  title: ''
  type: Components
  url: components/hitpay-components.yml
- group: design
  href: https://artifacts.apis.io/hitpay/data-model/hitpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hitpay-data-model.yml
- group: design
  href: https://artifacts.apis.io/hitpay/errors/hitpay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hitpay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hitpay/asyncapi/hitpay-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hitpay-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hitpay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/hitpay/overlays/hitpay-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hitpay-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hitpayapp.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hitpayapp.com/apis/overview
- group: operate
  title: ''
  type: Support
  url: https://hitpay.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://hitpayapp.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.hit-pay.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hitpayapp.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hitpayapp.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/hitpay/terms/hitpay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hitpay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hitpay/privacy/hitpay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hitpay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hitpay/eligibility/hitpay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hitpay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hitpay/data-license/hitpay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hitpay-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hit-pay/claude-code-plugin
created: '2026-07-17'
description: HitPay is a Singapore-headquartered all-in-one payments platform for small and medium businesses across Asia-Pacific, unifying online checkout, point of sale, and B2B billing. Its REST API creates hosted Payment Requests, runs Recurring Billing on saved cards, and issues Refunds, with first-class Southeast Asian local methods (PayNow, GrabPay, WeChat Pay, Alipay, ShopeePay, Atome) alongside cards. Requests authenticate with the X-BUSINESS-API-KEY header.
finops:
- has_sources: true
  method: derived
  name: HitPay Finops
  primary_unit: transaction
  service_category: ''
  slug: hitpay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hitpay.png
layout: provider
mcp_servers:
- description: Remote MCP server at hitpay-mcp.vercel.app over HTTP; 39 tools listed.
  name: HitPay MCP Server
  slug: hitpay-api
modified: '2026-07-17'
name: HitPay
nav: Providers
network: true
overview: 'HitPay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Account Status API, Balances API, Beneficiaries API, and 21 more. Tagged areas include Payments, Fintech, Pay Now, Southeast Asia, and Small Business.


  The HitPay catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  HitPay''s developer surface includes authentication, documentation, engineering blog, CLI, sandbox, changelog, getting-started guide, and 36 more developer resources.'
plans:
- name: HitPay Plans Pricing
  plan_count: 12
  slug: hitpay-plans-pricing
- name: HitPay Price Estimates
  plan_count: 0
  slug: hitpay-price-estimates
random_paper: 15
rate_limits:
- limit_count: 1
  name: HitPay Rate Limits
  slug: hitpay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: HitPay API Rules
  rule_count: 50
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 8
  slug: hitpay-rules
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 19.5
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 61.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.33
  coverage:
    artifact_dirs: 42
    catalog_earned: 58.5
    catalog_earned_first_party: 12.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 63.2
    developer_ergonomics: 70.3
    discoverability: 75.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 66.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/hitpay/hitpay-2026-07-25T221304.png
security:
- kind: authentication
  name: HitPay Authentication
  slug: hitpay-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: HitPay Domain Security
  slug: hitpay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HitPay Vulnerability Disclosure
  slug: hitpay-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: HitPay Trust Center
  slug: hitpay-trust-center
  summary_line: PCI DSS, MAS Major Payment Institution (MPI)
skill_count: 4
skills:
- name: Collect a payment with HitPay
  slug: hitpay-collect-payment
  url: https://artifacts.apis.io/hitpay/skills/hitpay-collect-payment.md
- name: Set up HitPay recurring billing
  slug: hitpay-recurring-billing
  url: https://artifacts.apis.io/hitpay/skills/hitpay-recurring-billing.md
- name: Refund a HitPay charge
  slug: hitpay-refund-charge
  url: https://artifacts.apis.io/hitpay/skills/hitpay-refund-charge.md
- name: Verify a HitPay webhook
  slug: hitpay-verify-webhook
  url: https://artifacts.apis.io/hitpay/skills/hitpay-verify-webhook.md
slug: hitpay
tags:
- Payments
- Fintech
- Pay Now
- Southeast Asia
- Small Business
website: https://www.hitpayapp.com/
---
