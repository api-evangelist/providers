---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 376
  human_in_the_loop: 4
  name: Chargebee Agentic Access
  operation_count: 558
  slug: chargebee-agentic-access
  summary_line: 558 operations · 376 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Customers API from Chargebee — 2 operation(s) for customers.
  name: Chargebee Customers API
  phrasing_intents:
  - id: list_subscriptions_for_a_customer
    intent: List a customer's subscriptions
    question: Which subscriptions does a customer have?
  - id: create_subscription_for_customer
    intent: Subscribe a customer to a plan
    question: How do I sign a customer up for a plan?
  - id: import_subscription_for_items
    intent: Import a subscription from a transaction
    question: Can I import a subscription from a transaction record?
  - id: create_subscription_for_items
    intent: Create a subscription for usage-based items
    question: How do I create a subscription for usage-based items?
  - id: delete_a_customer
    intent: Delete a customer
    question: How do I delete a customer?
  - id: add_promotional_credits_to_a_customer
    intent: Add promotional credits to a customer
    question: How do I give a customer promotional credits?
  - id: link_a_customer
    intent: Link a customer to a parent
    question: How do I link a customer to a parent account?
  - id: delink_a_customer
    intent: Unlink a customer
    question: How do I unlink a customer from its parent?
  phrasing_ops: 47
  slug: chargebee-customers-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Invoices API from Chargebee — 2 operation(s) for invoices.
  name: Chargebee Invoices API
  phrasing_intents:
  - id: delete_line_items
    intent: Delete line items from an invoice
    question: How do I remove specific line items from an invoice?
  - id: remove_credit_note_from_an_invoice
    intent: Remove a credit note from an invoice
    question: How do I take a credit note off an invoice?
  - id: remove_payment_from_an_invoice
    intent: Remove a payment from an invoice
    question: How do I take a payment off an invoice?
  - id: stop_dunning_for_invoice
    intent: Stop dunning on an invoice
    question: How do I stop dunning on an overdue invoice?
  - id: apply_payments_for_an_invoice
    intent: Apply payments to an invoice
    question: How do I apply payments to an invoice?
  - id: apply_payment_schedule_scheme_to_an_invoice
    intent: Apply a payment schedule scheme to an invoice
    question: How do I apply a payment schedule scheme to an invoice?
  - id: void_an_invoice
    intent: Void an invoice
    question: How do I void an invoice?
  - id: add_one-time_charge_to_a_pending_invoice
    intent: Add a one-time charge to a pending invoice
    question: How do I add a one-time charge to a pending invoice?
  phrasing_ops: 44
  slug: chargebee-invoices-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Items API from Chargebee — 1 operation(s) for items.
  name: Chargebee Items API
  phrasing_intents:
  - id: list_items
    intent: List product and plan items
    question: Which items are available to customers on my site?
  - id: create_an_item
    intent: Create a product or plan item
    question: How do I add a new product or plan to my site?
  - id: delete_an_item
    intent: Delete an item
    question: How do I remove an item from my site?
  - id: retrieve_an_item
    intent: Get an item
    question: What details are stored for one item?
  - id: update_an_item
    intent: Update an item
    question: How do I rename an existing item?
  - id: list_attached_items
    intent: List items attached to an item
    question: Which items are attached to a given item?
  - id: create_an_attached_item
    intent: Attach one item to another
    question: How do I add an item as an attachment to a parent item?
  - id: list_item_entitlements_for_an_item
    intent: List entitlements for an item
    question: Which entitlements are granted by a given item?
  phrasing_ops: 10
  slug: chargebee-items-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Orders API from Chargebee — 1 operation(s) for orders.
  name: Chargebee Orders API
  phrasing_intents:
  - id: list_orders
    intent: List orders
    question: Which orders were shipped on a given date?
  - id: create_an_order
    intent: Create an order from an invoice
    question: How do I create an order from an invoice that already exists?
  - id: import_an_order
    intent: Import an order from another system
    question: How do I import an order from a legacy system?
  - id: assign_order_number
    intent: Assign an order number
    question: How do I assign an order number to an order?
  - id: resend_an_order
    intent: Resend an order to the customer
    question: How do I resend an order to a customer who never received it?
  - id: reopen_a_cancelled_order
    intent: Reopen a cancelled order
    question: How do I undo the cancellation of an order?
  - id: cancel_an_order
    intent: Cancel an order
    question: How do I cancel an order and issue a refund credit note?
  - id: retrieve_an_order
    intent: Get an order
    question: What is the status and fulfillment state of a specific order?
  phrasing_ops: 11
  slug: chargebee-orders-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Plans API from Chargebee — 1 operation(s) for plans.
  name: Chargebee Plans API
  phrasing_intents:
  - id: unarchive_a_plan
    intent: Unarchive a plan
    question: How do I bring a previously archived plan back into use?
  - id: delete_a_plan
    intent: Delete a plan
    question: How do I permanently delete a plan?
  - id: copy_a_plan
    intent: Copy a plan from another site
    question: How do I copy a plan from a different site?
  - id: list_plans
    intent: List plans
    question: What plans are available on my site?
  - id: create_a_plan
    intent: Create a plan
    question: How do I create a new plan?
  - id: retrieve_a_plan
    intent: Retrieve a plan
    question: What are the details of a specific plan?
  - id: update_a_plan
    intent: Update a plan
    question: How do I change the price of an existing plan?
  phrasing_ops: 7
  slug: chargebee-plans-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Quotes API from Chargebee — 1 operation(s) for quotes.
  name: Chargebee Quotes API
  phrasing_intents:
  - id: retrieve_a_quote
    intent: Get a quote
    question: How do I look up a quote by its ID?
  - id: update_a_quote_signature_status
    intent: Record a quote signature status
    question: How do I mark a quote as signed or unsigned?
  - id: update_a_quote_signature
    intent: Update a quote signature
    question: Can I change the signature on a quote?
  - id: update_quote_status
    intent: Change a quote's status
    question: How do I accept or decline a quote?
  - id: extend_expiry_date
    intent: Extend a quote's expiry date
    question: Can I give a customer more time to accept a quote?
  - id: retrieve_a_quote_signature_signed_pdf
    intent: Download a signed quote PDF
    question: How do I get the signed copy of a quote as a PDF?
  - id: edit_update_subscription_quote_for_items
    intent: Edit an existing subscription quote
    question: How do I change the items on a subscription quote that already exists?
  - id: list_quotes
    intent: List quotes
    question: Which quotes have been sent to customers?
  phrasing_ops: 25
  slug: chargebee-quotes-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Subscriptions API from Chargebee — 2 operation(s) for subscriptions.
  name: Chargebee Subscriptions API
  phrasing_intents:
  - id: remove_an_advance_invoice_schedules
    intent: Remove an advance invoice schedule
    question: How do I stop a scheduled invoice from being generated for a subscription?
  - id: update_subscription_for_items
    intent: Update a subscription's items
    question: How do I change the items on a subscription?
  - id: remove_coupons
    intent: Remove coupons from a subscription
    question: How do I remove a coupon from a subscription?
  - id: resume_a_subscription
    intent: Resume a suspended subscription
    question: How do I restart a subscription that was suspended?
  - id: cancel_subscription_for_items
    intent: Cancel a subscription for specific items
    question: How do I cancel a subscription for only some of its items?
  - id: regenerate_an_invoice
    intent: Regenerate a subscription invoice
    question: How do I reprint a subscription invoice?
  - id: list_subscriptions
    intent: List subscriptions
    question: Which subscriptions are on a particular plan?
  - id: create_a_subscription
    intent: Create a subscription
    question: How do I create a subscription for a customer?
  phrasing_ops: 54
  slug: chargebee-subscriptions-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Additional Billing Logiqs API from Chargebee — 1 operation(s) for additional billing logiqs.
  name: Chargebee Additional Billing Logiqs API
  phrasing_intents:
  - id: retrieve_additional_billing_logiqs
    intent: Get additional billing logiqs
    question: Can I pull the additional billing logiqs for a customer?
  phrasing_ops: 1
  slug: chargebee-additional-billing-logiqs-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Addresses API from Chargebee — 1 operation(s) for addresses.
  name: Chargebee Addresses API
  phrasing_intents:
  - id: retrieve_an_address
    intent: Get a customer address for a subscription
    question: How do I look up a customer's address on file for a subscription?
  - id: update_an_address
    intent: Update a customer address
    question: How do I change a customer's billing address?
  phrasing_ops: 2
  slug: chargebee-addresses-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Alerts API from Chargebee — 4 operation(s) for alerts.
  name: Chargebee Alerts API
  phrasing_intents:
  - id: retrieve_an_alert
    intent: Get an alert
    question: What is the status of a specific alert?
  - id: update_an_alert
    intent: Update an alert's status or threshold
    question: Can I change the threshold on an existing alert?
  - id: delete_an_alert
    intent: Delete an alert
    question: Can I permanently remove an alert?
  - id: list_alerts
    intent: List alerts
    question: Which alerts are currently active?
  - id: create_an_alert
    intent: Create an alert
    question: How do I create a usage-based alert for a metered feature?
  - id: list_alert_statuses_for_an_alert
    intent: List statuses of an alert
    question: Has a particular alert triggered yet?
  phrasing_ops: 6
  slug: chargebee-alerts-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Attached Items API from Chargebee — 2 operation(s) for attached items.
  name: Chargebee Attached Items API
  phrasing_intents:
  - id: retrieve_an_attached_item_
    intent: Get an attached item
    question: Can I look up an item attached to a subscription?
  - id: update_an_attached_item
    intent: Update an attached item
    question: Can I change the quantity of an item attached to a subscription?
  - id: delete_an_attached_item
    intent: Remove an attached item
    question: Can I detach an item from a subscription?
  phrasing_ops: 3
  slug: chargebee-attached-items-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Batch API from Chargebee — 1 operation(s) for batch.
  name: Chargebee Batch API
  phrasing_intents:
  - id: ingest_usages_in_batch
    intent: Ingest usage events in bulk
    question: How do I send usage events for metered billing in one batch?
  phrasing_ops: 1
  slug: chargebee-batch-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Brand Configurations API from Chargebee — 1 operation(s) for brand configurations.
  name: Chargebee Brand Configurations API
  phrasing_intents:
  - id: retrieve_brand_configurations
    intent: Get the site's branding settings
    question: What colors and logo does my site's checkout use?
  phrasing_ops: 1
  slug: chargebee-brand-configurations-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Business Entities API from Chargebee — 1 operation(s) for business entities.
  name: Chargebee Business Entities API
  phrasing_intents:
  - id: list_the_business_entity_transfers
    intent: List transfers between business entities
    question: Which resources have been transferred between my business entities?
  - id: transfer_resources_to_another_business_entity
    intent: Transfer resources between business entities
    question: How do I move subscriptions from one business entity to another?
  phrasing_ops: 2
  slug: chargebee-business-entities-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Business Profiles API from Chargebee — 1 operation(s) for business profiles.
  name: Chargebee Business Profiles API
  phrasing_intents:
  - id: retrieve_business_profiles
    intent: List business profiles
    question: What business profiles exist on my site?
  phrasing_ops: 1
  slug: chargebee-business-profiles-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Business Rules API from Chargebee — 9 operation(s) for business rules.
  name: Chargebee Business Rules API
  phrasing_intents:
  - id: apply_business_rules
    intent: Evaluate a transaction against business rules
    question: How do I run a payment or subscription through my business rules before saving it?
  - id: delete_a_business_rule_draft
    intent: Delete a business rule draft
    question: How do I discard a business rule draft I'm still editing?
  - id: release_a_business_rule
    intent: Release a business rule draft
    question: How do I publish a business rule draft so it starts evaluating?
  - id: activate_a_business_rule
    intent: Activate a business rule
    question: How do I turn on a business rule that is currently inactive?
  - id: retrieve_a_business_rule_draft
    intent: Get a business rule draft
    question: How do I see the draft of a business rule before releasing it?
  - id: update_a_business_rule_draft
    intent: Update a business rule draft
    question: How do I edit the conditions of a business rule draft?
  - id: delete_a_business_rule
    intent: Delete a business rule
    question: How do I permanently remove a business rule?
  - id: deactivate_a_business_rule
    intent: Deactivate a business rule
    question: How do I turn off a business rule without deleting it?
  phrasing_ops: 11
  slug: chargebee-business-rules-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Business Rulesets API from Chargebee — 8 operation(s) for business rulesets.
  name: Chargebee Business Rulesets API
  phrasing_intents:
  - id: retrieve_a_business_ruleset
    intent: Get a business ruleset
    question: What rules does a particular business ruleset contain?
  - id: update_a_business_ruleset
    intent: Rename or change a business ruleset
    question: How do I rename a business ruleset?
  - id: remove_business_rules_from_a_ruleset
    intent: Remove rules from a business ruleset
    question: Can I take specific rules out of a business ruleset?
  - id: delete_a_business_ruleset
    intent: Delete a business ruleset
    question: How do I permanently delete a business ruleset?
  - id: deactivate_a_business_ruleset
    intent: Deactivate a business ruleset
    question: How do I turn off a business ruleset without deleting it?
  - id: list_rules_in_a_business_ruleset
    intent: List the rules in a business ruleset
    question: Which rules are inside a given business ruleset?
  - id: list_business_rulesets
    intent: List business rulesets
    question: What business rulesets exist on my site?
  - id: create_a_business_ruleset
    intent: Create a business ruleset
    question: How do I create a new business ruleset?
  phrasing_ops: 10
  slug: chargebee-business-rulesets-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Cards API from Chargebee — 1 operation(s) for cards.
  name: Chargebee Cards API
  phrasing_intents:
  - id: retrieve_card_for_a_customer
    intent: Get a customer's stored card
    question: What card is a customer's account set up with?
  phrasing_ops: 1
  slug: chargebee-cards-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Comments API from Chargebee — 3 operation(s) for comments.
  name: Chargebee Comments API
  phrasing_intents:
  - id: delete_a_comment
    intent: Delete a comment
    question: How do I remove a comment posted on a charge?
  - id: retrieve_a_comment
    intent: Get a comment
    question: What does a specific comment on a charge say?
  - id: list_comments
    intent: List comments on an entity
    question: Which comments have been left on a subscription or invoice?
  - id: create_a_comment
    intent: Add a comment to a charge
    question: How do I leave a note on a charge for my team?
  phrasing_ops: 4
  slug: chargebee-comments-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Configurations API from Chargebee — 1 operation(s) for configurations.
  name: Chargebee Configurations API
  phrasing_intents:
  - id: list_site_configurations
    intent: List site configurations
    question: What site configurations are set up on my account?
  phrasing_ops: 1
  slug: chargebee-configurations-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Coupon Codes API from Chargebee — 3 operation(s) for coupon codes.
  name: Chargebee Coupon Codes API
  phrasing_intents:
  - id: list_coupon_codes
    intent: List coupon codes
    question: Which discount codes have been issued to customers?
  - id: create_a_coupon_code_for_a_coupon
    intent: Create a coupon code
    question: How do I generate a unique discount code for a coupon?
  - id: retrieve_a_coupon_code
    intent: Get a coupon code
    question: What are the details of a specific coupon code?
  - id: archive_a_coupon_code
    intent: Archive a coupon code
    question: How do I retire a discount code so it can't be used?
  phrasing_ops: 4
  slug: chargebee-coupon-codes-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Coupon Sets API from Chargebee — 6 operation(s) for coupon sets.
  name: Chargebee Coupon Sets API
  phrasing_intents:
  - id: list_coupon_sets
    intent: List coupon sets
    question: Which coupon sets are available for my site?
  - id: create_a_coupon_set
    intent: Create a coupon set
    question: How do I create a new coupon set?
  - id: update_a_coupon_set
    intent: Update a coupon set
    question: Can I rename an existing coupon set?
  - id: retrieve_a_coupon_set
    intent: Get a coupon set
    question: What coupons are in a particular coupon set?
  - id: add_coupon_codes_to_coupon_set
    intent: Add coupon codes to a coupon set
    question: How do I add new coupon codes to a coupon set?
  - id: delete_unused_coupon_codes
    intent: Delete unused codes from a coupon set
    question: How do I clean out codes that have never been used?
  - id: delete_a_coupon_set
    intent: Delete a coupon set
    question: How do I delete a coupon set?
  phrasing_ops: 7
  slug: chargebee-coupon-sets-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Coupons API from Chargebee — 7 operation(s) for coupons.
  name: Chargebee Coupons API
  phrasing_intents:
  - id: list_coupons
    intent: List coupons
    question: Which coupons are currently active on my site?
  - id: create_a_coupon
    intent: Create a coupon
    question: How do I create a new coupon for a plan or addon?
  - id: update_a_coupon_for_items
    intent: Update a coupon's item constraints
    question: How do I change which items a coupon applies to?
  - id: unarchive_a_coupon
    intent: Unarchive a coupon
    question: How do I bring back a coupon I archived?
  - id: delete_a_coupon
    intent: Delete a coupon
    question: How do I permanently delete a coupon?
  - id: copy_a_coupon
    intent: Copy a coupon from another site
    question: How do I copy a coupon from a different site?
  - id: retrieve_a_coupon
    intent: Get a coupon
    question: What are the details of a specific coupon?
  - id: update_a_coupon
    intent: Update a coupon
    question: How do I change the discount amount on an existing coupon?
  phrasing_ops: 9
  slug: chargebee-coupons-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Credit Notes API from Chargebee — 14 operation(s) for credit notes.
  name: Chargebee Credit Notes API
  phrasing_intents:
  - id: record_refund_for_a_credit_note
    intent: Record a refund against a credit note
    question: How do I record a refund against a credit note?
  - id: import_credit_note
    intent: Import a credit note
    question: Can I import a credit note from my own system?
  - id: delete_a_credit_note
    intent: Delete a credit note
    question: Can I delete a credit note?
  - id: retrieve_credit_note_as_pdf
    intent: Download a credit note as a PDF
    question: How do I download a credit note as a PDF?
  - id: send_an_einvoice_for_credit_notes
    intent: Send an e-invoice for a credit note
    question: Can I send an e-invoice for a credit note?
  - id: void_a_credit_note
    intent: Void a credit note
    question: Can I void a credit note?
  - id: refund_a_credit_note
    intent: Refund a credit note
    question: How do I refund a credit note?
  - id: list_credit_notes
    intent: List credit notes
    question: Which credit notes have been issued?
  phrasing_ops: 15
  slug: chargebee-credit-notes-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Credit Units API from Chargebee — 4 operation(s) for credit units.
  name: Chargebee Credit Units API
  phrasing_intents:
  - id: list_credit_units
    intent: List credit units
    question: Which credit units are set up in my Chargebee site?
  - id: create_a_credit_unit
    intent: Create a credit unit
    question: How do I add a new credit unit for a product?
  - id: archive_a_credit_unit
    intent: Archive a credit unit
    question: How do I retire a credit unit I no longer use?
  - id: update_a_credit_unit
    intent: Update a credit unit
    question: Can I rename an existing credit unit?
  - id: reactivate_a_credit_unit
    intent: Reactivate a credit unit
    question: How do I bring back a credit unit I archived?
  phrasing_ops: 5
  slug: chargebee-credit-units-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Csv Tax Rules API from Chargebee — 1 operation(s) for csv tax rules.
  name: Chargebee Csv Tax Rules API
  phrasing_intents:
  - id: taxes_csv_import
    intent: Import tax rules from a CSV
    question: How do I load a CSV of tax rules into Chargebee?
  phrasing_ops: 1
  slug: chargebee-csv-tax-rules-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Currencies API from Chargebee — 5 operation(s) for currencies.
  name: Chargebee Currencies API
  phrasing_intents:
  - id: add_schedule
    intent: Schedule a manual exchange rate for a currency
    question: How do I set a manual exchange rate for a currency that will take effect at a future date?
  - id: add_a_new_currency
    intent: Add a new currency to the site
    question: How do I add a new currency to my Chargebee site?
  - id: retrieve_a_currency
    intent: Get a currency's settings
    question: What forex type and manual rate does a currency use?
  - id: update_a_currency
    intent: Change a currency's forex type or manual rate
    question: How do I switch an existing currency to manual forex rates?
  - id: remove_schedule
    intent: Remove a scheduled exchange rate for a currency
    question: How do I cancel a scheduled manual exchange rate for a currency?
  - id: list_currencies
    intent: List all currencies on the site
    question: Which currencies are enabled on my site?
  phrasing_ops: 6
  slug: chargebee-currencies-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Differential Prices API from Chargebee — 3 operation(s) for differential prices.
  name: Chargebee Differential Prices API
  phrasing_intents:
  - id: delete_a_differential_price
    intent: Delete a differential price
    question: How do I remove a differential price for a specific item price?
  - id: list_differential_prices
    intent: List differential prices
    question: Which differential prices are set up for an item?
  - id: retrieve_a_differential_price
    intent: Get a differential price
    question: What price tiers and periods does a differential price use?
  - id: update_a_differential_price
    intent: Update a differential price
    question: How do I change the price of a differential price?
  phrasing_ops: 4
  slug: chargebee-differential-prices-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Disputes API from Chargebee — 2 operation(s) for disputes.
  name: Chargebee Disputes API
  phrasing_intents:
  - id: retrieve_a_dispute
    intent: Get a chargeback dispute
    question: What are the details of a chargeback dispute?
  - id: list_disputes
    intent: List chargeback disputes
    question: Which chargeback disputes do I have?
  phrasing_ops: 2
  slug: chargebee-disputes-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Einvoices API from Chargebee — 2 operation(s) for einvoices.
  name: Chargebee Einvoices API
  phrasing_intents:
  - id: list_e-invoices
    intent: List e-invoices
    question: Can I list e-invoices issued to a particular customer?
  - id: retrieve_an_e-invoice
    intent: Retrieve an e-invoice
    question: Can I fetch one e-invoice by its ID?
  phrasing_ops: 2
  slug: chargebee-einvoices-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Entitlements API from Chargebee — 1 operation(s) for entitlements.
  name: Chargebee Entitlements API
  phrasing_intents:
  - id: list_all_entitlements
    intent: List entitlements
    question: Which entitlements are granted to users?
  - id: upsert_or_remove_entitlements_for_a_feature
    intent: Set or remove feature entitlements
    question: How do I give a customer a feature entitlement with a reason?
  phrasing_ops: 2
  slug: chargebee-entitlements-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Estimates API from Chargebee — 9 operation(s) for estimates.
  name: Chargebee Estimates API
  phrasing_intents:
  - id: estimate_for_creating_a_customer_and_subscription
    intent: Estimate a new customer and subscription
    question: How much will a new customer pay for a subscription with a coupon?
  - id: estimates_for_payment_schedules
    intent: Estimate a payment schedule
    question: What does a one-time payment schedule look like for an invoice?
  - id: create_invoice_for_items_estimate
    intent: Estimate an invoice from items
    question: How much would an invoice be if I add a coupon and charges?
  - id: gift_subscription_estimate_for_items
    intent: Estimate a gift subscription from items
    question: How much would a gift subscription cost for someone else?
  - id: estimate_for_updating_a_subscription
    intent: Estimate changes to an existing subscription
    question: What will a customer pay if I change their subscription items?
  - id: update_subscription_estimate
    intent: Estimate addon changes to a subscription
    question: How do I estimate adding or removing event-based addons?
  - id: gift_subscription_estimate
    intent: Estimate a gift subscription
    question: How much would a gift subscription cost for a friend?
  - id: create_subscription_estimate
    intent: Estimate a new subscription
    question: How much will a new subscription cost with its addons?
  phrasing_ops: 9
  slug: chargebee-estimates-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Events API from Chargebee — 2 operation(s) for events.
  name: Chargebee Events API
  phrasing_intents:
  - id: list_events
    intent: List Chargebee events
    question: What events have happened in my Chargebee site?
  - id: retrieve_an_event
    intent: Retrieve an event
    question: How do I look up one event by its ID?
  phrasing_ops: 2
  slug: chargebee-events-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Exports API from Chargebee — 19 operation(s) for exports.
  name: Chargebee Exports API
  phrasing_intents:
  - id: export_customers
    intent: Export customer records
    question: How do I pull all my customer records for a data export?
  - id: export_attached_items
    intent: Export attached items
    question: How do I export the items attached to a subscription?
  - id: export_transactions
    intent: Export transaction records
    question: How do I export all transactions for a customer?
  - id: export_subscription_ramps
    intent: Export subscription ramp records
    question: How do I export the ramped price history for a subscription?
  - id: export_differential_price
    intent: Export differential pricing records
    question: How do I export the differential pricing for an item?
  - id: export_item_families
    intent: Export item families
    question: How do I export the item families and their items?
  - id: export_invoices
    intent: Export invoice records
    question: How do I export all invoices for a customer?
  - id: retrieve_an_export
    intent: Get an export
    question: How do I check the status of an export I requested?
  phrasing_ops: 19
  slug: chargebee-exports-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Features API from Chargebee — 7 operation(s) for features.
  name: Chargebee Features API
  phrasing_intents:
  - id: list_features
    intent: List features
    question: What features are available in my Chargebee site?
  - id: create_a_feature
    intent: Create a feature
    question: How do I add a new feature to a product?
  - id: delete_a_feature
    intent: Delete a feature
    question: How do I permanently delete a feature?
  - id: retrieve_a_feature
    intent: Get a feature
    question: What is the name and description of a feature?
  - id: update_a_feature
    intent: Update a feature
    question: How do I rename an existing feature?
  - id: archive_a_feature
    intent: Archive a feature
    question: How do I archive a feature so it's no longer available?
  - id: activate_a_feature
    intent: Activate a feature
    question: How do I turn a feature back on after archiving it?
  - id: reactivate_a_feature
    intent: Reactivate a feature
    question: Can I reactivate a feature that was previously archived?
  phrasing_ops: 10
  slug: chargebee-features-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Full Exports API from Chargebee — 1 operation(s) for full exports.
  name: Chargebee Full Exports API
  phrasing_intents:
  - id: retrieve_full_export_status
    intent: Check a full export's status
    question: Has my full export for a table finished?
  phrasing_ops: 1
  slug: chargebee-full-exports-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Gifts API from Chargebee — 6 operation(s) for gifts.
  name: Chargebee Gifts API
  phrasing_intents:
  - id: create_a_gift_subscription_for_items
    intent: Create a gift subscription for items
    question: Can I gift a subscription with several items to someone?
  - id: cancel_a_gift
    intent: Cancel a gift
    question: How do I cancel a gift that was sent to a customer?
  - id: update_a_gift
    intent: Update a gift
    question: Can I change the receiver of a gift after it is sent?
  - id: list_gifts
    intent: List gifts
    question: Which gifts have I sent out?
  - id: create_a_gift
    intent: Create a gift
    question: How do I send a gift subscription to a friend?
  - id: retrieve_a_gift
    intent: Get a gift
    question: What are the details of a specific gift?
  - id: claim_a_gift
    intent: Claim a gift
    question: Can a recipient claim a gift they received?
  phrasing_ops: 7
  slug: chargebee-gifts-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Grant Blocks API from Chargebee — 1 operation(s) for grant blocks.
  name: Chargebee Grant Blocks API
  phrasing_intents:
  - id: list_grant_blocks
    intent: List grant blocks on a subscription
    question: What grant blocks have been applied to a subscription?
  phrasing_ops: 1
  slug: chargebee-grant-blocks-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Hosted Pages API from Chargebee — 22 operation(s) for hosted pages.
  name: Chargebee Hosted Pages API
  phrasing_intents:
  - id: checkout_charge-items_and_one-time_charges
    intent: Checkout one-time charges and items
    question: How do I collect one-time charges for a customer's cart?
  - id: update_payment_method
    intent: Update a customer's payment method
    question: How does a customer change their saved card?
  - id: update_card
    intent: Update a customer's card
    question: Can a customer replace their saved card on file?
  - id: extend_subscription
    intent: Extend a subscription
    question: How do I renew a subscription for a set number of billing cycles?
  - id: notify_an_event
    intent: Notify a hosted page event
    question: Can I send a custom event to a hosted checkout page?
  - id: checkout_gift_subscription_for_items
    intent: Gift a subscription for items
    question: How do I gift a subscription to someone else?
  - id: list_hosted_pages
    intent: List hosted pages
    question: Which hosted checkout pages exist on my site?
  - id: create_a_hosted_page_to_view_boleto_vouchers
    intent: View a Boleto payment voucher
    question: How does a customer view a Boleto payment voucher?
  phrasing_ops: 22
  slug: chargebee-hosted-pages-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The In App Subscriptions API from Chargebee — 4 operation(s) for in app subscriptions.
  name: Chargebee In App Subscriptions API
  phrasing_intents:
  - id: retrieve_store_subscription
    intent: Retrieve an in-app store subscription
    question: How do I look up a subscription a user bought in the app store?
  - id: import_receipt
    intent: Import an in-app purchase receipt
    question: How do I import an app store receipt to create a subscription?
  - id: import_subscription_without_receipt
    intent: Import an in-app subscription from a subscription object
    question: Can I import an in-app subscription without a receipt?
  - id: process_purchase_command
    intent: Process an in-app purchase command
    question: How do I process an in-app purchase command from a receipt?
  phrasing_ops: 4
  slug: chargebee-in-app-subscriptions-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Item Families API from Chargebee — 3 operation(s) for item families.
  name: Chargebee Item Families API
  phrasing_intents:
  - id: delete_an_item_family
    intent: Delete an item family
    question: How do I delete an item family?
  - id: list_item_families
    intent: List item families
    question: Which item families exist on my site?
  - id: create_an_item_family
    intent: Create an item family
    question: How do I group items into a family?
  - id: retrieve_an_item_family
    intent: Retrieve an item family
    question: What are the details of one item family?
  - id: update_an_item_family
    intent: Update an item family
    question: How do I rename an item family?
  phrasing_ops: 5
  slug: chargebee-item-families-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Item Prices API from Chargebee — 6 operation(s) for item prices.
  name: Chargebee Item Prices API
  phrasing_intents:
  - id: retrieve_an_item_price
    intent: Get an item price
    question: What is the price and period of a given item price?
  - id: update_an_item_price
    intent: Update an item price
    question: How do I change the price of an existing item price?
  - id: delete_an_item_price
    intent: Delete an item price
    question: How do I remove an item price?
  - id: list_applicable_item_prices_for_a_plan-item_price
    intent: List item prices applicable to a plan-item price
    question: Which item prices can be added to a plan-item price?
  - id: list_applicable_items_for_a_plan-item_price
    intent: List items a plan-item price applies to
    question: What items does a plan-item price apply to?
  - id: list_item_prices
    intent: List item prices
    question: What item prices are set up in my site?
  - id: create_an_item_price
    intent: Create an item price
    question: How do I add a new price for an item?
  - id: create_a_differential_price
    intent: Create a differential price
    question: How do I create a price that differs from a parent item price?
  phrasing_ops: 8
  slug: chargebee-item-prices-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Ledger Account Balances API from Chargebee — 1 operation(s) for ledger account balances.
  name: Chargebee Ledger Account Balances API
  phrasing_intents:
  - id: list_ledger_account_balances
    intent: List ledger account balances for a subscription
    question: What are the ledger account balances for a subscription?
  phrasing_ops: 1
  slug: chargebee-ledger-account-balances-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Ledger Operations API from Chargebee — 7 operation(s) for ledger operations.
  name: Chargebee Ledger Operations API
  phrasing_intents:
  - id: release_authorization
    intent: Release a hold on an authorization
    question: Can I undo a hold on a customer's funds that I no longer need?
  - id: capture
    intent: Capture an amount on a subscription unit
    question: How do I capture an amount against a subscription unit in the ledger?
  - id: allocate
    intent: Allocate funds to a subscription unit
    question: How do I allocate funds to a subscription unit for a limited time?
  - id: authorize
    intent: Authorize a payment
    question: How do I authorize a payment for a subscription?
  - id: list_ledger_operations
    intent: List ledger operations for a subscription
    question: What ledger operations have been run on a subscription?
  - id: capture_authorization
    intent: Capture an existing authorization
    question: How do I capture an authorization that was already authorized but not yet captured?
  - id: retrieve_ledger_operation
    intent: Get a ledger operation
    question: How do I look up one ledger operation by its ID?
  phrasing_ops: 7
  slug: chargebee-ledger-operations-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Metered Features API from Chargebee — 4 operation(s) for metered features.
  name: Chargebee Metered Features API
  phrasing_intents:
  - id: reactivate_a_metered_feature
    intent: Reactivate a metered feature
    question: How do I turn a metered feature back on after it was deactivated?
  - id: delete_a_metered_feature
    intent: Delete a metered feature
    question: How do I permanently remove a metered feature from my site?
  - id: create_a_metered_feature
    intent: Create a metered feature
    question: How do I add a new metered feature to track usage?
  - id: archive_a_metered_feature
    intent: Archive a metered feature
    question: How do I archive a metered feature without deleting it?
  phrasing_ops: 4
  slug: chargebee-metered-features-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Meters API from Chargebee — 1 operation(s) for meters.
  name: Chargebee Meters API
  phrasing_intents:
  - id: list_all_available_meters
    intent: List meters available for metered billing
    question: Which meters can I bill usage against?
  phrasing_ops: 1
  slug: chargebee-meters-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Non Subscriptions API from Chargebee — 1 operation(s) for non subscriptions.
  name: Chargebee Non Subscriptions API
  phrasing_intents:
  - id: one_time_purchase
    intent: Make a one-time purchase
    question: How do I sell a one-time product to a customer?
  phrasing_ops: 1
  slug: chargebee-non-subscriptions-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Offer Events API from Chargebee — 1 operation(s) for offer events.
  name: Chargebee Offer Events API
  phrasing_intents:
  - id: create_an_offer_event
    intent: Record a personalized offer event
    question: How do I track a customer's acceptance of a personalized offer?
  phrasing_ops: 1
  slug: chargebee-offer-events-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Offer Fulfillments API from Chargebee — 2 operation(s) for offer fulfillments.
  name: Chargebee Offer Fulfillments API
  phrasing_intents:
  - id: create_an_offer_fulfillment
    intent: Fulfill a personalized offer for a customer
    question: How do I redeem a personalized offer for a customer?
  - id: retrieve_an_offer_fulfillment
    intent: Get a personalized offer fulfillment
    question: Has a customer already redeemed a personalized offer?
  - id: update_an_offer_fulfillment
    intent: Update an offer fulfillment status
    question: Can I mark an offer fulfillment as failed?
  phrasing_ops: 3
  slug: chargebee-offer-fulfillments-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Omnichannel One Time Orders API from Chargebee — 2 operation(s) for omnichannel one time orders.
  name: Chargebee Omnichannel One Time Orders API
  phrasing_intents:
  - id: list_omnichannel_one_time_orders
    intent: List one-time omnichannel orders
    question: Which one-time orders have come in through the omnichannel checkout?
  - id: retrieve_an_omnichannel_one_time_order
    intent: Get an omnichannel one-time order
    question: What are the details of one of my omnichannel one-time orders?
  phrasing_ops: 2
  slug: chargebee-omnichannel-one-time-orders-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Omnichannel Subscription Items API from Chargebee — 1 operation(s) for omnichannel subscription items.
  name: Chargebee Omnichannel Subscription Items API
  phrasing_intents:
  - id: list_scheduled_changes_for_omnichannel_subscription_item
    intent: List scheduled changes for an omnichannel subscription item
    question: What changes are scheduled for an omnichannel subscription item?
  phrasing_ops: 1
  slug: chargebee-omnichannel-subscription-items-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Omnichannel Subscriptions API from Chargebee — 4 operation(s) for omnichannel subscriptions.
  name: Chargebee Omnichannel Subscriptions API
  phrasing_intents:
  - id: move_an_omnichannel_subscription
    intent: Move an omnichannel subscription
    question: How do I move an omnichannel subscription to another customer?
  - id: retrieve_an_omnichannel_subscription
    intent: Get an omnichannel subscription
    question: What does a single omnichannel subscription record contain?
  - id: list_omnichannel_transactions_of_an_omnichannel_subscription
    intent: List transactions of an omnichannel subscription
    question: What transactions have been recorded on an omnichannel subscription?
  - id: list_omnichannel_subscriptions
    intent: List omnichannel subscriptions
    question: Which omnichannel subscriptions exist in my site?
  phrasing_ops: 4
  slug: chargebee-omnichannel-subscriptions-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Payment Intents API from Chargebee — 2 operation(s) for payment intents.
  name: Chargebee Payment Intents API
  phrasing_intents:
  - id: retrieve_a_payment_intent
    intent: Get a payment intent
    question: What is the status of a payment intent I created?
  - id: update_a_payment_intent
    intent: Update a payment intent
    question: Can I change the amount or currency of an existing payment intent?
  - id: create_a_payment_intent
    intent: Create a payment intent
    question: How do I create a payment intent for a customer?
  phrasing_ops: 3
  slug: chargebee-payment-intents-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Payment Schedule Schemes API from Chargebee — 3 operation(s) for payment schedule schemes.
  name: Chargebee Payment Schedule Schemes API
  phrasing_intents:
  - id: retrieve_a_payment_schedule_scheme
    intent: Get a payment schedule scheme
    question: How do I look up one payment schedule scheme by its ID?
  - id: list_payment_schedule_schemes
    intent: List payment schedule schemes
    question: Which payment schedule schemes are available?
  - id: create_a_payment_schedule_scheme
    intent: Create a payment schedule scheme
    question: How do I create a scheme that splits payments into a number of schedules?
  - id: delete_a_payment_schedule_scheme
    intent: Delete a payment schedule scheme
    question: How do I delete a payment schedule scheme?
  phrasing_ops: 4
  slug: chargebee-payment-schedule-schemes-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Payment Schedules API from Chargebee — 1 operation(s) for payment schedules.
  name: Chargebee Payment Schedules API
  phrasing_intents:
  - id: list_payment_schedules
    intent: List payment schedules
    question: Which payment schedules are set up for a subscription?
  phrasing_ops: 1
  slug: chargebee-payment-schedules-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Payment Sources API from Chargebee — 18 operation(s) for payment sources.
  name: Chargebee Payment Sources API
  phrasing_intents:
  - id: create_using_permanent_token
    intent: Add a payment source from a permanent token
    question: How do I save a card to a customer using a permanent token?
  - id: delete_a_payment_source
    intent: Delete a payment source
    question: How do I remove a saved card or bank account from a customer?
  - id: create_a_card_payment_source
    intent: Add a card to a customer
    question: How do I save a credit card to a customer's profile?
  - id: list_gateway_payment_method_tokens_for_a_payment_source
    intent: List gateway tokens for a payment source
    question: Which gateway tokens exist for a saved card or bank account?
  - id: verify_bank_account_payment_source
    intent: Verify a bank account with micro-deposits
    question: How do I verify a customer's bank account with two small deposits?
  - id: list_payment_sources
    intent: List a customer's saved payment sources
    question: Which cards and bank accounts are saved to a customer?
  - id: export_payment_source
    intent: Export a payment source to a gateway
    question: How do I export a saved card to a gateway account?
  - id: create_using_payment_intent
    intent: Add a payment source from a payment intent
    question: How do I save a card a customer just paid with?
  phrasing_ops: 18
  slug: chargebee-payment-sources-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Payment Vouchers API from Chargebee — 2 operation(s) for payment vouchers.
  name: Chargebee Payment Vouchers API
  phrasing_intents:
  - id: retrieve_voucher_data
    intent: Get a payment voucher
    question: How do I look up a payment voucher by its ID?
  - id: create_a_voucher_for_the_customer_to_initiate_payment
    intent: Create a payment voucher for a customer
    question: How do I give a customer a voucher so they can pay?
  phrasing_ops: 2
  slug: chargebee-payment-vouchers-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Pc2 Migration Item Families API from Chargebee — 3 operation(s) for pc2 migration item families.
  name: Chargebee Pc2 Migration Item Families API
  phrasing_intents:
  - id: delete_draft_family
    intent: Delete a draft item family
    question: How do I delete a draft item family before it goes live?
  - id: retrieve_a_pc2_migration_item_family
    intent: Get a draft item family
    question: Can I check which items belong to a draft item family?
  - id: update_a_pc2_migration_item_family
    intent: Update a PC2 migration item family
    question: How do I rename or change the description of an item family in a PC2 migration?
  - id: list_pc2_migration_item_families
    intent: List item families for a PC2 migration
    question: Which item families exist for my PC2 migration?
  - id: create_a_pc2_migration_item_family
    intent: Create an item family for a PC2 migration
    question: How do I create a new item family to group items for a PC2 migration?
  phrasing_ops: 5
  slug: chargebee-pc2-migration-item-families-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Pc2 Migration Item Prices API from Chargebee — 3 operation(s) for pc2 migration item prices.
  name: Chargebee Pc2 Migration Item Prices API
  phrasing_intents:
  - id: list_pc2_migration_item_prices
    intent: List item prices for a PC2 migration
    question: Which item prices were imported for a PC2 migration?
  - id: delete_draft_item_price
    intent: Delete a draft item price
    question: How do I remove a draft item price from a PC2 migration?
  - id: retrieve_a_pc2_migration_item_price
    intent: Look up a PC2 migration item price
    question: What's the price of a product or plan during the PC2 migration?
  - id: update_a_pc2_migration_item_price
    intent: Update a PC2 migration item price
    question: Can I change the price of an item imported into a PC2 migration?
  phrasing_ops: 4
  slug: chargebee-pc2-migration-item-prices-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Pc2 Migration Items API from Chargebee — 4 operation(s) for pc2 migration items.
  name: Chargebee Pc2 Migration Items API
  phrasing_intents:
  - id: retrieve_a_pc2_migration_item
    intent: Get a PC2 migration item
    question: What does a particular PC2 migration item contain?
  - id: update_a_pc2_migration_item
    intent: Update a PC2 migration item
    question: How do I change the price or name of a PC2 migration item?
  - id: delete_draft_item
    intent: Delete a draft PC2 migration item
    question: How do I remove a draft migration item I created by mistake?
  - id: list_pc2_migration_items
    intent: List PC2 migration items in a family
    question: Which PC2 migration items exist in a given family?
  - id: create_a_pc2_migration_item
    intent: Create a PC2 migration item
    question: How do I add a new product to a PC2 migration?
  - id: applicable_items_a_pc2_migration_item
    intent: List PC2 migration items for a migration
    question: Which items apply to a given PC2 migration?
  phrasing_ops: 6
  slug: chargebee-pc2-migration-items-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Pc2 Migrations API from Chargebee — 4 operation(s) for pc2 migrations.
  name: Chargebee Pc2 Migrations API
  phrasing_intents:
  - id: contact_support_a_pc2_migration
    intent: Contact support about a PC2 migration
    question: How do I ask Chargebee support to help with a PC2 migration?
  - id: retrieve_a_pc2_migration
    intent: Get a PC2 migration
    question: What is the status of a PC2 migration?
  - id: create_a_pc2_migration
    intent: Start a PC2 migration
    question: How do I start a PC2 migration for a customer?
  - id: initiate_a_pc2_migration
    intent: Initiate a PC2 migration
    question: How do I kick off a PC2 migration that is ready to go?
  phrasing_ops: 4
  slug: chargebee-pc2-migrations-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Personalized Offers API from Chargebee — 1 operation(s) for personalized offers.
  name: Chargebee Personalized Offers API
  phrasing_intents:
  - id: list_personalized_offers
    intent: List personalized offers for a customer
    question: What personalized offers are available to a particular customer?
  phrasing_ops: 1
  slug: chargebee-personalized-offers-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Portal Sessions API from Chargebee — 4 operation(s) for portal sessions.
  name: Chargebee Portal Sessions API
  phrasing_intents:
  - id: create_a_portal_session
    intent: Create a customer portal session
    question: How do I give a customer a link to their billing portal?
  - id: activate_a_portal_session
    intent: Activate a portal session with a token
    question: How do I finish logging in to a customer portal session?
  - id: logout_a_portal_session
    intent: Log out a portal session
    question: How do I log a customer out of their portal session?
  - id: retrieve_a_portal_session
    intent: Check a portal session
    question: Is a customer's portal session still active?
  phrasing_ops: 4
  slug: chargebee-portal-sessions-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Price Variants API from Chargebee — 3 operation(s) for price variants.
  name: Chargebee Price Variants API
  phrasing_intents:
  - id: delete_a_price_variant
    intent: Delete a price variant
    question: How do I remove a price variant I no longer use?
  - id: list_price_variants
    intent: List price variants
    question: Which price variants are defined in my site?
  - id: create_a_price_variant
    intent: Create a price variant
    question: How do I add a new price variant for a product?
  - id: retrieve_a_price_variant
    intent: Get a price variant
    question: What attributes and status does a specific price variant have?
  - id: update_a_price_variant
    intent: Update a price variant
    question: How do I change the status of a price variant?
  phrasing_ops: 5
  slug: chargebee-price-variants-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Pricing Page Sessions API from Chargebee — 2 operation(s) for pricing page sessions.
  name: Chargebee Pricing Page Sessions API
  phrasing_intents:
  - id: create_pricing_page_for_existing_subscription
    intent: Create a pricing page for an existing subscription
    question: How do I send a customer to a pricing page for a subscription they already have?
  - id: create_pricing_page_for_new_subscription
    intent: Create a pricing page for a new subscription
    question: How do I let a new customer choose a plan through a pricing page?
  phrasing_ops: 2
  slug: chargebee-pricing-page-sessions-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Products API from Chargebee — 5 operation(s) for products.
  name: Chargebee Products API
  phrasing_intents:
  - id: retrieve_a_product
    intent: Get a product
    question: How do I look up one product by its ID?
  - id: update_a_product
    intent: Update a product
    question: Can I rename a product or change its description?
  - id: delete_a_product
    intent: Delete a product
    question: How do I delete a product I no longer sell?
  - id: add_remove_or_update_options_for_the_product
    intent: Add, remove or update a product's options
    question: Can I add new options to an existing product?
  - id: list_products
    intent: List products
    question: Which products are active in my catalog?
  - id: create_a_product
    intent: Create a product
    question: How do I add a new product to my catalog?
  - id: list_product_variants
    intent: List a product's variants
    question: What variants exist for a given product?
  - id: create_a_product_variant
    intent: Create a product variant
    question: How do I add a variant to an existing product?
  phrasing_ops: 8
  slug: chargebee-products-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Promotional Credits API from Chargebee — 5 operation(s) for promotional credits.
  name: Chargebee Promotional Credits API
  phrasing_intents:
  - id: retrieve_a_promotional_credit
    intent: Get a promotional credit
    question: How do I look up one promotional credit by its ID?
  - id: list_promotional_credits
    intent: List promotional credits
    question: Which promotional credits exist on my site?
  - id: deduct_promotional_credits
    intent: Deduct promotional credits from a customer
    question: How do I spend promotional credits on a customer's account?
  - id: set_promotional_credits
    intent: Replace a customer's promotional credits
    question: How do I replace a customer's promotional credits with a new amount?
  - id: add_promotional_credits
    intent: Add promotional credits to a customer
    question: How do I top up a customer's promotional credits?
  phrasing_ops: 5
  slug: chargebee-promotional-credits-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Promotional Grants API from Chargebee — 1 operation(s) for promotional grants.
  name: Chargebee Promotional Grants API
  phrasing_intents:
  - id: create_promotional_grant
    intent: Give a promotional credit grant
    question: How do I give a customer a promotional credit that expires?
  phrasing_ops: 1
  slug: chargebee-promotional-grants-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Purchases API from Chargebee — 2 operation(s) for purchases.
  name: Chargebee Purchases API
  phrasing_intents:
  - id: create_a_purchase
    intent: Buy items for a customer
    question: How do I charge a customer for a purchase right now?
  - id: estimates_for_purchase
    intent: Estimate a purchase's cost
    question: What would a purchase cost before I charge the customer?
  phrasing_ops: 2
  slug: chargebee-purchases-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Ramps API from Chargebee — 4 operation(s) for ramps.
  name: Chargebee Ramps API
  phrasing_intents:
  - id: retrieve_a_ramp
    intent: Get one ramp's details
    question: What limits and status does a ramp on a subscription have?
  - id: list_ramps
    intent: List ramps on a subscription
    question: How do I see all ramps applied to a subscription?
  - id: update_a_subscription_ramp
    intent: Change a ramp on a subscription
    question: How do I change a ramp on a subscription?
  - id: delete_a_ramp
    intent: Delete a ramp on a subscription
    question: How do I remove a ramp from a subscription?
  phrasing_ops: 4
  slug: chargebee-ramps-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Recorded Purchases API from Chargebee — 2 operation(s) for recorded purchases.
  name: Chargebee Recorded Purchases API
  phrasing_intents:
  - id: retrieve_a_recorded_purchase
    intent: Get a recorded purchase
    question: How do I look up a purchase I recorded through the app store?
  - id: record_a_purchase
    intent: Record an app store purchase
    question: How do I record an Apple App Store purchase for a customer?
  phrasing_ops: 2
  slug: chargebee-recorded-purchases-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Resource Migrations API from Chargebee — 1 operation(s) for resource migrations.
  name: Chargebee Resource Migrations API
  phrasing_intents:
  - id: retrieve_latest_migration_details
    intent: Get the latest migration for an entity
    question: What is the latest migration status for a customer or subscription?
  phrasing_ops: 1
  slug: chargebee-resource-migrations-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Rules API from Chargebee — 1 operation(s) for rules.
  name: Chargebee Rules API
  phrasing_intents:
  - id: retrieve_rule_data
    intent: Get the data of a rule
    question: How do I see the data behind a rule?
  phrasing_ops: 1
  slug: chargebee-rules-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Site Migration Details API from Chargebee — 1 operation(s) for site migration details.
  name: Chargebee Site Migration Details API
  phrasing_intents:
  - id: list_site_migration_details
    intent: List site migration details
    question: Which sites are currently being migrated?
  phrasing_ops: 1
  slug: chargebee-site-migration-details-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Subscription Settings API from Chargebee — 1 operation(s) for subscription settings.
  name: Chargebee Subscription Settings API
  phrasing_intents:
  - id: retrieve_subscription_settings
    intent: Get subscription settings
    question: What subscription settings are configured for my site?
  phrasing_ops: 1
  slug: chargebee-subscription-settings-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Third Party Configurations API from Chargebee — 2 operation(s) for third party configurations.
  name: Chargebee Third Party Configurations API
  phrasing_intents:
  - id: retrieve_integration_details_without_auth
    intent: Get third-party integration details without auth
    question: How do I read the configuration of a third-party integration without sending credentials?
  - id: retrieve_integration_details
    intent: Get third-party integration details
    question: What configuration is set up for a third-party integration?
  - id: update_third_party_configuration_details
    intent: Update a third-party integration's configuration
    question: How do I change the configuration of a third-party integration?
  phrasing_ops: 3
  slug: chargebee-third-party-configurations-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Third Party Entity Mappings API from Chargebee — 4 operation(s) for third party entity mappings.
  name: Chargebee Third Party Entity Mappings API
  phrasing_intents:
  - id: retrieve_a_third_party_entity
    intent: Look up one third-party entity mapping
    question: How do I find the third-party mapping for a customer or product?
  - id: lists_all_tpm_resources
    intent: List all third-party entity mappings
    question: What third-party entity mappings exist across all integrations?
  - id: update_a_third_party_entity_mapping
    intent: Update a third-party entity mapping
    question: How do I change the status of a third-party entity mapping?
  - id: list_third_party_entity_mappings
    intent: List third-party entity mappings
    question: Which third-party integrations are mapped to my chargebee entities?
  phrasing_ops: 4
  slug: chargebee-third-party-entity-mappings-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Third Party Sync Details API from Chargebee — 3 operation(s) for third party sync details.
  name: Chargebee Third Party Sync Details API
  phrasing_intents:
  - id: retrieve_sync_details
    intent: Get a third-party sync detail
    question: How do I see the status of a third-party sync detail?
  - id: update_sync_details
    intent: Update a third-party sync detail
    question: How do I mark a third-party sync detail as failed?
  - id: create_new_sync_details
    intent: Create a third-party sync detail
    question: How do I record a new third-party sync detail?
  - id: retrieve_latest_sync_details
    intent: Get the latest sync details for an integration
    question: What is the most recent sync status for a third-party integration?
  phrasing_ops: 4
  slug: chargebee-third-party-sync-details-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Time Machines API from Chargebee — 3 operation(s) for time machines.
  name: Chargebee Time Machines API
  phrasing_intents:
  - id: retrieve_a_time_machine
    intent: Get a time machine
    question: What does a particular time machine contain?
  - id: travel_forward
    intent: Travel a time machine forward
    question: How do I move a time machine to a future point in time?
  - id: start_afresh
    intent: Reset a time machine to a genesis time
    question: How do I wipe a time machine clean and start over?
  phrasing_ops: 3
  slug: chargebee-time-machines-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Tp Site Users API from Chargebee — 3 operation(s) for tp site users.
  name: Chargebee Tp Site Users API
  phrasing_intents:
  - id: list_users_for_a_tp_site_user
    intent: List users for a TP site user
    question: Which users are linked to a given TP site user?
  - id: pay_now_enable_live
    intent: Enable Pay Now for a TP site user
    question: How do I enable Pay Now for a hosted page on a TP site user?
  - id: list_guests_for_a_tp_site_user
    intent: List guests for a TP site user
    question: Which guests are linked to a TP site user?
  phrasing_ops: 3
  slug: chargebee-tp-site-users-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Transactions API from Chargebee — 9 operation(s) for transactions.
  name: Chargebee Transactions API
  phrasing_intents:
  - id: list_transactions
    intent: List payment transactions
    question: Which transactions were charged to a customer's card?
  - id: reconcile_transaction
    intent: Reconcile a transaction with the gateway
    question: How do I mark a transaction as reconciled so it matches my bank?
  - id: retrieve_a_transaction
    intent: Get a transaction
    question: What was the amount and status of a specific transaction?
  - id: refund_a_payment
    intent: Refund a transaction
    question: How do I refund a customer's transaction?
  - id: record_an_offline_refund
    intent: Record an offline refund
    question: How do I record a refund that was paid out offline?
  - id: void_an_authorization_transaction
    intent: Void an authorization
    question: How do I void an authorization that hasn't been captured?
  - id: sync_transaction_status
    intent: Sync a transaction's status with the gateway
    question: How do I update a transaction's status to match the gateway?
  - id: create_an_authorization_payment
    intent: Authorize a payment
    question: How do I authorize a card payment without capturing it?
  phrasing_ops: 9
  slug: chargebee-transactions-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Unbilled Charges API from Chargebee — 5 operation(s) for unbilled charges.
  name: Chargebee Unbilled Charges API
  phrasing_intents:
  - id: delete_an_unbilled_charge
    intent: Delete an unbilled charge
    question: Can I remove a charge that hasn't been billed yet?
  - id: create_an_estimate_for_unbilled_charges
    intent: Estimate an invoice for unbilled charges
    question: How much would an invoice be if I billed all unbilled charges now?
  - id: create_an_invoice_for_unbilled_charges
    intent: Invoice unbilled charges
    question: How do I bill unbilled charges to a customer right away?
  - id: list_unbilled_charges
    intent: List unbilled charges
    question: Which charges are still unbilled for a subscription?
  - id: create_unbilled_charges_for_item_subscription
    intent: Add unbilled charges to an item subscription
    question: How do I add unbilled charges for a subscription with usage-based items?
  - id: create_unbilled_charges_for_a_subscription
    intent: Add unbilled charges to a subscription
    question: How do I add unbilled charges to a subscription with addons?
  phrasing_ops: 6
  slug: chargebee-unbilled-charges-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Unbilled Charges Settings API from Chargebee — 1 operation(s) for unbilled charges settings.
  name: Chargebee Unbilled Charges Settings API
  phrasing_intents:
  - id: retrieve_unbilled_charges_settings
    intent: Get unbilled charges settings
    question: How do I check the unbilled charges settings for my site?
  phrasing_ops: 1
  slug: chargebee-unbilled-charges-settings-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Usage Events API from Chargebee — 1 operation(s) for usage events.
  name: Chargebee Usage Events API
  phrasing_intents:
  - id: create_a_usage_event
    intent: Record a usage event for a subscription
    question: How do I record a usage event for a subscription?
  phrasing_ops: 1
  slug: chargebee-usage-events-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Usage Files API from Chargebee — 2 operation(s) for usage files.
  name: Chargebee Usage Files API
  phrasing_intents:
  - id: get_uploaded_file_processing_status
    intent: Check the processing status of an uploaded usage file
    question: Has my uploaded usage file been processed yet?
  - id: get_usages_file_upload_url
    intent: Get a presigned URL to upload a usage file
    question: How do I upload a usage file to Chargebee?
  phrasing_ops: 2
  slug: chargebee-usage-files-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Usages API from Chargebee — 2 operation(s) for usages.
  name: Chargebee Usages API
  phrasing_intents:
  - id: retrieve_usages_for_an_invoice_as_pdf
    intent: Get usage data as a PDF for an invoice
    question: Can I download the usage data behind an invoice as a PDF?
  - id: list_usages
    intent: List usage records
    question: How do I see the usage records for a subscription?
  phrasing_ops: 2
  slug: chargebee-usages-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Variants API from Chargebee — 2 operation(s) for variants.
  name: Chargebee Variants API
  phrasing_intents:
  - id: retrieve_a_product_variant
    intent: Get a product variant
    question: How do I look up a product variant by its ID?
  - id: update_a_product_variant
    intent: Update a product variant
    question: Can I change the name or SKU of a product variant?
  - id: delete_a_product_variant
    intent: Delete a product variant
    question: How do I delete a product variant?
  phrasing_ops: 3
  slug: chargebee-variants-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Vaulted Payment Methods API from Chargebee — 1 operation(s) for vaulted payment methods.
  name: Chargebee Vaulted Payment Methods API
  phrasing_intents:
  - id: retrieve_vaulted_payment_method
    intent: Get a saved card or bank account
    question: How do I look up a card or bank account a customer saved in the vault?
  phrasing_ops: 1
  slug: chargebee-vaulted-payment-methods-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Virtual Bank Accounts API from Chargebee — 6 operation(s) for virtual bank accounts.
  name: Chargebee Virtual Bank Accounts API
  phrasing_intents:
  - id: local_delete_a_virtual_bank_account
    intent: Delete a virtual bank account locally
    question: Can I delete a virtual bank account without triggering events?
  - id: delete_a_virtual_bank_account
    intent: Delete a virtual bank account
    question: How do I permanently delete a virtual bank account?
  - id: list_virtual_bank_accounts
    intent: List virtual bank accounts
    question: Which virtual bank accounts does a customer have?
  - id: create_a_virtual_bank_account
    intent: Create a virtual bank account
    question: How do I create a virtual bank account for a customer?
  - id: charge_virtual_bank_account
    intent: Charge a virtual bank account
    question: How do I top up a virtual bank account?
  - id: retrieve_a_virtual_bank_account
    intent: Get a virtual bank account
    question: What details are stored on a virtual bank account?
  - id: create_a_virtual_bank_account_using_permanent_token
    intent: Create a virtual bank account from a token
    question: Can I create a virtual bank account from a permanent token?
  phrasing_ops: 7
  slug: chargebee-virtual-bank-accounts-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Webhook Endpoints API from Chargebee — 3 operation(s) for webhook endpoints.
  name: Chargebee Webhook Endpoints API
  phrasing_intents:
  - id: delete_a_webhook_endpoint
    intent: Delete a webhook endpoint
    question: How do I remove a webhook endpoint I no longer need?
  - id: retrieve_a_webhook_endpoint
    intent: Get a webhook endpoint
    question: What URL and events does a particular webhook endpoint send to?
  - id: update_a_webhook_endpoint
    intent: Update a webhook endpoint
    question: How do I change the URL of an existing webhook endpoint?
  - id: list_webhook_endpoints
    intent: List webhook endpoints
    question: Which webhook endpoints are configured on my site?
  - id: create_a_webhook_endpoint
    intent: Create a webhook endpoint
    question: How do I start receiving Chargebee events at my own URL?
  phrasing_ops: 5
  slug: chargebee-webhook-endpoints-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: A collections payment promise represents a customer's commitment to pay a specific invoice by a promised date.
  name: Chargebee Collections Payment Promises API
  slug: chargebee-collections-payment-promises-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: This resource represents the configuration for a specific [custom field](/docs/api/advanced-features#custom-fields).
  name: Chargebee Custom Field Configs API
  slug: chargebee-custom-field-configs-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: A gateway request log is a record of a single request that Chargebee sent to a payment gateway, such as a payment, refund, or payment method verification call, along with the gateway's response.
  name: Chargebee Gateway Request Logs API
  slug: chargebee-gateway-request-logs-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: A gateway webhook log is a record of a single webhook that a payment gateway sent to Chargebee, along with the response Chargebee returned to the gateway.
  name: Chargebee Gateway Webhook Logs API
  slug: chargebee-gateway-webhook-logs-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: An invoice retry context is the [retry segment](/docs/api/retry_segments) and the retry settings locked on an invoice when its dunning started.
  name: Chargebee Invoice Retry Contexts API
  slug: chargebee-invoice-retry-contexts-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: Operations on the `organization_details` resource.
  name: Chargebee Organization Details API
  slug: chargebee-organization-details-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Preferences API is in **beta** .
  name: Chargebee Preferences API
  slug: chargebee-preferences-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: Price ramp resource lets you define a stepped pricing schedule on an [item price](/docs/api/item_prices) in the Product Catalog.
  name: Chargebee Price Ramps API
  slug: chargebee-price-ramps-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: A retry segment is a set of conditions together with the retry settings Chargebee uses for invoices that meet them.
  name: Chargebee Retry Segments API
  slug: chargebee-retry-segments-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: Operations on the `site_pc_meta_records` resource.
  name: Chargebee Site Pc Meta Records API
  slug: chargebee-site-pc-meta-records-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: Tokenization hides sensitive payment information into a unique token for a secure transaction.
  name: Chargebee Tokens API
  slug: chargebee-tokens-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Add Ons API from Chargebee — 5 operation(s) for add ons.
  name: Chargebee Add Ons API
  phrasing_intents:
  - id: copy_an_addon
    intent: Copy an addon from another site
    question: How do I copy an addon from one site to another?
  - id: unarchive_an_addon
    intent: Restore an archived addon
    question: How do I bring back an addon I archived?
  - id: retrieve_an_addon
    intent: Get an addon
    question: What price and period does a particular addon charge?
  - id: update_an_addon
    intent: Update an addon
    question: How do I change the price or period of an existing addon?
  - id: list_addons
    intent: List addons
    question: Which addons are set up in my site?
  - id: create_an_addon
    intent: Create an addon
    question: How do I add a new addon to my site?
  - id: delete_an_addon
    intent: Delete an addon
    question: How do I remove an addon from my site?
  phrasing_ops: 7
  slug: chargebee-add-ons-api
- baseURL: https://{site}.chargebee.com/api/v2
  baseurl_source: declared
  description: The Chargebee API API from Chargebee, for chargebee api.
  name: Chargebee Chargebee API
  slug: chargebee-chargebee-api-api
artifact_total: 212
asyncapis:
- description: AsyncAPI description of Chargebee's webhook (event) surface. When a notable change occurs on a Chargebee site (customer created, subscription cancelled, invoice generated, payment failed, etc.) Charge
  name: Chargebee Webhooks
  slug: chargebee-asyncapi
collections:
- collection_type: open
  name: Chargebee API v2 Customers API
  slug: open-chargebee-customers-api
- collection_type: open
  name: Chargebee API v2 Customers Invoices API
  slug: open-chargebee-invoices-api
- collection_type: open
  name: Chargebee API v2 Customers Items API
  slug: open-chargebee-items-api
- collection_type: open
  name: Chargebee API v2 Customers Orders API
  slug: open-chargebee-orders-api
- collection_type: open
  name: Chargebee API v2 Customers Payments API
  slug: open-chargebee-payments-api
- collection_type: open
  name: Chargebee API v2 Customers Plans API
  slug: open-chargebee-plans-api
- collection_type: open
  name: Chargebee API v2 Customers Quotes API
  slug: open-chargebee-quotes-api
- collection_type: open
  name: Chargebee API v2 Customers Subscriptions API
  slug: open-chargebee-subscriptions-api
- collection_type: open
  name: Chargebee API v2
  slug: open-chargebee
common:
- group: auth
  href: https://artifacts.apis.io/chargebee/well-known/chargebee-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chargebee-dev-security.txt
- group: commercial
  href: https://artifacts.apis.io/chargebee/finops/chargebee-finops.yml
  title: ''
  type: FinOps
  url: finops/chargebee-finops.yml
- group: design
  href: https://artifacts.apis.io/chargebee/rules/chargebee-rules.yml
  title: ''
  type: Spectral
  url: rules/chargebee-rules.yml
- group: design
  href: https://artifacts.apis.io/chargebee/rules/chargebee-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/chargebee-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/chargebee/json-ld/chargebee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chargebee-context.jsonld
- group: design
  href: https://artifacts.apis.io/chargebee/vocabulary/chargebee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chargebee-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chargebee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/chargebee/asyncapi/chargebee-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/chargebee-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/chargebee/data-model/chargebee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chargebee-data-model.yml
- group: build
  href: https://artifacts.apis.io/chargebee/cli/chargebee-cli.yml
  title: ''
  type: CLI
  url: cli/chargebee-cli.yml
- group: design
  href: https://artifacts.apis.io/chargebee/conventions/chargebee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chargebee-conventions.yml
- group: design
  href: https://artifacts.apis.io/chargebee/errors/chargebee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chargebee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chargebee/conformance/chargebee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chargebee-conformance.yml
- group: other
  href: https://artifacts.apis.io/chargebee/overlays/chargebee-add-ons-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chargebee-add-ons-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chargebee/llms/chargebee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chargebee-llms.txt
- group: agent
  href: https://artifacts.apis.io/chargebee/mcp/chargebee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chargebee-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chargebee/well-known/chargebee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chargebee-well-known.yml
- group: other
  href: https://artifacts.apis.io/chargebee/hosts/chargebee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chargebee-hosts.yml
- group: build
  href: https://artifacts.apis.io/chargebee/integrations/chargebee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chargebee-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chargebee/vendors/chargebee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chargebee-vendors.yml
- group: build
  href: https://artifacts.apis.io/chargebee/packages/chargebee-packages.yml
  title: ''
  type: SDKs
  url: packages/chargebee-packages.yml
- group: build
  href: https://artifacts.apis.io/chargebee/packages/chargebee-packages.yml
  title: ''
  type: Packages
  url: packages/chargebee-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.chargebee.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.chargebee.com/company/press/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.chargebee.com/
- group: commercial
  href: https://artifacts.apis.io/chargebee/plans/chargebee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chargebee-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/chargebee/capabilities/chargebee-capability-edges.yml
  title: Chargebee Business Capability Map
  type: CapabilityMap
  url: capabilities/chargebee-capability-edges.yml
- group: start
  title: ''
  type: Sandbox
  url: https://api-explorer.chargebee.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://release-notes.chargebee.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chargebee.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chargebee.com/company/terms/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.chargebee.com/tutorials
- group: agent
  href: https://artifacts.apis.io/chargebee/agentic-access/chargebee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chargebee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chargebee/security/chargebee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chargebee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chargebee/authentication/chargebee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chargebee-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chargebee
- group: company
  title: ''
  type: Website
  url: https://www.chargebee.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.chargebee.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.chargebee.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chargebee.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://www.chargebee.com/trial-signup/
- group: start
  title: ''
  type: Login
  url: https://app.chargebee.com/login
- group: auth
  title: ''
  type: Authentication
  url: https://apidocs.chargebee.com/docs/api/auth
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chargebee.com
- group: operate
  title: ''
  type: Support
  url: https://support.chargebee.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chargebee
- group: docs
  title: ''
  type: OpenAPI Source
  url: https://github.com/chargebee/openapi
- group: build
  title: ''
  type: Node.js SDK
  url: https://github.com/chargebee/chargebee-node
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/chargebee/chargebee-python
- group: build
  title: ''
  type: PHP SDK
  url: https://github.com/chargebee/chargebee-php
- group: build
  title: ''
  type: Java SDK
  url: https://github.com/chargebee/chargebee-java
- group: build
  title: ''
  type: Ruby SDK
  url: https://github.com/chargebee/chargebee-ruby
- group: build
  title: ''
  type: Go SDK
  url: https://github.com/chargebee/chargebee-go
- group: build
  title: ''
  type: .NET SDK
  url: https://github.com/chargebee/chargebee-dotnet
- group: company
  title: ''
  type: Blog
  url: https://www.chargebee.com/blog/feed/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chargebee/ai
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.chargebee.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://chargebee.com/.well-known/agent-skills/index.json
created: '2026-05-11'
description: Chargebee is a subscription billing and revenue management platform that enables SaaS and subscription businesses to automate recurring billing, invoicing, payments, dunning, and revenue recognition. The Chargebee REST API v2 provides programmatic access to subscriptions, customers, invoices, payments, plans, addons, coupons, and usage metering, with HTTP Basic Auth using API keys scoped to each Chargebee site.
finops:
- has_sources: true
  method: derived
  name: Chargebee Finops
  primary_unit: monthly invoicing volume
  service_category: ''
  slug: chargebee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chargebee.png
json_schemas:
- name: Addon
  property_count: 44
  slug: chargebee-addon
- name: Address
  property_count: 16
  slug: chargebee-address
- name: Alert
  property_count: 14
  slug: chargebee-alert
- name: AlertStatus
  property_count: 4
  slug: chargebee-alert-status
- name: ApplyRule
  property_count: 7
  slug: chargebee-apply-rule
- name: AttachedItem
  property_count: 16
  slug: chargebee-attached-item
- name: Brand
  property_count: 2
  slug: chargebee-brand
- name: BusinessEntityTransfer
  property_count: 8
  slug: chargebee-business-entity-transfer
- name: BusinessRule
  property_count: 15
  slug: chargebee-business-rule
- name: BusinessRulesetRule
  property_count: 2
  slug: chargebee-business-ruleset-rule
- name: BusinessRuleset
  property_count: 11
  slug: chargebee-business-ruleset
- name: Card
  property_count: 28
  slug: chargebee-card
- name: Comment
  property_count: 8
  slug: chargebee-comment
- name: Configuration
  property_count: 3
  slug: chargebee-configuration
- name: CouponCode
  property_count: 5
  slug: chargebee-coupon-code
- name: Coupon
  property_count: 34
  slug: chargebee-coupon
- name: CouponSet
  property_count: 7
  slug: chargebee-coupon-set
- name: CreditNote
  property_count: 51
  slug: chargebee-credit-note
- name: CreditUnit
  property_count: 11
  slug: chargebee-credit-unit
- name: Currency
  property_count: 6
  slug: chargebee-currency
- name: Customer
  property_count: 67
  slug: chargebee-customer
- name: DifferentialPrice
  property_count: 15
  slug: chargebee-differential-price
- name: Dispute
  property_count: 14
  slug: chargebee-dispute
- name: Download
  property_count: 3
  slug: chargebee-download
- name: Einvoice
  property_count: 14
  slug: chargebee-einvoice
- name: EmailLog
  property_count: 12
  slug: chargebee-email-log
- name: Entitlement
  property_count: 7
  slug: chargebee-entitlement
- name: Estimate
  property_count: 9
  slug: chargebee-estimate
- name: Event
  property_count: 12
  slug: chargebee-event
- name: Export
  property_count: 6
  slug: chargebee-export
- name: Feature
  property_count: 11
  slug: chargebee-feature
- name: Gift
  property_count: 11
  slug: chargebee-gift
- name: GrantBlock
  property_count: 23
  slug: chargebee-grant-block
- name: HostedPage
  property_count: 16
  slug: chargebee-hosted-page
- name: InAppSubscription
  property_count: 6
  slug: chargebee-in-app-subscription
- name: Invoice
  property_count: 72
  slug: chargebee-invoice
- name: ItemEntitlement
  property_count: 7
  slug: chargebee-item-entitlement
- name: ItemFamily
  property_count: 9
  slug: chargebee-item-family
- name: ItemPrice
  property_count: 43
  slug: chargebee-item-price
- name: Item
  property_count: 29
  slug: chargebee-item
- name: LedgerAccountBalance
  property_count: 8
  slug: chargebee-ledger-account-balance
- name: LedgerEntry
  property_count: 15
  slug: chargebee-ledger-entry
- name: LedgerOperation
  property_count: 16
  slug: chargebee-ledger-operation
- name: Media
  property_count: 4
  slug: chargebee-media
- name: Meter
  property_count: 10
  slug: chargebee-meter
- name: NonSubscription
  property_count: 4
  slug: chargebee-non-subscription
- name: OfferFulfillment
  property_count: 10
  slug: chargebee-offer-fulfillment
- name: OmnichannelOneTimeOrder
  property_count: 10
  slug: chargebee-omnichannel-one-time-order
- name: OmnichannelSubscriptionItemScheduledChange
  property_count: 9
  slug: chargebee-omnichannel-subscription-item-scheduled-change
- name: OmnichannelSubscription
  property_count: 11
  slug: chargebee-omnichannel-subscription
- name: OmnichannelTransaction
  property_count: 12
  slug: chargebee-omnichannel-transaction
- name: Order
  property_count: 56
  slug: chargebee-order
- name: PaymentIntent
  property_count: 22
  slug: chargebee-payment-intent
- name: PaymentSchedule
  property_count: 11
  slug: chargebee-payment-schedule
- name: PaymentScheduleScheme
  property_count: 10
  slug: chargebee-payment-schedule-scheme
- name: PaymentSource
  property_count: 27
  slug: chargebee-payment-source
- name: PaymentVoucher
  property_count: 20
  slug: chargebee-payment-voucher
- name: PersonalizedOffer
  property_count: 4
  slug: chargebee-personalized-offer
- name: Plan
  property_count: 56
  slug: chargebee-plan
- name: PortalSession
  property_count: 13
  slug: chargebee-portal-session
- name: PriceVariant
  property_count: 13
  slug: chargebee-price-variant
- name: PricingPageSession
  property_count: 4
  slug: chargebee-pricing-page-session
- name: Product
  property_count: 14
  slug: chargebee-product
- name: PromotionalCredit
  property_count: 13
  slug: chargebee-promotional-credit
- name: Purchase
  property_count: 6
  slug: chargebee-purchase
- name: Quote
  property_count: 42
  slug: chargebee-quote
- name: QuotedSubscription
  property_count: 25
  slug: chargebee-quoted-subscription
- name: Ramp
  property_count: 20
  slug: chargebee-ramp
- name: RecordedPurchase
  property_count: 11
  slug: chargebee-recorded-purchase
- name: ResourceMigration
  property_count: 7
  slug: chargebee-resource-migration
- name: Rule
  property_count: 10
  slug: chargebee-rule
- name: SiteMigrationDetail
  property_count: 6
  slug: chargebee-site-migration-detail
- name: SubscriptionEntitlement
  property_count: 11
  slug: chargebee-subscription-entitlement
- name: Subscription
  property_count: 80
  slug: chargebee-subscription
- name: ThirdPartyConfiguration
  property_count: 4
  slug: chargebee-third-party-configuration
- name: ThirdPartyEntityMapping
  property_count: 16
  slug: chargebee-third-party-entity-mapping
- name: ThirdPartySyncDetail
  property_count: 4
  slug: chargebee-third-party-sync-detail
- name: TimeMachine
  property_count: 7
  slug: chargebee-time-machine
- name: TpSiteUser
  property_count: 3
  slug: chargebee-tp-site-user
- name: Transaction
  property_count: 47
  slug: chargebee-transaction
- name: UnbilledCharge
  property_count: 25
  slug: chargebee-unbilled-charge
- name: UsageEvent
  property_count: 4
  slug: chargebee-usage-event
- name: UsageFile
  property_count: 17
  slug: chargebee-usage-file
- name: Usage
  property_count: 12
  slug: chargebee-usage
- name: Variant
  property_count: 13
  slug: chargebee-variant
- name: VaultedPaymentMethod
  property_count: 5
  slug: chargebee-vaulted-payment-method
- name: VirtualBankAccount
  property_count: 15
  slug: chargebee-virtual-bank-account
- name: WebhookEndpoint
  property_count: 9
  slug: chargebee-webhook-endpoint
jsonld:
- class_count: 120
  name: Chargebee Context
  property_count: 398
  slug: chargebee-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.chargebee.com over HTTP.
  name: Chargebee MCP Server
  slug: chargebee
modified: '2026-05-30'
name: Chargebee
nav: Providers
network: true
overview: 'Chargebee publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 103 APIs, including Customers API, Invoices API, Items API, and 100 more. Tagged areas include Billing, Subscription, Recurring Billing, Revenue, and Payments.


  The Chargebee catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Chargebee''s developer surface includes CLI, sandbox, changelog, getting-started guide, authentication, documentation, API reference, and 51 more developer resources.'
plans:
- name: Chargebee Plans Pricing
  plan_count: 9
  slug: chargebee-plans-pricing
- name: Chargebee Price Estimates
  plan_count: 0
  slug: chargebee-price-estimates
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Chargebee — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: chargebee-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Chargebee API Rules
  rule_count: 65
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 13
  slug: chargebee-rules
score:
  band: exemplar
  composite: 75.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 19.5
      score: 33.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 70.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.21
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 79.5
    developer_ergonomics: 87.8
    discoverability: 86.7
    operational_transparency: 50.0
  previous_composite: 75.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 82.5
      total: 103
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/chargebee/chargebee-2026-06-20T174220.png
security:
- kind: authentication
  name: Chargebee Authentication
  slug: chargebee-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Chargebee Domain Security
  slug: chargebee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: subscriptions
  slug: chargebee-subscriptions-skill
  url: https://artifacts.apis.io/chargebee/skills/chargebee-subscriptions-skill.md
slug: chargebee
tags:
- Billing
- Subscription
- Recurring Billing
- Revenue
- Payments
- Software-as-a-Service
website: https://www.chargebee.com
---
