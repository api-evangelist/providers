---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: SAP BRIM (Billing and Revenue Innovation Management) Agentic Access
  operation_count: 43
  slug: sap-brim-billing-and-revenue-innovation-management-agentic-access
  summary_line: 43 operations · 29 acting
api_count: 2
apis:
- description: API for managing subscription-based orders within the SAP BRIM suite, supporting complex offerings that combine physical products, services, and usage-based fees with full lifecycle management.
  name: SAP Subscription Order Management API
  slug: sap-subscription-order-management-api
- baseURL: https://api.sap.com/convergent-charging
  baseurl_source: declared
  description: Account balance inquiries and adjustments
  name: SAP BRIM (Billing and Revenue Innovation Management) Balances API
  phrasing_intents:
  - id: getAccountBalance
    intent: Get a subscriber's account balance
    question: What is the current balance of a prepaid subscriber account?
  - id: topUpBalance
    intent: Top up a prepaid account balance
    question: How do I add funds to a prepaid subscriber account?
  phrasing_ops: 2
  slug: sap-brim-billing-and-revenue-innovation-management-balances-api
- baseURL: https://api.sap.com/convergent-charging
  baseurl_source: declared
  description: Billing cycle and invoice generation operations
  name: SAP BRIM (Billing and Revenue Innovation Management) Billing API
  phrasing_intents:
  - id: getSubscriptionBillingHistory
    intent: Get a subscription's billing history
    question: What invoices and payments have been recorded for a subscription?
  - id: generateInvoice
    intent: Generate an invoice for a subscription
    question: Can I generate an invoice for a subscription outside the normal billing cycle?
  phrasing_ops: 2
  slug: sap-brim-billing-and-revenue-innovation-management-billing-api
- baseURL: https://api.sap.com/convergent-charging
  baseurl_source: declared
  description: Real-time charging operations for prepaid and postpaid accounts
  name: SAP BRIM (Billing and Revenue Innovation Management) Charging API
  phrasing_intents:
  - id: chargeAccount
    intent: Charge a subscriber account in real time
    question: How do I deduct a charge from a prepaid account right now?
  - id: refundCharge
    intent: Refund a previous charge
    question: Can I refund a charge that was already deducted from a prepaid account?
  - id: authorizeCharge
    intent: Reserve an amount on a prepaid account
    question: How do I reserve funds on a prepaid account without charging yet?
  - id: confirmAuthorization
    intent: Confirm a pending charge authorization
    question: How do I turn a reserved authorization into a final charge?
  - id: releaseAuthorization
    intent: Release a pending charge authorization
    question: How do I release a reserved authorization so the funds are returned?
  phrasing_ops: 5
  slug: sap-brim-billing-and-revenue-innovation-management-charging-api
- baseURL: https://api.sap.com/convergent-charging
  baseurl_source: declared
  description: Customer account management for subscriptions
  name: SAP BRIM (Billing and Revenue Innovation Management) Customers API
  phrasing_intents:
  - id: listCustomerSubscriptions
    intent: List a customer's subscriptions
    question: Which subscriptions does a customer have?
  - id: getCustomerBillingSummary
    intent: Get a customer's billing summary
    question: How much does a customer owe across all subscriptions?
  phrasing_ops: 2
  slug: sap-brim-billing-and-revenue-innovation-management-customers-api
- baseURL: https://api.sap.com/convergent-charging
  baseurl_source: declared
  description: Subscription plan and offer catalog management
  name: SAP BRIM (Billing and Revenue Innovation Management) Plans API
  phrasing_intents:
  - id: listPlans
    intent: List subscription plans
    question: Which subscription plans are available in my product catalog?
  - id: createPlan
    intent: Create a subscription plan
    question: How do I add a new monthly or annual plan with a setup fee?
  - id: getPlan
    intent: Get a subscription plan
    question: What price and billing frequency does a particular plan have?
  - id: updatePlan
    intent: Update a subscription plan
    question: Can I change the price or billing frequency of an existing plan?
  - id: deletePlan
    intent: Delete a subscription plan
    question: Can I delete a plan that is still in use by active subscriptions?
  phrasing_ops: 5
  slug: sap-brim-billing-and-revenue-innovation-management-plans-api
- baseURL: https://api.sap.com/convergent-charging
  baseurl_source: declared
  description: Management of pricing plans, rate cards, and pricing structures
  name: SAP BRIM (Billing and Revenue Innovation Management) Pricing API
  phrasing_intents:
  - id: listPricingPlans
    intent: List pricing plans
    question: Which pricing plans are available for a service type?
  - id: createPricingPlan
    intent: Create a pricing plan
    question: How do I set up a new pricing plan for a service?
  - id: getPricingPlan
    intent: Get a pricing plan
    question: What are the details of one pricing plan?
  - id: updatePricingPlan
    intent: Update a pricing plan
    question: Can I change the effective date of an existing pricing plan?
  - id: deletePricingPlan
    intent: Delete a pricing plan
    question: How do I delete a pricing plan?
  - id: listRateCards
    intent: List rate cards on a pricing plan
    question: What rate cards belong to a pricing plan?
  - id: createRateCard
    intent: Add a rate card to a pricing plan
    question: How do I define unit prices and tiers for a pricing plan?
  phrasing_ops: 7
  slug: sap-brim-billing-and-revenue-innovation-management-pricing-api
- baseURL: https://api.sap.com/convergent-charging
  baseurl_source: declared
  description: Operations for rating usage events against pricing plans
  name: SAP BRIM (Billing and Revenue Innovation Management) Rating API
  phrasing_intents:
  - id: rateUsageEvent
    intent: Rate a single usage event
    question: How much will a customer be charged for a single usage event?
  - id: rateUsageEventBatch
    intent: Rate a batch of usage events
    question: Can I rate several usage events at once?
  - id: simulateRating
    intent: Simulate a usage event rating
    question: Can I estimate a usage event charge without saving it?
  phrasing_ops: 3
  slug: sap-brim-billing-and-revenue-innovation-management-rating-api
- baseURL: https://api.sap.com/convergent-charging
  baseurl_source: declared
  description: Management of individual items within a subscription
  name: SAP BRIM (Billing and Revenue Innovation Management) Subscription Items API
  phrasing_intents:
  - id: listSubscriptionItems
    intent: List items in a subscription
    question: What line items are included in a subscription?
  - id: addSubscriptionItem
    intent: Add a line item to a subscription
    question: How do I add a new product to an existing subscription?
  - id: getSubscriptionItem
    intent: Get a subscription item
    question: How do I look up one item inside a subscription?
  - id: updateSubscriptionItem
    intent: Change a subscription item's quantity
    question: Can I change the quantity of an item in a subscription?
  - id: removeSubscriptionItem
    intent: Remove a line item from a subscription
    question: How do I remove an item from a subscription?
  phrasing_ops: 5
  slug: sap-brim-billing-and-revenue-innovation-management-subscription-items-api
- baseURL: https://api.sap.com/convergent-charging
  baseurl_source: declared
  description: Subscription lifecycle management operations
  name: SAP BRIM (Billing and Revenue Innovation Management) Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List subscriptions
    question: Which subscriptions does a customer have?
  - id: createSubscription
    intent: Create a subscription
    question: How do I sign a customer up for a plan?
  - id: getSubscription
    intent: Get a subscription
    question: What items and billing history does a subscription have?
  - id: updateSubscription
    intent: Update a subscription's billing details
    question: Can I change the payment method on an existing subscription?
  - id: deleteSubscription
    intent: Delete a pending or cancelled subscription
    question: Can I permanently remove a subscription that was never activated?
  - id: activateSubscription
    intent: Activate a pending or suspended subscription
    question: How do I start billing on a subscription that is still pending?
  - id: suspendSubscription
    intent: Suspend a subscription
    question: How do I pause billing on a subscription temporarily?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a customer's subscription?
  phrasing_ops: 10
  slug: sap-brim-billing-and-revenue-innovation-management-subscriptions-api
- baseURL: https://api.sap.com/convergent-charging
  baseurl_source: declared
  description: Submission and management of usage event records
  name: SAP BRIM (Billing and Revenue Innovation Management) Usage Events API
  phrasing_intents:
  - id: submitUsageEvent
    intent: Submit a usage event for rating and charging
    question: How do I bill a customer for actual usage of a service?
  - id: getUsageEvent
    intent: Check a submitted usage event's status
    question: Has my submitted usage event been processed?
  phrasing_ops: 2
  slug: sap-brim-billing-and-revenue-innovation-management-usage-events-api
arazzos:
- description: Add a line item to a subscription, read it back, and generate an on-demand invoice.
  name: SAP BRIM Add a Subscription Item and Invoice It
  slug: sap-brim-billing-and-revenue-innovation-management-add-item-and-invoice-workflow
- description: Reserve an amount against a prepaid balance, confirm it into a final charge, and read the balance.
  name: SAP BRIM Authorize and Confirm a Charge Reservation
  slug: sap-brim-billing-and-revenue-innovation-management-authorize-confirm-charge-workflow
- description: Check the balance, reserve an amount, and release the reservation when it is not needed.
  name: SAP BRIM Authorize a Charge or Release on Insufficient Balance
  slug: sap-brim-billing-and-revenue-innovation-management-authorize-or-release-workflow
- description: Rate a batch of usage events in one call, then charge the account for the aggregate total.
  name: SAP BRIM Batch Rate Usage and Charge the Total
  slug: sap-brim-billing-and-revenue-innovation-management-batch-rate-and-charge-workflow
- description: Cancel a subscription, verify the cancelled state, then optionally delete it.
  name: SAP BRIM Cancel and Clean Up a Subscription
  slug: sap-brim-billing-and-revenue-innovation-management-cancel-and-cleanup-workflow
- description: Execute a charge against an account, refund that charge, and confirm the balance.
  name: SAP BRIM Charge an Account and Refund It
  slug: sap-brim-billing-and-revenue-innovation-management-charge-and-refund-workflow
- description: List a customer's subscriptions, read their billing summary, and pull billing history.
  name: SAP BRIM Customer Billing Overview
  slug: sap-brim-billing-and-revenue-innovation-management-customer-billing-overview-workflow
- description: Manually renew a subscription, invoice the renewed term, and read the billing history.
  name: SAP BRIM Renew a Subscription and Invoice the New Term
  slug: sap-brim-billing-and-revenue-innovation-management-manual-renewal-invoice-workflow
- description: Read a prepaid balance, top it up, execute a charge, and confirm the new balance.
  name: SAP BRIM Top Up and Charge a Prepaid Account
  slug: sap-brim-billing-and-revenue-innovation-management-prepaid-topup-and-charge-workflow
- description: Create a pricing plan, attach a rate card, list its rate cards, and read the plan back.
  name: SAP BRIM Build a Pricing Plan with a Rate Card
  slug: sap-brim-billing-and-revenue-innovation-management-pricing-plan-with-rate-card-workflow
- description: Create a subscription plan, subscribe a customer, activate the subscription, and confirm its state.
  name: SAP BRIM Provision a New Subscription
  slug: sap-brim-billing-and-revenue-innovation-management-provision-subscription-workflow
- description: Simulate the price of a usage event, commit the rating, then charge the rated amount.
  name: SAP BRIM Simulate, Rate, and Charge Usage
  slug: sap-brim-billing-and-revenue-innovation-management-simulate-rate-and-charge-workflow
- description: Read a subscription, switch it to a new plan with proration, and confirm the change.
  name: SAP BRIM Upgrade or Downgrade a Subscription Plan
  slug: sap-brim-billing-and-revenue-innovation-management-subscription-upgrade-workflow
- description: Suspend an active subscription, confirm the paused state, then reactivate it.
  name: SAP BRIM Suspend and Resume a Subscription
  slug: sap-brim-billing-and-revenue-innovation-management-suspend-and-resume-workflow
- description: List a subscription's items, update the quantity of one, confirm it, and generate an invoice.
  name: SAP BRIM Update a Subscription Item Quantity and Re-invoice
  slug: sap-brim-billing-and-revenue-innovation-management-update-item-quantity-and-invoice-workflow
- description: Submit a usage event for processing, then poll its status until it has been rated.
  name: SAP BRIM Submit a Usage Event and Poll for Rating
  slug: sap-brim-billing-and-revenue-innovation-management-usage-event-rating-poll-workflow
artifact_total: 87
collections:
- collection_type: postman
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Convergent Charging API
  slug: postman-sap-brim-convergent-charging
- collection_type: postman
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Subscription Billing API
  slug: postman-sap-brim-subscription-billing
- collection_type: open
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Convergent Charging Balances API
  slug: open-sap-brim-billing-and-revenue-innovation-management-balances-api
- collection_type: open
  name: SAP BRIM ( and Revenue Innovation Management) SAP BRIM Convergent Charging Balances Billing API
  slug: open-sap-brim-billing-and-revenue-innovation-management-billing-api
- collection_type: open
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Convergent Balances Charging API
  slug: open-sap-brim-billing-and-revenue-innovation-management-charging-api
- collection_type: open
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Convergent Charging Balances Customers API
  slug: open-sap-brim-billing-and-revenue-innovation-management-customers-api
- collection_type: open
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Convergent Charging Balances Plans API
  slug: open-sap-brim-billing-and-revenue-innovation-management-plans-api
- collection_type: open
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Convergent Charging Balances Pricing API
  slug: open-sap-brim-billing-and-revenue-innovation-management-pricing-api
- collection_type: open
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Convergent Charging Balances Rating API
  slug: open-sap-brim-billing-and-revenue-innovation-management-rating-api
- collection_type: open
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Convergent Charging Balances Subscription Items API
  slug: open-sap-brim-billing-and-revenue-innovation-management-subscription-items-api
- collection_type: open
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Convergent Charging Balances Subscriptions API
  slug: open-sap-brim-billing-and-revenue-innovation-management-subscriptions-api
- collection_type: open
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Convergent Charging Balances Usage Events API
  slug: open-sap-brim-billing-and-revenue-innovation-management-usage-events-api
- collection_type: open
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Convergent Charging API
  slug: open-sap-brim-convergent-charging
- collection_type: open
  name: SAP BRIM (Billing and Revenue Innovation Management) SAP BRIM Subscription Billing API
  slug: open-sap-brim-subscription-billing
common:
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/rules/sap-brim-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-brim-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/rules/sap-brim-billing-and-revenue-innovation-management-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-brim-billing-and-revenue-innovation-management-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/rules/sap-brim-billing-and-revenue-innovation-management-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-brim-billing-and-revenue-innovation-management-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/json-ld/sap-brim-billing-and-revenue-innovation-management-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-brim-billing-and-revenue-innovation-management-context.jsonld
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/vocabulary/sap-brim-billing-and-revenue-innovation-management-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-brim-billing-and-revenue-innovation-management-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/data-model/sap-brim-billing-and-revenue-innovation-management-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-brim-billing-and-revenue-innovation-management-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/security/sap-brim-billing-and-revenue-innovation-management-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-brim-billing-and-revenue-innovation-management-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/errors/sap-brim-billing-and-revenue-innovation-management-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sap-brim-billing-and-revenue-innovation-management-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/conformance/sap-brim-billing-and-revenue-innovation-management-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-brim-billing-and-revenue-innovation-management-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/llms/sap-brim-billing-and-revenue-innovation-management-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-brim-billing-and-revenue-innovation-management-llms.txt
- group: other
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/a2a/sap-brim-billing-and-revenue-innovation-management-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sap-brim-billing-and-revenue-innovation-management-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/well-known/sap-brim-billing-and-revenue-innovation-management-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-brim-billing-and-revenue-innovation-management-support-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/well-known/sap-brim-billing-and-revenue-innovation-management-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-brim-billing-and-revenue-innovation-management-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/well-known/sap-brim-billing-and-revenue-innovation-management-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-brim-billing-and-revenue-innovation-management-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/well-known/sap-brim-billing-and-revenue-innovation-management-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-brim-billing-and-revenue-innovation-management-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/well-known/sap-brim-billing-and-revenue-innovation-management-learning-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-brim-billing-and-revenue-innovation-management-learning-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/well-known/sap-brim-billing-and-revenue-innovation-management-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-brim-billing-and-revenue-innovation-management-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/well-known/sap-brim-billing-and-revenue-innovation-management-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-brim-billing-and-revenue-innovation-management-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/well-known/sap-brim-billing-and-revenue-innovation-management-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-brim-billing-and-revenue-innovation-management-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/well-known/sap-brim-billing-and-revenue-innovation-management-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-brim-billing-and-revenue-innovation-management-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/hosts/sap-brim-billing-and-revenue-innovation-management-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-brim-billing-and-revenue-innovation-management-hosts.yml
- group: other
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/vendors/sap-brim-billing-and-revenue-innovation-management-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-brim-billing-and-revenue-innovation-management-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/plans/sap-brim-billing-and-revenue-innovation-management-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sap-brim-billing-and-revenue-innovation-management-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/rate-limits/sap-brim-billing-and-revenue-innovation-management-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sap-brim-billing-and-revenue-innovation-management-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/finops/sap-brim-billing-and-revenue-innovation-management-finops.yml
  title: ''
  type: FinOps
  url: finops/sap-brim-billing-and-revenue-innovation-management-finops.yml
- group: other
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/capabilities/sap-brim-billing-and-revenue-innovation-management-capability-edges.yml
  title: SAP BRIM (Billing and Revenue Innovation Management) Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-brim-billing-and-revenue-innovation-management-capability-edges.yml
- group: other
  title: Sap
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: agent
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/agentic-access/sap-brim-billing-and-revenue-innovation-management-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-brim-billing-and-revenue-innovation-management-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/security/sap-brim-billing-and-revenue-innovation-management-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-brim-billing-and-revenue-innovation-management-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/security/sap-brim-billing-and-revenue-innovation-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-brim-billing-and-revenue-innovation-management-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/authentication/sap-brim-billing-and-revenue-innovation-management-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-brim-billing-and-revenue-innovation-management-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/scopes/sap-brim-billing-and-revenue-innovation-management-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sap-brim-billing-and-revenue-innovation-management-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sap-brim-billing-and-revenue-innovation-management/overview
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-add-item-and-invoice-workflow.yml
  title: SAP BRIM Add a Subscription Item and Invoice It
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-add-item-and-invoice-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-authorize-confirm-charge-workflow.yml
  title: SAP BRIM Authorize and Confirm a Charge Reservation
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-authorize-confirm-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-authorize-or-release-workflow.yml
  title: SAP BRIM Authorize a Charge or Release on Insufficient Balance
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-authorize-or-release-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-batch-rate-and-charge-workflow.yml
  title: SAP BRIM Batch Rate Usage and Charge the Total
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-batch-rate-and-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-cancel-and-cleanup-workflow.yml
  title: SAP BRIM Cancel and Clean Up a Subscription
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-cancel-and-cleanup-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-charge-and-refund-workflow.yml
  title: SAP BRIM Charge an Account and Refund It
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-charge-and-refund-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-customer-billing-overview-workflow.yml
  title: SAP BRIM Customer Billing Overview
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-customer-billing-overview-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-manual-renewal-invoice-workflow.yml
  title: SAP BRIM Renew a Subscription and Invoice the New Term
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-manual-renewal-invoice-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-prepaid-topup-and-charge-workflow.yml
  title: SAP BRIM Top Up and Charge a Prepaid Account
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-prepaid-topup-and-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-pricing-plan-with-rate-card-workflow.yml
  title: SAP BRIM Build a Pricing Plan with a Rate Card
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-pricing-plan-with-rate-card-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-provision-subscription-workflow.yml
  title: SAP BRIM Provision a New Subscription
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-provision-subscription-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-simulate-rate-and-charge-workflow.yml
  title: SAP BRIM Simulate, Rate, and Charge Usage
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-simulate-rate-and-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-subscription-upgrade-workflow.yml
  title: SAP BRIM Upgrade or Downgrade a Subscription Plan
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-subscription-upgrade-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-suspend-and-resume-workflow.yml
  title: SAP BRIM Suspend and Resume a Subscription
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-suspend-and-resume-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-update-item-quantity-and-invoice-workflow.yml
  title: SAP BRIM Update a Subscription Item Quantity and Re-invoice
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-update-item-quantity-and-invoice-workflow.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/arazzo/sap-brim-billing-and-revenue-innovation-management-usage-event-rating-poll-workflow.yml
  title: SAP BRIM Submit a Usage Event and Poll for Rating
  type: Arazzo
  url: arazzo/sap-brim-billing-and-revenue-innovation-management-usage-event-rating-poll-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://api.sap.com
- group: docs
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/openapi/_original/sap-brim-convergent-charging-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sap-brim-convergent-charging-openapi.yml
- group: docs
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/openapi/_original/sap-brim-subscription-billing-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sap-brim-subscription-billing-openapi.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/json-ld/sap-brim-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-brim-context.jsonld
- group: docs
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/json-schema/sap-brim-subscription-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sap-brim-subscription-schema.json
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/json-structure/sap-brim-subscription-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/sap-brim-subscription-structure.json
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/json-structure/sap-brim-rating-request-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/sap-brim-rating-request-structure.json
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/rules/sap-brim-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sap-brim-rules.yml
- group: design
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/vocabulary/sap-brim-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-brim-vocabulary.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/SAP_BRIM/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://help.sap.com/docs/SAP_BRIM/authentication
- group: operate
  title: ''
  type: Support
  url: https://support.sap.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/trust-center/cloud-service-status.html
- group: operate
  title: ''
  type: Community
  url: https://community.sap.com
- group: company
  title: ''
  type: Blog
  url: https://blogs.sap.com
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/financial-management/billing-revenue-innovation-management.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/BRIM
- group: build
  title: ''
  type: SDKs
  url: https://developers.sap.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/sap
- group: start
  title: ''
  type: Signup
  url: https://developers.sap.com/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@sapdevs
- group: learn
  title: ''
  type: Learning
  url: https://learning.sap.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.sap.com/en/product/onboarding-resource-center/brim.html
- group: commercial
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/terms/sap-brim-billing-and-revenue-innovation-management-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sap-brim-billing-and-revenue-innovation-management-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/privacy/sap-brim-billing-and-revenue-innovation-management-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sap-brim-billing-and-revenue-innovation-management-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/eligibility/sap-brim-billing-and-revenue-innovation-management-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sap-brim-billing-and-revenue-innovation-management-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/ai-preferences/sap-brim-billing-and-revenue-innovation-management-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sap-brim-billing-and-revenue-innovation-management-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sap-brim-billing-and-revenue-innovation-management/data-license/sap-brim-billing-and-revenue-innovation-management-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sap-brim-billing-and-revenue-innovation-management-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: SAP's Business Accelerator Hub (api.sap.com) and help.sap.com/docs/BRIM answer every path with the same ~800-byte JavaScript shell, so no BRIM contract could be fetched to confirm the repo's existing specs, and the pre-flight found its GraphQL/MCP paths opaque (401/403).
  evidence:
  - status: 200
    url: https://api.sap.com/subscription-billing/v1
  - status: 200
    url: https://help.sap.com/docs/BRIM
  - status: 401
    url: https://api.sap.com/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-15'
description: SAP BRIM (Billing and Revenue Innovation Management) is a comprehensive solution for order-to-cash processes, subscription management, usage-based pricing, and revenue management. It enables businesses to manage complex billing scenarios, subscription lifecycle, and revenue recognition.
examples:
- key_count: 4
  name: Sap Brim List Subscriptions Example
  slug: sap-brim-list-subscriptions-example
- key_count: 2
  name: Sap Brim Rate Usage Event Example
  slug: sap-brim-rate-usage-event-example
finops:
- has_sources: true
  method: generated
  name: SAP BRIM (Billing and Revenue Innovation Management) Finops
  primary_unit: ''
  service_category: Billing / Revenue Management
  slug: sap-brim-billing-and-revenue-innovation-management-finops
  template: false
image: https://www.sap.com/dam/application/shared/logos/sap-logo-svg.svg
json_schemas:
- name: AccountBalance
  property_count: 7
  slug: sap-brim-billing-and-revenue-innovation-management-accountbalance
- name: AuthorizationRequest
  property_count: 5
  slug: sap-brim-billing-and-revenue-innovation-management-authorizationrequest
- name: AuthorizationResponse
  property_count: 6
  slug: sap-brim-billing-and-revenue-innovation-management-authorizationresponse
- name: BillingRecord
  property_count: 13
  slug: sap-brim-billing-and-revenue-innovation-management-billingrecord
- name: ChargingRequest
  property_count: 7
  slug: sap-brim-billing-and-revenue-innovation-management-chargingrequest
- name: ChargingResponse
  property_count: 7
  slug: sap-brim-billing-and-revenue-innovation-management-chargingresponse
- name: CustomerBillingSummary
  property_count: 9
  slug: sap-brim-billing-and-revenue-innovation-management-customerbillingsummary
- name: ErrorResponse
  property_count: 1
  slug: sap-brim-billing-and-revenue-innovation-management-errorresponse
- name: MonetaryAmount
  property_count: 2
  slug: sap-brim-billing-and-revenue-innovation-management-monetaryamount
- name: Plan
  property_count: 14
  slug: sap-brim-billing-and-revenue-innovation-management-plan
- name: PlanCreate
  property_count: 9
  slug: sap-brim-billing-and-revenue-innovation-management-plancreate
- name: PricingPlan
  property_count: 12
  slug: sap-brim-billing-and-revenue-innovation-management-pricingplan
- name: PricingPlanCreate
  property_count: 7
  slug: sap-brim-billing-and-revenue-innovation-management-pricingplancreate
- name: PricingTier
  property_count: 5
  slug: sap-brim-billing-and-revenue-innovation-management-pricingtier
- name: RateCard
  property_count: 7
  slug: sap-brim-billing-and-revenue-innovation-management-ratecard
- name: RateCardCreate
  property_count: 6
  slug: sap-brim-billing-and-revenue-innovation-management-ratecardcreate
- name: RatingRequest
  property_count: 7
  slug: sap-brim-billing-and-revenue-innovation-management-ratingrequest
- name: RatingResponse
  property_count: 11
  slug: sap-brim-billing-and-revenue-innovation-management-ratingresponse
- name: RefundRequest
  property_count: 3
  slug: sap-brim-billing-and-revenue-innovation-management-refundrequest
- name: RefundResponse
  property_count: 5
  slug: sap-brim-billing-and-revenue-innovation-management-refundresponse
- name: Subscription
  property_count: 22
  slug: sap-brim-billing-and-revenue-innovation-management-subscription
- name: SubscriptionCreate
  property_count: 11
  slug: sap-brim-billing-and-revenue-innovation-management-subscriptioncreate
- name: SubscriptionItem
  property_count: 11
  slug: sap-brim-billing-and-revenue-innovation-management-subscriptionitem
- name: SubscriptionItemCreate
  property_count: 4
  slug: sap-brim-billing-and-revenue-innovation-management-subscriptionitemcreate
- name: SubscriptionUpdate
  property_count: 4
  slug: sap-brim-billing-and-revenue-innovation-management-subscriptionupdate
- name: UsageEvent
  property_count: 7
  slug: sap-brim-billing-and-revenue-innovation-management-usageevent
- name: UsageEventDetail
  property_count: 11
  slug: sap-brim-billing-and-revenue-innovation-management-usageeventdetail
- name: SAP BRIM Subscription
  property_count: 29
  slug: sap-brim-subscription
json_structures:
- name: SAP BRIM (Billing and Revenue Innovation Management) Structure
  property_count: 0
  slug: sap-brim-billing-and-revenue-innovation-management-structure
- name: Sap Brim Rating Request Structure
  property_count: 0
  slug: sap-brim-rating-request-structure
- name: Sap Brim Subscription Structure
  property_count: 0
  slug: sap-brim-subscription-structure
jsonld:
- class_count: 27
  name: Sap Brim Billing And Revenue Innovation Management Context
  property_count: 111
  slug: sap-brim-billing-and-revenue-innovation-management-context
- class_count: 0
  name: Sap Brim Context
  property_count: 26
  slug: sap-brim-context
layout: provider
modified: '2026-08-21'
name: SAP BRIM (Billing and Revenue Innovation Management)
nav: Providers
network: true
overview: 'SAP BRIM (Billing and Revenue Innovation Management) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Balances API, Billing API, Charging API, and 8 more. Tagged areas include Billing, Enterprise, Order-to-Cash, Revenue Management, and SAP.


  The SAP BRIM (Billing and Revenue Innovation Management) catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  SAP BRIM (Billing and Revenue Innovation Management)''s developer surface includes authentication, developer portal, getting-started guide, support, engineering blog, documentation, Stack Overflow tag, and 73 more developer resources.'
plans:
- name: SAP BRIM (Billing and Revenue Innovation Management) Plans Pricing
  plan_count: 1
  slug: sap-brim-billing-and-revenue-innovation-management-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: SAP BRIM (Billing and Revenue Innovation Management) Rate Limits
  slug: sap-brim-billing-and-revenue-innovation-management-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: SAP BRIM (Billing and Revenue Innovation Management) — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 3
    warn: 3
  slug: sap-brim-billing-and-revenue-innovation-management-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: SAP BRIM (Billing and Revenue Innovation Management) API Rules
  rule_count: 71
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 3
  slug: sap-brim-billing-and-revenue-innovation-management-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: SAP BRIM (Billing and Revenue Innovation Management) — sap brim rules
  rule_count: 10
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 8
  slug: sap-brim-rules
scopes:
- name: SAP BRIM (Billing and Revenue Innovation Management) Scopes
  scope_count: 2
  slug: sap-brim-billing-and-revenue-innovation-management-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.18
  coverage:
    artifact_dirs: 44
    catalog_earned: 63.2
    catalog_earned_first_party: 0.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 43.0
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sap-brim-billing-and-revenue-innovation-management/sap-brim-billing-and-revenue-innovation-management-2026-06-20T193418.png
security:
- kind: authentication
  name: SAP BRIM (Billing and Revenue Innovation Management) Authentication
  slug: sap-brim-billing-and-revenue-innovation-management-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: SAP BRIM (Billing and Revenue Innovation Management) Domain Security
  slug: sap-brim-billing-and-revenue-innovation-management-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SAP BRIM (Billing and Revenue Innovation Management) Vulnerability Disclosure
  slug: sap-brim-billing-and-revenue-innovation-management-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sap-brim-billing-and-revenue-innovation-management
tags:
- Billing
- Enterprise
- Order-to-Cash
- Revenue Management
- SAP
- Subscription Management
- Usage-Based Pricing
website: https://www.sap.com/products/financial-management/billing-revenue-innovation-management.html
---
