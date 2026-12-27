---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 108
  human_in_the_loop: 3
  name: BTCPay Server Agentic Access
  operation_count: 209
  slug: btcpay-agentic-access
  summary_line: 209 operations · 108 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: API Key operations
  name: BTCPay Server API Keys API
  phrasing_intents:
  - id: ApiKeys_DeleteApiKey
    intent: Revoke an API key I own
    question: How do I revoke an API key I created myself?
  - id: ApiKeys_DeleteUserApiKey
    intent: Revoke a user's API key
    question: Can I revoke an API key belonging to a different user?
  - id: ApiKeys_GetCurrentApiKey
    intent: View my current API key
    question: Which API key is my current one?
  - id: ApiKeys_DeleteCurrentApiKey
    intent: Revoke my current API key
    question: How do I revoke the API key I'm currently using?
  - id: ApiKeys_CreateApiKey
    intent: Create an API key
    question: How do I create a new API key for my own account?
  - id: ApiKeys_CreateUserApiKey
    intent: Create an API key for a user
    question: Can I create an API key on behalf of another user?
  phrasing_ops: 6
  slug: btcpay-api-keys-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: App operations
  name: BTCPay Server Apps API
  phrasing_intents:
  - id: Apps_CreatePointOfSaleApp
    intent: Create a point-of-sale app
    question: How do I set up a virtual point-of-sale app for my store?
  - id: Apps_PutPointOfSaleApp
    intent: Update a point-of-sale app
    question: How do I change the items in a point-of-sale app?
  - id: Apps_GetPointOfSaleApp
    intent: Get a point-of-sale app
    question: What items are in a point-of-sale app?
  - id: Apps_PutCrowdfundApp
    intent: Update a crowdfund app
    question: How do I change the perks in a crowdfund app?
  - id: Apps_GetCrowdfundApp
    intent: Get a crowdfund app
    question: What perks are in a crowdfund app?
  - id: Apps_CreateCrowdfundApp
    intent: Create a crowdfund app
    question: How do I create a crowdfunding app for a store?
  - id: Apps_GetApp
    intent: Get basic data for any app
    question: What basic data do all app types share?
  - id: Apps_DeleteApp
    intent: Delete an app
    question: How do I delete a point-of-sale or crowdfund app?
  phrasing_ops: 14
  slug: btcpay-apps-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Authorization operations
  name: BTCPay Server Authorization API
  phrasing_intents:
  - id: ApiKeys_Authorize
    intent: Request an API key with permissions
    question: How do I get a new API key for my application?
  phrasing_ops: 1
  slug: btcpay-authorization-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Crowdfund operations
  name: BTCPay Server Crowdfund API
  phrasing_intents:
  - id: Apps_PutCrowdfundApp
    intent: Update a crowdfund app
    question: How do I change the perks on an existing crowdfund app?
  - id: Apps_GetCrowdfundApp
    intent: Get a crowdfund app
    question: What are the settings of a crowdfund app?
  - id: Apps_CreateCrowdfundApp
    intent: Create a crowdfund app
    question: How do I create a new crowdfund app?
  phrasing_ops: 3
  slug: btcpay-crowdfund-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: File operations
  name: BTCPay Server Files API
  phrasing_intents:
  - id: Files_GetFiles
    intent: List all uploaded files
    question: Which files have I uploaded to BTCPay?
  - id: Files_UploadFile
    intent: Upload a file
    question: How do I upload a file to BTCPay?
  - id: Files_GetFile
    intent: Get an uploaded file
    question: What are the details of one uploaded file?
  - id: Files_DeleteFile
    intent: Delete an uploaded file
    question: How do I delete a file I uploaded?
  phrasing_ops: 4
  slug: btcpay-files-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Health operations
  name: BTCPay Server Health API
  phrasing_intents:
  - id: Health_GetHealth
    intent: Check the instance health status
    question: Is my BTCPay Server instance up and responding?
  phrasing_ops: 1
  slug: btcpay-health-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Invoice operations
  name: BTCPay Server Invoices API
  phrasing_intents:
  - id: Invoices_GetInvoices
    intent: List a store's invoices
    question: Which invoices have been created in my store?
  - id: Invoices_CreateInvoice
    intent: Create an invoice
    question: How do I create a new invoice for a customer?
  - id: Invoices_GetInvoice
    intent: Get an invoice
    question: What is the status and amount of a specific invoice?
  - id: Invoices_ArchiveInvoice
    intent: Archive an invoice
    question: How do I archive an invoice I no longer need?
  - id: Invoices_UpdateInvoice
    intent: Update an invoice's metadata
    question: Can I change the metadata on an existing invoice?
  - id: Invoices_GetInvoicePaymentMethods
    intent: List an invoice's payment methods
    question: Which payment methods can a customer pay an invoice with?
  - id: Invoices_MarkInvoiceStatus
    intent: Mark an invoice as settled or invalid
    question: How do I mark an invoice as invalid?
  - id: Invoices_UnarchiveInvoice
    intent: Restore an archived invoice
    question: How do I bring back an invoice I archived?
  phrasing_ops: 11
  slug: btcpay-invoices-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Lightning address configuration
  name: BTCPay Server Lightning address API
  phrasing_intents:
  - id: StoreLightningAddresses_GetStoreLightningAddresses
    intent: List a store's Lightning addresses
    question: Which Lightning addresses are configured for my store?
  - id: StoreLightningAddresses_GetStoreLightningAddress
    intent: Get one Lightning address
    question: What are the settings of a single Lightning address?
  - id: StoreLightningAddresses_AddOrUpdateStoreLightningAddress
    intent: Add or update a Lightning address
    question: How do I create a Lightning address for a customer?
  - id: StoreLightningAddresses_RemoveStoreLightningAddress
    intent: Remove a Lightning address
    question: How do I delete a Lightning address?
  phrasing_ops: 4
  slug: btcpay-lightning-address-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Lightning (Internal Node) operations
  name: BTCPay Server Lightning (Internal Node) API
  phrasing_intents:
  - id: InternalLightningNodeApi_GetInfo
    intent: Get information about the lightning node
    question: What is the status of my lightning node?
  - id: InternalLightningNodeApi_GetBalance
    intent: Check the lightning node balance
    question: How much balance does my lightning node hold?
  - id: InternalLightningNodeApi_GetHistogram
    intent: Get the lightning node balance histogram
    question: What is the balance distribution across my lightning channels?
  - id: InternalLightningNodeApi_ConnectToNode
    intent: Connect to another lightning node
    question: How do I connect my lightning node to another node?
  - id: InternalLightningNodeApi_GetChannels
    intent: List the lightning node's channels
    question: Which channels does my lightning node have?
  - id: InternalLightningNodeApi_OpenChannel
    intent: Open a channel to another node
    question: How do I open a channel to another lightning node?
  - id: InternalLightningNodeApi_GetDepositAddress
    intent: Get an on-chain deposit address for the node
    question: Where do I send on-chain funds to add capacity to my lightning node?
  - id: InternalLightningNodeApi_GetPayment
    intent: Get a lightning payment by hash
    question: Has a specific lightning payment been settled?
  phrasing_ops: 13
  slug: btcpay-lightning-internal-node-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Lightning (Store) operations
  name: BTCPay Server Lightning (Store) API
  phrasing_intents:
  - id: StoreLightningNodeApi_GetInfo
    intent: Get information about a lightning node
    question: What is the status of my store's lightning node?
  - id: StoreLightningNodeApi_GetBalance
    intent: Check a lightning node's balance
    question: How much capacity does my lightning node have?
  - id: StoreLightningNodeApi_GetHistogram
    intent: View a lightning node's balance histogram
    question: How has my lightning node's balance changed over time?
  - id: StoreLightningNodeApi_ConnectToNode
    intent: Connect to a lightning node
    question: How do I connect my lightning node to another node?
  - id: StoreLightningNodeApi_GetChannels
    intent: List a lightning node's channels
    question: Which channels does my lightning node have open?
  - id: StoreLightningNodeApi_OpenChannel
    intent: Open a channel to a lightning node
    question: How do I open a channel to another lightning node?
  - id: StoreLightningNodeApi_GetDepositAddress
    intent: Get an on-chain deposit address for a lightning node
    question: Where should I send on-chain funds to top up my lightning node?
  - id: StoreLightningNodeApi_GetPayment
    intent: Get a lightning payment
    question: Did a lightning payment go through?
  phrasing_ops: 13
  slug: btcpay-lightning-store-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Miscelleneous operations
  name: BTCPay Server Miscelleneous API
  phrasing_intents:
  - id: GetRateSources
    intent: List rate sources for stores
    question: Which rate sources can I use for my BTCPay store?
  - id: permissionsMetadata
    intent: List API permission metadata
    question: What permissions can I assign to an API key?
  - id: langCodes
    intent: List supported language codes
    question: Which languages does BTCPay support?
  - id: Invoice_Checkout
    intent: Open an invoice checkout page
    question: How do I send a customer to pay an invoice?
  phrasing_ops: 4
  slug: btcpay-miscelleneous-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Notifications operations
  name: BTCPay Server Notifications (Current User) API
  phrasing_intents:
  - id: Notifications_GetNotifications
    intent: List my notifications
    question: What notifications have I received in BTCPay?
  - id: Notifications_GetNotification
    intent: View one notification
    question: What does a specific notification say?
  - id: Notifications_UpdateNotification
    intent: Mark a notification as seen or unseen
    question: How do I mark a notification as seen?
  - id: Notifications_DeleteNotification
    intent: Delete a notification
    question: Can I delete a notification I no longer need?
  - id: Notifications_GetNotificationSettings
    intent: View my notification settings
    question: Which notification types am I currently disabled for?
  - id: Notifications_UpdateNotificationSettings
    intent: Disable notification types
    question: How do I stop receiving certain notifications?
  phrasing_ops: 6
  slug: btcpay-notifications-current-user-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Payment Requests operations
  name: BTCPay Server Payment Requests API
  phrasing_intents:
  - id: PaymentRequests_GetPaymentRequests
    intent: List a store's payment requests
    question: Which payment requests have I created in a store?
  - id: PaymentRequests_CreatePaymentRequest
    intent: Create a new payment request in a store
    question: How do I create a payment request for a customer in BTCPay?
  - id: PaymentRequests_GetPaymentRequest
    intent: Get a payment request
    question: What amount and status does a payment request have?
  - id: PaymentRequests_ArchivePaymentRequest
    intent: Archive a payment request
    question: How do I remove a payment request?
  - id: PaymentRequests_UpdatePaymentRequest
    intent: Update a payment request
    question: Can I change the amount or expiry of a payment request?
  - id: PaymentRequests_Pay
    intent: Create an invoice for a payment request
    question: How do I create an invoice for a payment request?
  phrasing_ops: 6
  slug: btcpay-payment-requests-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Payout Processors operations
  name: BTCPay Server Payout Processors API
  phrasing_intents:
  - id: PayoutProcessors_GetPayoutProcessors
    intent: List payout processors
    question: Which payout processors can I use to send payouts?
  phrasing_ops: 1
  slug: btcpay-payout-processors-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Point of Sale operations
  name: BTCPay Server Point of Sale API
  phrasing_intents:
  - id: Apps_GetPointOfSaleApp
    intent: Get a point of sale app
    question: What are the settings of a point of sale app?
  phrasing_ops: 1
  slug: btcpay-point-of-sale-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Pull payments (Management) operations
  name: BTCPay Server Pull payments (Management) API
  phrasing_intents:
  - id: PullPayments_GetPullPayments
    intent: List a store's pull payments
    question: Which recurring payout requests are set up in my store?
  - id: PullPayments_CreatePullPayment
    intent: Create a recurring payout request
    question: How do I let a customer request payouts up to a set amount?
  - id: PullPayments_ArchivePullPayment
    intent: Archive a pull payment
    question: How do I cancel a pull payment and its pending payouts?
  phrasing_ops: 3
  slug: btcpay-pull-payments-management-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Pull payments payout (Public) operations
  name: BTCPay Server Pull payments payout (Public) API
  phrasing_intents:
  - id: PullPayments_GetPayout
    intent: Get a payout from a pull payment
    question: How do I check the status of one payout on a pull payment?
  phrasing_ops: 1
  slug: btcpay-pull-payments-payout-public-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Pull payments (Public) operations
  name: BTCPay Server Pull payments (Public) API
  phrasing_intents:
  - id: PullPayments_LinkBoltcard
    intent: Link a BoltCard to a pull payment
    question: Can I pay a pull payment by tapping a BoltCard?
  - id: PullPayments_GetPullPayment
    intent: Get a pull payment
    question: What are the details of a pull payment?
  - id: PullPayments_GetPayouts
    intent: List payouts from a pull payment
    question: Which payouts have been made from a pull payment?
  - id: PullPayments_CreatePayout
    intent: Create a payout from a pull payment
    question: How do I pay out funds from a pull payment?
  - id: PullPayments_GetPayout
    intent: Get one payout from a pull payment
    question: What are the details of a specific payout from a pull payment?
  - id: PullPayments_GetPullPaymentLNURL
    intent: Get the LNURL for a pull payment
    question: Is there an LNURL for a pull payment?
  phrasing_ops: 6
  slug: btcpay-pull-payments-public-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Server Email Settings operations
  name: BTCPay Server ServerEmail API
  phrasing_intents:
  - id: ServerEmail_GetSettings
    intent: Get the server email settings
    question: What SMTP settings are configured for the server email?
  - id: ServerEmail_UpdateSettings
    intent: Update the server email settings
    question: How do I turn on server-wide email settings for stores?
  phrasing_ops: 2
  slug: btcpay-serveremail-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Store Payment Methods operations
  name: BTCPay Server Store (Payment Methods) API
  phrasing_intents:
  - id: StorePaymentMethods_GetStorePaymentMethods
    intent: List a store's payment methods
    question: Which payment methods are enabled on my store?
  - id: StorePaymentMethods_GetStorePaymentMethod
    intent: Get one payment method on a store
    question: How do I view the configuration of a single payment method on my store?
  - id: StorePaymentMethods_UpdateStorePaymentMethod
    intent: Enable or update a store payment method
    question: How do I turn a payment method on or off for my store?
  - id: StorePaymentMethods_DeleteStorePaymentMethod
    intent: Delete a payment method from a store
    question: How do I remove a payment method from my store?
  phrasing_ops: 4
  slug: btcpay-store-payment-methods-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Store Wallet (On Chain) operations
  name: BTCPay Server Store Wallet (On Chain) API
  phrasing_intents:
  - id: StoreOnChainWallets_ShowOnChainWalletOverview
    intent: Get an on-chain wallet's overview
    question: What is the balance and status of my store's on-chain wallet?
  - id: StoreOnChainWallets_ShowOnChainWalletHistogram
    intent: View a wallet's balance histogram
    question: How has my store's on-chain wallet balance changed over time?
  - id: StoreOnChainWallets_GetOnChainFeeRate
    intent: Get the on-chain fee rate for a wallet
    question: What fee rate should I use to send Bitcoin from my store wallet?
  - id: StoreOnChainWallets_GetOnChainWalletReceiveAddress
    intent: Get or generate a wallet receive address
    question: What is the current receive address for my store's on-chain wallet?
  - id: StoreOnChainWallets_UnReserveOnChainWalletReceiveAddress
    intent: Unreserve a wallet receive address
    question: How do I unreserve the last address my store wallet reserved?
  - id: StoreOnChainWallets_ShowOnChainWalletTransactions
    intent: List a wallet's on-chain transactions
    question: Which Bitcoin transactions have gone through my store wallet?
  - id: StoreOnChainWallets_CreateOnChainTransaction
    intent: Send Bitcoin from a wallet
    question: How do I send Bitcoin from my store's on-chain wallet?
  - id: StoreOnChainWallets_BroadcastOnChainTransaction
    intent: Broadcast a signed wallet transaction
    question: How do I broadcast a raw Bitcoin transaction from my store wallet?
  phrasing_ops: 20
  slug: btcpay-store-wallet-on-chain-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Store operations
  name: BTCPay Server Stores API
  phrasing_intents:
  - id: Stores_GetStores
    intent: List stores
    question: Which stores are available on my BTCPay Server?
  - id: Stores_CreateStore
    intent: Create a store
    question: How do I create a new store with a default currency and logo?
  - id: Stores_GetStore
    intent: Get a store's settings
    question: What are the settings of one store?
  - id: Stores_UpdateStore
    intent: Update a store's settings
    question: How do I change a store's default currency or payment tolerance?
  - id: Stores_DeleteStore
    intent: Delete a store
    question: How do I remove a store?
  - id: Stores_UploadStoreLogo
    intent: Upload a store logo
    question: How do I upload a logo for a store?
  - id: Stores_DeleteStoreLogo
    intent: Remove a store's logo
    question: How do I remove a store's logo?
  - id: Stores_GetStoreRoles
    intent: List a store's roles
    question: Who has access to a store and what roles do they hold?
  phrasing_ops: 8
  slug: btcpay-stores-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Store Emails operations
  name: BTCPay Server Stores (Email) API
  phrasing_intents:
  - id: Stores_GetStoreEmailSettings
    intent: Get a store's email settings
    question: What SMTP settings are configured for my store's email?
  - id: Stores_UpdateStoreEmailSettings
    intent: Update a store's email settings
    question: How do I change the SMTP server a store uses for sending emails?
  - id: Stores_SendStoreEmail
    intent: Send an email through a store's SMTP server
    question: Can I send a test email from my store's SMTP server?
  phrasing_ops: 3
  slug: btcpay-stores-email-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Stores (Payout Processors) operations
  name: BTCPay Server Stores (Payout Processors) API
  phrasing_intents:
  - id: StorePayoutProcessors_GetStorePayoutProcessors
    intent: List a store's payout processors
    question: Which payout processors are configured for my store?
  - id: StorePayoutProcessors_RemoveStorePayoutProcessor
    intent: Remove a payout processor from a payment method
    question: How do I stop a payment method from paying out automatically?
  - id: GreenfieldStoreAutomatedOnChainPayoutProcessorsController_GetStoreOnChainAutomatedPayoutProcessorsForPaymentMethod
    intent: Get a payment method's on-chain payout settings
    question: What on-chain payout settings does a payment method use?
  - id: GreenfieldStoreAutomatedOnChainPayoutProcessorsController_UpdateStoreOnChainAutomatedPayoutProcessorForPaymentMethod
    intent: Update a payment method's on-chain payout settings
    question: How do I change how often a payment method pays out on-chain?
  - id: GreenfieldStoreAutomatedLightningPayoutProcessorsController_GetStoreLightningAutomatedPayoutProcessorsForPaymentMethod
    intent: Get a payment method's Lightning payout settings
    question: What Lightning payout settings does a payment method use?
  - id: GreenfieldStoreAutomatedLightningPayoutProcessorsController_UpdateStoreLightningAutomatedPayoutProcessor
    intent: Update a Lightning automated payout processor
    question: How often does my Lightning payout processor check for approved payouts?
  - id: GreenfieldStoreAutomatedOnChainPayoutProcessorsController_GetStoreOnChainAutomatedTransferSenderFactory
    intent: Get a store's on-chain transfer payout settings
    question: What on-chain transfer payout settings does my store use?
  - id: GreenfieldStoreAutomatedOnChainPayoutProcessorsController_UpdateStoreOnChainAutomatedTransferSenderFactory
    intent: Update on-chain automated payout settings
    question: How do I change the block fee target on my store's on-chain payouts?
  phrasing_ops: 9
  slug: btcpay-stores-payout-processors-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Store pull payment payout operations
  name: BTCPay Server Stores (Payouts) API
  phrasing_intents:
  - id: Payouts_CreatePayoutThroughStore
    intent: Create a payout for a store
    question: How do I pay out funds from a store?
  - id: PullPayments_GetStorePayouts
    intent: List a store's payouts
    question: Which payouts have been made from my store?
  - id: GetStorePayout
    intent: Get a payout
    question: What is the status of a particular payout?
  - id: PullPayments_ApprovePayout
    intent: Approve a pending payout
    question: How do I approve a payout that is waiting for approval?
  - id: PullPayments_CancelPayout
    intent: Cancel a payout
    question: How do I cancel a payout that hasn't been paid out yet?
  - id: PullPayments_MarkPayoutPaid
    intent: Confirm a payout as paid
    question: How do I mark a pull payment payout as paid in BTCPay?
  - id: PullPayments_MarkPayout
    intent: Set a payout's state
    question: How do I set a payout's state to completed or cancelled?
  phrasing_ops: 7
  slug: btcpay-stores-payouts-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Stores rate information and configuration
  name: BTCPay Server Stores (Rates) API
  phrasing_intents:
  - id: Stores_GetStoreRates
    intent: Get a store's exchange rates
    question: What exchange rates does my store use for a given currency pair?
  - id: Stores_GetStoreRateConfiguration
    intent: View a store's rate settings
    question: Which rate source does my store use for a currency pair?
  - id: Stores_UpdateStoreRateConfiguration
    intent: Update a store's rate settings
    question: How do I set a spread on my store's exchange rates?
  - id: Stores_PreviewStoreRateConfiguration
    intent: Preview a store's rate configuration
    question: Before setting a store's exchange rate source, can I preview how it will be applied?
  phrasing_ops: 4
  slug: btcpay-stores-rates-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Store Users operations
  name: BTCPay Server Stores (Users) API
  phrasing_intents:
  - id: Stores_GetStoreUsers
    intent: List users of a store
    question: Who are the users of my store?
  - id: Stores_AddStoreUser
    intent: Invite or add a store user
    question: How do I invite a new employee to my store?
  - id: Stores_UpdateStoreUserByRequest
    intent: Change an existing store user's role
    question: How do I promote an existing employee to manager?
  - id: Stores_GetStoreInvitations
    intent: List pending and expired store invitations
    question: Which store invitations are still pending?
  - id: Stores_GetStoreInvitation
    intent: Get a store invitation by token
    question: What does a pending store invitation contain?
  - id: Stores_AcceptStoreInvitation
    intent: Accept a store invitation
    question: How do I accept a store invitation I received?
  - id: Stores_DeclineStoreInvitation
    intent: Decline a store invitation
    question: How do I turn down a store invitation?
  - id: Stores_UpdateStoreUser
    intent: Change an existing store user's role by ID or email
    question: How do I change an existing user's role by their email?
  phrasing_ops: 11
  slug: btcpay-stores-users-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Subscription operations
  name: BTCPay Server Subscriptions API
  phrasing_intents:
  - id: GetOffering
    intent: Get a subscription offering
    question: What features and price does a particular subscription offering have?
  - id: UpdateOffering
    intent: Update a subscription offering
    question: Can I rename a subscription offering or change its features?
  - id: GetOfferings
    intent: List subscription offerings
    question: Which subscription offerings exist in my store?
  - id: CreateOffering
    intent: Create a subscription offering
    question: How do I create a new subscription offering for my store?
  - id: CreateOfferingPlan
    intent: Create a subscription plan
    question: How do I add a monthly or yearly plan to an offering?
  - id: GetOfferingPlan
    intent: Get a subscription plan
    question: What price and billing interval does a specific plan have?
  - id: UpdateOfferingPlan
    intent: Update a subscription plan
    question: Can I change the price or billing interval of an existing plan?
  - id: GetSubscriber
    intent: Get a subscription subscriber
    question: What plan is a particular customer subscribed to?
  phrasing_ops: 19
  slug: btcpay-subscriptions-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: User operations
  name: BTCPay Server Users API
  phrasing_intents:
  - id: Users_GetCurrentUser
    intent: Get my own user profile
    question: What email and name are on my own user profile?
  - id: Users_UpdateCurrentUser
    intent: Update my own user profile
    question: How do I change my own email address?
  - id: Users_DeleteCurrentUser
    intent: Delete my own user profile
    question: Can I delete my own user account?
  - id: Users_UploadCurrentUserProfilePicture
    intent: Upload a profile picture for myself
    question: How do I upload a profile picture for my own account?
  - id: Users_DeleteCurrentUserProfilePicture
    intent: Remove my own profile picture
    question: How do I clear my own profile picture?
  - id: Users_GetUsers
    intent: List all users
    question: Who are all the users on this server?
  - id: Users_CreateUser
    intent: Create a new user
    question: How do I add a new user to the server?
  - id: Users_GetUser
    intent: Get a user by ID or email
    question: What are the details of a specific user?
  phrasing_ops: 11
  slug: btcpay-users-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Webhook operations
  name: BTCPay Server Webhooks API
  phrasing_intents:
  - id: Webhooks_GetWebhooks
    intent: List a store's webhooks
    question: Which webhooks are configured for my store?
  - id: Webhooks_CreateWebhook
    intent: Create a webhook for a store
    question: How do I get notified by email when a customer pays?
  - id: Webhooks_GetWebhook
    intent: Get a webhook
    question: What URL and events does a particular webhook use?
  - id: Webhooks_UpdateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: Webhooks_DeleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: Webhooks_GetWebhookDeliveries
    intent: List a webhook's latest deliveries
    question: Did my webhook endpoint receive the latest payments?
  - id: Webhooks_GetWebhookDelivery
    intent: Get a webhook delivery
    question: Was a specific webhook delivery successful?
  - id: Webhooks_GetWebhookDeliveryRequests
    intent: Get a webhook delivery's request body
    question: What JSON body did my endpoint receive for a webhook delivery?
  phrasing_ops: 9
  slug: btcpay-webhooks-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Store report operations
  name: BTCPay Server Reports API
  phrasing_intents:
  - id: Reports_GetStoreReports
    intent: List a store's available reports
    question: Which reports can I run on my store?
  - id: Reports_RunStoreReport
    intent: Run a store report over a date range
    question: How do I run a report on my store for a date range?
  phrasing_ops: 2
  slug: btcpay-reports-api
- baseURL: https://{btcpay-host}/api/v1
  baseurl_source: declared
  description: Server Info operations
  name: BTCPay Server Server Info API
  phrasing_intents:
  - id: ServerInfo_GetServerInfo
    intent: Get server info and sync status
    question: How far behind is my server on syncing with the blockchain?
  - id: Server_GetStoreRoles
    intent: List roles available at the server scope
    question: Which roles can I assign to users at the server level?
  phrasing_ops: 2
  slug: btcpay-server-info-api
artifact_total: 70
collections:
- collection_type: open
  name: BTCPay Greenfield API Keys API
  slug: open-btcpay-api-keys-api
- collection_type: open
  name: BTCPay Greenfield API Keys Apps API
  slug: open-btcpay-apps-api
- collection_type: open
  name: BTCPay Greenfield API Keys Authorization API
  slug: open-btcpay-authorization-api
- collection_type: open
  name: BTCPay Greenfield API Keys Crowdfund API
  slug: open-btcpay-crowdfund-api
- collection_type: open
  name: BTCPay Greenfield API Keys Files API
  slug: open-btcpay-files-api
- collection_type: open
  name: BTCPay Greenfield API Keys Health API
  slug: open-btcpay-health-api
- collection_type: open
  name: BTCPay Greenfield API Keys Invoices API
  slug: open-btcpay-invoices-api
- collection_type: open
  name: BTCPay Greenfield API Keys Lightning address API
  slug: open-btcpay-lightning-address-api
- collection_type: open
  name: BTCPay Greenfield API Keys Lightning (Internal Node) API
  slug: open-btcpay-lightning-internal-node-api
- collection_type: open
  name: BTCPay Greenfield API Keys Lightning (Store) API
  slug: open-btcpay-lightning-store-api
- collection_type: open
  name: BTCPay Greenfield API Keys Miscelleneous API
  slug: open-btcpay-miscelleneous-api
- collection_type: open
  name: BTCPay Greenfield API Keys Notifications (Current User) API
  slug: open-btcpay-notifications-current-user-api
- collection_type: open
  name: BTCPay Greenfield API Keys Payment Requests API
  slug: open-btcpay-payment-requests-api
- collection_type: open
  name: BTCPay Greenfield API Keys Payout Processors API
  slug: open-btcpay-payout-processors-api
- collection_type: open
  name: BTCPay Greenfield API Keys Point of Sale API
  slug: open-btcpay-point-of-sale-api
- collection_type: open
  name: BTCPay Greenfield API Keys Pull payments (Management) API
  slug: open-btcpay-pull-payments-management-api
- collection_type: open
  name: BTCPay Greenfield API Keys Pull payments payout (Public) API
  slug: open-btcpay-pull-payments-payout-public-api
- collection_type: open
  name: BTCPay Greenfield API Keys Pull payments (Public) API
  slug: open-btcpay-pull-payments-public-api
- collection_type: open
  name: BTCPay Greenfield API Keys ServerEmail API
  slug: open-btcpay-serveremail-api
- collection_type: open
  name: BTCPay Greenfield API Keys ServerInfo API
  slug: open-btcpay-serverinfo-api
- collection_type: open
  name: BTCPay Greenfield API Keys Store (Payment Methods) API
  slug: open-btcpay-store-payment-methods-api
- collection_type: open
  name: BTCPay Greenfield API Keys Store Wallet (On Chain) API
  slug: open-btcpay-store-wallet-on-chain-api
- collection_type: open
  name: BTCPay Greenfield API Keys Stores API
  slug: open-btcpay-stores-api
- collection_type: open
  name: BTCPay Greenfield API Keys Stores (Email) API
  slug: open-btcpay-stores-email-api
- collection_type: open
  name: BTCPay Greenfield API Keys Stores (Payout Processors) API
  slug: open-btcpay-stores-payout-processors-api
- collection_type: open
  name: BTCPay Greenfield API Keys Stores (Payouts) API
  slug: open-btcpay-stores-payouts-api
- collection_type: open
  name: BTCPay Greenfield API Keys Stores (Rates) API
  slug: open-btcpay-stores-rates-api
- collection_type: open
  name: BTCPay Greenfield API Keys Stores (Users) API
  slug: open-btcpay-stores-users-api
- collection_type: open
  name: BTCPay Greenfield API Keys Subscriptions API
  slug: open-btcpay-subscriptions-api
- collection_type: open
  name: BTCPay Greenfield API Keys Users API
  slug: open-btcpay-users-api
- collection_type: open
  name: BTCPay Greenfield API Keys Webhooks API
  slug: open-btcpay-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/btcpay/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/btcpay/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/btcpay/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: other
  href: https://artifacts.apis.io/btcpay/capabilities/btcpay-capability-edges.yml
  title: BTCPay Server Business Capability Map
  type: CapabilityMap
  url: capabilities/btcpay-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/btcpayserver/btcpayserver/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/btcpayserver/btcpayserver/blob/master/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/btcpay/agentic-access/btcpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/btcpay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/btcpay/security/btcpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/btcpay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/btcpay/authentication/btcpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/btcpay-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://btcpayserver.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.btcpayserver.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/btcpayserver
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/btcpayserver/btcpayserver
- group: company
  title: ''
  type: Blog
  url: https://blog.btcpayserver.org
- group: other
  title: ''
  type: Mattermost
  url: https://chat.btcpayserver.org/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/btcpayserver
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/BTCPayServer
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/btcpayserver/btcpayserver/releases
- group: operate
  title: ''
  type: StatusPage
  url: https://status.btcpayserver.org
- group: operate
  title: ''
  type: Support
  url: https://docs.btcpayserver.org/Support/
- group: commercial
  title: ''
  type: License
  url: https://github.com/btcpayserver/btcpayserver/blob/master/LICENSE
- group: other
  title: ''
  type: Contributing
  url: https://github.com/btcpayserver/btcpayserver/blob/master/CONTRIBUTING.md
- group: build
  title: ''
  type: Integrations
  url: https://docs.btcpayserver.org/Integrations/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://btcpayserver.org/privacy-policy/
created: '2026-06-13'
description: BTCPay Server is a self-hosted, open-source Bitcoin and cryptocurrency payment processor with a comprehensive REST API (Greenfield API v1) for managing stores, invoices, wallets, Lightning Network nodes, payment requests, pull payments, webhooks, users, and server configuration. It operates with zero fees, no third-party dependency, and is released under the MIT license.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://btcpayserver.org/images/btcpay-logo.svg
layout: provider
modified: '2026-06-13'
name: BTCPay Server
nav: Providers
network: true
overview: 'BTCPay Server publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including API Keys API, Apps API, Authorization API, and 29 more. Tagged areas include Bitcoin, Cryptocurrency, Payments, Lightning Network, and Open Source.


  The BTCPay Server catalog on APIs.io includes 1 Spectral governance ruleset.


  BTCPay Server''s developer surface includes authentication, documentation, engineering blog, YouTube channel, changelog, support, and 18 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 3
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: BTCPay Server API Rules
  rule_count: 68
  severity_counts:
    error: 47
    hint: 0
    info: 6
    warn: 15
  slug: btcpay-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 19.5
      score: 15.4
      weight: 0.15
    - against: base
      contribution: 2.31
      facet: open_source
      score: 60.0
      weight: 0.1
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 36.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.15
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.0
    catalog_earned_first_party: 0.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 63.9
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 60.0
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 32
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/btcpay/btcpay-2026-06-20T173732.png
security:
- kind: authentication
  name: BTCPay Server Authentication
  slug: btcpay-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: BTCPay Server Domain Security
  slug: btcpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: btcpay
tags:
- Bitcoin
- Cryptocurrency
- Payments
- Lightning Network
- Open Source
- Self-Hosted
website: https://btcpayserver.org
---
