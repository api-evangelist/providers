---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 0
  name: PayPal Agentic Access
  operation_count: 111
  slug: paypal-agentic-access
  summary_line: 111 operations · 75 acting
api_count: 14
apis:
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/authorizations` resource to show details for, capture payment for, reauthorize, and void authorized payments.
  name: PayPal Authorizations API
  phrasing_intents:
  - id: authorizations.get
    intent: Show an authorized payment
    question: What are the details of an authorization I took?
  - id: authorizations.capture
    intent: Capture an authorized payment
    question: How do I capture the funds from an authorization?
  - id: authorizations.reauthorize
    intent: Reauthorize an authorization
    question: Can I reauthorize an authorization after its honor period?
  - id: authorizations.void
    intent: Void an authorized payment
    question: Can I cancel an authorization before it is captured?
  phrasing_ops: 4
  slug: paypal-authorizations-api
- baseURL: https://api-m.paypal.com/v1/reporting
  baseurl_source: spec
  description: Use the `/balances` resource to list balances.
  name: PayPal Balances API
  phrasing_intents:
  - id: balances.get
    intent: List account balances
    question: What were my account balances at a given time?
  phrasing_ops: 1
  slug: paypal-balances-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: The Billing API from PayPal — 13 operation(s) for billing.
  name: PayPal Billing API
  phrasing_intents:
  - id: plans.create
    intent: Create a billing plan
    question: How do I define a recurring price and billing cycle for subscriptions?
  - id: plans.list
    intent: List billing plans
    question: Which billing plans are available for a product?
  - id: plans.get
    intent: Get a billing plan
    question: What are the billing cycles and payment preferences of one plan?
  - id: plans.patch
    intent: Update a billing plan
    question: How do I change what an active plan charges or how often?
  - id: plans.activate
    intent: Activate a billing plan
    question: How do I make a billing plan live so subscriptions can be created from it?
  - id: plans.deactivate
    intent: Deactivate a billing plan
    question: Can I pause a billing plan so no new subscriptions can be created from it?
  - id: plans.update-pricing-schemes
    intent: Change a plan's pricing
    question: How do I raise the price of a plan's regular billing cycle?
  - id: subscriptions.create
    intent: Create a subscription
    question: How do I subscribe a customer to a billing plan?
  phrasing_ops: 16
  slug: paypal-billing-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/captures` resource to show details for and refund a captured payment.
  name: PayPal Captures API
  phrasing_intents:
  - id: captures.get
    intent: Get a captured payment
    question: What are the details of a payment I already captured?
  - id: captures.refund
    intent: Refund a captured payment
    question: How do I refund a payment I already captured?
  phrasing_ops: 2
  slug: paypal-captures-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/disputes` resource with a dispute ID and an action to:<ul><li>Accept a claim.</li><li>Accept an offer to resolve a dispute.</li><li>Acknowledge the return of an item related to a dispute.</l
  name: PayPal Disputes-Actions API
  phrasing_intents:
  - id: disputes.provide-evidence
    intent: Provide evidence for a dispute
    question: How do I submit proof of delivery for a chargeback?
  - id: disputes.appeal
    intent: Appeal a dispute
    question: Can I appeal a chargeback and submit new evidence?
  - id: disputes.accept-claim
    intent: Accept a claim and refund the customer
    question: What happens to the money when I accept a claim?
  - id: disputes.adjudicate
    intent: Settle a dispute in sandbox
    question: Can I settle a dispute in sandbox by choosing a winner?
  - id: disputes.require-evidence
    intent: Require evidence from the buyer or seller
    question: Can I make the customer submit evidence for a dispute?
  - id: disputes.escalate
    intent: Escalate a dispute to a claim
    question: Can I escalate a dispute to a claim?
  - id: disputes.send-message
    intent: Message the other party about a dispute
    question: How do I message the other side of a dispute?
  - id: disputes.make-offer
    intent: Make an offer to settle a dispute
    question: Can I offer a refund to settle a dispute?
  phrasing_ops: 12
  slug: paypal-disputes-actions-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/disputes` resource to list disputes, create disputes, show dispute details, and partially a dispute. Normally, an agent at PayPal creates disputes but now you can run test cases in the sandb
  name: PayPal Disputes API
  phrasing_intents:
  - id: disputes.list
    intent: List chargeback disputes
    question: Which chargeback disputes does PayPal have open?
  - id: disputes.get
    intent: Get a chargeback dispute
    question: What are the details of a specific chargeback dispute?
  - id: disputes.patch
    intent: Update a chargeback dispute
    question: Can I add a communication note to a dispute?
  phrasing_ops: 3
  slug: paypal-disputes-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/invoices` resource to create, update, and send invoices and invoice reminders. To manage invoices, you can also list invoices, show details for invoices, delete draft invoices, and cancel se
  name: PayPal Invoices API
  phrasing_intents:
  - id: invoices.create
    intent: Create a draft invoice
    question: How do I create an invoice before sending it?
  - id: invoices.list
    intent: List invoices
    question: Which invoices have my customers paid and which are still outstanding?
  - id: invoices.send
    intent: Send an invoice to a customer
    question: How do I email a customer's invoice to them right now?
  - id: invoices.remind
    intent: Send a reminder for an invoice
    question: How do I remind a customer about an unpaid invoice?
  - id: invoices.cancel
    intent: Cancel a sent invoice
    question: How do I cancel an invoice I already sent?
  - id: invoices.payments
    intent: Record a payment on an invoice
    question: How do I record a payment a customer made on an invoice?
  - id: invoices.payments-delete
    intent: Delete an external payment from an invoice
    question: How do I remove a cash or check payment I recorded on an invoice?
  - id: invoices.refunds
    intent: Record a refund against an invoice
    question: How do I record a refund for a customer's invoice?
  phrasing_ops: 14
  slug: paypal-invoices-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/orders` resource to create, update, retrieve, authorize, capture and track orders.
  name: PayPal Orders API
  phrasing_intents:
  - id: orders.create
    intent: Create a checkout order
    question: How do I create an order for a customer to pay for their purchase?
  - id: orders.get
    intent: Get an order's details
    question: What are the details of a checkout order I created?
  - id: orders.patch
    intent: Update an order
    question: How do I update an order that is still in created or approved status?
  - id: orders.confirm
    intent: Confirm the payment source for an order
    question: How does the payer confirm their payment source for an order?
  - id: orders.authorize
    intent: Authorize payment for an order
    question: How do I authorize a payment for an order after the buyer approves it?
  - id: orders.capture
    intent: Capture payment for an order
    question: How do I capture the payment on an order after it is authorized?
  - id: orders.track.create
    intent: Add tracking to an order
    question: How do I record a shipment's tracking number on an order?
  phrasing_ops: 7
  slug: paypal-orders-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Enables you to create and get information about shared customer data.
  name: PayPal Partner-Referrals API
  phrasing_intents:
  - id: partner-referrals.create
    intent: Referral a seller to PayPal
    question: How do I onboard a new seller to PayPal through my partner account?
  - id: partner-referrals.read
    intent: Get a partner referral
    question: What details were shared in a partner referral?
  phrasing_ops: 2
  slug: paypal-partner-referrals-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/vault/payment-tokens` resource to create, retrieve, and delete a payment token that may optionally be associated with a customer.
  name: PayPal Payment-Tokens API
  phrasing_intents:
  - id: payment-tokens.create
    intent: Save a payment method as a vault token
    question: How do I save a card or bank account so a customer doesn't have to re-enter it?
  - id: customer.payment-tokens.get
    intent: List a customer's saved payment tokens
    question: Which saved cards or bank accounts does a customer have on file?
  - id: payment-tokens.get
    intent: Retrieve one saved payment token
    question: What card or bank account details are stored in a particular vault token?
  - id: payment-tokens.delete
    intent: Delete a saved payment token
    question: How do I remove a card or bank account from a customer's vault?
  phrasing_ops: 4
  slug: paypal-payment-tokens-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/payouts` resource to create a batch payout, update the status for a batch payout, show the status of a batch payout with the transaction status and other data for individual payout items, an
  name: PayPal Payouts API
  phrasing_intents:
  - id: payouts.post
    intent: Send a batch payout to recipients
    question: How do I pay out commissions to many recipients in one batch?
  - id: payouts.get
    intent: Check a batch payout's status
    question: Has my batch payout been processed yet?
  phrasing_ops: 2
  slug: paypal-payouts-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/payouts-item` resource to show payout item details and cancel an unclaimed payout item.
  name: PayPal Payouts-Item API
  phrasing_intents:
  - id: payouts-item.get
    intent: Get a payout item's details
    question: How do I see the details of one payout item?
  - id: payouts-item.cancel
    intent: Cancel an unclaimed payout item
    question: How do I cancel a payout item someone hasn't claimed yet?
  phrasing_ops: 2
  slug: paypal-payouts-item-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use `/products` resource to create and manage products.
  name: PayPal Products API
  phrasing_intents:
  - id: products.create
    intent: Create a catalog product
    question: How do I add a new product to my catalog?
  - id: products.list
    intent: List catalog products
    question: What products are in my catalog?
  - id: products.get
    intent: Get a catalog product
    question: What are the details of one product?
  - id: products.patch
    intent: Update a catalog product
    question: How do I change a product's description or image?
  phrasing_ops: 4
  slug: paypal-products-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/refunds` resource to show refund details.
  name: PayPal Refunds API
  phrasing_intents:
  - id: refunds.get
    intent: Get a refund
    question: How do I see the details of a refund?
  phrasing_ops: 1
  slug: paypal-refunds-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/search-invoices` resource to search for and list invoices that match search criteria.
  name: PayPal Search-Invoices API
  phrasing_intents:
  - id: invoices.search-invoices
    intent: Search invoices
    question: How do I find an invoice by number?
  phrasing_ops: 1
  slug: paypal-search-invoices-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/vault/setup-tokens` resource to create and retrieve temporary vault payment methods.
  name: PayPal Setup-Tokens API
  phrasing_intents:
  - id: setup-tokens.create
    intent: Create a vault setup token
    question: How do I vault a card so a customer doesn't have to re-enter it?
  - id: setup-tokens.get
    intent: Retrieve a vault setup token
    question: What payment method is stored in a setup token?
  phrasing_ops: 2
  slug: paypal-setup-tokens-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/simulate-event` resource to use a sample payload to simulate a webhook event. The events that this call generates only serve to validate the connection to the listener URL and to show how we
  name: PayPal Simulate-Event API
  phrasing_intents:
  - id: simulate-event.post
    intent: Simulate a webhook event
    question: How do I test my webhook endpoint by simulating a webhook event?
  phrasing_ops: 1
  slug: paypal-simulate-event-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: 'Use the `/templates` resource to create, list, show details for, update, and delete invoice templates. Use the `/templates` resource when you create a third-party invoicing application. For instance, '
  name: PayPal Templates API
  phrasing_intents:
  - id: templates.list
    intent: List invoice templates
    question: Which invoice templates have I created?
  - id: templates.create
    intent: Create an invoice template
    question: How do I create a reusable template for my invoices?
  - id: templates.get
    intent: Get an invoice template
    question: What does a specific invoice template contain?
  - id: templates.update
    intent: Update an invoice template
    question: Can I change the default and unit of measure on an existing invoice template?
  - id: templates.delete
    intent: Delete an invoice template
    question: How do I delete an invoice template I no longer use?
  phrasing_ops: 5
  slug: paypal-templates-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/trackers-batch` resource to add tracking information for multiple PayPal transactions.
  name: PayPal Trackers-Batch API
  phrasing_intents:
  - id: trackers-batch.post
    intent: Add tracking information for several shipments
    question: How do I add tracking numbers to multiple shipments at once?
  phrasing_ops: 1
  slug: paypal-trackers-batch-api
- baseURL: https://api-m.paypal.com/v1/reporting
  baseurl_source: spec
  description: The Transactions API from PayPal — 2 operation(s) for transactions.
  name: PayPal Transactions API
  phrasing_intents:
  - id: search.get
    intent: List transactions in a date range
    question: How do I pull all transactions from my PayPal account between two dates?
  phrasing_ops: 1
  slug: paypal-transactions-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/verify-webhook-signature` resource to verify a webhook signature.
  name: PayPal Verify-Webhook-Signature API
  phrasing_intents:
  - id: verify-webhook-signature.post
    intent: Verify a webhook signature
    question: How do I check that a webhook notification really came from PayPal?
  phrasing_ops: 1
  slug: paypal-verify-webhook-signature-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/payment-experience/web-profiles` resource to create, show details for, list, update, partially update, and delete web experience profiles.
  name: PayPal Web-Profiles API
  phrasing_intents:
  - id: web-profile.create
    intent: Create a web experience profile
    question: How do I create a web profile for a custom checkout experience?
  - id: web-profile.get-list
    intent: List web experience profiles
    question: Which web experience profiles have I created for my merchant?
  - id: web-profile.update
    intent: Replace a web experience profile
    question: How do I overwrite all settings of a web profile at once?
  - id: web-profile.partial-update
    intent: Partially update a web experience profile
    question: How do I change just one setting on an existing web experience profile?
  - id: web-profile.get
    intent: Get a web experience profile
    question: What flow and presentation settings does a web profile have?
  - id: web-profile.delete
    intent: Delete a web experience profile
    question: How do I delete a web profile I no longer use?
  phrasing_ops: 6
  slug: paypal-web-profiles-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/webhooks` resource to subscribe your webhook listener to events, list webhooks for an app, show details for, update, delete, and list event subscriptions for webhooks.
  name: PayPal Webhooks API
  phrasing_intents:
  - id: webhooks.post
    intent: Subscribe a webhook listener to events
    question: How do I get my server notified when payments are captured?
  - id: webhooks.list
    intent: List an app's webhooks
    question: Which webhooks has my app subscribed to?
  - id: webhooks.get
    intent: Show a webhook's details
    question: What URL and events does a webhook subscribe to?
  - id: webhooks.update
    intent: Update a webhook listener URL or events
    question: How do I point an existing webhook at a new listener URL?
  - id: webhooks.delete
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  - id: event-types.list
    intent: List events a webhook subscribes to
    question: Which events is a webhook subscribed to?
  phrasing_ops: 6
  slug: paypal-webhooks-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/webhooks-event-types` resource to list available events to which any webhook can subscribe.
  name: PayPal Webhooks-Event-Types API
  phrasing_intents:
  - id: webhooks-event-types.list
    intent: List webhook events a listener can subscribe to
    question: Which events can I subscribe a webhook listener to?
  phrasing_ops: 1
  slug: paypal-webhooks-event-types-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/webhooks-events` resource to list, show details for, and resend event notifications.
  name: PayPal Webhooks-Events API
  phrasing_intents:
  - id: webhooks-events.list
    intent: List webhook event notifications
    question: Which webhook events has PayPal sent to my listener?
  - id: webhooks-events.get
    intent: Get a webhook event notification
    question: What happened in a specific webhook event notification?
  - id: webhooks-events.resend
    intent: Resend a webhook event notification
    question: My webhook listener missed an event notification; can I resend it?
  phrasing_ops: 3
  slug: paypal-webhooks-events-api
- baseURL: https://api-m.sandbox.paypal.com
  baseurl_source: spec
  description: Use the `/webhooks-lookup` resource to create, list, show details for, and delete webhook lookups.
  name: PayPal Webhooks-Lookup API
  phrasing_intents:
  - id: webhooks-lookup.post
    intent: Create a webhook lookup
    question: How do I register a new webhook lookup?
  - id: webhooks-lookup.list
    intent: List webhook lookups
    question: Which webhook lookups exist in my account?
  - id: webhooks-lookup.get
    intent: Get a webhook lookup
    question: What are the details of one webhook lookup?
  - id: webhooks-lookup.delete
    intent: Delete a webhook lookup
    question: How do I remove a webhook lookup?
  phrasing_ops: 4
  slug: paypal-webhooks-lookup-api
- baseURL: https://api-m.paypal.com
  baseurl_source: declared
  description: Use the `/trackers` resource to update and retrieve tracking information for PayPal orders.
  name: PayPal Trackers API
  phrasing_intents:
  - id: orders.trackers.patch
    intent: Update or cancel an order's tracking
    question: Can I change the tracking number on a completed order?
  - id: trackers.post
    intent: Add tracking info for a transaction
    question: How do I add a tracking number to a PayPal transaction?
  - id: trackers-batch.get
    intent: List tracking info for a transaction
    question: What tracking number and carrier are on a transaction?
  - id: trackers.put
    intent: Update or cancel a transaction's tracking info
    question: How do I cancel tracking info for a transaction?
  - id: trackers.get
    intent: Show a transaction's tracking info
    question: What tracking number did the buyer use for a transaction?
  phrasing_ops: 5
  slug: paypal-trackers-api
artifact_total: 819
asyncapis:
- description: ''
  name: Paypal Webhooks
  slug: paypal-webhooks
collections:
- collection_type: postman
  name: Paypal Subscriptions Authorizations Activate API
  slug: postman-paypal-activate-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations API
  slug: postman-paypal-authorizations-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Balances API
  slug: postman-paypal-balances-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Billing API
  slug: postman-paypal-billing-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Cancel API
  slug: postman-paypal-cancel-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Capture API
  slug: postman-paypal-capture-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Captures API
  slug: postman-paypal-captures-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Deactivate API
  slug: postman-paypal-deactivate-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Disputes-Actions API
  slug: postman-paypal-disputes-actions-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Disputes API
  slug: postman-paypal-disputes-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Invoices API
  slug: postman-paypal-invoices-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Orders API
  slug: postman-paypal-orders-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Partner-Referrals API
  slug: postman-paypal-partner-referrals-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Payment-Tokens API
  slug: postman-paypal-payment-tokens-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Payouts API
  slug: postman-paypal-payouts-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Payouts-Item API
  slug: postman-paypal-payouts-item-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Plans API
  slug: postman-paypal-plans-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Pricing API
  slug: postman-paypal-pricing-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Products API
  slug: postman-paypal-products-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Refunds API
  slug: postman-paypal-refunds-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Revise API
  slug: postman-paypal-revise-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Schemes API
  slug: postman-paypal-schemes-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Search-Invoices API
  slug: postman-paypal-search-invoices-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Setup-Tokens API
  slug: postman-paypal-setup-tokens-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Simulate-Event API
  slug: postman-paypal-simulate-event-api
- collection_type: postman
  name: Paypal Authorizations Subscriptions API
  slug: postman-paypal-subscriptions-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Suspend API
  slug: postman-paypal-suspend-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Templates API
  slug: postman-paypal-templates-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Trackers API
  slug: postman-paypal-trackers-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Trackers-Batch API
  slug: postman-paypal-trackers-batch-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Transactions API
  slug: postman-paypal-transactions-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Verify-Webhook-Signature API
  slug: postman-paypal-verify-webhook-signature-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Web-Profiles API
  slug: postman-paypal-web-profiles-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Webhooks API
  slug: postman-paypal-webhooks-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Webhooks-Event-Types API
  slug: postman-paypal-webhooks-event-types-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Webhooks-Events API
  slug: postman-paypal-webhooks-events-api
- collection_type: postman
  name: Paypal Subscriptions Authorizations Webhooks-Lookup API
  slug: postman-paypal-webhooks-lookup-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Activate API
  slug: open-paypal-activate-api
- collection_type: open
  name: Paypal Subscriptions Authorizations API
  slug: open-paypal-authorizations-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Balances API
  slug: open-paypal-balances-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Billing API
  slug: open-paypal-billing-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Cancel API
  slug: open-paypal-cancel-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Capture API
  slug: open-paypal-capture-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Captures API
  slug: open-paypal-captures-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Deactivate API
  slug: open-paypal-deactivate-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Disputes-Actions API
  slug: open-paypal-disputes-actions-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Disputes API
  slug: open-paypal-disputes-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Invoices API
  slug: open-paypal-invoices-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Orders API
  slug: open-paypal-orders-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Partner-Referrals API
  slug: open-paypal-partner-referrals-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Payment-Tokens API
  slug: open-paypal-payment-tokens-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Payouts API
  slug: open-paypal-payouts-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Payouts-Item API
  slug: open-paypal-payouts-item-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Plans API
  slug: open-paypal-plans-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Pricing API
  slug: open-paypal-pricing-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Products API
  slug: open-paypal-products-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Refunds API
  slug: open-paypal-refunds-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Revise API
  slug: open-paypal-revise-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Schemes API
  slug: open-paypal-schemes-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Search-Invoices API
  slug: open-paypal-search-invoices-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Setup-Tokens API
  slug: open-paypal-setup-tokens-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Simulate-Event API
  slug: open-paypal-simulate-event-api
- collection_type: open
  name: Paypal Authorizations Subscriptions API
  slug: open-paypal-subscriptions-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Suspend API
  slug: open-paypal-suspend-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Templates API
  slug: open-paypal-templates-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Trackers API
  slug: open-paypal-trackers-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Trackers-Batch API
  slug: open-paypal-trackers-batch-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Transactions API
  slug: open-paypal-transactions-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Verify-Webhook-Signature API
  slug: open-paypal-verify-webhook-signature-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Web-Profiles API
  slug: open-paypal-web-profiles-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Webhooks API
  slug: open-paypal-webhooks-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Webhooks-Event-Types API
  slug: open-paypal-webhooks-event-types-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Webhooks-Events API
  slug: open-paypal-webhooks-events-api
- collection_type: open
  name: Paypal Subscriptions Authorizations Webhooks-Lookup API
  slug: open-paypal-webhooks-lookup-api
common:
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paypal/AI-Toolkit
- group: design
  href: https://artifacts.apis.io/paypal/rules/paypal-paypal-rest-api-specifications-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/paypal-paypal-rest-api-specifications-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/paypal/rules/paypal-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/paypal-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/paypal/json-ld/paypal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paypal-context.jsonld
- group: design
  href: https://artifacts.apis.io/paypal/vocabulary/paypal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paypal-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paypal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paypal/asyncapi/paypal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paypal-webhooks.yml
- group: design
  href: https://artifacts.apis.io/paypal/conventions/paypal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paypal-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.paypal-trustcenter.com/
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/paypal?view_policy=true
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.paypal.com/api/rest/deprecated-resources
- group: design
  href: https://artifacts.apis.io/paypal/lifecycle/paypal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paypal-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paypal/errors/paypal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paypal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paypal/conformance/paypal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paypal-conformance.yml
- group: other
  href: https://artifacts.apis.io/paypal/overlays/paypal-authorizations-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paypal-authorizations-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/paypal/llms/paypal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paypal-llms.txt
- group: agent
  href: https://artifacts.apis.io/paypal/llms/paypal-developer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paypal-developer-llms.txt
- group: build
  href: https://artifacts.apis.io/paypal/mcp/paypal-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/paypal-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/paypal/mcp/paypal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paypal-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paypal/well-known/paypal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paypal-well-known.yml
- group: other
  href: https://artifacts.apis.io/paypal/hosts/paypal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paypal-hosts.yml
- group: build
  href: https://artifacts.apis.io/paypal/integrations/paypal-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/paypal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paypal/vendors/paypal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paypal-vendors.yml
- group: build
  href: https://artifacts.apis.io/paypal/packages/paypal-packages.yml
  title: ''
  type: Packages
  url: packages/paypal-packages.yml
- group: commercial
  href: https://artifacts.apis.io/paypal/finops/paypal-finops.yml
  title: ''
  type: FinOps
  url: finops/paypal-finops.yml
- group: operate
  href: https://artifacts.apis.io/paypal/rate-limits/paypal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paypal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paypal/plans/paypal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paypal-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/paypal/capabilities/paypal-capability-edges.yml
  title: PayPal Business Capability Map
  type: CapabilityMap
  url: capabilities/paypal-capability-edges.yml
- group: other
  title: Braintree
  type: Subsidiary
  url: https://www.braintreepayments.com/
- group: other
  title: Venmo
  type: Subsidiary
  url: https://venmo.com/
- group: operate
  title: ''
  type: Community
  url: https://developer.paypal.com/community
- group: build
  title: ''
  type: SDKs
  url: https://developer.paypal.com/sdk/ios/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/paypal/overview
- group: agent
  href: https://artifacts.apis.io/paypal/agentic-access/paypal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paypal-agentic-access.yml
- group: start
  href: https://artifacts.apis.io/paypal/sandbox/paypal-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paypal-sandbox.yml
- group: design
  href: https://artifacts.apis.io/paypal/conventions/paypal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paypal-conventions.yml
- group: operate
  href: https://artifacts.apis.io/paypal/changelog/paypal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paypal-changelog.yml
- group: design
  href: https://artifacts.apis.io/paypal/components/paypal-components.yml
  title: ''
  type: Components
  url: components/paypal-components.yml
- group: design
  href: https://artifacts.apis.io/paypal/data-model/paypal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paypal-data-model.yml
- group: build
  href: https://artifacts.apis.io/paypal/errors/paypal-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/paypal-decline-codes.yml
- group: auth
  href: https://artifacts.apis.io/paypal/security/paypal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paypal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paypal/security/paypal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paypal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paypal/security/paypal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paypal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paypal/authentication/paypal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paypal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paypal/scopes/paypal-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paypal-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paypal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paypal
- group: company
  title: ''
  type: Website
  url: https://www.paypal.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.paypal.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.paypal.com/api/rest/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.paypal.com/api/rest/authentication/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.paypal-status.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paypal.com/us/business/paypal-business-fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paypal.com/us/legalhub/useragreement-full
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paypal.com/us/legalhub/privacy-full
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.paypal.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://newsroom.paypal-corp.com/news
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/paypal/paypal-rest-api-specifications/blob/90e8041ffe02d80c452d2b476bedd59a8d219bdc/.spectral.yaml
created: '2024-04-14'
description: PayPal is a global online payment system that lets individuals and businesses send and receive money electronically. PayPal exposes a broad surface of REST APIs covering payments, orders, subscriptions, invoicing, payouts, disputes, payment tokens, shipping tracking, transaction reporting, partner referrals, payment experience, and webhook notifications.
examples:
- key_count: 6
  name: PayPal Authorizationscapture Example
  slug: paypal-authorizationscapture-example
- key_count: 6
  name: PayPal Authorizationsreauthorize Example
  slug: paypal-authorizationsreauthorize-example
- key_count: 6
  name: PayPal Capturesrefund Example
  slug: paypal-capturesrefund-example
- key_count: 6
  name: PayPal Customerpayment Tokensget Example
  slug: paypal-customerpayment-tokensget-example
- key_count: 6
  name: PayPal Disputesaccept Offer Example
  slug: paypal-disputesaccept-offer-example
- key_count: 6
  name: PayPal Disputesadjudicate Example
  slug: paypal-disputesadjudicate-example
- key_count: 6
  name: PayPal Disputesdeny Offer Example
  slug: paypal-disputesdeny-offer-example
- key_count: 6
  name: PayPal Disputesescalate Example
  slug: paypal-disputesescalate-example
- key_count: 6
  name: PayPal Disputesmake Offer Example
  slug: paypal-disputesmake-offer-example
- key_count: 6
  name: PayPal Disputesrequire Evidence Example
  slug: paypal-disputesrequire-evidence-example
- key_count: 6
  name: PayPal Ordersconfirm Example
  slug: paypal-ordersconfirm-example
- key_count: 6
  name: PayPal Orderscreate Example
  slug: paypal-orderscreate-example
- key_count: 6
  name: PayPal Orderstrackerspatch Example
  slug: paypal-orderstrackerspatch-example
- key_count: 6
  name: PayPal Partner Referralsread Example
  slug: paypal-partner-referralsread-example
- key_count: 6
  name: PayPal Payment Tokenscreate Example
  slug: paypal-payment-tokenscreate-example
- key_count: 6
  name: PayPal Payoutspost Example
  slug: paypal-payoutspost-example
- key_count: 6
  name: PayPal Planscreate Example
  slug: paypal-planscreate-example
- key_count: 6
  name: PayPal Plansupdate Pricing Schemes Example
  slug: paypal-plansupdate-pricing-schemes-example
- key_count: 6
  name: PayPal Productscreate Example
  slug: paypal-productscreate-example
- key_count: 6
  name: PayPal Productspatch Example
  slug: paypal-productspatch-example
- key_count: 6
  name: PayPal Setup Tokenscreate Example
  slug: paypal-setup-tokenscreate-example
- key_count: 6
  name: PayPal Simulate Eventpost Example
  slug: paypal-simulate-eventpost-example
- key_count: 6
  name: PayPal Subscriptionsactivate Example
  slug: paypal-subscriptionsactivate-example
- key_count: 6
  name: PayPal Subscriptionscancel Example
  slug: paypal-subscriptionscancel-example
- key_count: 6
  name: PayPal Subscriptionscapture Example
  slug: paypal-subscriptionscapture-example
- key_count: 6
  name: PayPal Subscriptionscreate Example
  slug: paypal-subscriptionscreate-example
- key_count: 6
  name: PayPal Subscriptionsrevise Example
  slug: paypal-subscriptionsrevise-example
- key_count: 6
  name: PayPal Subscriptionssuspend Example
  slug: paypal-subscriptionssuspend-example
- key_count: 6
  name: PayPal Verify Webhook Signaturepost Example
  slug: paypal-verify-webhook-signaturepost-example
- key_count: 6
  name: PayPal Web Profilepartial Update Example
  slug: paypal-web-profilepartial-update-example
- key_count: 6
  name: PayPal Webhookspost Example
  slug: paypal-webhookspost-example
features:
- 'PayPal Checkout: 3.49% + $0.49 per transaction'
- 'Standard Credit/Debit Card: 2.99% + $0.49'
- 'QR Code Transactions: 2.29% + $0.09'
- 'POS Card Present: 2.29% + $0.09'
- 'POS Manual Entry: 3.49% + $0.09'
- 'Invoicing ACH: 1% (capped $10)'
- 'International transactions: +1.50% surcharge'
- 200+ markets, 25 currencies
- REST API at api-m.paypal.com
- OAuth 2.0 client credentials
- Sandbox at 20 req/min for testing
- Webhooks for payment events (signed)
- Smart Payment Buttons (JS SDK)
- Hosted Card Fields and Advanced Credit/Debit Card
- Subscriptions and Recurring Billing
- Buyer and Seller Protection programs
finops:
- has_sources: true
  method: derived
  name: PayPal Finops
  primary_unit: transaction
  service_category: ''
  slug: paypal-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paypal.png
json_schemas:
- name: Accepted Response
  property_count: 1
  slug: paypal-202-response
- name: 3ds_result
  property_count: 0
  slug: paypal-3ds-result
- name: '400'
  property_count: 1
  slug: paypal-400
- name: '401'
  property_count: 1
  slug: paypal-401
- name: '403'
  property_count: 1
  slug: paypal-403
- name: '404'
  property_count: 1
  slug: paypal-404
- name: '409'
  property_count: 1
  slug: paypal-409
- name: '422'
  property_count: 1
  slug: paypal-422
- name: Accept Claim Response Options
  property_count: 1
  slug: paypal-accept-claim-response-options
- name: Accept Claim Type
  property_count: 0
  slug: paypal-accept-claim-type
- name: Accept Offer Request
  property_count: 1
  slug: paypal-accept-offer
- name: account_id-2
  property_count: 0
  slug: paypal-account-id-2
- name: PayPal Account Identifier
  property_count: 0
  slug: paypal-account-id
- name: Account
  property_count: 2
  slug: paypal-account
- name: ACH Debit Response
  property_count: 1
  slug: paypal-ach-debit-response-2
- name: ach_debit_response
  property_count: 0
  slug: paypal-ach-debit-response
- name: ach_debit_verification_status
  property_count: 0
  slug: paypal-ach-debit-verification-status
- name: Acknowledge Return Item Response Options
  property_count: 1
  slug: paypal-acknowledge-return-item-response-options
- name: Allowed Acknowledgement Type
  property_count: 0
  slug: paypal-acknowledgement-type
- name: Evidence Extensions
  property_count: 3
  slug: paypal-action-info
- name: ActivateMerchantResponse
  property_count: 1
  slug: paypal-activate-merchant-response
- name: Transaction Date and Time Stamps
  property_count: 2
  slug: paypal-activity-timestamps
- name: address_entity
  property_count: 0
  slug: paypal-address-entity
- name: Portable Postal Address (Medium-Grained)
  property_count: 10
  slug: paypal-address-portable-2
- name: Portable Postal Address (Medium-Grained)
  property_count: 10
  slug: paypal-address-portable
- name: Simple Postal Address (Coarse-Grained)
  property_count: 6
  slug: paypal-address
- name: Settle Request
  property_count: 1
  slug: paypal-adjudicate
- name: adjudication_reason
  property_count: 0
  slug: paypal-adjudication-reason
- name: Adjudication
  property_count: 4
  slug: paypal-adjudication
- name: adjudication_type
  property_count: 0
  slug: paypal-adjudication-type
- name: Aggregated Discount
  property_count: 2
  slug: paypal-aggregated-discount
- name: Agreed Refund Details
  property_count: 2
  slug: paypal-agreed-refund-details
- name: AlertInput
  property_count: 5
  slug: paypal-alert-input
- name: AlertList
  property_count: 2
  slug: paypal-alert-list
- name: Alert
  property_count: 10
  slug: paypal-alert
- name: AlertUpdateInput
  property_count: 4
  slug: paypal-alert-update-input
- name: Allowed Response Options
  property_count: 3
  slug: paypal-allowed-response-options
- name: Alternate Notification Method
  property_count: 1
  slug: paypal-alternate-notification-method
- name: altpay_recurring_attributes_request
  property_count: 0
  slug: paypal-altpay-recurring-attributes-request
- name: altpay_recurring_attributes
  property_count: 0
  slug: paypal-altpay-recurring-attributes
- name: Amount Breakdown
  property_count: 7
  slug: paypal-amount-breakdown
- name: Amount Range
  property_count: 2
  slug: paypal-amount-range
- name: Invoice Amount Summary
  property_count: 3
  slug: paypal-amount-summary-detail
- name: Amount with Breakdown
  property_count: 6
  slug: paypal-amount-with-breakdown
- name: apple_pay_attributes
  property_count: 0
  slug: paypal-apple-pay-attributes
- name: Apple Pay Card
  property_count: 0
  slug: paypal-apple-pay-card
- name: Decrypted Apple Pay Token data.
  property_count: 5
  slug: paypal-apple-pay-decrypted-token-data
- name: Decrypted Apple Pay Payment details data.
  property_count: 4
  slug: paypal-apple-pay-payment-data
- name: Apple Pay Response
  property_count: 1
  slug: paypal-apple-pay-payment-token-response
- name: ApplePay payment request object
  property_count: 8
  slug: paypal-apple-pay-request
- name: Application Context
  property_count: 7
  slug: paypal-application-context
- name: Auction Information
  property_count: 4
  slug: paypal-auction-info
- name: authentication_flow
  property_count: 0
  slug: paypal-authentication-flow
- name: Authentication Response
  property_count: 2
  slug: paypal-authentication-response
- name: Authorization
  property_count: 2
  slug: paypal-authorization-2
- name: Authorization
  property_count: 8
  slug: paypal-authorization
- name: Auhorization Status Details
  property_count: 1
  slug: paypal-authorization-status-details
- name: Authorization Status
  property_count: 2
  slug: paypal-authorization-status
- name: Authorization with Additional Data
  property_count: 1
  slug: paypal-authorization-with-additional-data
- name: authorizations.reauthorize-400
  property_count: 1
  slug: paypal-authorizationsreauthorize-400
- name: authorizations.reauthorize-422
  property_count: 1
  slug: paypal-authorizationsreauthorize-422
- name: authorizations.void-422
  property_count: 1
  slug: paypal-authorizationsvoid-422
- name: Balance Information
  property_count: 5
  slug: paypal-balance-detail
- name: Balance Net Activity Summary
  property_count: 4
  slug: paypal-balance-net-summary
- name: Balances Response
  property_count: 4
  slug: paypal-balances-response
- name: Bancontact payment object
  property_count: 4
  slug: paypal-bancontact-request
- name: Bancontact payment object
  property_count: 6
  slug: paypal-bancontact
- name: Bank Response
  property_count: 1
  slug: paypal-bank-response
- name: Bank Account
  property_count: 7
  slug: paypal-bank
- name: Batch status
  property_count: 0
  slug: paypal-batch-enum
- name: Batch Tracker Collection
  property_count: 3
  slug: paypal-batch-tracker-collection
- name: Beneficial_owners
  property_count: 2
  slug: paypal-beneficial-owners
- name: BIC
  property_count: 0
  slug: paypal-bic
- name: billing_agreement_id
  property_count: 0
  slug: paypal-billing-agreement-id
- name: Billing Agreement
  property_count: 5
  slug: paypal-billing-agreement
- name: Billing Cycle Override
  property_count: 3
  slug: paypal-billing-cycle-override
- name: Billing Cycle
  property_count: 5
  slug: paypal-billing-cycle
- name: Billing Disputes Properties
  property_count: 5
  slug: paypal-billing-disputes-properties
- name: BillingEntityCreateRequest
  property_count: 9
  slug: paypal-billing-entity-create-request
- name: BillingEntityListResponse
  property_count: 0
  slug: paypal-billing-entity-list-response
- name: BillingEntityResponse
  property_count: 14
  slug: paypal-billing-entity-response
- name: BillingEntityUpdateRequest
  property_count: 9
  slug: paypal-billing-entity-update-request
- name: Billing Experience Preference
  property_count: 2
  slug: paypal-billing-experience-preference
- name: Billing Information
  property_count: 4
  slug: paypal-billing-info
- name: Bin Details
  property_count: 4
  slug: paypal-bin-details
- name: Birth details
  property_count: 1
  slug: paypal-birth-details
- name: BLIK Experience Context
  property_count: 2
  slug: paypal-blik-experience-context
- name: BLIK one-click payment object
  property_count: 1
  slug: paypal-blik-one-click-response
- name: BLIK one-click payment object
  property_count: 4
  slug: paypal-blik-one-click
- name: BLIK payment object
  property_count: 6
  slug: paypal-blik-request
- name: BLIK payment object
  property_count: 4
  slug: paypal-blik
- name: BLIK level_0 payment object
  property_count: 1
  slug: paypal-blik-seamless
- name: Business_address_detail
  property_count: 3
  slug: paypal-business-address-detail
- name: Business address type
  property_count: 0
  slug: paypal-business-address-type
- name: Business_beneficial_owner
  property_count: 1
  slug: paypal-business-beneficial-owner
- name: Business document
  property_count: 1
  slug: paypal-business-document
- name: Document type
  property_count: 0
  slug: paypal-business-document-type
- name: Business_entity
  property_count: 6
  slug: paypal-business-entity
- name: Business_incorporation
  property_count: 3
  slug: paypal-business-incorporation
- name: Business industry
  property_count: 3
  slug: paypal-business-industry
- name: Business name
  property_count: 2
  slug: paypal-business-name-detail
- name: Business Name
  property_count: 1
  slug: paypal-business-name
- name: The business name type.
  property_count: 0
  slug: paypal-business-name-type
- name: Phone details
  property_count: 5
  slug: paypal-business-phone-detail
- name: Phone type
  property_count: 0
  slug: paypal-business-phone-type
- name: business
  property_count: 9
  slug: paypal-business
- name: The business sub type.
  property_count: 0
  slug: paypal-business-sub-type
- name: Business type information
  property_count: 2
  slug: paypal-business-type-info
- name: Business type
  property_count: 0
  slug: paypal-business-type
- name: buyer_escalation_reason
  property_count: 0
  slug: paypal-buyer-escalation-reason
- name: Customer
  property_count: 1
  slug: paypal-buyer
- name: Canceled Recurring Billing
  property_count: 2
  slug: paypal-canceled-recurring-billing
- name: Cancellation Details
  property_count: 4
  slug: paypal-cancellation-details
- name: Capability
  property_count: 0
  slug: paypal-capabilities
- name: Capture
  property_count: 2
  slug: paypal-capture-2
- name: Capture Request
  property_count: 6
  slug: paypal-capture-request
- name: Capture
  property_count: 11
  slug: paypal-capture
- name: Capture Status Details
  property_count: 1
  slug: paypal-capture-status-details
- name: Capture Status
  property_count: 2
  slug: paypal-capture-status
- name: captures.refund-400
  property_count: 1
  slug: paypal-capturesrefund-400
- name: captures.refund-422
  property_count: 1
  slug: paypal-capturesrefund-422
- name: Card Attributes Response
  property_count: 1
  slug: paypal-card-attributes-response
- name: Card Attributes
  property_count: 2
  slug: paypal-card-attributes
- name: Card Brand
  property_count: 0
  slug: paypal-card-brand
- name: Card Experience Context
  property_count: 2
  slug: paypal-card-experience-context
- name: Response of Card from Request
  property_count: 2
  slug: paypal-card-from-request
- name: Card Request
  property_count: 4
  slug: paypal-card-request
- name: Card Response
  property_count: 4
  slug: paypal-card-response
- name: Card Response with billing address and name
  property_count: 4
  slug: paypal-card-response-with-billing-address
- name: Card
  property_count: 8
  slug: paypal-card
- name: Card Stored Credential
  property_count: 4
  slug: paypal-card-stored-credential
- name: Card Supplementary Data
  property_count: 2
  slug: paypal-card-supplementary-data
- name: Card Type
  property_count: 0
  slug: paypal-card-type
- name: Card Verification Details
  property_count: 5
  slug: paypal-card-verification-details
- name: Card Verification Method
  property_count: 0
  slug: paypal-card-verification-method
- name: Card Verification Status
  property_count: 0
  slug: paypal-card-verification-status
- name: Carrier
  property_count: 0
  slug: paypal-carrier
- name: Cart Information
  property_count: 3
  slug: paypal-cart-info
- name: Checkout Option
  property_count: 2
  slug: paypal-checkout-option
- name: Checkout Payment Intent
  property_count: 0
  slug: paypal-checkout-payment-intent
- name: CLASSIC API integration
  property_count: 0
  slug: paypal-classic-api-integration
- name: cobranded card object
  property_count: 3
  slug: paypal-cobranded-card
- name: Contact Details
  property_count: 3
  slug: paypal-communication-details
- name: Conditional Rule
  property_count: 10
  slug: paypal-conditional-rule
- name: Conditional Rules
  property_count: 2
  slug: paypal-conditional-rules
- name: Configuration
  property_count: 1
  slug: paypal-configuration
- name: Confirm Order Request
  property_count: 3
  slug: paypal-confirm-order-request
- name: Contact Information
  property_count: 2
  slug: paypal-contact-name-address
- name: country_code-2
  property_count: 0
  slug: paypal-country-code-2
- name: country_code
  property_count: 0
  slug: paypal-country-code
- name: Requested country, transfer method and currency
  property_count: 2
  slug: paypal-country-transfer-method-currency-selection
- name: Create Payout Request
  property_count: 2
  slug: paypal-create-payout-request
- name: Create Referral Data Response
  property_count: 1
  slug: paypal-create-referral-data-response
- name: Credit Not Processed
  property_count: 6
  slug: paypal-credit-not-processed
- name: CreditNoteCreateRequest
  property_count: 6
  slug: paypal-credit-note-create-request
- name: CreditNoteWithId
  property_count: 22
  slug: paypal-credit-note-with-id
- name: cryptocurrency_quantity
  property_count: 0
  slug: paypal-cryptocurrency-quantity
- name: Cryptocurrency
  property_count: 2
  slug: paypal-cryptocurrency
- name: cryptocurrency_symbol
  property_count: 0
  slug: paypal-cryptocurrency-symbol
- name: currency_code-2
  property_count: 0
  slug: paypal-currency-code-2
- name: currency_code
  property_count: 0
  slug: paypal-currency-code
- name: Currency Range
  property_count: 2
  slug: paypal-currency-range
- name: Currency
  property_count: 2
  slug: paypal-currency
- name: Custom Amount
  property_count: 2
  slug: paypal-custom-amount
- name: CustomerCreateRequest
  property_count: 9
  slug: paypal-customer-create-request
- name: CustomerPastUsage
  property_count: 2
  slug: paypal-customer-past-usage
- name: Customer information based on PayPal's system of record
  property_count: 3
  slug: paypal-customer
- name: CustomerUpdateRequest
  property_count: 8
  slug: paypal-customer-update-request
- name: CustomerUsage
  property_count: 7
  slug: paypal-customer-usage
- name: Vault of a customer
  property_count: 5
  slug: paypal-customer-vault-payment-tokens-response
- name: Billing Cycle Execution Details
  property_count: 6
  slug: paypal-cycle-execution
- name: Daily Summary
  property_count: 2
  slug: paypal-daily-summary
- name: date_no_time
  property_count: 0
  slug: paypal-date-no-time
- name: Date Range
  property_count: 2
  slug: paypal-date-range
- name: Date and Time Range
  property_count: 2
  slug: paypal-date-time-range
- name: date_time
  property_count: 0
  slug: paypal-date-time
- name: date_year_month
  property_count: 0
  slug: paypal-date-year-month
- name: Deny Offer Request
  property_count: 1
  slug: paypal-deny-offer
- name: dependent_process
  property_count: 0
  slug: paypal-dependent-process
- name: Invoice_Detail
  property_count: 6
  slug: paypal-detail
- name: Disbursement Mode
  property_count: 0
  slug: paypal-disbursement-mode
- name: Discount
  property_count: 2
  slug: paypal-discount
- name: dispute_channel
  property_count: 0
  slug: paypal-dispute-channel
- name: Dispute Summary Information
  property_count: 13
  slug: paypal-dispute-info
- name: dispute_lifecycle_stage
  property_count: 0
  slug: paypal-dispute-lifecycle-stage
- name: Dispute Outcome
  property_count: 3
  slug: paypal-dispute-outcome
- name: Dispute Reason
  property_count: 0
  slug: paypal-dispute-reason
- name: Dispute Details
  property_count: 26
  slug: paypal-dispute
- name: Dispute Search Response
  property_count: 2
  slug: paypal-dispute-search
- name: Dispute State
  property_count: 0
  slug: paypal-dispute-state
- name: Document
  property_count: 2
  slug: paypal-document
- name: Duplicate Transaction
  property_count: 2
  slug: paypal-duplicate-transaction
- name: eci_flag
  property_count: 0
  slug: paypal-eci-flag
- name: email_address
  property_count: 0
  slug: paypal-email-address
- name: email
  property_count: 0
  slug: paypal-email
- name: enrolled
  property_count: 0
  slug: paypal-enrolled
- name: EntitlementRequest
  property_count: 2
  slug: paypal-entitlement-request
- name: An eps payment object
  property_count: 3
  slug: paypal-eps-request
- name: An eps payment object
  property_count: 3
  slug: paypal-eps
- name: Bad Request Error
  property_count: 5
  slug: paypal-error-400
- name: Unauthorized Error
  property_count: 5
  slug: paypal-error-401
- name: Not Authorized Error
  property_count: 5
  slug: paypal-error-403
- name: Not found Error
  property_count: 5
  slug: paypal-error-404
- name: Resource Conflict Error
  property_count: 5
  slug: paypal-error-409
- name: Unsupported Media Type Error
  property_count: 5
  slug: paypal-error-415
- name: Unprocessable Entity Error
  property_count: 5
  slug: paypal-error-422
- name: Internal Server Error
  property_count: 4
  slug: paypal-error-500
- name: Service Unavailable Error
  property_count: 4
  slug: paypal-error-503
- name: error_default
  property_count: 0
  slug: paypal-error-default
- name: Error Details
  property_count: 5
  slug: paypal-error-details-2
- name: Error Details
  property_count: 5
  slug: paypal-error-details
- name: Link Description
  property_count: 3
  slug: paypal-error-link-description
- name: error_location
  property_count: 0
  slug: paypal-error-location
- name: Error
  property_count: 6
  slug: paypal-error
- name: Escalate Claim Request
  property_count: 2
  slug: paypal-escalate
- name: Event List
  property_count: 3
  slug: paypal-event-list
- name: EventRequest
  property_count: 5
  slug: paypal-event-request
- name: Event Resend
  property_count: 1
  slug: paypal-event-resend
- name: EventResponse
  property_count: 7
  slug: paypal-event-response
- name: Event
  property_count: 9
  slug: paypal-event
- name: Event Type List
  property_count: 1
  slug: paypal-event-type-list
- name: Event Type
  property_count: 4
  slug: paypal-event-type
- name: Event Version
  property_count: 0
  slug: paypal-event-version
- name: Event List
  property_count: 3
  slug: paypal-eventlist
- name: EventsAcceptedWithResults
  property_count: 2
  slug: paypal-events-accepted-with-results
- name: Event Type List
  property_count: 1
  slug: paypal-eventtypelist
- name: Evidence Information
  property_count: 2
  slug: paypal-evidence-info
- name: Evidence
  property_count: 10
  slug: paypal-evidence
- name: Exchange Rate
  property_count: 3
  slug: paypal-exchange-rate
- name: exemption_details
  property_count: 0
  slug: paypal-exemption-details
- name: Experience Context
  property_count: 5
  slug: paypal-experience-context-base
- name: Experience Context
  property_count: 6
  slug: paypal-experience-context
- name: Extensions
  property_count: 8
  slug: paypal-extensions
- name: Failed Payment Details
  property_count: 4
  slug: paypal-failed-payment-details
- name: FeatureRequest
  property_count: 4
  slug: paypal-feature-request
- name: FeatureResponse
  property_count: 5
  slug: paypal-feature-response
- name: FeatureUpdateRequest
  property_count: 3
  slug: paypal-feature-update-request
- name: Fee Policy
  property_count: 0
  slug: paypal-fee-policy
- name: File Reference
  property_count: 5
  slug: paypal-file-reference
- name: Financial instrument.
  property_count: 1
  slug: paypal-financial-instruments
- name: Find Eligible Payment Methods Request
  property_count: 3
  slug: paypal-find-eligible-methods-request
- name: paypal_response
  property_count: 2
  slug: paypal-find-eligible-methods-response
- name: Billing Cycle Frequency
  property_count: 2
  slug: paypal-frequency
- name: full_name
  property_count: 0
  slug: paypal-full-name
- name: Funding source
  property_count: 0
  slug: paypal-funding-source
- name: A giropay payment object
  property_count: 3
  slug: paypal-giropay-request
- name: A giropay payment object
  property_count: 3
  slug: paypal-giropay
- name: google_pay_request
  property_count: 0
  slug: paypal-google-pay-request
- name: GrossRevenues
  property_count: 1
  slug: paypal-gross-revenues
- name: iban_last_chars
  property_count: 0
  slug: paypal-iban-last-chars
- name: The iDEAL payment object
  property_count: 5
  slug: paypal-ideal-request
- name: The iDEAL payment object
  property_count: 5
  slug: paypal-ideal
- name: Bank Account Identifier
  property_count: 2
  slug: paypal-identifier
- name: Incentive Details
  property_count: 4
  slug: paypal-incentive-detail
- name: Incentive Information
  property_count: 1
  slug: paypal-incentive-info
- name: Incorrect Transaction Amount
  property_count: 3
  slug: paypal-incorrect-transaction-amount
- name: Individual_beneficial_owner
  property_count: 1
  slug: paypal-individual-beneficial-owner
- name: Individual_owner
  property_count: 1
  slug: paypal-individual-owner
- name: Individual owner role type
  property_count: 0
  slug: paypal-individual-owner-type
- name: instrument_id
  property_count: 0
  slug: paypal-instrument-id
- name: Integration Details
  property_count: 2
  slug: paypal-integration-details
- name: invoice_auto_reminder_config_setup
  property_count: 1
  slug: paypal-invoice-auto-reminder-config-setup
- name: Invoice Creation Flow
  property_count: 0
  slug: paypal-invoice-creation-flow
- name: Invoice Detail
  property_count: 4
  slug: paypal-invoice-detail
- name: Invoice Number
  property_count: 1
  slug: paypal-invoice-number
- name: Invoice Payment Term
  property_count: 1
  slug: paypal-invoice-payment-term
- name: invoice_reminder_configuration
  property_count: 8
  slug: paypal-invoice-reminder-configuration
- name: invoice_reminder_configurations
  property_count: 2
  slug: paypal-invoice-reminder-configurations
- name: Invoice
  property_count: 15
  slug: paypal-invoice
- name: Invoice Status
  property_count: 0
  slug: paypal-invoice-status
- name: Invoicer Information
  property_count: 6
  slug: paypal-invoicer-info
- name: Invoices
  property_count: 4
  slug: paypal-invoices
- name: invoices.cancel-400
  property_count: 1
  slug: paypal-invoicescancel-400
- name: invoices.cancel-422
  property_count: 1
  slug: paypal-invoicescancel-422
- name: invoices.create-400
  property_count: 1
  slug: paypal-invoicescreate-400
- name: invoices.generate-qr-code-400
  property_count: 1
  slug: paypal-invoicesgenerate-qr-code-400
- name: invoices.payments-400
  property_count: 1
  slug: paypal-invoicespayments-400
- name: invoices.payments-422
  property_count: 1
  slug: paypal-invoicespayments-422
- name: invoices.payments-delete-422
  property_count: 1
  slug: paypal-invoicespayments-delete-422
- name: invoices.refunds-400
  property_count: 1
  slug: paypal-invoicesrefunds-400
- name: invoices.refunds-422
  property_count: 1
  slug: paypal-invoicesrefunds-422
- name: invoices.remind-400
  property_count: 1
  slug: paypal-invoicesremind-400
- name: invoices.remind-422
  property_count: 1
  slug: paypal-invoicesremind-422
- name: invoices.search-invoices-400
  property_count: 1
  slug: paypal-invoicessearch-invoices-400
- name: invoices.update-400
  property_count: 1
  slug: paypal-invoicesupdate-400
- name: IP Address
  property_count: 0
  slug: paypal-ip-address
- name: item_agreed_refund_details
  property_count: 0
  slug: paypal-item-agreed-refund-details
- name: item_booking_details
  property_count: 0
  slug: paypal-item-booking-details
- name: item_cancellation_details
  property_count: 0
  slug: paypal-item-cancellation-details
- name: Item Details
  property_count: 19
  slug: paypal-item-detail
- name: Tax Amount
  property_count: 1
  slug: paypal-item-detail-tax-amount
- name: item_digital_download_details
  property_count: 0
  slug: paypal-item-digital-download-details
- name: Item Information
  property_count: 15
  slug: paypal-item-info
- name: item_product_details
  property_count: 0
  slug: paypal-item-product-details
- name: Item
  property_count: 7
  slug: paypal-item
- name: item_service_details
  property_count: 0
  slug: paypal-item-service-details
- name: Item Type
  property_count: 0
  slug: paypal-item-type
- name: language
  property_count: 0
  slug: paypal-language
- name: Last Payment Details
  property_count: 2
  slug: paypal-last-payment-details
- name: Legal Consent
  property_count: 2
  slug: paypal-legal-consent
- name: Level 2 Card Processing Data
  property_count: 2
  slug: paypal-level-2-card-processing-data
- name: Level 3 Card Processing Data
  property_count: 6
  slug: paypal-level-3-card-processing-data
- name: liability_shift
  property_count: 0
  slug: paypal-liability-shift
- name: LifetimeUsage
  property_count: 7
  slug: paypal-lifetime-usage
- name: Lineitem
  property_count: 4
  slug: paypal-line-item
- name: Link Description
  property_count: 3
  slug: paypal-link-description-2
- name: Link Description
  property_count: 3
  slug: paypal-link-description
- name: List Payment Resource Resources.
  property_count: 4
  slug: paypal-list-payment-resource-response
- name: Make Offer Response Options
  property_count: 1
  slug: paypal-make-offer-response-options
- name: Make Offer Request
  property_count: 5
  slug: paypal-make-offer
- name: Mandate
  property_count: 1
  slug: paypal-mandate
- name: Merchandise Dispute Properties
  property_count: 5
  slug: paypal-merchandize-dispute-properties
- name: Merchant Contacted Method
  property_count: 0
  slug: paypal-merchant-contacted-mode
- name: Merchant Contacted Outcome
  property_count: 0
  slug: paypal-merchant-contacted-outcome
- name: merchant_partner_customer_id
  property_count: 0
  slug: paypal-merchant-partner-customer-id
- name: Message
  property_count: 4
  slug: paypal-message
- name: Metadata
  property_count: 8
  slug: paypal-metadata
- name: MetricRequest
  property_count: 7
  slug: paypal-metric-request
- name: MetricResponse
  property_count: 10
  slug: paypal-metric-response
- name: MetricUpdateRequest
  property_count: 7
  slug: paypal-metric-update-request
- name: Money
  property_count: 2
  slug: paypal-money-2
- name: money_movement_reason
  property_count: 0
  slug: paypal-money-movement-reason
- name: Money movement
  property_count: 6
  slug: paypal-money-movement
- name: Money
  property_count: 2
  slug: paypal-money
- name: Search recurring invoices series - response object.
  property_count: 2
  slug: paypal-multiple-recurring-series
- name: MyBank payment object
  property_count: 3
  slug: paypal-mybank-request
- name: MyBank payment object
  property_count: 4
  slug: paypal-mybank
- name: Name
  property_count: 6
  slug: paypal-name-2
- name: Name
  property_count: 7
  slug: paypal-name
- name: Net Amount Breakdown Item
  property_count: 3
  slug: paypal-net-amount-breakdown-item
- name: Network Token
  property_count: 5
  slug: paypal-network-token-request
- name: Network Transaction Reference
  property_count: 4
  slug: paypal-network-transaction-reference
- name: Notification
  property_count: 5
  slug: paypal-notification
- name: Offer History
  property_count: 7
  slug: paypal-offer-history
- name: Offer
  property_count: 4
  slug: paypal-offer
- name: Offer Type
  property_count: 0
  slug: paypal-offer-type
- name: Role type
  property_count: 0
  slug: paypal-office-bearer-role
- name: Office Bearers
  property_count: 1
  slug: paypal-office-bearer
- name: Operation
  property_count: 3
  slug: paypal-operation
- name: Application Context
  property_count: 9
  slug: paypal-order-application-context
- name: Authorize Request
  property_count: 1
  slug: paypal-order-authorize-request
- name: Order
  property_count: 8
  slug: paypal-order-authorize-response
- name: Order Capture Request
  property_count: 1
  slug: paypal-order-capture-request
- name: Confirm Application Context
  property_count: 5
  slug: paypal-order-confirm-application-context
- name: Order Request
  property_count: 5
  slug: paypal-order-request
- name: Order
  property_count: 8
  slug: paypal-order
- name: Order Status
  property_count: 0
  slug: paypal-order-status
- name: Order Tracker Request.
  property_count: 3
  slug: paypal-order-tracker-request
- name: OrderUpdateCallbackRequest
  property_count: 4
  slug: paypal-order-update-callback-request
- name: OrderUpdateCallbackResponse
  property_count: 2
  slug: paypal-order-update-callback-response
- name: orders.authorize-400
  property_count: 1
  slug: paypal-ordersauthorize-400
- name: orders.authorize-403
  property_count: 1
  slug: paypal-ordersauthorize-403
- name: orders.authorize-422
  property_count: 1
  slug: paypal-ordersauthorize-422
- name: orders.capture-400
  property_count: 1
  slug: paypal-orderscapture-400
- name: orders.capture-403
  property_count: 1
  slug: paypal-orderscapture-403
- name: orders.capture-422
  property_count: 1
  slug: paypal-orderscapture-422
- name: orders.confirm-400
  property_count: 1
  slug: paypal-ordersconfirm-400
- name: orders.confirm-422
  property_count: 1
  slug: paypal-ordersconfirm-422
- name: orders.patch-400
  property_count: 1
  slug: paypal-orderspatch-400
- name: orders.patch-422
  property_count: 1
  slug: paypal-orderspatch-422
- name: orders.track.create-400
  property_count: 1
  slug: paypal-orderstrackcreate-400
- name: orders.track.create-403
  property_count: 1
  slug: paypal-orderstrackcreate-403
- name: orders.track.create-422
  property_count: 1
  slug: paypal-orderstrackcreate-422
- name: orders.trackers.patch-400
  property_count: 1
  slug: paypal-orderstrackerspatch-400
- name: orders.trackers.patch-403
  property_count: 1
  slug: paypal-orderstrackerspatch-403
- name: orders.trackers.patch-404
  property_count: 1
  slug: paypal-orderstrackerspatch-404
- name: orders.trackers.patch-422
  property_count: 1
  slug: paypal-orderstrackerspatch-422
- name: ordinal
  property_count: 0
  slug: paypal-ordinal
- name: OverdueBalances
  property_count: 1
  slug: paypal-overdue-balances
- name: P24 payment object
  property_count: 4
  slug: paypal-p24-request
- name: P24 payment object
  property_count: 6
  slug: paypal-p24
- name: PaginationMetadata
  property_count: 3
  slug: paypal-pagination-metadata
- name: pares_status
  property_count: 0
  slug: paypal-pares-status
- name: Partial Payment
  property_count: 2
  slug: paypal-partial-payment
- name: Partner Configuration Override
  property_count: 5
  slug: paypal-partner-config-override
- name: Patch Request
  property_count: 0
  slug: paypal-patch-request
- name: Patch
  property_count: 4
  slug: paypal-patch
- name: Merchant Base
  property_count: 2
  slug: paypal-payee-base
- name: payee_payment_method_preference
  property_count: 0
  slug: paypal-payee-payment-method-preference
- name: Payee
  property_count: 0
  slug: paypal-payee
- name: Payer Base
  property_count: 2
  slug: paypal-payer-base
- name: Payer Information
  property_count: 8
  slug: paypal-payer-info
- name: Customer
  property_count: 5
  slug: paypal-payer
- name: Payment by Other Means
  property_count: 4
  slug: paypal-payment-by-other-means
- name: Payment Collection
  property_count: 3
  slug: paypal-payment-collection
- name: Payment Detail
  property_count: 7
  slug: paypal-payment-detail
- name: payment_initiator
  property_count: 0
  slug: paypal-payment-initiator
- name: Payment Instruction
  property_count: 1
  slug: paypal-payment-instruction-2
- name: Payment Instruction
  property_count: 4
  slug: paypal-payment-instruction
- name: Payment Method
  property_count: 3
  slug: paypal-payment-method
- name: Payment Preferences Override
  property_count: 4
  slug: paypal-payment-preferences-override
- name: Payment Preferences
  property_count: 4
  slug: paypal-payment-preferences
- name: payment_processor
  property_count: 0
  slug: paypal-payment-processor
- name: Payment Reference
  property_count: 1
  slug: paypal-payment-reference
- name: Payment Resource Detailed Response
  property_count: 12
  slug: paypal-payment-resource-detailed-response
- name: Create Payment Resource Request.
  property_count: 5
  slug: paypal-payment-resource-request
- name: Payment Source Response
  property_count: 1
  slug: paypal-payment-source-response
- name: Payment Source
  property_count: 1
  slug: paypal-payment-source
- name: Payment Term
  property_count: 1
  slug: paypal-payment-term
- name: Payment Term Type
  property_count: 0
  slug: paypal-payment-term-type
- name: Payment Token Request
  property_count: 3
  slug: paypal-payment-token-request
- name: Payment Token Response
  property_count: 4
  slug: paypal-payment-token-response
- name: Payment Token Status
  property_count: 0
  slug: paypal-payment-token-status
- name: Payment Type
  property_count: 0
  slug: paypal-payment-type
- name: Payments
  property_count: 2
  slug: paypal-payments
- name: Payout Attributes
  property_count: 3
  slug: paypal-payout-attributes
- name: Payout Batch Header
  property_count: 9
  slug: paypal-payout-batch-header
- name: Payout Item
  property_count: 11
  slug: paypal-payout-batch-items
- name: Payout Batch
  property_count: 5
  slug: paypal-payout-batch
- name: Currency conversion resource
  property_count: 3
  slug: paypal-payout-currency-conversion
- name: Payout Header
  property_count: 4
  slug: paypal-payout-header
- name: Payout Item
  property_count: 12
  slug: paypal-payout-item-2
- name: Payout Item Detail
  property_count: 8
  slug: paypal-payout-item-detail
- name: Payout Item
  property_count: 10
  slug: paypal-payout-item
- name: Create Payout Response
  property_count: 2
  slug: paypal-payout
- name: Payout Sender Batch Header
  property_count: 4
  slug: paypal-payout-sender-batch-header
- name: PayPal Wallet Attributes Response
  property_count: 2
  slug: paypal-paypal-wallet-attributes-response
- name: PayPal Wallet Attributes
  property_count: 2
  slug: paypal-paypal-wallet-attributes
- name: Customer information based on PayPal's system of record
  property_count: 0
  slug: paypal-paypal-wallet-customer
- name: PayPal Wallet Experience Context
  property_count: 8
  slug: paypal-paypal-wallet-experience-context
- name: PayPal Wallet Request
  property_count: 1
  slug: paypal-paypal-wallet-request
- name: PayPal Wallet Response
  property_count: 10
  slug: paypal-paypal-wallet-response
- name: PayPal Wallet
  property_count: 10
  slug: paypal-paypal-wallet
- name: Saved PayPal Wallet Payment Source Response
  property_count: 2
  slug: paypal-paypal-wallet-vault-response
- name: percentage
  property_count: 0
  slug: paypal-percentage
- name: Person address detail
  property_count: 3
  slug: paypal-person-address-detail
- name: Person address type
  property_count: 0
  slug: paypal-person-address-type
- name: Person document
  property_count: 1
  slug: paypal-person-document
- name: Document type
  property_count: 0
  slug: paypal-person-document-type
- name: Person name
  property_count: 1
  slug: paypal-person-name
- name: Person name type
  property_count: 0
  slug: paypal-person-name-type
- name: Phone details
  property_count: 6
  slug: paypal-person-phone-detail
- name: Person
  property_count: 7
  slug: paypal-person
- name: Phone
  property_count: 1
  slug: paypal-phone-2
- name: Phone Detail
  property_count: 1
  slug: paypal-phone-detail
- name: Phone number tag
  property_count: 0
  slug: paypal-phone-number-tag
- name: Phone
  property_count: 3
  slug: paypal-phone
- name: Phone Type
  property_count: 0
  slug: paypal-phone-type-2
- name: Phone Type
  property_count: 0
  slug: paypal-phone-type
- name: Phone With Type
  property_count: 2
  slug: paypal-phone-with-type
- name: Plan Collection
  property_count: 4
  slug: paypal-plan-collection
- name: PlanEntitlementListResponse
  property_count: 1
  slug: paypal-plan-entitlement-list-response
- name: PlanEntitlementResponse
  property_count: 4
  slug: paypal-plan-entitlement-response
- name: Plan Override
  property_count: 3
  slug: paypal-plan-override
- name: Create Plan Request
  property_count: 8
  slug: paypal-plan-request-post
- name: Plan
  property_count: 12
  slug: paypal-plan
- name: PlanUpdateRequest
  property_count: 11
  slug: paypal-plan-update-request
- name: PlanUpdateResponse
  property_count: 14
  slug: paypal-plan-update-response
- name: plans.activate-422
  property_count: 1
  slug: paypal-plansactivate-422
- name: plans.create-400
  property_count: 1
  slug: paypal-planscreate-400
- name: plans.deactivate-422
  property_count: 1
  slug: paypal-plansdeactivate-422
- name: plans.patch-400
  property_count: 1
  slug: paypal-planspatch-400
- name: plans.patch-422
  property_count: 1
  slug: paypal-planspatch-422
- name: plans.update-pricing-schemes-400
  property_count: 1
  slug: paypal-plansupdate-pricing-schemes-400
- name: plans.update-pricing-schemes-422
  property_count: 1
  slug: paypal-plansupdate-pricing-schemes-422
- name: Platform Fee
  property_count: 2
  slug: paypal-platform-fee
- name: Pricing Scheme
  property_count: 6
  slug: paypal-pricing-scheme
- name: Pricing Tier
  property_count: 3
  slug: paypal-pricing-tier
- name: Processing Instruction
  property_count: 0
  slug: paypal-processing-instruction
- name: Processor Response
  property_count: 4
  slug: paypal-processor-response
- name: Product Category
  property_count: 0
  slug: paypal-product-category
- name: Product Element
  property_count: 5
  slug: paypal-product-collection-element
- name: Product Collection
  property_count: 4
  slug: paypal-product-collection
- name: Product Details
  property_count: 7
  slug: paypal-product-details
- name: Create Product Request
  property_count: 7
  slug: paypal-product-request-post
- name: Product Details
  property_count: 10
  slug: paypal-product
- name: products.create-400
  property_count: 1
  slug: paypal-productscreate-400
- name: products.patch-400
  property_count: 1
  slug: paypal-productspatch-400
- name: products.patch-422
  property_count: 1
  slug: paypal-productspatch-422
- name: Purchase Unit Request
  property_count: 11
  slug: paypal-purchase-unit-request
- name: Purchase Unit
  property_count: 13
  slug: paypal-purchase-unit
- name: Purpose Code
  property_count: 0
  slug: paypal-purpose-code-enum
- name: Purpose
  property_count: 0
  slug: paypal-purpose-enum
- name: QR Configuration
  property_count: 3
  slug: paypal-qr-config
- name: Request Object for quoting exchange rates.
  property_count: 2
  slug: paypal-quote-exchange-rates-request
- name: Response Object for quoting exchange rates.
  property_count: 1
  slug: paypal-quote-exchange-rates-response
- name: Reauthorize Request
  property_count: 1
  slug: paypal-reauthorize-request
- name: Recipient type
  property_count: 0
  slug: paypal-recipient-enum
- name: Recipient Information
  property_count: 2
  slug: paypal-recipient-info
- name: Recipient wallet
  property_count: 0
  slug: paypal-recipient-wallet-enum
- name: Recurring Conditional Rule
  property_count: 10
  slug: paypal-recurring-conditional-rule
- name: recurring_series
  property_count: 6
  slug: paypal-recurring-series
- name: Search criteria - to search recurring invoices series.
  property_count: 3
  slug: paypal-recurring-series-search-data
- name: Referral Data Response
  property_count: 4
  slug: paypal-referral-data-response
- name: Customer Data
  property_count: 11
  slug: paypal-referral-data
- name: Refund Detail
  property_count: 5
  slug: paypal-refund-detail
- name: Refund Details
  property_count: 1
  slug: paypal-refund-details
- name: Refund Payment Reference
  property_count: 1
  slug: paypal-refund-reference
- name: Refund Request
  property_count: 5
  slug: paypal-refund-request
- name: Refund
  property_count: 9
  slug: paypal-refund
- name: Refund Status Details
  property_count: 1
  slug: paypal-refund-status-details
- name: Refund Status
  property_count: 2
  slug: paypal-refund-status
- name: Refunds
  property_count: 2
  slug: paypal-refunds
- name: Related Identifiers
  property_count: 3
  slug: paypal-related-ids
- name: Require Evidence Request
  property_count: 1
  slug: paypal-require-evidence
- name: Resource Version
  property_count: 0
  slug: paypal-resource-version
- name: REST API Integration
  property_count: 4
  slug: paypal-rest-api-integration
- name: REST Endpoint Features
  property_count: 0
  slug: paypal-rest-endpoint-features-enum
- name: Return Details
  property_count: 5
  slug: paypal-return-details
- name: Search Data
  property_count: 16
  slug: paypal-search-data
- name: Search Response
  property_count: 9
  slug: paypal-search-response
- name: Seller Protection
  property_count: 2
  slug: paypal-seller-protection
- name: Seller Receivable Breakdown
  property_count: 7
  slug: paypal-seller-receivable-breakdown
- name: Merchant
  property_count: 3
  slug: paypal-seller
- name: Sender Batch Header
  property_count: 5
  slug: paypal-sender-batch-header
- name: Service Details
  property_count: 5
  slug: paypal-service-details
- name: Setup Token
  property_count: 3
  slug: paypal-setup-token-request
- name: Minimal Setup Token
  property_count: 6
  slug: paypal-setup-token-response
- name: Carrier.
  property_count: 0
  slug: paypal-shipment-carrier
- name: Shipment Tracker.
  property_count: 14
  slug: paypal-shipment-tracker
- name: Shipment Tracking Number Type.
  property_count: 0
  slug: paypal-shipment-tracking-number-type
- name: Shipment Tracking Status.
  property_count: 0
  slug: paypal-shipment-tracking-status
- name: Shipping Cost
  property_count: 2
  slug: paypal-shipping-cost
- name: Shipping Details
  property_count: 3
  slug: paypal-shipping-detail
- name: Shipping Information
  property_count: 4
  slug: paypal-shipping-info
- name: Shipping Option
  property_count: 5
  slug: paypal-shipping-option
- name: Shipping Type
  property_count: 0
  slug: paypal-shipping-type
- name: Order Shipping Details
  property_count: 1
  slug: paypal-shipping-with-tracking-details
- name: Simulate Event
  property_count: 4
  slug: paypal-simulate-event
- name: Sofort payment object
  property_count: 3
  slug: paypal-sofort-request
- name: Sofort payment object
  property_count: 4
  slug: paypal-sofort
- name: status
  property_count: 0
  slug: paypal-status
- name: store_in_vault_instruction
  property_count: 0
  slug: paypal-store-in-vault-instruction
- name: Store Information
  property_count: 2
  slug: paypal-store-info
- name: stored_payment_source_payment_type
  property_count: 0
  slug: paypal-stored-payment-source-payment-type
- name: Stored Payment Source
  property_count: 4
  slug: paypal-stored-payment-source
- name: stored_payment_source_usage_type
  property_count: 0
  slug: paypal-stored-payment-source-usage-type
- name: Subscriber Request Information
  property_count: 2
  slug: paypal-subscriber-request
- name: Subscriber Response Information
  property_count: 2
  slug: paypal-subscriber
- name: Activate Subscription Request
  property_count: 1
  slug: paypal-subscription-activate-request
- name: Subscription Billing Information
  property_count: 7
  slug: paypal-subscription-billing-info
- name: Cancel Subscription Request
  property_count: 1
  slug: paypal-subscription-cancel-request
- name: Charge Amount from Subscriber
  property_count: 3
  slug: paypal-subscription-capture-request
- name: SubscriptionEntitlementListResponse
  property_count: 1
  slug: paypal-subscription-entitlement-list-response
- name: Create Subscription Request
  property_count: 9
  slug: paypal-subscription-request-post
- name: Subscription Modify Plan Request
  property_count: 6
  slug: paypal-subscription-revise-request
- name: Update Product Quantity in Subscription Response
  property_count: 2
  slug: paypal-subscription-revise-response
- name: Subscription
  property_count: 13
  slug: paypal-subscription
- name: Subscription Status
  property_count: 3
  slug: paypal-subscription-status
- name: Suspend Subscription
  property_count: 1
  slug: paypal-subscription-suspend-request
- name: subscriptions.activate-400
  property_count: 1
  slug: paypal-subscriptionsactivate-400
- name: subscriptions.activate-422
  property_count: 1
  slug: paypal-subscriptionsactivate-422
- name: subscriptions.cancel-400
  property_count: 1
  slug: paypal-subscriptionscancel-400
- name: subscriptions.cancel-422
  property_count: 1
  slug: paypal-subscriptionscancel-422
- name: subscriptions.capture-400
  property_count: 1
  slug: paypal-subscriptionscapture-400
- name: subscriptions.capture-422
  property_count: 1
  slug: paypal-subscriptionscapture-422
- name: subscriptions.create-400
  property_count: 1
  slug: paypal-subscriptionscreate-400
- name: subscriptions.create-422
  property_count: 1
  slug: paypal-subscriptionscreate-422
- name: subscriptions.patch-400
  property_count: 1
  slug: paypal-subscriptionspatch-400
- name: subscriptions.patch-422
  property_count: 1
  slug: paypal-subscriptionspatch-422
- name: subscriptions.revise-400
  property_count: 1
  slug: paypal-subscriptionsrevise-400
- name: subscriptions.revise-404
  property_count: 1
  slug: paypal-subscriptionsrevise-404
- name: subscriptions.revise-422
  property_count: 1
  slug: paypal-subscriptionsrevise-422
- name: subscriptions.suspend-400
  property_count: 1
  slug: paypal-subscriptionssuspend-400
- name: subscriptions.suspend-422
  property_count: 1
  slug: paypal-subscriptionssuspend-422
- name: subscriptions.transactions-400
  property_count: 1
  slug: paypal-subscriptionstransactions-400
- name: Subsequent Action
  property_count: 1
  slug: paypal-subsequent-action
- name: Supplementary Data
  property_count: 1
  slug: paypal-supplementary-data
- name: Capture Identifier
  property_count: 2
  slug: paypal-supplementary-purchase-data
- name: Supporting Info
  property_count: 5
  slug: paypal-supporting-info
- name: TaxCreateRequest
  property_count: 4
  slug: paypal-tax-create-request
- name: Tax Information
  property_count: 2
  slug: paypal-tax-info
- name: TaxResponse
  property_count: 6
  slug: paypal-tax-response
- name: Tax
  property_count: 3
  slug: paypal-tax
- name: TaxUpdateRequest
  property_count: 3
  slug: paypal-tax-update-request
- name: Taxes Override
  property_count: 2
  slug: paypal-taxes-override
- name: TaxesPaginated
  property_count: 2
  slug: paypal-taxes-paginated
- name: Taxes
  property_count: 2
  slug: paypal-taxes
- name: Template Configuration
  property_count: 4
  slug: paypal-template-configuration
- name: Template Detail
  property_count: 2
  slug: paypal-template-detail
- name: Template Display Preference
  property_count: 1
  slug: paypal-template-display-preference
- name: Template Information
  property_count: 8
  slug: paypal-template-info
- name: Template Item Field
  property_count: 0
  slug: paypal-template-item-field
- name: Template Item Setting
  property_count: 2
  slug: paypal-template-item-setting
- name: Template Metadata
  property_count: 4
  slug: paypal-template-metadata
- name: Template
  property_count: 8
  slug: paypal-template
- name: Template Settings
  property_count: 2
  slug: paypal-template-settings
- name: Template Subtotal Field
  property_count: 0
  slug: paypal-template-subtotal-field
- name: Template Subtotal Setting
  property_count: 2
  slug: paypal-template-subtotal-setting
- name: Templates
  property_count: 5
  slug: paypal-templates
- name: templates.create-400
  property_count: 1
  slug: paypal-templatescreate-400
- name: templates.create-422
  property_count: 1
  slug: paypal-templatescreate-422
- name: templates.delete-403
  property_count: 1
  slug: paypal-templatesdelete-403
- name: templates.get-403
  property_count: 1
  slug: paypal-templatesget-403
- name: templates.update-400
  property_count: 1
  slug: paypal-templatesupdate-400
- name: templates.update-422
  property_count: 1
  slug: paypal-templatesupdate-422
- name: The 3D Secure Authentication Response
  property_count: 2
  slug: paypal-three-d-secure-authentication-response
- name: token_attributes
  property_count: 0
  slug: paypal-token-attributes
- name: Token Request
  property_count: 3
  slug: paypal-token-id-request
- name: Token
  property_count: 2
  slug: paypal-token
- name: Tracker Collection
  property_count: 2
  slug: paypal-tracker-collection
- name: Tracker Identifier Collection
  property_count: 2
  slug: paypal-tracker-identifier-collection
- name: Tracking Identifier
  property_count: 3
  slug: paypal-tracker-identifier
- name: Tracker Item
  property_count: 6
  slug: paypal-tracker-item
- name: Order Tracker Response.
  property_count: 4
  slug: paypal-tracker
- name: tracker_status
  property_count: 0
  slug: paypal-tracker-status
- name: Tracking Information
  property_count: 4
  slug: paypal-tracking-info
- name: Tracking Number Type
  property_count: 0
  slug: paypal-tracking-number-type
- name: Tracking Status
  property_count: 0
  slug: paypal-tracking-status
- name: Transaction Details
  property_count: 7
  slug: paypal-transaction-detail
- name: Transaction status
  property_count: 0
  slug: paypal-transaction-enum
- name: Transaction Information
  property_count: 13
  slug: paypal-transaction-info
- name: Transaction Details
  property_count: 5
  slug: paypal-transaction
- name: List Transactions
  property_count: 4
  slug: paypal-transactions-list
- name: Requested transfer method and currency for a country
  property_count: 2
  slug: paypal-transfer-method
- name: Trustly payment object
  property_count: 3
  slug: paypal-trustly-request
- name: Trustly payment object
  property_count: 4
  slug: paypal-trustly
- name: unit_of_measure
  property_count: 0
  slug: paypal-unit-of-measure
- name: universal_product_code
  property_count: 0
  slug: paypal-universal-product-code
- name: Update Pricing Scheme
  property_count: 2
  slug: paypal-update-pricing-scheme-request
- name: Update Pricing Scheme Request
  property_count: 1
  slug: paypal-update-pricing-schemes-list-request
- name: url
  property_count: 0
  slug: paypal-url
- name: User Information
  property_count: 18
  slug: paypal-userinfo
- name: Base Vault Instruction Parameters
  property_count: 1
  slug: paypal-v3-vault-instruction-base
- name: vault_id
  property_count: 0
  slug: paypal-vault-id
- name: Base vault Instruction parameters
  property_count: 1
  slug: paypal-vault-instruction-base
- name: Vault Instruction
  property_count: 0
  slug: paypal-vault-instruction
- name: vault_owner_id
  property_count: 0
  slug: paypal-vault-owner-id
- name: Vaulted PayPal Wallet Common Attributes
  property_count: 7
  slug: paypal-vault-paypal-wallet-base
- name: Saved Payment Source Response
  property_count: 4
  slug: paypal-vault-response
- name: Vaulted Venmo Wallet Common Attributes
  property_count: 5
  slug: paypal-vault-venmo-wallet-base
- name: Venmo Request
  property_count: 1
  slug: paypal-venmo-request
- name: Venmo Response
  property_count: 1
  slug: paypal-venmo-response
- name: Venmo Wallet Attributes Response
  property_count: 1
  slug: paypal-venmo-wallet-attributes-response
- name: Venmo Wallet Attributes
  property_count: 2
  slug: paypal-venmo-wallet-attributes
- name: Venmo Wallet Experience Context
  property_count: 2
  slug: paypal-venmo-wallet-experience-context
- name: Venmo payment request object
  property_count: 4
  slug: paypal-venmo-wallet-request
- name: Venmo Wallet Response Object
  property_count: 7
  slug: paypal-venmo-wallet-response
- name: Verify Webhook Signature Response
  property_count: 1
  slug: paypal-verify-webhook-signature-response
- name: Verify Webhook Signature
  property_count: 7
  slug: paypal-verify-webhook-signature
- name: Vaulted Digital Wallet Common Attributes
  property_count: 5
  slug: paypal-wallet-base
- name: WalletCreate
  property_count: 9
  slug: paypal-wallet-create
- name: WalletTransactionRequest
  property_count: 5
  slug: paypal-wallet-transaction-request
- name: WalletTransaction
  property_count: 12
  slug: paypal-wallet-transaction
- name: WalletTransactions
  property_count: 2
  slug: paypal-wallet-transactions
- name: WalletUpdate
  property_count: 4
  slug: paypal-wallet-update
- name: WalletWithId
  property_count: 17
  slug: paypal-wallet-with-id
- name: Web Profile List
  property_count: 0
  slug: paypal-web-profile-list
- name: Web Profile
  property_count: 6
  slug: paypal-web-profile
- name: Webhook List
  property_count: 1
  slug: paypal-webhook-list
- name: Webhook Lookup List
  property_count: 1
  slug: paypal-webhook-lookup-list
- name: Webhook
  property_count: 4
  slug: paypal-webhook
- name: Webhook List
  property_count: 1
  slug: paypal-webhooklist
- name: Webhook Lookup List
  property_count: 1
  slug: paypal-webhooklookuplist
- name: Webhook Lookup
  property_count: 3
  slug: paypal-webhooks-lookup
json_structures:
- name: PayPal Structure
  property_count: 0
  slug: paypal-structure
jsonld:
- class_count: 120
  name: Paypal Context
  property_count: 197
  slug: paypal-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.paypal.com requiring OAuth; 33 tools listed.
  name: PayPal MCP server
  slug: paypal-mcp-server
modified: '2026-05-30'
name: PayPal
nav: Providers
network: true
overview: 'PayPal publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Authorizations API, Balances API, Billing API, and 24 more. Tagged areas include PayPal, Billing, Commerce, Disputes, and Invoices.


  The PayPal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  PayPal''s developer surface includes sandbox, changelog, authentication, documentation, pricing, engineering blog, and 52 more developer resources.'
plans:
- name: PayPal Plans Pricing
  plan_count: 26
  slug: paypal-plans-pricing
- name: PayPal Price Estimates
  plan_count: 0
  slug: paypal-price-estimates
random_paper: 7
rate_limits:
- limit_count: 0
  name: PayPal Rate Limits
  slug: paypal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PayPal — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: paypal-jsonschema-spectral-rules
- authorship: provider
  effective_rule_count: 68
  extends:
  - spectral:oas
  - spectral:asyncapi
  name: PayPal — paypal rest api specifications rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 4
  slug: paypal-paypal-rest-api-specifications-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: PayPal API Rules
  rule_count: 63
  severity_counts:
    error: 40
    hint: 0
    info: 9
    warn: 14
  slug: paypal-rules
scopes:
- name: PayPal Scopes
  scope_count: 39
  slug: paypal-scopes
  summary_line: 39 scopes · clientCredentials
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.01
      facet: regulatory
      mean: 19.5
      score: 46.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.14
  coverage:
    artifact_dirs: 49
    catalog_earned: 78.5
    catalog_earned_first_party: 12.0
    catalog_gap: 36.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 70.2
    contract_governance: 30.3
    contract_quality: 78.8
    developer_ergonomics: 58.6
    discoverability: 71.7
    operational_transparency: 42.9
  previous_composite: 65.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 78.6
      total: 28
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 46.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paypal/paypal-2026-06-20T191505.png
security:
- kind: authentication
  name: PayPal Authentication
  slug: paypal-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: PayPal Domain Security
  slug: paypal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PayPal Vulnerability Disclosure
  slug: paypal-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: PayPal Trust Center
  slug: paypal-trust-center
  summary_line: PCI DSS (Level 1 service provider), PCI P2PE (Point-to-point encryption for in-person card acceptance), ISO/IEC 27001 (Information Security Management System certification), SOC 1 (gated), SOC 2 Type II (gated)
skill_count: 9
skills:
- name: paypal-authorize-then-capture
  slug: paypal-authorize-then-capture
  url: https://artifacts.apis.io/paypal/skills/paypal-authorize-then-capture.md
- name: paypal-checkout-order
  slug: paypal-checkout-order
  url: https://artifacts.apis.io/paypal/skills/paypal-checkout-order.md
- name: create-order
  slug: paypal-create-order
  url: https://artifacts.apis.io/paypal/skills/paypal-create-order.md
- name: paypal-invoice-send
  slug: paypal-invoice-send
  url: https://artifacts.apis.io/paypal/skills/paypal-invoice-send.md
- name: paypal-payout-batch
  slug: paypal-payout-batch
  url: https://artifacts.apis.io/paypal/skills/paypal-payout-batch.md
- name: paypal-refund-capture
  slug: paypal-refund-capture
  url: https://artifacts.apis.io/paypal/skills/paypal-refund-capture.md
- name: paypal-save-payment-method
  slug: paypal-save-payment-method
  url: https://artifacts.apis.io/paypal/skills/paypal-save-payment-method.md
- name: paypal-subscription-setup
  slug: paypal-subscription-setup
  url: https://artifacts.apis.io/paypal/skills/paypal-subscription-setup.md
- name: paypal-webhook-subscription
  slug: paypal-webhook-subscription
  url: https://artifacts.apis.io/paypal/skills/paypal-webhook-subscription.md
slug: paypal
tags:
- PayPal
- Billing
- Commerce
- Disputes
- Invoices
- Order
- Payments
- Payouts
- Subscription
- Tokens
- Webhook
- Agentic Commerce
- Payment Processing
website: https://www.paypal.com
---
