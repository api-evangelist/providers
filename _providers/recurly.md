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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 173
  human_in_the_loop: 2
  name: Recurly Agentic Access
  operation_count: 341
  slug: recurly-agentic-access
  summary_line: 341 operations · 173 acting · 2 human-in-the-loop
api_count: 9
apis:
- description: Public, OAuth-protected Model Context Protocol server (streamable HTTP) exposing Recurly Compass Knowledge Agent (docs_search) and Coding Agent (api_reference_search) to Claude, Cursor and other MCP c
  name: Recurly Compass MCP server
  slug: recurly-compass-mcp-server
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Recurly offers the ability to record marketing data on customer accounts to match this data with revenue and billing data events in Recurly.
  name: Recurly Account Acquisition Info API
  phrasing_intents:
  - id: get_account_acquisition
    intent: Get one account's acquisition data
    question: How do I see where a customer was acquired from?
  - id: update_account_acquisition
    intent: Set or update an account's acquisition data
    question: How do I record the marketing channel a customer came through?
  - id: remove_account_acquisition
    intent: Clear an account's acquisition data
    question: How do I remove the acquisition channel from an account?
  - id: list_account_acquisition
    intent: List acquisition data across the site
    question: Which accounts were acquired through which channels?
  - id: getSitesBySiteIdAccountsByAccountIdAcquisition
    intent: Get an account's acquisition data in a site
    question: How do I see acquisition data for an account on a specific subdomain site?
  - id: putSitesBySiteIdAccountsByAccountIdAcquisition
    intent: Set an account's acquisition data in a site
    question: How do I set the acquisition channel for an account on a subdomain site?
  - id: deleteSitesBySiteIdAccountsByAccountIdAcquisition
    intent: Clear an account's acquisition data in a site
    question: How do I remove acquisition data for an account on a subdomain site?
  - id: getSitesBySiteIdAcquisitions
    intent: List acquisition data for a site
    question: Which accounts on a subdomain site were acquired through which campaigns?
  phrasing_ops: 8
  slug: recurly-account-acquisition-info-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: 'Accounts are core to managing your customers inside of Recurly. The account object stores the entire Recurly history of your customer and acts as the entry point for working with a customer''s billing '
  name: Recurly Account API
  phrasing_intents:
  - id: list_accounts
    intent: List accounts on a site
    question: How do I list all accounts on my site?
  - id: create_account
    intent: Create an account
    question: How do I create a new customer account?
  - id: get_account
    intent: Fetch an account
    question: How do I look up one account by ID?
  - id: update_account
    intent: Update an account
    question: How do I change an existing account's email?
  - id: deactivate_account
    intent: Deactivate an account
    question: How do I deactivate a customer account?
  - id: redact_account
    intent: Redact an account's personal data
    question: How do I erase a customer's personal data under GDPR?
  - id: reactivate_account
    intent: Reactivate an inactive account
    question: How do I bring back an account I deactivated?
  - id: get_account_balance
    intent: Get an account's balance and past due status
    question: How much does a customer owe?
  phrasing_ops: 21
  slug: recurly-account-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Account notes allow your team to leave notes on an account to add context, e.g. the reason for a refund, customer requests, and/or complaints. These notes are internal and not exposed to your customer
  name: Recurly Account Note API
  phrasing_intents:
  - id: list_account_notes
    intent: List notes on an account
    question: What notes have been left on a customer's account?
  - id: create_account_note
    intent: Add a note to an account
    question: How do I leave a note on a customer's account?
  - id: get_account_note
    intent: Fetch an account note
    question: Can I read one note that was left on an account?
  - id: remove_account_note
    intent: Delete an account note
    question: How do I remove a note from a customer's account?
  - id: getSitesBySiteIdAccountsByAccountIdNotes
    intent: List notes on an account in a site
    question: Can I list notes on an account from a specific site?
  - id: getSitesBySiteIdAccountsByAccountIdNotesByAccountNoteId
    intent: Get an account note
    question: What does a specific note on a customer's account say?
  phrasing_ops: 6
  slug: recurly-account-note-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The accounts API from Recurly — 5 operation(s) for accounts.
  name: Recurly Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts on the site
    question: Which accounts on my site are past due?
  - id: createAccount
    intent: Create an account
    question: How do I create a new customer account with billing info?
  - id: lookupAccount
    intent: Look up an account
    question: What are the details of a customer account?
  - id: updateAccount
    intent: Update an account
    question: How do I change an existing account's email or address?
  - id: closeAccount
    intent: Close an account and cancel subscriptions
    question: How do I permanently close an account and cancel its subscriptions?
  - id: reopenAccount
    intent: Reopen a closed account
    question: Can I bring a closed account back to active?
  - id: lookupAccountBalance
    intent: Check an account's balance and past due status
    question: What is the current balance on an account?
  - id: listAccountNotes
    intent: List notes on an account
    question: What notes have been added to a customer's account?
  phrasing_ops: 13
  slug: recurly-accounts-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: An add-on is a charge billed each billing period in addition to a subscription’s base charge. Each plan may have one or more add-ons associated with it.
  name: Recurly Add On API
  phrasing_intents:
  - id: list_plan_add_ons
    intent: List a plan's add-ons
    question: Which add-ons are attached to a particular plan?
  - id: create_plan_add_on
    intent: Add an add-on to a plan
    question: How do I add a usage-based add-on to a plan?
  - id: get_plan_add_on
    intent: Get an add-on on a plan
    question: What are the details of one add-on on a plan?
  - id: update_plan_add_on
    intent: Update an add-on on a plan
    question: Can I change the price tiers of an add-on already on a plan?
  - id: remove_plan_add_on
    intent: Remove an add-on from a plan
    question: How do I remove an add-on from a plan?
  - id: list_add_ons
    intent: List all add-ons across the site
    question: What add-ons exist site-wide?
  - id: get_add_on
    intent: Get a site-wide add-on
    question: What are the details of a site-wide add-on?
  - id: getSitesBySiteIdPlansByPlanIdAddOns
    intent: List a plan's add-ons (site path)
    question: Which add-ons are on a plan through the site path?
  phrasing_ops: 14
  slug: recurly-add-on-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The adjustments API from Recurly — 2 operation(s) for adjustments.
  name: Recurly Adjustments API
  phrasing_intents:
  - id: lookupAdjustment
    intent: Look up an adjustment by its UUID
    question: Can I look up a credit or charge adjustment by its UUID?
  - id: deleteAdjustment
    intent: Delete an adjustment
    question: Can I delete an adjustment that hasn't been invoiced yet?
  - id: listCreditAdjustments
    intent: List credit adjustments issued against a charge adjustment
    question: Which credits were issued against a particular charge adjustment?
  - id: listAccountsAdjustments
    intent: List an account's adjustments
    question: What charges and credits have been made against a customer's account?
  - id: createCharge
    intent: Add a one-time charge to an account
    question: How do I add a one-time charge to a customer's account?
  - id: getAnAdjustment
    intent: Get an adjustment by UUID
    question: Can I fetch a single adjustment by its UUID?
  - id: deleteAnAdjustment
    intent: Delete an un-invoiced adjustment from an account
    question: Can I permanently delete a charge or credit from a customer's account before it gets billed?
  phrasing_ops: 7
  slug: recurly-adjustments-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Automated exports of customer data.
  name: Recurly Automated Exports API
  phrasing_intents:
  - id: get_export_dates
    intent: List dates with automated exports
    question: Which dates have automated export files available to download?
  - id: get_export_files
    intent: Get download links for an export date
    question: How do I download the automated export files for a given date?
  - id: getSitesBySiteIdExportDates
    intent: List export dates for a site
    question: Which dates have automated exports for a particular site?
  - id: getSitesBySiteIdExportDatesByExportDateExportFiles
    intent: List export files available for download
    question: Which automated export files are available to download for a date?
  phrasing_ops: 4
  slug: recurly-automated-exports-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The BaseOrderLineItems API API from Recurly — 1 operation(s) for baseorderlineitems api.
  name: Recurly BaseOrderLineItems API
  phrasing_intents:
  - id: listBaseOrderLineItems
    intent: List base order line items
    question: Which line items were added to base orders?
  phrasing_ops: 1
  slug: recurly-baseorderlineitems-api-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The BaseOrders API API from Recurly — 1 operation(s) for baseorders api.
  name: Recurly BaseOrders API
  phrasing_intents:
  - id: listBaseOrders
    intent: List base orders
    question: What base orders have been created in my store?
  phrasing_ops: 1
  slug: recurly-baseorders-api-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The billing-info API from Recurly — 4 operation(s) for billing-info.
  name: Recurly Billing Info API
  phrasing_intents:
  - id: get_billing_info
    intent: Get an account's billing information
    question: What card and address is on file for a customer?
  - id: update_billing_info
    intent: Set an account's billing information
    question: How do I store a new credit card on an account with a Recurly.js token?
  - id: remove_billing_info
    intent: Remove an account's billing information
    question: How do I clear a customer's saved card?
  - id: verify_billing_info
    intent: Verify an account's billing info with a gateway token
    question: How do I verify stored billing info against a gateway token?
  - id: verify_billing_info_cvv
    intent: Verify an account's CVV
    question: How do I confirm a customer's CVV matches their card?
  - id: lookupAccountsBillingInfo
    intent: Look up billing info for an account
    question: What billing information is on file for a customer?
  - id: createAccountsBillingInfoToken
    intent: Create an account's billing info from a token
    question: How do I add a new card to a customer's account with a token?
  - id: updateAccountsBillingInfoToken
    intent: Update an account's billing info from a token
    question: How do I update a customer's card using a Recurly.js token?
  phrasing_ops: 16
  slug: recurly-billing-info-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: If the premium Wallet feature is enabled, an account can have multiple payment methods stored. Examples include credit cards, PayPal, or bank accounts. Primary or backup billing infos can be designate
  name: Recurly Billing Infos API
  phrasing_intents:
  - id: list_billing_infos
    intent: List an account's billing information
    question: What billing information is on a customer's account?
  - id: create_billing_info
    intent: Add billing information to an account
    question: How do I add a card to a customer's account?
  - id: get_a_billing_info
    intent: Get one billing info on an account
    question: What are the details of a specific billing info on an account?
  - id: update_a_billing_info
    intent: Update an account's billing information
    question: How do I change the card on a customer's account?
  - id: remove_a_billing_info
    intent: Remove billing information from an account
    question: How do I remove a card from a customer's account?
  - id: verify_billing_infos
    intent: Verify a card on an account
    question: How do I verify a customer's card before charging them?
  - id: verify_billing_infos_cvv
    intent: Verify a card's CVV
    question: How do I check a card's CVV code?
  - id: lookupAccountsBillingInfos
    intent: List billing info for an account code
    question: Which billing information is stored for an account by its code?
  phrasing_ops: 19
  slug: recurly-billing-infos-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The BillingAttempts API API from Recurly — 1 operation(s) for billingattempts api.
  name: Recurly BillingAttempts API
  phrasing_intents:
  - id: listBillingAttempts
    intent: List billing attempts
    question: Which billing attempts were made on a subscription?
  - id: createBillingAttempt
    intent: Trigger a billing attempt now
    question: Can I force a billing attempt to run immediately?
  phrasing_ops: 2
  slug: recurly-billingattempts-api-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Describes the business address that will be used for invoices and taxes depending on settings and subscriber location.
  name: Recurly Business Entities API
  phrasing_intents:
  - id: get_business_entity
    intent: Look up a business entity by ID
    question: How do I look up a business entity by its ID?
  - id: list_business_entities
    intent: List business entities
    question: Which business entities exist in my account?
  - id: fetchBusinessEntity
    intent: Retrieve one business entity by uuid
    question: What are the details of a single Recurly business entity when I have its uuid?
  phrasing_ops: 3
  slug: recurly-business-entities-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The CancellationQuestions API API from Recurly — 1 operation(s) for cancellationquestions api.
  name: Recurly CancellationQuestions API
  phrasing_intents:
  - id: listCancellationQuestions
    intent: List cancellation questions
    question: What cancellation questions are set up for a cancellation flow?
  phrasing_ops: 1
  slug: recurly-cancellationquestions-api-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The CancellationSurveyResults API API from Recurly — 1 operation(s) for cancellationsurveyresults api.
  name: Recurly CancellationSurveyResults API
  phrasing_intents:
  - id: createCancellationSurveyResult
    intent: Record a cancellation survey result
    question: How do I record why a customer canceled?
  - id: listCancellationSurveyResults
    intent: List cancellation survey results
    question: What did customers say when they canceled their subscriptions?
  phrasing_ops: 2
  slug: recurly-cancellationsurveyresults-api-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Coupons can either be single codes that easily allow mass distribution by many customers or bulk coupons that can generate many unique coupons that can allow for individual delivery and tracking.
  name: Recurly Coupon API
  phrasing_intents:
  - id: list_coupons
    intent: List coupons on the main site
    question: What coupons are set up on my main site?
  - id: create_coupon
    intent: Create a coupon
    question: How do I create a discount coupon for my customers?
  - id: get_coupon
    intent: Get a coupon
    question: How do I look up one coupon by its code?
  - id: update_coupon
    intent: Update a site-level coupon
    question: How do I change a coupon's name or description across the whole site?
  - id: deactivate_coupon
    intent: Expire a coupon
    question: How do I stop a coupon from being redeemable?
  - id: restore_coupon
    intent: Restore an expired coupon
    question: Can I make an expired coupon redeemable again?
  - id: getSitesBySiteIdCoupons
    intent: List a site's coupons
    question: How do I list coupons on a specific site?
  - id: postSitesBySiteIdCoupons
    intent: Create a coupon on a site
    question: Can I create a coupon for a particular site?
  phrasing_ops: 12
  slug: recurly-coupon-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Coupon redemptions are created when a coupon is applied to an account or subscription. This allows you to track your promotions.
  name: Recurly Coupon Redemption API
  phrasing_intents:
  - id: list_account_coupon_redemptions
    intent: List coupon redemptions on an account
    question: Which coupons have been redeemed on a customer's account?
  - id: list_active_coupon_redemptions
    intent: List active coupon redemptions on an account
    question: What coupons are currently active on an account?
  - id: create_coupon_redemption
    intent: Apply a coupon to an account or subscription
    question: How do I apply a coupon code to a customer's account?
  - id: remove_coupon_redemption
    intent: Remove the active coupon from an account
    question: How do I take a coupon off a customer's account?
  - id: get_coupon_redemption
    intent: Show a coupon redemption on an account
    question: What are the details of a coupon redemption on an account?
  - id: remove_coupon_redemption_by_id
    intent: Deactivate a coupon redemption on an account
    question: How do I deactivate a coupon redemption on an account?
  - id: list_invoice_coupon_redemptions
    intent: List coupon redemptions on an invoice
    question: Which coupons were applied to a particular invoice?
  - id: list_subscription_coupon_redemptions
    intent: List coupon redemptions on a subscription
    question: Which coupons have been applied to a subscription?
  phrasing_ops: 16
  slug: recurly-coupon-redemption-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The coupon-redemptions API from Recurly — 3 operation(s) for coupon-redemptions.
  name: Recurly Coupon Redemptions API
  phrasing_intents:
  - id: lookupCouponRedemption
    intent: Look up one coupon redemption on an account
    question: How do I see the details of a single coupon redemption on a customer's account?
  - id: removeCouponRedemptionFromAccount
    intent: Remove a specific coupon redemption from an account
    question: How do I manually expire one coupon redemption on an account?
  - id: listAccountsCouponRedemptions
    intent: List all coupon redemptions on an account
    question: Which coupons have been redeemed on a customer's account?
  - id: listInvoicesCouponRedemptions
    intent: List coupons that discounted an invoice
    question: Which coupons were applied to a particular invoice?
  - id: listSubscriptionsCouponRedemption
    intent: List coupons applied to a subscription
    question: What coupons are currently active on a subscription?
  - id: redeemCouponOnAccount
    intent: Redeem a coupon on an account
    question: How do I apply a coupon to an existing customer's account?
  - id: lookupACouponRedemptionOnAnAccount
    intent: Look up the active coupon redemption on an account
    question: What is the single active coupon redemption on an account?
  - id: removeACouponFromAnAccount
    intent: Remove a coupon from an account
    question: How do I take a coupon off a customer's account before it expires?
  phrasing_ops: 9
  slug: recurly-coupon-redemptions-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The coupons API from Recurly — 2 operation(s) for coupons.
  name: Recurly Coupons API
  phrasing_intents:
  - id: listCoupons
    intent: List coupons
    question: What coupons are still redeemable?
  - id: createCoupon
    intent: Create a coupon
    question: How do I create a coupon that gives a percentage discount?
  - id: lookupCoupon
    intent: Look up a coupon
    question: What discount and expiry does a particular coupon offer?
  - id: expireCoupon
    intent: Expire a coupon
    question: How do I stop customers from redeeming a coupon?
  - id: editCoupon
    intent: Edit a redeemable coupon
    question: Can I extend the redemption deadline on a coupon that is about to expire?
  - id: generateUniqueCodes
    intent: Generate unique codes for a bulk coupon
    question: How do I generate unique redemption codes for a bulk coupon campaign?
  - id: restoreCoupon
    intent: Restore an expired coupon
    question: Can I make an expired coupon redeemable again?
  - id: listUniqueCouponCodes
    intent: List a bulk coupon's unique codes
    question: Which unique codes for a bulk coupon have already been redeemed?
  phrasing_ops: 8
  slug: recurly-coupons-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The Credit Payment API from Recurly — 3 operation(s) for credit payment.
  name: Recurly Credit Payment API
  phrasing_intents:
  - id: list_account_credit_payments
    intent: List one account's credit payments
    question: How do I see the credit payments issued to one customer account?
  - id: list_credit_payments
    intent: List all credit payments across the site
    question: Which credit payments have been issued site-wide?
  - id: get_credit_payment
    intent: Fetch a credit payment
    question: What are the details of one credit payment?
  - id: getSitesBySiteIdAccountsByAccountIdCreditPayments
    intent: List an account's credit payments (site path)
    question: Can I list credit payments for an account using the site subdomain path?
  - id: getSitesBySiteIdCreditPayments
    intent: List credit payments made to a site
    question: Which credit payments have been made to a specific site?
  - id: getSitesBySiteIdCreditPaymentsByCreditPaymentId
    intent: Fetch a credit payment (site path)
    question: Can I fetch a credit payment using the site subdomain path?
  phrasing_ops: 6
  slug: recurly-credit-payment-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Describes the fields that can be used as custom fields on accounts, items, line-items (one time charges), plans, or subscriptions.
  name: Recurly Custom Field Definition API
  phrasing_intents:
  - id: list_custom_field_definitions
    intent: List custom field definitions
    question: Which custom field definitions are set up on my site?
  - id: get_custom_field_definition
    intent: Fetch a custom field definition
    question: How do I look up one custom field definition by its ID?
  - id: getSitesBySiteIdCustomFieldDefinitions
    intent: List custom field definitions for a site
    question: Can I list custom field definitions for a specific site?
  - id: getSitesBySiteIdCustomFieldDefinitionsByCustomFieldDefinitionId
    intent: Fetch a custom field definition on a site
    question: How do I fetch a custom field definition on a particular site?
  phrasing_ops: 4
  slug: recurly-custom-field-definition-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Settings used when attempting to dun customers whose payments are declined.
  name: Recurly Dunning Campaigns API
  phrasing_intents:
  - id: list_dunning_campaigns
    intent: List dunning campaigns
    question: Which dunning campaigns are set up for my site?
  - id: create_dunning_campaign
    intent: Create a dunning campaign
    question: How do I set up a new dunning campaign for failed payments?
  - id: get_dunning_campaign
    intent: Fetch a dunning campaign
    question: What dunning cycles does a specific dunning campaign use?
  - id: update_dunning_campaign
    intent: Update a dunning campaign
    question: Can I change the dunning cycles on an existing campaign?
  - id: deactivate_dunning_campaign
    intent: Deactivate a dunning campaign
    question: How do I stop a dunning campaign from being used?
  - id: list_dunning_campaign_email_templates
    intent: List dunning email templates
    question: Which custom email templates can I assign to dunning intervals?
  - id: put_dunning_campaign_bulk_update
    intent: Assign a dunning campaign to plans
    question: Can I assign a dunning campaign to many plans at once?
  - id: getDunningCampaign
    intent: Lookup a dunning campaign
    question: Can I look up a dunning campaign by its ID?
  phrasing_ops: 10
  slug: recurly-dunning-campaigns-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: An account from an external resource that is not managed by the Recurly platform and instead is managed by third-party platforms like Apple App Store and Google Play Store.
  name: Recurly External Account API
  phrasing_intents:
  - id: list_account_external_account
    intent: List external accounts connected to a customer
    question: Which external accounts are connected to a customer's account?
  - id: create_account_external_account
    intent: Connect an external account to a customer
    question: How do I connect a bank account to a customer's account?
  - id: get_account_external_account
    intent: Get one external account on a customer
    question: What are the details of a single external account on a customer?
  - id: update_account_external_account
    intent: Update an external account on a customer
    question: Can I change the connection type of an external account?
  - id: delete_account_external_account
    intent: Disconnect an external account from a customer
    question: How do I disconnect a bank account from a customer?
  phrasing_ops: 5
  slug: recurly-external-account-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: An invoice from an external resource that is not managed by the Recurly platform and instead is managed by third-party platforms like Apple App Store and Google Play Store.
  name: Recurly External Invoice API
  phrasing_intents:
  - id: create_external_invoice
    intent: Create an external invoice
    question: How do I import an invoice from my own billing system?
  - id: list_external_invoices
    intent: List external invoices
    question: Which invoices have I imported from my external billing system?
  - id: show_external_invoice
    intent: Fetch an external invoice
    question: What are the details of one external invoice?
  phrasing_ops: 3
  slug: recurly-external-invoice-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Details of payments in the lifecycle of a subscription from an external resource that is not managed by the Recurly platform, e.g. App Store or Google Play Store.
  name: Recurly External Payment Phase API
  phrasing_intents:
  - id: get_external_subscription_external_payment_phase
    intent: Get an external payment phase
    question: What are the details of one external payment phase on a subscription?
  phrasing_ops: 1
  slug: recurly-external-payment-phase-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: A product from an external resource that is not managed by the Recurly platform and instead is managed by third-party platforms like Apple App Store and Google Play Store.
  name: Recurly External Product API
  phrasing_intents:
  - id: list_external_products
    intent: List external products
    question: Which products are synced from my external catalog?
  - id: create_external_product
    intent: Create an external product
    question: How do I sync a product from my own catalog into Recurly?
  - id: get_external_product
    intent: Fetch an external product
    question: What plan is an external product linked to?
  - id: update_external_product
    intent: Link an external product to a plan
    question: How do I change which plan an external product points to?
  - id: deactivate_external_products
    intent: Deactivate an external product
    question: How do I stop syncing a product from my external catalog?
  phrasing_ops: 5
  slug: recurly-external-product-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Associates an external product to a corresponding resource on an external platform like the Apple App Store or Google Play Store.
  name: Recurly External Product Reference API
  phrasing_intents:
  - id: list_external_product_external_product_references
    intent: List external product references for an external product
    question: Which external product references are set up for an external product?
  - id: create_external_product_external_product_reference
    intent: Create an external product reference
    question: How do I link an external product to an app store product?
  - id: get_external_product_external_product_reference
    intent: Fetch an external product reference
    question: What reference code is set on an external product reference?
  - id: deactivate_external_product_external_product_reference
    intent: Deactivate an external product reference
    question: How do I unlink an external product from an app store product?
  phrasing_ops: 4
  slug: recurly-external-product-reference-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: A subscription from an external resource that is not managed by the Recurly platform and instead is managed by third-party platforms like Apple App Store and Google Play Store.
  name: Recurly External Subscription API
  phrasing_intents:
  - id: create_external_subscription
    intent: Record an external subscription
    question: How do I import a subscription from the Apple App Store or Google Play into Recurly?
  - id: list_external_subscriptions
    intent: List external subscriptions
    question: Which subscriptions from my external store are on file?
  - id: get_external_subscription
    intent: Fetch an external subscription
    question: What state is a given external subscription in?
  - id: put_external_subscription
    intent: Update an external subscription
    question: How do I change the state of an external subscription?
  - id: list_external_subscription_external_invoices
    intent: List external invoices on a subscription
    question: What external invoices are on a given subscription?
  - id: list_external_subscription_external_payment_phases
    intent: List external payment phases on a subscription
    question: What payment phases has an external subscription gone through?
  phrasing_ops: 6
  slug: recurly-external-subscription-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: A general ledger account is an account of record used to sort, store and summarize a company's transactions. Recurly supports the balance sheet (Liability) account and income (Revenue) account to be a
  name: Recurly General Ledger Account API
  phrasing_intents:
  - id: create_general_ledger_account
    intent: Create a general ledger account
    question: How do I set up a new general ledger account for revenue?
  - id: list_general_ledger_accounts
    intent: List general ledger accounts
    question: What general ledger accounts exist in my site?
  - id: get_general_ledger_account
    intent: Fetch a general ledger account
    question: What code and type does a specific ledger account have?
  - id: update_general_ledger_account
    intent: Update a general ledger account
    question: Can I change the description of an existing ledger account?
  phrasing_ops: 4
  slug: recurly-general-ledger-account-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Add gift card purchases to your checkout and allow gift card recipients to redeem the gift card for credit towards any of your products.
  name: Recurly Gift Cards API
  phrasing_intents:
  - id: list_gift_cards
    intent: List gift cards
    question: Which gift cards have been issued in my account?
  - id: create_gift_card
    intent: Create a gift card
    question: How do I issue a gift card to a customer?
  - id: get_gift_card
    intent: Get a gift card
    question: What are the details of a specific gift card?
  - id: preview_gift_card
    intent: Preview a gift card
    question: Can I preview a gift card before issuing it?
  - id: redeem_gift_card
    intent: Redeem a gift card
    question: How does a customer redeem a gift card?
  - id: lookupGiftCard
    intent: Look up a gift card
    question: Can I look up a gift card by its ID?
  phrasing_ops: 6
  slug: recurly-gift-cards-api
- baseURL: https://revrec.recurly.com
  baseurl_source: declared
  description: The Inbound APIs API from Recurly — 6 operation(s) for inbound apis.
  name: Recurly Inbound APIs API
  phrasing_intents:
  - id: postApiStageSaveOrderLines
    intent: Save order lines for a book
    question: How do I save order lines for a book?
  - id: postApiStageSaveDocLines
    intent: Save document lines for a book
    question: How do I save document lines for a book?
  - id: postApiStageSaveCostLines
    intent: Save cost lines for a book
    question: How do I save cost lines for a book?
  - id: postApiStageSaveEvents
    intent: Save events for a book
    question: How do I save events for a book?
  - id: putApiBooksCleanPipelineData
    intent: Clean pipeline data for a book
    question: How do I clean the pipeline data for a book?
  - id: postApiUploadUploadTranFile
    intent: Upload a transaction file
    question: How do I upload a transaction file?
  phrasing_ops: 6
  slug: recurly-inbound-apis-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: An invoice relates charges, credits, and payments together. When a subscription is created or renewed or a charge is created on the account, Recurly will sum the charges, discount or tax as appropriat
  name: Recurly Invoice API
  phrasing_intents:
  - id: list_account_invoices
    intent: List an account's invoices
    question: Which invoices has a customer been sent?
  - id: create_invoice
    intent: Create an invoice for pending line items
    question: How do I bill a customer for pending line items right now?
  - id: preview_invoice
    intent: Preview an invoice before creating it
    question: What would an invoice for pending line items look like before I create it?
  - id: list_invoices
    intent: List the site's invoices
    question: What invoices have been issued across the whole site?
  - id: get_invoice
    intent: Fetch an invoice
    question: What are the line items and totals on a specific invoice?
  - id: update_invoice
    intent: Update an invoice's notes or net terms
    question: Can I change the PO number or terms on an existing invoice?
  - id: get_invoice_pdf
    intent: Download an invoice as a PDF
    question: Can I download an invoice as a PDF to send to a customer?
  - id: apply_credit_balance
    intent: Apply credit to a charge invoice
    question: How do I apply a customer's available credit to a charge invoice?
  phrasing_ops: 35
  slug: recurly-invoice-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The Invoice Templates API from Recurly — 2 operation(s) for invoice templates.
  name: Recurly Invoice Templates API
  phrasing_intents:
  - id: list_invoice_templates
    intent: List invoice templates
    question: What invoice templates are available on my site?
  - id: get_invoice_template
    intent: Fetch an invoice template
    question: How do I get the details of one invoice template by its ID or code?
  - id: getInvoiceTemplate
    intent: Look up an invoice template by UUID
    question: Can I look up an invoice template using its UUID?
  phrasing_ops: 3
  slug: recurly-invoice-templates-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The invoices API from Recurly — 8 operation(s) for invoices.
  name: Recurly Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List all invoices
    question: Which invoices have failed to collect?
  - id: listAccountsInvoices
    intent: List an account's invoices
    question: What invoices has a specific customer received?
  - id: postInvoiceInvoicePendingAdjustmentsOnAccount
    intent: Invoice pending charges on an account
    question: How do I bill a customer for one-time charges before their subscription renews?
  - id: listOriginalInvoices
    intent: List charge invoices credited by a credit
    question: Which charge invoices did a credit invoice cover?
  - id: listCreditInvoices
    intent: List credit invoices issued against a charge
    question: What credits have been issued against a charge invoice?
  - id: previewInvoice
    intent: Preview an invoice before posting
    question: Can I see what an invoice would look like with estimated tax before posting it?
  - id: lookupInvoice
    intent: Look up an invoice's line items and payments
    question: What line items and payments make up a particular invoice?
  - id: editInvoice
    intent: Edit an invoice's notes and terms
    question: Can I change the customer notes on an invoice?
  phrasing_ops: 16
  slug: recurly-invoices-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: For merchants who sell the same things to many customers, documenting those offerings in a catalog allows for faster charge creation, easier management of offerings, and analytics about your offerings
  name: Recurly Item API
  phrasing_intents:
  - id: list_items
    intent: List all site items
    question: What products or line items are available in my site?
  - id: create_item
    intent: Create a site item
    question: How do I add a new product to my site?
  - id: get_item
    intent: Fetch a site item
    question: How do I look up one item by its ID or code?
  - id: update_item
    intent: Update a site item
    question: How do I rename an existing item?
  - id: deactivate_item
    intent: Deactivate a site item
    question: How do I stop new customers from buying an item?
  - id: reactivate_item
    intent: Reactivate a deactivated item
    question: How do I bring an inactive item back?
  - id: getSitesBySiteIdItems
    intent: List a site's items
    question: Which items exist in a particular site?
  - id: postSitesBySiteIdItems
    intent: Create an item in a site
    question: How do I add a product to a specific site?
  phrasing_ops: 12
  slug: recurly-item-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Line items are the charges and credits on your customer's invoices.
  name: Recurly Line Item API
  phrasing_intents:
  - id: list_account_line_items
    intent: List an account's line items
    question: What charges and credits have been added to a customer's account?
  - id: create_line_item
    intent: Add a charge or credit line item to an account
    question: How do I add a one-time charge to a customer's account?
  - id: list_invoice_line_items
    intent: List an invoice's line items
    question: What line items make up a particular invoice?
  - id: list_line_items
    intent: List all line items across the site
    question: Which line items have been added site-wide?
  - id: get_line_item
    intent: Fetch a line item
    question: How do I look up one line item by its ID?
  - id: remove_line_item
    intent: Delete an uninvoiced line item
    question: How do I remove a line item that hasn't been invoiced yet?
  - id: list_subscription_line_items
    intent: List a subscription's line items
    question: What line items are on a customer's subscription?
  - id: getSitesBySiteIdAccountsByAccountIdLineItems
    intent: List an account's line items (site-scoped)
    question: How do I list an account's line items using the site-scoped endpoint?
  phrasing_ops: 14
  slug: recurly-line-item-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: A measured unit describes a usage-based add-on's usage. If different usage-based add-ons share the same measured unit, you can report on customer usage for those add-ons at the aggregated measured uni
  name: Recurly Measured Unit API
  phrasing_intents:
  - id: list_measured_unit
    intent: List measured units on the main site
    question: What measured units are defined on my main site?
  - id: create_measured_unit
    intent: Create a measured unit on the main site
    question: How do I define a new measured unit like GB of storage on my main site?
  - id: get_measured_unit
    intent: Fetch a measured unit on the main site
    question: What are the details of a measured unit on my main site?
  - id: update_measured_unit
    intent: Update a measured unit on the main site
    question: How do I rename a measured unit on my main site?
  - id: remove_measured_unit
    intent: Delete a measured unit on the main site
    question: How do I delete a measured unit from my main site?
  - id: getSitesBySiteIdMeasuredUnits
    intent: List measured units on a site
    question: What measured units exist on a particular site?
  - id: postSitesBySiteIdMeasuredUnits
    intent: Create a measured unit on a site
    question: How do I define a measured unit on a specific site?
  - id: getSitesBySiteIdMeasuredUnitsByMeasuredUnitId
    intent: Fetch a measured unit on a site
    question: What are the details of a measured unit on a specific site?
  phrasing_ops: 10
  slug: recurly-measured-unit-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The Memberships API API from Recurly — 2 operation(s) for memberships api.
  name: Recurly Memberships API
  phrasing_intents:
  - id: listMemberships
    intent: List lifetime memberships
    question: Which lifetime memberships have been issued to a subscriber?
  - id: createMembership
    intent: Issue a lifetime membership
    question: How do I give a customer a lifetime membership?
  phrasing_ops: 2
  slug: recurly-memberships-api-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The OneTimeAddOns API API from Recurly — 2 operation(s) for onetimeaddons api.
  name: Recurly OneTimeAddOns API
  phrasing_intents:
  - id: createOneTimeAddOn
    intent: Add a one-time add-on to an upcoming order
    question: How do I charge a customer a one-time fee on their next order?
  - id: updateOneTimeAddOn
    intent: Change a one-time add-on's quantity or variant
    question: Can I change the quantity of an add-on on an upcoming order?
  - id: deleteOneTimeAddOn
    intent: Remove a one-time add-on
    question: How do I remove a one-time add-on from an upcoming order?
  phrasing_ops: 3
  slug: recurly-onetimeaddons-api-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The OrderLineItems API API from Recurly — 1 operation(s) for orderlineitems api.
  name: Recurly OrderLineItems API
  phrasing_intents:
  - id: listOrderLineItems
    intent: List order line items
    question: What line items were included in a customer's order?
  phrasing_ops: 1
  slug: recurly-orderlineitems-api-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The Orders API API from Recurly — 2 operation(s) for orders api.
  name: Recurly Orders API
  phrasing_intents:
  - id: listOrders
    intent: List orders
    question: What orders have been placed on a subscription?
  - id: getOrdersCount
    intent: Count orders
    question: How many orders exist on a subscription?
  phrasing_ops: 2
  slug: recurly-orders-api-api
- baseURL: https://revrec.recurly.com
  baseurl_source: declared
  description: The Outbound Report APIs API from Recurly — 6 operation(s) for outbound report apis.
  name: Recurly Outbound Report APIs API
  phrasing_intents:
  - id: postApiReportGetReportData
    intent: Request a revenue report
    question: How do I pull a revenue report for a period?
  - id: getApiTransferGetTransferBatches
    intent: List transfer batches for a period
    question: Which transfer batches have been created for a period?
  - id: getApiTransferGetEligibleTransferBatches
    intent: List transfer batches ready to run
    question: Which transfer batches are eligible to run?
  - id: getApiTransferGetEligibleApproveBatches
    intent: List transfer batches ready to approve
    question: Which transfer batches are eligible for approval?
  - id: putApiTransferMarkTransferred
    intent: Mark a transfer batch as transferred
    question: How do I mark a transfer batch as transferred?
  - id: putApiTransferApproveTransferBatch
    intent: Approve a transfer batch
    question: How do I approve a transfer batch?
  phrasing_ops: 6
  slug: recurly-outbound-report-apis-api
- baseURL: https://conduit.redfast.com
  baseurl_source: declared
  description: The Paths API from Recurly — 5 operation(s) for paths.
  name: Recurly Paths API
  phrasing_intents:
  - id: impression-api
    intent: Record a path impression
    question: How do I record that a user saw a path on my site?
  - id: dismiss-api
    intent: Record a path dismissal
    question: How do I record that a user dismissed a path?
  - id: goal-api
    intent: Record a path goal completion
    question: How do I record that a user completed a goal on a path?
  - id: holdout-api
    intent: Record a path holdout
    question: How do I record that a user was held out of a path?
  - id: reset-api
    intent: Reset all path goals for a user
    question: How do I reset a user's path goals?
  phrasing_ops: 5
  slug: recurly-paths-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: A performance obligation is a promise to provide a distinct good or service or a series of distinct goods or services as defined by the revenue standard. Performance obligations are completed and reve
  name: Recurly Performance Obligations API
  phrasing_intents:
  - id: get_performance_obligation
    intent: Get a performance obligation
    question: What does a single performance obligation cover?
  - id: get_performance_obligations
    intent: List performance obligations
    question: Which performance obligations exist on my site?
  phrasing_ops: 2
  slug: recurly-performance-obligations-api
- baseURL: https://conduit.redfast.com
  baseurl_source: declared
  description: The Ping API from Recurly — 2 operation(s) for ping.
  name: Recurly Ping API
  phrasing_intents:
  - id: ping-api
    intent: Ping the Redfast backend
    question: How do I start a session with the Redfast backend?
  - id: usage-tracker-api
    intent: Track custom usage events
    question: How do I send a custom usage tracker event?
  phrasing_ops: 2
  slug: recurly-ping-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The plan-add-ons API from Recurly — 3 operation(s) for plan-add-ons.
  name: Recurly Plan Add Ons API
  phrasing_intents:
  - id: listPlansAddOns
    intent: List a plan's add-ons
    question: Which add-ons are attached to a subscription plan?
  - id: createPlanAddOn
    intent: Add an add-on to a plan
    question: How do I add a usage-based add-on to a plan?
  - id: lookupPlanAddOn
    intent: Get an add-on on a plan
    question: What price and type does a particular add-on on a plan have?
  - id: updatePlanAddOn
    intent: Change an add-on's pricing on a plan
    question: Can I raise the price of an add-on on a plan without affecting existing subscriptions?
  - id: deletePlanAddOn
    intent: Remove an add-on from a plan
    question: How do I remove an add-on from a plan?
  - id: lookupAnAddOn
    intent: Get an add-on by plan and add-on code
    question: What does a plan add-on cost, regardless of which plan it's on?
  phrasing_ops: 6
  slug: recurly-plan-add-ons-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: A plan tells Recurly how often and how much to charge your customers. Plans can be created with free trials, optional products (called add-ons), setup fees, and more.
  name: Recurly Plan API
  phrasing_intents:
  - id: list_plans
    intent: List plans on the current site
    question: What plans are available on my current site?
  - id: create_plan
    intent: Create a plan on the current site
    question: How do I create a new plan on my current site?
  - id: get_plan
    intent: Fetch a plan on the current site
    question: How do I look up a plan on my current site?
  - id: update_plan
    intent: Update a plan on the current site
    question: Can I change a plan's trial length on the current site?
  - id: remove_plan
    intent: Delete a plan on the current site
    question: How do I delete a plan from my current site?
  - id: getSitesBySiteIdPlans
    intent: List plans on a site
    question: What plans exist on a given site?
  - id: postSitesBySiteIdPlans
    intent: Create a plan on a site
    question: How do I create a plan on a specific site?
  - id: getSitesBySiteIdPlansByPlanId
    intent: Fetch a plan on a site
    question: How do I fetch a plan on a specific site?
  phrasing_ops: 10
  slug: recurly-plan-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The plans API from Recurly — 2 operation(s) for plans.
  name: Recurly Plans API
  phrasing_intents:
  - id: listPlans
    intent: List subscription plans
    question: Which subscription plans do I have?
  - id: createPlan
    intent: Create a subscription plan
    question: How do I create a new subscription plan for my plans catalog?
  - id: lookupPlan
    intent: Get a subscription plan
    question: What are the details of a particular plan?
  - id: updatePlan
    intent: Update a subscription plan
    question: How do I change the price of an existing plan?
  - id: deletePlan
    intent: Delete a subscription plan
    question: How do I deactivate a plan so no new subscriptions can use it?
  phrasing_ops: 5
  slug: recurly-plans-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The Price Segment API from Recurly — 2 operation(s) for price segment.
  name: Recurly Price Segment API
  phrasing_intents:
  - id: list_price_segments
    intent: List price segments
    question: Which price segments are set up on my site?
  - id: get_price_segment
    intent: Fetch a price segment
    question: What are the details of one price segment?
  phrasing_ops: 2
  slug: recurly-price-segment-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The Products API API from Recurly — 1 operation(s) for products api.
  name: Recurly Products API
  phrasing_intents:
  - id: getProducts
    intent: List products
    question: What products are available to sell?
  phrasing_ops: 1
  slug: recurly-products-api-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: A purchase is a checkout containing at least one or more subscriptions or one-time charges (line items) and supports both coupon and gift card redemptions. All items purchased will be on one invoice a
  name: Recurly Purchase API
  phrasing_intents:
  - id: create_purchase
    intent: Create a purchase with subscriptions and line items
    question: How do I create a purchase that includes new subscriptions and one-time charges?
  - id: preview_purchase
    intent: Preview a purchase before creating it
    question: Can I see what a purchase would cost before actually creating it?
  - id: create_pending_purchase
    intent: Create a pending purchase
    question: Can I request a pending purchase before the customer pays?
  - id: create_authorize_purchase
    intent: Authorize a purchase for later capture
    question: Can I authorize a purchase now and capture the payment later?
  - id: create_capture_purchase
    intent: Capture an authorized purchase
    question: How do I capture the funds from an authorized purchase?
  - id: cancelPurchase
    intent: Cancel an authorized purchase
    question: Can I cancel an authorized purchase before it is captured?
  - id: postSitesBySiteIdPurchases
    intent: Create a purchase on a site's hosted checkout
    question: How do I create a purchase through a site's hosted checkout?
  - id: postSitesBySiteIdPurchasesPreview
    intent: Preview a purchase on a site's hosted checkout
    question: Can I preview a purchase on a site's hosted checkout before creating it?
  phrasing_ops: 8
  slug: recurly-purchase-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Revenue recovery
  name: Recurly Revenue Recovery API
  phrasing_intents:
  - id: create_invoice_retry
    intent: Create a revenue recovery invoice
    question: How do I bill a customer again for a past-due subscription?
  phrasing_ops: 1
  slug: recurly-revenue-recovery-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Shipping addresses are tied to a customer's account. Each account can have up to 20 different shipping addresses, and if you have enabled multiple subscriptions per account, you can associate differen
  name: Recurly Shipping Address API
  phrasing_intents:
  - id: list_shipping_addresses
    intent: List an account's shipping addresses
    question: What shipping addresses are on file for a customer?
  - id: create_shipping_address
    intent: Add a shipping address to an account
    question: How do I add a new shipping address for a customer?
  - id: get_shipping_address
    intent: Get one shipping address
    question: What are the details of a specific shipping address?
  - id: update_shipping_address
    intent: Update a shipping address
    question: How do I correct the zip code on an existing shipping address?
  - id: remove_shipping_address
    intent: Remove a shipping address
    question: How do I delete a shipping address from an account?
  - id: getSitesBySiteIdAccountsByAccountIdShippingAddresses
    intent: List an account's shipping addresses in a site
    question: What shipping addresses does a customer have in a specific site?
  - id: postSitesBySiteIdAccountsByAccountIdShippingAddresses
    intent: Add a shipping address to an account in a site
    question: How do I add a shipping address for a customer in a particular site?
  - id: getSitesBySiteIdAccountsByAccountIdShippingAddressesByShippingAddressId
    intent: Get one shipping address in a site
    question: What are the details of a shipping address in a specific site?
  phrasing_ops: 10
  slug: recurly-shipping-address-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Shipping methods offered to send products to customers.
  name: Recurly Shipping Method API
  phrasing_intents:
  - id: list_shipping_methods
    intent: List shipping methods for a site
    question: What shipping methods are available for my site?
  - id: create_shipping_method
    intent: Create a shipping method
    question: How do I add a new shipping method to my site?
  - id: get_shipping_method
    intent: Fetch a shipping method
    question: How do I look up one shipping method by its ID?
  - id: update_shipping_method
    intent: Update a shipping method
    question: Can I rename an existing shipping method?
  - id: deactivate_shipping_method
    intent: Deactivate a shipping method
    question: How do I stop a shipping method from being offered to new customers?
  - id: getSitesBySiteIdShippingMethods
    intent: List a site's shipping methods
    question: Can I list shipping methods for a specific site?
  - id: postSitesBySiteIdShippingMethods
    intent: Create a shipping method on a site
    question: How do I add a shipping method to a particular site?
  - id: getSitesBySiteIdShippingMethodsById
    intent: Fetch a shipping method on a site
    question: How do I look up a shipping method on a specific site?
  phrasing_ops: 10
  slug: recurly-shipping-method-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The Site API from Recurly — 2 operation(s) for site.
  name: Recurly Site API
  phrasing_intents:
  - id: list_sites
    intent: List sites
    question: How do I find the site ID I need for other requests?
  - id: get_site
    intent: Fetch a site
    question: How do I look up a site by its ID or subdomain?
  phrasing_ops: 2
  slug: recurly-site-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The Subscribers API API from Recurly — 5 operation(s) for subscribers api.
  name: Recurly Subscribers API
  phrasing_intents:
  - id: listSubscriptionsBySubscriber
    intent: List a subscriber's subscriptions
    question: What subscriptions does a particular subscriber have?
  - id: listSubscribers
    intent: List subscribers
    question: Who are all the subscribers in my store?
  - id: getSubscriber
    intent: Get a subscriber
    question: What are the details of one subscriber?
  - id: patchSubscriber
    intent: Update a subscriber's profile
    question: How do I update a subscriber's name and phone number?
  - id: getSubscriberPaymentMethods
    intent: List a subscriber's payment methods
    question: Which payment methods are on file for a subscriber?
  - id: postSubscriberPortalToken
    intent: Get a login token for a subscriber portal
    question: How does a subscriber log in to their billing portal?
  phrasing_ops: 6
  slug: recurly-subscribers-api-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Subscriptions are created when your customers subscribe to one of your plans. The customer's subscription tells Recurly when and how much to bill the customer.
  name: Recurly Subscription API
  phrasing_intents:
  - id: list_account_subscriptions
    intent: List an account's subscriptions
    question: Which subscriptions does a customer have?
  - id: list_subscriptions
    intent: List all subscriptions on a site
    question: What subscriptions exist across my whole site?
  - id: create_subscription
    intent: Create a subscription for an account
    question: How do I sign a customer up for a plan?
  - id: get_subscription
    intent: Fetch a subscription
    question: What are the details of one subscription?
  - id: update_subscription
    intent: Change a subscription's settings
    question: Can I change the collection method on an existing subscription?
  - id: terminate_subscription
    intent: Immediately cancel a subscription
    question: How do I cancel a subscription and refund its last invoice?
  - id: cancel_subscription
    intent: Cancel a subscription at the end of its cycle
    question: Can I cancel a subscription so it stops billing at the end of the current cycle?
  - id: reactivate_subscription
    intent: Reactivate a canceled subscription
    question: Can I bring a canceled subscription back to life?
  phrasing_ops: 24
  slug: recurly-subscription-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Subscription changes alter subscription in a way that might affect the invoiced amount, such as changing the plan, add-ons, quantities, or shipping address. Changes can be made immediately in the curr
  name: Recurly Subscription Change API
  phrasing_intents:
  - id: get_subscription_change
    intent: Get a subscription's pending change
    question: What change is pending on a subscription right now?
  - id: create_subscription_change
    intent: Submit a pending subscription change
    question: How do I upgrade a customer to a higher plan?
  - id: remove_subscription_change
    intent: Delete a subscription's pending change
    question: How do I cancel a pending subscription change?
  - id: preview_subscription_change
    intent: Preview a subscription change without saving it
    question: Can I preview what a plan change will cost before saving it?
  - id: getSitesBySiteIdSubscriptionsBySubscriptionIdChange
    intent: Get a subscription's pending change
    question: Is there a change queued up on a subscription that hasn't taken effect yet?
  - id: postSitesBySiteIdSubscriptionsBySubscriptionIdChange
    intent: Submit a pending change on a site subscription
    question: How do I upgrade a customer's subscription in a specific site?
  - id: deleteSitesBySiteIdSubscriptionsBySubscriptionIdChange
    intent: Delete a pending change on a site subscription
    question: How do I cancel a pending change on a site subscription?
  - id: postSitesBySiteIdSubscriptionsBySubscriptionIdChangePreview
    intent: Preview a site subscription change
    question: Can I preview a plan change on a site subscription without saving it?
  phrasing_ops: 8
  slug: recurly-subscription-change-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The Subscription Offers API API from Recurly — 2 operation(s) for subscription offers api.
  name: Recurly Subscription Offers API
  phrasing_intents:
  - id: listSubscriptionOffers
    intent: List subscription offers
    question: Which subscription offers are available to customers?
  - id: getSubscriptionOffer
    intent: Get a subscription offer
    question: How do I look up one subscription offer by id?
  phrasing_ops: 2
  slug: recurly-subscription-offers-api-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The SubscriptionActivities API API from Recurly — 1 operation(s) for subscriptionactivities api.
  name: Recurly SubscriptionActivities API
  phrasing_intents:
  - id: listSubscriptionActivities
    intent: List subscription activities
    question: What has happened on a subscription over time?
  phrasing_ops: 1
  slug: recurly-subscriptionactivities-api-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The SubscriptionDiscountCodes API API from Recurly — 1 operation(s) for subscriptiondiscountcodes api.
  name: Recurly SubscriptionDiscountCodes API
  phrasing_intents:
  - id: listSubscriptionDiscountCodes
    intent: List subscription discount codes
    question: What discount codes are available for subscriptions?
  phrasing_ops: 1
  slug: recurly-subscriptiondiscountcodes-api-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The SubscriptionLines API API from Recurly — 7 operation(s) for subscriptionlines api.
  name: Recurly SubscriptionLines API
  phrasing_intents:
  - id: listSubscriptionLines
    intent: List subscription lines
    question: Which products are in a customer's subscription?
  - id: createSubscriptionLine
    intent: Add a product variant to a subscription
    question: How do I add a new product variant to a subscription?
  - id: getSubscriptionLine
    intent: Get a subscription line
    question: What variant and quantity does a subscription line contain?
  - id: deleteSubscriptionLine
    intent: Remove a subscription line
    question: How do I remove a product from a subscription?
  - id: createSubscriptionLineSchedule
    intent: Schedule a subscription line delivery
    question: Can I make a subscription line ship every other delivery?
  - id: updateSubscriptionLineSchedule
    intent: Change a subscription line's delivery schedule
    question: Can I change how often a subscription line ships?
  - id: deleteSubscriptionLineSchedule
    intent: Stop scheduling a subscription line
    question: How do I make a subscription line ship every delivery again?
  - id: updateSubscriptionLineCustomAttributes
    intent: Update a subscription line's custom attributes
    question: How do I change the custom fields on a subscription line variant?
  phrasing_ops: 11
  slug: recurly-subscriptionlines-api-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The Subscriptions API API from Recurly — 17 operation(s) for subscriptions api.
  name: Recurly Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List subscriptions
    question: Which subscriptions are active or paused right now?
  - id: createSubscription
    intent: Create a subscription
    question: How do I start a subscription for a customer?
  - id: getSubscriptionsCount
    intent: Count subscriptions
    question: How many subscriptions do we have?
  - id: getSubscription
    intent: Get a subscription
    question: What are the details of a subscription?
  - id: getSubscriptionBillingDeliveryCadenceUpdatePreview
    intent: Preview a subscription cadence change
    question: What would a subscription's billing and delivery cadence change look like before I apply it?
  - id: updateSubscriptionStatus
    intent: Change a subscription's status
    question: How do I cancel a subscription?
  - id: updateSubscriptionPaymentMethod
    intent: Email a customer to update their payment method
    question: How do I get a customer to update their card?
  - id: applySubscriptionDiscountCode
    intent: Apply a discount code to a subscription
    question: How do I give a subscriber a discount?
  phrasing_ops: 19
  slug: recurly-subscriptions-api-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The subscriptions API from Recurly — 10 operation(s) for subscriptions.
  name: Recurly Subscriptions API
  phrasing_intents:
  - id: listAccountsSubscriptions
    intent: List an account's subscriptions
    question: What subscriptions does a particular customer have?
  - id: previewSubscription
    intent: Preview a new subscription
    question: How would a new subscription look before I create it?
  - id: listSubscriptions
    intent: List all subscriptions
    question: Which subscriptions are active across the whole site?
  - id: createSubscription
    intent: Create a subscription
    question: How do I create a subscription for a customer?
  - id: lookupSubscription
    intent: Get a subscription's details
    question: What are the details of a specific subscription?
  - id: updateSubscription
    intent: Update a subscription immediately
    question: Can I change a subscription's plan right away?
  - id: updateSubscriptionNotes
    intent: Update a subscription's invoice notes
    question: Can I add notes to a subscription's invoices before it renews?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a subscription so it expires at the end of the current term?
  phrasing_ops: 15
  slug: recurly-subscriptions-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The SwapAndAddOnOptions API API from Recurly — 1 operation(s) for swapandaddonoptions api.
  name: Recurly SwapAndAddOnOptions API
  phrasing_intents:
  - id: listSwapAndAddOnOptions
    intent: List swap and add-on options
    question: What swap and add-on options are available for a subscription?
  phrasing_ops: 1
  slug: recurly-swapandaddonoptions-api-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Purchasing information is sent to your payment gateway in an action called a transaction. This includes the customer's billing information and the amount of money to be charged, voided, or refunded.
  name: Recurly Transaction API
  phrasing_intents:
  - id: list_account_transactions
    intent: List one account's transactions
    question: What transactions has a particular customer had?
  - id: list_transactions
    intent: List all transactions across the site
    question: What transactions have happened site-wide?
  - id: get_transaction
    intent: Get a transaction
    question: How do I look up one transaction by its ID?
  - id: getSitesBySiteIdAccountsByAccountIdTransactions
    intent: List an account's transactions from a site path
    question: Can I list an account's transactions using the site-scoped account path?
  - id: getSitesBySiteIdTransactions
    intent: List a site's transactions
    question: How do I see all transactions for a site?
  - id: getSitesBySiteIdTransactionsByTransactionId
    intent: Get a transaction from a site path
    question: Can I fetch one transaction using the site-scoped path?
  phrasing_ops: 6
  slug: recurly-transaction-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: The transactions API from Recurly — 3 operation(s) for transactions.
  name: Recurly Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List all transactions
    question: Which transactions have failed or been voided?
  - id: createTransaction
    intent: Charge a card and create the account in one step
    question: How do I charge a new customer and create their account in one step?
  - id: listAccountsTransactions
    intent: List one account's transactions
    question: What transactions has a particular customer had?
  - id: lookupTransaction
    intent: Look up a transaction by UUID
    question: What happened when a specific transaction failed?
  - id: getTransactionsById
    intent: Look up a transaction
    question: What was charged on a specific transaction and when?
  phrasing_ops: 5
  slug: recurly-transactions-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Unique coupon codes are generated from bulk coupons.
  name: Recurly Unique Coupon Code API
  phrasing_intents:
  - id: generate_unique_coupon_codes
    intent: Generate many unique codes for a bulk coupon
    question: How do I generate a batch of unique coupon codes for a bulk coupon?
  - id: generate_unique_coupon_codes_sync
    intent: Generate up to 200 unique codes synchronously
    question: Can I get the generated unique codes back immediately instead of later?
  - id: list_unique_coupon_codes
    intent: List unique codes on a bulk coupon
    question: Which unique codes have been issued for a bulk coupon?
  - id: get_unique_coupon_code
    intent: Fetch a unique coupon code
    question: What is the status of one specific unique coupon code?
  - id: deactivate_unique_coupon_code
    intent: Deactivate a unique coupon code
    question: How do I expire a single unique code so it can no longer be redeemed?
  - id: reactivate_unique_coupon_code
    intent: Restore a deactivated unique code
    question: Can I bring back a unique code I deactivated earlier?
  - id: postSitesBySiteIdCouponsByCouponIdGenerate
    intent: Generate unique codes for a coupon on a site
    question: How do I generate unique codes for a coupon on a specific site?
  - id: getSitesBySiteIdCouponsByCouponIdUniqueCouponCodes
    intent: List a bulk coupon's unique codes
    question: What unique redemption codes were issued for one bulk discount coupon?
  phrasing_ops: 11
  slug: recurly-unique-coupon-code-api
- baseURL: https://v3.recurly.com
  baseurl_source: declared
  description: Send Recurly your customer usage and we will automatically bill them in arrears at the end of the billing cycle. For more info on usage-based billing, [click here](https://docs.recurly.com/docs/usage-
  name: Recurly Usage API
  phrasing_intents:
  - id: list_usage
    intent: List usage records for a subscription add-on
    question: How do I see the usage a customer racked up on an add-on?
  - id: create_usage
    intent: Log usage on a subscription add-on
    question: How do I record a customer's usage on an add-on?
  - id: get_usage
    intent: Get a usage record
    question: How do I look up one usage record?
  - id: update_usage
    intent: Update a usage record
    question: Can I correct the amount on a usage record?
  - id: remove_usage
    intent: Delete a usage record
    question: How do I remove a usage record?
  - id: getSitesBySiteIdSubscriptionsBySubscriptionIdAddOnsByAddOnIdUsage
    intent: List a subscription add-on's usage records
    question: How do I see how much a specific add-on has been used on a subscription?
  - id: postSitesBySiteIdSubscriptionsBySubscriptionIdAddOnsByAddOnIdUsage
    intent: Log usage against a subscription add-on
    question: How do I record that a customer used extra data on a subscription add-on?
  - id: getSitesBySiteIdUsageByUsageId
    intent: Get a usage record for a site
    question: How do I look up a usage record on a specific site?
  phrasing_ops: 10
  slug: recurly-usage-api
- baseURL: https://subs.api.recurlycommerce.com
  baseurl_source: declared
  description: The Webhooks API API from Recurly — 3 operation(s) for webhooks api.
  name: Recurly Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook
    question: How do I send subscription events to my own endpoint?
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my account?
  - id: getWebhook
    intent: Get a webhook
    question: What address and topic does a specific webhook use?
  - id: patchWebhook
    intent: Update a webhook's address
    question: Can I change where an existing webhook sends events?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop an endpoint from receiving events by removing its webhook?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: How do I check that my endpoint receives webhook events?
  phrasing_ops: 6
  slug: recurly-webhooks-api-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The account-acquisition API from Recurly — 1 operation(s) for account-acquisition.
  name: Recurly Account Acquisition API
  phrasing_intents:
  - id: createAccountAcquisition
    intent: Create an account's acquisition data
    question: How do I add acquisition data to a new account?
  - id: lookupAccountAcquisition
    intent: Look up an account's acquisition data
    question: How much did it cost to acquire a particular customer?
  - id: updateAccountAcquisition
    intent: Set or change an account's acquisition data
    question: Can I change the marketing channel or campaign on an account?
  - id: clearAccountAcquisition
    intent: Remove an account's acquisition data
    question: Can I wipe the acquisition cost off an account?
  phrasing_ops: 4
  slug: recurly-account-acquisition-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The credit-payments API from Recurly — 3 operation(s) for credit-payments.
  name: Recurly Credit Payments API
  phrasing_intents:
  - id: listCreditPayments
    intent: List credit payments across the site
    question: Which credit payments have been issued site-wide?
  - id: lookupCreditPayment
    intent: Look up a credit payment by UUID
    question: How do I fetch one credit payment when I have its UUID?
  - id: listCreditPaymentsOnAccount
    intent: List credit payments on an account
    question: What credit payments have been issued to a particular customer?
  phrasing_ops: 3
  slug: recurly-credit-payments-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The exports API from Recurly — 3 operation(s) for exports.
  name: Recurly Exports API
  phrasing_intents:
  - id: listExportDates
    intent: List dates with available exports
    question: Which dates have automated export files available?
  - id: listDatesExportFiles
    intent: List export files for a date
    question: What export files exist for a given date?
  - id: downloadExportFile
    intent: Get a download URL for an export file
    question: How do I download an export file for a date?
  phrasing_ops: 3
  slug: recurly-exports-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The external-accounts API from Recurly — 2 operation(s) for external-accounts.
  name: Recurly External Accounts API
  phrasing_intents:
  - id: listAccountExternalAccounts
    intent: List an account's external accounts
    question: Which Apple App Store or Google Play accounts are connected to a customer?
  - id: createAccountExternalAccounts
    intent: Connect an external account to an account
    question: How do I link a customer's Apple App Store account to their account?
  - id: fetchAccountExternalAccount
    intent: Get an external account on an account
    question: What type is a specific external account on an account?
  - id: udpateAccountExternalAccount
    intent: Update an external account on an account
    question: Can I change the account code of an external account?
  - id: deleteAccountExternalAccount
    intent: Delete an external account record
    question: How do I unlink an external account from a customer?
  phrasing_ops: 5
  slug: recurly-external-accounts-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The external-invoices API from Recurly — 2 operation(s) for external-invoices.
  name: Recurly External Invoices API
  phrasing_intents:
  - id: listExternalInvoices
    intent: List external invoices
    question: Which external invoices have been created on my site?
  - id: fetchExternalInvoice
    intent: Get an external invoice
    question: How do I look up one external invoice by its ID?
  phrasing_ops: 2
  slug: recurly-external-invoices-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The external-payment-phases API from Recurly — 3 operation(s) for external-payment-phases.
  name: Recurly External Payment Phases API
  phrasing_intents:
  - id: listExternalSubscriptionsExternalPaymentPhases
    intent: List payment phases on an external subscription
    question: What payment phases are set up on an external subscription?
  - id: getExternalSubscriptionExternalPaymentPhase
    intent: Get a payment phase on an external subscription
    question: How do I fetch one payment phase from an external subscription?
  - id: getExternalPaymentPhase
    intent: Get an external payment phase
    question: Can I fetch an external payment phase by its ID without the subscription?
  phrasing_ops: 3
  slug: recurly-external-payment-phases-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The external-product-references API from Recurly — 3 operation(s) for external-product-references.
  name: Recurly External Product References API
  phrasing_intents:
  - id: getExternalProductReference
    intent: Look up an external product reference
    question: How do I find the external product reference for an app store product?
  - id: listExternalProductExternalProductReference
    intent: List external product references for an external product
    question: Which external product references are attached to an external product?
  - id: createExternalProductExternalProductReference
    intent: Attach an external product reference to a product
    question: How do I link an app store product to a Recurly product?
  - id: getExternalProductExternalProductReference
    intent: Fetch an external product reference on a product
    question: Can I read one external product reference on an external product?
  - id: deleteExternalProductExternalProductReference
    intent: Deactivate an external product reference
    question: How do I unlink an app store product from a Recurly product?
  phrasing_ops: 5
  slug: recurly-external-product-references-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The external-products API from Recurly — 2 operation(s) for external-products.
  name: Recurly External Products API
  phrasing_intents:
  - id: listExternalProducts
    intent: List external products from the App Store or Google Play
    question: Which in-app products from the App Store or Google Play are synced with Recurly?
  - id: createExternalProducts
    intent: Create an external product
    question: How do I add an in-app product from the App Store or Google Play to Recurly?
  - id: fetchExternalProduct
    intent: Get an external product
    question: What are the details of a specific external product?
  - id: updateExternalProducts
    intent: Update an external product
    question: How do I change the plan code of an external product?
  - id: deactivateExternalProduct
    intent: Deactivate an external product
    question: How do I stop syncing an external product?
  phrasing_ops: 5
  slug: recurly-external-products-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The external-subscriptions API from Recurly — 3 operation(s) for external-subscriptions.
  name: Recurly External Subscriptions API
  phrasing_intents:
  - id: listExternalSubscriptions
    intent: List external subscriptions
    question: Which subscriptions are managed by Apple or Google Play?
  - id: fetchExternalSubscription
    intent: Get an external subscription
    question: How do I look up one external subscription by ID?
  - id: listExternalSubscriptionsExternalInvoices
    intent: List external invoices for a subscription
    question: What external invoices are on a subscription?
  phrasing_ops: 3
  slug: recurly-external-subscriptions-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: A general ledger account is an account of record used to sort, store and summarize a company's transactions. Recurly supports the balance sheet (Liability) account and income (Revenue) account to be a
  name: Recurly General Ledger Accounts API
  phrasing_intents:
  - id: list_general_ledger_accounts
    intent: List general ledger accounts
    question: Which general ledger accounts exist in my system?
  - id: create_general_ledger_account
    intent: Create a general ledger account
    question: How do I set up a new revenue or liability account for tracking?
  - id: lookup_general_ledger_account
    intent: Look up a general ledger account
    question: What code and type does a specific ledger account have?
  - id: update_general_ledger_account
    intent: Update a general ledger account
    question: Can I change the description of an existing ledger account?
  phrasing_ops: 4
  slug: recurly-general-ledger-accounts-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The items API from Recurly — 3 operation(s) for items.
  name: Recurly Items API
  phrasing_intents:
  - id: listItems
    intent: List catalog items
    question: What items are in my subscription catalog?
  - id: createItem
    intent: Create a catalog item
    question: How do I add a new product to the catalog?
  - id: lookupItem
    intent: Look up a catalog item
    question: What are the details of a catalog item?
  - id: updateItem
    intent: Update a catalog item
    question: How do I rename an item in the catalog?
  - id: deactivateItem
    intent: Deactivate a catalog item
    question: How do I stop selling an item?
  - id: reactivateItem
    intent: Reactivate a deactivated item
    question: How do I bring an inactive item back?
  phrasing_ops: 6
  slug: recurly-items-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The measured-units API from Recurly — 2 operation(s) for measured-units.
  name: Recurly Measured Units API
  phrasing_intents:
  - id: listMeasuredUnits
    intent: List measured units
    question: What measured units are defined on my site?
  - id: createMeasuredUnit
    intent: Create a measured unit
    question: How do I define a new unit for usage-based pricing?
  - id: lookupMeasuredUnit
    intent: Look up a measured unit
    question: What display name and description does a measured unit have?
  - id: updateMeasuredUnit
    intent: Update a measured unit
    question: Can I rename an existing measured unit?
  - id: deleteMeasuredUnit
    intent: Delete a measured unit
    question: How do I remove a measured unit I no longer use?
  phrasing_ops: 5
  slug: recurly-measured-units-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The purchases API from Recurly — 6 operation(s) for purchases.
  name: Recurly Purchases API
  phrasing_intents:
  - id: createPurchase
    intent: Create a purchase with subscriptions or adjustments
    question: How do I bill a customer for a subscription and one-time charges in a single invoice?
  - id: previewPurchase
    intent: Preview a purchase without creating it
    question: Can I see what a purchase would cost before actually billing the customer?
  - id: authorizePurchase
    intent: Authorize a purchase for later capture
    question: How do I authorize a payment without capturing it right away?
  - id: pendingPurchase
    intent: Submit a purchase for Adyen HPP or online banking
    question: How do I submit a purchase for payment through Adyen Hosted Payment Pages?
  - id: capturePurchase
    intent: Capture an authorized purchase
    question: How do I capture a payment that was previously authorized?
  - id: cancelPurchase
    intent: Cancel an authorized purchase
    question: How do I cancel a payment authorization that hasn't been captured yet?
  phrasing_ops: 6
  slug: recurly-purchases-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The shipping-addresses API from Recurly — 2 operation(s) for shipping-addresses.
  name: Recurly Shipping Addresses API
  phrasing_intents:
  - id: listAccountsShippingAddress
    intent: List an account's shipping addresses
    question: What shipping addresses are on file for a customer?
  - id: createShippingAddress
    intent: Add a shipping address to an account
    question: How do I add a new shipping address to a customer's account?
  - id: updateShippingAddress
    intent: Update an account's shipping address
    question: How do I change the address on an existing shipping address?
  - id: deleteShippingAddress
    intent: Remove a shipping address from an account
    question: How do I remove a shipping address from a customer?
  phrasing_ops: 4
  slug: recurly-shipping-addresses-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The shipping-fees API from Recurly — 2 operation(s) for shipping-fees.
  name: Recurly Shipping Fees API
  phrasing_intents:
  - id: listShippingMethods
    intent: List shipping methods
    question: Which shipping methods are available for my store?
  - id: lookupShippingMethod
    intent: Look up a shipping method
    question: How do I find the details of one shipping method by its code?
  phrasing_ops: 2
  slug: recurly-shipping-fees-api
- baseURL: https://mcp.recurly.com/mcp
  baseurl_source: declared
  description: The subscription-usage-records API from Recurly — 2 operation(s) for subscription-usage-records.
  name: Recurly Subscription Usage Records API
  phrasing_intents:
  - id: listSubscriptionAddOnsUsage
    intent: List usage for a usage-based add-on
    question: How do I see unbilled usage for a usage-based add-on?
  - id: logUsage
    intent: Log usage for a usage-based add-on
    question: How do I record a customer's usage against a usage-based add-on?
  - id: lookupUsageRecord
    intent: Look up a usage record
    question: How do I see one usage record for a usage-based add-on?
  - id: updateUsageRecord
    intent: Correct a usage record before it is billed
    question: Can I fix a usage record after logging it but before it is billed?
  - id: deleteUsageRecord
    intent: Delete a usage record before it is billed
    question: Can I delete a usage record that hasn't been billed yet?
  phrasing_ops: 5
  slug: recurly-subscription-usage-records-api
artifact_total: 248
asyncapis:
- description: ''
  name: Recurly Webhooks
  slug: recurly-webhooks
common:
- group: other
  href: https://artifacts.apis.io/recurly/overlays/recurly-account-acquisition-info-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/recurly-account-acquisition-info-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/recurly/capabilities/recurly-capability-edges.yml
  title: Recurly Business Capability Map
  type: CapabilityMap
  url: capabilities/recurly-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/recurly/asyncapi/recurly-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/recurly-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/recurly/agentic-access/recurly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/recurly-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/recurly/rate-limits/recurly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/recurly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/recurly/plans/recurly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recurly-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recurly/rules/recurly-rules.yml
  title: ''
  type: Spectral
  url: rules/recurly-rules.yml
- group: design
  href: https://artifacts.apis.io/recurly/json-ld/recurly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/recurly-context.jsonld
- group: design
  href: https://artifacts.apis.io/recurly/vocabulary/recurly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/recurly-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/recurly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/recurly/data-model/recurly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/recurly-data-model.yml
- group: design
  href: https://artifacts.apis.io/recurly/components/recurly-components.yml
  title: ''
  type: Components
  url: components/recurly-components.yml
- group: operate
  href: https://artifacts.apis.io/recurly/changelog/recurly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/recurly-changelog.yml
- group: design
  href: https://artifacts.apis.io/recurly/conventions/recurly-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/recurly-conventions.yml
- group: design
  href: https://artifacts.apis.io/recurly/conventions/recurly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/recurly-conventions.yml
- group: start
  href: https://artifacts.apis.io/recurly/sandbox/recurly-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/recurly-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.recurly.com/
- group: auth
  href: https://artifacts.apis.io/recurly/scopes/recurly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/recurly-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://recurly.com/developers/api/changelog.html
- group: design
  href: https://artifacts.apis.io/recurly/lifecycle/recurly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/recurly-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/recurly/errors/recurly-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/recurly-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/recurly/errors/recurly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/recurly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/recurly/conformance/recurly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recurly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recurly/llms/recurly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recurly-llms.txt
- group: agent
  href: https://artifacts.apis.io/recurly/llms/recurly-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recurly-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/recurly/mcp/recurly-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/recurly-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/recurly/mcp/recurly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recurly-mcp.yml
- group: agent
  href: https://artifacts.apis.io/recurly/well-known/recurly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recurly-well-known.yml
- group: other
  href: https://artifacts.apis.io/recurly/hosts/recurly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recurly-hosts.yml
- group: build
  href: https://artifacts.apis.io/recurly/integrations/recurly-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/recurly-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/recurly/vendors/recurly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recurly-vendors.yml
- group: build
  href: https://artifacts.apis.io/recurly/packages/recurly-packages.yml
  title: ''
  type: Packages
  url: packages/recurly-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://docs.recurly.com/recurly-subscriptions/docs/webhooks
- group: build
  title: ''
  type: SDKs
  url: https://recurly.com/developers/
- group: auth
  href: https://artifacts.apis.io/recurly/authentication/recurly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/recurly-authentication.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recurly.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recurly.com/legal/terms
- group: auth
  href: https://artifacts.apis.io/recurly/security/recurly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/recurly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/recurly/security/recurly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recurly-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/recurly
- group: company
  title: ''
  type: Website
  url: https://recurly.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.recurly.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://recurly.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://recurly.com/developers/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://recurly.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/recurly
- group: operate
  title: ''
  type: Support
  url: https://support.recurly.com/hc
- group: operate
  title: ''
  type: StatusPage
  url: https://status.recurly.com
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.recurly.com/llms.txt
- group: company
  title: ''
  type: BlogRSS
  url: https://recurly.com/blog/rss.xml
- group: start
  title: ''
  type: SignUp
  url: https://info.recurly.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.recurly.com/login
- group: company
  title: ''
  type: Newsroom
  url: https://recurly.com/newsroom/
- group: auth
  title: ''
  type: Security
  url: https://recurly.com/legal/security/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.recurly.com/recurly-subscriptions/docs/quick-start-guide
- group: company
  title: ''
  type: Blog
  url: https://recurly.com/blog/
- group: start
  title: ''
  type: Sandbox
  url: https://docs.recurly.com/recurly-subscriptions/docs/sandbox-features-to-discover
- group: build
  title: ''
  type: Integrations
  url: https://recurly.com/partners-integrations/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.recurly.com/recurly-subscriptions/changelog
- group: other
  title: ''
  type: Subprocessors
  url: https://recurly.com/legal/privacy/subprocessors/
- group: commercial
  href: https://artifacts.apis.io/recurly/terms/recurly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/recurly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/recurly/privacy/recurly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/recurly-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/recurly/deprecation/recurly-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/recurly-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/recurly/compliance/recurly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/recurly-compliance.yml
- group: other
  href: https://artifacts.apis.io/recurly/eligibility/recurly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/recurly-eligibility.yml
created: '2026-05-11'
description: Recurly is a subscription management and recurring billing platform (Recurly Subscriptions, Recurly Commerce for Shopify, Recurly Engage, Recurly RevRec and the Recurly Compass AI layer) that handles signups, plans, add-ons, coupons, dunning, invoicing, tax, revenue recognition and analytics for subscription businesses. The Recurly v3 REST API (v3.recurly.com, date-versioned through the Accept header, HTTP Basic with a site API key, Idempotency-Key replay protection) covers accounts, subscriptions, invoices, transactions, plans, purchases and external (app store) subscriptions; the legacy XML API v2, the Commerce, Recover and RevRec APIs, Recurly.js Elements, webhooks and a public Compass MCP server complete the surface.
finops:
- has_sources: true
  method: derived
  name: Recurly Finops
  primary_unit: ''
  service_category: ''
  slug: recurly-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/recurly.png
json_schemas:
- name: AccountAcquisitionList
  property_count: 4
  slug: recurly-account-acquisition-list
- name: AccountAcquisition
  property_count: 10
  slug: recurly-account-acquisition
- name: AccountAcquisitionUpdate
  property_count: 5
  slug: recurly-account-acquisition-update
- name: AccountCreate
  property_count: 27
  slug: recurly-account-create
- name: AccountList
  property_count: 4
  slug: recurly-account-list
- name: AccountNoteCreate
  property_count: 1
  slug: recurly-account-note-create
- name: AccountNoteList
  property_count: 4
  slug: recurly-account-note-list
- name: AccountNote
  property_count: 6
  slug: recurly-account-note
- name: Account
  property_count: 39
  slug: recurly-account
- name: AccountUpdate
  property_count: 23
  slug: recurly-account-update
- name: Add-on
  property_count: 28
  slug: recurly-add-on-create
- name: AddOnInputDto
  property_count: 7
  slug: recurly-add-on-input-dto
- name: AddOn
  property_count: 22
  slug: recurly-add-on
- name: Adjustment
  property_count: 41
  slug: recurly-adjustment
- name: BillingAttemptDto
  property_count: 20
  slug: recurly-billing-attempt-dto
- name: BusinessEntityList
  property_count: 4
  slug: recurly-business-entity-list
- name: BusinessEntity
  property_count: 15
  slug: recurly-business-entity
- name: CancellationQuestionDto
  property_count: 10
  slug: recurly-cancellation-question-dto
- name: CancellationSurveyResultDto
  property_count: 8
  slug: recurly-cancellation-survey-result-dto
- name: CouponBulkCreate
  property_count: 1
  slug: recurly-coupon-bulk-create
- name: CouponBulkCreateSync
  property_count: 1
  slug: recurly-coupon-bulk-create-sync
- name: CouponCreate
  property_count: 25
  slug: recurly-coupon-create
- name: CouponList
  property_count: 4
  slug: recurly-coupon-list
- name: CouponRedemptionCreate
  property_count: 3
  slug: recurly-coupon-redemption-create
- name: CouponRedemptionList
  property_count: 4
  slug: recurly-coupon-redemption-list
- name: CouponRedemption
  property_count: 13
  slug: recurly-coupon-redemption
- name: Coupon
  property_count: 31
  slug: recurly-coupon
- name: CouponUpdate
  property_count: 8
  slug: recurly-coupon-update
- name: CreateCancellationSurveyResultDto
  property_count: 3
  slug: recurly-create-cancellation-survey-result-dto
- name: CreditPayment
  property_count: 12
  slug: recurly-credit-payment
- name: CustomFieldDefinitionList
  property_count: 4
  slug: recurly-custom-field-definition-list
- name: Custom field definition
  property_count: 10
  slug: recurly-custom-field-definition
- name: Custom Fields
  property_count: 0
  slug: recurly-custom-fields
- name: Destination tax address source
  property_count: 0
  slug: recurly-destination-tax-address-source-enum
- name: DunningCampaignList
  property_count: 4
  slug: recurly-dunning-campaign-list
- name: DunningCampaign
  property_count: 10
  slug: recurly-dunning-campaign
- name: EntitlementList
  property_count: 4
  slug: recurly-entitlement-list
- name: ExportDates
  property_count: 2
  slug: recurly-export-dates
- name: ExportFiles
  property_count: 2
  slug: recurly-export-files
- name: ExternalAccountCreate
  property_count: 2
  slug: recurly-external-account-create
- name: ExternalAccountList
  property_count: 4
  slug: recurly-external-account-list
- name: External Account
  property_count: 6
  slug: recurly-external-account
- name: ExternalAccountUpdate
  property_count: 2
  slug: recurly-external-account-update
- name: ExternalInvoiceCreate
  property_count: 8
  slug: recurly-external-invoice-create
- name: ExternalInvoiceList
  property_count: 4
  slug: recurly-external-invoice-list
- name: ExternalInvoice
  property_count: 12
  slug: recurly-external-invoice
- name: ExternalPaymentPhaseList
  property_count: 4
  slug: recurly-external-payment-phase-list
- name: ExternalPaymentPhase
  property_count: 14
  slug: recurly-external-payment-phase
- name: ExternalProductCreate
  property_count: 3
  slug: recurly-external-product-create
- name: ExternalProductList
  property_count: 4
  slug: recurly-external-product-list
- name: ExternalProductReferenceCollection
  property_count: 4
  slug: recurly-external-product-reference-collection
- name: ExternalProductReferenceCreate
  property_count: 2
  slug: recurly-external-product-reference-create
- name: External Product Reference details
  property_count: 6
  slug: recurly-external-product-reference-mini
- name: ExternalProductReference
  property_count: 5
  slug: recurly-external-product-reference
- name: ExternalProduct
  property_count: 7
  slug: recurly-external-product
- name: ExternalProductUpdate
  property_count: 1
  slug: recurly-external-product-update
- name: ExternalSubscriptionCreate
  property_count: 13
  slug: recurly-external-subscription-create
- name: ExternalSubscriptionList
  property_count: 4
  slug: recurly-external-subscription-list
- name: ExternalSubscription
  property_count: 24
  slug: recurly-external-subscription
- name: ExternalSubscriptionUpdate
  property_count: 12
  slug: recurly-external-subscription-update
- name: GeneralLedgerAccountCreate
  property_count: 3
  slug: recurly-general-ledger-account-create
- name: General Ledger Account ID
  property_count: 0
  slug: recurly-general-ledger-account-id
- name: GeneralLedgerAccountList
  property_count: 4
  slug: recurly-general-ledger-account-list
- name: GeneralLedgerAccount
  property_count: 7
  slug: recurly-general-ledger-account
- name: GeneralLedgerAccountUpdate
  property_count: 2
  slug: recurly-general-ledger-account-update
- name: GeneralLedgerAccountsList
  property_count: 0
  slug: recurly-general-ledger-accounts-list
- name: GiftCardCreate
  property_count: 6
  slug: recurly-gift-card-create
- name: GiftCardList
  property_count: 4
  slug: recurly-gift-card-list
- name: GiftCardRedeem
  property_count: 1
  slug: recurly-gift-card-redeem
- name: GiftCard
  property_count: 20
  slug: recurly-gift-card
- name: Invoice collection
  property_count: 4
  slug: recurly-invoice-collection
- name: Invoice
  property_count: 47
  slug: recurly-invoice
- name: InvoiceTemplateList
  property_count: 4
  slug: recurly-invoice-template-list
- name: InvoiceTemplate
  property_count: 6
  slug: recurly-invoice-template
- name: ItemCreate
  property_count: 16
  slug: recurly-item-create
- name: ItemList
  property_count: 4
  slug: recurly-item-list
- name: Item
  property_count: 22
  slug: recurly-item
- name: ItemUpdate
  property_count: 16
  slug: recurly-item-update
- name: Line item
  property_count: 61
  slug: recurly-line-item
- name: MeasuredUnitCreate
  property_count: 3
  slug: recurly-measured-unit-create
- name: MeasuredUnitList
  property_count: 4
  slug: recurly-measured-unit-list
- name: Measured unit
  property_count: 9
  slug: recurly-measured-unit
- name: MeasuredUnitUpdate
  property_count: 3
  slug: recurly-measured-unit-update
- name: MembershipCreateRequestDto
  property_count: 3
  slug: recurly-membership-create-request-dto
- name: MembershipDto
  property_count: 11
  slug: recurly-membership-dto
- name: MembershipsResultDto
  property_count: 5
  slug: recurly-memberships-result-dto
- name: Net terms
  property_count: 0
  slug: recurly-net-terms
- name: Net Terms Type
  property_count: 0
  slug: recurly-net-terms-type-enum
- name: OneTimeAddOnDto
  property_count: 7
  slug: recurly-one-time-add-on-dto
- name: Origin tax address source
  property_count: 0
  slug: recurly-origin-tax-address-source-enum
- name: Performance Obligation ID
  property_count: 0
  slug: recurly-performance-obligation-id
- name: PerformanceObligationList
  property_count: 4
  slug: recurly-performance-obligation-list
- name: PerformanceObligation
  property_count: 4
  slug: recurly-performance-obligation
- name: PlanCode
  property_count: 0
  slug: recurly-plan-code
- name: PlanPercentageTiers
  property_count: 0
  slug: recurly-plan-percentage-tiers
- name: PlanRequest
  property_count: 0
  slug: recurly-plan-request
- name: Plan
  property_count: 0
  slug: recurly-plan
- name: PlanUpdate
  property_count: 0
  slug: recurly-plan-update
- name: PriceSegmentList
  property_count: 4
  slug: recurly-price-segment-list
- name: PriceSegment
  property_count: 3
  slug: recurly-price-segment
- name: PurchaseCreate
  property_count: 23
  slug: recurly-purchase-create
- name: Purchase
  property_count: 17
  slug: recurly-purchase
- name: RecoveryInvoiceCreate
  property_count: 7
  slug: recurly-recovery-invoice-create
- name: Redemption
  property_count: 13
  slug: recurly-redemption
- name: ShippingAddressCreate
  property_count: 14
  slug: recurly-shipping-address-create
- name: ShippingAddressList
  property_count: 4
  slug: recurly-shipping-address-list
- name: ShippingAddress
  property_count: 19
  slug: recurly-shipping-address
- name: ShippingAddressUpdate
  property_count: 15
  slug: recurly-shipping-address-update
- name: ShippingMethodCreate
  property_count: 7
  slug: recurly-shipping-method-create
- name: ShippingMethodList
  property_count: 4
  slug: recurly-shipping-method-list
- name: ShippingMethod
  property_count: 12
  slug: recurly-shipping-method
- name: ShippingMethodUpdate
  property_count: 7
  slug: recurly-shipping-method-update
- name: SiteList
  property_count: 4
  slug: recurly-site-list
- name: Site
  property_count: 11
  slug: recurly-site
- name: SubscriberDto
  property_count: 10
  slug: recurly-subscriber-dto
- name: SubscriptionActivitiesResultDto
  property_count: 5
  slug: recurly-subscription-activities-result-dto
- name: SubscriptionCreatePreviewRequest
  property_count: 0
  slug: recurly-subscription-create-preview-request
- name: SubscriptionCreateRequestDTO
  property_count: 22
  slug: recurly-subscription-create-request-dto
- name: SubscriptionCreate
  property_count: 38
  slug: recurly-subscription-create
- name: SubscriptionDiscountCodesResultDto
  property_count: 5
  slug: recurly-subscription-discount-codes-result-dto
- name: SubscriptionDto
  property_count: 57
  slug: recurly-subscription-dto
- name: SubscriptionFixedPricingCreateResponse
  property_count: 0
  slug: recurly-subscription-fixed-pricing-create-response
- name: SubscriptionLineDto
  property_count: 15
  slug: recurly-subscription-line-dto
- name: SubscriptionOfferDto
  property_count: 12
  slug: recurly-subscription-offer-dto
- name: SubscriptionPreviewBasicResponse
  property_count: 35
  slug: recurly-subscription-preview-basic-response
- name: Subscription
  property_count: 57
  slug: recurly-subscription
- name: SubscriptionsListResponse
  property_count: 1
  slug: recurly-subscriptions-list-response
- name: TaxInclusive
  property_count: 0
  slug: recurly-tax-inclusive
- name: Tiers
  property_count: 0
  slug: recurly-tiers
- name: Transaction
  property_count: 46
  slug: recurly-transaction
- name: UniqueCouponCodeGenerationResponse
  property_count: 2
  slug: recurly-unique-coupon-code-generation-response
- name: UniqueCouponCodeList
  property_count: 4
  slug: recurly-unique-coupon-code-list
- name: UniqueCouponCodeParams
  property_count: 4
  slug: recurly-unique-coupon-code-params
- name: UniqueCouponCode
  property_count: 11
  slug: recurly-unique-coupon-code
- name: UpdateOneTimeAddOnInputDTO
  property_count: 2
  slug: recurly-update-one-time-add-on-input-dto
- name: UsageCreate
  property_count: 4
  slug: recurly-usage-create
- name: UsageList
  property_count: 4
  slug: recurly-usage-list
- name: UsagePercentage
  property_count: 0
  slug: recurly-usage-percentage
- name: Usage
  property_count: 17
  slug: recurly-usage
- name: Vertex Transaction Type
  property_count: 0
  slug: recurly-vertex-transaction-type-enum
- name: WebhookCreateRequestDto
  property_count: 2
  slug: recurly-webhook-create-request-dto
- name: WebhookDto
  property_count: 5
  slug: recurly-webhook-dto
- name: WebhookUpdateRequestDto
  property_count: 1
  slug: recurly-webhook-update-request-dto
- name: WebhooksResultDto
  property_count: 5
  slug: recurly-webhooks-result-dto
jsonld:
- class_count: 120
  name: Recurly Context
  property_count: 312
  slug: recurly-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.recurly.com over HTTP requiring OAuth; 2 tools listed.
  name: Recurly Compass MCP
  slug: recurly
modified: '2026-11-10'
name: Recurly
nav: Providers
network: true
overview: 'Recurly publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 87 APIs, including Account Acquisition Info API, Account API, Account Note API, and 84 more. Tagged areas include Subscription, Billing, Payments, Recurring Revenue, and Invoicing.


  The Recurly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Recurly''s developer surface includes changelog, sandbox, authentication, documentation, API reference, pricing, support, and 58 more developer resources.'
plans:
- name: Recurly Plans Pricing
  plan_count: 5
  slug: recurly-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: Recurly Rate Limits
  slug: recurly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Recurly API Rules
  rule_count: 53
  severity_counts:
    error: 31
    hint: 0
    info: 3
    warn: 19
  slug: recurly-rules
scopes:
- name: Recurly Scopes
  scope_count: 1
  slug: recurly-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 77.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.1
      facet: regulatory
      mean: 19.5
      score: 53.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 72.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.65
  coverage:
    artifact_dirs: 47
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 86.2
    contract_governance: 35.6
    contract_quality: 74.9
    developer_ergonomics: 62.2
    discoverability: 81.7
    operational_transparency: 86.9
  previous_composite: 77.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 16.3
      total: 86
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2-sca
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 53.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/recurly/recurly-2026-06-20T192713.png
security:
- kind: authentication
  name: Recurly Authentication
  slug: recurly-authentication
  summary_line: http/apiKey/oauth2 · 5 schemes
- kind: domain-security
  name: Recurly Domain Security
  slug: recurly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Recurly Trust Center
  slug: recurly-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
skill_count: 5
skills:
- name: recurly-cancel-or-reactivate-subscription
  slug: recurly-cancel-or-reactivate-subscription
  url: https://artifacts.apis.io/recurly/skills/recurly-cancel-or-reactivate-subscription.md
- name: recurly-change-subscription-plan
  slug: recurly-change-subscription-plan
  url: https://artifacts.apis.io/recurly/skills/recurly-change-subscription-plan.md
- name: recurly-create-purchase
  slug: recurly-create-purchase
  url: https://artifacts.apis.io/recurly/skills/recurly-create-purchase.md
- name: recurly-paginate-and-export
  slug: recurly-paginate-and-export
  url: https://artifacts.apis.io/recurly/skills/recurly-paginate-and-export.md
- name: recurly-refund-invoice
  slug: recurly-refund-invoice
  url: https://artifacts.apis.io/recurly/skills/recurly-refund-invoice.md
slug: recurly
tags:
- Subscription
- Billing
- Payments
- Recurring Revenue
- Invoicing
- Dunning
- Revenue Recognition
- Churn
- MCP
- Shopify
- Webhook
website: https://recurly.com
---
