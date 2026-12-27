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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: documented
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The balance entity holds the total funds available in your workspace and can be calculated as the sum of its transactions (cash-in + cash-out). Therefore, you can also interpret Transactions as balanc
  name: Stark Bank Balance API
  phrasing_intents:
  - id: list-balance
    intent: Get the current balance
    question: What is my current balance?
  phrasing_ops: 1
  slug: stark-bank-balance-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: A boleto is a method you can use to charge your customers or load your Stark Bank account. Here we will teach you how to create and manage boletos. You can also split a Boleto between different receiv
  name: Stark Bank Boleto API
  phrasing_intents:
  - id: create-boleto
    intent: Issue boleto payments
    question: How do I send a boleto to a customer for a given amount?
  - id: list-boleto
    intent: List boleto payments
    question: Which boleto payments have been issued in a date range?
  - id: get-boleto-byId
    intent: Get a boleto payment
    question: What is the status of a boleto I issued?
  - id: delete-boleto-byId
    intent: Cancel a boleto payment
    question: How do I cancel a boleto so it can no longer be paid?
  - id: get-boleto-byId-pdf
    intent: Download a boleto PDF
    question: Can I download a boleto as a PDF for the customer?
  - id: list-boleto-log
    intent: List boleto payment logs
    question: What changes have happened to a boleto over time?
  - id: get-boleto-log-byId
    intent: Get a boleto payment log
    question: What happened in one boleto payment log entry?
  phrasing_ops: 7
  slug: stark-bank-boleto-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Honoring the famous Sherlock Holmes, this feature allows your application to investigate updated boleto status according to CIP in less than an hour. Here we will teach you how to create and manage yo
  name: Stark Bank Boleto Holmes API
  phrasing_intents:
  - id: create-boletoHolmes
    intent: Verify a boleto's status
    question: How do I check whether a boleto's status changed?
  - id: list-boletoHolmes
    intent: List boleto holmes
    question: Which boleto holmes have been created recently?
  - id: get-boletoHolmes-byId
    intent: Get a boleto holmes
    question: What status did a boleto holmes report?
  - id: list-boletoHolmes-log
    intent: List boleto holmes logs
    question: What changes were made to boleto holmes over time?
  - id: get-boletoHolmes-log-byId
    intent: Get a boleto holmes log
    question: What happened in a single boleto holmes log entry?
  phrasing_ops: 5
  slug: stark-bank-boleto-holmes-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will teach you how to create and manage boleto payments.
  name: Stark Bank Boleto Payment API
  phrasing_intents:
  - id: create-boletoPayment
    intent: Pay a boleto
    question: How do I pay a boleto from my Stark Bank account?
  - id: list-boletoPayment
    intent: List boleto payments
    question: Which boleto payments have I paid?
  - id: get-boletoPayment-byId
    intent: Get a boleto payment
    question: What is the status of a boleto payment?
  - id: delete-boletoPayment-byId
    intent: Cancel a scheduled boleto payment
    question: Can I cancel a boleto payment before it is processed?
  - id: get-boletoPayment-byId-pdf
    intent: Get a boleto payment receipt
    question: Can I download a receipt for a boleto payment?
  - id: list-boletoPayment-log
    intent: List boleto payment logs
    question: What changes happened to a boleto payment over time?
  - id: get-boletoPayment-log-byId
    intent: Get a boleto payment log
    question: What does one boleto payment log entry say?
  phrasing_ops: 7
  slug: stark-bank-boleto-payment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will teach you how to create and manage brcode payments.
  name: Stark Bank Brcode Payment API
  phrasing_intents:
  - id: create-brcodePayment
    intent: Pay a Pix code
    question: How do I pay a Pix code from my Stark Bank account?
  - id: list-brcodePayment
    intent: List Brcode payments
    question: Which Pix payments have I sent to a specific CPF?
  - id: get-brcodePayment-byId
    intent: Get a Pix payment
    question: What is the status of a Pix payment I sent?
  - id: update-brcodePayment-byId
    intent: Cancel a Pix payment
    question: Can I cancel a Pix payment before it goes through?
  - id: get-brcodePayment-byId-pdf
    intent: Download a Pix payment receipt
    question: Can I download a receipt for a Pix payment?
  - id: list-brcodePayment-log
    intent: List Pix payment logs
    question: What happened to a Pix payment over time?
  - id: get-brcodePayment-log-byId
    intent: Get a Pix payment log
    question: Can I read one brcode payment log?
  phrasing_ops: 7
  slug: stark-bank-brcode-payment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will explain how to manually pay DARFs without bar codes.
  name: Stark Bank Darf Payment API
  phrasing_intents:
  - id: create-darfPayment
    intent: Pay a DARF tax
    question: How do I pay a DARF tax from my Stark Bank account?
  - id: list-darfPayment
    intent: List DARF payments
    question: Which DARF payments have I scheduled or paid?
  - id: get-darfPayment-byId
    intent: Get a DARF payment
    question: What are the details of a DARF payment?
  - id: delete-darfPayment-byId
    intent: Cancel a scheduled DARF payment
    question: Can I cancel a DARF payment before it starts processing?
  - id: get-darfPayment-byId-pdf
    intent: Download a DARF payment receipt
    question: Can I download a receipt for a DARF payment?
  - id: list-darfPayment-log
    intent: List DARF payment logs
    question: What happened to a DARF payment over time?
  - id: get-darfPayment-log-byId
    intent: Get a DARF payment log
    question: How do I fetch the reconciliation log for a DARF payment?
  phrasing_ops: 7
  slug: stark-bank-darf-payment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Deposits represent passive cash-ins received by your account from external transfers or payments. In this section, we will teach you how to manage your Deposits.
  name: Stark Bank Deposit API
  phrasing_intents:
  - id: list-deposit
    intent: List deposit receipts
    question: Which deposit receipts have I received?
  - id: get-deposit-byId
    intent: Get a deposit receipt
    question: What is the amount and status of one deposit?
  - id: update-deposit-byId
    intent: Reverse a deposit
    question: How do I reverse a deposit receipt?
  - id: list-deposit-log
    intent: List deposit life-cycle logs
    question: What changes have happened to my deposits over time?
  - id: get-deposit-log-byId
    intent: Get a deposit life-cycle log
    question: What happened to a deposit at a given point in its life cycle?
  - id: get-deposit-log-byId-pdf
    intent: Download a deposit reversal receipt
    question: Where do I get the receipt for a reversed deposit?
  phrasing_ops: 6
  slug: stark-bank-deposit-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Note:This is a basic Pix QR Code solution for one time payment. For a complete Pix QR Code receivable, check the Invoice resource. When a Dynamic Brcode is paid, a Deposit is created with the tags par
  name: Stark Bank Dynamic Brcode API
  phrasing_intents:
  - id: create-dynamicBrcode
    intent: Create dynamic BRCodes
    question: How do I generate a dynamic BRCode for a specific amount?
  - id: list-dynamicBrcode
    intent: List dynamic BRCodes
    question: Which dynamic BRCodes have I created?
  - id: get-dynamicBrcode-byUuid
    intent: Get a dynamic BRCode
    question: What is the status of a specific dynamic BRCode?
  phrasing_ops: 3
  slug: stark-bank-dynamic-brcode-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Every time a log is created, a corresponding event will be generated and sent to you by webhook, if the appropriate subscription was set. Therefore, the event represents an occurrence in your workspac
  name: Stark Bank Event API
  phrasing_intents:
  - id: list-event
    intent: List events
    question: Which events have I received?
  - id: get-event-byId
    intent: Get an event
    question: What is the status of a specific event?
  - id: delete-event-byId
    intent: Delete an event
    question: Can I remove an event from my list?
  - id: update-event-byId
    intent: Mark an event as delivered
    question: How do I mark an event as delivered after processing it?
  phrasing_ops: 4
  slug: stark-bank-event-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: When an Event delivery fails, an event attempt will be registered. It carries information meant to help you debug event reception issues.
  name: Stark Bank Event Attempt API
  phrasing_intents:
  - id: list-event-attempt
    intent: List failed webhook delivery attempts
    question: Which webhook deliveries failed to reach my endpoint?
  - id: get-event-attempt-byId
    intent: Get a webhook delivery attempt
    question: What happened when a webhook delivery attempt failed?
  phrasing_ops: 2
  slug: stark-bank-event-attempt-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: An Institution is used to query institutions registered by the Brazilian Central Bank for Pix and Ted transactions.
  name: Stark Bank Institutions API
  phrasing_intents:
  - id: list-institution
    intent: List financial institutions
    question: Which banks and financial institutions can I send payments to?
  phrasing_ops: 1
  slug: stark-bank-institutions-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: 'The Invoice resource is used to request payments from customers. Your customer can pay it by scanning the Pix QR Code or making a deposit to the indicated account number. You can set custom fields as '
  name: Stark Bank Invoice API
  phrasing_intents:
  - id: create-invoice
    intent: Create an invoice
    question: How do I bill a customer for a specific amount?
  - id: list-invoice
    intent: List invoices
    question: Which invoices have I issued?
  - id: get-invoice-byId
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: update-invoice-byId
    intent: Update an invoice
    question: Can I change the due date of an unpaid invoice?
  - id: get-invoice-byId-qrcode
    intent: Get an invoice's Pix QR code
    question: How can a customer pay an invoice with Pix?
  - id: get-invoice-byId-pdf
    intent: Get an invoice PDF
    question: Can I download the invoice as a PDF?
  - id: list-invoice-log
    intent: List invoice logs
    question: What changes have been made to my invoices?
  - id: get-invoice-log-byId
    intent: Get an invoice log
    question: What happened in a particular invoice log?
  phrasing_ops: 10
  slug: stark-bank-invoice-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: An Invoice Pull Request is a command sent to the payer's bank to trigger the automatic debit of a previously issued invoice linked to an active Invoice Pull Subscription. It confirms the receiver's in
  name: Stark Bank Invoice Pull Request API
  phrasing_intents:
  - id: create-invoicePullRequest
    intent: Request a customer's invoice to be pulled
    question: How do I ask a customer to pay an invoice by pulling funds?
  - id: list-invoicePullRequest
    intent: List invoice pull requests
    question: Which invoices have I requested to be pulled?
  - id: get-invoicePullRequest-byId
    intent: Get an invoice pull request
    question: What is the status of a specific invoice pull request?
  - id: delete-invoicePullRequest-byId
    intent: Cancel an invoice pull request
    question: Can I cancel an invoice pull request before it settles?
  - id: list-invoicePullRequest-log
    intent: List invoice pull request logs
    question: What changes have happened to my invoice pull requests?
  - id: get-invoicePullRequest-log-byId
    intent: Get an invoice pull request log
    question: What happened in a specific invoice pull request log entry?
  phrasing_ops: 6
  slug: stark-bank-invoice-pull-request-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: An Invoice Pull Subscription is a recurring payment agreement between a payer and a receiver, authorized through the Pix Automatic infrastructure. Once active, it allows the receiver to periodically t
  name: Stark Bank Invoice Pull Subscription API
  phrasing_intents:
  - id: create-invoicePullSubscription
    intent: Create an invoice pull subscription
    question: How do I set up a recurring invoice pull subscription?
  - id: list-invoicePullSubscription
    intent: List invoice pull subscriptions
    question: Which recurring invoice pull subscriptions have I set up?
  - id: get-invoicePullSubscription-byId
    intent: Get an invoice pull subscription
    question: What are the details of one invoice pull subscription?
  - id: delete-invoicePullSubscription-byId
    intent: Cancel an invoice pull subscription
    question: How do I cancel a recurring invoice pull subscription?
  - id: list-invoicePullSubscription-log
    intent: List invoice pull subscription logs
    question: What changes has a recurring invoice pull subscription gone through?
  - id: get-invoicePullSubscription-log-byId
    intent: Get an invoice pull subscription log
    question: What happened in one life-cycle event of a pull subscription?
  phrasing_ops: 6
  slug: stark-bank-invoice-pull-subscription-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Merchant Card resource stores information about cards used in approved purchases. These cards can be used in new purchases without the need to create a new session.
  name: Stark Bank Merchant Card API
  phrasing_intents:
  - id: list-merchantCard
    intent: List merchant cards
    question: Which merchant cards are active?
  - id: get-merchantCard-byId
    intent: Get a merchant card
    question: What are the details of one merchant card?
  - id: list-merchantCard-log
    intent: List merchant card logs
    question: What changes have been recorded on my merchant cards?
  - id: get-merchantCard-log-byId
    intent: Get a merchant card log
    question: What happened on a particular merchant card?
  phrasing_ops: 4
  slug: stark-bank-merchant-card-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Merchant Installments are created for every installment in a purchase. These resources will track its own due payment date and settlement lifecycle.
  name: Stark Bank Merchant Installment API
  phrasing_intents:
  - id: list-merchantInstallment
    intent: List merchant installments
    question: Which of my merchant installments are still unpaid?
  - id: get-merchantInstallment-byId
    intent: Get a merchant installment
    question: What is the status of a specific merchant installment?
  - id: list-merchantInstallment-log
    intent: List merchant installment logs
    question: What changes have been recorded on my merchant installments?
  - id: get-merchantInstallment-log-byId
    intent: Get a merchant installment log
    question: What happened to a particular installment according to its log?
  phrasing_ops: 4
  slug: stark-bank-merchant-installment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Merchant Purchase resource can be used to charge customers with credit or debit cards. If a card hasn't been used before, a Merchant Session Purchase must be created and approved with that specifi
  name: Stark Bank Merchant Purchase API
  phrasing_intents:
  - id: create-merchantPurchase
    intent: Charge a saved merchant card
    question: How do I charge a card that was saved in a merchant session?
  - id: list-merchantPurchase
    intent: List merchant card purchases
    question: Which card purchases has my merchant account made?
  - id: update-merchantPurchase-byId
    intent: Cancel or reverse a merchant purchase
    question: How do I cancel a merchant purchase that was approved?
  - id: get-merchantPurchase-byId
    intent: Get a merchant purchase
    question: What are the details of one merchant purchase?
  - id: list-merchantPurchase-log
    intent: List merchant purchase logs
    question: What changes have been recorded on my merchant purchases?
  - id: get-merchantPurchase-log-byId
    intent: Get a merchant purchase log
    question: What happened in a single merchant purchase log?
  phrasing_ops: 6
  slug: stark-bank-merchant-purchase-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Merchant Session resource can be created by a merchant and used by the card holder in order to collect their card data without having to handle it on the merchant's side. The card data can be sent
  name: Stark Bank Merchant Session API
  phrasing_intents:
  - id: create-merchantSession
    intent: Create a merchant session
    question: How do I let a cardholder pay through my app?
  - id: list-merchantSession
    intent: List merchant sessions
    question: Which merchant sessions are still active?
  - id: create-merchantSession-byUuid-purchase
    intent: Pay through a merchant session
    question: How does a cardholder pay through a session I created?
  - id: get-merchantSession-byId
    intent: Get a merchant session
    question: What are the details of one merchant session?
  - id: list-merchantSession-log
    intent: List merchant session logs
    question: What changes happened to my merchant sessions?
  - id: get-merchantSession-log-byId
    intent: Get a merchant session log
    question: What happened in one session log?
  phrasing_ops: 6
  slug: stark-bank-merchant-session-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: A Payment Preview is used to get information from multiple types of payment to confirm any information before actually paying. If the 'scheduled' parameter is not informed, today will be assumed as th
  name: Stark Bank Payment Preview API
  phrasing_intents:
  - id: create-paymentPreview
    intent: Preview a Pix or boleto payment
    question: How do I preview a Pix payment before sending it?
  phrasing_ops: 1
  slug: stark-bank-payment-preview-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will teach you how to create and manage your payment requests. The payment request is the main element of our approval flow, which can be checked out by logging into our Web Banking. The reque
  name: Stark Bank Payment Request API
  phrasing_intents:
  - id: create-paymentRequest
    intent: Request a payment through Web Banking
    question: How do I ask a colleague to pay a bill through Web Banking?
  - id: list-paymentRequest
    intent: List payment requests
    question: Which payment requests have been created by me?
  phrasing_ops: 2
  slug: stark-bank-payment-request-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Pix keys are saved in the DICT (Diretório de Identificadores de Contas Transacionais), the centralized Pix service managed by Bacen (Brazilian Central Bank) that allows you to search for transacti
  name: Stark Bank Pix Key API
  phrasing_intents:
  - id: list-dictKey
    intent: List DICT keys
    question: Which CPF, CNPJ, phone or email keys do I own?
  - id: get-dictKey-byId
    intent: Look up a DICT key
    question: How do I get the details of a DICT key before sending a transfer?
  phrasing_ops: 2
  slug: stark-bank-pix-key-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  conformant_ops: 0
  description: Some of our responses will be signed using our own private key, such as the messages we send by webhook. In order to verify that it was really us that generated the message, you can get our public key
  name: Stark Bank Public Key API
  phrasing_intents:
  - id: list-publicKey
    intent: List public keys
    question: Which public key is currently in use by the API?
  phrasing_ops: 1
  slug: stark-bank-public-key-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Split resource is used to split an Invoice or Boleto between different receivers.
  name: Stark Bank Split API
  phrasing_intents:
  - id: list-split
    intent: List payment splits
    question: Which payment splits have been created?
  - id: get-split-byId
    intent: Get a payment split
    question: What is the status of one payment split?
  - id: list-split-log
    intent: List logs for payment splits
    question: What changes have happened to my payment splits?
  - id: get-split-log-byId
    intent: Get a split log
    question: Can I look up a single split log by its id?
  phrasing_ops: 4
  slug: stark-bank-split-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: The Split Profile resource is used to configure the behavior of split operations.
  name: Stark Bank Split Profile API
  phrasing_intents:
  - id: put-splitProfile
    intent: Create or update a split profile
    question: How do I set up a split profile that pays out every week?
  - id: list-splitProfile
    intent: List split profiles
    question: Which split profiles exist for my account?
  - id: get-splitProfile-byId
    intent: Get a split profile
    question: What rules does a specific split profile contain?
  - id: list-splitProfile-log
    intent: List split profile logs
    question: What changes have been made to my split profiles?
  - id: get-splitProfile-log-byId
    intent: Get a split profile log
    question: What happened in a specific split profile log entry?
  phrasing_ops: 5
  slug: stark-bank-split-profile-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: You can create a Receiver to an Invoice or Boleto split by using the Split Receiver resource.
  name: Stark Bank Split Receiver API
  phrasing_intents:
  - id: create-splitReceiver
    intent: Create a split receiver
    question: How do I add a bank account as a split receiver?
  - id: list-splitReceiver
    intent: List split receivers
    question: Which receivers are set up to split payments?
  - id: get-splitReceiver-byId
    intent: Get a split receiver
    question: What bank account and status does a split receiver have?
  - id: list-splitReceiver-log
    intent: List split receiver logs
    question: What happened to a split receiver over time?
  - id: get-splitReceiver-log-byId
    intent: Get a split receiver log
    question: What does one split receiver log entry say?
  phrasing_ops: 5
  slug: stark-bank-split-receiver-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will explain how to create and manage tax payments, such as ISS and DAS.
  name: Stark Bank Tax Payment API
  phrasing_intents:
  - id: create-taxPayment
    intent: Pay a tax bill with a barcode
    question: How do I pay a tax bill using its barcode?
  - id: list-taxPayment
    intent: List tax payments
    question: Which tax payments have I scheduled or paid?
  - id: get-taxPayment-byId
    intent: Get a tax payment
    question: What is the status of a tax payment?
  - id: delete-taxPayment-byId
    intent: Cancel a scheduled tax payment
    question: Can I cancel a tax payment before it starts processing?
  - id: get-taxPayment-byId-pdf
    intent: Get a tax payment receipt
    question: Can I download a receipt for a tax payment?
  - id: list-taxPayment-log
    intent: List tax payment logs
    question: What changes happened to my tax payments over time?
  - id: get-taxPayment-log-byId
    intent: Get a tax payment log
    question: What happened in one tax payment log?
  phrasing_ops: 7
  slug: stark-bank-tax-payment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Since Stark Bank is centralized, we have a private ledger to keep track of all transactions. It's important to understand that every financial operation in Stark Bank generates a transaction that is r
  name: Stark Bank Transaction API
  phrasing_intents:
  - id: list-transaction
    intent: List my bank transactions
    question: How do I see my bank statement of transactions?
  - id: get-transaction-byId
    intent: Get a transaction
    question: How do I look up one transaction by its ID?
  phrasing_ops: 2
  slug: stark-bank-transaction-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Transfers are used to send money to any bank account in Brazil using the Ted or Pix systems. Here we will show you how to create and manage them.
  name: Stark Bank Transfer API
  phrasing_intents:
  - id: create-transfer
    intent: Send a transfer
    question: How do I send money to someone's bank account?
  - id: list-transfer
    intent: List my transfers
    question: Which transfers have I sent?
  - id: get-transfer-byId
    intent: Get a transfer
    question: What is the status of a specific transfer?
  - id: delete-transfer-byId
    intent: Cancel a scheduled transfer
    question: How do I cancel a transfer that hasn't been processed yet?
  - id: get-transfer-byId-pdf
    intent: Get a transfer as a PDF
    question: Can I download a transfer as a PDF?
  - id: list-transfer-log
    intent: List transfer logs
    question: What happened to a transfer over time?
  - id: get-transfer-log-byId
    intent: Get a transfer log
    question: What does a single transfer log entry say?
  phrasing_ops: 7
  slug: stark-bank-transfer-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Here we will teach you how to create and manage utility payments, such as electricity and water bills.
  name: Stark Bank Utility Payment API
  phrasing_intents:
  - id: create-utilityPayment
    intent: Pay a utility bill
    question: How do I pay an electricity bill with my Stark Bank balance?
  - id: list-utilityPayment
    intent: List utility payments
    question: Which utility bills have I paid recently?
  - id: get-utilityPayment-byId
    intent: Get a utility payment
    question: What is the status of a specific utility payment?
  - id: delete-utilityPayment-byId
    intent: Cancel a scheduled utility payment
    question: Can I cancel a utility payment before it is processed?
  - id: get-utilityPayment-byId-pdf
    intent: Download a utility payment receipt
    question: Can I download a PDF receipt for a utility payment?
  - id: list-utilityPayment-log
    intent: List utility payment logs
    question: What changes happened to my utility payments over time?
  - id: get-utilityPayment-log-byId
    intent: Get a utility payment log
    question: What does a single utility payment log record say?
  phrasing_ops: 7
  slug: stark-bank-utility-payment-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: You can create webhook subscriptions to receive events whenever a new log is created. We send the event by making a POST request to your endpoint URL. The event will be delivered with a digital signat
  name: Stark Bank Webhook API
  phrasing_intents:
  - id: create-webhook
    intent: Register a webhook URL
    question: How do I get Stark Bank to send payment or deposit events to my server?
  - id: list-webhook
    intent: List webhooks
    question: Which webhook URLs am I subscribed to?
  - id: get-webhook-byId
    intent: Get a webhook
    question: What URL and subscriptions does a specific webhook have?
  - id: delete-webhook-byId
    intent: Delete a webhook
    question: Can I stop receiving events by removing a webhook?
  phrasing_ops: 4
  slug: stark-bank-webhook-api
- baseURL: https://api.starkbank.com
  baseurl_source: declared
  description: Workspaces are bank accounts. They have independent balances, statements, operations and permissions. The only property that is shared between your workspaces is the link they have to your organizatio
  name: Stark Bank Workspace API
  phrasing_intents:
  - id: create-workspace
    intent: Create a new workspace
    question: How do I create a brand new workspace?
  - id: list-workspace
    intent: List workspaces I can access
    question: Which workspaces do my credentials have access to?
  - id: get-workspace-byId
    intent: Get a workspace by id
    question: How do I look up one workspace by its id?
  - id: update-workspace-byId
    intent: Update a workspace
    question: How do I rename or block a workspace?
  phrasing_ops: 4
  slug: stark-bank-workspace-api
artifact_total: 73
asyncapis:
- description: ''
  name: Stark Bank Events Webhooks
  slug: stark-bank-events-webhooks
collections:
- collection_type: open
  name: Stark Bank Balance API
  slug: open-stark-bank-balance-api
- collection_type: open
  name: Stark Bank Balance Boleto API
  slug: open-stark-bank-boleto-api
- collection_type: open
  name: Stark Bank Balance Boleto Holmes API
  slug: open-stark-bank-boleto-holmes-api
- collection_type: open
  name: Stark Bank Balance Boleto Payment API
  slug: open-stark-bank-boleto-payment-api
- collection_type: open
  name: Stark Bank Balance Brcode Payment API
  slug: open-stark-bank-brcode-payment-api
- collection_type: open
  name: Stark Bank Balance Darf Payment API
  slug: open-stark-bank-darf-payment-api
- collection_type: open
  name: Stark Bank Balance Deposit API
  slug: open-stark-bank-deposit-api
- collection_type: open
  name: Stark Bank Balance Dynamic Brcode API
  slug: open-stark-bank-dynamic-brcode-api
- collection_type: open
  name: Stark Bank Balance Event API
  slug: open-stark-bank-event-api
- collection_type: open
  name: Stark Bank Balance Event Attempt API
  slug: open-stark-bank-event-attempt-api
- collection_type: open
  name: Stark Bank Balance Institutions API
  slug: open-stark-bank-institutions-api
- collection_type: open
  name: Stark Bank Balance Invoice API
  slug: open-stark-bank-invoice-api
- collection_type: open
  name: Stark Bank Balance Invoice Pull Request API
  slug: open-stark-bank-invoice-pull-request-api
- collection_type: open
  name: Stark Bank Balance Invoice Pull Subscription API
  slug: open-stark-bank-invoice-pull-subscription-api
- collection_type: open
  name: Stark Bank Balance Merchant Card API
  slug: open-stark-bank-merchant-card-api
- collection_type: open
  name: Stark Bank Balance Merchant Installment API
  slug: open-stark-bank-merchant-installment-api
- collection_type: open
  name: Stark Bank Balance Merchant Purchase API
  slug: open-stark-bank-merchant-purchase-api
- collection_type: open
  name: Stark Bank Balance Merchant Session API
  slug: open-stark-bank-merchant-session-api
- collection_type: open
  name: Stark Bank Balance Payment Request API
  slug: open-stark-bank-payment-request-api
- collection_type: open
  name: Stark Bank Balance Pix Key API
  slug: open-stark-bank-pix-key-api
- collection_type: open
  name: Stark Bank Balance Public Key API
  slug: open-stark-bank-public-key-api
- collection_type: open
  name: Stark Bank Balance Split API
  slug: open-stark-bank-split-api
- collection_type: open
  name: Stark Bank Balance Split Profile API
  slug: open-stark-bank-split-profile-api
- collection_type: open
  name: Stark Bank Balance Split Receiver API
  slug: open-stark-bank-split-receiver-api
- collection_type: open
  name: Stark Bank Balance Tax Payment API
  slug: open-stark-bank-tax-payment-api
- collection_type: open
  name: Stark Bank Balance Transaction API
  slug: open-stark-bank-transaction-api
- collection_type: open
  name: Stark Bank Balance Transfer API
  slug: open-stark-bank-transfer-api
- collection_type: open
  name: Stark Bank Balance Utility Payment API
  slug: open-stark-bank-utility-payment-api
- collection_type: open
  name: Stark Bank Balance Webhook API
  slug: open-stark-bank-webhook-api
- collection_type: open
  name: Stark Bank Balance Workspace API
  slug: open-stark-bank-workspace-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.starkbank.com/feed/
- group: commercial
  href: https://artifacts.apis.io/stark-bank/plans/stark-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stark-bank-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/stark-bank/capabilities/stark-bank-capability-edges.yml
  title: Stark Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/stark-bank-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/stark-bank/overlays/stark-bank-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stark-bank-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.starkbank.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.starkbank.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.starkbank.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.starkbank.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.starkbank.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://blog.starkbank.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/starkbank
- group: operate
  title: ''
  type: StatusPage
  url: https://status.starkbank.com
- group: commercial
  title: ''
  type: Pricing
  url: https://starkbank.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://web.starkbank.com
- group: operate
  title: ''
  type: Support
  url: mailto:help@starkbank.com
- group: build
  href: https://artifacts.apis.io/stark-bank/postman/stark-bank-postman.json
  title: ''
  type: Postman
  url: postman/stark-bank-postman.json
- group: agent
  href: https://artifacts.apis.io/stark-bank/llms/stark-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stark-bank-llms.txt
- group: build
  href: https://artifacts.apis.io/stark-bank/packages/stark-bank-packages.yml
  title: ''
  type: Packages
  url: packages/stark-bank-packages.yml
- group: build
  href: https://artifacts.apis.io/stark-bank/packages/stark-bank-packages.yml
  title: ''
  type: SDKs
  url: packages/stark-bank-packages.yml
- group: agent
  href: https://artifacts.apis.io/stark-bank/mcp/stark-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stark-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stark-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/stark-bank/authentication/stark-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stark-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/conventions/stark-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stark-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/conventions/stark-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/stark-bank-conventions.yml
- group: start
  href: https://artifacts.apis.io/stark-bank/sandbox/stark-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/stark-bank-sandbox.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/lifecycle/stark-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stark-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/errors/stark-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stark-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/data-model/stark-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stark-bank-data-model.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/asyncapi/stark-bank-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/stark-bank-events-webhooks.yml
- group: design
  href: https://artifacts.apis.io/stark-bank/conformance/stark-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stark-bank-conformance.yml
- group: auth
  href: https://artifacts.apis.io/stark-bank/conformance/stark-bank-conformance.yml
  title: ''
  type: Compliance
  url: conformance/stark-bank-conformance.yml
- group: auth
  href: https://artifacts.apis.io/stark-bank/security/stark-bank-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stark-bank-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stark-bank/security/stark-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stark-bank-domain-security.yml
created: '2026-07-17'
description: Stark Bank is a regulated Brazilian financial institution (authorized by the Banco Central do Brasil, not a payment service provider) that exposes end-to-end money movement through a single RESTful JSON API. Businesses collect money with Pix Invoices, Pix QR codes, Pix subscriptions, Boletos, card payments and marketplace split receivables, and pay out with Pix/TED Transfers, Boleto, BR Code, utility, tax and DARF payments plus approval-gated Payment Requests. Received funds land directly in the account balance with no wallet or payout step. The v2 OpenAPI 3.1 API (143 operations) authenticates with ECDSA request signing rather than API keys or OAuth, offers a production-identical sandbox, cursor pagination, externalId idempotency and signed webhook events, and ships nine official SDKs (Python, Node, Go, Java, Ruby, PHP, .NET, Elixir, Clojure).
finops:
- has_sources: true
  method: derived
  name: Stark Bank Finops
  primary_unit: card
  service_category: ''
  slug: stark-bank-finops
  template: false
image: https://www.starkbank.com/static/icon.png
layout: provider
modified: '2026-10-06'
name: Stark Bank
nav: Providers
network: true
overview: 'Stark Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Balance API, Boleto API, Boleto Holmes API, and 28 more. Tagged areas include Company, Fintech, Banking, Payments, and Pix.


  The Stark Bank catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Stark Bank''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 26 more developer resources.'
plans:
- name: Stark Bank Plans Pricing
  plan_count: 17
  slug: stark-bank-plans-pricing
- name: Stark Bank Price Estimates
  plan_count: 0
  slug: stark-bank-price-estimates
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Stark Bank API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: stark-bank-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 20.4
      score: 14.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.23
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 58.2
    developer_ergonomics: 70.3
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 52.2
  provenance:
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
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stark-bank/stark-bank-2026-08-17T082105.png
security:
- kind: authentication
  name: Stark Bank Authentication
  slug: stark-bank-authentication
  summary_line: digitalSignature · 1 scheme
- kind: domain-security
  name: Stark Bank Domain Security
  slug: stark-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Stark Bank Trust Center
  slug: stark-bank-trust-center
  summary_line: PCI DSS 4.0.1, SOC 2, ISO 27001, Bacen Pix Grade A
skill_count: 4
skills:
- name: Subscribe to and process Stark Bank webhook events
  slug: stark-bank-handle-webhooks
  url: https://artifacts.apis.io/stark-bank/skills/stark-bank-handle-webhooks.md
- name: Pay a Pix BR Code or Boleto with Stark Bank
  slug: stark-bank-pay-brcode-boleto
  url: https://artifacts.apis.io/stark-bank/skills/stark-bank-pay-brcode-boleto.md
- name: Receive a Pix payment with a Stark Bank Invoice
  slug: stark-bank-receive-pix-invoice
  url: https://artifacts.apis.io/stark-bank/skills/stark-bank-receive-pix-invoice.md
- name: Send money with a Stark Bank Transfer
  slug: stark-bank-send-transfer
  url: https://artifacts.apis.io/stark-bank/skills/stark-bank-send-transfer.md
slug: stark-bank
tags:
- Company
- Fintech
- Banking
- Payments
- Pix
- Boleto
- Banking as a Service
- Brazil
- Financial Services
website: https://www.starkbank.com
---
