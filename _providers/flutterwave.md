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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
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
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Flutterwave Agentic Access
  operation_count: 57
  slug: flutterwave-agentic-access
  summary_line: 57 operations · 26 acting
api_count: 1
apis:
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Disburse funds globally across bank account transfers, mobile money transfers, and wallet-to-wallet transfers spanning 30+ African countries plus US/UK/EU/Asia corridors. Manage transfer recipients, t
  name: Flutterwave Transfers API
  phrasing_intents:
  - id: listTransfers
    intent: List payout transfers
    question: Which transfers have I sent out?
  - id: createTransfer
    intent: Send a payout transfer
    question: How do I send money to a recipient with a transfer?
  - id: getTransfer
    intent: Retrieve a payout transfer
    question: Has a transfer I sent been processed?
  - id: updateTransfer
    intent: Change deferred payout instructions
    question: Can I change the instructions on a payout that is waiting to go out?
  - id: retryTransfer
    intent: Retry or duplicate a failed transfer
    question: Can I retry a payout transfer that failed?
  phrasing_ops: 5
  slug: flutterwave-transfers-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Reconcile transaction volume with merchant payouts. Manage settlements, refunds, chargebacks (dispute handling), and fee computation for cards, mobile money, and other rails. The finance-and-ops surfa
  name: Flutterwave Settlements API
  phrasing_intents:
  - id: listSettlements
    intent: List settlements
    question: Which settlements have been paid out?
  - id: getSettlement
    intent: Retrieve a settlement
    question: What happened in a particular settlement?
  phrasing_ops: 2
  slug: flutterwave-settlements-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Inspect multi-currency wallet balances, retrieve wallet statements, and resolve mobile money wallet account details. Backs the FAAS (Finance as a Service) and capital flows for merchants holding balan
  name: Flutterwave Wallets API
  phrasing_intents:
  - id: listWalletBalances
    intent: List balances across all currencies
    question: What is the balance in each currency in my Flutterwave wallet?
  - id: getWalletBalance
    intent: Get one currency's wallet balance
    question: How much money is in my wallet in a specific currency?
  - id: getWalletStatement
    intent: Get a wallet statement for a currency
    question: Can I pull a statement of transactions in my wallet for a currency?
  phrasing_ops: 3
  slug: flutterwave-wallets-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Reference data for banks, bank branches, and mobile networks supported by country, plus bank account name-enquiry endpoints. Used to populate checkout dropdowns and validate destination accounts befor
  name: Flutterwave Banks API
  phrasing_intents:
  - id: listBanks
    intent: List supported banks
    question: Which Nigerian banks can I pay out to?
  - id: listBankBranches
    intent: List branches of a bank
    question: What branches does a particular bank have?
  phrasing_ops: 2
  slug: flutterwave-banks-api
- baseURL: https://your-webhook-endpoint.example.com
  baseurl_source: declared
  description: Outbound webhook callbacks delivered by Flutterwave for charges, transfers, refunds, chargebacks, and virtual account funding. Receivers validate the `verif-hash` header against the merchant's configu
  name: Flutterwave Webhooks API
  phrasing_intents:
  - id: receiveWebhook
    intent: Receive a Flutterwave webhook
    question: How does Flutterwave notify me of a payout event?
  phrasing_ops: 1
  slug: flutterwave-webhooks-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Manage and respond to chargebacks raised by customers.
  name: Flutterwave Chargebacks API
  phrasing_intents:
  - id: listChargebacks
    intent: List chargebacks
    question: Which chargebacks have I filed?
  - id: createChargeback
    intent: File a chargeback
    question: How do I dispute a card transaction with a chargeback?
  - id: getChargeback
    intent: Get a chargeback
    question: What is the status of a chargeback I filed?
  - id: updateChargeback
    intent: Update a chargeback
    question: Can I add evidence to a chargeback after filing it?
  phrasing_ops: 4
  slug: flutterwave-chargebacks-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Create and manage charges across supported payment methods.
  name: Flutterwave Charges API
  phrasing_intents:
  - id: listCharges
    intent: List charges
    question: Which charges have I collected?
  - id: createCharge
    intent: Charge a customer
    question: How do I charge a customer's card?
  - id: getCharge
    intent: Retrieve a charge
    question: What is the status of a charge?
  - id: updateCharge
    intent: Update a charge
    question: Can I update a charge after it is created?
  phrasing_ops: 4
  slug: flutterwave-charges-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Create and manage customers that own charges, orders, and transfers.
  name: Flutterwave Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: Who are the customers in my Flutterwave account?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to my account?
  - id: getCustomer
    intent: Retrieve a customer
    question: What details are stored for one customer?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's email?
  - id: searchCustomers
    intent: Search customers by email or phone
    question: Can I find a customer by email?
  phrasing_ops: 5
  slug: flutterwave-customers-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Retrieve Flutterwave's fee calculation for a transaction.
  name: Flutterwave Fees API
  phrasing_intents:
  - id: getFees
    intent: Get the fee for a payment
    question: What fee will a payout of a given amount carry?
  phrasing_ops: 1
  slug: flutterwave-fees-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Mobile money networks supported by country.
  name: Flutterwave MobileNetworks API
  phrasing_intents:
  - id: listMobileNetworks
    intent: List mobile networks in a country
    question: Which mobile networks can I send airtime to in a given country?
  phrasing_ops: 1
  slug: flutterwave-mobilenetworks-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Orchestrator helpers that combine customer, payment method, and charge in one call.
  name: Flutterwave Orchestration API
  phrasing_intents:
  - id: initiateOrchestratorCharge
    intent: Charge a customer in one call
    question: How do I charge a customer's card in a single request?
  - id: initiateOrchestratorOrder
    intent: Create an order with the Orchestrator helper
    question: Can I create an order and its items in one call?
  - id: initiateOrchestratorTransfer
    intent: Transfer money with the Orchestrator helper
    question: Can I send money to a recipient in one call?
  phrasing_ops: 3
  slug: flutterwave-orchestration-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Server-side cart and order objects backing checkout sessions.
  name: Flutterwave Orders API
  phrasing_intents:
  - id: listOrders
    intent: List payment orders
    question: Which payment orders have I created?
  - id: createOrder
    intent: Create a payment order
    question: How do I create an order for a customer?
  - id: getOrder
    intent: Retrieve a payment order
    question: How do I look up one order by its ID?
  - id: updateOrder
    intent: Update a payment order
    question: Can I change the amount or currency of an existing order?
  phrasing_ops: 4
  slug: flutterwave-orders-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Real-time FX conversion rates for international transfers.
  name: Flutterwave Rates API
  phrasing_intents:
  - id: createTransferRate
    intent: Get an international transfer rate
    question: How many naira is 100 US dollars for an international transfer?
  - id: getTransferRate
    intent: Look up a transfer rate
    question: What is the rate for a transfer I already looked up?
  phrasing_ops: 2
  slug: flutterwave-rates-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Manage transfer recipients (the destination of a payout).
  name: Flutterwave Recipients API
  phrasing_intents:
  - id: listTransferRecipients
    intent: List payout recipients
    question: Which recipients have I saved for payouts?
  - id: createTransferRecipient
    intent: Create a payout recipient
    question: How do I save a bank account as a recipient for payouts?
  - id: getTransferRecipient
    intent: Retrieve a payout recipient
    question: What bank account and country does a recipient have?
  - id: deleteTransferRecipient
    intent: Delete a payout recipient
    question: How do I remove a saved recipient?
  phrasing_ops: 4
  slug: flutterwave-recipients-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Initiate and inspect refunds against successful charges.
  name: Flutterwave Refunds API
  phrasing_intents:
  - id: listRefunds
    intent: List refunds
    question: Which refunds have been issued?
  - id: createRefund
    intent: Refund a charge
    question: How do I refund a customer's charge?
  - id: getRefund
    intent: Retrieve a refund
    question: What is the status of a refund?
  phrasing_ops: 3
  slug: flutterwave-refunds-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Manage transfer senders (the originator of a cross-border payout).
  name: Flutterwave Senders API
  phrasing_intents:
  - id: listTransferSenders
    intent: List payout senders
    question: Which payout senders have I set up?
  - id: createTransferSender
    intent: Add a payout sender
    question: How do I add a sender account for payouts?
  - id: getTransferSender
    intent: Retrieve a payout sender
    question: How do I look up one sender account?
  - id: deleteTransferSender
    intent: Delete a payout sender
    question: Can I remove a sender account?
  phrasing_ops: 4
  slug: flutterwave-senders-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Bank account name resolution before initiating payouts.
  name: Flutterwave Account Resolution API
  phrasing_intents:
  - id: resolveBankAccount
    intent: Look up a bank account holder
    question: How do I confirm a customer's name before paying a bank account?
  - id: resolveWalletAccount
    intent: Verify a mobile wallet account
    question: How do I confirm a mobile wallet account is valid before sending a payout?
  phrasing_ops: 2
  slug: flutterwave-account-resolution-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Tokenize, register, and look up payment methods (cards, mobile money, bank, USSD).
  name: Flutterwave Payment Methods API
  phrasing_intents:
  - id: listPaymentMethods
    intent: List saved payment methods
    question: Which cards and bank accounts have my customers saved?
  - id: createPaymentMethod
    intent: Save a card or bank account
    question: How do I save a card for a customer to pay later?
  - id: getPaymentMethod
    intent: Retrieve a saved payment method
    question: How do I look up one saved payment method by ID?
  phrasing_ops: 3
  slug: flutterwave-payment-methods-api
- baseURL: https://api.flutterwave.cloud/f4b/production
  baseurl_source: declared
  description: Issue virtual NUBANs for pay-with-bank-transfer collections.
  name: Flutterwave Virtual Accounts API
  phrasing_intents:
  - id: listVirtualAccounts
    intent: List virtual accounts
    question: Which virtual accounts have I created?
  - id: createVirtualAccount
    intent: Create a virtual account
    question: How do I create a virtual bank account for a customer?
  - id: getVirtualAccount
    intent: Retrieve a virtual account
    question: What are the details of a specific virtual account?
  - id: updateVirtualAccount
    intent: Update a virtual account
    question: Can I change the amount or expiry of an existing virtual account?
  phrasing_ops: 4
  slug: flutterwave-virtual-accounts-api
arazzos:
- description: Look up supported banks for a country, resolve the destination account, then create a recipient and send a payout.
  name: Flutterwave Bank Directory Then Payout
  slug: flutterwave-bank-directory-then-payout-workflow
- description: Initiate a charge then poll the charge object to confirm its final settled status.
  name: Flutterwave Charge And Verify Status
  slug: flutterwave-charge-and-verify-status-workflow
- description: Confirm a charge succeeded, raise a chargeback against it, and submit evidence to contest it.
  name: Flutterwave Charge Then Dispute Chargeback
  slug: flutterwave-charge-then-dispute-chargeback-workflow
- description: Verify a charge succeeded, then create a refund against it and confirm the refund status.
  name: Flutterwave Charge Then Refund
  slug: flutterwave-charge-then-refund-workflow
- description: Create a transfer recipient, send a payout to it, then verify the transfer reached a final status.
  name: Flutterwave Create Recipient Transfer And Verify
  slug: flutterwave-create-recipient-transfer-verify-workflow
- description: Lock an FX rate, create a sender and recipient, then send a transfer at the locked rate and verify it.
  name: Flutterwave Cross-Border Rate-Locked Transfer
  slug: flutterwave-cross-border-rate-locked-transfer-workflow
- description: Initiate a one-call Orchestrator transfer with inline sender and recipient, then verify the payout status.
  name: Flutterwave Direct Orchestrator Transfer And Verify
  slug: flutterwave-direct-orchestrator-transfer-verify-workflow
- description: Resolve a mobile money wallet, create a mobile money recipient, then send and verify the payout.
  name: Flutterwave Mobile Money Payout
  slug: flutterwave-mobile-money-payout-workflow
- description: Initiate a one-call Orchestrator charge then verify the resulting charge status.
  name: Flutterwave Orchestrator Charge And Verify
  slug: flutterwave-orchestrator-charge-and-verify-workflow
- description: Initiate an order in one call with the Orchestrator helper, then retrieve it to confirm its status.
  name: Flutterwave Orchestrator Order And Verify
  slug: flutterwave-orchestrator-order-and-verify-workflow
- description: Create a customer, place a server-side order for them, then retrieve the order to confirm its status.
  name: Flutterwave Order Checkout And Verify
  slug: flutterwave-order-checkout-and-verify-workflow
- description: Retrieve the processing fee for an amount, create the customer, then charge and verify it.
  name: Flutterwave Quote Fee Then Charge
  slug: flutterwave-quote-fee-then-charge-workflow
- description: Resolve a destination bank account name, create a recipient for it, then send and verify a transfer.
  name: Flutterwave Resolve Account Then Payout
  slug: flutterwave-resolve-account-then-payout-workflow
- description: Retrieve a saved recipient to confirm it exists, then send a transfer to it and verify the payout.
  name: Flutterwave Reuse Recipient Payout
  slug: flutterwave-reuse-recipient-payout-workflow
- description: Retrieve a settlement, confirm a charge within it succeeded, then refund the charge and verify the refund.
  name: Flutterwave Settlement Reconciliation Refund
  slug: flutterwave-settlement-reconciliation-refund-workflow
- description: Tokenize a payment method, charge it for a customer, then verify the recurring charge status.
  name: Flutterwave Tokenized Recurring Charge
  slug: flutterwave-tokenized-recurring-charge-workflow
- description: Send a transfer, verify its status, and retry it automatically when it failed.
  name: Flutterwave Transfer Verify And Retry
  slug: flutterwave-transfer-verify-and-retry-workflow
- description: Search for a customer by email, create one only if missing, then charge that customer and verify it.
  name: Flutterwave Upsert Customer And Charge
  slug: flutterwave-upsert-customer-and-charge-workflow
- description: Create a customer, issue a dedicated virtual account for them, then verify the account is active.
  name: Flutterwave Virtual Account Collection
  slug: flutterwave-virtual-account-collection-workflow
- description: Check a currency wallet balance, then only send a transfer to an existing recipient when funds are sufficient.
  name: Flutterwave Wallet Balance Guarded Payout
  slug: flutterwave-wallet-balance-guarded-payout-workflow
artifact_total: 122
collections:
- collection_type: postman
  name: Flutterwave Banks API
  slug: postman-flutterwave-banks-api
- collection_type: postman
  name: Flutterwave Payments API
  slug: postman-flutterwave-payments-api
- collection_type: postman
  name: Flutterwave Settlements API
  slug: postman-flutterwave-settlements-api
- collection_type: postman
  name: Flutterwave Transfers API
  slug: postman-flutterwave-transfers-api
- collection_type: postman
  name: Flutterwave Wallets API
  slug: postman-flutterwave-wallets-api
- collection_type: postman
  name: Flutterwave Webhooks API
  slug: postman-flutterwave-webhooks-api
- collection_type: open
  name: Flutterwave Banks AccountResolution API
  slug: open-flutterwave-accountresolution-api
- collection_type: open
  name: Flutterwave AccountResolution Banks API
  slug: open-flutterwave-banks-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Chargebacks API
  slug: open-flutterwave-chargebacks-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Charges API
  slug: open-flutterwave-charges-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Customers API
  slug: open-flutterwave-customers-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Fees API
  slug: open-flutterwave-fees-api
- collection_type: open
  name: Flutterwave Banks AccountResolution MobileNetworks API
  slug: open-flutterwave-mobilenetworks-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Orchestration API
  slug: open-flutterwave-orchestration-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Orders API
  slug: open-flutterwave-orders-api
- collection_type: open
  name: Flutterwave Banks AccountResolution PaymentMethods API
  slug: open-flutterwave-paymentmethods-api
- collection_type: open
  name: Flutterwave Payments API
  slug: open-flutterwave-payments-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Rates API
  slug: open-flutterwave-rates-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Recipients API
  slug: open-flutterwave-recipients-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Refunds API
  slug: open-flutterwave-refunds-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Senders API
  slug: open-flutterwave-senders-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Settlements API
  slug: open-flutterwave-settlements-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Transfers API
  slug: open-flutterwave-transfers-api
- collection_type: open
  name: Flutterwave Banks AccountResolution VirtualAccounts API
  slug: open-flutterwave-virtualaccounts-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Wallets API
  slug: open-flutterwave-wallets-api
- collection_type: open
  name: Flutterwave Banks AccountResolution Webhooks API
  slug: open-flutterwave-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/flutterwave/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/rules/flutterwave-rules.yml
  title: ''
  type: Spectral
  url: rules/flutterwave-rules.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/rules/flutterwave-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/flutterwave-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/data-model/flutterwave-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flutterwave-data-model.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/conventions/flutterwave-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flutterwave-conventions.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/conventions/flutterwave-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flutterwave-conventions.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/errors/flutterwave-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flutterwave-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/conformance/flutterwave-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flutterwave-conformance.yml
- group: other
  href: https://artifacts.apis.io/flutterwave/overlays/flutterwave-account-resolution-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flutterwave-account-resolution-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/flutterwave/hosts/flutterwave-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flutterwave-hosts.yml
- group: build
  href: https://artifacts.apis.io/flutterwave/integrations/flutterwave-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flutterwave-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flutterwave/vendors/flutterwave-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flutterwave-vendors.yml
- group: build
  href: https://artifacts.apis.io/flutterwave/packages/flutterwave-packages.yml
  title: ''
  type: Packages
  url: packages/flutterwave-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.flutterwave.com/register
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.flutterwave.com/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://developer.flutterwave.com/api
- group: other
  href: https://artifacts.apis.io/flutterwave/capabilities/flutterwave-capability-edges.yml
  title: Flutterwave Business Capability Map
  type: CapabilityMap
  url: capabilities/flutterwave-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.flutterwave.com/
- group: agent
  href: https://artifacts.apis.io/flutterwave/agentic-access/flutterwave-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flutterwave-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flutterwave/security/flutterwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flutterwave-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flutterwave/authentication/flutterwave-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flutterwave-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/flutterwave/overview
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-bank-directory-then-payout-workflow.yml
  title: Flutterwave Bank Directory Then Payout
  type: Arazzo
  url: arazzo/flutterwave-bank-directory-then-payout-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-charge-and-verify-status-workflow.yml
  title: Flutterwave Charge And Verify Status
  type: Arazzo
  url: arazzo/flutterwave-charge-and-verify-status-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-charge-then-dispute-chargeback-workflow.yml
  title: Flutterwave Charge Then Dispute Chargeback
  type: Arazzo
  url: arazzo/flutterwave-charge-then-dispute-chargeback-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-charge-then-refund-workflow.yml
  title: Flutterwave Charge Then Refund
  type: Arazzo
  url: arazzo/flutterwave-charge-then-refund-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-create-recipient-transfer-verify-workflow.yml
  title: Flutterwave Create Recipient Transfer And Verify
  type: Arazzo
  url: arazzo/flutterwave-create-recipient-transfer-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-cross-border-rate-locked-transfer-workflow.yml
  title: Flutterwave Cross-Border Rate-Locked Transfer
  type: Arazzo
  url: arazzo/flutterwave-cross-border-rate-locked-transfer-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-direct-orchestrator-transfer-verify-workflow.yml
  title: Flutterwave Direct Orchestrator Transfer And Verify
  type: Arazzo
  url: arazzo/flutterwave-direct-orchestrator-transfer-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-mobile-money-payout-workflow.yml
  title: Flutterwave Mobile Money Payout
  type: Arazzo
  url: arazzo/flutterwave-mobile-money-payout-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-orchestrator-charge-and-verify-workflow.yml
  title: Flutterwave Orchestrator Charge And Verify
  type: Arazzo
  url: arazzo/flutterwave-orchestrator-charge-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-orchestrator-order-and-verify-workflow.yml
  title: Flutterwave Orchestrator Order And Verify
  type: Arazzo
  url: arazzo/flutterwave-orchestrator-order-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-order-checkout-and-verify-workflow.yml
  title: Flutterwave Order Checkout And Verify
  type: Arazzo
  url: arazzo/flutterwave-order-checkout-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-quote-fee-then-charge-workflow.yml
  title: Flutterwave Quote Fee Then Charge
  type: Arazzo
  url: arazzo/flutterwave-quote-fee-then-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-resolve-account-then-payout-workflow.yml
  title: Flutterwave Resolve Account Then Payout
  type: Arazzo
  url: arazzo/flutterwave-resolve-account-then-payout-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-reuse-recipient-payout-workflow.yml
  title: Flutterwave Reuse Recipient Payout
  type: Arazzo
  url: arazzo/flutterwave-reuse-recipient-payout-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-settlement-reconciliation-refund-workflow.yml
  title: Flutterwave Settlement Reconciliation Refund
  type: Arazzo
  url: arazzo/flutterwave-settlement-reconciliation-refund-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-tokenized-recurring-charge-workflow.yml
  title: Flutterwave Tokenized Recurring Charge
  type: Arazzo
  url: arazzo/flutterwave-tokenized-recurring-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-transfer-verify-and-retry-workflow.yml
  title: Flutterwave Transfer Verify And Retry
  type: Arazzo
  url: arazzo/flutterwave-transfer-verify-and-retry-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-upsert-customer-and-charge-workflow.yml
  title: Flutterwave Upsert Customer And Charge
  type: Arazzo
  url: arazzo/flutterwave-upsert-customer-and-charge-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-virtual-account-collection-workflow.yml
  title: Flutterwave Virtual Account Collection
  type: Arazzo
  url: arazzo/flutterwave-virtual-account-collection-workflow.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/arazzo/flutterwave-wallet-balance-guarded-payout-workflow.yml
  title: Flutterwave Wallet Balance Guarded Payout
  type: Arazzo
  url: arazzo/flutterwave-wallet-balance-guarded-payout-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://flutterwave.com
- group: start
  title: Flutterwave Developer Portal
  type: Portal
  url: https://developer.flutterwave.com
- group: docs
  title: Flutterwave Documentation
  type: Documentation
  url: https://developer.flutterwave.com/docs
- group: docs
  title: API Reference
  type: Documentation
  url: https://developer.flutterwave.com/reference
- group: docs
  title: LLM-friendly Documentation Index
  type: Documentation
  url: https://developer.flutterwave.com/llms.txt
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://developer.flutterwave.com/docs/getting-started.md
- group: docs
  title: Authentication
  type: Documentation
  url: https://developer.flutterwave.com/docs/authentication.md
- group: docs
  title: API Headers
  type: Documentation
  url: https://developer.flutterwave.com/docs/api-headers.md
- group: docs
  title: Encryption
  type: Documentation
  url: https://developer.flutterwave.com/docs/encryption.md
- group: design
  title: Errors
  type: ErrorCodes
  url: https://developer.flutterwave.com/docs/common-errors.md
- group: docs
  title: Webhooks
  type: Documentation
  url: https://developer.flutterwave.com/docs/webhooks.md
- group: docs
  title: Idempotency
  type: Documentation
  url: https://developer.flutterwave.com/docs/idempotency.md
- group: docs
  title: Testing
  type: Documentation
  url: https://developer.flutterwave.com/docs/testing.md
- group: docs
  title: Best Practices
  type: Documentation
  url: https://developer.flutterwave.com/docs/best-practices.md
- group: docs
  title: Environments
  type: Documentation
  url: https://developer.flutterwave.com/docs/environments.md
- group: start
  title: Sign Up
  type: Signup
  url: https://onboarding.flutterwave.com/signup
- group: operate
  title: Flutterwave Status
  type: StatusPage
  url: https://status.flutterwave.com
- group: operate
  title: Flutterwave Support
  type: Support
  url: https://support.flutterwave.com
- group: commercial
  title: Pricing
  type: Pricing
  url: https://flutterwave.com/us/pricing
- group: company
  title: Flutterwave Blog
  type: Blog
  url: https://flutterwave.com/us/blog
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://flutterwave.com/us/terms
- group: commercial
  title: Privacy Notice
  type: PrivacyPolicy
  url: https://flutterwave.com/us/privacy-notice
- group: operate
  title: Contact Sales
  type: Contact
  url: https://flutterwave.com/us/contact-sales
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flutterwave
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/theflutterwave
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Flutterwave
- group: build
  title: Node.js SDK (v3)
  type: SDKs
  url: https://github.com/Flutterwave/Node-v3
- group: build
  title: PHP SDK (v3)
  type: SDKs
  url: https://github.com/Flutterwave/PHP-v3
- group: build
  title: Python SDK (v2)
  type: SDKs
  url: https://github.com/Flutterwave/Python-v2
- group: build
  title: Ruby SDK (v3)
  type: SDKs
  url: https://github.com/Flutterwave/Ruby-v3
- group: build
  title: Java SDK (v3)
  type: SDKs
  url: https://github.com/Flutterwave/Java-v3
- group: build
  title: .NET SDK (v2)
  type: SDKs
  url: https://github.com/Flutterwave/Dotnet-v2
- group: build
  title: React SDK (v3)
  type: SDKs
  url: https://github.com/Flutterwave/React-v3
- group: build
  title: Angular SDK (v3)
  type: SDKs
  url: https://github.com/Flutterwave/Angular-v3
- group: build
  title: Vue.js SDK (v3)
  type: SDKs
  url: https://github.com/Flutterwave/Vue-v3
- group: build
  title: Flutter SDK (v3)
  type: SDKs
  url: https://github.com/Flutterwave/Flutter-v3
- group: build
  title: React Native SDK
  type: SDKs
  url: https://github.com/Flutterwave/React-Native
- group: build
  title: Android SDK
  type: SDKs
  url: https://github.com/Flutterwave/AndroidSDK
- group: build
  title: iOS SDK (v3)
  type: SDKs
  url: https://github.com/Flutterwave/iOS-v3
- group: build
  title: WordPress Plugin (v2)
  type: Plugin
  url: https://github.com/Flutterwave/WordPress-v2
- group: commercial
  href: https://artifacts.apis.io/flutterwave/plans/flutterwave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flutterwave-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flutterwave/rate-limits/flutterwave-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flutterwave-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flutterwave/finops/flutterwave-finops.yml
  title: ''
  type: FinOps
  url: finops/flutterwave-finops.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/rules/flutterwave-rules.yml
  title: ''
  type: SpectralRules
  url: rules/flutterwave-rules.yml
- group: design
  href: https://artifacts.apis.io/flutterwave/vocabulary/flutterwave-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flutterwave-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/flutterwave/terms/flutterwave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flutterwave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flutterwave/privacy/flutterwave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flutterwave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flutterwave/eligibility/flutterwave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flutterwave-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flutterwave/data-license/flutterwave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flutterwave-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: API hosts return 504/404 for OpenAPI files and no spec is published on the developer portal.
  evidence:
  - status: 504
    url: https://api.flutterwave.cloud/openapi.json
  - status: 404
    url: https://api.flutterwave.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-24'
description: Flutterwave is a pan-African payment infrastructure company providing the rails for businesses to accept, send, and manage money across Africa and globally. The Flutterwave for Business (F4B) v4 API exposes a unified surface for collections (cards, mobile money, bank transfer, USSD, OPay, virtual NUBANs), payouts (bank, mobile money, wallet-to-wallet across 30+ countries), real-time FX conversion, settlements, refunds, chargebacks, multi-currency wallets, KYC, card issuing, and bill payments. Flutterwave is one of the most valuable African fintech companies (unicorn status) and processes 20M+ API calls and 500k+ payments per day.
examples:
- key_count: 2
  name: Flutterwave Charge Completed Webhook Example
  slug: flutterwave-charge-completed-webhook-example
- key_count: 2
  name: Flutterwave Create Charge Example
  slug: flutterwave-create-charge-example
- key_count: 2
  name: Flutterwave Create Customer Example
  slug: flutterwave-create-customer-example
- key_count: 2
  name: Flutterwave Create Refund Example
  slug: flutterwave-create-refund-example
- key_count: 2
  name: Flutterwave Create Transfer Example
  slug: flutterwave-create-transfer-example
features:
- Accept payments via cards (local + international), mobile money (M-Pesa, MTN, Airtel, Tigo, Vodafone, OPay), bank transfers, USSD, and QR
- Real-time payouts to bank accounts and mobile wallets across 30+ African countries plus US/UK/EU/Asia corridors
- Virtual NUBANs (Nigerian Uniform Bank Account Numbers) for pay-with-bank-transfer collections
- Cross-border remittance with built-in KYC for senders and recipients
- Real-time FX conversion via the Transfer Rates endpoints
- Multi-currency wallets (30+ currencies) with statements and balance APIs
- Orchestrator helpers that combine customer creation, payment method tokenisation, and charge in one call
- Idempotency via `X-Idempotency-Key` (UUID) returned on retry with `X-Idempotency-Cache-Hit: true`
- AES-256 client-side encryption for sensitive card fields with a per-request 12-character nonce
- OAuth 2.0 Client Credentials with 10-minute bearer tokens issued by Keycloak IDP
- Webhooks for `charge.completed`, transfer completion, refunds, chargebacks, and virtual account funding
- Card Issuing (virtual cards) and Card Acquiring services
- Bill Payments and KYC services
- Settlements, refunds, chargebacks, and fee computation endpoints for finance and operations
- Industry solutions for Fintechs, Banks/OFIs, Travel/Hospitality, E-commerce, Remittance, Telecommunications, Loan Disbursements
- Hosted checkout via Payment Links and Standard payment flow
- Free ecommerce tooling (Store, Invoices, Disha) for SMEs
- Send App (consumer remittance), Swap (FX), Afritickets (event ticketing), Market (online marketplace), Tuition (school fees)
- Test card and test mobile money number library for sandbox validation
- Sandbox and production environments at `api.flutterwave.cloud/f4b/sandbox` and `.../production`
- Official SDKs for Node.js, PHP, Python, Ruby, Java, .NET plus frontend SDKs for React, Angular, Vue, Flutter, React Native, Android, iOS, and a WordPress plugin
finops:
- has_sources: true
  method: generated
  name: Flutterwave Finops
  primary_unit: transaction
  service_category: Payments and Fintech Infrastructure
  slug: flutterwave-finops
  template: false
graphqls:
- description: This document describes a GraphQL schema representation of the Flutterwave Payments API. Flutterwave's native interface is REST-based; this schema is a conceptual mapping of core domain types to Graph
  name: Flutterwave GraphQL Schema
  slug: flutterwave-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flutterwave.png
json_schemas:
- name: BankList
  property_count: 1
  slug: flutterwave-bank-list
- name: BranchList
  property_count: 1
  slug: flutterwave-branch-list
- name: Flutterwave Charge
  property_count: 11
  slug: flutterwave-charge
- name: Flutterwave Customer
  property_count: 7
  slug: flutterwave-customer
- name: PaymentMethodList
  property_count: 1
  slug: flutterwave-payment-method-list
- name: PaymentMethodRequest
  property_count: 6
  slug: flutterwave-payment-method-request
- name: PaymentMethod
  property_count: 8
  slug: flutterwave-payment-method
- name: Flutterwave Settlement
  property_count: 10
  slug: flutterwave-settlement
- name: Flutterwave Transfer
  property_count: 12
  slug: flutterwave-transfer
- name: VirtualAccountList
  property_count: 1
  slug: flutterwave-virtual-account-list
- name: VirtualAccountRequest
  property_count: 8
  slug: flutterwave-virtual-account-request
- name: VirtualAccount
  property_count: 10
  slug: flutterwave-virtual-account
- name: Flutterwave Wallet Balance
  property_count: 4
  slug: flutterwave-wallet
- name: WebhookEvent
  property_count: 2
  slug: flutterwave-webhook-event
json_structures:
- name: Flutterwave Charge Structure
  property_count: 0
  slug: flutterwave-charge-structure
jsonld:
- class_count: 0
  name: Flutterwave Context
  property_count: 10
  slug: flutterwave-context
layout: provider
modified: '2026-05-30'
name: Flutterwave
nav: Providers
network: true
overview: 'Flutterwave publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Transfers API, Settlements API, Wallets API, and 16 more. Tagged areas include Payments, Payouts, Mobile Money, Cards, and Africa.


  The Flutterwave catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Flutterwave''s developer surface includes signup flow, changelog, API reference, authentication, developer portal, documentation, getting-started guide, and 84 more developer resources.'
plans:
- name: Flutterwave Plans Pricing
  plan_count: 9
  slug: flutterwave-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 8
  name: Flutterwave Rate Limits
  slug: flutterwave-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Flutterwave — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: flutterwave-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Flutterwave API Rules
  rule_count: 12
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 7
  slug: flutterwave-rules
scopes:
- name: Flutterwave Scopes
  scope_count: 0
  slug: flutterwave-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.23
  coverage:
    artifact_dirs: 45
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 66.2
    developer_ergonomics: 65.7
    discoverability: 66.1
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flutterwave/flutterwave-2026-06-20T181343.png
security:
- kind: authentication
  name: Flutterwave Authentication
  slug: flutterwave-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Flutterwave Domain Security
  slug: flutterwave-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: flutterwave-charge-create-and-retrieve
  slug: flutterwave-charge-create-and-retrieve
  url: https://artifacts.apis.io/flutterwave/skills/flutterwave-charge-create-and-retrieve.md
- name: flutterwave-customers-create-and-retrieve
  slug: flutterwave-customers-create-and-retrieve
  url: https://artifacts.apis.io/flutterwave/skills/flutterwave-customers-create-and-retrieve.md
- name: flutterwave-orders-create-and-retrieve
  slug: flutterwave-orders-create-and-retrieve
  url: https://artifacts.apis.io/flutterwave/skills/flutterwave-orders-create-and-retrieve.md
- name: flutterwave-transfer-create-and-retrieve
  slug: flutterwave-transfer-create-and-retrieve
  url: https://artifacts.apis.io/flutterwave/skills/flutterwave-transfer-create-and-retrieve.md
- name: flutterwave-virtual-accounts-create-and-retrieve
  slug: flutterwave-virtual-accounts-create-and-retrieve
  url: https://artifacts.apis.io/flutterwave/skills/flutterwave-virtual-accounts-create-and-retrieve.md
slug: flutterwave
tags:
- Payments
- Payouts
- Mobile Money
- Cards
- Africa
- Fintech
- Remittances
- Virtual Accounts
- Chargebacks
- Multi-Currency
website: https://www.flutterwave.com/
---
