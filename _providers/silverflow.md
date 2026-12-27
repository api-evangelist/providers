---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: 3DS Authentication Endpoints
  name: Silverflow 3DS Authentication API
  phrasing_intents:
  - id: create3dsAuthentication
    intent: Start a 3D Secure authentication
    question: How do I start a 3D Secure authentication for a card?
  - id: get3dsAuthentications
    intent: List 3D Secure authentication attempts
    question: Which 3D Secure authentication attempts have been recorded?
  - id: create3riAuthentication
    intent: Authenticate a transaction without the cardholder
    question: How do I authenticate a transaction without the cardholder being present?
  - id: get3dsAuthentication
    intent: Get a 3D Secure authentication
    question: What is the result of a specific 3D Secure authentication?
  - id: 3dsCardRanges
    intent: Check 3D Secure support for a card
    question: Which 3D Secure versions and features does a card number support?
  phrasing_ops: 5
  slug: silverflow-3ds-authentication-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Agents API
  phrasing_intents:
  - id: getAgent
    intent: Get an agent's details
    question: What is the status of an agent?
  - id: updateAgent
    intent: Update an agent's details
    question: How do I change an agent's description?
  - id: activateAgent
    intent: Activate an agent
    question: How do I turn on an agent?
  - id: createAgentBearerToken
    intent: Create a bearer token for an agent
    question: How do I generate a bearer token for an agent?
  phrasing_ops: 4
  slug: silverflow-agents-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow AMMF Submission Events API
  slug: silverflow-ammf-submission-events-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow API Keys API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key with specific permissions?
  - id: getApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: getApiKey
    intent: Get an API key
    question: What permissions and IP ranges does a specific API key have?
  - id: updateApiKey
    intent: Update an API key
    question: Can I change the permissions on an existing API key?
  - id: deleteApiKey
    intent: Delete an API key
    question: How long does it take for an API key to stop working after I delete it?
  phrasing_ops: 5
  slug: silverflow-api-keys-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The BEP Authentication API from Silverflow — 3 operation(s) for bep authentication.
  name: Silverflow BEP Authentication API
  phrasing_intents:
  - id: getCompleteBep
    intent: Get a BEP authentication
    question: Is a BEP authentication already authenticated so I can create charges?
  - id: bep
    intent: Start a Bancontact payment
    question: How do I start a Bancontact payment from my app?
  - id: finalizeBep
    intent: Finalize a Bancontact payment
    question: How do I confirm a customer's Bancontact payment approval?
  phrasing_ops: 3
  slug: silverflow-bep-authentication-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Bins API
  phrasing_intents:
  - id: getBins
    intent: List agent bins
    question: Which agent bins exist in my Silverflow account?
  - id: getBin
    intent: Get an agent bin
    question: What is configured on a particular agent bin?
  - id: getBinConfigurations
    intent: List an agent bin's configurations
    question: Which configurations apply to a given agent bin?
  phrasing_ops: 3
  slug: silverflow-bins-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Provides information from the card networks about Card Ranges.
  name: Silverflow Card Info API
  phrasing_intents:
  - id: postCardInfo
    intent: Look up card network info for a card number
    question: Can I get issuer and brand details for a card number from the card networks?
  - id: getCardInfo
    intent: Get card info for a card network
    question: What card ranges and details does a card network provide?
  phrasing_ops: 2
  slug: silverflow-card-info-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: 'ATM card management actions: PIN change, PIN unblock, balance inquiry and PIN change reversal.'
  name: Silverflow Card Management API
  phrasing_intents:
  - id: CreatePinUnblock
    intent: Unblock a card's PIN
    question: How do I unblock a card's PIN after the user entered it wrong too many times?
  phrasing_ops: 1
  slug: silverflow-card-management-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Card Network Reports API from Silverflow — 2 operation(s) for card network reports.
  name: Silverflow Card Network Reports API
  phrasing_intents:
  - id: createAmmfReport
    intent: Schedule an AMMF report
    question: How do I schedule an AMMF report for a card scheme?
  - id: createQuarterlySchemeReport
    intent: Schedule a quarterly scheme report
    question: How do I schedule a quarterly scheme report for an acquirer?
  phrasing_ops: 2
  slug: silverflow-card-network-reports-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Perform different actions on existing charges.
  name: Silverflow Charge Actions API
  phrasing_intents:
  - id: cancel
    intent: Cancel a charge's clearing
    question: How do I stop a charge from clearing?
  - id: refund
    intent: Refund a charge
    question: How do I refund a customer's charge?
  - id: offlineRefund
    intent: Refund an authorized charge without issuer authorization
    question: How do I refund a charge after the cardholder is gone?
  - id: reverse
    intent: Reverse a charge's authorization
    question: How do I reverse a charge's authorization?
  - id: increment
    intent: Increase a charge's authorized amount
    question: How do I increase the amount a card is authorized for?
  - id: triggerManualClearing
    intent: Clear a charge manually
    question: How do I clear a charge manually?
  - id: getAction
    intent: Get an action performed on a charge
    question: What happened to a particular charge action?
  - id: getActions
    intent: List actions performed on a charge
    question: What actions have been taken on a charge?
  phrasing_ops: 8
  slug: silverflow-charge-actions-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Charges Events API
  slug: silverflow-charges-events-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Charges Reports API from Silverflow — 1 operation(s) for charges reports.
  name: Silverflow Charges Reports API
  phrasing_intents:
  - id: createChargesReport
    intent: Schedule a charges report
    question: How do I schedule a report of my charges?
  phrasing_ops: 1
  slug: silverflow-charges-reports-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Clearing Events API
  slug: silverflow-clearing-events-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Create different types of charges.
  name: Silverflow Create Charges API
  phrasing_intents:
  - id: createCharge
    intent: Charge a card directly
    question: How do I charge a cardholder's card for a purchase?
  - id: createChargeBep
    intent: Create a charge on an existing BEP
    question: How do I pay a customer who already completed a BEP authentication?
  - id: createChargeFunding
    intent: Charge a card to fund a payout
    question: How do I charge a card to fund a payout to a recipient?
  - id: createChargePayout
    intent: Create a payout charge
    question: How do I create a payout charge for a recipient?
  - id: createChargePos
    intent: Charge a card at a point-of-sale terminal
    question: How do I charge a card swiped or dipped at a POS terminal?
  - id: createChargeAtm
    intent: Withdraw cash from an ATM
    question: How do I charge a card for an ATM withdrawal?
  phrasing_ops: 6
  slug: silverflow-create-charges-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Create a POS charge.
  name: Silverflow Create POS Charges API
  phrasing_intents:
  - id: createPosCharge
    intent: Create a point-of-sale charge
    question: How do I create a card-present charge at a POS terminal?
  phrasing_ops: 1
  slug: silverflow-create-pos-charges-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Create different types of recurring charges.
  name: Silverflow Create Recurring API
  phrasing_intents:
  - id: createChargeMitFromInitialCharge
    intent: Create a follow-on charge from an initial charge
    question: Can I create a follow-on charge from an initial charge without resubmitting the card?
  - id: createChargeMit
    intent: Charge a card stored by the merchant
    question: Can I charge a card that my own system stores, not Silverflow?
  - id: createChargeMitFunding
    intent: Fund a recipient from a stored card
    question: Can I fund a recipient from a card my system holds?
  - id: createChargeWip
    intent: Create a Bancontact Wallet Initiated Payment charge
    question: Can I create a Bancontact Wallet Initiated Payment charge for recurring payments?
  phrasing_ops: 4
  slug: silverflow-create-recurring-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Currency Conversion Rates API from Silverflow — 1 operation(s) for currency conversion rates.
  name: Silverflow Currency Conversion Rates API
  phrasing_intents:
  - id: getCurrencyRates
    intent: Get currency conversion rates for a date
    question: What is the card network's conversion rate for a given date?
  phrasing_ops: 1
  slug: silverflow-currency-conversion-rates-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Dispute Reports API from Silverflow — 1 operation(s) for dispute reports.
  name: Silverflow Dispute Reports API
  phrasing_intents:
  - id: createDisputeHistoryEventsReport
    intent: Schedule a dispute history events report
    question: How do I get a report of dispute history events?
  phrasing_ops: 1
  slug: silverflow-dispute-reports-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Disputes API from Silverflow — 9 operation(s) for disputes.
  name: Silverflow Disputes API
  phrasing_intents:
  - id: getDisputes
    intent: List chargeback disputes
    question: Which chargeback disputes are open against my merchant?
  - id: getDispute
    intent: Get a chargeback dispute
    question: What are the details of one chargeback dispute?
  - id: getDisputeDocumentsMetadata
    intent: List documents attached to a dispute
    question: Which evidence documents have been uploaded for a dispute?
  - id: addDisputeDocumentsMetadata
    intent: Upload a document to a dispute
    question: How do I upload a receipt to defend a chargeback?
  - id: acceptDispute
    intent: Accept a chargeback
    question: How do I accept liability for a chargeback?
  - id: submitEvidence
    intent: Submit evidence to defend a dispute
    question: What evidence do I need to submit to defend a chargeback?
  - id: rejectEvidence
    intent: Reject submitted evidence
    question: How do I reject evidence so the acquirer can resubmit?
  - id: defendDispute
    intent: Defend a chargeback with submitted evidence
    question: How do I publish my evidence and defend a chargeback?
  phrasing_ops: 10
  slug: silverflow-disputes-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Disputes Events API
  slug: silverflow-disputes-events-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Distribution Events API
  slug: silverflow-distribution-events-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Distributions API from Silverflow — 2 operation(s) for distributions.
  name: Silverflow Distributions API
  phrasing_intents:
  - id: createDistribution
    intent: Create a report distribution
    question: How do I email a completed report to a list of recipients?
  - id: listDistributions
    intent: List report distribution objects
    question: Which report distributions are set up for my reports?
  - id: getDistribution
    intent: Get a report distribution
    question: Who are the recipients of a specific report distribution?
  - id: updateDistribution
    intent: Update a report distribution
    question: Can I change the recipients of an existing distribution?
  - id: archiveDistribution
    intent: Archive a report distribution
    question: How do I stop a distribution from being used by its report?
  phrasing_ops: 5
  slug: silverflow-distributions-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: A Document is a file with associated metadata that can be uploaded and downloaded. Documents have to be attached to a business entity, for example `Dispute Documents`. The Document upload process star
  name: Silverflow Documents API
  phrasing_intents:
  - id: getDocument
    intent: Get a document's metadata
    question: What are the metadata details of a document?
  - id: archiveDocument
    intent: Archive a document
    question: How do I archive a document?
  - id: downloadDocumentFile
    intent: Download a document's file
    question: How do I download the file behind a document?
  - id: uploadDocumentFile
    intent: Upload a document's file
    question: How do I upload the file for a document?
  phrasing_ops: 4
  slug: silverflow-documents-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Enrollments API
  phrasing_intents:
  - id: getAllEnrollments
    intent: List enrolled merchants
    question: Which merchants have I enrolled?
  - id: createEnrollment
    intent: Enroll a merchant
    question: How do I enroll a merchant?
  - id: getEnrollmentByKey
    intent: Get an enrollment
    question: What is the status of an enrollment?
  - id: deleteEnrollment
    intent: Archive an enrollment
    question: How do I archive an enrollment?
  - id: updateEnrollment
    intent: Update an enrollment
    question: Can I change the MCC of an enrolled merchant?
  phrasing_ops: 5
  slug: silverflow-enrollments-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Event Subscriptions API
  phrasing_intents:
  - id: getEventSubscriptions
    intent: List event subscriptions
    question: Which event subscriptions exist for my agent?
  - id: createEventSubscription
    intent: Subscribe a URL to an event source
    question: How do I get events from a source sent to my own URL?
  - id: getSubscription
    intent: Get an event subscription
    question: What URL and event source does a given event subscription use?
  - id: deleteEventSubscription
    intent: Archive an event subscription
    question: How do I stop events going to a URL?
  - id: updateEventSubscription
    intent: Change an event subscription's URL
    question: Can I point an existing event subscription at a new URL?
  phrasing_ops: 5
  slug: silverflow-event-subscriptions-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Fees API from Silverflow — 2 operation(s) for fees.
  name: Silverflow Fees API
  phrasing_intents:
  - id: estimateInterchangeFee
    intent: Estimate interchange fee for a transaction
    question: How much interchange fee will a card transaction cost?
  - id: getSchemeFeeEstimation
    intent: Estimate scheme fees for a transaction
    question: What scheme fees apply to a card transaction?
  phrasing_ops: 2
  slug: silverflow-fees-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Subscribe to raw files from the card networks.
  name: Silverflow File Subscriptions API
  phrasing_intents:
  - id: ListFileSubscriptions
    intent: List file subscriptions
    question: Which file subscriptions has my agent set up?
  - id: CreateFileSubscription
    intent: Subscribe to file types
    question: How do I get my agent to receive card network files?
  - id: PutFileSubscription
    intent: Update a file subscription
    question: Can I change the file types on an existing subscription?
  - id: DeleteFileSubscription
    intent: Delete a file subscription
    question: How do I stop my agent from receiving files?
  phrasing_ops: 4
  slug: silverflow-file-subscriptions-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Fraud Notification Events API
  slug: silverflow-fraud-notification-events-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Fraud Notifications are created by the schemes when a fraudulent transaction is reported to them. The Fraud Notification endpoints, allow to obtain more information about a Fraud Notification, includi
  name: Silverflow Fraud Notifications API
  phrasing_intents:
  - id: getFraudNotification
    intent: Get one fraud notification
    question: How do I look up a single fraud notification by its key?
  - id: getFraudNotifications
    intent: List fraud notifications
    question: Which transactions were flagged as fraud recently?
  phrasing_ops: 2
  slug: silverflow-fraud-notifications-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Fraud Notifications Reports API from Silverflow — 1 operation(s) for fraud notifications reports.
  name: Silverflow Fraud Notifications Reports API
  phrasing_intents:
  - id: createFraudNotificationsReport
    intent: Schedule a fraud notifications report
    question: How do I get a report of fraud notifications?
  phrasing_ops: 1
  slug: silverflow-fraud-notifications-reports-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Merchant Acceptors API
  phrasing_intents:
  - id: createAcceptor
    intent: Create a merchant acceptor
    question: How do I onboard a new merchant acceptor?
  - id: getMerchantAcceptors
    intent: List acceptors for a merchant
    question: Which merchant acceptors belong to a particular merchant?
  - id: getAcceptors
    intent: List all merchant acceptors
    question: What acceptors does my agent have access to?
  - id: getAcceptor
    intent: Get a merchant acceptor
    question: What details are stored on one acceptor?
  - id: updateAcceptor
    intent: Update a merchant acceptor
    question: Can I change an acceptor's webshop URL or MCC?
  - id: deleteAcceptorVersion
    intent: Archive a merchant acceptor
    question: How do I stop a merchant acceptor from taking new charges?
  - id: getAcceptorVersion
    intent: Get an acceptor version
    question: What did an acceptor look like in a past version?
  - id: activateAcceptor
    intent: Activate an acceptor's draft
    question: How do I publish the changes in an acceptor's draft?
  phrasing_ops: 9
  slug: silverflow-merchant-acceptors-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Merchants API
  phrasing_intents:
  - id: getMerchants
    intent: List merchants
    question: Which merchants have I set up as an agent?
  - id: createMerchant
    intent: Create a merchant
    question: How do I onboard a new merchant?
  - id: getMerchant
    intent: Get a merchant
    question: What are the details of a specific merchant?
  - id: updateMerchant
    intent: Update a merchant
    question: How do I change a merchant's website or email?
  - id: deleteMerchant
    intent: Archive a merchant
    question: How do I archive a merchant I no longer work with?
  phrasing_ops: 5
  slug: silverflow-merchants-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Network Funds Transfers API from Silverflow — 2 operation(s) for network funds transfers.
  name: Silverflow Network Funds Transfers API
  phrasing_intents:
  - id: getNetworkFundsTransfers
    intent: List network funds transfers for a date
    question: Which funds transfers are expected between the card network and acquirer on a given date?
  - id: getNetworkFundsTransferByNetworkFundsTransferKey
    intent: Get a network funds transfer
    question: What are the details of one network funds transfer?
  phrasing_ops: 2
  slug: silverflow-network-funds-transfers-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Network Tokenization
  name: Silverflow Network Tokenization API
  phrasing_intents:
  - id: createNetworkToken
    intent: Create a network token
    question: How do I create a network token from card data?
  - id: listNetworkTokens
    intent: List stored network tokens
    question: Which stored network tokens does my agent have?
  - id: getNetworkToken
    intent: Get a network token
    question: What is the status of a stored network token?
  - id: archiveNetworkToken
    intent: Archive a network token
    question: How do I make a network token unusable?
  - id: getNetworkTokenData
    intent: Get a network token's contents
    question: What does the network token data contain?
  - id: createNetworkTokenCryptogram
    intent: Create a network token cryptogram
    question: How do I get a DSRP or TAVV cryptogram for a network token?
  phrasing_ops: 6
  slug: silverflow-network-tokenization-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Network Tokens Events API
  slug: silverflow-network-tokens-events-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Perform different actions on a previously created charge.
  name: Silverflow POS Charge Actions API
  phrasing_intents:
  - id: cancelPosCharge
    intent: Cancel a point-of-sale charge
    question: How do I reverse a card authorization at the register?
  - id: refundPosCharge
    intent: Refund a point-of-sale charge
    question: How do I refund a card payment taken at the register?
  phrasing_ops: 2
  slug: silverflow-pos-charge-actions-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Processor Tokenization
  name: Silverflow Processor Tokenization API
  phrasing_intents:
  - id: createProcessorToken
    intent: Tokenize a card into a processor token
    question: How do I turn a card number into a processor token?
  - id: getProcessorTokens
    intent: List stored processor tokens
    question: Which stored processor tokens does my agent have?
  - id: getProcessorToken
    intent: Get a stored processor token
    question: What is stored on a processor token?
  - id: archiveProcessorToken
    intent: Archive a processor token
    question: How do I retire a processor token I no longer need?
  - id: getProcessorTokenCardData
    intent: Decrypt a processor token's card data
    question: How do I decrypt the original card data behind a processor token?
  phrasing_ops: 5
  slug: silverflow-processor-tokenization-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Processor Tokens Events API
  slug: silverflow-processor-tokens-events-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Reconciliation Details API from Silverflow — 3 operation(s) for reconciliation details.
  name: Silverflow Reconciliation Details API
  phrasing_intents:
  - id: getReconciliationDetails
    intent: List reconciliation records for a date range
    question: How do I pull all reconciliation records for a given time range?
  - id: getReconciliationDetailsFundsTransferDate
    intent: List reconciliation records for a funds transfer date
    question: Which reconciliation records were settled on a particular funds transfer date?
  - id: listReconciliationDetailsByNetworkFundsTransferKey
    intent: List reconciliation records for a network funds transfer key
    question: How do I find the reconciliation records tied to a specific network funds transfer key?
  phrasing_ops: 3
  slug: silverflow-reconciliation-details-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Reconciliation Events API
  slug: silverflow-reconciliation-events-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Reconciliation Reports API from Silverflow — 2 operation(s) for reconciliation reports.
  name: Silverflow Reconciliation Reports API
  phrasing_intents:
  - id: reconciliationDetails
    intent: Schedule a reconciliation details report
    question: How do I generate a report of reconciliation detail records?
  - id: createNetworkFundsTransfersReport
    intent: Schedule a network funds transfers report
    question: How do I generate a report of network funds transfers?
  phrasing_ops: 2
  slug: silverflow-reconciliation-reports-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Report Events API from Silverflow — 0 operation(s) for report events.
  name: Silverflow Report Events API
  slug: silverflow-report-events-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Report Scheduling API from Silverflow — 2 operation(s) for report scheduling.
  name: Silverflow Report Scheduling API
  phrasing_intents:
  - id: createReportSchedule
    intent: Create a report schedule
    question: How do I schedule a report to run automatically?
  - id: listReportSchedules
    intent: List report schedules
    question: Which report schedules are set up to generate reports?
  - id: getReportSchedule
    intent: Get a report schedule
    question: What trigger and distribution does a report schedule use?
  - id: archiveReportSchedule
    intent: Archive a report schedule
    question: How do I stop a report schedule from generating more reports?
  - id: updateReportSchedule
    intent: Update a report schedule
    question: Can I change the trigger of an existing report schedule?
  phrasing_ops: 5
  slug: silverflow-report-scheduling-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Retrieve a single or multiple charges.
  name: Silverflow Retrieve Charges API
  phrasing_intents:
  - id: getCharge
    intent: Get a charge by key
    question: How do I look up one charge when I know its charge key?
  - id: getCharges
    intent: List charges
    question: Can I list all my charges?
  phrasing_ops: 2
  slug: silverflow-retrieve-charges-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Retrieve charges for given merchant and with additonal filters.
  name: Silverflow Retrieve POS Charges API
  phrasing_intents:
  - id: listPosCharges
    intent: List point-of-sale charges
    question: How do I see the charge history from a merchant's terminals?
  phrasing_ops: 1
  slug: silverflow-retrieve-pos-charges-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Retrieve Reports API from Silverflow — 3 operation(s) for retrieve reports.
  name: Silverflow Retrieve Reports API
  phrasing_intents:
  - id: listReport
    intent: List reports
    question: Which reports have been created in a date range?
  - id: getReport
    intent: Get a report
    question: How do I fetch a report by its key?
  - id: getReportFile
    intent: Download a report file
    question: How do I download a report as a file?
  phrasing_ops: 3
  slug: silverflow-retrieve-reports-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Scheme Fee Reports API from Silverflow — 1 operation(s) for scheme fee reports.
  name: Silverflow Scheme Fee Reports API
  phrasing_intents:
  - id: schemeFeeDetails
    intent: Request a scheme fee details report
    question: Can I get a report of scheme fee details for a date range?
  phrasing_ops: 1
  slug: silverflow-scheme-fee-reports-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: ''
  name: Silverflow Screenings API
  phrasing_intents:
  - id: postScreening
    intent: Submit a merchant screening request
    question: How do I submit a merchant for a card scheme screening?
  - id: listScreenings
    intent: List screening requests
    question: Which merchant screening requests has my agent submitted?
  - id: getScreening
    intent: Retrieve a single screening
    question: Can I look up one screening by its key?
  - id: listScreeningResults
    intent: List the results of a screening
    question: What were the outcomes of a screening I submitted?
  phrasing_ops: 4
  slug: silverflow-screenings-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: The Settlement Reports API from Silverflow — 1 operation(s) for settlement reports.
  name: Silverflow Settlement Reports API
  phrasing_intents:
  - id: createSettlementDetailsReport
    intent: Schedule a settlement details report
    question: How do I get a detailed report of settlement amounts?
  phrasing_ops: 1
  slug: silverflow-settlement-reports-api
- baseURL: https://eu-west-1.api.silverflow.com/v1
  baseurl_source: declared
  description: Transaction Risk Assessment
  name: Silverflow Transaction Risk Assessment API
  phrasing_intents:
  - id: performRiskAssessment
    intent: Assess a card transaction for fraud risk
    question: Can I check a card transaction for fraud risk before the customer pays?
  phrasing_ops: 1
  slug: silverflow-transaction-risk-assessment-api
artifact_total: 62
asyncapis:
- description: ''
  name: Silverflow Events Webhooks
  slug: silverflow-events-webhooks
common:
- group: other
  href: https://artifacts.apis.io/silverflow/capabilities/silverflow-capability-edges.yml
  title: Silverflow Business Capability Map
  type: CapabilityMap
  url: capabilities/silverflow-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/silverflow/security/silverflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silverflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.silverflow.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.silverflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.silverflow.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.silverflow.com/apidocs/latest/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.silverflow.com/guides/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.silverflow.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.silverflow.com/contact
- group: start
  title: ''
  type: Login
  url: https://portal.silverflow.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.silverflow.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.silverflow.com/
- group: operate
  href: https://artifacts.apis.io/silverflow/lifecycle/silverflow-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/silverflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/silverflow/lifecycle/silverflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/silverflow-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/silverflow/changelog/silverflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/silverflow-changelog.yml
- group: agent
  href: https://artifacts.apis.io/silverflow/llms/silverflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silverflow-llms.txt
- group: auth
  href: https://artifacts.apis.io/silverflow/well-known/silverflow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/silverflow-security.txt
- group: auth
  href: https://artifacts.apis.io/silverflow/security/silverflow-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/silverflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/silverflow/security/silverflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/silverflow-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/silverflow/well-known/silverflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/silverflow-well-known.yml
- group: design
  href: https://artifacts.apis.io/silverflow/conformance/silverflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/silverflow-conformance.yml
- group: design
  href: https://artifacts.apis.io/silverflow/asyncapi/silverflow-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/silverflow-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/silverflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/silverflow/packages/silverflow-packages.yml
  title: ''
  type: Packages
  url: packages/silverflow-packages.yml
- group: commercial
  href: https://artifacts.apis.io/silverflow/plans/silverflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/silverflow-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/silverflow/authentication/silverflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/silverflow-authentication.yml
- group: design
  href: https://artifacts.apis.io/silverflow/conventions/silverflow-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/silverflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/silverflow/conventions/silverflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/silverflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/silverflow/errors/silverflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/silverflow-problem-types.yml
- group: build
  href: https://artifacts.apis.io/silverflow/errors/silverflow-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/silverflow-decline-codes.yml
- group: operate
  href: https://artifacts.apis.io/silverflow/rate-limits/silverflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/silverflow-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/silverflow/sandbox/silverflow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/silverflow-sandbox.yml
- group: design
  href: https://artifacts.apis.io/silverflow/data-model/silverflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/silverflow-data-model.yml
- group: other
  href: https://artifacts.apis.io/silverflow/overlays/silverflow-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/silverflow-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/silverflow/mcp/silverflow-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/silverflow-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/silverflow/privacy/silverflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/silverflow-privacy-policy.yml
created: '2026-08-27'
description: Silverflow is an Amsterdam-based cloud-native card processing platform that connects acquirers, payment service providers, payment facilitators and merchants directly to the card networks (Visa, Mastercard, Amex, Discover, Diners, Maestro, Bancontact) through a single REST API. Founded in 2019, the company replaces legacy acquiring processor infrastructure with a contract-first, OpenAPI 3.0-described platform covering merchant and acceptor onboarding, 3-D Secure and BEP authentication, processor and network tokenization, authorization, clearing and settlement, incremental authorizations, reversals, refunds and payouts, terminal-to-cloud POS charges, ATM card management, dispute and chargeback handling, fraud notifications, transaction risk assessment, interchange and scheme-fee estimation, and a full reconciliation and reporting suite. The Silverflow API exposes 137 operations across 101 paths, emits 31 CloudEvents 1.0 webhook notifications through an event-subscription surface,
  and publishes a sandbox with amount-driven authorization test scenarios.
finops:
- has_sources: true
  method: derived
  name: Silverflow Finops
  primary_unit: ''
  service_category: ''
  slug: silverflow-finops
  template: true
image: https://www.silverflow.com/silverflow_logo_dark.svg
layout: provider
modified: '2026-08-27'
name: Silverflow
nav: Providers
network: true
overview: 'Silverflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including 3DS Authentication API, Agents API, AMMF Submission Events API, and 47 more. Tagged areas include Payments, Card Processing, Acquiring, Financial Services, and Tokenization.


  The Silverflow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Silverflow''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 29 more developer resources.'
plans:
- name: Silverflow Plans Pricing
  plan_count: 0
  slug: silverflow-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Silverflow Rate Limits
  slug: silverflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Silverflow API Rules
  rule_count: 65
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 15
  slug: silverflow-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 19.5
      score: 35.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.31
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 68.2
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 54.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 50
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/silverflow/silverflow-2026-09-02T155511.png
security:
- kind: authentication
  name: Silverflow Authentication
  slug: silverflow-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Silverflow Domain Security
  slug: silverflow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Silverflow Vulnerability Disclosure
  slug: silverflow-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: silverflow-handle-a-dispute
  slug: silverflow-handle-a-dispute
  url: https://artifacts.apis.io/silverflow/skills/silverflow-handle-a-dispute.md
- name: silverflow-onboard-a-merchant
  slug: silverflow-onboard-a-merchant
  url: https://artifacts.apis.io/silverflow/skills/silverflow-onboard-a-merchant.md
- name: silverflow-reconcile-and-report
  slug: silverflow-reconcile-and-report
  url: https://artifacts.apis.io/silverflow/skills/silverflow-reconcile-and-report.md
- name: silverflow-take-a-card-payment
  slug: silverflow-take-a-card-payment
  url: https://artifacts.apis.io/silverflow/skills/silverflow-take-a-card-payment.md
slug: silverflow
tags:
- Payments
- Card Processing
- Acquiring
- Financial Services
- Tokenization
- 3D Secure
- Disputes
- Chargebacks
- Interchange
- Reconciliation
- Point-of-Sale
- Netherlands
website: https://www.silverflow.com/
---
