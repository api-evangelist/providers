---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Recharge Agentic Access
  operation_count: 57
  slug: recharge-payments-agentic-access
  summary_line: 57 operations · 36 acting
api_count: 1
apis:
- baseURL: https://api.rechargeapps.com
  baseurl_source: declared
  description: Customer shipping addresses that group subscriptions and charges.
  name: Recharge Addresses API
  phrasing_intents:
  - id: listAddresses
    intent: List saved addresses
    question: Which addresses have I saved for shipping?
  - id: createAddress
    intent: Save a new address
    question: How do I save a new shipping address?
  - id: getAddress
    intent: Retrieve a saved address
    question: What are the details of one saved address?
  - id: updateAddress
    intent: Update a saved address
    question: How do I correct a typo in a saved address?
  - id: deleteAddress
    intent: Delete a saved address
    question: How do I remove an address I no longer ship to?
  phrasing_ops: 5
  slug: recharge-payments-addresses-api
- baseURL: https://api.rechargeapps.com
  baseurl_source: declared
  description: Scheduled and processed charges against a customer's payment method.
  name: Recharge Charges API
  phrasing_intents:
  - id: listCharges
    intent: List subscription charges
    question: Which charges have been processed on my subscription?
  - id: getCharge
    intent: Retrieve a subscription charge
    question: What was the amount and status of a specific charge?
  - id: skipCharge
    intent: Skip a scheduled charge
    question: How do I skip a charge that hasn't been processed yet?
  - id: unskipCharge
    intent: Unskip a skipped charge
    question: Can I undo skipping a charge?
  - id: processCharge
    intent: Process a queued charge now
    question: Can I charge a customer right away instead of waiting for the schedule?
  - id: refundCharge
    intent: Refund a charge
    question: How do I refund a charge to a customer?
  - id: applyDiscountToCharge
    intent: Apply a discount to a charge
    question: Can I apply a discount to a single charge?
  phrasing_ops: 7
  slug: recharge-payments-charges-api
- baseURL: https://api.rechargeapps.com
  baseurl_source: declared
  description: Customer records that own addresses, subscriptions, and payment methods.
  name: Recharge Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: How do I list all customers in my Recharge store?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to my store?
  - id: getCustomer
    intent: Retrieve a customer
    question: How do I look up one customer by ID?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's email or name?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from my store?
  - id: getCustomerDeliverySchedule
    intent: Get a customer's delivery schedule
    question: When are the next deliveries scheduled for a customer?
  phrasing_ops: 6
  slug: recharge-payments-customers-api
- baseURL: https://api.rechargeapps.com
  baseurl_source: declared
  description: Discount codes applied to checkouts, addresses, and charges.
  name: Recharge Discounts API
  phrasing_intents:
  - id: listDiscounts
    intent: List discounts
    question: What discounts are set up on my store?
  - id: createDiscount
    intent: Create a discount
    question: How do I create a new discount code for my store?
  - id: getDiscount
    intent: Retrieve a discount
    question: How do I look up one discount by its ID?
  - id: updateDiscount
    intent: Update a discount
    question: Can I change an existing discount code?
  - id: deleteDiscount
    intent: Delete a discount
    question: How do I remove a discount code I no longer use?
  phrasing_ops: 5
  slug: recharge-payments-discounts-api
- baseURL: https://api.rechargeapps.com
  baseurl_source: declared
  description: One-time (non-recurring) products added to an upcoming charge.
  name: Recharge Onetimes API
  phrasing_intents:
  - id: listOnetimes
    intent: List one-time charges
    question: What one-time charges have been created?
  - id: createOnetime
    intent: Create a one-time charge
    question: How do I bill a customer for a one-off item?
  - id: getOnetime
    intent: Retrieve a one-time charge
    question: What is the status of a one-time charge?
  - id: updateOnetime
    intent: Update a one-time charge
    question: Can I edit a one-time charge after creating it?
  - id: deleteOnetime
    intent: Delete a one-time charge
    question: Can I delete a one-time charge?
  phrasing_ops: 5
  slug: recharge-payments-onetimes-api
- baseURL: https://api.rechargeapps.com
  baseurl_source: declared
  description: Orders generated from charges, plus one-time and recurring order management.
  name: Recharge Orders API
  phrasing_intents:
  - id: listOrders
    intent: List subscription orders
    question: What orders have been placed on my subscription store?
  - id: getOrder
    intent: Retrieve an order
    question: How do I look up one subscription order by ID?
  - id: updateOrder
    intent: Update an order
    question: Can I change an order after it's placed?
  - id: deleteOrder
    intent: Delete an order
    question: Can I delete an order I no longer need?
  - id: cloneOrder
    intent: Clone an order
    question: How do I duplicate an order to reuse its line items?
  - id: delayOrder
    intent: Delay an order
    question: Can I push back a customer's next order?
  phrasing_ops: 6
  slug: recharge-payments-orders-api
- baseURL: https://api.rechargeapps.com
  baseurl_source: declared
  description: Tokenized payment methods used to process charges.
  name: Recharge Payment Methods API
  phrasing_intents:
  - id: listPaymentMethods
    intent: List saved payment methods
    question: Which credit cards and saved payment methods are on file for my customers?
  - id: createPaymentMethod
    intent: Save a new payment method
    question: How do I save a new credit card or bank account for a customer?
  - id: getPaymentMethod
    intent: Retrieve a saved payment method
    question: What card details are stored for a specific payment method?
  - id: updatePaymentMethod
    intent: Update a saved payment method
    question: Can I change the card details on a saved payment method?
  phrasing_ops: 4
  slug: recharge-payments-payment-methods-api
- baseURL: https://api.rechargeapps.com
  baseurl_source: declared
  description: Products and subscription rules exposed to the storefront.
  name: Recharge Products API
  phrasing_intents:
  - id: listProducts
    intent: List products
    question: Which products are available to sell?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to my store?
  - id: getProduct
    intent: Retrieve a product
    question: What are the details of one product?
  - id: updateProduct
    intent: Update a product
    question: How do I change a product's details?
  - id: deleteProduct
    intent: Delete a product
    question: How do I remove a product from my store?
  phrasing_ops: 5
  slug: recharge-payments-products-api
- baseURL: https://api.rechargeapps.com
  baseurl_source: declared
  description: Recurring subscription lines that drive future charges and orders.
  name: Recharge Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List subscriptions
    question: Which subscriptions are active for a customer?
  - id: createSubscription
    intent: Create a subscription
    question: How do I set up a recurring charge for a customer?
  - id: getSubscription
    intent: Get a subscription
    question: What are the details of one subscription?
  - id: updateSubscription
    intent: Update a subscription
    question: Can I change the quantity or price of an existing subscription?
  - id: deleteSubscription
    intent: Delete a subscription
    question: How do I permanently remove a subscription?
  - id: changeNextChargeDate
    intent: Change a subscription's next charge date
    question: Can I push a subscription's upcoming charge out to a later day?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a customer's subscription?
  - id: activateSubscription
    intent: Reactivate a cancelled subscription
    question: Can I turn a cancelled subscription back on?
  phrasing_ops: 8
  slug: recharge-payments-subscriptions-api
- baseURL: https://api.rechargeapps.com
  baseurl_source: declared
  description: Webhook endpoints that receive event notifications from Recharge.
  name: Recharge Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook endpoints
    question: Which URLs are set up to receive my store's event notifications?
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I get a URL notified when a subscription is created?
  - id: getWebhook
    intent: Retrieve a webhook endpoint
    question: What URL and topics does a specific webhook endpoint have?
  - id: updateWebhook
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from receiving notifications?
  - id: testWebhook
    intent: Send a test notification to a webhook
    question: Can I check that a webhook URL is receiving notifications?
  phrasing_ops: 6
  slug: recharge-payments-webhooks-api
artifact_total: 29
collections:
- collection_type: open
  name: Recharge Addresses API
  slug: open-recharge-payments-addresses-api
- collection_type: open
  name: Recharge Addresses Charges API
  slug: open-recharge-payments-charges-api
- collection_type: open
  name: Recharge Addresses Customers API
  slug: open-recharge-payments-customers-api
- collection_type: open
  name: Recharge Addresses Discounts API
  slug: open-recharge-payments-discounts-api
- collection_type: open
  name: Recharge Addresses Onetimes API
  slug: open-recharge-payments-onetimes-api
- collection_type: open
  name: Recharge Addresses Orders API
  slug: open-recharge-payments-orders-api
- collection_type: open
  name: Recharge Addresses Payment Methods API
  slug: open-recharge-payments-payment-methods-api
- collection_type: open
  name: Recharge Addresses Products API
  slug: open-recharge-payments-products-api
- collection_type: open
  name: Recharge Addresses Subscriptions API
  slug: open-recharge-payments-subscriptions-api
- collection_type: open
  name: Recharge Addresses Webhooks API
  slug: open-recharge-payments-webhooks-api
- collection_type: open
  name: Recharge API
  slug: open-recharge-payments
common:
- group: other
  href: https://artifacts.apis.io/recharge-payments/capabilities/recharge-payments-capability-edges.yml
  title: Recharge Business Capability Map
  type: CapabilityMap
  url: capabilities/recharge-payments-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/recharge-payments/agentic-access/recharge-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recharge-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/recharge-payments/security/recharge-payments-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/recharge-payments-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/recharge-payments/security/recharge-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recharge-payments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/recharge-payments/authentication/recharge-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recharge-payments-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReChargePayments
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rechargepayments
- group: company
  title: ''
  type: Website
  url: https://getrecharge.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.rechargepayments.com
- group: commercial
  href: https://artifacts.apis.io/recharge-payments/plans/recharge-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recharge-payments-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/recharge-payments/rate-limits/recharge-payments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/recharge-payments-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/recharge-payments/finops/recharge-payments-finops.yml
  title: ''
  type: FinOps
  url: finops/recharge-payments-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://getrecharge.com/blog/
created: '2026-07-10'
description: Recharge (Recharge Payments) is a subscription and recurring-billing platform for e-commerce, most widely used on Shopify. Its public REST API at https://api.rechargeapps.com lets developers manage the full subscription lifecycle - subscriptions, customers, addresses, charges, orders, products, payment methods, onetimes, discounts, and webhooks - programmatically. Requests are authenticated with a store API token in the X-Recharge-Access-Token header and versioned via the X-Recharge-Version header (supported versions 2021-11 and 2021-01). The API is resource-oriented JSON over HTTPS with cursor-based pagination and a leaky-bucket rate limiter.
finops:
- has_sources: true
  method: generated
  name: Recharge Finops
  primary_unit: ''
  service_category: E-commerce and Subscription Billing
  slug: recharge-payments-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/recharge-payments.png
layout: provider
modified: '2026-07-10'
name: Recharge
nav: Providers
network: true
overview: 'Recharge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Addresses API, Charges API, Customers API, and 7 more. Tagged areas include Subscription, Recurring Billing, E-Commerce, Payments, and Shopify.


  The Recharge catalog on APIs.io includes 1 Spectral governance ruleset.


  Recharge''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Recharge Plans Pricing
  plan_count: 3
  slug: recharge-payments-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
  name: Recharge Rate Limits
  slug: recharge-payments-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Recharge API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: recharge-payments-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.34
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 51.7
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/recharge-payments/recharge-payments-2026-09-02T153123.png
security:
- kind: authentication
  name: Recharge Authentication
  slug: recharge-payments-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Recharge Domain Security
  slug: recharge-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Recharge Trust Center
  slug: recharge-payments-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: recharge-payments
tags:
- Subscription
- Recurring Billing
- E-Commerce
- Payments
- Shopify
- Retention
website: https://getrecharge.com
---
