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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 3
  name: Paystack Agentic Access
  operation_count: 120
  slug: paystack-agentic-access
  summary_line: 120 operations · 59 acting · 3 human-in-the-loop
api_count: 14
apis:
- description: Outbound webhook surface that notifies a single merchant-configured POST endpoint of transaction, dispute, refund, transfer, subscription, invoice, payment request, customer identification, and dedica
  name: Paystack Webhooks
  slug: paystack-webhooks
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Balance API from Paystack — 2 operation(s) for balance.
  name: Paystack Balance API
  phrasing_intents:
  - id: balance_fetch
    intent: Check my account balance
    question: How much money is in my Paystack account right now?
  - id: balance_ledger
    intent: View my balance ledger
    question: Can I see a transaction history of my account balance?
  phrasing_ops: 2
  slug: paystack-balance-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Bulk Charge API from Paystack — 5 operation(s) for bulk charge.
  name: Paystack Bulk Charge API
  phrasing_intents:
  - id: bulkCharge_initiate
    intent: Start a bulk charge
    question: How do I charge many customers in one batch?
  - id: bulkCharge_list
    intent: List bulk charge batches
    question: Which bulk charge batches have I created?
  - id: bulkCharge_fetch
    intent: Get a bulk charge batch
    question: What is the status of a bulk charge batch?
  - id: bulkCharge_charges
    intent: List charges in a bulk batch
    question: Which individual charges are in a bulk charge batch?
  - id: bulkCharge_pause
    intent: Pause a bulk charge batch
    question: How do I stop a bulk charge batch temporarily?
  - id: bulkCharge_resume
    intent: Resume a paused bulk charge batch
    question: How do I restart a bulk charge batch I paused?
  phrasing_ops: 6
  slug: paystack-bulk-charge-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Charge API from Paystack — 7 operation(s) for charge.
  name: Paystack Charge API
  phrasing_intents:
  - id: charge_create
    intent: Charge a card or bank account
    question: How do I charge a customer's card with an authorization code?
  - id: charge_submitPin
    intent: Submit a card PIN for a pending charge
    question: How do I confirm a card PIN for a charge that asked for it?
  - id: charge_submitOtp
    intent: Submit an OTP for a pending charge
    question: How do I confirm a one-time password for a pending charge?
  - id: charge_submitPhone
    intent: Submit a phone number for a pending charge
    question: How do I confirm a mobile number for a pending charge?
  - id: charge_submitBirthday
    intent: Submit a birthday for a pending charge
    question: How do I confirm a customer's birthday for a pending charge?
  - id: charge_submitAddress
    intent: Submit an address for a pending charge
    question: How do I confirm a customer's address for a pending charge?
  - id: charge_check
    intent: Check a pending charge
    question: Has a pending charge been completed?
  phrasing_ops: 7
  slug: paystack-charge-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Customer API from Paystack — 5 operation(s) for customer.
  name: Paystack Customer API
  phrasing_intents:
  - id: customer_create
    intent: Create a customer
    question: How do I add a new customer to my integration?
  - id: customer_list
    intent: List customers on my integration
    question: Who are the customers on my Paystack integration?
  - id: customer_fetch
    intent: Get a customer
    question: What details are stored for a particular customer?
  - id: customer_update
    intent: Update a customer
    question: How do I update a customer's details?
  - id: customer_riskAction
    intent: Whitelist or blacklist a customer
    question: How do I stop a customer from authorizing payments?
  - id: customer_deactivateAuthorization
    intent: Deactivate a customer's card
    question: How do I stop a customer from paying with their card?
  - id: customer_validatte
    intent: Validate a customer's identity
    question: How do I verify a customer's identity?
  phrasing_ops: 7
  slug: paystack-customer-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Dedicated Virtual Account API from Paystack — 4 operation(s) for dedicated virtual account.
  name: Paystack Dedicated Virtual Account API
  phrasing_intents:
  - id: dedicatedAccount_create
    intent: Create a dedicated virtual account
    question: How do I open a dedicated virtual account for a customer?
  - id: dedicatedAccount_list
    intent: List dedicated virtual accounts
    question: Which dedicated virtual accounts exist for a customer?
  - id: dedicatedAccount_fetch
    intent: Get a dedicated virtual account
    question: What bank and account number does a dedicated account have?
  - id: dedicatedAccount_deactivate
    intent: Close a dedicated virtual account
    question: How do I close a dedicated account a customer no longer uses?
  - id: dedicatedAccount_availableProviders
    intent: List banks that accept dedicated accounts
    question: Which Nigerian banks can accept payments into dedicated virtual accounts?
  - id: dedicatedAccount_addSplit
    intent: Split a dedicated account's transactions
    question: How do I split a dedicated account's transactions with a subaccount?
  phrasing_ops: 6
  slug: paystack-dedicated-virtual-account-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Dispute API from Paystack — 7 operation(s) for dispute.
  name: Paystack Dispute API
  phrasing_intents:
  - id: dispute_list
    intent: List chargeback disputes
    question: Which of my customers' payments are in dispute?
  - id: dispute_fetch
    intent: Get a chargeback dispute
    question: What are the details of a specific chargeback dispute?
  - id: dispute_update
    intent: Refund a disputed amount
    question: How do I refund part of a disputed amount?
  - id: dispute_uploadUrl
    intent: Get a file upload URL for a dispute
    question: Where do I upload evidence for a chargeback?
  - id: dispute_download
    intent: Export chargeback disputes
    question: Can I export all my chargeback disputes as a file?
  - id: dispute_transaction
    intent: List disputes on a transaction
    question: Which disputes exist for one transaction?
  - id: dispute_resolve
    intent: Resolve a chargeback dispute
    question: How do I win a chargeback by submitting evidence?
  - id: dispute_evidence
    intent: Submit evidence for a chargeback
    question: What proof do I need to fight a chargeback?
  phrasing_ops: 8
  slug: paystack-dispute-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Integration API from Paystack — 1 operation(s) for integration.
  name: Paystack Integration API
  phrasing_intents:
  - id: integration_fetchPaymentSessionTimeout
    intent: Get the payment session timeout
    question: How long does a payment session stay valid before it expires?
  - id: integration_updatePaymentSessionTimeout
    intent: Change the payment session timeout
    question: How do I shorten the time a payment session stays open?
  phrasing_ops: 2
  slug: paystack-integration-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Page API from Paystack — 4 operation(s) for page.
  name: Paystack Page API
  phrasing_intents:
  - id: page_create
    intent: Create a payment page
    question: How do I create a page that collects a fixed amount?
  - id: page_list
    intent: List payment pages
    question: Which payment pages have I created?
  - id: page_fetch
    intent: Get a payment page
    question: What amount and status does a specific page have?
  - id: page_update
    intent: Update a payment page
    question: Can I deactivate a page without deleting it?
  - id: page_checkSlugAvailability
    intent: Check a page slug is free
    question: Is a particular URL slug still available for a new page?
  - id: page_addProducts
    intent: Add products to a payment page
    question: How do I add products to a page so customers can pay for them?
  phrasing_ops: 6
  slug: paystack-page-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Payment Request API from Paystack — 7 operation(s) for payment request.
  name: Paystack Payment Request API
  phrasing_intents:
  - id: paymentRequest_create
    intent: Create a payment request
    question: How do I send a customer a payment request for a specific amount?
  - id: paymentRequest_list
    intent: List payment requests
    question: Which payment requests have I sent to a customer?
  - id: paymentRequest_fetch
    intent: Get a payment request
    question: What are the details of a payment request?
  - id: paymentRequest_update
    intent: Update a payment request
    question: Can I change the amount or due date of an existing payment request?
  - id: paymentRequest_verify
    intent: Verify a payment request
    question: How do I check whether a payment request is still valid?
  - id: paymentRequest_notify
    intent: Send a payment request notification
    question: Can I resend the payment request email to a customer?
  - id: paymentRequest_totals
    intent: Get payment request totals
    question: What are my total payment requests and amounts?
  - id: paymentRequest_finalize
    intent: Finalize a payment request
    question: How do I mark a payment request as final?
  phrasing_ops: 9
  slug: paystack-payment-request-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Plan API from Paystack — 2 operation(s) for plan.
  name: Paystack Plan API
  phrasing_intents:
  - id: plan_create
    intent: Create a subscription plan
    question: How do I create a recurring subscription plan?
  - id: plan_list
    intent: List subscription plans
    question: Which subscription plans are set up on my account?
  - id: plan_fetch
    intent: Get a subscription plan
    question: What amount and interval does a particular plan have?
  - id: plan_update
    intent: Update a subscription plan
    question: Can I change the amount of an existing plan?
  phrasing_ops: 4
  slug: paystack-plan-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Product API from Paystack — 2 operation(s) for product.
  name: Paystack Product API
  phrasing_intents:
  - id: product_create
    intent: Create a product
    question: How do I add a new product to my store?
  - id: product_list
    intent: List products
    question: Which products have I created in Paystack?
  - id: product_fetch
    intent: Get a product
    question: What price and description does a particular product have?
  - id: product_update
    intent: Update a product
    question: Can I change the price of an existing product?
  - id: product_delete
    intent: Delete a product
    question: How do I remove a product I no longer sell?
  phrasing_ops: 5
  slug: paystack-product-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Refund API from Paystack — 2 operation(s) for refund.
  name: Paystack Refund API
  phrasing_intents:
  - id: refund_create
    intent: Refund a payment
    question: How do I refund a customer's money back?
  - id: refund_list
    intent: List refunds
    question: Which refunds have been issued on my account?
  - id: refund_fetch
    intent: Get a refund
    question: What is the status of a refund I issued?
  phrasing_ops: 3
  slug: paystack-refund-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Settlement API from Paystack — 2 operation(s) for settlement.
  name: Paystack Settlement API
  phrasing_intents:
  - id: settlements_fetch
    intent: List settlements
    question: What settlements have been paid out to my bank?
  - id: settlements_transaction
    intent: List transactions in a settlement
    question: Which transactions made up a particular settlement?
  phrasing_ops: 2
  slug: paystack-settlement-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Split API from Paystack — 4 operation(s) for split.
  name: Paystack Split API
  phrasing_intents:
  - id: split_create
    intent: Create a transaction split
    question: How do I split a payment between several subaccounts?
  - id: split_list
    intent: List transaction splits
    question: Which transaction splits have I set up?
  - id: split_fetch
    intent: Get a transaction split
    question: What subaccounts and shares does a split have?
  - id: split_update
    intent: Update a transaction split
    question: Can I deactivate a split?
  - id: split_addSubaccount
    intent: Add a subaccount to a split
    question: How do I add another subaccount to an existing split?
  - id: split_removeSubaccount
    intent: Remove a subaccount from a split
    question: How do I take a subaccount out of a split?
  phrasing_ops: 6
  slug: paystack-split-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Subscription API from Paystack — 6 operation(s) for subscription.
  name: Paystack Subscription API
  phrasing_intents:
  - id: subscription_create
    intent: Create a subscription
    question: How do I sign a customer up for a plan on a recurring basis?
  - id: subscription_list
    intent: List subscriptions
    question: Which subscriptions are on a particular plan?
  - id: subscription_fetch
    intent: Get a subscription
    question: What is the status of a subscription?
  - id: subscription_disable
    intent: Disable a subscription
    question: How do I pause a subscription?
  - id: subscription_enable
    intent: Enable a subscription
    question: How do I reactivate a paused subscription?
  - id: subscription_manageLink
    intent: Generate a link to manage a subscription
    question: Can I give a subscriber a link to change their subscription?
  - id: subscription_manageEmail
    intent: Email a link to manage a subscription
    question: Can I email a subscriber a link to change their subscription?
  phrasing_ops: 7
  slug: paystack-subscription-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Transaction API from Paystack — 12 operation(s) for transaction.
  name: Paystack Transaction API
  phrasing_intents:
  - id: transaction_initialize
    intent: Initialize a new payment transaction
    question: How do I start a new payment transaction for a customer?
  - id: transaction_verify
    intent: Verify a transaction
    question: Has a customer's transaction actually gone through?
  - id: transaction_list
    intent: List transactions
    question: What transactions have been processed in my store?
  - id: transaction_fetch
    intent: Get a transaction
    question: What are the details of a specific transaction?
  - id: transaction_timeline
    intent: Get the timeline of a transaction
    question: What happened during the life of a transaction?
  - id: transaction_totals
    intent: Get transaction totals
    question: What are my total transaction amounts?
  - id: transaction_download
    intent: Export transactions as a file
    question: Can I download all my transactions as a file?
  - id: transaction_chargeAuthorization
    intent: Charge a saved card authorization
    question: How do I charge a customer's saved card without collecting their card details again?
  phrasing_ops: 12
  slug: paystack-transaction-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Transfer API from Paystack — 10 operation(s) for transfer.
  name: Paystack Transfer API
  phrasing_intents:
  - id: transfer_initiate
    intent: Transfer money to a recipient
    question: How do I send money from my balance to a recipient?
  - id: transfer_list
    intent: List transfers
    question: Which transfers have I made recently?
  - id: transfer_finalize
    intent: Finalize a pending transfer
    question: How do I confirm a transfer after I've entered the OTP?
  - id: transfer_bulk
    intent: Send several transfers at once
    question: Can I send money to many recipients in one request?
  - id: transfer_fetch
    intent: Get a transfer
    question: What is the status of a specific transfer?
  - id: transfer_verify
    intent: Verify a transfer by reference
    question: How do I check whether a transfer went through using its reference?
  - id: transfer_download
    intent: Export transfers
    question: Can I export all my transfers as a file?
  - id: transfer_resendOtp
    intent: Resend the OTP for a transfer
    question: How do I get the transfer OTP sent again?
  phrasing_ops: 11
  slug: paystack-transfer-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  description: The Transfer Recipient API from Paystack — 3 operation(s) for transfer recipient.
  name: Paystack Transfer Recipient API
  phrasing_intents:
  - id: transferrecipient_create
    intent: Add a payout recipient
    question: How do I add a bank account as a recipient for payouts?
  - id: transferrecipient_list
    intent: List recipients for payouts
    question: Which bank accounts are set up as payout recipients?
  - id: transferrecipient_bulk
    intent: Add many payout recipients at once
    question: Can I add several payout recipients in one request?
  - id: transferrecipient_fetch
    intent: Get a payout recipient
    question: What bank account and name does a payout recipient have?
  - id: putTransferrecipientByCode
    intent: Update a payout recipient
    question: How do I change the email on a payout recipient?
  - id: deleteTransferrecipientByCode
    intent: Remove a payout recipient
    question: How do I stop paying out to a bank account?
  phrasing_ops: 6
  slug: paystack-transfer-recipient-api
- baseURL: https://api.paystack.co
  baseurl_source: spec
  conformant_ops: 0
  description: The Verification API from Paystack — 7 operation(s) for verification.
  name: Paystack Verification API
  phrasing_intents:
  - id: verification_bvnMatch
    intent: Match a BVN to an account
    question: Can I check whether a bank verification number belongs to a particular account number?
  - id: verification_resolveBvn
    intent: Resolve a BVN to a name
    question: Can I get the name behind a bank verification number?
  - id: verification_resolveAccountNumber
    intent: Resolve an account number to a bank
    question: Can I find the bank a customer's account number belongs to?
  - id: verification_resolveCardBin
    intent: Resolve a card BIN to a bank
    question: Which bank issues a card starting with a given BIN?
  - id: verification_listCountries
    intent: List countries
    question: Which countries does the verification service support?
  - id: verification_fetchBanks
    intent: List banks
    question: Which banks can I list for a country?
  - id: verification_avs
    intent: List states for address verification
    question: Which states can I use for address verification?
  phrasing_ops: 7
  slug: paystack-verification-api
- baseURL: https://api.paystack.co
  baseurl_source: declared
  description: The Sub Account API from Paystack, for sub account.
  name: Paystack Sub Account API
  phrasing_intents:
  - id: subaccount_create
    intent: Create a sub-account
    question: How do I create a sub-account for a partner?
  - id: subaccount_list
    intent: List sub-accounts
    question: Which sub-accounts have I created?
  - id: subaccount_fetch
    intent: Get a sub-account
    question: What bank account and percentage charge does a sub-account have?
  - id: subaccount_update
    intent: Update a sub-account
    question: Can I change the percentage charge on an existing sub-account?
  phrasing_ops: 4
  slug: paystack-sub-account-api
arazzos:
- description: Create a new subaccount, add it to an existing transaction split, then fetch the split to confirm membership.
  name: Paystack Add a Subaccount to an Existing Split
  slug: paystack-add-subaccount-to-split-workflow
- description: List the disputes raised against a transaction, fetch the customer, then blacklist them and deactivate the card authorization.
  name: Paystack Blacklist a Customer After a Dispute
  slug: paystack-blacklist-customer-after-dispute-workflow
- description: Bulk-create transfer recipients, list them to confirm registration, then initiate a bulk transfer to pay them all.
  name: Paystack Bulk Recipients and Bulk Transfer
  slug: paystack-bulk-recipients-and-bulk-transfer-workflow
- description: Initialize and verify a transaction, then create a refund against it and fetch the refund status.
  name: Paystack Charge and Refund a Transaction
  slug: paystack-charge-and-refund-transaction-workflow
- description: Create a direct charge, branch when an OTP is required, submit the OTP, then check the final charge status.
  name: Paystack Create Charge and Submit OTP
  slug: paystack-charge-and-submit-otp-workflow
- description: Create a direct card charge, branch when a PIN is required, submit the PIN, then check the final charge status.
  name: Paystack Create Charge and Submit PIN
  slug: paystack-charge-and-submit-pin-workflow
- description: Check that an authorization can bear a charge, then take a partial debit against it for whatever is available.
  name: Paystack Check Authorization and Partial Debit
  slug: paystack-check-authorization-and-partial-debit-workflow
- description: Create a customer, initialize a first transaction, verify it to obtain an authorization, then charge that authorization for a recurring debit.
  name: Paystack Create Customer and Charge Authorization
  slug: paystack-create-customer-and-charge-authorization-workflow
- description: Create a customer, raise an invoice-style payment request for them, send the email notification, then verify the request.
  name: Paystack Create Customer and Send Payment Request
  slug: paystack-create-customer-and-payment-request-workflow
- description: Look up an available bank provider, create a customer, assign a dedicated NUBAN virtual account, then fetch its details.
  name: Paystack Provision a Dedicated Virtual Account
  slug: paystack-create-customer-dedicated-virtual-account-workflow
- description: Create a customer, define a billing plan, then subscribe the customer to the plan for recurring charges.
  name: Paystack Create Customer, Plan and Subscription
  slug: paystack-create-customer-plan-and-subscription-workflow
- description: Create a product, check a page slug is available, create a hosted payment page, then attach the product to the page.
  name: Paystack Create Product and Payment Page
  slug: paystack-create-product-and-payment-page-workflow
- description: Create a transfer recipient from bank details, initiate a transfer to it, then verify the transfer by reference.
  name: Paystack Create Recipient and Initiate Transfer
  slug: paystack-create-recipient-and-initiate-transfer-workflow
- description: Create a subaccount, build a transaction split that pays it, then initialize a transaction against the split.
  name: Paystack Create Subaccount and Transaction Split
  slug: paystack-create-subaccount-and-split-workflow
- description: Fetch a subscription to read its email token, disable it, then re-enable it using the same code and token.
  name: Paystack Disable and Re-enable a Subscription
  slug: paystack-disable-and-reenable-subscription-workflow
- description: Fetch a dispute, attach evidence to it, request an upload URL for supporting files, then resolve the dispute.
  name: Paystack Submit Dispute Evidence and Resolve
  slug: paystack-dispute-evidence-and-resolve-workflow
- description: Create a draft payment request, finalize it to issue the invoice, verify it, then archive it once handled.
  name: Paystack Finalize and Archive a Draft Payment Request
  slug: paystack-finalize-and-archive-payment-request-workflow
- description: Initialize a checkout transaction and then verify its final status by reference.
  name: Paystack Initialize and Verify Transaction
  slug: paystack-initialize-and-verify-transaction-workflow
- description: Initiate a transfer, finalize it with the OTP sent to the business phone, then verify the completed transfer.
  name: Paystack Initiate and Finalize Transfer with OTP
  slug: paystack-initiate-and-finalize-transfer-workflow
- description: Initiate a bulk charge batch against saved authorizations, fetch the batch, then list the charges in the batch.
  name: Paystack Initiate and Monitor a Bulk Charge
  slug: paystack-initiate-and-monitor-bulk-charge-workflow
- description: Resolve a bank account number to confirm the account name, then create a transfer recipient and initiate a transfer.
  name: Paystack Resolve Account and Create Transfer Recipient
  slug: paystack-resolve-account-and-create-recipient-workflow
- description: Resolve a card BIN to learn the card brand and country, then charge a saved authorization for that card.
  name: Paystack Resolve Card BIN and Charge Authorization
  slug: paystack-resolve-card-bin-and-charge-workflow
- description: Fetch settlement records, then list the transactions that make up a chosen settlement payout.
  name: Paystack Settlement Reconciliation
  slug: paystack-settlement-reconciliation-workflow
- description: Create a subscription, fetch it to read its status, then generate a self-service management link for the customer.
  name: Paystack Subscribe and Generate a Management Link
  slug: paystack-subscribe-and-generate-manage-link-workflow
- description: Create a customer, resolve their BVN, then submit a bank-account identification to validate the customer.
  name: Paystack Create and Validate Customer (KYC)
  slug: paystack-validate-customer-kyc-workflow
artifact_total: 170
asyncapis:
- description: AsyncAPI 2.6 description of Paystack's outbound webhook surface. Paystack notifies a single merchant-configured POST endpoint (the "webhook URL") whenever an event occurs against your integration. Eve
  name: Paystack Webhooks
  slug: paystack-webhooks-asyncapi
collections:
- collection_type: postman
  name: Paystack Accept Payments API
  slug: postman-paystack-accept-payments
- collection_type: postman
  name: Paystack Balance API
  slug: postman-paystack-balance
- collection_type: postman
  name: Paystack Customers API
  slug: postman-paystack-customers
- collection_type: postman
  name: Paystack Dedicated Virtual Accounts API
  slug: postman-paystack-dedicated-virtual-accounts
- collection_type: postman
  name: Paystack Integration Settings API
  slug: postman-paystack-integration
- collection_type: postman
  name: Paystack Payment Requests API
  slug: postman-paystack-payment-requests
- collection_type: postman
  name: Paystack Products and Payment Pages API
  slug: postman-paystack-products-pages
- collection_type: postman
  name: Paystack Refunds and Disputes API
  slug: postman-paystack-refunds-disputes
- collection_type: postman
  name: Paystack Settlements API
  slug: postman-paystack-settlements
- collection_type: postman
  name: Paystack Splits and Subaccounts API
  slug: postman-paystack-splits-subaccounts
- collection_type: postman
  name: Paystack Subscriptions API
  slug: postman-paystack-subscriptions
- collection_type: postman
  name: Paystack Transfers API
  slug: postman-paystack-transfers
- collection_type: postman
  name: Paystack Verification API
  slug: postman-paystack-verification
- collection_type: open
  name: Paystack Accept Payments API
  slug: open-paystack-accept-payments
- collection_type: open
  name: Paystack Accept Payments Balance API
  slug: open-paystack-balance-api
- collection_type: open
  name: Paystack Balance API
  slug: open-paystack-balance
- collection_type: open
  name: Paystack Accept Payments Balance Bulk Charge API
  slug: open-paystack-bulk-charge-api
- collection_type: open
  name: Paystack Accept Payments Balance Charge API
  slug: open-paystack-charge-api
- collection_type: open
  name: Paystack Accept Payments Balance Customer API
  slug: open-paystack-customer-api
- collection_type: open
  name: Paystack Customers API
  slug: open-paystack-customers
- collection_type: open
  name: Paystack Accept Payments Balance Dedicated Virtual Account API
  slug: open-paystack-dedicated-virtual-account-api
- collection_type: open
  name: Paystack Dedicated Virtual Accounts API
  slug: open-paystack-dedicated-virtual-accounts
- collection_type: open
  name: Paystack Accept Payments Balance Dispute API
  slug: open-paystack-dispute-api
- collection_type: open
  name: Paystack Accept Payments Balance Integration API
  slug: open-paystack-integration-api
- collection_type: open
  name: Paystack Integration Settings API
  slug: open-paystack-integration
- collection_type: open
  name: Paystack Accept Payments Balance Page API
  slug: open-paystack-page-api
- collection_type: open
  name: Paystack Accept Payments Balance Payment Request API
  slug: open-paystack-payment-request-api
- collection_type: open
  name: Paystack Payment Requests API
  slug: open-paystack-payment-requests
- collection_type: open
  name: Paystack Accept Payments Balance Plan API
  slug: open-paystack-plan-api
- collection_type: open
  name: Paystack Accept Payments Balance Product API
  slug: open-paystack-product-api
- collection_type: open
  name: Paystack Products and Payment Pages API
  slug: open-paystack-products-pages
- collection_type: open
  name: Paystack Accept Payments Balance Refund API
  slug: open-paystack-refund-api
- collection_type: open
  name: Paystack Refunds and Disputes API
  slug: open-paystack-refunds-disputes
- collection_type: open
  name: Paystack Accept Payments Balance Settlement API
  slug: open-paystack-settlement-api
- collection_type: open
  name: Paystack Settlements API
  slug: open-paystack-settlements
- collection_type: open
  name: Paystack Accept Payments Balance Split API
  slug: open-paystack-split-api
- collection_type: open
  name: Paystack Splits and Subaccounts API
  slug: open-paystack-splits-subaccounts
- collection_type: open
  name: Paystack Accept Payments Balance Subaccount API
  slug: open-paystack-subaccount-api
- collection_type: open
  name: Paystack Accept Payments Balance Subscription API
  slug: open-paystack-subscription-api
- collection_type: open
  name: Paystack Subscriptions API
  slug: open-paystack-subscriptions
- collection_type: open
  name: Paystack Accept Payments Balance Transaction API
  slug: open-paystack-transaction-api
- collection_type: open
  name: Paystack Accept Payments Balance Transfer API
  slug: open-paystack-transfer-api
- collection_type: open
  name: Paystack Accept Payments Balance Transfer Recipient API
  slug: open-paystack-transfer-recipient-api
- collection_type: open
  name: Paystack Transfers API
  slug: open-paystack-transfers
- collection_type: open
  name: Paystack Accept Payments Balance Verification API
  slug: open-paystack-verification-api
- collection_type: open
  name: Paystack Verification API
  slug: open-paystack-verification
common:
- group: agent
  href: https://artifacts.apis.io/paystack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/paystack/packages/paystack-packages.yml
  title: ''
  type: Packages
  url: packages/paystack-packages.yml
- group: design
  href: https://artifacts.apis.io/paystack/rules/paystack-rules.yml
  title: ''
  type: Spectral
  url: rules/paystack-rules.yml
- group: design
  href: https://artifacts.apis.io/paystack/rules/paystack-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/paystack-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/paystack/rules/paystack-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/paystack-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/paystack/asyncapi/paystack-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/paystack-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/paystack/data-model/paystack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paystack-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://paystack.com/security
- group: design
  href: https://artifacts.apis.io/paystack/errors/paystack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paystack-problem-types.yml
- group: other
  href: https://artifacts.apis.io/paystack/overlays/paystack-balance-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paystack-balance-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/paystack/hosts/paystack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paystack-hosts.yml
- group: build
  href: https://artifacts.apis.io/paystack/integrations/paystack-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/paystack-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paystack/vendors/paystack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paystack-vendors.yml
- group: other
  href: https://artifacts.apis.io/paystack/capabilities/paystack-capability-edges.yml
  title: Paystack Business Capability Map
  type: CapabilityMap
  url: capabilities/paystack-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://paystack.com
- group: other
  title: Stripe
  type: ParentCompany
  url: https://apis.io/providers/stripe/
- group: agent
  href: https://artifacts.apis.io/paystack/agentic-access/paystack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paystack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paystack/security/paystack-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paystack-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paystack/security/paystack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paystack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paystack/authentication/paystack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paystack-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/paystack/overview
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-add-subaccount-to-split-workflow.yml
  title: Paystack Add a Subaccount to an Existing Split
  type: Arazzo
  url: arazzo/paystack-add-subaccount-to-split-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-blacklist-customer-after-dispute-workflow.yml
  title: Paystack Blacklist a Customer After a Dispute
  type: Arazzo
  url: arazzo/paystack-blacklist-customer-after-dispute-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-bulk-recipients-and-bulk-transfer-workflow.yml
  title: Paystack Bulk Recipients and Bulk Transfer
  type: Arazzo
  url: arazzo/paystack-bulk-recipients-and-bulk-transfer-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-charge-and-refund-transaction-workflow.yml
  title: Paystack Charge and Refund a Transaction
  type: Arazzo
  url: arazzo/paystack-charge-and-refund-transaction-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-charge-and-submit-otp-workflow.yml
  title: Paystack Create Charge and Submit OTP
  type: Arazzo
  url: arazzo/paystack-charge-and-submit-otp-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-charge-and-submit-pin-workflow.yml
  title: Paystack Create Charge and Submit PIN
  type: Arazzo
  url: arazzo/paystack-charge-and-submit-pin-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-check-authorization-and-partial-debit-workflow.yml
  title: Paystack Check Authorization and Partial Debit
  type: Arazzo
  url: arazzo/paystack-check-authorization-and-partial-debit-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-create-customer-and-charge-authorization-workflow.yml
  title: Paystack Create Customer and Charge Authorization
  type: Arazzo
  url: arazzo/paystack-create-customer-and-charge-authorization-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-create-customer-and-payment-request-workflow.yml
  title: Paystack Create Customer and Send Payment Request
  type: Arazzo
  url: arazzo/paystack-create-customer-and-payment-request-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-create-customer-dedicated-virtual-account-workflow.yml
  title: Paystack Provision a Dedicated Virtual Account
  type: Arazzo
  url: arazzo/paystack-create-customer-dedicated-virtual-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-create-customer-plan-and-subscription-workflow.yml
  title: Paystack Create Customer, Plan and Subscription
  type: Arazzo
  url: arazzo/paystack-create-customer-plan-and-subscription-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-create-product-and-payment-page-workflow.yml
  title: Paystack Create Product and Payment Page
  type: Arazzo
  url: arazzo/paystack-create-product-and-payment-page-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-create-recipient-and-initiate-transfer-workflow.yml
  title: Paystack Create Recipient and Initiate Transfer
  type: Arazzo
  url: arazzo/paystack-create-recipient-and-initiate-transfer-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-create-subaccount-and-split-workflow.yml
  title: Paystack Create Subaccount and Transaction Split
  type: Arazzo
  url: arazzo/paystack-create-subaccount-and-split-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-disable-and-reenable-subscription-workflow.yml
  title: Paystack Disable and Re-enable a Subscription
  type: Arazzo
  url: arazzo/paystack-disable-and-reenable-subscription-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-dispute-evidence-and-resolve-workflow.yml
  title: Paystack Submit Dispute Evidence and Resolve
  type: Arazzo
  url: arazzo/paystack-dispute-evidence-and-resolve-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-finalize-and-archive-payment-request-workflow.yml
  title: Paystack Finalize and Archive a Draft Payment Request
  type: Arazzo
  url: arazzo/paystack-finalize-and-archive-payment-request-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-initialize-and-verify-transaction-workflow.yml
  title: Paystack Initialize and Verify Transaction
  type: Arazzo
  url: arazzo/paystack-initialize-and-verify-transaction-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-initiate-and-finalize-transfer-workflow.yml
  title: Paystack Initiate and Finalize Transfer with OTP
  type: Arazzo
  url: arazzo/paystack-initiate-and-finalize-transfer-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-initiate-and-monitor-bulk-charge-workflow.yml
  title: Paystack Initiate and Monitor a Bulk Charge
  type: Arazzo
  url: arazzo/paystack-initiate-and-monitor-bulk-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-resolve-account-and-create-recipient-workflow.yml
  title: Paystack Resolve Account and Create Transfer Recipient
  type: Arazzo
  url: arazzo/paystack-resolve-account-and-create-recipient-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-resolve-card-bin-and-charge-workflow.yml
  title: Paystack Resolve Card BIN and Charge Authorization
  type: Arazzo
  url: arazzo/paystack-resolve-card-bin-and-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-settlement-reconciliation-workflow.yml
  title: Paystack Settlement Reconciliation
  type: Arazzo
  url: arazzo/paystack-settlement-reconciliation-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-subscribe-and-generate-manage-link-workflow.yml
  title: Paystack Subscribe and Generate a Management Link
  type: Arazzo
  url: arazzo/paystack-subscribe-and-generate-manage-link-workflow.yml
- group: design
  href: https://artifacts.apis.io/paystack/arazzo/paystack-validate-customer-kyc-workflow.yml
  title: Paystack Create and Validate Customer (KYC)
  type: Arazzo
  url: arazzo/paystack-validate-customer-kyc-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://paystack.com/
- group: docs
  title: ''
  type: Documentation
  url: https://paystack.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://paystack.com/docs/api/
- group: docs
  title: Original Paystack OpenAPI specification
  type: Documentation
  url: https://github.com/PaystackHQ/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://paystack.com/docs/payments/accept-payments/
- group: start
  title: ''
  type: Signup
  url: https://dashboard.paystack.com/#/signup
- group: docs
  title: Dashboard
  type: Documentation
  url: https://dashboard.paystack.com/
- group: auth
  title: ''
  type: Authentication
  url: https://paystack.com/docs/api/#authentication
- group: docs
  title: API Keys
  type: Documentation
  url: https://dashboard.paystack.com/#/settings/developers
- group: docs
  title: Webhooks
  type: Documentation
  url: https://paystack.com/docs/payments/webhooks/
- group: docs
  title: Test Cards
  type: Documentation
  url: https://paystack.com/docs/payments/test-payments/
- group: docs
  title: Errors
  type: Documentation
  url: https://paystack.com/docs/api/errors/
- group: operate
  title: ''
  type: ChangeLog
  url: https://paystack.com/docs/changelog/api/
- group: company
  title: ''
  type: Blog
  url: https://paystack.com/blog/
- group: company
  title: Engineering Blog
  type: Blog
  url: https://medium.com/paystack-engineering
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paystack.com/
- group: operate
  title: ''
  type: Support
  url: https://support.paystack.com/
- group: commercial
  title: Nigeria Pricing
  type: Pricing
  url: https://paystack.com/ng/pricing
- group: commercial
  title: Ghana Pricing
  type: Pricing
  url: https://paystack.com/gh/pricing
- group: commercial
  title: South Africa Pricing
  type: Pricing
  url: https://paystack.com/za/pricing
- group: commercial
  title: Kenya Pricing
  type: Pricing
  url: https://paystack.com/ke/pricing
- group: commercial
  title: Côte d'Ivoire Pricing
  type: Pricing
  url: https://paystack.com/ci/pricing
- group: commercial
  title: Egypt Pricing
  type: Pricing
  url: https://paystack.com/eg/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paystack.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paystack.com/privacy
- group: auth
  title: Security and Compliance
  type: TrustCenter
  url: https://paystack.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PaystackHQ
- group: build
  title: Paystack PHP Library
  type: SDKs
  url: https://github.com/PaystackHQ/paystack-php
- group: build
  title: Paystack Android SDK
  type: SDKs
  url: https://github.com/PaystackHQ/paystack-android
- group: build
  title: Paystack iOS SDK (Objective-C)
  type: SDKs
  url: https://github.com/PaystackHQ/paystack-ios
- group: build
  title: Paystack iOS SDK (Swift)
  type: SDKs
  url: https://github.com/PaystackHQ/paystack-sdk-ios
- group: build
  title: Omnipay Paystack Driver
  type: SDKs
  url: https://github.com/PaystackHQ/omnipay-paystack
- group: build
  title: WooCommerce
  type: Plugins
  url: https://github.com/PaystackHQ/plugin-woocommerce
- group: build
  title: Magento 2
  type: Plugins
  url: https://github.com/PaystackHQ/plugin-magento-2
- group: build
  title: PrestaShop 1.7
  type: Plugins
  url: https://github.com/PaystackHQ/plugin-prestashop-1.7
- group: build
  title: OpenCart
  type: Plugins
  url: https://github.com/PaystackHQ/plugin-opencart
- group: build
  title: WHMCS
  type: Plugins
  url: https://github.com/PaystackHQ/plugin-whmcs
- group: build
  title: Moodle Enrolment
  type: Plugins
  url: https://github.com/PaystackHQ/moodle-enrol_paystack
- group: build
  title: Odoo 14
  type: Plugins
  url: https://github.com/PaystackHQ/plugin-odoo
- group: build
  title: Paystack JS Sample Code
  type: CodeExamples
  url: https://github.com/PaystackHQ/PaystackJS-Sample-code
- group: build
  title: Sample Charge Card Backend
  type: CodeExamples
  url: https://github.com/PaystackHQ/sample-charge-card-backend
- group: design
  href: https://artifacts.apis.io/paystack/rules/paystack-rules.yml
  title: ''
  type: SpectralRules
  url: rules/paystack-rules.yml
- group: design
  href: https://artifacts.apis.io/paystack/vocabulary/paystack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paystack-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paystack/json-ld/paystack-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paystack-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/paystack/plans/paystack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paystack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paystack/rate-limits/paystack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paystack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paystack/finops/paystack-finops.yml
  title: ''
  type: FinOps
  url: finops/paystack-finops.yml
- group: commercial
  href: https://artifacts.apis.io/paystack/terms/paystack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paystack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paystack/compliance/paystack-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paystack-compliance.yml
- group: other
  href: https://artifacts.apis.io/paystack/eligibility/paystack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paystack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paystack/ai-preferences/paystack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paystack-ai-preferences.yml
created: '2026-05-24'
description: Paystack is an African payment processor (acquired by Stripe in 2020) that lets businesses accept payments in Nigeria, Ghana, South Africa, Kenya, Côte d'Ivoire, and Egypt across cards, bank transfers, USSD, QR, EFT, and mobile money channels. Its single REST API covers one-time charges, recurring subscriptions, marketplace splits, dedicated virtual accounts, invoices, transfers (payouts), refunds, disputes, settlements, and KYC/identity verification — all wrapped in a developer experience that has made it one of the most respected public APIs on the continent.
examples:
- key_count: 4
  name: Paystack Create Dedicated Account Example
  slug: paystack-create-dedicated-account-example
- key_count: 4
  name: Paystack Create Split Example
  slug: paystack-create-split-example
- key_count: 4
  name: Paystack Create Subscription Example
  slug: paystack-create-subscription-example
- key_count: 4
  name: Paystack Initialize Transaction Example
  slug: paystack-initialize-transaction-example
- key_count: 4
  name: Paystack Initiate Transfer Example
  slug: paystack-initiate-transfer-example
- key_count: 4
  name: Paystack Verify Transaction Example
  slug: paystack-verify-transaction-example
features:
- description: Paystack-hosted authorization URL that handles PCI, SCA, OTP, USSD, QR, and 3DS flows for you.
  name: Hosted Checkout
- description: Initiate charges programmatically with structured PIN, OTP, phone, birthday, and address challenge steps.
  name: Direct Charge API
- description: Plans plus subscriptions with self-service customer management and email/SMS invoice notifications.
  name: Recurring Subscriptions
- description: Route a single payment to multiple subaccounts on a percentage or flat basis for marketplaces.
  name: Transaction Splits
- description: Vendor or merchant profiles with their own settlement bank and percentage charge.
  name: Subaccounts
- description: NUBAN virtual accounts assigned to individual customers for bank-transfer-based payments with auto-reconciliation.
  name: Dedicated Virtual Accounts
- description: No-code Paystack-hosted pages for selling products or accepting donations.
  name: Payment Pages
- description: Email-based invoices with verification, notification, finalization, and archive flows.
  name: Payment Requests
- description: Pay out from balance to bank accounts and mobile money wallets, one at a time or as batches.
  name: Single and Bulk Transfers
- description: Charge many stored authorizations in a single batch with pause and resume controls.
  name: Bulk Charge
- description: Partial or full refunds with merchant and customer notes.
  name: Refunds
- description: Programmatic dispute response with signed evidence-upload URLs and resolution workflow.
  name: Disputes and Chargebacks
- description: Read net settlement payouts and drill down into the transactions that composed each batch.
  name: Settlements
- description: BVN match, BVN resolution, account number resolution, card BIN lookup, country/bank lookup, and AVS state lists.
  name: Identity Verification
- description: Accept NGN, GHS, ZAR, KES, XOF, EGP, and USD across supported markets.
  name: Multi-Currency
- description: Card, bank transfer, USSD, QR, mobile money (M-Pesa, MTN MoMo, Orange Money, Wave), EFT, Apple Pay, Visa QR.
  name: Multi-Channel
- description: Signed webhook deliveries for transaction, dispute, refund, transfer, subscription, and invoice events with 72-hour retries.
  name: Webhooks
- description: A complete test environment with test cards covering success, decline, OTP, PIN, and 3DS flows.
  name: Test Mode
- description: First-class merchant dashboard for transactions, customers, subscriptions, transfers, settlements, and disputes.
  name: Dashboard
finops:
- has_sources: true
  method: generated
  name: Paystack Finops
  primary_unit: transaction
  service_category: Financial Services — Payment Processing
  slug: paystack-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paystack.png
integrations:
- description: Official Paystack payment gateway for WooCommerce stores.
  name: WooCommerce
- description: Official Magento extensions for Paystack acceptance.
  name: Magento and Magento 2
- description: Plugins for PrestaShop 1.6 and 1.7.
  name: PrestaShop
- description: OpenCart extensions for Paystack.
  name: OpenCart
- description: Hosting and billing platform integration.
  name: WHMCS
- description: Course enrolment via Paystack.
  name: Moodle
- description: Payment gateway integration for Odoo 14.
  name: Odoo
- description: Paystack gateway driver for the PHP Omnipay payment-abstraction library.
  name: Omnipay
- description: Community and official plugins across major CMS platforms.
  name: Joomla, Drupal, Ghost, Wordpress
- description: Paystack is a Stripe subsidiary; merchants can operate in Stripe-aligned multi-region setups.
  name: Stripe
json_schemas:
- name: Paystack Customer
  property_count: 11
  slug: paystack-customer
- name: Paystack Dispute
  property_count: 13
  slug: paystack-dispute
- name: Paystack Plan
  property_count: 12
  slug: paystack-plan
- name: Paystack Refund
  property_count: 12
  slug: paystack-refund
- name: Paystack Transaction Split
  property_count: 12
  slug: paystack-split
- name: Paystack Subaccount
  property_count: 16
  slug: paystack-subaccount
- name: Paystack Subscription
  property_count: 12
  slug: paystack-subscription
- name: Paystack Transaction
  property_count: 14
  slug: paystack-transaction
- name: Paystack Transfer
  property_count: 12
  slug: paystack-transfer
json_structures:
- name: Paystack Customer Structure
  property_count: 11
  slug: paystack-customer-structure
- name: Paystack Split Structure
  property_count: 12
  slug: paystack-split-structure
- name: Paystack Subscription Structure
  property_count: 12
  slug: paystack-subscription-structure
- name: Paystack Transaction Structure
  property_count: 14
  slug: paystack-transaction-structure
- name: Paystack Transfer Structure
  property_count: 12
  slug: paystack-transfer-structure
jsonld:
- class_count: 41
  name: Paystack Context
  property_count: 4
  slug: paystack-context
layout: provider
modified: '2026-09-16'
name: Paystack
nav: Providers
network: true
overview: 'Paystack publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Webhooks, Balance API, Bulk Charge API, and 18 more. Tagged areas include Payments, Africa, Fintech, Recurring Billing, and Marketplace.


  The Paystack catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Paystack''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, signup flow, changelog, and 90 more developer resources.'
plans:
- name: Paystack Plans Pricing
  plan_count: 8
  slug: paystack-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 6
  name: Paystack Rate Limits
  slug: paystack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Paystack — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: paystack-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Paystack — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: paystack-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Paystack API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 1
    info: 0
    warn: 7
  slug: paystack-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.95
  coverage:
    artifact_dirs: 44
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 74.5
    contract_governance: 27.3
    contract_quality: 64.6
    developer_ergonomics: 75.0
    discoverability: 62.5
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paystack/paystack-2026-06-20T191508.png
security:
- kind: authentication
  name: Paystack Authentication
  slug: paystack-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Paystack Domain Security
  slug: paystack-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Paystack Trust Center
  slug: paystack-trust-center
  summary_line: ISO 27001
skill_count: 3
skills:
- name: paystack-charge-complete
  slug: paystack-charge-complete
  url: https://artifacts.apis.io/paystack/skills/paystack-charge-complete.md
- name: paystack-create-and-fetch-customer
  slug: paystack-create-and-fetch-customer
  url: https://artifacts.apis.io/paystack/skills/paystack-create-and-fetch-customer.md
- name: paystack-transfer-initiate
  slug: paystack-transfer-initiate
  url: https://artifacts.apis.io/paystack/skills/paystack-transfer-initiate.md
slug: paystack
solutions:
- description: Hosted checkout for e-commerce and SaaS.
  name: Online Businesses
- description: Splits + subaccounts for multi-vendor platforms.
  name: Marketplaces
- description: Plans, subscriptions, and dunning for recurring revenue.
  name: Subscription Businesses
- description: Transfers, dedicated virtual accounts, and identity verification for fintech and platform builds.
  name: Platforms and Apps
- description: Payment Pages and Payment Requests for donations and tuition collection.
  name: Education and Nonprofits
tags:
- Payments
- Africa
- Fintech
- Recurring Billing
- Marketplace
- Payouts
- Mobile Money
- Stripe
use_cases:
- description: Drop-in checkout for online stores accepting cards, USSD, bank transfer, and mobile money across Africa.
  name: E-commerce Checkout
- description: Subscription-based revenue with plans, automatic renewal, self-service updates, and dunning.
  name: SaaS Recurring Billing
- description: Split-payment routing to vendor subaccounts with platform fee retention.
  name: Marketplaces and Multi-Vendor Platforms
- description: Accept cards from international customers while settling locally.
  name: Cross-Border Payments
- description: M-Pesa, MTN, Orange Money, Wave acceptance in Ghana, Kenya, Côte d'Ivoire.
  name: Mobile Money Acceptance
- description: Dedicated virtual accounts auto-reconcile inbound NUBAN transfers.
  name: Bank Transfer Acceptance
- description: Single and bulk transfers to bank or mobile money for gig platforms and payroll-light apps.
  name: Payouts and Vendor Disbursement
- description: Issue payment requests by email with verification and reminders.
  name: Invoicing and B2B Collections
- description: Payment Pages for one-off donations or product sales without writing checkout code.
  name: Donations and Crowdfunding
website: https://paystack.com
---
