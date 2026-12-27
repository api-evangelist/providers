---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 3
  name: ConnexPay Agentic Access
  operation_count: 89
  slug: connexpay-agentic-access
  summary_line: 89 operations · 64 acting · 3 human-in-the-loop
api_count: 10
apis:
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Accounting API from ConnexPay — 2 operation(s) for accounting.
  name: ConnexPay Accounting API
  phrasing_intents:
  - id: GetDetail
    intent: Get daily accounting detail for a release date
    question: What transactions were released to my client on a given date?
  - id: GetSummary
    intent: Get the daily accounting summary
    question: What is the daily summary of transactions released to my merchant?
  phrasing_ops: 2
  slug: connexpay-accounting-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Addendum API from ConnexPay — 3 operation(s) for addendum.
  name: ConnexPay Addendum API
  phrasing_intents:
  - id: virtual-card-addendum
    intent: Add a note to a virtual card
    question: Can I attach a note to a virtual card?
  - id: addendum-remove
    intent: Remove an addendum from an object
    question: How do I delete an addendum from a virtual card?
  - id: ach-purchase-addendum
    intent: Add a note to an ACH purchase
    question: Can I attach a note to an ACH purchase?
  phrasing_ops: 3
  slug: connexpay-addendum-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Authenticate API from ConnexPay — 1 operation(s) for authenticate.
  name: ConnexPay Authenticate API
  phrasing_intents:
  - id: reporting-token
    intent: Get a token for the Reporting API
    question: How do I get an authentication token for the Reporting API?
  phrasing_ops: 1
  slug: connexpay-authenticate-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Authonlys API from ConnexPay — 1 operation(s) for authonlys.
  name: ConnexPay Authonlys API
  phrasing_intents:
  - id: auth-only
    intent: Authorize a card without settling
    question: How do I authorize a card for a future capture?
  phrasing_ops: 1
  slug: connexpay-authonlys-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Cancel API from ConnexPay — 1 operation(s) for cancel.
  name: ConnexPay Cancel API
  phrasing_intents:
  - id: cancel
    intent: Cancel a sale and terminate its virtual card
    question: How do I cancel a sale and void its virtual card?
  phrasing_ops: 1
  slug: connexpay-cancel-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Captures API from ConnexPay — 1 operation(s) for captures.
  name: ConnexPay Captures API
  phrasing_intents:
  - id: capture
    intent: Capture an authorized card payment
    question: How do I settle an authorization so the card is charged?
  phrasing_ops: 1
  slug: connexpay-captures-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The CardBooking API from ConnexPay — 1 operation(s) for cardbooking.
  name: ConnexPay Card Booking API
  phrasing_intents:
  - id: post_api-v1-cardbooking
    intent: Book a hotel on a virtual card
    question: Can I send a hotel booking to a virtual card after the card was issued?
  phrasing_ops: 1
  slug: connexpay-cardbooking-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Cards API from ConnexPay — 2 operation(s) for cards.
  name: ConnexPay Cards API
  phrasing_intents:
  - id: get-issuecard-detail
    intent: Get a virtual card's details
    question: What are the details of a virtual credit card?
  - id: search-virtual-card-history
    intent: Get a virtual card's transaction history
    question: Which merchant charges and refunds went through a virtual card?
  phrasing_ops: 2
  slug: connexpay-cards-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Chargeback API from ConnexPay — 2 operation(s) for chargeback.
  name: ConnexPay Chargeback API
  phrasing_intents:
  - id: sales-chargebacks-1
    intent: List chargebacks for the signed-in user by date
    question: Which chargebacks have been filed on my account since a certain start date?
  - id: create-chargeback
    intent: File a chargeback on a transaction
    question: How do I dispute a fraudulent transaction with a chargeback?
  phrasing_ops: 2
  slug: connexpay-chargeback-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: Operations for creating and managing checkout sessions. Checkout sessions are secure server-side objects that contain all payment details for a transaction. They serve as a bridge between your backend
  name: ConnexPay Checkout Sessions API
  phrasing_intents:
  - id: createCheckoutSession
    intent: Create a payment checkout session
    question: How do I start a secure checkout session for a sale?
  phrasing_ops: 1
  slug: connexpay-checkout-sessions-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Credit API from ConnexPay — 1 operation(s) for credit.
  name: ConnexPay Credit API
  phrasing_intents:
  - id: AvailableCreditReport
    intent: Get the available credit report
    question: What is the available credit for each merchant on a given day?
  phrasing_ops: 1
  slug: connexpay-credit-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The ExtendedData API from ConnexPay — 1 operation(s) for extendeddata.
  name: ConnexPay Extended Data API
  phrasing_intents:
  - id: GetExtendedData
    intent: Get enhanced travel transaction data
    question: Can I pull airline and hotel details for travel transactions?
  phrasing_ops: 1
  slug: connexpay-extendeddata-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The HostedPaymentPageRequests API from ConnexPay — 1 operation(s) for hostedpaymentpagerequests.
  name: ConnexPay Hosted Payment Page Requests API
  phrasing_intents:
  - id: hpp-token-request
    intent: Request a hosted payment page link
    question: How do I get a link to a hosted payment page for a sale?
  phrasing_ops: 1
  slug: connexpay-hostedpaymentpagerequests-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The IssueACH API from ConnexPay — 2 operation(s) for issueach.
  name: ConnexPay Issue ACH API
  phrasing_intents:
  - id: issue-ach
    intent: Issue an ACH credit payment tied to a sale
    question: How do I pay a vendor by ACH credit from a sale?
  - id: issue-ach-lite
    intent: Issue an ACH credit without a sale
    question: Can I send an ACH payment without referencing a sale?
  phrasing_ops: 2
  slug: connexpay-issueach-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The IssueCard API from ConnexPay — 15 operation(s) for issuecard.
  name: ConnexPay Issue Card API
  phrasing_intents:
  - id: issuecard
    intent: Issue a virtual card from a sale
    question: How do I issue a virtual card tied to a credit or ACH sale?
  - id: issuelite-1
    intent: Issue a virtual card without a sale
    question: Can I issue a virtual card without processing a sale first?
  - id: issue-lodged-card
    intent: Issue a lodged card with a limit window
    question: How do I issue a lodged card that caps spending within a time window?
  - id: updatecard
    intent: Update an issued virtual card
    question: Can I change a virtual card's amount limit after it's issued?
  - id: update-lodged-card
    intent: Update a lodged card
    question: Can I adjust the amount limit on a lodged card?
  - id: updatedelayedactivationvc
    intent: Set or reload a delayed-activation VCC
    question: Can I change the limit on a virtual card I requested with delayed activation?
  - id: cancel-card
    intent: Cancel a saleless card
    question: How do I cancel a virtual card I issued without a sale?
  - id: resendtransmission
    intent: Resend payment details for a virtual card
    question: Can I email a virtual card's details to my supplier again?
  phrasing_ops: 15
  slug: connexpay-issuecard-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The IssueCard (COPY) API from ConnexPay — 1 operation(s) for issuecard (copy).
  name: ConnexPay IssueCard (COPY) API
  phrasing_intents:
  - id: issue-card-copy
    intent: Issue a virtual card from a sale
    question: How do I issue a virtual card tied to a credit or ACH sale?
  phrasing_ops: 1
  slug: connexpay-issuecard-copy-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The MerchantFlexFunding API from ConnexPay — 1 operation(s) for merchantflexfunding.
  name: ConnexPay Merchant Flex Funding API
  phrasing_intents:
  - id: client-funds-transfer
    intent: Move funds between merchant cash balances
    question: How do I move money from one merchant cash balance to another?
  phrasing_ops: 1
  slug: connexpay-merchantflexfunding-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The MerchantPayor API from ConnexPay — 2 operation(s) for merchantpayor.
  name: ConnexPay Merchant Payor API
  phrasing_intents:
  - id: MerchantPayor_CreatePayor
    intent: Create a merchant payor
    question: How do I set up a bank account as a payor for my merchant?
  - id: MerchantPayor_GetPayor
    intent: Get a merchant payor
    question: What account details are on file for a merchant payor?
  - id: MerchantPayor_UpdatePayor
    intent: Update a merchant payor
    question: Can I change the routing number on an existing payor?
  - id: MerchantPayor_DeletePayor
    intent: Delete a merchant payor
    question: How do I remove a payor from my merchant?
  phrasing_ops: 4
  slug: connexpay-merchantpayor-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Merchants API from ConnexPay — 2 operation(s) for merchants.
  name: ConnexPay Merchants API
  phrasing_intents:
  - id: create-user-defined-parameter
    intent: Create a user-defined parameter for payouts
    question: How do I add a custom field to my payout transactions?
  - id: update-user-defined-parameter
    intent: Update a user-defined parameter
    question: Can I rename a user-defined parameter I already created?
  - id: delete-user-defined-parameter
    intent: Delete a user-defined parameter
    question: Can I delete a user-defined parameter that's already been used on a payout?
  phrasing_ops: 3
  slug: connexpay-merchants-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The MerchantSelfServiceFunding API from ConnexPay — 1 operation(s) for merchantselfservicefunding.
  name: ConnexPay Merchant Self Service Funding API
  phrasing_intents:
  - id: merchantselfservicefunding
    intent: Fund or withdraw the merchant cash balance
    question: How do I move money from my merchant bank account into my cash balance?
  phrasing_ops: 1
  slug: connexpay-merchantselfservicefunding-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Merchantsupplier API from ConnexPay — 1 operation(s) for merchantsupplier.
  name: ConnexPay Merchantsupplier API
  phrasing_intents:
  - id: merchant-supplier-setting
    intent: Tokenize a supplier's bank account
    question: How do I tokenize a supplier's bank account for future ACH payments?
  phrasing_ops: 1
  slug: connexpay-merchantsupplier-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: Controller for handling Payment Instructions.
  name: ConnexPay Payment Instruction API
  phrasing_intents:
  - id: CreatePaymentInstruction
    intent: Submit a payment instruction
    question: How do I send a payment instruction for a client?
  - id: GetFundingStatus
    intent: Check a payment's funding status
    question: Has the funding for a payment instruction been confirmed?
  - id: GetPaymentStatus
    intent: Check the status updates of a payment
    question: Where can I see the latest status updates for a payment I submitted?
  - id: VoidPaymentInstruction
    intent: Void a payment instruction
    question: How do I cancel a payment instruction?
  phrasing_ops: 4
  slug: connexpay-paymentinstruction-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The PhysicalCard API from ConnexPay — 1 operation(s) for physicalcard.
  name: ConnexPay Physical Card API
  phrasing_intents:
  - id: post_apiv1IssueCardPhysicalCard-2
    intent: Issue a physical card
    question: How do I issue a physical card for a cardholder?
  phrasing_ops: 1
  slug: connexpay-physicalcard-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The PurchaseEventHistory API from ConnexPay — 1 operation(s) for purchaseeventhistory.
  name: ConnexPay Purchase Event History API
  phrasing_intents:
  - id: purchase-event-history
    intent: Replay purchase events
    question: How do I replay purchase events I might have missed?
  phrasing_ops: 1
  slug: connexpay-purchaseeventhistory-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Returns API from ConnexPay — 2 operation(s) for returns.
  name: ConnexPay Returns API
  phrasing_intents:
  - id: return
    intent: Return a sale amount
    question: How do I return money from a sale?
  - id: create-credit
    intent: Credit a consumer without a sale
    question: Can I give a customer a credit without an original sale?
  phrasing_ops: 2
  slug: connexpay-returns-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The SaleEventHistory API from ConnexPay — 1 operation(s) for saleeventhistory.
  name: ConnexPay Sale Event History API
  phrasing_intents:
  - id: sales-event-history
    intent: Get credit card and ACH sale events
    question: How do I pull the sale events for a credit card or ACH transaction?
  phrasing_ops: 1
  slug: connexpay-saleeventhistory-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Sales Api API from ConnexPay — 1 operation(s) for sales api.
  name: ConnexPay Sales Api
  phrasing_intents:
  - id: search-purchases
    intent: Search purchases
    question: How do I find a purchase in the Purchases Portal?
  phrasing_ops: 1
  slug: connexpay-sales-api-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Sales API from ConnexPay — 6 operation(s) for sales.
  name: ConnexPay Sales API
  phrasing_intents:
  - id: update-delayed-sale
    intent: Change a delayed sale's amount or activation date
    question: Can I raise the amount of a delayed activation sale?
  - id: activate-delayed-sale
    intent: Activate a delayed sale now
    question: Can I run a delayed activation sale immediately instead of waiting for its activation date?
  - id: create-group-sale
    intent: Create a sale group for batched sales
    question: How do I start a batch of sales by creating a sale group?
  - id: update-group-sale
    intent: Close a sale group or rename it
    question: Can I close a sale group once I'm done adding sales to it?
  - id: get-group-sale
    intent: Get a sale group's status and balance
    question: What is the current status and balance of my sale group?
  - id: getting-started-with-your-api
    intent: Charge a card or ACH now or later
    question: How do I charge a customer's credit card right away?
  phrasing_ops: 6
  slug: connexpay-sales-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Search API from ConnexPay — 7 operation(s) for search.
  name: ConnexPay Search API
  phrasing_intents:
  - id: search-issued-cards
    intent: Search issued virtual cards
    question: Which virtual cards has a merchant issued in a date range?
  - id: search-settlements
    intent: Search virtual card settlements
    question: How do I see which virtual cards settled in a date range?
  - id: available-funds
    intent: Get available funds
    question: How much money does my merchant account have available to spend?
  - id: search-sales
    intent: Search sales by card, amount or date
    question: Which sales match a cardholder name, card last four or amount range?
  - id: search-voids
    intent: Search voided sales
    question: Which sales were voided for a particular reason?
  - id: search-returns
    intent: Search sale returns
    question: How do I find returns on sales within a certain amount range?
  - id: search-verify
    intent: Search card verification records
    question: Which card verification checks were run for a given cardholder name?
  phrasing_ops: 7
  slug: connexpay-search-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The StopPaymentService API from ConnexPay — 1 operation(s) for stoppaymentservice.
  name: ConnexPay Stop Payment Service API
  phrasing_intents:
  - id: StopPaymentService_AddCardToBlackList
    intent: Add a card to the stop payment black list
    question: How do I black list a card so it can't be charged?
  - id: StopPaymentService_UpdateOrRemoveBlackList
    intent: Update or remove a card from the stop payment black list
    question: How do I remove a card from the stop payment black list?
  phrasing_ops: 2
  slug: connexpay-stoppaymentservice-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The TerminateCard API from ConnexPay — 1 operation(s) for terminatecard.
  name: ConnexPay Terminate Card API
  phrasing_intents:
  - id: terminatecard
    intent: Terminate a card
    question: When will a terminated card stop being active?
  phrasing_ops: 1
  slug: connexpay-terminatecard-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Token API from ConnexPay — 1 operation(s) for token.
  name: ConnexPay Token API
  phrasing_intents:
  - id: issuing-token
    intent: Get an authentication token
    question: How do I get a token to call Connexpay?
  phrasing_ops: 1
  slug: connexpay-token-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The UATP API from ConnexPay — 1 operation(s) for uatp.
  name: ConnexPay UATP API
  phrasing_intents:
  - id: UATPtransactions
    intent: Report UATP transactions
    question: Which UATP transactions settled between two dates?
  phrasing_ops: 1
  slug: connexpay-uatp-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Verify API from ConnexPay — 1 operation(s) for verify.
  name: ConnexPay Verify API
  phrasing_intents:
  - id: verify
    intent: Verify a card or bank account
    question: How do I verify a card with ConnexPay?
  phrasing_ops: 1
  slug: connexpay-verify-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Verify1 API from ConnexPay — 1 operation(s) for verify1.
  name: ConnexPay Verify1 API
  phrasing_intents:
  - id: post_apiv1verify1
    intent: Verify a card or bank account
    question: Can I verify a card with its device GUID?
  phrasing_ops: 1
  slug: connexpay-verify1-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The Void API from ConnexPay — 1 operation(s) for void.
  name: ConnexPay Void API
  phrasing_intents:
  - id: void
    intent: Void a sale or authorization
    question: How do I void a sale that hasn't settled yet?
  phrasing_ops: 1
  slug: connexpay-void-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The 3 DS API from ConnexPay — 2 operation(s) for 3 ds.
  name: ConnexPay 3 DS API
  phrasing_intents:
  - id: 3ds-authentication
    intent: Authenticate a cardholder for 3D Secure
    question: Can I authenticate a cardholder for 3D Secure without taking a sale?
  - id: get-3ds-status-group
    intent: Check the status of a 3D Secure authentication
    question: How do I check where a 3D Secure authentication stands after it asked for a device fingerprint?
  phrasing_ops: 2
  slug: connexpay-3-ds-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The 3D Secure API from ConnexPay — 1 operation(s) for 3d secure.
  name: ConnexPay 3D Secure API
  phrasing_intents:
  - id: 3ds2-sales
    intent: Start 3D Secure 2.0 authentication
    question: How do I authenticate a cardholder with 3D Secure 2.0?
  phrasing_ops: 1
  slug: connexpay-3d-secure-api
- baseURL: https://salesapi.connexpay.com
  baseurl_source: declared
  description: The push to card API from ConnexPay — 8 operation(s) for push to card.
  name: ConnexPay push to card API
  phrasing_intents:
  - id: PushToCard_GetPayee
    intent: Look up a payee by email or GUID
    question: How do I find a payee's details from their email address?
  - id: PushToCard_CreatePayee
    intent: Create a payee for card payouts
    question: How do I add a new recipient to my card payout system?
  - id: PushToCard_ManagePayee
    intent: Enable or disable a payee
    question: How do I stop a payee from receiving payouts?
  - id: PushToCard_UpdatePayee
    intent: Update a payee's details
    question: How do I change a payee's phone number?
  - id: PushToCard_CreatePayout
    intent: Create a payout to a payee
    question: How do I send money to a payee by card?
  - id: PushToCard_CancelPayments
    intent: Cancel payments within a payout
    question: How do I stop payments that are still in progress within a payout?
  - id: PushToCard_GetPayoutDetails
    intent: Get a payout's details
    question: What is the status of a payout I sent?
  - id: PushToCard_GetAuthenticationTokenAsync
    intent: Get a token to authenticate a payee
    question: How do I get a token to authenticate a payee for the payment widget?
  phrasing_ops: 9
  slug: connexpay-push-to-card-api
artifact_total: 89
asyncapis:
- description: ''
  name: Connexpay Webhooks
  slug: connexpay-webhooks
collections:
- collection_type: open
  name: sales-api 3ds API
  slug: open-connexpay-3ds-api
- collection_type: open
  name: sales-api 3 D Secure API
  slug: open-connexpay-3dsecure-api
- collection_type: open
  name: ConnexPay Reporting Accounting API
  slug: open-connexpay-accounting-api
- collection_type: open
  name: purchases-api Addendum API
  slug: open-connexpay-addendum-api
- collection_type: open
  name: reporting-authentication Authenticate API
  slug: open-connexpay-authenticate-api
- collection_type: open
  name: sales-api Authonlys API
  slug: open-connexpay-authonlys-api
- collection_type: open
  name: sales-api Cancel API
  slug: open-connexpay-cancel-api
- collection_type: open
  name: sales-api Captures API
  slug: open-connexpay-captures-api
- collection_type: open
  name: purchases-api Card Booking API
  slug: open-connexpay-cardbooking-api
- collection_type: open
  name: purchases-api Cards API
  slug: open-connexpay-cards-api
- collection_type: open
  name: Connexpay Chargeback API
  slug: open-connexpay-chargeback-api
- collection_type: open
  name: ConnexPay Checkout Session Checkout Sessions API
  slug: open-connexpay-checkout-sessions-api
- collection_type: open
  name: ConnexPay Reporting Credit API
  slug: open-connexpay-credit-api
- collection_type: open
  name: ConnexPay Reporting Extended Data API
  slug: open-connexpay-extendeddata-api
- collection_type: open
  name: sales-api Hosted Payment Page Requests API
  slug: open-connexpay-hostedpaymentpagerequests-api
- collection_type: open
  name: purchases-api Issue ACH API
  slug: open-connexpay-issueach-api
- collection_type: open
  name: purchases-api Issue Card API
  slug: open-connexpay-issuecard-api
- collection_type: open
  name: purchases-api IssueCard (COPY) IssueCard (COPY) API
  slug: open-connexpay-issuecard-copy-api
- collection_type: open
  name: sales-api Merchant Flex Funding API
  slug: open-connexpay-merchantflexfunding-api
- collection_type: open
  name: Purchases Merchant Payor API
  slug: open-connexpay-merchantpayor-api
- collection_type: open
  name: purchases-api Merchants API
  slug: open-connexpay-merchants-api
- collection_type: open
  name: sales-api Merchant Self Service Funding API
  slug: open-connexpay-merchantselfservicefunding-api
- collection_type: open
  name: purchases-api Merchantsupplier API
  slug: open-connexpay-merchantsupplier-api
- collection_type: open
  name: v1 Payment Instruction API
  slug: open-connexpay-paymentinstruction-api
- collection_type: open
  name: purchases-api Physical Card API
  slug: open-connexpay-physicalcard-api
- collection_type: open
  name: purchases-api Purchase Event History API
  slug: open-connexpay-purchaseeventhistory-api
- collection_type: open
  name: Purchases Push To Card API
  slug: open-connexpay-pushtocard-api
- collection_type: open
  name: sales-api Returns API
  slug: open-connexpay-returns-api
- collection_type: open
  name: sales-api Sale Event History API
  slug: open-connexpay-saleeventhistory-api
- collection_type: open
  name: sales-api Sales Api API
  slug: open-connexpay-sales-api-api
- collection_type: open
  name: api Sales API
  slug: open-connexpay-sales-api
- collection_type: open
  name: Connexpay Search API
  slug: open-connexpay-search-api
- collection_type: open
  name: Purchases Stop Payment Service API
  slug: open-connexpay-stoppaymentservice-api
- collection_type: open
  name: purchases-api Terminate Card API
  slug: open-connexpay-terminatecard-api
- collection_type: open
  name: Connexpay Token API
  slug: open-connexpay-token-api
- collection_type: open
  name: ConnexPay Reporting UATP API
  slug: open-connexpay-uatp-api
- collection_type: open
  name: sales-api Verify API
  slug: open-connexpay-verify-api
- collection_type: open
  name: sales-api Verify1 API
  slug: open-connexpay-verify1-api
- collection_type: open
  name: sales-api Void API
  slug: open-connexpay-void-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.connexpay.com/resources/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/connexpay/plans/connexpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/connexpay-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/connexpay/capabilities/connexpay-capability-edges.yml
  title: ConnexPay Business Capability Map
  type: CapabilityMap
  url: capabilities/connexpay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/connexpay/mcp/connexpay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/connexpay-mcp.yml
- group: other
  href: https://artifacts.apis.io/connexpay/overlays/connexpay-chargebacks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/connexpay-chargebacks-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.connexpay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.connexpay.com/resources/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.connexpay.com/docs/platform-overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.connexpay.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.connexpay.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.connexpay.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.connexpay.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.connexpay.com/pricing
- group: start
  title: ''
  type: Login
  url: https://cxpbridge.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.connexpay.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.connexpay.com/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.connexpay.com/security-and-compliance
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.connexpay.com/changelog
- group: operate
  href: https://artifacts.apis.io/connexpay/changelog/connexpay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/connexpay-changelog.yml
- group: auth
  href: https://artifacts.apis.io/connexpay/authentication/connexpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/connexpay-authentication.yml
- group: design
  href: https://artifacts.apis.io/connexpay/conventions/connexpay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/connexpay-conventions.yml
- group: design
  href: https://artifacts.apis.io/connexpay/errors/connexpay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/connexpay-problem-types.yml
- group: build
  href: https://artifacts.apis.io/connexpay/errors/connexpay-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/connexpay-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/connexpay/lifecycle/connexpay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/connexpay-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/connexpay/sandbox/connexpay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/connexpay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/connexpay/components/connexpay-components.yml
  title: ''
  type: Components
  url: components/connexpay-components.yml
- group: design
  href: https://artifacts.apis.io/connexpay/data-model/connexpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/connexpay-data-model.yml
- group: design
  href: https://artifacts.apis.io/connexpay/conformance/connexpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/connexpay-conformance.yml
- group: build
  href: https://artifacts.apis.io/connexpay/packages/connexpay-packages.yml
  title: ''
  type: Packages
  url: packages/connexpay-packages.yml
- group: build
  href: https://artifacts.apis.io/connexpay/packages/connexpay-packages.yml
  title: ''
  type: SDKs
  url: packages/connexpay-packages.yml
- group: design
  href: https://artifacts.apis.io/connexpay/asyncapi/connexpay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/connexpay-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/connexpay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/connexpay/llms/connexpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connexpay-llms.txt
- group: agent
  href: https://artifacts.apis.io/connexpay/well-known/connexpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/connexpay-well-known.yml
- group: auth
  href: https://artifacts.apis.io/connexpay/security/connexpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connexpay-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/connexpay/agentic-access/connexpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/connexpay-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/connexpay/terms/connexpay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/connexpay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/connexpay/privacy/connexpay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/connexpay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/connexpay/eligibility/connexpay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/connexpay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/connexpay/data-license/connexpay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/connexpay-data-license.yml
created: '2026-08-09'
description: ConnexPay is a Milwaukee-founded B2B payments platform that combines merchant acquiring and card issuing in one integration, so a company's incoming customer payments directly fund its outgoing supplier payments with no float in between. An inbound Sale (PayIn) returns an Incoming Transaction Code that funds the virtual cards, ACH credits, push-to-card payouts, checks and international bank-to-bank transfers issued against it (PayOuts). The platform is used heavily in leisure and business travel, advertising and media buying, insurance claims, and embedded-payments software, and is delivered through ten REST APIs — Sales, Purchases, Push to Card, Payment Valet payment instructions, Checkout Session, Merchant Payor, Stop Payment, Chargebacks (CMS), and two Reporting surfaces — plus a browser payments SDK, a Hosted Payment Page, the Bridge operator console, and a 51-event webhook surface called CXP Eventing. ConnexPay is a registered ISO/MSP of The Central Trust Bank and MVB Bank.
finops:
- has_sources: true
  method: derived
  name: ConnexPay Finops
  primary_unit: ''
  service_category: ''
  slug: connexpay-finops
  template: true
image: https://www.connexpay.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: ConnexPay
nav: Providers
network: true
overview: 'ConnexPay publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Accounting API, Addendum API, Authenticate API, and 36 more. Tagged areas include Payments, Virtual Cards, Card Issuing, Merchant Acquiring, and Payouts.


  The ConnexPay catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ConnexPay''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 33 more developer resources.'
plans:
- name: ConnexPay Plans Pricing
  plan_count: 2
  slug: connexpay-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ConnexPay API Rules
  rule_count: 53
  severity_counts:
    error: 35
    hint: 0
    info: 7
    warn: 11
  slug: connexpay-rules
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 19.5
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.72
  coverage:
    artifact_dirs: 39
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 58.7
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 39
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/connexpay/connexpay-2026-08-17T080827.png
security:
- kind: authentication
  name: ConnexPay Authentication
  slug: connexpay-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: ConnexPay Domain Security
  slug: connexpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Embed a ConnexPay checkout form without touching card data
  slug: connexpay-embedded-checkout
  url: https://artifacts.apis.io/connexpay/skills/connexpay-embedded-checkout.md
- name: Pay a payee with a push-to-card payout
  slug: connexpay-push-to-card-payouts
  url: https://artifacts.apis.io/connexpay/skills/connexpay-push-to-card-payouts.md
- name: Take a payment and issue a supplier virtual card
  slug: connexpay-sale-and-issue-virtual-card
  url: https://artifacts.apis.io/connexpay/skills/connexpay-sale-and-issue-virtual-card.md
- name: Subscribe to CXP Eventing and reconcile safely
  slug: connexpay-webhook-eventing
  url: https://artifacts.apis.io/connexpay/skills/connexpay-webhook-eventing.md
slug: connexpay
tags:
- Payments
- Virtual Cards
- Card Issuing
- Merchant Acquiring
- Payouts
- ACH
- Travel
- B2B Payments
- Embedded Payments
- Chargebacks
- Fintech
- Disbursements
website: https://www.connexpay.com/
---
