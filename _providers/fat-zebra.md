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
    dry_run_mode: true
    dynamic_client_registration: false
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
    pagination_ratio: paginated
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
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 2
  name: Fat Zebra Agentic Access
  operation_count: 131
  slug: fat-zebra-agentic-access
  summary_line: 131 operations · 71 acting · 2 human-in-the-loop
api_count: 4
apis:
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: A merchant's connections to acquirers — board, list, update, enable/disable.
  name: Fat Zebra Acquirer connections API
  phrasing_intents:
  - id: listAcquirerConnections
    intent: List a merchant's acquirer connections
    question: Which acquirers is a merchant boarded onto?
  - id: boardAcquirer
    intent: Board a merchant onto an acquirer
    question: How do I board a merchant onto an acquirer?
  - id: showAcquirerConnection
    intent: Show an acquirer connection
    question: What are the details of one acquirer connection?
  - id: updateAcquirerConnection
    intent: Change a merchant's acquirer connection
    question: How do I change which currencies a boarded acquirer connection handles?
  - id: enableAcquirerConnection
    intent: Enable an acquirer connection
    question: How do I turn routing back on for a boarded acquirer connection?
  - id: disableAcquirerConnection
    intent: Disable a boarded acquirer connection
    question: How do I stop a boarded acquirer connection from routing payments?
  phrasing_ops: 6
  slug: fat-zebra-acquirer-connections-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The acquirer catalogue this partner may board onto.
  name: Fat Zebra Acquirers API
  phrasing_intents:
  - id: listAcquirers
    intent: List acquirers a partner can board onto
    question: Which acquirers can I board my merchants onto?
  - id: showAcquirer
    intent: Get an acquirer's supported currencies and schemes
    question: Which currencies and card schemes does a given acquirer support?
  phrasing_ops: 2
  slug: fat-zebra-acquirers-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Applicable Surcharge API from Fat Zebra — 1 operation(s) for applicable surcharge.
  name: Fat Zebra Applicable Surcharge API
  phrasing_intents:
  - id: get-applicable-surcharge
    intent: Get the surcharge for a card and amount
    question: What surcharge would apply to a card transaction of a given amount?
  phrasing_ops: 1
  slug: fat-zebra-applicable-surcharge-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Authenticate API from Fat Zebra — 3 operation(s) for authenticate.
  name: Fat Zebra Authenticate API
  phrasing_intents:
  - id: generate-a-jwt-token
    intent: Generate a JWT for 3D Secure authentication
    question: How do I get a JWT to start the 3D Secure authentication process?
  - id: decode-a-jwt-token
    intent: Decode a JWT session token
    question: Can I decrypt a JWT session token to read its contents?
  - id: authenticate-a-transaction
    intent: Authenticate a card transaction with 3D Secure
    question: How do I authenticate a card transaction with 3D Secure?
  phrasing_ops: 3
  slug: fat-zebra-authenticate-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Bank Accounts API from Fat Zebra — 2 operation(s) for bank accounts.
  name: Fat Zebra Bank Accounts API
  phrasing_intents:
  - id: create-a-bank-account
    intent: Link a bank account
    question: How do I link a customer's bank account?
  - id: list-bank-accounts
    intent: List bank accounts
    question: Which bank accounts have I linked?
  - id: fetch-a-bank-account
    intent: Get a bank account
    question: What are the details of one bank account?
  phrasing_ops: 3
  slug: fat-zebra-bank-accounts-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Batches API from Fat Zebra — 4 operation(s) for batches.
  name: Fat Zebra Batches API
  phrasing_intents:
  - id: create-a-batch
    intent: Upload a batch of payments
    question: How do I upload a CSV file of payments to process in one batch?
  - id: delete-a-batch
    intent: Delete a batch
    question: Can I delete a batch I uploaded by mistake?
  - id: fetch-a-batch
    intent: Get a batch
    question: What is the status of a batch I uploaded?
  - id: retrieve-batch-result-file
    intent: Download a batch result file
    question: Where do I download the results of a batch?
  - id: list-all-batches
    intent: List all payment batches
    question: Which payment batches have I uploaded?
  phrasing_ops: 5
  slug: fat-zebra-batches-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Chargebacks API from Fat Zebra — 4 operation(s) for chargebacks.
  name: Fat Zebra Chargebacks API
  phrasing_intents:
  - id: chargebacks-1
    intent: Get a chargeback
    question: What is the status of a chargeback?
  - id: update-a-chargeback-2
    intent: Update a chargeback's status
    question: Can I mark a chargeback as disputed or won?
  - id: list-chargebacks
    intent: List chargebacks
    question: Which chargebacks have I received?
  - id: fetch-a-chargeback-notification-1
    intent: Get a chargeback notification
    question: What does a specific chargeback notification say?
  - id: update-a-chargeback-1
    intent: Update a chargeback notification
    question: Can I mark a chargeback notification as read?
  - id: list-chargeback-notifications-1
    intent: List a chargeback's notifications
    question: What messages have I received about one chargeback?
  phrasing_ops: 6
  slug: fat-zebra-chargebacks-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Credit Cards API from Fat Zebra — 3 operation(s) for credit cards.
  name: Fat Zebra Credit Cards API
  phrasing_intents:
  - id: tokenize-a-card
    intent: Tokenize a card
    question: How do I tokenize a card so I can charge it later?
  - id: list-tokenized-cards
    intent: List a customer's tokenized cards
    question: Which credit cards have I tokenized for recurring payments?
  - id: tokenize-a-card-with-wallet-credentials
    intent: Tokenize a card from wallet credentials
    question: Can I tokenize a card using Apple Pay or Google Pay credentials?
  - id: update-a-tokenized-card
    intent: Update a tokenized card
    question: Can I change the expiry date on a tokenized card?
  - id: fetch-a-tokenized-card
    intent: Fetch a tokenized card
    question: What details are stored on a tokenized card?
  - id: delete-an-mdes-token-connect-tokenized-card
    intent: Deactivate an MDES Token Connect card
    question: Can I deactivate a card tokenized through MDES Token Connect?
  phrasing_ops: 6
  slug: fat-zebra-credit-cards-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Customers API from Fat Zebra — 3 operation(s) for customers.
  name: Fat Zebra Customers API
  phrasing_intents:
  - id: push-usage
    intent: Record usage for a customer
    question: How do I push metered usage records for a customer?
  - id: create-a-customer
    intent: Create a customer
    question: How do I create a customer with a card?
  - id: list-customers
    intent: List customers
    question: Which customers have I created?
  - id: update-a-customer
    intent: Update a customer
    question: How do I update a customer's details?
  - id: delete-a-customer
    intent: Delete a customer
    question: How do I delete a customer?
  - id: fetch-a-customer
    intent: Get a customer
    question: How do I look up a customer by ID?
  phrasing_ops: 6
  slug: fat-zebra-customers-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Direct Credits API from Fat Zebra — 3 operation(s) for direct credits.
  name: Fat Zebra Direct Credits API
  phrasing_intents:
  - id: create-a-direct-credit
    intent: Schedule a direct credit
    question: How do I pay a supplier by direct credit?
  - id: list-direct-credits
    intent: List direct credits
    question: Which direct credits have I scheduled for a given date?
  - id: update-a-direct-credit
    intent: Update a direct credit
    question: Can I change the amount of a direct credit that hasn't been submitted yet?
  - id: delete-a-direct-credit
    intent: Delete a direct credit
    question: Can I cancel a direct credit before it goes out?
  - id: fetch-a-direct-credit
    intent: Get a direct credit
    question: How do I look up a direct credit by its reference?
  phrasing_ops: 5
  slug: fat-zebra-direct-credits-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Direct Debits API from Fat Zebra — 3 operation(s) for direct debits.
  name: Fat Zebra Direct Debits API
  phrasing_intents:
  - id: create-a-direct-debit
    intent: Set up a direct debit
    question: How do I collect a recurring direct debit from a customer's bank account?
  - id: list-direct-debits
    intent: List direct debits
    question: Which direct debits have I set up?
  - id: update-a-direct-debit
    intent: Update a direct debit
    question: Can I change the amount of a direct debit that hasn't been submitted yet?
  - id: delete-a-direct-debit
    intent: Delete a direct debit
    question: How do I cancel a direct debit I set up by mistake?
  - id: fetch-a-direct-debit
    intent: Get a direct debit
    question: What amount and status does a particular direct debit have?
  phrasing_ops: 5
  slug: fat-zebra-direct-debits-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Disputes API from Fat Zebra — 1 operation(s) for disputes.
  name: Fat Zebra Disputes API
  phrasing_intents:
  - id: list-disputes
    intent: List chargeback disputes
    question: Which cardholder chargebacks have I received?
  phrasing_ops: 1
  slug: fat-zebra-disputes-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Fat Zebra Billing API from Fat Zebra — 1 operation(s) for fat zebra billing.
  name: Fat Zebra Fat Zebra Billing API
  slug: fat-zebra-fat-zebra-billing-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Health API from Fat Zebra — 2 operation(s) for health.
  name: Fat Zebra Health API
  phrasing_intents:
  - id: get_health
    intent: Check the API is up and echo a string
    question: Is the Fat Zebra API up right now?
  - id: ping
    intent: Smoke-test auth and partner resolution
    question: Does a smoke test of my auth and partner resolution pass?
  phrasing_ops: 2
  slug: fat-zebra-health-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Invoice Imports API from Fat Zebra — 1 operation(s) for invoice imports.
  name: Fat Zebra Invoice Imports API
  phrasing_intents:
  - id: check-invoice-import-status
    intent: Check an invoice import's status
    question: Has my invoice import finished processing?
  phrasing_ops: 1
  slug: fat-zebra-invoice-imports-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Invoices API from Fat Zebra — 2 operation(s) for invoices.
  name: Fat Zebra Invoices API
  phrasing_intents:
  - id: fetch-an-invoice
    intent: Get an invoice by reference
    question: How do I look up one invoice by its reference?
  - id: import-invoices
    intent: Replace all invoices
    question: How do I replace every invoice in the system at once?
  phrasing_ops: 2
  slug: fat-zebra-invoices-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Merchants API from Fat Zebra — 7 operation(s) for merchants.
  name: Fat Zebra Merchants API
  phrasing_intents:
  - id: onboard-a-merchant
    intent: Onboard a new merchant
    question: How do I onboard a new merchant with an Australian Business Number?
  - id: list-merchants
    intent: List merchants
    question: Which merchants have been onboarded?
  - id: update-merchants
    intent: Onboard merchants in bulk (internal)
    question: Can I onboard several merchants at once from a list of usernames?
  - id: showMerchant
    intent: Get a merchant's details
    question: What are the business details of a specific merchant?
  - id: updateMerchant
    intent: Update a merchant's details (PATCH)
    question: Can I patch a merchant's trading name and phone number?
  - id: replaceMerchant
    intent: Update a merchant's details (PUT)
    question: How do I replace a merchant's business details with a PUT request?
  - id: activateMerchant
    intent: Activate a merchant
    question: How do I activate a merchant so it can start taking card payments?
  - id: suspendMerchant
    intent: Suspend a merchant
    question: Can I suspend a merchant without cancelling it?
  phrasing_ops: 10
  slug: fat-zebra-merchants-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Oauth Clients API from Fat Zebra — 1 operation(s) for oauth clients.
  name: Fat Zebra Oauth Clients API
  phrasing_intents:
  - id: create-an-oauth-client
    intent: Create an OAuth client
    question: How do I register a new OAuth client for my application?
  phrasing_ops: 1
  slug: fat-zebra-oauth-clients-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The authenticated partner (self).
  name: Fat Zebra Partner API
  phrasing_intents:
  - id: showSelf
    intent: Show my partner account
    question: What is my partner account's status and environment?
  - id: rotateSelfCredentials
    intent: Rotate my partner API token
    question: How do I rotate my partner API token?
  phrasing_ops: 2
  slug: fat-zebra-partner-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Payment Plans API from Fat Zebra — 2 operation(s) for payment plans.
  name: Fat Zebra Payment Plans API
  phrasing_intents:
  - id: create-a-payment-plan
    intent: Create a payment plan
    question: How do I set up a lay-by plan that charges a customer weekly?
  - id: list-payment-plans
    intent: List payment plans
    question: Which recurring payment plans have I set up?
  - id: update-a-payment-plan
    intent: Update a payment plan
    question: How do I change the amount or frequency of an existing payment plan?
  - id: cancel-a-payment-plan
    intent: Cancel a payment plan
    question: How do I stop a payment plan and remove its scheduled payments?
  - id: fetch-a-payment-plan
    intent: Get a payment plan
    question: What are the details of one payment plan?
  phrasing_ops: 5
  slug: fat-zebra-payment-plans-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Purchases API from Fat Zebra — 11 operation(s) for purchases.
  name: Fat Zebra Purchases API
  phrasing_intents:
  - id: create-a-purchase-with-fraud-screening-1
    intent: Charge a card with fraud screening
    question: How do I charge a card and run fraud screening on the purchase?
  - id: list-purchases
    intent: List card purchases
    question: What card purchases have been made in a given time range?
  - id: create-a-purchase-with-wallet
    intent: Charge a card via a wallet
    question: How do I charge a card using Apple Pay or Google Pay?
  - id: create-a-purchase-using-token-passthough
    intent: Charge a card using a network token
    question: How do I charge a card with a network token passthrough?
  - id: create-a-purchase-using-wallet-passthrough
    intent: Charge a card decrypted from a wallet
    question: How do I charge a card whose details were decrypted from a wallet?
  - id: create-a-purchase-with-a-token-1
    intent: Charge a card token
    question: Can I charge a card by its token?
  - id: create-a-purchase-with-fraud-screening
    intent: Charge a card with CVV and fraud screening
    question: Can I submit the cardholder name and CVV to screen a charge?
  - id: create-an-authorization
    intent: Authorize a card charge
    question: How do I authorize a card charge without capturing it?
  phrasing_ops: 14
  slug: fat-zebra-purchases-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Refunds API from Fat Zebra — 3 operation(s) for refunds.
  name: Fat Zebra Refunds API
  phrasing_intents:
  - id: issue-a-refund
    intent: Refund a purchase or standalone charge
    question: How do I refund a customer's purchase?
  - id: list-refunds
    intent: List refunds
    question: Which refunds have been issued in a date range?
  - id: void-a-refund
    intent: Void a refund
    question: Can I cancel a refund I issued by mistake?
  - id: fetch-a-refund
    intent: Get a refund
    question: What's the status of a refund I issued?
  phrasing_ops: 4
  slug: fat-zebra-refunds-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Reports API from Fat Zebra — 2 operation(s) for reports.
  name: Fat Zebra Reports API
  phrasing_intents:
  - id: fetch-a-payout-report-for-date
    intent: Get a payout report for a date
    question: How do I pull the payout report for a specific day?
  - id: fetch-a-payout-report-for-date-transactions
    intent: List transactions in a payout
    question: Which transactions made up a payout on a given date?
  phrasing_ops: 2
  slug: fat-zebra-reports-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Settlement API from Fat Zebra — 1 operation(s) for settlement.
  name: Fat Zebra Settlement API
  phrasing_intents:
  - id: fetch-settlement-totals
    intent: Get settlement totals
    question: How much has been settled in a given currency?
  phrasing_ops: 1
  slug: fat-zebra-settlement-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: Partner SSO enforcement — read state, enforce, disable.
  name: Fat Zebra SSO API
  phrasing_intents:
  - id: showSso
    intent: Check SSO enforcement and linked users
    question: Is single sign-on enforced for my partner account?
  - id: enforceSso
    intent: Enforce single sign-on for the partner
    question: How do I require all partner users to sign in through my identity provider?
  - id: disableSso
    intent: Turn off single sign-on enforcement
    question: Can I stop enforcing single sign-on for my partner?
  phrasing_ops: 3
  slug: fat-zebra-sso-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Transactions API from Fat Zebra — 2 operation(s) for transactions.
  name: Fat Zebra Transactions API
  phrasing_intents:
  - id: fetch-dispute
    intent: Get a chargeback dispute on a transaction
    question: Has a cardholder filed a chargeback on one of my transactions?
  - id: accept-dispute
    intent: Accept a chargeback dispute
    question: How do I concede a chargeback and close it?
  phrasing_ops: 2
  slug: fat-zebra-transactions-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: Partner dashboard users — CRUD plus deactivate/reactivate.
  name: Fat Zebra Users API
  phrasing_intents:
  - id: listUsers
    intent: List partner dashboard users
    question: Which dashboard users exist under my partner account?
  - id: createUser
    intent: Create a dashboard user
    question: How do I add a new dashboard user to my partner account?
  - id: showUser
    intent: Show a dashboard user
    question: What role and email does a particular dashboard user have?
  - id: updateUser
    intent: Update a dashboard user
    question: Can I change an existing dashboard user's email or role?
  - id: deleteUser
    intent: Delete a dashboard user
    question: How do I permanently remove a dashboard user?
  - id: deactivateUser
    intent: Deactivate a dashboard user
    question: How do I lock a dashboard user out of the partner portal?
  - id: reactivateUser
    intent: Reactivate a dashboard user
    question: How do I unlock a deactivated dashboard user?
  phrasing_ops: 7
  slug: fat-zebra-users-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Utilities API from Fat Zebra — 3 operation(s) for utilities.
  name: Fat Zebra Utilities API
  phrasing_intents:
  - id: mastercard-clicktopay-check-registration
    intent: Check Mastercard Click to Pay registration
    question: Has my Mastercard Click to Pay registration been approved?
  - id: register-create-an-apple-pay-on-the-web-domain
    intent: Register a domain for Apple Pay on the Web
    question: How do I register my website for Apple Pay on the Web?
  - id: check-get-an-apple-pay-on-the-web-domain
    intent: Check an Apple Pay on the Web domain
    question: Is my website registered for Apple Pay on the Web?
  - id: remove-delete-an-apple-pay-on-the-web-domain
    intent: Remove an Apple Pay on the Web domain
    question: How do I unregister my website from Apple Pay on the Web?
  - id: list-apple-pay-web-domains
    intent: List Apple Pay on the Web domains
    question: Which domains have I registered for Apple Pay on the Web?
  phrasing_ops: 5
  slug: fat-zebra-utilities-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Utlities API from Fat Zebra — 1 operation(s) for utlities.
  name: Fat Zebra Utlities API
  phrasing_intents:
  - id: mastercard-clicktopay-create-registration
    intent: Register an account for Click to Pay
    question: How do I register my account for Mastercard Click to Pay?
  phrasing_ops: 1
  slug: fat-zebra-utlities-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Pay Pal API from Fat Zebra — 15 operation(s) for pay pal.
  name: Fat Zebra Pay Pal API
  phrasing_intents:
  - id: paypal-list-orders
    intent: List PayPal orders
    question: Which PayPal orders have I taken?
  - id: paypal-fetch-an-order
    intent: Get a PayPal order
    question: What are the details of one PayPal order?
  - id: paypal-list-authorizations
    intent: List PayPal authorizations
    question: Which PayPal authorizations have I taken?
  - id: paypal-fetch-an-authorization
    intent: Get a PayPal authorization
    question: What are the details of one PayPal authorization?
  - id: paypal-capture-an-authorization
    intent: Capture a PayPal authorization
    question: How do I capture a PayPal authorization?
  - id: paypal-void-an-authorization
    intent: Void a PayPal authorization
    question: How do I void a PayPal authorization?
  - id: paypal-list-captures
    intent: List PayPal captures
    question: Which PayPal captures have I taken?
  - id: paypal-fetch-a-capture
    intent: Get a PayPal capture
    question: What are the details of one PayPal capture?
  phrasing_ops: 15
  slug: fat-zebra-pay-pal-api
- baseURL: https://gateway.pmnts.io/v1.0
  baseurl_source: declared
  description: The Webhooks API from Fat Zebra — 2 operation(s) for webhooks.
  name: Fat Zebra Webhooks API
  phrasing_intents:
  - id: create-a-webhook
    intent: Install a webhook
    question: How do I get gateway events pushed to my server?
  - id: list-webhooks
    intent: List installed webhooks
    question: Which webhooks are installed on my gateway?
  - id: update-a-webhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: delete-a-webhook
    intent: Remove a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 4
  slug: fat-zebra-webhooks-api
artifact_total: 67
asyncapis:
- description: ''
  name: Fat Zebra Webhooks
  slug: fat-zebra-webhooks
collections:
- collection_type: open
  name: Fat Zebra Billing
  slug: open-fat-zebra-billing
- collection_type: open
  name: FDMS TPP Merchant Onboarding
  slug: open-fat-zebra-fdms-tpp-merchant-onboarding
- collection_type: open
  name: gateway
  slug: open-fat-zebra-gateway
- collection_type: open
  name: Fat Zebra Partner API
  slug: open-fat-zebra-partner
common:
- group: commercial
  href: https://artifacts.apis.io/fat-zebra/plans/fat-zebra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fat-zebra-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fatzebra.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/fat-zebra/capabilities/fat-zebra-capability-edges.yml
  title: Fat Zebra Business Capability Map
  type: CapabilityMap
  url: capabilities/fat-zebra-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fat-zebra/overlays/fat-zebra-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fat-zebra-gateway-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fat-zebra/overlays/fat-zebra-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fat-zebra-partner-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fat-zebra/overlays/fat-zebra-billing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fat-zebra-billing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fat-zebra/overlays/fat-zebra-fdms-tpp-merchant-onboarding-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fat-zebra-fdms-tpp-merchant-onboarding-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/fat-zebra/security/fat-zebra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fat-zebra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fat-zebra/security/fat-zebra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fat-zebra-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fat-zebra/agentic-access/fat-zebra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fat-zebra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fat-zebra/authentication/fat-zebra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fat-zebra-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.fatzebra.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fatzebra.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fatzebra.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fatzebra.com/reference/purchases
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fatzebra.com/docs/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fatzebra.com/changelog/welcome-to-pmnts
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fatzebra
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fatzebra.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fatzebra.com/platform/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.fatzebra.com/company/news
- group: operate
  title: ''
  type: Support
  url: https://www.fatzebra.com/contact/support
- group: auth
  title: ''
  type: Security
  url: https://www.fatzebra.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fatzebra.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.fatzebra.com/platform/integrations
- group: build
  href: https://artifacts.apis.io/fat-zebra/packages/fat-zebra-packages.yml
  title: ''
  type: Packages
  url: packages/fat-zebra-packages.yml
- group: build
  href: https://artifacts.apis.io/fat-zebra/packages/fat-zebra-packages.yml
  title: ''
  type: SDKs
  url: packages/fat-zebra-packages.yml
- group: agent
  href: https://artifacts.apis.io/fat-zebra/well-known/fat-zebra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fat-zebra-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fat-zebra/mcp/fat-zebra-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fat-zebra-mcp.yml
- group: build
  href: https://artifacts.apis.io/fat-zebra/mcp/fat-zebra-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fat-zebra-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fat-zebra/llms/fat-zebra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fat-zebra-llms.txt
- group: design
  href: https://artifacts.apis.io/fat-zebra/conformance/fat-zebra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fat-zebra-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.fatzebra.com/docs/pci-certification
- group: design
  href: https://artifacts.apis.io/fat-zebra/errors/fat-zebra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fat-zebra-problem-types.yml
- group: build
  href: https://artifacts.apis.io/fat-zebra/errors/fat-zebra-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/fat-zebra-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/fat-zebra/lifecycle/fat-zebra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fat-zebra-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.fatzebra.com/changelog/welcome-to-pmnts
- group: start
  href: https://artifacts.apis.io/fat-zebra/sandbox/fat-zebra-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fat-zebra-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fat-zebra/conventions/fat-zebra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fat-zebra-conventions.yml
- group: design
  href: https://artifacts.apis.io/fat-zebra/conventions/fat-zebra-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fat-zebra-conventions.yml
- group: design
  href: https://artifacts.apis.io/fat-zebra/components/fat-zebra-components.yml
  title: ''
  type: Components
  url: components/fat-zebra-components.yml
- group: design
  href: https://artifacts.apis.io/fat-zebra/data-model/fat-zebra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fat-zebra-data-model.yml
- group: design
  href: https://artifacts.apis.io/fat-zebra/asyncapi/fat-zebra-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fat-zebra-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/fat-zebra/skills/fat-zebra-accept-a-card-payment.md
  title: Accept a card payment
  type: AgentSkill
  url: skills/fat-zebra-accept-a-card-payment.md
- group: agent
  href: https://artifacts.apis.io/fat-zebra/skills/fat-zebra-authorize-and-capture.md
  title: Authorize then capture
  type: AgentSkill
  url: skills/fat-zebra-authorize-and-capture.md
- group: agent
  href: https://artifacts.apis.io/fat-zebra/skills/fat-zebra-tokenize-and-charge.md
  title: Tokenize a card and charge it
  type: AgentSkill
  url: skills/fat-zebra-tokenize-and-charge.md
- group: agent
  href: https://artifacts.apis.io/fat-zebra/skills/fat-zebra-board-a-submerchant.md
  title: Board a sub-merchant
  type: AgentSkill
  url: skills/fat-zebra-board-a-submerchant.md
- group: operate
  href: https://artifacts.apis.io/fat-zebra/changelog/fat-zebra-changelog.yml
  title: Fat Zebra changelog (structured)
  type: ChangeLog
  url: changelog/fat-zebra-changelog.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.fatzebra.com/contact/sales
- group: other
  href: https://artifacts.apis.io/fat-zebra/privacy/fat-zebra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fat-zebra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fat-zebra/compliance/fat-zebra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fat-zebra-compliance.yml
created: '2026-07-24'
description: Fat Zebra is an Australian payments company (founded 2012, Sydney) providing a card-present and card-not-present payment gateway and processing platform for merchants, ISOs, and software platforms across Australia and New Zealand. Its API-first Gateway handles Visa, Mastercard, and Amex purchases, authorizations and captures, refunds and voids, card tokenization, 3D Secure, recurring payment plans, direct debits and direct credits over local bank rails, chargeback handling, batch processing, and hosted payment pages (PayNow), alongside wallet acceptance for Apple Pay, Google Pay, and Click to Pay. A separate Partner API lets platforms and ISOs create and board their own sub-merchants onto acquirer connections programmatically. The developer surface is a genuine, well-documented ReadMe hub at docs.fatzebra.com with four downloadable OpenAPI definitions, and the runtime platform is branded pmnts (gateway.pmnts.io). Authentication is HTTP Basic using a username and API token.
finops:
- has_sources: true
  method: derived
  name: Fat Zebra Finops
  primary_unit: month + per transaction
  service_category: ''
  slug: fat-zebra-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AcquirerConnectionCreateRequest
  property_count: 4
  slug: fat-zebra-acquirer-connection-create-request
- name: AcquirerConnectionListEnvelope
  property_count: 2
  slug: fat-zebra-acquirer-connection-list-envelope
- name: AcquirerConnection
  property_count: 9
  slug: fat-zebra-acquirer-connection
- name: AcquirerConnectionUpdateRequest
  property_count: 3
  slug: fat-zebra-acquirer-connection-update-request
- name: AcquirerListEnvelope
  property_count: 2
  slug: fat-zebra-acquirer-list-envelope
- name: Acquirer
  property_count: 4
  slug: fat-zebra-acquirer
- name: MerchantCredentials
  property_count: 4
  slug: fat-zebra-merchant-credentials
- name: Merchant
  property_count: 33
  slug: fat-zebra-merchant
- name: MerchantUpdateRequest
  property_count: 31
  slug: fat-zebra-merchant-update-request
- name: PartnerCredentials
  property_count: 3
  slug: fat-zebra-partner-credentials
- name: Partner
  property_count: 6
  slug: fat-zebra-partner
- name: PingResponse
  property_count: 1
  slug: fat-zebra-ping-response
- name: SsoState
  property_count: 4
  slug: fat-zebra-sso-state
- name: UserCreateRequest
  property_count: 4
  slug: fat-zebra-user-create-request
- name: UserListEnvelope
  property_count: 2
  slug: fat-zebra-user-list-envelope
- name: User
  property_count: 10
  slug: fat-zebra-user
- name: UserUpdateRequest
  property_count: 4
  slug: fat-zebra-user-update-request
jsonld:
- class_count: 26
  name: Fat Zebra Context
  property_count: 89
  slug: fat-zebra-context
layout: provider
modified: '2026-10-06'
name: Fat Zebra
nav: Providers
network: true
overview: 'Fat Zebra publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Acquirer connections API, Acquirers API, Applicable Surcharge API, and 28 more. Tagged areas include Payments, Australia, Payment Gateway, Payment Processing, and Acquiring.


  The Fat Zebra catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fat Zebra''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, pricing, engineering blog, and 44 more developer resources.'
plans:
- name: Fat Zebra Plans Pricing
  plan_count: 7
  slug: fat-zebra-plans-pricing
- name: Fat Zebra Price Estimates
  plan_count: 0
  slug: fat-zebra-price-estimates
random_paper: 12
rate_limits:
- limit_count: 0
  name: Fat Zebra Rate Limits
  slug: fat-zebra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Fat Zebra API Rules
  rule_count: 46
  severity_counts:
    error: 31
    hint: 0
    info: 4
    warn: 11
  slug: fat-zebra-rules
score:
  band: exemplar
  composite: 68.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.61
      facet: regulatory
      mean: 19.5
      score: 36.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.53
  coverage:
    artifact_dirs: 44
    catalog_earned: 70.5
    catalog_earned_first_party: 12.0
    catalog_gap: 44.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 68.2
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 66.7
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 36.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fat-zebra/fat-zebra-2026-07-25T214245.png
security:
- kind: authentication
  name: Fat Zebra Authentication
  slug: fat-zebra-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fat Zebra Domain Security
  slug: fat-zebra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fat Zebra Trust Center
  slug: fat-zebra-trust-center
  summary_line: PCI DSS
skill_count: 4
skills:
- name: Accept a card payment
  slug: fat-zebra-accept-a-card-payment
  url: https://artifacts.apis.io/fat-zebra/skills/fat-zebra-accept-a-card-payment.md
- name: Authorize then capture
  slug: fat-zebra-authorize-and-capture
  url: https://artifacts.apis.io/fat-zebra/skills/fat-zebra-authorize-and-capture.md
- name: Board a sub-merchant (Partner API)
  slug: fat-zebra-board-a-submerchant
  url: https://artifacts.apis.io/fat-zebra/skills/fat-zebra-board-a-submerchant.md
- name: Tokenize a card and charge it
  slug: fat-zebra-tokenize-and-charge
  url: https://artifacts.apis.io/fat-zebra/skills/fat-zebra-tokenize-and-charge.md
slug: fat-zebra
tags:
- Payments
- Australia
- Payment Gateway
- Payment Processing
- Acquiring
- Card Payments
- Tokenization
- Recurring Billing
- Direct Debit
- Hosted Payment Pages
- Merchant Onboarding
website: https://www.fatzebra.com/
---
