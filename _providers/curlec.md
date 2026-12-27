---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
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
  score: 69.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 0
  name: Curlec Agentic Access
  operation_count: 140
  slug: curlec-agentic-access
  summary_line: 140 operations · 75 acting
api_count: 1
apis:
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Razorpay Billme digital receipts and bills for retail, food & beverage, events, and ecommerce.
  name: Curlec Bills API
  phrasing_intents:
  - id: createBill
    intent: Create a digital bill or receipt
    question: How do I give a customer a digital receipt instead of paper?
  - id: updateBill
    intent: Update a digital bill
    question: Can I fix line items on a receipt I already sent?
  - id: deleteBill
    intent: Delete a digital bill
    question: Can I remove a digital receipt I issued by mistake?
  phrasing_ops: 3
  slug: curlec-bills-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Customer profiles store contact information for recurring billing, saved cards, and personalised checkout. Each email+contact combination must be unique.
  name: Curlec Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I save a customer profile in Curlec?
  - id: fetchAllCustomers
    intent: List customers
    question: Who are all the customers I've saved?
  - id: fetchCustomer
    intent: Get a customer
    question: What details do I have on one customer?
  - id: updateCustomer
    intent: Update a customer
    question: Can I change a customer's email or phone?
  phrasing_ops: 4
  slug: curlec-customers-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Disputes (chargebacks) are raised by customers via their bank. You can accept (lose) or contest (challenge with evidence) each dispute. Monitor respond_by timestamp — missing the deadline forfeits the
  name: Curlec Disputes API
  phrasing_intents:
  - id: fetchAllDisputes
    intent: List disputes
    question: Which payments have been disputed?
  - id: fetchDispute
    intent: Get a dispute
    question: What evidence have I submitted on a dispute?
  - id: acceptDispute
    intent: Accept a dispute as lost
    question: Can I concede a chargeback instead of fighting it?
  - id: contestDispute
    intent: Contest a dispute with evidence
    question: How do I fight a chargeback with proof?
  phrasing_ops: 4
  slug: curlec-disputes-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Document uploads for dispute evidence. Upload JPEG, PNG, or PDF files and receive a document ID to reference in dispute contest submissions.
  name: Curlec Documents API
  phrasing_intents:
  - id: uploadDocument
    intent: Upload a document
    question: How do I upload a file to use as dispute evidence?
  - id: fetchDocument
    intent: Get a document's metadata
    question: What size and file type is an uploaded document?
  - id: fetchDocumentContent
    intent: Download a document's file content
    question: Can I download the actual file I uploaded?
  phrasing_ops: 3
  slug: curlec-documents-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: 'On-demand settlements let you transfer your available Razorpay balance to your bank account immediately, outside the normal settlement cycle. Fees apply. Requires Instant Settlements to be enabled on '
  name: Curlec Instant Settlements API
  phrasing_intents:
  - id: createInstantSettlement
    intent: Request an instant settlement
    question: How do I get my balance settled to my bank right now?
  - id: fetchAllInstantSettlements
    intent: List instant settlements
    question: Which instant settlements have I requested?
  - id: fetchInstantSettlement
    intent: Get an instant settlement
    question: Has an instant settlement reached my bank?
  phrasing_ops: 3
  slug: curlec-instant-settlements-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: 'Invoices and payment pages for one-time or partial-payment collection. Create in draft, issue to the customer, and track payment status. Cannot be used for GST invoices (use the Dashboard for those). '
  name: Curlec Invoices API
  phrasing_intents:
  - id: createInvoice
    intent: Create an invoice
    question: How do I bill a customer with an invoice in Curlec?
  - id: listInvoices
    intent: List invoices
    question: Which invoices belong to a particular customer?
  - id: fetchInvoice
    intent: Get an invoice
    question: What line items and payments are on one invoice?
  - id: updateInvoice
    intent: Edit an invoice
    question: Which invoice fields can I still change after issuing it?
  - id: deleteInvoice
    intent: Delete a draft invoice
    question: Can I delete an invoice that is still a draft?
  - id: issueInvoice
    intent: Issue a draft invoice to the customer
    question: How do I send a draft invoice out to the customer?
  - id: cancelInvoice
    intent: Cancel an invoice
    question: Can I cancel an invoice I already issued?
  - id: sendInvoiceNotification
    intent: Resend an invoice by SMS or email
    question: How do I resend an invoice link to a customer?
  phrasing_ops: 8
  slug: curlec-invoices-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Reusable catalog items that can be referenced in invoice line items. Defining items once avoids repeating price and description on each invoice.
  name: Curlec Items API
  phrasing_intents:
  - id: createItem
    intent: Add a catalog item
    question: How do I create a reusable product to put on invoices?
  - id: listItems
    intent: List catalog items
    question: What items are in my product catalog?
  - id: fetchItem
    intent: Get a catalog item
    question: What price is set on one catalog item?
  - id: updateItem
    intent: Update a catalog item
    question: Can I change the price of an existing item?
  - id: deleteItem
    intent: Delete a catalog item
    question: How do I remove a product from my catalog for good?
  phrasing_ops: 5
  slug: curlec-items-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Sub-merchant accounts (Linked Accounts) created under a Route marketplace. Includes account creation, stakeholder KYC, and Route product activation. Uses /v2/ API base path. Only one stakeholder is al
  name: Curlec Linked Accounts API
  phrasing_intents:
  - id: createLinkedAccount
    intent: Create a linked account for Route
    question: How do I onboard a sub-merchant to my Route marketplace?
  - id: fetchLinkedAccount
    intent: Get a linked account
    question: What details are on file for a linked account?
  - id: updateLinkedAccount
    intent: Update a linked account
    question: Can I change a linked account's phone or business name?
  - id: createStakeholder
    intent: Add a stakeholder to a linked account
    question: How do I add a business owner to a linked account?
  - id: updateStakeholder
    intent: Update a linked account's stakeholder
    question: Can I correct a stakeholder's name or ownership share?
  - id: requestProductConfig
    intent: Request Route activation for a linked account
    question: How do I activate Route for a sub-merchant?
  - id: fetchProductConfig
    intent: Check a linked account's Route configuration
    question: Is Route activated for a linked account yet?
  - id: updateProductConfig
    intent: Update a linked account's settlement details
    question: How do I change the bank account a linked account settles to?
  phrasing_ops: 8
  slug: curlec-linked-accounts-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Orders are the starting point for accepting a payment. Create an order with the amount and currency, pass the order_id to Razorpay Checkout, then verify the payment signature after success.
  name: Curlec Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create an order before checkout
    question: How do I create an order before collecting a payment in Curlec?
  - id: fetchAllOrders
    intent: List orders
    question: Which orders have been authorized?
  - id: fetchOrder
    intent: Get an order
    question: Has an order been paid?
  - id: updateOrder
    intent: Update an order's notes
    question: What can I change on an order after creating it?
  - id: fetchOrderPayments
    intent: List payment attempts on an order
    question: Which payment attempts failed on an order?
  phrasing_ops: 5
  slug: curlec-orders-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Sub-merchant account lifecycle management via Partners API (Aggregator/Platform model). Uses OAuth access_token authentication.
  name: Curlec Partner Accounts API
  phrasing_intents:
  - id: fetchLinkedAccount
    intent: Get a sub-merchant account
    question: What details are on file for a sub-merchant I created as a partner?
  - id: updateLinkedAccount
    intent: Update a sub-merchant account
    question: Can I change a sub-merchant's contact name or phone?
  - id: deletePartnerAccount
    intent: Suspend a sub-merchant account
    question: How do I suspend a sub-merchant I onboarded?
  phrasing_ops: 3
  slug: curlec-partner-accounts-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Upload and fetch KYC documents for sub-merchant accounts and their stakeholders.
  name: Curlec Partner Documents API
  phrasing_intents:
  - id: uploadAccountDocuments
    intent: Upload KYC documents for a sub-merchant
    question: How do I submit business identity proof for a sub-merchant?
  - id: fetchAccountDocuments
    intent: List KYC documents for a sub-merchant
    question: Which KYC documents has a sub-merchant uploaded?
  - id: uploadStakeholderDocuments
    intent: Upload KYC documents for a stakeholder
    question: How do I upload a stakeholder's ID proof?
  - id: fetchStakeholderDocuments
    intent: List KYC documents for a stakeholder
    question: Which identity documents has a stakeholder provided?
  phrasing_ops: 4
  slug: curlec-partner-documents-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Manage stakeholders (directors/executives) for sub-merchant accounts. Multiple stakeholders allowed per account.
  name: Curlec Partner Stakeholders API
  phrasing_intents:
  - id: createStakeholder
    intent: Add a stakeholder to a sub-merchant
    question: How do I add a director to a sub-merchant account?
  - id: fetchAllStakeholders
    intent: List stakeholders on a sub-merchant
    question: Who are the owners and directors on a sub-merchant account?
  - id: updateStakeholder
    intent: Update a sub-merchant's stakeholder
    question: Can I change a stakeholder's phone or address?
  phrasing_ops: 3
  slug: curlec-partner-stakeholders-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Configure webhooks for sub-merchant accounts to receive payment events. Maximum 30 per account.
  name: Curlec Partner Webhooks API
  phrasing_intents:
  - id: createPartnerWebhook
    intent: Create a webhook for a sub-merchant
    question: How do I subscribe to a sub-merchant's payment events?
  - id: listPartnerWebhooks
    intent: List a sub-merchant's webhooks
    question: Which webhooks are set up for a sub-merchant?
  - id: fetchPartnerWebhook
    intent: Get a sub-merchant webhook
    question: What events is a specific webhook subscribed to?
  - id: updatePartnerWebhook
    intent: Update a sub-merchant webhook
    question: Can I change the URL or events on an existing webhook?
  - id: deletePartnerWebhook
    intent: Delete a sub-merchant webhook
    question: How do I remove a webhook from a sub-merchant?
  phrasing_ops: 5
  slug: curlec-partner-webhooks-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Scheduled and live downtime information for card, netbanking, and UPI. Poll or subscribe to payment.downtime webhooks to detect degraded methods and adjust your checkout UI.
  name: Curlec Payment Downtimes API
  phrasing_intents:
  - id: fetchPaymentDowntimes
    intent: List payment method downtimes
    question: Are any banks or card networks down right now?
  - id: fetchPaymentDowntime
    intent: Get a payment downtime
    question: How long will a specific downtime last?
  phrasing_ops: 2
  slug: curlec-payment-downtimes-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Payment Links are shareable URLs to collect payments without a website. Share via SMS, email, or any channel. Supports partial payments, expiry, reminders, UPI-only mode, offers, and transfers to link
  name: Curlec Payment Links API
  phrasing_intents:
  - id: createPaymentLink
    intent: Create a payment link
    question: How do I send a customer a link to pay me in Curlec?
  - id: fetchAllPaymentLinks
    intent: List payment links
    question: Which payment links have I created?
  - id: fetchPaymentLink
    intent: Get a payment link
    question: Has a customer paid a specific payment link?
  - id: updatePaymentLink
    intent: Edit a payment link
    question: Can I extend the expiry of an unpaid payment link?
  - id: cancelPaymentLink
    intent: Cancel a payment link
    question: How do I stop a payment link from being paid?
  - id: resendPaymentLinkNotification
    intent: Resend a payment link by SMS or email
    question: How do I remind a customer about a payment link?
  phrasing_ops: 6
  slug: curlec-payment-links-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: A payment is created when a customer completes checkout. Payments can be auto-captured or manually captured. Fetch payment details to reconcile and diagnose failures.
  name: Curlec Payments API
  phrasing_intents:
  - id: fetchAllPayments
    intent: List payments
    question: Which payments did I receive this week?
  - id: fetchPayment
    intent: Get a payment
    question: Was a payment captured or just authorized?
  - id: updatePayment
    intent: Update a payment's notes
    question: Can I change anything on a payment after it's made?
  - id: capturePayment
    intent: Capture an authorized payment
    question: How do I collect funds on an authorized payment in Curlec?
  phrasing_ops: 4
  slug: curlec-payments-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Billing plan definitions for recurring subscriptions. A plan sets the billing period, interval, and per-cycle charge. Plans are reusable across multiple subscriptions and cannot be modified after crea
  name: Curlec Plans API
  phrasing_intents:
  - id: createPlan
    intent: Create a recurring billing plan
    question: How do I set up a monthly plan for subscriptions in Curlec?
  - id: listPlans
    intent: List billing plans
    question: What recurring plans have I set up?
  - id: fetchPlan
    intent: Get a billing plan
    question: What amount and period is set on one plan?
  phrasing_ops: 3
  slug: curlec-plans-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: QR Codes enable offline and digital payment collection. Customers scan with any UPI or card app. Supports fixed-amount and variable-amount codes, single-use and multiple-use modes.
  name: Curlec QR Codes API
  phrasing_intents:
  - id: createQrCode
    intent: Create a UPI QR code
    question: How do I generate a UPI QR code to collect payments?
  - id: fetchAllQrCodes
    intent: List QR codes
    question: Which QR codes have I created?
  - id: fetchQrCode
    intent: Get a QR code
    question: How many payments has a QR code received?
  - id: updateQrCode
    intent: Update a QR code's notes
    question: What can I change on a QR code after creating it?
  - id: closeQrCode
    intent: Close a QR code
    question: How do I stop a QR code from accepting payments?
  - id: fetchQrCodePayments
    intent: List payments made to a QR code
    question: Who has paid using a specific QR code?
  phrasing_ops: 6
  slug: curlec-qr-codes-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Refunds return captured payment amounts to customers. Normal refunds take 5-7 business days. Instant (optimum) refunds settle immediately but may fall back to normal. Use X-Refund-Idempotency header t
  name: Curlec Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund a payment
    question: How do I refund a customer in Curlec?
  - id: fetchPaymentRefunds
    intent: List refunds on a payment
    question: What refunds have been issued against one payment?
  - id: fetchPaymentRefund
    intent: Get a refund on a specific payment
    question: Can I look up a refund within the payment it belongs to?
  - id: fetchAllRefunds
    intent: List all refunds
    question: Which refunds have I issued across all payments?
  - id: fetchRefund
    intent: Get a refund by ID
    question: Has a refund been processed yet?
  - id: updateRefund
    intent: Update a refund's notes
    question: Can I edit anything on a refund after issuing it?
  phrasing_ops: 6
  slug: curlec-refunds-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: 'Settlements represent batch transfers of collected payment funds to your bank account. Use the recon endpoint for transaction-level reconciliation reports mapping each payment, refund, and adjustment '
  name: Curlec Settlements API
  phrasing_intents:
  - id: fetchAllSettlements
    intent: List settlements
    question: When did my last settlements reach the bank?
  - id: fetchSettlement
    intent: Get a settlement
    question: How much was in one settlement?
  - id: fetchSettlementRecon
    intent: Get a settlement reconciliation report
    question: Which transactions were settled in a given month?
  phrasing_ops: 3
  slug: curlec-settlements-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Recurring billing subscriptions. Customers must authorize a payment mandate (UPI Autopay, NACH, or card-on-file) via the short_url before charges begin. Supports pause/resume, plan changes, add-ons, a
  name: Curlec Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Subscribe a customer to a plan
    question: How do I start a recurring subscription for a customer in Curlec?
  - id: listSubscriptions
    intent: List subscriptions
    question: Which customers are subscribed to a particular plan?
  - id: fetchSubscription
    intent: Get a subscription's status and details
    question: What is the current status of a subscription?
  - id: updateSubscription
    intent: Change a subscription's plan or quantity
    question: Can I move a subscriber to a different plan?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a customer's subscription?
  - id: pauseSubscription
    intent: Pause a subscription
    question: Can I temporarily stop charging a subscriber without cancelling?
  - id: resumeSubscription
    intent: Resume a paused subscription
    question: How do I restart billing on a paused subscription?
  - id: fetchSubscriptionScheduledChanges
    intent: See pending changes on a subscription
    question: Is there a plan change queued for the next billing cycle?
  phrasing_ops: 10
  slug: curlec-subscriptions-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Fund transfers from a merchant, payment, or order to a Linked Account (Route). Supports payment-based splits, direct on-demand transfers, settlement hold controls, and full/partial reversals. INR only
  name: Curlec Transfers API
  phrasing_intents:
  - id: createTransfersFromPayment
    intent: Split a payment to linked accounts
    question: How do I split a captured payment between sellers?
  - id: fetchTransfersForPayment
    intent: List transfers made from a payment
    question: How was a payment split across linked accounts?
  - id: createDirectTransfer
    intent: Send a direct transfer to a linked account
    question: Can I move money to a linked account without a payment?
  - id: listTransfers
    intent: List transfers
    question: Which transfers were included in a linked account's settlement?
  - id: fetchTransfer
    intent: Get a transfer
    question: What is the status of one transfer?
  - id: modifyTransferSettlementHold
    intent: Hold or release a transfer's settlement
    question: Can I stop a transfer from settling to the linked account for now?
  - id: reverseTransfer
    intent: Reverse a transfer
    question: How do I pull money back from a linked account?
  - id: listReversals
    intent: List reversals of a transfer
    question: Has a transfer been reversed?
  phrasing_ops: 8
  slug: curlec-transfers-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Virtual bank accounts and UPI VPAs that accept NEFT/RTGS/IMPS/UPI payments (Smart Collect). Each incoming payment creates a BankTransfer entity. Supports Third Party Validation (TPV) to restrict payer
  name: Curlec Virtual Accounts API
  phrasing_intents:
  - id: createVirtualAccount
    intent: Create a virtual account to receive transfers
    question: How do I get a virtual bank account for accepting bank transfers?
  - id: listVirtualAccounts
    intent: List virtual accounts
    question: Which virtual accounts have I created?
  - id: fetchVirtualAccount
    intent: Get a virtual account
    question: What are the bank details of one virtual account?
  - id: updateVirtualAccount
    intent: Change a virtual account's expected amount or close date
    question: Can I change when a virtual account closes automatically?
  - id: closeVirtualAccount
    intent: Close a virtual account
    question: How do I stop a virtual account from accepting payments?
  - id: fetchVirtualAccountPayments
    intent: List payments received by a virtual account
    question: What payments has a virtual account received?
  - id: addVpaReceiver
    intent: Add a UPI VPA to a virtual account
    question: Can I add UPI collection to an existing virtual account?
  - id: addAllowedPayer
    intent: Whitelist a payer for a virtual account
    question: How do I restrict a virtual account to payments from one bank account?
  phrasing_ops: 10
  slug: curlec-virtual-accounts-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Penny drop and reverse penny drop bank/VPA validation
  name: Curlec X Account Validation API
  phrasing_intents:
  - id: validateFundAccount
    intent: Verify a bank account or VPA
    question: How do I check a bank account is real before paying it?
  - id: listFundAccountValidations
    intent: List account validations
    question: Which bank account checks have I run?
  - id: fetchFundAccountValidation
    intent: Get an account validation result
    question: Did a bank account validation succeed?
  phrasing_ops: 3
  slug: curlec-x-account-validation-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Fetch RazorpayX account balances
  name: Curlec X Banking Balances API
  phrasing_intents:
  - id: fetchBankingBalances
    intent: Check business account balances
    question: How much money is in my RazorpayX account?
  phrasing_ops: 1
  slug: curlec-x-banking-balances-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: RazorpayX payout recipients — create, fetch, update contacts
  name: Curlec X Contacts API
  phrasing_intents:
  - id: createContact
    intent: Add a payout contact
    question: How do I add a vendor I want to pay out to?
  - id: listContacts
    intent: List payout contacts
    question: Which payout recipients have I saved?
  - id: fetchContact
    intent: Get a payout contact
    question: What details are saved for one payout contact?
  - id: updateContact
    intent: Update or deactivate a payout contact
    question: Can I deactivate a contact so no one pays them by mistake?
  phrasing_ops: 4
  slug: curlec-x-contacts-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Payout destination accounts (bank, VPA, card) linked to contacts
  name: Curlec X Fund Accounts API
  phrasing_intents:
  - id: createFundAccount
    intent: Add a bank account or VPA for a contact
    question: How do I save a contact's bank account for payouts?
  - id: listFundAccounts
    intent: List fund accounts
    question: Which bank accounts or VPAs are saved for a contact?
  - id: fetchFundAccount
    intent: Get a fund account
    question: What bank details are on a specific fund account?
  - id: activateDeactivateFundAccount
    intent: Activate or deactivate a fund account
    question: Can I edit a fund account's bank details?
  phrasing_ops: 4
  slug: curlec-x-fund-accounts-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Payout links for recipients without saved fund accounts
  name: Curlec X Payout Links API
  phrasing_intents:
  - id: createPayoutLink
    intent: Send a payout link to a contact
    question: How do I pay someone when I don't have their bank details?
  - id: listPayoutLinks
    intent: List payout links
    question: Which payout links have I sent?
  - id: fetchPayoutLink
    intent: Get a payout link
    question: Has a contact claimed their payout link?
  - id: cancelPayoutLink
    intent: Cancel a payout link
    question: Can I withdraw a payout link before it's claimed?
  phrasing_ops: 4
  slug: curlec-x-payout-links-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Disbursements via NEFT, RTGS, IMPS, UPI, card — includes composite and approval flows
  name: Curlec X Payouts API
  phrasing_intents:
  - id: createPayout
    intent: Send a payout
    question: How do I pay a vendor by bank transfer or UPI?
  - id: listPayouts
    intent: List payouts from a RazorpayX account
    question: Which payouts have gone out from my business account?
  - id: fetchPayout
    intent: Get a payout
    question: Has a payout been processed yet?
  - id: cancelPayout
    intent: Cancel a queued payout
    question: Can I stop a payout that's still queued?
  - id: approvePayout
    intent: Approve a payout awaiting approval
    question: How do I approve a payout in an approval workflow?
  - id: rejectPayout
    intent: Reject a payout awaiting approval
    question: Can I reject a payout that's pending approval?
  phrasing_ops: 6
  slug: curlec-x-payouts-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: Fetch RazorpayX transaction records — credits (bank_transfer inflows) and debits (payout outflows)
  name: Curlec X Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List account transactions
    question: What credits and debits hit my business account?
  - id: fetchTransaction
    intent: Get an account transaction
    question: What was one debit on my business account for?
  phrasing_ops: 2
  slug: curlec-x-transactions-api
artifact_total: 140
asyncapis:
- description: ''
  name: Curlec Webhooks
  slug: curlec-webhooks
collections:
- collection_type: postman
  name: Razorpay Bills API
  slug: postman-curlec-bills-api
- collection_type: postman
  name: Razorpay Bills Customers API
  slug: postman-curlec-customers-api
- collection_type: postman
  name: Razorpay Bills Disputes API
  slug: postman-curlec-disputes-api
- collection_type: postman
  name: Razorpay Bills Documents API
  slug: postman-curlec-documents-api
- collection_type: postman
  name: Razorpay Bills Instant Settlements API
  slug: postman-curlec-instant-settlements-api
- collection_type: postman
  name: Razorpay Bills Invoices API
  slug: postman-curlec-invoices-api
- collection_type: postman
  name: Razorpay Bills Items API
  slug: postman-curlec-items-api
- collection_type: postman
  name: Razorpay Bills Linked Accounts API
  slug: postman-curlec-linked-accounts-api
- collection_type: postman
  name: Razorpay Bills Orders API
  slug: postman-curlec-orders-api
- collection_type: postman
  name: Razorpay Bills Partner Accounts API
  slug: postman-curlec-partner-accounts-api
- collection_type: postman
  name: Razorpay Bills Partner Documents API
  slug: postman-curlec-partner-documents-api
- collection_type: postman
  name: Razorpay Bills Partner Stakeholders API
  slug: postman-curlec-partner-stakeholders-api
- collection_type: postman
  name: Razorpay Bills Partner Webhooks API
  slug: postman-curlec-partner-webhooks-api
- collection_type: postman
  name: Razorpay Bills Payment Downtimes API
  slug: postman-curlec-payment-downtimes-api
- collection_type: postman
  name: Razorpay Bills Payment Links API
  slug: postman-curlec-payment-links-api
- collection_type: postman
  name: Razorpay Bills Payments API
  slug: postman-curlec-payments-api
- collection_type: postman
  name: Razorpay Bills Plans API
  slug: postman-curlec-plans-api
- collection_type: postman
  name: Razorpay Bills QR Codes API
  slug: postman-curlec-qr-codes-api
- collection_type: postman
  name: Razorpay Bills Refunds API
  slug: postman-curlec-refunds-api
- collection_type: postman
  name: Razorpay Bills Settlements API
  slug: postman-curlec-settlements-api
- collection_type: postman
  name: Razorpay Bills Subscriptions API
  slug: postman-curlec-subscriptions-api
- collection_type: postman
  name: Razorpay Bills Transfers API
  slug: postman-curlec-transfers-api
- collection_type: postman
  name: Razorpay Bills Virtual Accounts API
  slug: postman-curlec-virtual-accounts-api
- collection_type: postman
  name: Razorpay Bills X Account Validation API
  slug: postman-curlec-x-account-validation-api
- collection_type: postman
  name: Razorpay Bills X Banking Balances API
  slug: postman-curlec-x-banking-balances-api
- collection_type: postman
  name: Razorpay Bills X Contacts API
  slug: postman-curlec-x-contacts-api
- collection_type: postman
  name: Razorpay Bills X Fund Accounts API
  slug: postman-curlec-x-fund-accounts-api
- collection_type: postman
  name: Razorpay Bills X Payout Links API
  slug: postman-curlec-x-payout-links-api
- collection_type: postman
  name: Razorpay Bills X Payouts API
  slug: postman-curlec-x-payouts-api
- collection_type: postman
  name: Razorpay Bills X Transactions API
  slug: postman-curlec-x-transactions-api
- collection_type: open
  name: Razorpay Bills API
  slug: open-curlec-bills-api
- collection_type: open
  name: Razorpay Bills Customers API
  slug: open-curlec-customers-api
- collection_type: open
  name: Razorpay Bills Disputes API
  slug: open-curlec-disputes-api
- collection_type: open
  name: Razorpay Bills Documents API
  slug: open-curlec-documents-api
- collection_type: open
  name: Razorpay Bills Instant Settlements API
  slug: open-curlec-instant-settlements-api
- collection_type: open
  name: Razorpay Bills Invoices API
  slug: open-curlec-invoices-api
- collection_type: open
  name: Razorpay Bills Items API
  slug: open-curlec-items-api
- collection_type: open
  name: Razorpay Bills Linked Accounts API
  slug: open-curlec-linked-accounts-api
- collection_type: open
  name: Razorpay Bills Orders API
  slug: open-curlec-orders-api
- collection_type: open
  name: Razorpay Bills Partner Accounts API
  slug: open-curlec-partner-accounts-api
- collection_type: open
  name: Razorpay Bills Partner Documents API
  slug: open-curlec-partner-documents-api
- collection_type: open
  name: Razorpay Bills Partner Stakeholders API
  slug: open-curlec-partner-stakeholders-api
- collection_type: open
  name: Razorpay Bills Partner Webhooks API
  slug: open-curlec-partner-webhooks-api
- collection_type: open
  name: Razorpay Bills Payment Downtimes API
  slug: open-curlec-payment-downtimes-api
- collection_type: open
  name: Razorpay Bills Payment Links API
  slug: open-curlec-payment-links-api
- collection_type: open
  name: Razorpay Bills Payments API
  slug: open-curlec-payments-api
- collection_type: open
  name: Razorpay Bills Plans API
  slug: open-curlec-plans-api
- collection_type: open
  name: Razorpay Bills QR Codes API
  slug: open-curlec-qr-codes-api
- collection_type: open
  name: Razorpay Bills Refunds API
  slug: open-curlec-refunds-api
- collection_type: open
  name: Razorpay Bills Settlements API
  slug: open-curlec-settlements-api
- collection_type: open
  name: Razorpay Bills Subscriptions API
  slug: open-curlec-subscriptions-api
- collection_type: open
  name: Razorpay Bills Transfers API
  slug: open-curlec-transfers-api
- collection_type: open
  name: Razorpay Bills Virtual Accounts API
  slug: open-curlec-virtual-accounts-api
- collection_type: open
  name: Razorpay Bills X Account Validation API
  slug: open-curlec-x-account-validation-api
- collection_type: open
  name: Razorpay Bills X Banking Balances API
  slug: open-curlec-x-banking-balances-api
- collection_type: open
  name: Razorpay Bills X Contacts API
  slug: open-curlec-x-contacts-api
- collection_type: open
  name: Razorpay Bills X Fund Accounts API
  slug: open-curlec-x-fund-accounts-api
- collection_type: open
  name: Razorpay Bills X Payout Links API
  slug: open-curlec-x-payout-links-api
- collection_type: open
  name: Razorpay Bills X Payouts API
  slug: open-curlec-x-payouts-api
- collection_type: open
  name: Razorpay Bills X Transactions API
  slug: open-curlec-x-transactions-api
common:
- group: operate
  href: https://artifacts.apis.io/curlec/changelog/curlec-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/curlec-changelog.yml
- group: build
  href: https://artifacts.apis.io/curlec/cli/curlec-cli.yml
  title: ''
  type: CLI
  url: cli/curlec-cli.yml
- group: commercial
  href: https://artifacts.apis.io/curlec/finops/curlec-finops.yml
  title: ''
  type: FinOps
  url: finops/curlec-finops.yml
- group: design
  href: https://artifacts.apis.io/curlec/rules/curlec-rules.yml
  title: ''
  type: Spectral
  url: rules/curlec-rules.yml
- group: design
  href: https://artifacts.apis.io/curlec/json-ld/curlec-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/curlec-context.jsonld
- group: design
  href: https://artifacts.apis.io/curlec/vocabulary/curlec-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/curlec-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/curlec/hosts/curlec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curlec-hosts.yml
- group: build
  href: https://artifacts.apis.io/curlec/integrations/curlec-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/curlec-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/curlec/vendors/curlec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/curlec-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/curlec/plans/curlec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curlec-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/curlec/capabilities/curlec-capability-edges.yml
  title: Curlec Business Capability Map
  type: CapabilityMap
  url: capabilities/curlec-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/curlec/overview
- group: other
  href: https://artifacts.apis.io/curlec/a2a/curlec-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/curlec-a2a.yml
- group: auth
  href: https://artifacts.apis.io/curlec/security/curlec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curlec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://curlec.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://curlec.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://curlec.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://curlec.com/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://curlec.com/docs/payments/
- group: auth
  title: ''
  type: Authentication
  url: https://curlec.com/docs/api/authentication/
- group: operate
  title: ''
  type: Support
  url: https://curlec.com/blog/knowledge-base/
- group: company
  title: ''
  type: Blog
  url: https://curlec.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/razorpay
- group: commercial
  title: ''
  type: Pricing
  url: https://curlec.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.curlec.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.curlec.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curlec.com/blog/s/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curlec.com/blog/s/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.razorpay.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://curlec.com/docs/api/changelog/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/razorpaydev/workspace/razorpay-public-workspace/
- group: design
  href: https://artifacts.apis.io/curlec/asyncapi/curlec-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/curlec-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/curlec/mcp/curlec-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/curlec-mcp.yml
- group: agent
  href: https://artifacts.apis.io/curlec/well-known/curlec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/curlec-well-known.yml
- group: build
  href: https://artifacts.apis.io/curlec/packages/curlec-packages.yml
  title: ''
  type: Packages
  url: packages/curlec-packages.yml
- group: build
  href: https://artifacts.apis.io/curlec/packages/curlec-packages.yml
  title: ''
  type: SDKs
  url: packages/curlec-packages.yml
- group: design
  href: https://artifacts.apis.io/curlec/conventions/curlec-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/curlec-conventions.yml
- group: design
  href: https://artifacts.apis.io/curlec/conventions/curlec-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curlec-conventions.yml
- group: design
  href: https://artifacts.apis.io/curlec/errors/curlec-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/curlec-problem-types.yml
- group: design
  href: https://artifacts.apis.io/curlec/lifecycle/curlec-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/curlec-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/curlec/conformance/curlec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curlec-conformance.yml
- group: auth
  href: https://artifacts.apis.io/curlec/conformance/curlec-conformance.yml
  title: ''
  type: Compliance
  url: conformance/curlec-conformance.yml
- group: start
  href: https://artifacts.apis.io/curlec/sandbox/curlec-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/curlec-sandbox.yml
- group: design
  href: https://artifacts.apis.io/curlec/data-model/curlec-data-model.yml
  title: ''
  type: DataModel
  url: data-model/curlec-data-model.yml
- group: agent
  href: https://artifacts.apis.io/curlec/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/curlec/agentic-access/curlec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/curlec-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/curlec/overlays/curlec-razorpay-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/curlec-razorpay-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/curlec/llms/curlec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curlec-llms.txt
- group: design
  href: https://artifacts.apis.io/curlec/components/curlec-components.yml
  title: ''
  type: Components
  url: components/curlec-components.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://curlec.com/docs/api/changelog/
- group: operate
  title: ''
  type: Contact
  url: mailto:hello@curlec.com
- group: commercial
  href: https://artifacts.apis.io/curlec/terms/curlec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curlec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curlec/privacy/curlec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curlec-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curlec/eligibility/curlec-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curlec-eligibility.yml
coverage:
  checked: '2026-12-09'
  detail: OpenAPI spec belongs to Razorpay, so Curlec has no owned contract.
  evidence:
  - status: 200
    url: https://curlec.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Curlec (Razorpay Curlec) is a Malaysian online payment solution and part of Razorpay, the RBI-authorised full-stack payment platform. Curlec lets businesses in Malaysia accept one-time and recurring payments through a Payment Gateway, Payment Links, Payment Pages, Payment Buttons, hosted Checkout, DuitNow real-time payments, FPX online banking, cards and e-wallets, plus Subscriptions and direct-debit recurring billing. It runs on the shared Razorpay REST API (https://api.razorpay.com/v1) — a RESTful, JSON, Basic-Auth API covering Orders, Payments, Refunds, Settlements, Disputes, Customers, Invoices, Plans, Subscriptions, Payment Links, QR Codes, Virtual Accounts, Transfers/Route, and the RazorpayX business-banking and payouts suite. Curlec exposes official server SDKs, webhooks, a sandbox test mode, a public Postman workspace, and an official hosted MCP server for AI-agent access.
finops:
- has_sources: true
  method: derived
  name: Curlec Finops
  primary_unit: one-time setup fee
  service_category: ''
  slug: curlec-finops
  template: false
image: https://curlec.com/favicon.ico
json_schemas:
- name: AccountDocument
  property_count: 2
  slug: curlec-account-document
- name: BankTransfer
  property_count: 9
  slug: curlec-bank-transfer
- name: BankingBalance
  property_count: 9
  slug: curlec-banking-balance
- name: Bill
  property_count: 27
  slug: curlec-bill
- name: Collection
  property_count: 3
  slug: curlec-collection
- name: Customer
  property_count: 8
  slug: curlec-customer
- name: Dispute
  property_count: 13
  slug: curlec-dispute
- name: Document
  property_count: 7
  slug: curlec-document
- name: FundAccount
  property_count: 11
  slug: curlec-fund-account
- name: FundAccountValidation
  property_count: 14
  slug: curlec-fund-account-validation
- name: InstantSettlement
  property_count: 15
  slug: curlec-instant-settlement
- name: Invoice
  property_count: 31
  slug: curlec-invoice
- name: Item
  property_count: 9
  slug: curlec-item
- name: LinkedAccount
  property_count: 14
  slug: curlec-linked-account
- name: Notes
  property_count: 0
  slug: curlec-notes
- name: Order
  property_count: 13
  slug: curlec-order
- name: PartnerStakeholder
  property_count: 10
  slug: curlec-partner-stakeholder
- name: PartnerWebhook
  property_count: 15
  slug: curlec-partner-webhook
- name: PaymentDowntime
  property_count: 11
  slug: curlec-payment-downtime
- name: PaymentLink
  property_count: 26
  slug: curlec-payment-link
- name: Payment
  property_count: 33
  slug: curlec-payment
- name: PayoutLink
  property_count: 21
  slug: curlec-payout-link
- name: Payout
  property_count: 21
  slug: curlec-payout
- name: Plan
  property_count: 7
  slug: curlec-plan
- name: ProductConfiguration
  property_count: 9
  slug: curlec-product-configuration
- name: QrCode
  property_count: 16
  slug: curlec-qr-code
- name: Refund
  property_count: 13
  slug: curlec-refund
- name: Reversal
  property_count: 8
  slug: curlec-reversal
- name: SettlementReconRecord
  property_count: 26
  slug: curlec-settlement-recon-record
- name: Settlement
  property_count: 8
  slug: curlec-settlement
- name: StakeholderDocument
  property_count: 2
  slug: curlec-stakeholder-document
- name: Stakeholder
  property_count: 11
  slug: curlec-stakeholder
- name: Subscription
  property_count: 24
  slug: curlec-subscription
- name: Transfer
  property_count: 18
  slug: curlec-transfer
- name: VirtualAccount
  property_count: 13
  slug: curlec-virtual-account
- name: XContact
  property_count: 11
  slug: curlec-xcontact
- name: XTransaction
  property_count: 10
  slug: curlec-xtransaction
jsonld:
- class_count: 44
  name: Curlec Context
  property_count: 265
  slug: curlec-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.razorpay.com over HTTP.
  name: Curlec MCP Server
  slug: razorpay
modified: '2026-07-18'
name: Curlec
nav: Providers
network: true
overview: 'Curlec publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Bills API, Customers API, Disputes API, and 27 more. Tagged areas include Company, Payments, Payment Gateway, Recurring Payments, and Subscription.


  The Curlec catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Curlec''s developer surface includes changelog, CLI, documentation, API reference, getting-started guide, authentication, support, and 47 more developer resources.'
plans:
- name: Curlec Plans Pricing
  plan_count: 3
  slug: curlec-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: Curlec API Rules
  rule_count: 77
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 10
  slug: curlec-rules
scopes:
- name: Curlec Scopes
  scope_count: 1
  slug: curlec-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 72.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 19.5
      score: 36.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.22
  coverage:
    artifact_dirs: 49
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 79.8
    contract_governance: 35.6
    contract_quality: 79.3
    developer_ergonomics: 83.1
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 72.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/curlec/curlec-2026-07-25T210942.png
security:
- kind: authentication
  name: Curlec Authentication
  slug: curlec-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Curlec Domain Security
  slug: curlec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: accept-a-payment-with-razorpay-curlec
  slug: curlec-accept-payment
  url: https://artifacts.apis.io/curlec/skills/curlec-accept-payment.md
- name: issue-and-track-a-refund
  slug: curlec-issue-refund
  url: https://artifacts.apis.io/curlec/skills/curlec-issue-refund.md
- name: set-up-a-recurring-subscription
  slug: curlec-recurring-subscription
  url: https://artifacts.apis.io/curlec/skills/curlec-recurring-subscription.md
slug: curlec
tags:
- Company
- Payments
- Payment Gateway
- Recurring Payments
- Subscription
- Direct Debit
- Fintech
- Malaysia
- Duit Now
- FPX
- Webhook
- Razorpay
- A2A
website: https://curlec.com
---
