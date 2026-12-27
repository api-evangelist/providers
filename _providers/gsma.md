---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 1
  name: GSMA Agentic Access
  operation_count: 157
  slug: gsma-agentic-access
  summary_line: 157 operations · 77 acting · 1 human-in-the-loop
api_count: 37
apis:
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: The **Accounts** APIs are used to support a range of operations on a financial account resource and associated resources. Types of accounts include mobile wallets, financial institution accounts and u
  name: GSMA Accounts API
  phrasing_intents:
  - id: accountsPOST
    intent: Create a mobile money account
    question: How do I open a new mobile money account for a customer?
  - id: accountsAccountIdGET
    intent: View a mobile money account
    question: What are the details of a mobile money account?
  - id: accountsAccountIdPATCH
    intent: Update an account's status
    question: Can I deactivate a mobile money account by setting its status to closed?
  - id: accountsIdentifierTypeIdentifierGET
    intent: View an account by ID
    question: What are the details of an account when I look it up by its account number?
  - id: accountsIdentifierTypeIdentifierPATCH
    intent: Update an account by ID
    question: Can I update a mobile money account identified by its account number?
  - id: accountIdentitiesAccountIdPATCH
    intent: Update an identity on an account
    question: Can I mark an identity proof as verified for a specific user account?
  - id: accountIdentitiesIdentifierTypeIdentifierPATCH
    intent: Update an identity by account reference
    question: Can I update an identity attached to an account when I look it up by its account reference?
  - id: accountsAccountIdStatusGET
    intent: Check a mobile money account's status
    question: Is a mobile money account active or closed?
  phrasing_ops: 19
  slug: gsma-accounts-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: The **Authorisation** Codes APIs allow a payer to generate a payment code which when presented to the payee, can be redeemed for an amount associated with the code. Authorisation codes can be set to e
  name: GSMA Authorisation Codes API
  phrasing_intents:
  - id: accountsAccountIdAuthorisationcodesPOST
    intent: Create an authorisation code for an account
    question: How do I generate a code a recipient can redeem for a set amount?
  - id: accountsAccountIdAuthorisationcodesGET
    intent: List authorisation codes for an account
    question: Which authorisation codes have been issued to a mobile money account?
  - id: accountsIdentifierTypeIdentifierAuthorisationCodesPOST
    intent: Create an authorisation code for an account by identifier
    question: How do I issue a redeemable code for a recipient's phone number?
  - id: accountsIdentifierTypeIdentifierAuthorisationCodesGET
    intent: List authorisation codes for an account by identifier
    question: Can I see authorisation codes for an account using its MSISDN?
  - id: accountsAccountIdAuthorisationCodeAuthorisationCodeGET
    intent: View an authorisation code
    question: What are the details of one authorisation code on an account?
  - id: accountsAccountIdAuthorisationCodesAuthorisationCodePATCH
    intent: Cancel an authorisation code
    question: How do I cancel an authorisation code that was issued by mistake?
  - id: accountsIdentifierTypeIdentifierAuthorisationCodesAuthorisationCodeGET
    intent: View an authorisation code by identifier
    question: Can I fetch a single authorisation code using an account identifier?
  - id: accountsIdentifierTypeIdentifierAuthorisationCodesAuthorisationCodePATCH
    intent: Cancel an authorisation code by identifier
    question: How do I cancel a code issued to a phone number?
  phrasing_ops: 8
  slug: gsma-authorisation-codes-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: 'The **Bills** APIs allow a mobile money provider to allow customers to retrieve and pay bills. Specific use cases include: - Retrieving information on service providers (bill companies) that accept bi'
  name: GSMA Bills API
  phrasing_intents:
  - id: billCompaniesGET
    intent: List bill payment service providers
    question: Which service providers accept bill payments?
  - id: billCompaniesServiceProviderGET
    intent: Get one bill payment service provider
    question: What details are available for a specific bill company?
  - id: accountsAccountIdBillCompaniesGET
    intent: List bill companies for an account
    question: Which bill companies accept payments for my account?
  - id: accountsIdentifierTypeIdentifierBillCompaniesGET
    intent: List bill companies for an account by identifier type
    question: Which service providers accept bill payments for a mobile money account identified by type and identifier?
  - id: accountsAccountIdBillsGET
    intent: List bills for an account
    question: What bills are outstanding on my account?
  - id: accountsIdentifierTypeIdentifierBillsGET
    intent: List bills linked to an account by identifier type
    question: What bills are linked to a mobile money account identified by type and identifier?
  - id: accountsAccountIdBillsBillReferencePaymentsPOST
    intent: Pay a bill
    question: How do I pay a bill from my account?
  - id: accountsAccountIdBillsBillReferencePaymentsGET
    intent: List payments made on a bill
    question: Which payments have been made on a specific bill?
  phrasing_ops: 16
  slug: gsma-bills-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Provides information on Call Forwarding settings for the provided phone number (PhoneNumber).
  name: GSMA Call Forwarding information retrieval API
  phrasing_intents:
  - id: retrieveCallForwarding
    intent: Check call forwarding status for a number
    question: Is call forwarding active on a phone number?
  phrasing_ops: 1
  slug: gsma-call-forwarding-information-retrieval-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Validate if the SIM of the end-user has been installed in a different device during a past period
  name: GSMA Check Device Swap API
  phrasing_intents:
  - id: checkDeviceSwap
    intent: Check whether a phone number was swapped to another device
    question: Has the SIM card for this phone number been moved to a different device recently?
  phrasing_ops: 1
  slug: gsma-check-device-swap-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: The **Debit Mandates** APIs allow a mobile money customer to provide prior approval for payments to be taken from their account by a requesting payee. If the amount limit field is not supplied, the pa
  name: GSMA Debit Mandates API
  phrasing_intents:
  - id: accountsAccountIdDebitmandatesPOST
    intent: Create a debit mandate for an account
    question: How do I set up a recurring debit mandate for a customer's mobile money account?
  - id: accountsIdentifierTypeIdentifierDebitmandatesPOST
    intent: Create a debit mandate by account identifier
    question: How do I let a payee collect recurring payments from a mobile money account identified by MSISDN or wallet ID?
  - id: accountsAccountIdDebitmandatesDebitMandateReferenceGET
    intent: View a debit mandate
    question: What are the start date, end date and frequency of a customer's debit mandate?
  - id: accountsAccountIdDebitmandatesDebitMandateReferencePATCH
    intent: Update a debit mandate on an account
    question: How do I change the status or dates of a mandate on an account I already hold the account ID for?
  - id: accountsIdentifierTypeIdentifierDebitmandatesDebitMandateReferenceGET
    intent: View a debit mandate by account identifier
    question: Can I fetch a mobile money mandate using the customer's MSISDN?
  - id: accountsIdentifierTypeIdentifierDebitmandatesDebitMandateReferencePATCH
    intent: Update a debit mandate by account identifier
    question: How do I modify an existing mandate when I only know the account's identifier type and identifier?
  phrasing_ops: 6
  slug: gsma-debit-mandates-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: QoD control operations for home devices
  name: GSMA Home Devices QoD API
  phrasing_intents:
  - id: setQos
    intent: Set QoS for a home device
    question: How do I give a home device better QoS on my WiFi?
  phrasing_ops: 1
  slug: gsma-home-devices-qod-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: The **Links** APIs are used to establish a link between two separate accounts on the client and provider systems. The API can be used for example to link a mobile wallet account to a Microfinance Inst
  name: GSMA Links API
  phrasing_intents:
  - id: accountsAccountIdLinksPOST
    intent: Create a link between accounts
    question: How do I link two mobile money accounts together?
  - id: accountsIdentifierTypeIdentifierLinksPOST
    intent: Create a link using an account identifier
    question: Can I create a link using an MSISDN or wallet ID instead of an account ID?
  - id: accountsAccountIdLinksLinkReferenceGET
    intent: View a link
    question: What status is a specific link on an account?
  - id: accountsAccountIdLinksLinkReferencePATCH
    intent: Update a link on a mobile money account (by account id)
    question: How do I change the status of a link on a mobile money account?
  - id: accountsIdentifierTypeIdentifierLinksLinkReferenceGET
    intent: View a link by identifier
    question: Can I fetch a link using an MSISDN or wallet ID?
  - id: accountsIdentifierTypeIdentifierLinksLinkReferencePATCH
    intent: Update a link by account identifier type
    question: How do I update a link if I have the account owner's phone number?
  phrasing_ops: 6
  slug: gsma-links-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Retrieve the location of a device
  name: GSMA Location Retrieval API
  phrasing_intents:
  - id: retrieveLocation
    intent: Get a user device's location area
    question: How do I find out where a user's device is located?
  phrasing_ops: 1
  slug: gsma-location-retrieval-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Operations to match a customer identity against the account data bound to their phone number.
  name: GSMA Match API
  phrasing_intents:
  - id: KYC_Match
    intent: Check a mobile number's KYC match
    question: Can I confirm a customer's birth date and address against their phone number?
  phrasing_ops: 1
  slug: gsma-match-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Operations to manage One Step Payment procedure
  name: GSMA One Step Payment API
  phrasing_intents:
  - id: createPayment
    intent: Charge a mobile line for a purchase
    question: How do I charge a customer's mobile line for a digital purchase?
  phrasing_ops: 1
  slug: gsma-one-step-payment-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: API operations to manage OTP codes
  name: GSMA OTP Management API
  phrasing_intents:
  - id: sendCode
    intent: Send an SMS OTP to a phone number
    question: How do I send a one-time password to a user's phone by SMS?
  - id: validateCode
    intent: Verify an OTP against a verification attempt
    question: How do I check that the code a user typed is valid for their phone number?
  phrasing_ops: 2
  slug: gsma-otp-management-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Operations to obtain information about payments
  name: GSMA Payment API
  phrasing_intents:
  - id: retrievePayments
    intent: List my carrier billing payments
    question: Which carrier billing payments have I made?
  - id: retrievePayment
    intent: Get a carrier billing payment
    question: What are the details of one carrier billing payment?
  phrasing_ops: 2
  slug: gsma-payment-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: API operation to return the phone number associated to the access token.
  name: GSMA Phone Number Share API
  phrasing_intents:
  - id: phoneNumberShare
    intent: Get the phone number of the authenticated user
    question: Which phone number does the network operator have on file for the user who just logged in?
  phrasing_ops: 1
  slug: gsma-phone-number-share-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: API operation to verify a phone number received as input. It can be received either in plain text or hashed format.
  name: GSMA Phone Number Verify API
  phrasing_intents:
  - id: phoneNumberVerify
    intent: Verify a user's phone number matches their device
    question: Can I check whether the phone number a user typed matches the one in their SIM card?
  phrasing_ops: 1
  slug: gsma-phone-number-verify-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Manage QoS sessions
  name: GSMA QoS Sessions API
  phrasing_intents:
  - id: createSession
    intent: Request a QoS session for latency or throughput
    question: How do I get a stable latency connection for a VR or gaming app?
  - id: getSession
    intent: Get a QoS session's status
    question: Has my QoS session been established yet?
  - id: deleteSession
    intent: Release a QoS session
    question: How do I release a QoS session early?
  - id: extendQosSessionDuration
    intent: Extend an active QoS session
    question: Can I extend a QoS session before it expires?
  - id: retrieveSessionsByDevice
    intent: List QoS sessions for a device
    question: Which QoS sessions are running on a particular device?
  phrasing_ops: 5
  slug: gsma-qos-sessions-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: The **Quotations** APIs are used to obtain one or multiple quotes for a mobile money customer who wishes to transfer money. The creation of a quote involves returning any fees that will be levied on t
  name: GSMA Quotations API
  phrasing_intents:
  - id: quotationsPOST
    intent: Request a money transfer quotation
    question: How do I get a quote for sending money from one mobile wallet to another?
  - id: quotationsQuotationReferenceGET
    intent: View a money transfer quotation
    question: What fee and exchange rate does a particular transfer quote show?
  phrasing_ops: 2
  slug: gsma-quotations-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Operations to manage Refund procedure
  name: GSMA Refund API
  phrasing_intents:
  - id: createRefund
    intent: Refund a payment
    question: How do I refund a customer's carrier billing payment?
  - id: retrieveRefunds
    intent: List refunds on a payment
    question: Which refunds have been issued against a given payment?
  - id: retrieveRefund
    intent: Get a refund's details
    question: What is the status of a specific refund?
  - id: retrievePaymentRemainingAmount
    intent: Check how much of a payment remains refundable
    question: How much of a payment has not been refunded yet?
  phrasing_ops: 4
  slug: gsma-refund-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Receive the last date in which the device of the end-user was swapped
  name: GSMA Retrieve Device Swap Date API
  phrasing_intents:
  - id: retrieveDeviceSwapDate
    intent: Get the last device swap date for a phone number
    question: When was the SIM card for a phone number last moved to a different device?
  phrasing_ops: 1
  slug: gsma-retrieve-device-swap-date-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: 'Supporting APIs consist of the following: - **Heartbeat API:** Used for monitoring purposes and establishes whether the system of an API provider is in a state that enables a client to submit a reques'
  name: GSMA Supporting API
  phrasing_intents:
  - id: heartbeatGET
    intent: Check the API is up
    question: Is the mobile money API up right now?
  - id: requeststatesServerCorrelationIdGET
    intent: Check a request state
    question: Has my request been processed yet?
  - id: requeststatesServerCorrelationIdPATCH
    intent: Update a request state (deprecated)
    question: Can I still update a request state with the older PATCH method?
  - id: responsesClientCorrelationIdGET
    intent: Get a client response
    question: Where do I fetch the result of a request I sent?
  phrasing_ops: 4
  slug: gsma-supporting-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: The **Transactions** APIs are used to support mobile money financial transaction use cases. Transactions are used for a wide range of use cases including merchant payments, international transfers, do
  name: GSMA Transactions API
  slug: gsma-transactions-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Operations to manage Two Step Payment procedure
  name: GSMA Two Step Payment API
  phrasing_intents:
  - id: preparePayment
    intent: Prepare a carrier billing payment
    question: How do I reserve a payment against a mobile user's carrier bill?
  - id: validatePayment
    intent: Validate a carrier billing payment
    question: How do I confirm a carrier billing payment with an SMS code?
  - id: confirmPayment
    intent: Confirm a carrier billing payment
    question: How do I charge a mobile user's carrier bill for a payment?
  - id: cancelPayment
    intent: Cancel a carrier billing payment
    question: How do I cancel a carrier billing reservation?
  phrasing_ops: 4
  slug: gsma-two-step-payment-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Provides information on Unconditional Call Forwarding settings for the provided phone number (PhoneNumber)
  name: GSMA Unconditional Call Forwarding information retrieval API
  phrasing_intents:
  - id: retrieveUnconditionalCallForwarding
    intent: Check whether unconditional call forwarding is on
    question: Is unconditional call forwarding turned on for a number?
  phrasing_ops: 1
  slug: gsma-unconditional-call-forwarding-information-retrieval-api
- description: The GSMA Operator Platform Group East/Westbound Interface (OPG.04) defines the Federation Management Service, the operator-to-operator API an Operator Platform exposes to partner operators to establis
  name: GSMA Operator Platform East/Westbound Interface (Federation Management) API
  slug: opg-ewbi-federation-management-api
- description: Scam Signal API allows businesses to protect their customers from impersonation scams, particularly Authorized Pushed Payment (APP) fraud.
  name: GSMA Camara Project Scam Signal API
  slug: scam-signal-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Operations for ApiProduct Resource
  name: GSMA Api Product API
  phrasing_intents:
  - id: listApiProduct
    intent: List API products
    question: Which API products are available to order?
  - id: retrieveApiProduct
    intent: Get an API product
    question: What are the details of one API product?
  phrasing_ops: 2
  slug: gsma-api-product-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Operations for ApiProductOrder Resource
  name: GSMA API Product Order API
  phrasing_intents:
  - id: listApiProductOrder
    intent: List API product orders
    question: Which API product orders have I created?
  - id: createApiProductOrder
    intent: Order an API product
    question: How do I order an API product for my application?
  - id: retrieveApiProductOrder
    intent: Get an API product order
    question: What status is a particular API product order in?
  phrasing_ops: 3
  slug: gsma-apiproductorder-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Operations to define, read and manage an application's thresholds for network quality (latency, jitter, loss, throughput)
  name: GSMA Application Profiles API
  phrasing_intents:
  - id: createApplicationProfile
    intent: Create an application profile
    question: How do I define network quality thresholds for my app?
  - id: updateApplicationProfile
    intent: Update an application profile
    question: How do I change the network quality thresholds of an existing app profile?
  - id: readApplicationProfile
    intent: Read an application profile
    question: What network quality thresholds does an app profile define?
  - id: deleteApplicationProfile
    intent: Delete an application profile
    question: How do I remove an application profile?
  phrasing_ops: 4
  slug: gsma-application-profiles-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Operations for ApplicationOwner Resource
  name: GSMA Application Owner API
  phrasing_intents:
  - id: createApplicationOwner
    intent: Register an application owner
    question: How do I register a new application owner?
  - id: listApplicationOwner
    intent: List application owners
    question: Which application owners have been registered?
  - id: retrieveApplicationOwner
    intent: Get an application owner
    question: What details are stored for one application owner?
  - id: patchApplicationOwner
    intent: Update an application owner
    question: Can I change the status of an application owner?
  phrasing_ops: 4
  slug: gsma-applicationowner-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Check details about the length of tenure of the subscriber
  name: GSMA Check Subscriber Tenure API
  phrasing_intents:
  - id: checkTenure
    intent: Check a subscriber's tenure
    question: Has this customer been with their carrier for at least a year?
  phrasing_ops: 1
  slug: gsma-check-subscriber-tenure-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Create and manage a subscription to receive periodic connectivity insights
  name: GSMA Connectivity Insights Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Subscribe to connectivity insights events
    question: How do I get notified when a device fails a connectivity test?
  - id: getSubscriptionList
    intent: List my Connectivity Insights subscriptions
    question: Which Connectivity Insights subscriptions have I authorized?
  - id: getSubscription
    intent: Get a connectivity insights subscription
    question: What event types and sink does an existing subscription have?
  - id: deleteSubscription
    intent: Delete a connectivity insights subscription
    question: How do I stop getting connectivity test notifications?
  phrasing_ops: 4
  slug: gsma-connectivity-insights-subscriptions-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Endpoints to register and terminate an Event Listener
  name: GSMA events subscription API
  phrasing_intents:
  - id: createHub
    intent: Subscribe to receive events
    question: How do I get events pushed to my endpoint?
  - id: hubGet
    intent: Get an event subscription
    question: Is my event subscription still active?
  - id: hubDelete
    intent: Remove an event subscription
    question: How do I stop receiving events?
  phrasing_ops: 3
  slug: gsma-events-subscription-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Retrieve details about the device being used by a mobile subscriber
  name: GSMA Get Device Identifiers API
  phrasing_intents:
  - id: retrieveIdentifier
    intent: Get the device a subscriber is using
    question: Which actual phone or IoT device is a subscriber currently on?
  - id: retrieveType
    intent: Get the device type a subscriber uses
    question: What type of device, like a smartphone or IoT sensor, is a subscriber on?
  - id: retrievePPID
    intent: Get a pseudonymous device identifier
    question: Can I get a pseudonymous ID for a subscriber's device instead of the real one?
  phrasing_ops: 3
  slug: gsma-get-device-identifiers-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Operations for Monitor Resource
  name: GSMA Monitor API
  phrasing_intents:
  - id: listMonitor
    intent: List or find monitors
    question: Which monitors are set up for my channel partner?
  - id: retrieveMonitor
    intent: Get a monitor
    question: What does a specific monitor record contain?
  phrasing_ops: 2
  slug: gsma-monitor-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Read the network's level of confidence that it can meet the quality thresholds for a given application profile and end user device.
  name: GSMA Network Quality API
  phrasing_intents:
  - id: checkNetworkQuality
    intent: Check if the network can meet an app's quality needs
    question: Can I check whether the network will meet my application's quality thresholds before I start a session?
  phrasing_ops: 1
  slug: gsma-network-quality-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Notifications for Resource Lifecycle and event notifications
  name: GSMA notification listener API
  phrasing_intents:
  - id: apiProductOrderAttributeValueChangeEvent
    intent: Listen for API product order attribute changes
    question: How do I get notified when an attribute of an API product order changes?
  - id: apiProductOrderCreateEvent
    intent: Listen for new API product orders
    question: How do I get notified when a new API product order is placed?
  - id: apiProductOrderStateChangeEvent
    intent: Listen for API product order state changes
    question: How do I get notified when an API product order's state changes?
  - id: applicationApprovalStatusChangeEvent
    intent: Listen for application approval status changes
    question: How do I get notified when an application's approval status changes?
  - id: applicationAttributeValueChangeEvent
    intent: Listen for application attribute changes
    question: How do I get notified when an application attribute changes?
  - id: applicationCreateEvent
    intent: Listen for new applications
    question: How do I get notified when a new application is created?
  - id: applicationOwnerApprovalStatusChangeEvent
    intent: Listen for owner approval status changes
    question: How does my client receive the approval status of an application owner?
  - id: applicationOwnerAttributeValueChangeEvent
    intent: Listen for owner attribute value changes
    question: How is my client notified when an application owner's attribute value changes?
  phrasing_ops: 10
  slug: gsma-notification-listener-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Manage QoS Profiles
  name: GSMA QoS Profiles API
  phrasing_intents:
  - id: retrieveQoSProfiles
    intent: List QoS profiles matching criteria
    question: Which QoS profiles are available to my device?
  - id: getQosProfile
    intent: Get a QoS profile by name
    question: What latency and throughput does a named QoS profile define?
  phrasing_ops: 2
  slug: gsma-qos-profiles-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: The Send SMS API from GSMA — 1 operation(s) for send sms.
  name: GSMA Send SMS API
  phrasing_intents:
  - id: send-sms
    intent: Send an SMS to a mobile number
    question: How do I send an SMS to a mobile phone number?
  phrasing_ops: 1
  slug: gsma-send-sms-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Reads existing TrafficInfluence resources
  name: GSMA Traffic Influence API Read API
  phrasing_intents:
  - id: getTrafficInfluence
    intent: List traffic influence resources
    question: Which Edge Application Server is best for my device right now?
  - id: getAllTrafficInfluences
    intent: Get a traffic influence resource
    question: How do I look up one traffic influence resource by ID?
  phrasing_ops: 2
  slug: gsma-traffic-influence-api-read-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Creates of modifies a TrafficInfluence resource
  name: GSMA Traffic Influence API Write API
  phrasing_intents:
  - id: postTrafficInfluence
    intent: Influence traffic routing for an app instance
    question: How do I get my app's traffic routed to the nearest Edge Application Server?
  - id: patchTrafficInfluence
    intent: Update an existing traffic influence
    question: How do I change the EAS zone a traffic influence points to?
  - id: deleteTrafficInfluence
    intent: Stop influencing traffic routing
    question: How do I stop traffic influencing for an app instance?
  phrasing_ops: 3
  slug: gsma-traffic-influence-api-write-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: Application and Application Instance Lice Cycle Management
  name: GSMA Application API
  phrasing_intents:
  - id: submitApp
    intent: Submit an application to the edge cloud
    question: How do I register a new application with its provider and version?
  - id: getApps
    intent: List applications in the edge cloud
    question: Which applications have I submitted to the edge cloud?
  - id: getApp
    intent: Get an application's definition
    question: What are the details of a submitted application?
  - id: deleteApp
    intent: Delete an application from the edge cloud
    question: How do I remove an application I no longer need?
  - id: createAppInstance
    intent: Instantiate an application in edge zones
    question: How do I deploy an application to specific edge zones?
  - id: getAppInstance
    intent: List application instances in a region
    question: Which instances of an application are running in a region?
  - id: deleteAppInstance
    intent: Terminate an application instance
    question: How do I stop a running application instance?
  - id: createApplication
    intent: Create an application in the application registry
    question: How do I register an application with its owner and redirect URL?
  phrasing_ops: 11
  slug: gsma-application-api
- baseURL: https://sandbox.mobilemoneyapi.io/simulator/v1.2/passthrough/mm
  baseurl_source: declared
  description: The Discovery API from GSMA — 3 operation(s) for discovery.
  name: GSMA Discovery API
  phrasing_intents:
  - id: getAppEndpoints
    intent: Find the app endpoint closest to a user
    question: Which app instance is nearest to a user's device?
  - id: readClosestEdgeCloudZone
    intent: Find the closest Edge Cloud Zone
    question: Which Edge Cloud Zone is closest to a user's device?
  - id: postRetrieveClosestEdgeCloudZone
    intent: Find the closest Edge Cloud Zone for a device
    question: Can I find the nearest Edge Cloud Zone for a device by its IP address?
  phrasing_ops: 3
  slug: gsma-discovery-api
artifact_total: 149
asyncapis:
- description: ''
  name: Gsma Webhooks
  slug: gsma-webhooks
collections:
- collection_type: open
  name: Mobile Money API
  slug: open-gsma-mobile-money-api
- collection_type: open
  name: Call Forwarding Signal
  slug: open-gsma-open-gateway-call-forwarding-signal
- collection_type: open
  name: Carrier Billing Refund
  slug: open-gsma-open-gateway-carrier-billing-refund
- collection_type: open
  name: Carrier Billing
  slug: open-gsma-open-gateway-carrier-billing
- collection_type: open
  name: CAMARA Mobile Device Identifier
  slug: open-gsma-open-gateway-device-identifier
- collection_type: open
  name: Device Location Retrieval
  slug: open-gsma-open-gateway-device-location-retrieval
- collection_type: open
  name: Device Location Verification
  slug: open-gsma-open-gateway-device-location-verification
- collection_type: open
  name: Device Reachability Status
  slug: open-gsma-open-gateway-device-reachability-status
- collection_type: open
  name: Device Roaming Status
  slug: open-gsma-open-gateway-device-roaming-status
- collection_type: open
  name: Device Swap
  slug: open-gsma-open-gateway-device-swap
- collection_type: open
  name: Home Devices QoD
  slug: open-gsma-open-gateway-home-devices-quality-on-demand
- collection_type: open
  name: Know Your Customer Match
  slug: open-gsma-open-gateway-know-your-customer
- collection_type: open
  name: Number Verification
  slug: open-gsma-open-gateway-number-verification
- collection_type: open
  name: One Time Password SMS
  slug: open-gsma-open-gateway-otp-validation
- collection_type: open
  name: Population Density Data
  slug: open-gsma-open-gateway-population-density-data
- collection_type: open
  name: Quality-On-Demand
  slug: open-gsma-open-gateway-quality-on-demand
- collection_type: open
  name: SIM Swap
  slug: open-gsma-open-gateway-sim-swap
- collection_type: open
  name: Simple Edge Discovery
  slug: open-gsma-open-gateway-simple-edge-discovery
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gsma.com/about-us/legal/privacy-notice-for-gsma-foundry/
- group: design
  href: https://artifacts.apis.io/gsma/rules/gsma-rules.yml
  title: ''
  type: Spectral
  url: rules/gsma-rules.yml
- group: design
  href: https://artifacts.apis.io/gsma/json-ld/gsma-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gsma-context.jsonld
- group: design
  href: https://artifacts.apis.io/gsma/vocabulary/gsma-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gsma-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/gsma/hosts/gsma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gsma-hosts.yml
- group: other
  href: https://artifacts.apis.io/gsma/vendors/gsma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gsma-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.gsma.com/about-us/leadership/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gsma.com/newsroom/feed/
- group: other
  href: https://artifacts.apis.io/gsma/capabilities/gsma-capability-edges.yml
  title: GSMA Business Capability Map
  type: CapabilityMap
  url: capabilities/gsma-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/gsma/overlays/gsma-mobile-money-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gsma-mobile-money-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/gsma/security/gsma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gsma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gsma/security/gsma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gsma-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gsma/agentic-access/gsma-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gsma-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gsma/authentication/gsma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gsma-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.gsma.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open-gateway.gsma.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open-gateway.gsma.com/docs
- group: start
  title: ''
  type: Sandbox
  url: https://open-gateway.gsma.com/sandbox
- group: docs
  title: ''
  type: Documentation
  url: https://developer.mobilemoneyapi.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gsma.com/solutions-and-impact/gsma-open-gateway/gsma-open-gateway-api-descriptions/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gsma.com/solutions-and-impact/gsma-open-gateway/gsma-open-gateway-frequently-asked-questions/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gsma.com/solutions-and-impact/gsma-open-gateway/supporters/
- group: other
  title: ''
  type: Dataset
  url: https://d3bj8knxlstxyw.cloudfront.net/assets-map-launches.json
- group: docs
  title: ''
  type: Documentation
  url: https://open-gateway.gsma.com/map
- group: docs
  title: ''
  type: Specification
  url: https://camaraproject.org/api-overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GSMA
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/camaraproject
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gsma/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/gsma
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/gsma
- group: company
  title: ''
  type: Newsroom
  url: https://www.gsma.com/newsroom/
- group: other
  title: ''
  type: Services
  url: https://www.gsmaservices.com/
- group: other
  title: ''
  type: Membership
  url: https://www.gsma.com/get-involved/gsma-membership/
- group: agent
  href: https://artifacts.apis.io/gsma/well-known/gsma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gsma-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gsma/well-known/gsma-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gsma-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.gsma.com/security/
- group: build
  href: https://artifacts.apis.io/gsma/packages/gsma-packages.yml
  title: ''
  type: Packages
  url: packages/gsma-packages.yml
- group: build
  href: https://artifacts.apis.io/gsma/packages/gsma-packages.yml
  title: ''
  type: SDKs
  url: packages/gsma-packages.yml
- group: design
  href: https://artifacts.apis.io/gsma/conformance/gsma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gsma-conformance.yml
- group: design
  href: https://artifacts.apis.io/gsma/errors/gsma-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gsma-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gsma/lifecycle/gsma-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gsma-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.mobilemoneyapi.io/api-versions-1.2/resources/change-list.html
- group: auth
  href: https://artifacts.apis.io/gsma/scopes/gsma-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gsma-scopes.yml
- group: design
  href: https://artifacts.apis.io/gsma/conventions/gsma-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gsma-conventions.yml
- group: design
  href: https://artifacts.apis.io/gsma/conventions/gsma-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gsma-conventions.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.mobilemoneyapi.io/api-versions-1.2/resources/change-list.html
- group: start
  href: https://artifacts.apis.io/gsma/sandbox/gsma-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gsma-sandbox.yml
- group: design
  href: https://artifacts.apis.io/gsma/data-model/gsma-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gsma-data-model.yml
- group: agent
  href: https://artifacts.apis.io/gsma/mcp/gsma-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gsma-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gsma/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gsma/asyncapi/gsma-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gsma-webhooks.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.mobilemoneyapi.io/api-versions-1.2/resources/api-service-definition.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mobilemoneyapi.io/sdks/getting-started/introduction.html
- group: operate
  title: ''
  type: Support
  url: https://developer.mobilemoneyapi.io/support/
- group: company
  title: ''
  type: Blog
  url: https://www.gsma.com/newsroom/
- group: start
  title: ''
  type: SignUp
  url: https://developer.mobilemoneyapi.io/signup/
- group: start
  title: ''
  type: Login
  url: https://developer.mobilemoneyapi.io/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gsma.com/aboutus/legal
- group: operate
  title: ''
  type: FAQ
  url: https://developer.mobilemoneyapi.io/faq/
- group: other
  title: ''
  type: Glossary
  url: https://developer.mobilemoneyapi.io/glossary/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mobilemoneyapi.io/
created: '2026-07-25'
description: 'The GSMA (GSM Association) is the London-headquartered global trade body for the mobile industry, representing roughly 750 mobile network operators and around 400 companies in the wider mobile ecosystem, and the organiser of MWC Barcelona. In telecom''s API value chain the GSMA is not a network operator and not an aggregator; it is the standards and commitment layer. Its GSMA Open Gateway initiative is the memorandum of understanding under which 69 operator groups, representing 78% of global mobile connections, commit to exposing a common set of network APIs, while the API specifications themselves are authored in the Linux Foundation''s CAMARA project. The GSMA''s API posture is unusually open for a standards body: its Open Gateway developer portal at open-gateway.gsma.com publishes 17 CAMARA OpenAPI 3.0.3 documents in full, without login, alongside a live public deployment map covering 607 launched API instances across 80 operators and 65 countries, and it runs a separate,
  fully open Mobile Money API developer portal with a downloadable OpenAPI 3.0.0 specification, SDKs, and use-case guides. The gates are real but narrow: the API sandbox requires a GitHub sign-in, the anti-fraud Scam Signal API is held in a private GSMA repository rather than in public CAMARA, and the commercial GSMA Services products (Device Check, IMEI Database, PathFinder, Disposable Number Check) are membership and contract gated with no public documentation. The GSMA runs no production network API endpoints of its own — every Open Gateway API is served by an operator or a channel partner such as Infobip, IPification, TMT iD, XConnect, or Singtel.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccessEndpoints
  property_count: 4
  slug: gsma-access-endpoints
- name: AppInstanceInfo
  property_count: 5
  slug: gsma-app-instance-info
- name: AppManifest
  property_count: 9
  slug: gsma-app-manifest
- name: ApplicationProfileRequest
  property_count: 1
  slug: gsma-application-profile-request
- name: ApplicationProfile
  property_count: 2
  slug: gsma-application-profile
- name: BodyAmountReservationTransactionForReserveInput
  property_count: 3
  slug: gsma-body-amount-reservation-transaction-for-reserve-input
- name: BodyAmountReservationTransactionForReserve
  property_count: 6
  slug: gsma-body-amount-reservation-transaction-for-reserve
- name: CallForwardingSignal
  property_count: 0
  slug: gsma-call-forwarding-signal
- name: CheckDeviceSwapInfo
  property_count: 1
  slug: gsma-check-device-swap-info
- name: CreateCallForwardingSignal
  property_count: 1
  slug: gsma-create-call-forwarding-signal
- name: CreateCheckDeviceSwap
  property_count: 2
  slug: gsma-create-check-device-swap
- name: CreateDeviceSwapDate
  property_count: 1
  slug: gsma-create-device-swap-date
- name: CreatePayment
  property_count: 3
  slug: gsma-create-payment
- name: CreateRefund
  property_count: 4
  slug: gsma-create-refund
- name: CreateSession
  property_count: 8
  slug: gsma-create-session
- name: DeviceSwapInfo
  property_count: 2
  slug: gsma-device-swap-info
- name: EdgeCloudZones
  property_count: 0
  slug: gsma-edge-cloud-zones
- name: ExtendSessionDuration
  property_count: 1
  slug: gsma-extend-session-duration
- name: KYC_MatchRequestBody
  property_count: 20
  slug: gsma-kyc-match-request-body
- name: KYC_MatchResponse
  property_count: 32
  slug: gsma-kyc-match-response
- name: Location
  property_count: 3
  slug: gsma-location
- name: MessageRequest
  property_count: 4
  slug: gsma-message-request
- name: NetworkQualityInsightRequest
  property_count: 5
  slug: gsma-network-quality-insight-request
- name: NetworkQualityInsightResponse
  property_count: 6
  slug: gsma-network-quality-insight-response
- name: NumberVerificationMatchResponse
  property_count: 1
  slug: gsma-number-verification-match-response
- name: NumberVerificationRequestBody
  property_count: 2
  slug: gsma-number-verification-request-body
- name: NumberVerificationShareResponse
  property_count: 1
  slug: gsma-number-verification-share-response
- name: PatchTrafficInfluence
  property_count: 12
  slug: gsma-patch-traffic-influence
- name: PaymentArray
  property_count: 0
  slug: gsma-payment-array
- name: PaymentCreated
  property_count: 6
  slug: gsma-payment-created
- name: PaymentRemainingAmount
  property_count: 5
  slug: gsma-payment-remaining-amount
- name: Payment
  property_count: 6
  slug: gsma-payment
- name: PhoneNumber
  property_count: 1
  slug: gsma-phone-number
- name: PostTrafficInfluence
  property_count: 12
  slug: gsma-post-traffic-influence
- name: QosOnDemandUpdate
  property_count: 2
  slug: gsma-qos-on-demand-update
- name: QosProfileDeviceRequest
  property_count: 3
  slug: gsma-qos-profile-device-request
- name: QosProfile
  property_count: 18
  slug: gsma-qos-profile
- name: RefundArray
  property_count: 0
  slug: gsma-refund-array
- name: Refund
  property_count: 7
  slug: gsma-refund
- name: RequestBody
  property_count: 1
  slug: gsma-request-body
- name: requestStateObject
  property_count: 8
  slug: gsma-request-state-object
- name: responseAccountBalance
  property_count: 6
  slug: gsma-response-account-balance
- name: responseAccount
  property_count: 17
  slug: gsma-response-account
- name: responseAccountStatus
  property_count: 3
  slug: gsma-response-account-status
- name: responseAuthorisationCode
  property_count: 16
  slug: gsma-response-authorisation-code
- name: responseBatchTransactionCompletion
  property_count: 8
  slug: gsma-response-batch-transaction-completion
- name: responseBatchTransaction
  property_count: 17
  slug: gsma-response-batch-transaction
- name: responseBillCompanies
  property_count: 5
  slug: gsma-response-bill-companies
- name: responseBillPayment
  property_count: 17
  slug: gsma-response-bill-payment
- name: responseBillPayment2
  property_count: 16
  slug: gsma-response-bill-payment2
- name: responseBills
  property_count: 11
  slug: gsma-response-bills
- name: responseDebitMandate
  property_count: 16
  slug: gsma-response-debit-mandate
- name: responseHeartbeat
  property_count: 3
  slug: gsma-response-heartbeat
- name: responseLink
  property_count: 9
  slug: gsma-response-link
- name: responseQuotation
  property_count: 26
  slug: gsma-response-quotation
- name: responseResponse
  property_count: 1
  slug: gsma-response-response
- name: responseReversal
  property_count: 25
  slug: gsma-response-reversal
- name: responseStatementEntries
  property_count: 15
  slug: gsma-response-statement-entries
- name: responseTransaction
  property_count: 29
  slug: gsma-response-transaction
- name: responseTransactionType
  property_count: 27
  slug: gsma-response-transaction-type
- name: RetrievalLocationRequest
  property_count: 3
  slug: gsma-retrieval-location-request
- name: RetrieveSessionsInput
  property_count: 1
  slug: gsma-retrieve-sessions-input
- name: RetrieveSessionsOutput
  property_count: 0
  slug: gsma-retrieve-sessions-output
- name: SendCodeBody
  property_count: 2
  slug: gsma-send-code-body
- name: SendCodeResponse
  property_count: 1
  slug: gsma-send-code-response
- name: SessionInfo
  property_count: 13
  slug: gsma-session-info
- name: SubscriptionAsync
  property_count: 1
  slug: gsma-subscription-async
- name: SubscriptionRequest
  property_count: 5
  slug: gsma-subscription-request
- name: Subscription
  property_count: 9
  slug: gsma-subscription
- name: TenureInfo
  property_count: 2
  slug: gsma-tenure-info
- name: Tenure
  property_count: 2
  slug: gsma-tenure
- name: TrafficInfluence
  property_count: 12
  slug: gsma-traffic-influence
- name: UnconditionalCallForwardingSignal
  property_count: 1
  slug: gsma-unconditional-call-forwarding-signal
- name: ValidateCodeBody
  property_count: 2
  slug: gsma-validate-code-body
- name: ValidatePayment
  property_count: 2
  slug: gsma-validate-payment
jsonld:
- class_count: 120
  name: Gsma Context
  property_count: 297
  slug: gsma-context
layout: provider
modified: '2026-10-06'
name: GSMA
nav: Providers
network: true
overview: 'GSMA publishes 37 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Accounts API, Authorisation Codes API, Bills API, and 39 more. Tagged areas include Telecommunications, United Kingdom, Standards, Trade Association, and Network APIs.


  The GSMA catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GSMA''s developer surface includes authentication, documentation, sandbox, YouTube channel, changelog, API reference, getting-started guide, and 54 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: GSMA API Rules
  rule_count: 61
  severity_counts:
    error: 34
    hint: 0
    info: 5
    warn: 22
  slug: gsma-rules
scopes:
- name: GSMA Scopes
  scope_count: 30
  slug: gsma-scopes
  summary_line: 30 scopes
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.92
      facet: regulatory
      mean: 20.4
      score: 46.5
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 55.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.11
  coverage:
    artifact_dirs: 42
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 76.2
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 46.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/gsma/gsma-2026-08-07T165856.png
security:
- kind: authentication
  name: GSMA Authentication
  slug: gsma-authentication
  summary_line: http/openIdConnect/unknown · 3 schemes
- kind: domain-security
  name: GSMA Domain Security
  slug: gsma-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: GSMA Vulnerability Disclosure
  slug: gsma-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: charge-a-purchase-to-the-mobile-bill-and-refund-it
  slug: gsma-carrier-billing-payment
  url: https://artifacts.apis.io/gsma/skills/gsma-carrier-billing-payment.md
- name: verify-where-a-device-is-and-whether-the-identity-behind-it-matc
  slug: gsma-device-location-and-kyc
  url: https://artifacts.apis.io/gsma/skills/gsma-device-location-and-kyc.md
- name: run-a-mobile-money-transaction-with-correlation-id-idempotency
  slug: gsma-mobile-money-transaction
  url: https://artifacts.apis.io/gsma/skills/gsma-mobile-money-transaction.md
- name: verify-a-mobile-number-silently-with-an-sms-otp-fallback
  slug: gsma-number-verification
  url: https://artifacts.apis.io/gsma/skills/gsma-number-verification.md
- name: request-and-manage-a-prioritised-network-quality-session
  slug: gsma-quality-on-demand-session
  url: https://artifacts.apis.io/gsma/skills/gsma-quality-on-demand-session.md
- name: check-a-subscriber-line-for-sim-swap-and-device-swap-fraud-signa
  slug: gsma-sim-swap-fraud-check
  url: https://artifacts.apis.io/gsma/skills/gsma-sim-swap-fraud-check.md
slug: gsma
tags:
- Telecommunications
- United Kingdom
- Standards
- Trade Association
- Network APIs
- CAMARA
- Open Gateway
- Mobile Network Operators
- Identity Verification
- SIM Swap
- Mobile Money
- eSIM
- 5G
- Fraud Prevention
- Specification
- GSMA
website: https://www.gsma.com/
---
