---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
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
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 213
  human_in_the_loop: 2
  name: MTN Group Agentic Access
  operation_count: 418
  slug: mtn-group-agentic-access
  summary_line: 418 operations · 213 acting · 2 human-in-the-loop
api_count: 111
apis:
- description: Enable remote collection of bills, fees or taxes from consumer and business MoMo wallets. Operations include RequestToPay, invoices, pre-approvals, delivery notification, account balance and account h
  name: MTN MoMo Collection API
  slug: momo-collection
- description: Disburse payments from a business MoMo wallet to consumers or other businesses — salary payments, benefits disbursement and supplier payouts — with deposit, refund, transfer and transaction-status ope
  name: MTN MoMo Disbursements API
  slug: momo-disbursement
- description: Transfer funds into MTN MoMo wallets from remittance originators, including cash transfer, transfer, account balance and account holder validation operations.
  name: MTN MoMo Remittance API
  slug: momo-remittance
- description: Provision sandbox API users and API keys for the MTN MoMo Open API test environment, the self-serve step that lets a developer obtain credentials before calling Collection, Disbursements or Remittance
  name: MTN MoMo Sandbox User Provisioning API
  slug: momo-sandbox-user-provisioning
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: Accessible to Client APP (3PP) - ApiKeyAuth, to subscribe (MO/MT), unsubscribe and push/send message.
  name: MTN Group Accessible to 3PP API
  phrasing_intents:
  - id: ussdNotificationStart
    intent: Subscribe to USSD MO messages
    question: How does my app get USSD messages sent to it by the USSD gateway?
  - id: deleteMessagesUssdSubscriptionBySubscriptionId
    intent: Unsubscribe from USSD MO messages
    question: How do I stop receiving USSD messages I subscribed to?
  - id: sendUSSDRequest
    intent: Send a USSD message to a mobile user
    question: How do I push a USSD menu to a mobile subscriber?
  phrasing_ops: 3
  slug: mtn-group-accessible-to-3pp-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: Used by USSDGW - using ApiKeyAuth, to send MO generated messages to 3PP through MADAPI.
  name: MTN Group Accessible to USSD Gateway API
  phrasing_intents:
  - id: inbound
    intent: Send a USSD message to a 3PP
    question: How does the USSD gateway send a USSD message to a third-party platform?
  phrasing_ops: 1
  slug: mtn-group-accessible-to-ussd-gateway-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: contract
  description: The Activation API from MTN Group — 1 operation(s) for activation.
  name: MTN Group Activation API
  phrasing_intents:
  - id: postBillActivateToken
    intent: Activate a billing token
    question: How do I activate a billing token for a subscription?
  phrasing_ops: 1
  slug: mtn-group-activation-api
- baseURL: https://coe.api.mtn.com/customerManagement/v1
  baseurl_source: contract
  description: The Add User API from MTN Group — 1 operation(s) for add user.
  name: MTN Group Add User API
  phrasing_intents:
  - id: toAddAUser
    intent: Create a user in a portfolio
    question: How do I add a new user to a portfolio with a nickname and credential?
  phrasing_ops: 1
  slug: mtn-group-add-user-api
- baseURL: https://coe.api.mtn.com/customerManagement/v1
  baseurl_source: contract
  description: The Admin Suspend API from MTN Group — 1 operation(s) for admin suspend.
  name: MTN Group Admin Suspend API
  phrasing_intents:
  - id: toDisableASim
    intent: Disable a SIM
    question: How do I suspend a customer's SIM card?
  phrasing_ops: 1
  slug: mtn-group-admin-suspend-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The Adverts API from MTN Group — 3 operation(s) for adverts.
  name: MTN Group Adverts API
  phrasing_intents:
  - id: getAdvertsFeedsWebFeeds
    intent: Get web advert feeds
    question: How do I get web-based advert feeds for a user?
  - id: getAdvertsFeedsSmsFeeds
    intent: Get SMS advert feeds
    question: How do I get SMS advert feeds for a mobile subscriber?
  - id: getAdvertsFeedsPcmFeeds
    intent: Get PCM advert feeds
    question: How do I get PCM audio advert feeds?
  phrasing_ops: 3
  slug: mtn-group-adverts-api
- baseURL: https://api.mtn.com/v1/merchant
  baseurl_source: contract
  description: The Advice Reconcile API from MTN Group — 1 operation(s) for advice reconcile.
  name: MTN Group Advice Reconcile API
  phrasing_intents:
  - id: adviceReconcile
    intent: Purchase airtime or bundles for a merchant
    question: How do I buy airtime or bundles for a merchant?
  phrasing_ops: 1
  slug: mtn-group-advice-reconcile-api
- baseURL: https://api.mtn.com/v1/agents
  baseurl_source: contract
  description: The agents API from MTN Group — 4 operation(s) for agents.
  name: MTN Group Agents API
  phrasing_intents:
  - id: getByAgentId
    intent: Get a field agent's profile
    question: What does a particular MTN field agent's profile contain?
  - id: getByCustomerIdAgentFlag
    intent: Check if a customer is a field agent
    question: Is a given customer ID registered as an MTN field agent?
  - id: patchByAgentIdDevices
    intent: Update an agent's device information
    question: How do I record the IMEI of an agent's Point-of-Sale device?
  - id: addAppInstallationConfirmationDetails
    intent: Submit an agent's app installation details
    question: How do I confirm that an agent installed the agent app?
  phrasing_ops: 4
  slug: mtn-group-agents-api
- baseURL: https://serverRoot/tmf-api/customerBillManagement/v4
  baseurl_source: contract
  description: The appliedCustomerBillingRate API from MTN Group — 2 operation(s) for appliedcustomerbillingrate.
  name: MTN Group Applied Customer Billing Rate API
  phrasing_intents:
  - id: listAppliedCustomerBillingRate
    intent: List applied customer billing rates
    question: Which customer billing rates were applied to my customer's bill?
  - id: retrieveAppliedCustomerBillingRate
    intent: Get an applied customer billing rate
    question: What rate was applied to a specific item on my customer's bill?
  phrasing_ops: 2
  slug: mtn-group-appliedcustomerbillingrate-api
- baseURL: https://api.mtn.com/v1/bss-oauth
  baseurl_source: contract
  description: The auth API from MTN Group — 1 operation(s) for auth.
  name: MTN Group Auth API
  phrasing_intents:
  - id: auth
    intent: Request an OAuth2 access token
    question: How do I get an access token for the MTN API?
  phrasing_ops: 1
  slug: mtn-group-auth-api
- baseURL: https://api.mtn.com/tmf-api/prepaybalancemanagement/v1
  baseurl_source: contract
  description: The Balance Buckets Methods API from MTN Group — 1 operation(s) for balance buckets methods.
  name: MTN Group Balance Buckets Methods API
  phrasing_intents:
  - id: retrieveBuckets
    intent: Get a customer's balance buckets
    question: How much balance does a prepaid customer have in each bucket?
  phrasing_ops: 1
  slug: mtn-group-balance-buckets-methods-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Balance Management API from MTN Group — 1 operation(s) for balance management.
  name: MTN Group Balance Management API
  phrasing_intents:
  - id: postAccountsByRecipientPhoneNumberTopUp
    intent: Top up a subscriber's airtime balance
    question: How do I refill a reseller's subscriber airtime account?
  phrasing_ops: 1
  slug: mtn-group-balance-management-api
- baseURL: https://api.mtn.com/tmf-api/prepaybalancemanagement/v1
  baseurl_source: contract
  description: The BalanceTransfer API from MTN Group — 1 operation(s) for balancetransfer.
  name: MTN Group Balance Transfer API
  phrasing_intents:
  - id: createTransfer
    intent: Transfer balance to a receiver
    question: How do I transfer balance from one party to another?
  phrasing_ops: 1
  slug: mtn-group-balancetransfer-api
- baseURL: https://api.mtn.com/accountDecisioning/v1
  baseurl_source: declared
  description: The banktech API from MTN Group — 1 operation(s) for banktech.
  name: MTN Group Banktech API
  phrasing_intents:
  - id: changeAccountStatus
    intent: Change an overdraft account's status
    question: How do I change the status of a customer's overdraft account?
  phrasing_ops: 1
  slug: mtn-group-banktech-api
- baseURL: https://za.api.mtn.com
  baseurl_source: contract
  description: The Callmeback API from MTN Group — 1 operation(s) for callmeback.
  name: MTN Group Callmeback API
  phrasing_intents:
  - id: callmebackUsingPOST
    intent: Request a callback for a customer
    question: How do I request a callback for a customer who asked for one on IVR?
  phrasing_ops: 1
  slug: mtn-group-callmeback-api
- baseURL: https://za.api.mtn.com/v2
  baseurl_source: contract
  description: The callmeback with geographicLocation API from MTN Group — 1 operation(s) for callmeback with geographiclocation.
  name: MTN Group callmeback with geographicLocation API
  phrasing_intents:
  - id: getGeographicLocationAndPostCallMeBack
    intent: Get a callback location and request a callback
    question: How do I get the geographic location of a customer and request a callback for them?
  phrasing_ops: 1
  slug: mtn-group-callmeback-with-geographiclocation-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Cancel Customer PreApproval API from MTN Group — 1 operation(s) for cancel customer preapproval.
  name: MTN Group Cancel Customer PreApproval API
  phrasing_intents:
  - id: postConsentCancelPreapproval
    intent: Cancel a customer's preapproval
    question: How do I cancel a customer's preapproval request?
  phrasing_ops: 1
  slug: mtn-group-cancel-customer-preapproval-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The capabilityCheck API from MTN Group — 1 operation(s) for capabilitycheck.
  name: MTN Group Capability Check API
  phrasing_intents:
  - id: capabilityCheck
    intent: Check whether a number can receive RCS messages
    question: Can I check whether a customer's number can receive RCS messages before sending one?
  phrasing_ops: 1
  slug: mtn-group-capabilitycheck-api
- baseURL: https://api.mtn.com/tmf-api/productcatalog/v1
  baseurl_source: contract
  description: The catalog API from MTN Group — 2 operation(s) for catalog.
  name: MTN Group Catalog API
  phrasing_intents:
  - id: listCatalog
    intent: Find catalog products by category and business type
    question: Which products in a given category are sellable?
  - id: retrieveCatalog
    intent: Get a product catalog
    question: What are the terms and prices of a product catalog?
  phrasing_ops: 2
  slug: mtn-group-catalog-api
- baseURL: https://api.mtn.com/tmf-api/productcatalog/v1
  baseurl_source: contract
  description: The category API from MTN Group — 1 operation(s) for category.
  name: MTN Group Category API
  phrasing_intents:
  - id: retrieveCategory
    intent: Get a product category
    question: How do I look up a product category by its ID?
  phrasing_ops: 1
  slug: mtn-group-category-api
- baseURL: https://api.mtn.com/accountDecisioning/v1
  baseurl_source: declared
  description: Channel VAS Controller
  name: MTN Group Channel Vas Controller API
  phrasing_intents:
  - id: getLoanAdvanceUsingPOST
    intent: Get a loan advance for a customer
    question: How do I get a loan advance for an MTN customer?
  - id: checkEligibilityUsingGET
    intent: Check a customer's loan eligibility
    question: Is a customer eligible for a loan?
  phrasing_ops: 2
  slug: mtn-group-channel-vas-controller-api
- baseURL: https://api.mtn.com/v1/messages
  baseurl_source: contract
  description: The Communication API from MTN Group — 4 operation(s) for communication.
  name: MTN Group Communication API
  phrasing_intents:
  - id: sendSMS
    intent: Send an SMS to a mobile number
    question: How do I send a text message to a customer's phone number?
  - id: RetrieveSMSResponses
    intent: Receive incoming SMS responses
    question: How do I pull back the text messages my app received from users?
  - id: GetSMSStatus
    intent: Check the delivery status of an SMS
    question: Has the SMS I sent been delivered to the recipient?
  - id: registerCallback
    intent: Register a callback endpoint for incoming SMS
    question: How do I get incoming SMS messages sent to my app's short code?
  - id: deregisterCallback
    intent: Remove an incoming SMS callback listener
    question: How do I stop receiving incoming SMS notifications?
  phrasing_ops: 5
  slug: mtn-group-communication-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The communicationMessage API from MTN Group — 4 operation(s) for communicationmessage.
  name: MTN Group Communication Message API
  phrasing_intents:
  - id: createInboundMessage
    intent: Create an inbound chat message
    question: How do I create an inbound communication message from a chat?
  - id: UploadMedia
    intent: Upload media to a chat
    question: How do I upload a photo or video to a chat?
  - id: SendMessageWithMediaReference
    intent: Send a chat message with media
    question: How do I send a text message with an image in it to a chat contact?
  - id: createCommunicationMessage
    intent: Create a communication message
    question: How do I send a communication message to a customer?
  phrasing_ops: 4
  slug: mtn-group-communicationmessage-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Consent API from MTN Group — 2 operation(s) for consent.
  name: MTN Group Consent API
  phrasing_intents:
  - id: Consent_post_receiveUserConsentFromUssd_paymentsussdconsent
    intent: Process USSD user consent for a payment
    question: How does a user confirm a payment by USSD?
  - id: Consent_post_receiveUserConsentFromSms_paymentssmsconsent
    intent: Process SMS user consent for a payment
    question: How do I confirm a payment request received by SMS?
  phrasing_ops: 2
  slug: mtn-group-consent-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: Consent Validation Implementation to confirm user consent
  name: MTN Group Consent Validation API
  phrasing_intents:
  - id: consentValidation
    intent: Confirm a subscriber's consent
    question: How do I confirm a customer's consent for a USSD or SMS message?
  phrasing_ops: 1
  slug: mtn-group-consent-validation-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Content Push API from MTN Group — 2 operation(s) for content push.
  name: MTN Group Content Push API
  phrasing_intents:
  - id: postContentsPushes
    intent: Push content to a customer via a target system
    question: How do I push content to a customer's phone through a target system?
  - id: postWigPush
    intent: Send WIG push content via Invigo
    question: Can I push WML content to a customer through Invigo?
  phrasing_ops: 2
  slug: mtn-group-content-push-api
- baseURL: https://coe.api.mtn.com/customerManagement/v1
  baseurl_source: contract
  description: The Create Customer API from MTN Group — 1 operation(s) for create customer.
  name: MTN Group Create Customer API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I create a customer record with a name and engaged party?
  phrasing_ops: 1
  slug: mtn-group-create-customer-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Create Customer PreApproval API from MTN Group — 1 operation(s) for create customer preapproval.
  name: MTN Group Create Customer PreApproval API
  phrasing_intents:
  - id: postConsentPreapproval
    intent: Request a customer preapproval
    question: How do I preapprove a customer's future debit?
  phrasing_ops: 1
  slug: mtn-group-create-customer-preapproval-api
- baseURL: https://coe.api.mtn.com/customerManagement/v1
  baseurl_source: contract
  description: The Customer Attribute API from MTN Group — 1 operation(s) for customer attribute.
  name: MTN Group Customer Attribute API
  phrasing_intents:
  - id: partiallyUpdateTheAttributeOfACustomer
    intent: Update a customer's attribute
    question: How do I change a characteristic of an existing customer?
  phrasing_ops: 1
  slug: mtn-group-customer-attribute-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: contract
  description: The Customer Characteristics API from MTN Group — 1 operation(s) for customer characteristics.
  name: MTN Group Customer Characteristics API
  phrasing_intents:
  - id: putCustomersByCustomerIdSetLang
    intent: Set a customer's language preference
    question: How do I change the language a customer sees in the app?
  phrasing_ops: 1
  slug: mtn-group-customer-characteristics-api
- baseURL: https://api.mtn.com/v1/kycVerification
  baseurl_source: contract
  description: The Customer KYC API from MTN Group — 7 operation(s) for customer kyc.
  name: MTN Group Customer KYC API
  phrasing_intents:
  - id: getCustomers
    intent: Verify KYC for a batch of BVNs
    question: Can I check the KYC records of several BVNs in one request?
  - id: postCustomers
    intent: Verify KYC for many customers at once
    question: How do I bulk-verify KYC records for a batch of my customers against MTN's records?
  - id: postCustomersByCustomerId
    intent: Verify one customer's KYC against MTN's records
    question: How do I confirm a single customer's identity matches their KYC details stored on MTN?
  - id: getCustomersByCustomerId
    intent: Check if a mobile number is active
    question: Is a customer's MSISDN active on the bank?
  - id: postCustomersByCustomerIdKycScore
    intent: Score one customer's KYC match
    question: Can I get a percentage score on how well a customer's details match MTN's records?
  - id: postCustomersByCustomerIdNameScore
    intent: Score a customer's name match
    question: Can I score how well a customer's name matches MTN's records?
  - id: postCustomersByCustomerIdAddressScore
    intent: Score a customer's address match
    question: Can I score how well a customer's address matches MTN's records?
  - id: postCustomersByCustomerIdBiometricVerify
    intent: Verify a customer with biometric data
    question: How do I submit a face or fingerprint match for a customer?
  phrasing_ops: 9
  slug: mtn-group-customer-kyc-api
- baseURL: https://api.mtn.com/v1/mobile
  baseurl_source: contract
  description: The Customer Mobile Carrier Data API from MTN Group — 2 operation(s) for customer mobile carrier data.
  name: MTN Group Customer Mobile Carrier Data API
  phrasing_intents:
  - id: getSubscribersBySubscriberIdSimswapDate
    intent: Get when a subscriber last swapped SIM
    question: When did a customer last swap their SIM card?
  - id: getSubscribersBySubscriberIdSimswapDateIndicator
    intent: Get the SIM swap date indicator
    question: What does the SIM swap date indicator tell me about a subscriber?
  phrasing_ops: 2
  slug: mtn-group-customer-mobile-carrier-data-api
- baseURL: https://za.api.mtn.com/customerPromotion/v1
  baseurl_source: contract
  description: The Customer Promotion API from MTN Group — 3 operation(s) for customer promotion.
  name: MTN Group Customer Promotion API
  phrasing_intents:
  - id: getTbdPromo
    intent: Get a promotion
    question: What promotion is currently running?
  - id: getUserProfile
    intent: Check a customer's eligibility
    question: Is a customer eligible for the recharge and Win campaign?
  - id: postOptin
    intent: Opt a customer in or out of a campaign
    question: How do I opt a customer into a campaign?
  phrasing_ops: 3
  slug: mtn-group-customer-promotion-api
- baseURL: https://serverRoot/tmf-api/customerBillManagement/v4
  baseurl_source: contract
  description: The customerBillOnDemand API from MTN Group — 2 operation(s) for customerbillondemand.
  name: MTN Group Customer Bill On Demand API
  phrasing_intents:
  - id: listCustomerBillOnDemand
    intent: List on-demand customer bills
    question: Which on-demand customer bills are on file for my customers?
  - id: createCustomerBillOnDemand
    intent: Create a customer bill on demand
    question: How do I generate a one-off bill for a customer before the cycle?
  - id: retrieveCustomerBillOnDemand
    intent: Get an on-demand customer bill by ID
    question: What does one specific on-demand bill contain?
  phrasing_ops: 3
  slug: mtn-group-customerbillondemand-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The CustomerTransferService API from MTN Group — 3 operation(s) for customertransferservice.
  name: MTN Group Customer Transfer Service API
  phrasing_intents:
  - id: CustomerTransferService_post_transfer_customerssenderMsisd
    intent: Transfer airtime or data to another customer
    question: How do I send airtime or data from my MTN number to a friend?
  - id: CustomerTransferService_get_transactionStatus_customerstransaction
    intent: Check a transfer transaction's status
    question: Has my airtime transfer been completed?
  - id: CustomerTransferService_post_handleConsentNotification_notification
    intent: Report a user's consent response
    question: How do I send a user's consent to a transfer back to the service?
  phrasing_ops: 3
  slug: mtn-group-customertransferservice-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: contract
  description: The Deactivation API from MTN Group — 1 operation(s) for deactivation.
  name: MTN Group Deactivation API
  phrasing_intents:
  - id: putBillDeactivateToken
    intent: Deactivate a billing content token
    question: How do I deactivate a billing content token so a service stops billing?
  phrasing_ops: 1
  slug: mtn-group-deactivation-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: contract
  description: The Debit API from MTN Group — 1 operation(s) for debit.
  name: MTN Group Debit API
  phrasing_intents:
  - id: postBillDebit
    intent: Debit a customer's token for content
    question: How do I bill a customer for a digital content token?
  phrasing_ops: 1
  slug: mtn-group-debit-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Device Information API from MTN Group — 1 operation(s) for device information.
  name: MTN Group Device Information API
  phrasing_intents:
  - id: DeviceInformation_get_getDeviceSpecification_deviceinformationdev
    intent: Get device information by ID
    question: How do I look up a device's details from its device ID?
  phrasing_ops: 1
  slug: mtn-group-device-information-api
- baseURL: https://api.mtn.com/v1/devices
  baseurl_source: contract
  description: The Device Swap API API from MTN Group — 2 operation(s) for device swap api.
  name: MTN Group Device Swap API
  phrasing_intents:
  - id: postDeviceSwap
    intent: Check if a subscriber's IMEI changed
    question: Has the device linked to this MSISDN changed in the last 30 days?
  - id: getDeviceSwapById
    intent: Get the latest device change for a number
    question: When was the last device change for this MSISDN?
  phrasing_ops: 2
  slug: mtn-group-device-swap-api-api
- baseURL: https://mtn.com/tmf-api/document/v4
  baseurl_source: contract
  description: The document API from MTN Group — 2 operation(s) for document.
  name: MTN Group Document API
  phrasing_intents:
  - id: retrieveDocument
    intent: Download a document by ID
    question: How do I download a specific document by its ID?
  - id: patchDocument
    intent: Partially update a document
    question: Can I change just the name or type of an existing document?
  - id: listDocument
    intent: List documents matching a query
    question: Which documents match a given query text?
  - id: createDocument
    intent: Create a document
    question: How do I create a new document with a name and type?
  phrasing_ops: 4
  slug: mtn-group-document-api
- baseURL: https://za.api.mtn.com/v1
  baseurl_source: contract
  description: The Employee Leaves API from MTN Group — 1 operation(s) for employee leaves.
  name: MTN Group Employee Leaves API
  phrasing_intents:
  - id: getLeaveBalance
    intent: Get an employee's leave balance
    question: How many leave days does an employee have left?
  phrasing_ops: 1
  slug: mtn-group-employee-leaves-api
- baseURL: https://serverRoot/tmf-api/event/v4
  baseurl_source: contract
  description: The event API from MTN Group — 2 operation(s) for event.
  name: MTN Group Event API
  phrasing_intents:
  - id: listEvent
    intent: List events in a topic
    question: What events have been published to a topic?
  - id: createEvent
    intent: Publish an event to a topic
    question: How do I publish a notification to a topic?
  - id: retrieveEvent
    intent: Get an event from a topic
    question: How do I read one event from a topic?
  phrasing_ops: 3
  slug: mtn-group-event-api
- baseURL: https://api.mtn.com/v1/eec
  baseurl_source: contract
  description: The GENEYSIS-EEC-TOKENS API from MTN Group — 1 operation(s) for geneysis-eec-tokens.
  name: MTN Group GENEYSIS EEC TOKENS API
  phrasing_intents:
  - id: geteecTokensFromDBUsingGet
    intent: Get a customer's eec tokens
    question: How do I look up the eec tokens for a mobile number in a country?
  phrasing_ops: 1
  slug: mtn-group-geneysis-eec-tokens-api
- baseURL: https://api.mtn.com/v1/oauth
  baseurl_source: contract
  description: The Get access token API from MTN Group — 1 operation(s) for get access token.
  name: MTN Group Get access token API
  phrasing_intents:
  - id: postAccessToken
    intent: Request an access token for MADAPI
    question: How do I get an access token for the MADAPI endpoints?
  phrasing_ops: 1
  slug: mtn-group-get-access-token-api
- baseURL: https://serverRoot/tmf-api/event/v4
  baseurl_source: contract
  description: The hub API from MTN Group — 2 operation(s) for hub.
  name: MTN Group Hub API
  phrasing_intents:
  - id: listHub
    intent: List hubs on a topic
    question: Which hubs are listening on a given topic?
  - id: createHub
    intent: Create a hub on a topic
    question: How do I register a callback that gets notified when a topic changes?
  - id: retrieveHub
    intent: Get a hub on a topic
    question: What callback and filter does a specific hub have?
  - id: deleteHub
    intent: Delete a hub on a topic
    question: How do I stop a hub from receiving notifications?
  phrasing_ops: 4
  slug: mtn-group-hub-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The Incident ticket API from MTN Group — 1 operation(s) for incident ticket.
  name: MTN Group Incident ticket API
  phrasing_intents:
  - id: postIncident
    intent: Create an incident ticket
    question: How do I create a new incident ticket in ServiceNow from a Remedy ticket?
  - id: putIncident
    intent: Update an existing incident ticket
    question: How do I change the impact or urgency of an incident already synced between ServiceNow and Remedy?
  phrasing_ops: 2
  slug: mtn-group-incident-ticket-api
- baseURL: https://api.mtn.com/party/v1
  baseurl_source: contract
  description: The individual API from MTN Group — 2 operation(s) for individual.
  name: MTN Group Individual API
  phrasing_intents:
  - id: listIndividual
    intent: Find an individual customer
    question: How do I find an individual customer by their MSISDN?
  - id: retrieveIndividual
    intent: Look up an individual by ID
    question: How do I find an individual customer's record when I have their ID?
  phrasing_ops: 2
  slug: mtn-group-individual-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Kyc API from MTN Group — 2 operation(s) for kyc.
  name: MTN Group Kyc API
  phrasing_intents:
  - id: Kyc_post_initiateKycWithConsentRequest_customerId
    intent: Start KYC with consent for a customer
    question: How do I kick off a KYC process with a customer's consent for identity verification?
  - id: Kyc_post_getConsentByMsisdn_consents
    intent: Get a customer's consent by phone number
    question: What consent has a customer given, looked up by their phone number?
  phrasing_ops: 2
  slug: mtn-group-kyc-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The license-aggregator-controller API from MTN Group — 2 operation(s) for license-aggregator-controller.
  name: MTN Group License Aggregator Controller API
  phrasing_intents:
  - id: createLicense
    intent: Create a license for a target system
    question: How do I create a license for a specific target system?
  - id: esetGetLicense
    intent: Get a license by ID
    question: What are the details of a license I created?
  - id: updateLicense
    intent: Update a license
    question: Can I change the end date on an existing license?
  phrasing_ops: 3
  slug: mtn-group-license-aggregator-controller-api
- baseURL: https://api.mtn.com/v1/customerManagement
  baseurl_source: contract
  description: The Link Accounts API from MTN Group — 1 operation(s) for link accounts.
  name: MTN Group Link Accounts API
  phrasing_intents:
  - id: postMomoTier0ByIdLinkAccount
    intent: Link a new wallet to an existing account
    question: How do I link a newly created MoMo wallet to an existing extended account holder?
  phrasing_ops: 1
  slug: mtn-group-link-accounts-api
- baseURL: http://api.mtn.com/tmf-api/loyaltyManagement/v1
  baseurl_source: contract
  description: The Loyalty Balance API from MTN Group — 1 operation(s) for loyalty balance.
  name: MTN Group Loyalty Balance API
  phrasing_intents:
  - id: ListMemberBalances
    intent: Get a member's loyalty balance
    question: What is a member's current loyalty balance?
  - id: UpdateMemberBalance
    intent: Update a member's loyalty balance
    question: How do I change a member's loyalty balance?
  phrasing_ops: 2
  slug: mtn-group-loyalty-balance-api
- baseURL: http://api.mtn.com/tmf-api/loyaltyManagement/v1
  baseurl_source: contract
  description: The Loyalty Burn API from MTN Group — 1 operation(s) for loyalty burn.
  name: MTN Group Loyalty Burn API
  phrasing_intents:
  - id: ListBurnTransactions
    intent: List a member's loyalty burn history
    question: Which loyalty points has a member redeemed over time?
  - id: BurnLoyaltyBalance
    intent: Redeem a member's loyalty points
    question: How do I redeem a loyalty member's points for a catalogue item?
  phrasing_ops: 2
  slug: mtn-group-loyalty-burn-api
- baseURL: http://api.mtn.com/tmf-api/loyaltyManagement/v1
  baseurl_source: contract
  description: The Loyalty Member API from MTN Group — 2 operation(s) for loyalty member.
  name: MTN Group Loyalty Member API
  phrasing_intents:
  - id: CreateMember
    intent: Create a loyalty program member
    question: How do I add a new customer to a loyalty program?
  - id: DeleteMember
    intent: Delete a loyalty program member
    question: How do I remove a customer from a loyalty program?
  phrasing_ops: 2
  slug: mtn-group-loyalty-member-api
- baseURL: http://api.mtn.com/v1/loyaltyManagement
  baseurl_source: contract
  description: The Loyalty Program Product API from MTN Group — 2 operation(s) for loyalty program product.
  name: MTN Group Loyalty Program Product API
  phrasing_intents:
  - id: ListProducts
    intent: List a member's loyalty program products
    question: Which loyalty program products does a member hold?
  - id: GetProduct
    intent: Get one loyalty program product
    question: What are the details of a specific loyalty program product for a member?
  phrasing_ops: 2
  slug: mtn-group-loyalty-program-product-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: contract
  description: The Member Summary API from MTN Group — 1 operation(s) for member summary.
  name: MTN Group Member Summary API
  phrasing_intents:
  - id: getCustomersByCustomerIdSummary
    intent: Get a member's summary profile
    question: How do I get the member summary for an account holder?
  phrasing_ops: 1
  slug: mtn-group-member-summary-api
- baseURL: https://api.mtn.com/v1/customerManagement
  baseurl_source: contract
  description: The MoMo API from MTN Group — 1 operation(s) for momo.
  name: MTN Group Mo Mo API
  phrasing_intents:
  - id: postMomoTier0Registration
    intent: Register a customer on MoMo Tier 0
    question: How do I register a new customer on MoMo Tier 0?
  phrasing_ops: 1
  slug: mtn-group-momo-api
- baseURL: http://api.mtn.com/v1
  baseurl_source: contract
  description: The monitor API from MTN Group — 2 operation(s) for monitor.
  name: MTN Group Monitor API
  phrasing_intents:
  - id: listMonitor
    intent: List service activation monitors
    question: Which service activation monitors are running?
  - id: retrieveMonitor
    intent: Get a service activation monitor
    question: What is the status of a specific service activation monitor?
  phrasing_ops: 2
  slug: mtn-group-monitor-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The netflix-integration-controller API from MTN Group — 4 operation(s) for netflix-integration-controller.
  name: MTN Group Netflix Integration Controller API
  phrasing_intents:
  - id: netflixIntegrationDeleteReq
    intent: Delete a Netflix subscriber
    question: How do I remove a Netflix subscriber and handle entitlement cancellation?
  - id: netflixIntegrationUpgrade
    intent: Upgrade a Netflix service
    question: How do I upgrade a Netflix subscription for a customer?
  - id: netflixIntegrationEnroll
    intent: Enroll a customer in Netflix
    question: How do I provision a new Netflix subscription for a customer?
  - id: bokuCallBack
    intent: Handle a Boku entitlement callback
    question: How does the third-party provider notify us when a Netflix entitlement is granted?
  - id: callBack
    intent: Handle a bundle entitlement callback
    question: How do I process an entitlement callback from the bundle service?
  phrasing_ops: 5
  slug: mtn-group-netflix-integration-controller-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: Send Notifications
  name: MTN Group Notifications API
  phrasing_intents:
  - id: notification3PPByIdUsingPOST
    intent: Send a notification to a 3PP by ID
    question: How do I send a notification to a third-party payment processor by its ID?
  - id: notification3PPByNameAndCodeAndnotificonTypeUsingPOST
    intent: Send a notification to a 3PP by name, code and type
    question: How do I send a notification to a third-party system by its name, code and notification type?
  phrasing_ops: 2
  slug: mtn-group-notifications-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The NumberRecycleService API from MTN Group — 1 operation(s) for numberrecycleservice.
  name: MTN Group Number Recycle Service API
  phrasing_intents:
  - id: NumberRecycleService_post_customerSimRecycleStatus_customersrecycleStat
    intent: Check a customer's SIM registration status
    question: Has a customer's SIM been registered yet?
  phrasing_ops: 1
  slug: mtn-group-numberrecycleservice-api
- baseURL: https://api.mtn.com/party/v1
  baseurl_source: contract
  description: The organization API from MTN Group — 2 operation(s) for organization.
  name: MTN Group Organization API
  phrasing_intents:
  - id: listOrganization
    intent: List organizations in a country
    question: Which organizations exist in a given country?
  - id: retrieveOrganization
    intent: Get an organization by ID
    question: How do I look up one organization by its ID?
  phrasing_ops: 2
  slug: mtn-group-organization-api
- baseURL: https://serverRoot/tmf-api/digitalIdentityManagement/v4
  baseurl_source: contract
  description: The Organizations API from MTN Group — 3 operation(s) for organizations.
  name: MTN Group Organizations API
  phrasing_intents:
  - id: postOrganizationsByIdInvitations
    intent: Invite a user to an organization
    question: How do I invite someone to join my organization?
  - id: getOrganizationsByIdInvitations
    intent: List invitations sent to an organization
    question: Who has been invited to join my organization?
  - id: deleteOrganizationsByIdInvitationsByInvitationId
    intent: Revoke an organization invitation
    question: Can I cancel an invitation sent to an organization?
  - id: postOrganizationsByIdMembersRolesByUserId
    intent: Assign roles to an organization member
    question: How do I give someone roles in my organization?
  - id: deleteOrganizationsByIdMembersRolesByUserId
    intent: Remove roles from an organization member
    question: How do I take roles away from someone in my organization?
  phrasing_ops: 5
  slug: mtn-group-organizations-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The OTP API from MTN Group — 2 operation(s) for otp.
  name: MTN Group OTP API
  phrasing_intents:
  - id: postConsentByCustomerIdGenerateotp
    intent: Generate an OTP for a customer
    question: How do I send a one-time code to a customer for consent?
  - id: postConsentByCustomerIdVerifyotp
    intent: Verify a customer's OTP
    question: How do I check that a customer entered the right code?
  phrasing_ops: 2
  slug: mtn-group-otp-api
- baseURL: https://api.mtn.com/digitalPartners/v1
  baseurl_source: contract
  description: The partners API from MTN Group — 2 operation(s) for partners.
  name: MTN Group Partners API
  phrasing_intents:
  - id: listOrganization
    intent: Find a partner organization
    question: Which partner organization is linked to a given customer?
  - id: createOrganization
    intent: Create a partner organization
    question: How do I register a new partner organization?
  - id: retrieveOrganization
    intent: Get a partner organization
    question: What are the details of one partner organization?
  - id: patchOrganization
    intent: Update a partner organization
    question: How do I change the contact medium of a partner?
  phrasing_ops: 4
  slug: mtn-group-partners-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The partyAccount API from MTN Group — 1 operation(s) for partyaccount.
  name: MTN Group Party Account API
  phrasing_intents:
  - id: retrievePartyAccount
    intent: Look up a party account
    question: How do I find a customer's party account by ID?
  phrasing_ops: 1
  slug: mtn-group-partyaccount-api
- baseURL: https://api.mtn.com/partyInteraction/v1
  baseurl_source: contract
  description: The partyInteraction API from MTN Group — 1 operation(s) for partyinteraction.
  name: MTN Group Party Interaction API
  phrasing_intents:
  - id: createPartyInteraction
    intent: Log a customer interaction
    question: How do I record a call or chat a customer had with an agent?
  phrasing_ops: 1
  slug: mtn-group-partyinteraction-api
- baseURL: https://za.api.mtn.com/v1/riskManagement
  baseurl_source: contract
  description: The partyRoleRiskAssessment API from MTN Group — 8 operation(s) for partyroleriskassessment.
  name: MTN Group Party Role Risk Assessment API
  phrasing_intents:
  - id: postPartyRoleRiskAssessmentCreateApplication
    intent: Create a party role risk assessment application
    question: How do I start a new party role risk assessment for a merchant?
  - id: postPartyRoleRiskAssessmentFraudRiskAssessment
    intent: Run a fraud risk check on an application
    question: How do I run a watchlist or device fraud check on an existing application?
  - id: postPartyRoleRiskAssessmentFullVet
    intent: Request a full vet for an application
    question: How do I escalate an application to a full vet?
  - id: postPartyRoleRiskAssessmentAffordability
    intent: Check an application's affordability
    question: Can I check whether an applicant can afford a product before proceeding?
  - id: getPartyRoleRiskAssessmentAvs
    intent: Get an AVS decision for an application
    question: What did the AVS check decide for an application?
  - id: postPartyRoleRiskAssessmentOrderVet
    intent: Request an order vet
    question: How do I vet the order details of an application?
  - id: getPartyRoleRiskAssessmentNtu
    intent: Confirm the customer didn't continue with the order
    question: What do I call if an order is cancelled before a full vet?
  - id: getPartyRoleRiskAssessmentQuery
    intent: Query a party role risk assessment
    question: Can I look up a party role risk assessment by application ID?
  phrasing_ops: 8
  slug: mtn-group-partyroleriskassessment-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Payment API from MTN Group — 13 operation(s) for payment.
  name: MTN Group Payment API
  phrasing_intents:
  - id: Payment_post_generatePaymentLink_paymentlink
    intent: Generate a payment link for a customer
    question: How do I give a customer a link to pay a bill?
  - id: Payment_post_setPaymentPromise_paymentagreement
    intent: Set up a payment promise agreement
    question: How do I let a customer pay a bill in installments?
  - id: Payment_post_reversePayment_reversepayment
    intent: Reverse a payment transaction
    question: How do I reverse a payment that went wrong?
  - id: Payment_post_payment
    intent: Pay a service provider
    question: How do I pay a service provider from my account?
  - id: Payment_post_merchantPayment_merchantpayment
    intent: Pay a merchant
    question: How do I pay a merchant service provider?
  - id: Payment_get_getPaymentTransactionStatus_correlatorIdtransact
    intent: Check a payment transaction's status
    question: Has my payment gone through yet?
  - id: Payment_get_updatePaymentStatus_statustransactionid
    intent: Mark a payment as processed
    question: How do I mark a payment as processed after it's done?
  - id: Payment_get_getPaymentByTransactionId_detailstransactionid
    intent: Get a payment's details
    question: What are the full details of a payment transaction?
  phrasing_ops: 13
  slug: mtn-group-payment-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The payment methods API from MTN Group — 2 operation(s) for payment methods.
  name: MTN Group payment methods API
  phrasing_intents:
  - id: retrievePaymentMethods
    intent: List a customer's payment methods
    question: Which bank accounts are on file for a customer?
  - id: deletePaymentMethod
    intent: Delete a customer's payment method
    question: How do I remove a bank account from a customer's payment methods?
  - id: updatePaymentMethod
    intent: Update a customer's bank payment method
    question: How do I change the bank account on a customer's debit order?
  phrasing_ops: 3
  slug: mtn-group-payment-methods-api
- baseURL: https://api.mtn.com/customerPinManagement/v2
  baseurl_source: contract
  description: The PIN API from MTN Group — 2 operation(s) for pin.
  name: MTN Group PIN API
  phrasing_intents:
  - id: createCutomerPin
    intent: Create a customer's PIN
    question: How do I set a PIN for a new customer?
  - id: validateCutomerPin
    intent: Validate a customer's PIN
    question: How do I check that a customer's PIN is correct?
  - id: changeCutomerPin
    intent: Change a customer's PIN
    question: How do I change a customer's PIN?
  - id: resetCutomerPin
    intent: Reset a customer's PIN
    question: How do I reset a customer's PIN after they forgot it?
  - id: chanageSecurityQnACutomerPin
    intent: Update a customer's security answer on their PIN profile
    question: How do I update the security answer stored on a customer's PIN profile?
  - id: getProfileDetails
    intent: Get a customer's PIN profile
    question: What PIN profile details are stored for a customer?
  phrasing_ops: 6
  slug: mtn-group-pin-api
- baseURL: https://za.api.mtn.com/insurance
  baseurl_source: contract
  description: The Policy API from MTN Group — 1 operation(s) for policy.
  name: MTN Group Policy API
  phrasing_intents:
  - id: Application
    intent: Create policies from a quote
    question: How do I turn a quote into actual insurance policies?
  phrasing_ops: 1
  slug: mtn-group-policy-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: contract
  description: The Premiums API from MTN Group — 1 operation(s) for premiums.
  name: MTN Group Premiums API
  phrasing_intents:
  - id: postCustomersByCustomerIdPlans
    intent: Request a customer's premium for a product
    question: How do I request a premium payment for a customer's product?
  phrasing_ops: 1
  slug: mtn-group-premiums-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Process Operations API from MTN Group — 6 operation(s) for process operations.
  name: MTN Group Process Operations API
  phrasing_intents:
  - id: BookingAvailability
    intent: Check booking availability for a customer
    question: Is a delivery slot available for a cardholder in a given suburb?
  - id: ExternalBooking
    intent: Submit a delivery booking
    question: How do I book a cardholder's delivery at an address or branch?
  - id: BookingUpdate
    intent: View a cardholder's booking
    question: Can I pull up a booking using the cardholder's ID or passport number?
  - id: CancelBooking
    intent: Cancel a booking
    question: How do I cancel a delivery booking?
  - id: TrackBooking
    intent: Track bookings by status or field value
    question: Which bookings were requested within the last week?
  - id: UpdateBooking
    intent: Validate a booking as an administrator
    question: How does an administrator validate a booking?
  phrasing_ops: 6
  slug: mtn-group-process-operations-api
- baseURL: https://serverRoot/tmf-api/productInventory/v4
  baseurl_source: contract
  description: The product API from MTN Group — 2 operation(s) for product.
  name: MTN Group Product API
  phrasing_intents:
  - id: listProduct
    intent: List a customer's product subscriptions
    question: Which products does a customer have active subscriptions to?
  - id: retrieveProduct
    intent: Get a product instance
    question: How do I look up one product instance by ID?
  phrasing_ops: 2
  slug: mtn-group-product-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Productivity Report API from MTN Group — 1 operation(s) for productivity report.
  name: MTN Group Productivity Report API
  phrasing_intents:
  - id: getAnalyticsRptByIdProductivity
    intent: Get a retailer's productivity report
    question: How do I see a retailer's productivity metrics over a period?
  phrasing_ops: 1
  slug: mtn-group-productivity-report-api
- baseURL: https://api.mtn.com/v1/g2m
  baseurl_source: contract
  description: The productOffering API from MTN Group — 1 operation(s) for productoffering.
  name: MTN Group Product Offering API
  phrasing_intents:
  - id: getDealsResponseUsingGET
    intent: Look up product deals
    question: Which product deals are available for a given product?
  phrasing_ops: 1
  slug: mtn-group-productoffering-api
- baseURL: https://api.mtn.com/tmf-api/productordering/v1
  baseurl_source: contract
  description: The productOrder API from MTN Group — 2 operation(s) for productorder.
  name: MTN Group Product Order API
  phrasing_intents:
  - id: createProductOrder
    intent: Place a product order
    question: How do I order a product through the product order API?
  - id: retrieveProductOrder
    intent: Get a product order
    question: What is the status of a product order I placed?
  - id: deleteProductOrder
    intent: Delete a product order
    question: How do I cancel a product order?
  phrasing_ops: 3
  slug: mtn-group-productorder-api
- baseURL: https://api.mtn.com/v3
  baseurl_source: contract
  description: The products API from MTN Group — 13 operation(s) for products.
  name: MTN Group Products API
  phrasing_intents:
  - id: getProducts
    intent: List products available to a 3PP
    question: Which products are available to my 3PP account?
  - id: getProductsByCustomerId
    intent: List products a customer can buy
    question: What products can a specific customer buy?
  - id: getProductsByCustomerIdByProductId
    intent: Get a product's price for a customer
    question: How much does a particular product cost a customer?
  - id: getProductsByCustomerIdEligibilityByProductId
    intent: Check if a customer can buy a product
    question: Is a customer eligible to buy a specific product?
  - id: postProductsByCustomerIdBlacklistByProductId
    intent: Blacklist a customer from a product
    question: How do I stop a customer from buying a product?
  - id: postProductsByCustomerIdDormant
    intent: Make a customer dormant for a product
    question: How do I make a customer dormant for a product?
  - id: getProductCategory
    intent: List product categories for a customer
    question: What product categories exist for a subscriber?
  - id: getOffers
    intent: List eligible offers for a customer
    question: Which offers are eligible for a customer?
  phrasing_ops: 13
  slug: mtn-group-products-api
- baseURL: https://api.mtn.com/v1/datashare
  baseurl_source: contract
  description: The Provider API from MTN Group — 3 operation(s) for provider.
  name: MTN Group Provider API
  phrasing_intents:
  - id: postProvidersByProviderMsisdn
    intent: Add a consumer to a data share bundle
    question: How do I let a customer use my internet share bundle?
  - id: deleteProvidersByProviderMsisdn
    intent: Stop data sharing for a consumer
    question: How do I stop a customer from using my data share bundle?
  - id: patchProvidersByProviderMsisdn
    intent: Change a consumer's data limit
    question: Can I raise or lower the data limit on a consumer's share bundle?
  - id: postProvidersByProviderMsisdnActivate
    intent: Activate a data sharing plan
    question: How do I activate a data sharing bundle for a customer?
  - id: getProvidersByProviderMsisdnActivate
    intent: List consumers on a data share bundle
    question: Which customers are using my data share bundle?
  - id: getProvidersByProviderMsisdnEligibility
    intent: Check if a number is a data share provider
    question: Is a given number eligible to be a data share provider?
  phrasing_ops: 6
  slug: mtn-group-provider-api
- baseURL: https://api.mtn.com/v1/merchant
  baseurl_source: contract
  description: The Purchase API from MTN Group — 1 operation(s) for purchase.
  name: MTN Group Purchase API
  phrasing_intents:
  - id: purchase
    intent: Buy airtime or bundles for a customer
    question: How do I top up a customer's airtime with a specific amount?
  phrasing_ops: 1
  slug: mtn-group-purchase-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Query By Data API from MTN Group — 1 operation(s) for query by data.
  name: MTN Group Query By Data API
  phrasing_intents:
  - id: QueryLogbackFailure
    intent: Query a logback failure
    question: How do I check whether a logback failure occurred on a target URL?
  phrasing_ops: 1
  slug: mtn-group-query-by-data-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Query By Transaction ID API from MTN Group — 1 operation(s) for query by transaction id.
  name: MTN Group Query By Transaction ID API
  phrasing_intents:
  - id: QueryLogbackByTransactionID
    intent: Look up a logback by transaction ID
    question: Can I find the logback record for a specific transaction?
  phrasing_ops: 1
  slug: mtn-group-query-by-transaction-id-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Query logback by targetURL and country code API from MTN Group — 1 operation(s) for query logback by targeturl and country code.
  name: MTN Group Query logback by targetURL and country code API
  phrasing_intents:
  - id: QueryLogbackByTargetURLAndCountryCode
    intent: Query logback failures by target URL and country
    question: Why did a request to a target URL fail in a given country?
  phrasing_ops: 1
  slug: mtn-group-query-logback-by-targeturl-and-country-code-api
- baseURL: https://za.api.mtn.com/insurance
  baseurl_source: contract
  description: The Quotation API from MTN Group — 1 operation(s) for quotation.
  name: MTN Group Quotation API
  phrasing_intents:
  - id: Quotation
    intent: Request a life insurance quotation
    question: How do I get a life insurance quote for a customer?
  phrasing_ops: 1
  slug: mtn-group-quotation-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: contract
  description: The Receiving SMS API from MTN Group — 1 operation(s) for receiving sms.
  name: MTN Group Receiving SMS API
  phrasing_intents:
  - id: getMessagesSmsInboundRegistrationsByRequestIdMessages
    intent: List received SMS messages for a short code
    question: Which SMS messages were received on a short code?
  phrasing_ops: 1
  slug: mtn-group-receiving-sms-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Reference Data Operations API from MTN Group — 3 operation(s) for reference data operations.
  name: MTN Group Reference Data Operations API
  phrasing_intents:
  - id: Province
    intent: List provinces for delivery booking
    question: Which provinces can I schedule deliveries to?
  - id: Town
    intent: List towns for delivery booking
    question: Which towns are available for delivery booking?
  - id: Suburb
    intent: Find suburbs for delivery booking
    question: How do I find suburbs for a division code?
  phrasing_ops: 3
  slug: mtn-group-reference-data-operations-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: contract
  description: The Refund API from MTN Group — 1 operation(s) for refund.
  name: MTN Group Refund API
  phrasing_intents:
  - id: postBillRefund
    intent: Refund a subscriber's token bill
    question: Can I refund a subscriber's DCB or ad hoc token bill?
  phrasing_ops: 1
  slug: mtn-group-refund-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Reporting API from MTN Group — 1 operation(s) for reporting.
  name: MTN Group Reporting API
  phrasing_intents:
  - id: retrieveCreditScoreReport
    intent: Get an individual or corporate credit score report
    question: Can I get a credit score report for a customer using their MSISDN?
  phrasing_ops: 1
  slug: mtn-group-reporting-api
- baseURL: https://serverRoot/tmf-api/resourceInventoryManagement/v4
  baseurl_source: contract
  description: The resource API from MTN Group — 2 operation(s) for resource.
  name: MTN Group Resource API
  phrasing_intents:
  - id: listResource
    intent: List resource inventory items
    question: What resources are in inventory?
  - id: createResource
    intent: Create a resource
    question: How do I add a new resource to inventory?
  - id: retrieveResource
    intent: Get a resource
    question: What state is a particular resource in?
  - id: patchResource
    intent: Update a resource
    question: Can I change a resource's administrative state?
  - id: deleteResource
    intent: Delete a resource
    question: How do I remove a resource from inventory?
  phrasing_ops: 5
  slug: mtn-group-resource-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The ResourceFunction API from MTN Group — 1 operation(s) for resourcefunction.
  name: MTN Group Resource Function API
  phrasing_intents:
  - id: ResourceFunctionCreate
    intent: Create a resource function
    question: How do I provision a new resource function for a network service?
  phrasing_ops: 1
  slug: mtn-group-resourcefunction-api
- baseURL: https://api.mtn.com/tmf-api/resourceOrderingManagement/v4
  baseurl_source: contract
  description: The resourceOrder API from MTN Group — 2 operation(s) for resourceorder.
  name: MTN Group Resource Order API
  phrasing_intents:
  - id: createResourceOrder
    intent: Place a resource order
    question: How do I order a new resource through the resource order API?
  - id: retrieveResourceOrder
    intent: Get a resource order
    question: How do I look up a resource order by its ID?
  phrasing_ops: 2
  slug: mtn-group-resourceorder-api
- baseURL: https://za.api.mtn.com/sales/v1
  baseurl_source: contract
  description: The salesLead API from MTN Group — 1 operation(s) for saleslead.
  name: MTN Group Sales Lead API
  phrasing_intents:
  - id: createSalesLead
    intent: Create a sales lead
    question: How do I create a lead from a prospect who is interested in a product?
  phrasing_ops: 1
  slug: mtn-group-saleslead-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: contract
  description: The Sending SMS API from MTN Group — 4 operation(s) for sending sms.
  name: MTN Group Sending SMS API
  phrasing_intents:
  - id: postMessagesSmsOutbound
    intent: Send an SMS to a recipient
    question: How do I send an SMS to a customer's phone number?
  - id: getMessagesSmsOutboundBySenderAddressByRequestIdDeliveryStatus
    intent: Check delivery status of an SMS
    question: Has the SMS I sent been delivered to the recipient?
  - id: postMessagesSmsOutboundBySenderAddressSubscription
    intent: Subscribe to SMS delivery notifications
    question: How do I get notified when my SMS is delivered?
  - id: deleteMessagesSmsOutboundBySenderAddressSubscriptionBySubscriptionId
    intent: Unsubscribe from SMS delivery notifications
    question: How do I stop receiving SMS delivery notifications?
  phrasing_ops: 4
  slug: mtn-group-sending-sms-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The service-activation-controller API from MTN Group — 1 operation(s) for service-activation-controller.
  name: MTN Group Service Activation Controller API
  phrasing_intents:
  - id: retrieveStatus
    intent: Check the activation status of a service
    question: Has my service activation completed yet?
  - id: updateStatus
    intent: Activate or deactivate a service
    question: How do I activate a service?
  phrasing_ops: 2
  slug: mtn-group-service-activation-controller-api
- baseURL: http://api.mtn.com/v1
  baseurl_source: contract
  description: The service API from MTN Group — 2 operation(s) for service.
  name: MTN Group Service API
  phrasing_intents:
  - id: listService
    intent: List services
    question: Which services are available in my service catalog?
  - id: createService
    intent: Create a service
    question: How do I create a new service from a service specification?
  - id: retrieveService
    intent: Get a service
    question: What is the state and start date of a specific service?
  - id: patchService
    intent: Update a service
    question: Can I change the state of an existing service?
  - id: deleteService
    intent: Delete a service
    question: How do I remove a service I no longer need?
  phrasing_ops: 5
  slug: mtn-group-service-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The siebel API from MTN Group — 3 operation(s) for siebel.
  name: MTN Group Siebel API
  phrasing_intents:
  - id: getSiebelByIdOpenOrders
    intent: List open orders for a customer
    question: What open orders does a customer have?
  - id: getSiebelByIdAssetDetails
    intent: Get a customer's asset details
    question: What assets are linked to a customer?
  - id: postSiebelByIdCreateCase
    intent: Create a case for a customer
    question: How do I create a case number for a customer?
  phrasing_ops: 3
  slug: mtn-group-siebel-api
- baseURL: https://api.mtn.com/v1/simVerification
  baseurl_source: contract
  description: The Sim Activation API from MTN Group — 2 operation(s) for sim activation.
  name: MTN Group Sim Activation API
  phrasing_intents:
  - id: getCustomersByCustomerIdSimActivationVerifyStatus
    intent: Check whether a SIM has been activated
    question: Has the customer's SIM been activated?
  - id: getCustomersByCustomerIdSimActivationValidateStatus
    intent: Validate SIM activation within a date range
    question: Did the customer activate their SIM within a given date range?
  phrasing_ops: 2
  slug: mtn-group-sim-activation-api
- baseURL: https://api.mtn.com/accountDecisioning/v1
  baseurl_source: declared
  description: The SIM & MSISDN Availability APIs API from MTN Group — 3 operation(s) for sim & msisdn availability apis.
  name: MTN Group SIM & MSISDN Availability APIs API
  phrasing_intents:
  - id: reservation
    intent: Reserve an MSISDN for registration
    question: How do I reserve an MSISDN for a customer's starter pack?
  - id: reservationPatch
    intent: Change a SIM reservation's state
    question: Can I release a SIM reservation I no longer need?
  - id: availabilityCheck
    intent: Check SIM and MSISDN availability
    question: Are SIMs and MSISDNs still available for a starter pack?
  phrasing_ops: 3
  slug: mtn-group-sim-msisdn-availability-apis-api
- baseURL: https://api.mtn.com/v1/simVerification
  baseurl_source: contract
  description: The Sim Recycle API from MTN Group — 1 operation(s) for sim recycle.
  name: MTN Group Sim Recycle API
  phrasing_intents:
  - id: getCustomersByCustomerIdSimRecycleVerifyStatus
    intent: Check whether a SIM was recycled
    question: Has a customer's SIM been recycled?
  phrasing_ops: 1
  slug: mtn-group-sim-recycle-api
- baseURL: https://api.mtn.com/v1/mobile/phoneNumbers
  baseurl_source: contract
  description: The SIM Swap API API from MTN Group — 1 operation(s) for sim swap api.
  name: MTN Group SIM Swap API
  phrasing_intents:
  - id: getByPhoneNumberSimswapDate
    intent: Get the last SIM swap date for a number
    question: When was a customer's SIM last swapped?
  phrasing_ops: 1
  slug: mtn-group-sim-swap-api-api
- baseURL: https://api.mtn.com/v1/simVerification
  baseurl_source: contract
  description: The Sim Swap API from MTN Group — 2 operation(s) for sim swap.
  name: MTN Group Sim Swap API
  phrasing_intents:
  - id: getCustomersByCustomerIdSimSwapVerifyStatus
    intent: Check if a SIM swap happened
    question: Has a SIM swap been performed on this number?
  - id: getCustomersByCustomerIdSimSwapValidateStatus
    intent: Validate a SIM swap against a date range
    question: Can I validate a SIM swap against the date I supplied?
  phrasing_ops: 2
  slug: mtn-group-sim-swap-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The SimManagementService API from MTN Group — 11 operation(s) for simmanagementservice.
  name: MTN Group Sim Management Service API
  phrasing_intents:
  - id: SimManagementService_post_registration_customersregistratio
    intent: Register a new starter pack
    question: How do I register a new starter pack for a customer?
  - id: SimManagementService_get_availableMsisdn_customerssimresource
    intent: List available MSISDNs
    question: Which phone numbers are still available for a new connection?
  - id: SimManagementService_post_reserveResource_customerscustomerIds
    intent: Reserve an MSISDN
    question: How do I reserve a phone number so no one else takes it?
  - id: SimManagementService_get_simRecycleStatus_customerscustomerIds
    intent: Check a SIM recycle request
    question: Has my SIM recycling request been completed?
  - id: SimManagementService_put_initiateSimSwap_customerscustomerIds
    intent: Start a SIM swap
    question: How do I swap a customer's SIM and keep their number?
  - id: SimManagementService_get_customerSimDetails_customerscustomerIds
    intent: Get a customer's SIM details
    question: What is the current status of a customer's SIM card?
  - id: SimManagementService_get_getSimSwapEligibility_customerscustomerIds
    intent: Check SIM swap eligibility
    question: Is a customer eligible for a SIM swap?
  - id: SimManagementService_post_getNextauthenticationQuestion_customerscustomerIds
    intent: Get the next SIM swap question
    question: What is the next security question for a SIM swap?
  phrasing_ops: 11
  slug: mtn-group-simmanagementservice-api
- baseURL: https://api.mtn.com/accountDecisioning/v1
  baseurl_source: declared
  description: The Submit Withdrawal Request API from MTN Group — 1 operation(s) for submit withdrawal request.
  name: MTN Group Submit Withdrawal Request API
  phrasing_intents:
  - id: createWithdrawal
    intent: Submit a withdrawal request
    question: How do I submit a withdrawal request from my calling system?
  phrasing_ops: 1
  slug: mtn-group-submit-withdrawal-request-api
- baseURL: https://za.api.mtn.com/subscriberdetails
  baseurl_source: contract
  description: Subscriber Attributes Controller
  name: MTN Group Subscriber Attributes Controller API
  phrasing_intents:
  - id: getSubscriberAttributeV2UsingGET
    intent: Get a customer's subscriber attributes (v2)
    question: How do I read a customer's subscriber attributes with the v2 endpoint?
  - id: getSubscriberAttributeV3UsingGET
    intent: Get a customer's subscriber attributes (v3)
    question: How do I read a customer's subscriber attributes with the v3 endpoint?
  phrasing_ops: 2
  slug: mtn-group-subscriber-attributes-controller-api
- baseURL: https://za.api.mtn.com/customermanagement
  baseurl_source: contract
  description: The Subscriber Type API from MTN Group — 1 operation(s) for subscriber type.
  name: MTN Group Subscriber Type API
  phrasing_intents:
  - id: subscriberType
    intent: Check whether an MSISDN is a legacy or Siyakhula subscriber
    question: Is a given mobile number still a legacy subscriber or has it moved to Siyakhula?
  phrasing_ops: 1
  slug: mtn-group-subscriber-type-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The subscriberinfo API from MTN Group — 2 operation(s) for subscriberinfo.
  name: MTN Group Subscriberinfo API
  phrasing_intents:
  - id: retrieveSubscriberinfoById
    intent: Get a subscriber's personal or identity info
    question: How do I get a subscriber's personal details by ID?
  - id: retrieveLinkedNumbersById
    intent: Find MTN numbers linked to an ID
    question: Which MTN numbers are linked to a national ID?
  phrasing_ops: 2
  slug: mtn-group-subscriberinfo-api
- baseURL: https://api.mtn.com/v3/sms
  baseurl_source: contract
  description: The Subscribing for Mobile Originating and Delivery Receipts API from MTN Group — 2 operation(s) for subscribing for mobile originating and delivery receipts.
  name: MTN Group Subscribing for Mobile Originating and Delivery Receipts API
  phrasing_intents:
  - id: postMessagesSmsSubscription
    intent: Register a callback and delivery URL for a short code
    question: How do I get delivery receipts sent to my URL when my short code sends SMS?
  - id: patchMessagesSmsSubscriptionBySubscriptionId
    intent: Update a short code subscription
    question: Can I change the delivery report URL on an existing short code subscription?
  - id: deleteMessagesSmsSubscriptionBySubscriptionId
    intent: Unregister a short code subscription
    question: How do I stop delivery receipts being sent to my URL for a short code?
  phrasing_ops: 3
  slug: mtn-group-subscribing-for-mobile-originating-and-delivery-receipts-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Taxation API from MTN Group — 1 operation(s) for taxation.
  name: MTN Group Taxation API
  phrasing_intents:
  - id: Taxation_post_getTaxationAmount_accountHolderIdreser
    intent: Get the taxable amount for a transaction
    question: How much tax do I need to reserve for a transaction?
  phrasing_ops: 1
  slug: mtn-group-taxation-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The TMF632 Party Management API from MTN Group — 5 operation(s) for tmf632 party management.
  name: MTN Group TMF632 Party Management API
  phrasing_intents:
  - id: PartyManagementService_get_getIndividualById_individualid
    intent: Get an individual party record
    question: Can I look up a single customer's party record by ID with specific fields?
  - id: PartyManagementService_delete_deleteEntry_individualid
    intent: Delete an individual subscriber
    question: How do I remove an individual subscriber from the party system?
  - id: PartyManagementService_patch_updateSubscriber_individualid
    intent: Update an individual subscriber
    question: How do I change an individual's language or alternate number?
  - id: PartyManagementService_get_getIndividual_individual
    intent: List individual party entities with selected fields
    question: Can I limit which fields come back when I fetch individual party records?
  - id: PartyManagementService_post_registerSubscriber_individual
    intent: Register a new individual subscriber
    question: How do I onboard a new individual customer into party management?
  - id: PartyManagementService_post_addCentrexImsGroup_organization
    intent: Add a Centrex IMS group to an organization
    question: Can I create a Centrex IMS group as part of organization management?
  - id: PartyManagementService_get_getPartnerContracts_organizationid
    intent: Get partner contracts for an organization
    question: What partner contracts and service status does an organization have?
  - id: PartyManagementService_patch_deleteCentrexImsGroup_organizationid
    intent: Delete or suspend a Centrex IMS group
    question: How do I suspend or revoke a Centrex IMS group?
  phrasing_ops: 9
  slug: mtn-group-tmf632-party-management-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The TMF676 Payment Management Aggregator API from MTN Group — 2 operation(s) for tmf676 payment management aggregator.
  name: MTN Group TMF676 Payment Management Aggregator API
  phrasing_intents:
  - id: TMF676PaymentManagementAggregatorService_get_getOTTStatus_payment
    intent: Get a customer's OTT tax status
    question: How do I read a customer's OTT tax status from the CIS system?
  - id: TMF676PaymentManagementAggregatorService_post_payViaMomo_payment
    intent: Pay a customer's bill via MoMo
    question: How do I collect a customer's payment through MTN MoMo?
  - id: TMF676PaymentManagementAggregatorService_get_getTransactionDetails_paymentid
    intent: Get a payment transaction's details
    question: What are the details of a specific payment transaction?
  phrasing_ops: 3
  slug: mtn-group-tmf676-payment-management-aggregator-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The TMF908 IoT Device Management API from MTN Group — 3 operation(s) for tmf908 iot device management.
  name: MTN Group TMF908 IoT Device Management API
  phrasing_intents:
  - id: Tmf908IotDeviceManagementAggregatorService_get_getDeviceSpecification_iotDeviceSpecificati
    intent: Get an IoT device specification
    question: What specs are defined for a given device type?
  - id: Tmf908IotDeviceManagementAggregatorService_post_pushInternetSettings_resourceSpecificatio
    intent: Push internet settings to IoT devices
    question: How do I push internet settings to a group of IoT devices?
  - id: Tmf908IotDeviceManagementAggregatorService_post_iotDevice
    intent: Validate an IoT device's TAC
    question: How do I check that a new IoT device's type allocation code is valid?
  phrasing_ops: 3
  slug: mtn-group-tmf908-iot-device-management-api
- baseURL: https://serverRoot/tmf-api/event/v4
  baseurl_source: contract
  description: The topic API from MTN Group — 2 operation(s) for topic.
  name: MTN Group Topic API
  phrasing_intents:
  - id: listTopic
    intent: List event topics
    question: Which topics are configured for event streaming?
  - id: createTopic
    intent: Create an event topic
    question: How do I create a topic to group events by domain?
  - id: retrieveTopic
    intent: Get an event topic
    question: What filters are applied to a specific topic?
  - id: deleteTopic
    intent: Delete an event topic
    question: How do I delete a topic I no longer stream?
  phrasing_ops: 4
  slug: mtn-group-topic-api
- baseURL: https://api.mtn.com
  baseurl_source: contract
  description: The Track ticket API from MTN Group — 2 operation(s) for track ticket.
  name: MTN Group Track ticket API
  phrasing_intents:
  - id: getIncident
    intent: Look up a ticket by MSISDN
    question: How do I find the ticket for a customer's MSISDN?
  - id: getIncidentByTicketId
    intent: Get a ticket by its ID
    question: How do I fetch a ticket when I already have its ID?
  phrasing_ops: 2
  slug: mtn-group-track-ticket-api
- baseURL: https://api.mtn.com/accountDecisioning/v1
  baseurl_source: declared
  description: The trouble-ticket-aggregator-controller API from MTN Group — 5 operation(s) for trouble-ticket-aggregator-controller.
  name: MTN Group Trouble Ticket Aggregator Controller API
  phrasing_intents:
  - id: listTickets
    intent: List trouble tickets
    question: Which trouble tickets exist for a customer?
  - id: createTicket
    intent: Create a trouble ticket
    question: How do I log a trouble ticket for a customer?
  - id: viewTicket
    intent: Get a trouble ticket
    question: What are the details of a trouble ticket?
  - id: updateTicket
    intent: Update a trouble ticket
    question: How do I change the status of an existing trouble ticket?
  - id: updateIncidentCategory
    intent: Change a trouble ticket's category
    question: How do I reclassify an existing trouble ticket?
  - id: getTroubleTicketCategory
    intent: List trouble ticket categories
    question: What categories and subcategories are available for trouble tickets?
  - id: getIncidentCategory
    intent: List incident categories
    question: What incident categories exist for a given field?
  phrasing_ops: 7
  slug: mtn-group-trouble-ticket-aggregator-controller-api
- baseURL: https://za.api.mtn.com/v1
  baseurl_source: contract
  description: The Unified Balance Enquiry API from MTN Group — 1 operation(s) for unified balance enquiry.
  name: MTN Group Unified Balance Enquiry API
  phrasing_intents:
  - id: summaryBalance
    intent: Get a customer's shared and personal balances
    question: How much money does a customer have across all their shared and personal balances?
  phrasing_ops: 1
  slug: mtn-group-unified-balance-enquiry-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: contract
  description: The urlCreate API from MTN Group — 1 operation(s) for urlcreate.
  name: MTN Group URL Create API
  phrasing_intents:
  - id: postBillUrlCreate
    intent: Create a URL for a billing transaction
    question: How do I generate a URL for a customer's billing transaction?
  phrasing_ops: 1
  slug: mtn-group-urlcreate-api
- baseURL: https://api.mtn.com/v1/merchant
  baseurl_source: contract
  description: The Usage Limit Adjust API from MTN Group — 1 operation(s) for usage limit adjust.
  name: MTN Group Usage Limit Adjust API
  phrasing_intents:
  - id: usageLimitAdjust
    intent: Reserve, commit or abort a merchant's usage limit
    question: Can a merchant hold part of its usage limit before committing?
  phrasing_ops: 1
  slug: mtn-group-usage-limit-adjust-api
- baseURL: https://api.mtn.com/usageConsumption/v1
  baseurl_source: contract
  description: The usageConsumptionReport API from MTN Group — 2 operation(s) for usageconsumptionreport.
  name: MTN Group Usage Consumption Report API
  phrasing_intents:
  - id: retrieveUsageConsumptionSummary
    intent: Get a subscriber's usage summary
    question: How much airtime, data, SMS and voice has a customer used?
  - id: retrieveUsageConsumptionDetailedReport
    intent: Get a subscriber's detailed usage report
    question: Can I see a detailed breakdown of a customer's voice, SMS and data usage?
  phrasing_ops: 2
  slug: mtn-group-usageconsumptionreport-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The UsageManagement API from MTN Group — 12 operation(s) for usagemanagement.
  name: MTN Group Usage Management API
  phrasing_intents:
  - id: UsageManagement_get_getAgentDataBanktech_agentloanhistory
    intent: Get an agent's loan history
    question: How do I see an agent's loan history for reconciliation?
  - id: UsageManagement_get_getCrbRecord_customercrbRecord
    intent: Get a customer's credit bureau snapshot
    question: Where do I get a customer's credit bureau record if they have no recent transactions?
  - id: UsageManagement_get_getCustomerDataBanktech_customerloanhistory
    intent: Get a customer's loan history
    question: How do I pull a customer's loan disbursement and repayment history?
  - id: UsageManagement_get_getMomoTransactionHistory_customermomohistory
    intent: Get a customer's MoMo transaction history
    question: How do I pull a subscriber's mobile money wallet transaction history?
  - id: UsageManagement_get_getMomoTransactionHistoryById_customermomohistoryr
    intent: Get a MoMo transaction history by request ID
    question: How do I retrieve a mobile money transaction history using a request ID?
  - id: UsageManagement_get_getSimLastActivityDate_simlastActivityDatei
    intent: Get a subscriber's SIM last activity date
    question: When did a subscriber last use SMS, voice or data on their SIM?
  - id: UsageManagement_get_getTransaction_transactionid
    intent: Get a subscriber transaction by ID
    question: How do I look up a subscriber transaction by its transaction ID?
  - id: UsageManagement_get_getNotification_usagecustomerIdalert
    intent: Get a customer's usage alerts
    question: What usage alerts and thresholds are set for a customer?
  phrasing_ops: 13
  slug: mtn-group-usagemanagement-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The UsageManagementsSSd API from MTN Group — 3 operation(s) for usagemanagementsssd.
  name: MTN Group Usage Managements S Sd API
  phrasing_intents:
  - id: UsageManagementsSSd_get_getRechargeHistory_rechargeid
    intent: Get a subscriber's recharge history
    question: How do I see the top-up history for a subscriber's MSISDN?
  - id: UsageManagementsSSd_get_getUsageByID_usageid
    intent: Get a subscriber's usage history
    question: How do I see a subscriber's SMS, voice and data usage history?
  - id: UsageManagementsSSd_get_getUsageChargeByID_usageChargeid
    intent: Get a subscriber's out-of-bundle usage charges
    question: How do I see the out-of-bundle charges applied to a subscriber?
  phrasing_ops: 3
  slug: mtn-group-usagemanagementsssd-api
- baseURL: https://serverRoot/tmf-api/digitalIdentityManagement/v4
  baseurl_source: contract
  description: The Users API from MTN Group — 3 operation(s) for users.
  name: MTN Group Users API
  phrasing_intents:
  - id: DetailsOfUsersIdentity
    intent: Search users' identity details
    question: How do I find the digital identity details of a user?
  - id: patchUpdateUsersById
    intent: Update a user's details
    question: How do I update a user's app metadata?
  - id: getUsersById
    intent: Get a user's details
    question: How do I fetch one user's details by ID?
  phrasing_ops: 3
  slug: mtn-group-users-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Validate an Individual's Account Status API from MTN Group — 1 operation(s) for validate an individual's account status.
  name: MTN Group Validate an Individual's Account Status API
  phrasing_intents:
  - id: getAccountholdersByIdValidate
    intent: Validate a MoMo customer's account status
    question: Is this mobile money customer's account active?
  phrasing_ops: 1
  slug: mtn-group-validate-an-individual-s-account-status-api
- baseURL: https://api.mtn.com/v1/merchant
  baseurl_source: contract
  description: The Validate Customer API from MTN Group — 1 operation(s) for validate customer.
  name: MTN Group Validate Customer API
  phrasing_intents:
  - id: validateMsisdn
    intent: Validate a customer ID
    question: How do I check whether a customer ID is valid before provisioning?
  phrasing_ops: 1
  slug: mtn-group-validate-customer-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Validate using QnA API from MTN Group — 2 operation(s) for validate using qna.
  name: MTN Group Validate using QnA API
  phrasing_intents:
  - id: getVerifyByCustomerIdGenerateQnA
    intent: Generate security questions for a customer
    question: How do I generate security questions for a customer's MoMo PIN reset?
  - id: postVerifyByCustomerIdValidateQnA
    intent: Validate a customer's security answers
    question: How do I check the answers a customer gave to security questions?
  phrasing_ops: 2
  slug: mtn-group-validate-using-qna-api
- baseURL: https://za.api.mtn.com/VasServices
  baseurl_source: contract
  description: The VAS Services API from MTN Group — 5 operation(s) for vas services.
  name: MTN Group VAS Services API
  phrasing_intents:
  - id: offerProvisionv2
    intent: Provision a variable VAS bundle with a source
    question: How do I provision a variable VAS bundle for a customer?
  - id: postVASV3
    intent: Provision a VAS service on a prepaid or postpaid account
    question: How do I provision a VAS service on a prepaid customer's account?
  - id: getCatalogueV9
    intent: List VAS services a customer can provision
    question: What VAS bundles can a customer buy on their account?
  - id: createVarVASV3
    intent: Provision a variable VAS bundle (v4)
    question: How do I provision a variable VAS bundle with the v4 endpoint?
  - id: vasVariableSubscriptionV5
    intent: Provision a variable VAS bundle (v5)
    question: How do I provision a variable VAS bundle with the v5 endpoint?
  phrasing_ops: 5
  slug: mtn-group-vas-services-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: contract
  description: The Verify a Partner's FInancial Resources API from MTN Group — 1 operation(s) for verify a partner's financial resources.
  name: MTN Group Verify a Partner's FInancial Resources API
  phrasing_intents:
  - id: postAccountholdersByIdVerify
    intent: Verify an accountholder's financial resources
    question: Is a particular accountholder's financial resource information valid?
  phrasing_ops: 1
  slug: mtn-group-verify-a-partner-s-financial-resources-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: declared
  description: The Callback API from MTN Group, for callback.
  name: MTN Group Callback API
  phrasing_intents:
  - id: Callback_post_consentCallback_callback
    intent: Record a customer's consent callback
    question: How does the consent application send a customer's consent back to my service?
  - id: CallbackServiceThatMTNAPIWillPOSTToWithTheResultOfTheDELETEAllSubscriptions
    intent: Report a subscription delete result
    question: How do I report the result of a customer's subscription delete?
  phrasing_ops: 2
  slug: mtn-group-callback-api
- baseURL: https://api.mtn.com/tmf-api/productcatalog/v1
  baseurl_source: declared
  description: The Channel Service API from MTN Group, for channel service.
  name: MTN Group Channel Service API
  phrasing_intents:
  - id: retrieveDynamicProductOffering
    intent: Get a product offering's dynamic offers for USSD
    question: How do I show a USSD customer the bundles offered by a product?
  phrasing_ops: 1
  slug: mtn-group-channel-service-api
- baseURL: https://api.mtn.com/v1/datagifting
  baseurl_source: declared
  description: The Customer API from MTN Group, for customer.
  name: MTN Group Customer API
  phrasing_intents:
  - id: postCustomersBySenderMsisdnDataGifting
    intent: Gift data to a beneficiary
    question: How do I send a data gift to someone else's phone number?
  - id: postCustomersBySenderMsisdn
    intent: Share data with a customer
    question: How do I share a specific amount of data with a customer?
  - id: getCustomersBySenderMsisdn
    intent: List a sponsor's data gift recipients
    question: Which phone numbers have I gifted data to?
  - id: patchCustomersBySenderMsisdn
    intent: Update a data gift recipient
    question: How do I change the data volume shared with a beneficiary?
  - id: deleteCustomersBySenderMsisdn
    intent: Remove a data gift recipient
    question: How do I stop sharing data with a number?
  - id: getCustomersByCustomerIdAnalytics
    intent: Get a customer's data usage analytics
    question: How much data has a customer used and who benefited?
  - id: getCustomersByCustomerIdSummary
    intent: Get a customer's data sharing summary
    question: What is my total data sharing volume and beneficiary count?
  - id: getCustomersByCustomerId
    intent: Get survey questions for a customer
    question: What survey questions does a customer need to answer?
  phrasing_ops: 16
  slug: mtn-group-customer-api
- baseURL: https://serverRoot/tmf-api/customerBillManagement/v4/
  baseurl_source: declared
  description: The Customer Bill API from MTN Group, for customer bill.
  name: MTN Group Customer Bill API
  phrasing_intents:
  - id: listCustomerBill
    intent: List customer bills
    question: How do I see all the bills issued to a customer?
  - id: retrieveCustomerBill
    intent: Get a customer bill
    question: How do I look up one bill by its ID?
  - id: patchCustomerBill
    intent: Update a customer bill
    question: Can I change the state of a bill, like marking it paid?
  phrasing_ops: 3
  slug: mtn-group-customer-bill-api
- baseURL: https://api.mtn.com/v2
  baseurl_source: declared
  description: The Customers API from MTN Group, for customers.
  name: MTN Group Customers API
  phrasing_intents:
  - id: getLoanAdvance
    intent: Get a loan advance for a customer
    question: Can I get a short-term loan advance for a customer?
  - id: getLoanAdvanceStatus
    intent: Check a loan advance status
    question: Has a loan advance been approved for a customer?
  - id: checkLoanEligibility
    intent: Check a customer's loan eligibility
    question: Which customers are eligible for a loan?
  - id: RetrievesTheLocationDetailsOfAnMTNCustomer
    intent: Get a customer's location details
    question: Where is a customer located?
  - id: getFRIUsingPOST
    intent: Get a customer's FRI
    question: What is a customer's FRI?
  - id: UpdateFRIUsingPATCH
    intent: Block or unblock a customer's FRI
    question: Can I block a customer's FRI?
  - id: getCustomersByCustomerIdPlans
    intent: View a customer's billing plans
    question: What billing plans does a customer have?
  - id: trariffMigration
    intent: Migrate a customer to another tariff plan
    question: Can I move a customer to a different tariff plan?
  phrasing_ops: 25
  slug: mtn-group-customers-api
- baseURL: https://serverRoot/tmf-api/customerBillManagement/v4/
  baseurl_source: declared
  description: The events subscription API from MTN Group, for events subscription.
  name: MTN Group events subscription API
  phrasing_intents:
  - id: registerListener
    intent: Register a listener for health and metrics
    question: How do I register a callback endpoint for health and metrics events?
  - id: unregisterListener
    intent: Unregister a listener
    question: How do I stop a listener from receiving events?
  phrasing_ops: 2
  slug: mtn-group-events-subscription-api
- baseURL: https://api.mtn.com/tmf-api/financialProfile/v1
  baseurl_source: declared
  description: The Financial Account API from MTN Group, for financial account.
  name: MTN Group Financial Account API
  phrasing_intents:
  - id: listFinancialAccountTransactions
    intent: List a financial account's transactions
    question: What transactions have been posted to a financial account?
  - id: getFinancialAccountTransaction
    intent: Get a financial account transaction
    question: How do I look up one transaction on a financial account?
  - id: getFinancialAccountOutstandingBalance
    intent: Get a financial account's outstanding balance
    question: What is the outstanding balance on a financial account?
  - id: getFinancialAccountBalance
    intent: Get a financial account's balance
    question: What is the current balance of a financial account?
  phrasing_ops: 4
  slug: mtn-group-financial-account-api
- baseURL: https://za.api.mtn.com/v1/riskManagement
  baseurl_source: declared
  description: The Fraud Management API from MTN Group, for fraud management.
  name: MTN Group Fraud Management API
  phrasing_intents:
  - id: postRtsOrderReturnToSender
    intent: Create a return-to-sender request
    question: How do I create a return-to-sender request for a suspicious order?
  - id: postOrderReturnToSenderDsv
    intent: Create a DSV return-to-sender request
    question: How do I create a return-to-sender request through the DSV channel?
  phrasing_ops: 2
  slug: mtn-group-fraud-management-api
- baseURL: https://api.mtn.com/mtn-id
  baseurl_source: declared
  description: The Get Info API from MTN Group, for get info.
  name: MTN Group Get Info API
  phrasing_intents:
  - id: GetUserInfo
    intent: Get the logged-in user's profile
    question: How do I get the user profile behind my MTN ID token?
  phrasing_ops: 1
  slug: mtn-group-get-info-api
- baseURL: https://serverRoot/tmf-api/event/v4/
  baseurl_source: declared
  description: The notification listeners (client side) API from MTN Group, for notification listeners (client side).
  name: MTN Group notification listeners (client side) API
  phrasing_intents:
  - id: listenToTopicCreateEvent
    intent: Listen for topic creation events
    question: How do I get notified when a topic is created?
  - id: listenToTopicChangeEvent
    intent: Listen for topic change events
    question: How do I get notified when a topic changes?
  - id: listenToTopicDeleteEvent
    intent: Listen for topic deletion events
    question: How do I get notified when a topic is deleted?
  - id: listenToResourceCreateEvent
    intent: Listen for resource creation events
    question: How do I get notified when a resource is created?
  - id: listenToResourceAttributeValueChangeEvent
    intent: Listen for resource attribute changes
    question: How do I get notified when a resource attribute changes?
  - id: listenToResourceStateChangeEvent
    intent: Listen for resource state changes
    question: How do I get notified when a resource's state changes?
  - id: listenToResourceDeleteEvent
    intent: Listen for resource deletion events
    question: How do I get notified when a resource is deleted?
  - id: listenToServiceCreateEvent
    intent: Listen for service creation events
    question: How do I get notified when a service is created?
  phrasing_ops: 15
  slug: mtn-group-notification-listeners-client-side-api
- baseURL: https://api.mtn.com/v1
  baseurl_source: declared
  description: The Order Fulfillment API from MTN Group, for order fulfillment.
  name: MTN Group Order Fulfillment API
  phrasing_intents:
  - id: buyOffer
    intent: Buy an offer and pay through the gateway
    question: How do I buy an offer and pay for it through the payment gateway?
  phrasing_ops: 1
  slug: mtn-group-order-fulfillment-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: declared
  description: The Registration API from MTN Group, for registration.
  name: MTN Group Registration API
  phrasing_intents:
  - id: Register
    intent: Register a billing token for a recurring service
    question: How do I register a billing token so my recurring service gets charged?
  - id: register3PPNotificationDetailsUsingPOST
    intent: Register a 3rd-party notification endpoint
    question: How do I register a URL where my 3rd-party service gets notified?
  - id: get3PPNotificationDetailsByIdUsingGET
    intent: Get a 3rd-party notification registration
    question: What URL and type are registered for a 3rd-party notification?
  - id: register3PPNotificationDetailsUsingPUT
    intent: Update a 3rd-party notification registration
    question: How do I change the URL on an existing 3rd-party notification?
  - id: delete3PPNotificationDetailsByIdUsingDELETE
    intent: Delete a 3rd-party notification registration
    question: How do I stop notifications going to a URL by its id?
  - id: get3PPNotificationDetailsByNameAndCodeAndNotificationTypeUsingGET
    intent: Get a 3rd-party notification by type, code and system
    question: Which URL is registered for a notification type on a given system?
  - id: delete3PPNotificationDetailsByNameAndCodeAndNotificationTypeUsingDELETE
    intent: Delete a 3rd-party notification by type, code and system
    question: How do I remove a notification registration by its type, code and target system?
  - id: postNotificationRegister3PP
    intent: Register or update a 3rd-party notification
    question: How do I get MTN to notify my system when content is activated?
  phrasing_ops: 12
  slug: mtn-group-registration-api
- baseURL: https://serverRoot/tmf-api/serviceOrdering/v4
  baseurl_source: declared
  description: The Service Order API from MTN Group, for service order.
  name: MTN Group Service Order API
  phrasing_intents:
  - id: createServiceOrder
    intent: Create a service order
    question: How do I order a new service for a customer?
  - id: retrieveServiceOrder
    intent: Get a service order
    question: What is the status of a service order?
  phrasing_ops: 2
  slug: mtn-group-service-order-api
- baseURL: https://api.mtn.com/tmf-api/shoppingCart/v1/
  baseurl_source: declared
  description: The Shopping Cart API from MTN Group, for shopping cart.
  name: MTN Group Shopping Cart API
  phrasing_intents:
  - id: createShoppingCartLogin
    intent: Start a shopping cart session
    question: How do I get a session cookie for a new shopping cart?
  - id: retrieveShoppingCart
    intent: Get a shopping cart's contents
    question: What's in a customer's shopping cart?
  - id: createShoppingCart
    intent: Add an order to a shopping cart
    question: How do I add an order to a shopping cart?
  - id: patchShoppingCartUserInfo
    intent: Update a shopping cart user's info
    question: How do I update the user's contact details on a shopping cart?
  - id: patchShoppingCartShippingInfo
    intent: Update a shopping cart's shipping info
    question: How do I set or change the shipping address on a shopping cart?
  - id: patchSubmitOrder
    intent: Submit a shopping cart order
    question: How do I submit the items in a shopping cart for processing?
  phrasing_ops: 6
  slug: mtn-group-shopping-cart-api
- baseURL: https://api.mtn.com/v1/customer
  baseurl_source: declared
  description: The Status API from MTN Group, for status.
  name: MTN Group Status API
  phrasing_intents:
  - id: getBillTransactionStatus
    intent: Query transaction status for refunds and debits
    question: Has my refund or debit transaction gone through?
  - id: getBillTokenStatus
    intent: Check a registered content token's status
    question: Is my registered content token active?
  - id: getAccountholdersById
    intent: View an MTN customer's billing profile
    question: What is the billing profile of a particular MTN customer?
  phrasing_ops: 3
  slug: mtn-group-status-api
artifact_total: 549
asyncapis:
- description: ''
  name: Mtn Group Webhooks
  slug: mtn-group-webhooks
collections:
- collection_type: open
  name: Account Decisioning API
  slug: open-mtn-group-account-decisioning
- collection_type: open
  name: TMF666 Account Management API
  slug: open-mtn-group-account-management-coe
- collection_type: open
  name: Mobile Advertisement
  slug: open-mtn-group-advertising-v2
- collection_type: open
  name: MTN Agent Profile API
  slug: open-mtn-group-agent-profile
- collection_type: open
  name: Consent Validation API
  slug: open-mtn-group-ayo-preapproval
- collection_type: open
  name: MTN Accountholders API
  slug: open-mtn-group-ayoaccountholderinfo
- collection_type: open
  name: Balance Management V1
  slug: open-mtn-group-balance-management-v1
- collection_type: open
  name: Authentication APIs
  slug: open-mtn-group-bss-tt-oauth-v1
- collection_type: open
  name: Callmeback V1
  slug: open-mtn-group-callmeback-v1
- collection_type: open
  name: Callmeback V2
  slug: open-mtn-group-callmeback-v2
- collection_type: open
  name: Communication Management API
  slug: open-mtn-group-communication-management-v1
- collection_type: open
  name: Content Push API
  slug: open-mtn-group-content-push
- collection_type: open
  name: MTN Customer Account Management API
  slug: open-mtn-group-customer-account-management-v1
- collection_type: open
  name: Customer Billing Token API
  slug: open-mtn-group-customer-billing-token-v1
- collection_type: open
  name: Customer Transfer
  slug: open-mtn-group-customer-data-transfer-ng-prod
- collection_type: open
  name: Customer Delivery Booking API
  slug: open-mtn-group-customer-delivery-booking
- collection_type: open
  name: Customer Identification API
  slug: open-mtn-group-customer-identification-v1
- collection_type: open
  name: MTN Customer KYC Verification API
  slug: open-mtn-group-customer-kyc-verification
- collection_type: open
  name: Customer Loyalty Management API
  slug: open-mtn-group-customer-loyalty-management
- collection_type: open
  name: Customer Management - COE
  slug: open-mtn-group-customer-management-coe-za-preprod
- collection_type: open
  name: MTN Customer Management API
  slug: open-mtn-group-customer-management
- collection_type: open
  name: Customer PIN Management API
  slug: open-mtn-group-customer-pin-management-v2
- collection_type: open
  name: Customer Promotion Placeholder
  slug: open-mtn-group-customer-promotion
- collection_type: open
  name: Device Swap API
  slug: open-mtn-group-device-swap-v1
- collection_type: open
  name: Digital Partners Management API
  slug: open-mtn-group-digital-partner-management
- collection_type: open
  name: Document
  slug: open-mtn-group-document-managment
- collection_type: open
  name: GENEYSIS - EEC TOKENS MANAGEMENT API-mtn
  slug: open-mtn-group-eec-token-management
- collection_type: open
  name: MTN G2M Product Offering API
  slug: open-mtn-group-g2m
- collection_type: open
  name: Leave Balance
  slug: open-mtn-group-hcm-v1
- collection_type: open
  name: Insurance API
  slug: open-mtn-group-insurance
- collection_type: open
  name: IoT Device Management
  slug: open-mtn-group-iot-device-management
- collection_type: open
  name: ServiceNow - Remedy Incident synchronisation
  slug: open-mtn-group-job-card-management
- collection_type: open
  name: Customer Kyc Consent
  slug: open-mtn-group-kyc-consent
- collection_type: open
  name: MTN Customer Loan API
  slug: open-mtn-group-loans-v2
- collection_type: open
  name: Logback Failure Service
  slug: open-mtn-group-logback-v1
- collection_type: open
  name: Medallia SMS Experience API
  slug: open-mtn-group-medallia-sms-v2
- collection_type: open
  name: MTN Merchant Provisioning API
  slug: open-mtn-group-merchant-provisioning-v1
- collection_type: open
  name: Mobile Customer Information API
  slug: open-mtn-group-mobile-customer-information
- collection_type: open
  name: MoMo Verification API
  slug: open-mtn-group-momo-verification
- collection_type: open
  name: Mobile Advertisement API
  slug: open-mtn-group-mtn-advertising-api-v1
- collection_type: open
  name: Customer Bill Management API
  slug: open-mtn-group-mtn-customer-bill-management
- collection_type: open
  name: Customer Transfer
  slug: open-mtn-group-mtn-customer-datatransfer
- collection_type: open
  name: Api Documentation
  slug: open-mtn-group-mtn-customer-loans-api-v1
- collection_type: open
  name: MTN Customer Plans API
  slug: open-mtn-group-mtn-customer-plans-api-v2
- collection_type: open
  name: MTN Customer Score API
  slug: open-mtn-group-mtn-customer-score
- collection_type: open
  name: Customer Data Share API
  slug: open-mtn-group-mtn-nigeria-customer-datashare
- collection_type: open
  name: Customer Data Gifting API
  slug: open-mtn-group-mtn-nigeria-data-gifting-v1
- collection_type: open
  name: Party Management API
  slug: open-mtn-group-mtn-party-management
- collection_type: open
  name: MTN Product API
  slug: open-mtn-group-mtn-product-offering-api-v2
- collection_type: open
  name: MTN Product API
  slug: open-mtn-group-mtn-product-offering-api-v3
- collection_type: open
  name: MTN Messaging API
  slug: open-mtn-group-mtn-sms-api-v1
- collection_type: open
  name: MTNID-getInfo
  slug: open-mtn-group-mtnid-getinfo
- collection_type: open
  name: Notifications API
  slug: open-mtn-group-notification-production
- collection_type: open
  name: Notifications API
  slug: open-mtn-group-notification-v2
- collection_type: open
  name: MTN MADAPI OAuth2
  slug: open-mtn-group-oauth-v1
- collection_type: open
  name: Order Fulfillment API
  slug: open-mtn-group-order-fulfillment
- collection_type: open
  name: Payment Methods Management
  slug: open-mtn-group-payment-methods-management-sa
- collection_type: open
  name: Payments v1
  slug: open-mtn-group-payments-v1
- collection_type: open
  name: Product Catalog Management
  slug: open-mtn-group-product-catalog-coe
- collection_type: open
  name: Product Catalog Management
  slug: open-mtn-group-product-catalog-management-v1
- collection_type: open
  name: Product Catalog Management
  slug: open-mtn-group-product-catalogue-management
- collection_type: open
  name: Product Ordering
  slug: open-mtn-group-product-ordering-coe
- collection_type: open
  name: Api Documentation Unified Balance
  slug: open-mtn-group-provisioning
- collection_type: open
  name: Madapi-MTN-RCS API
  slug: open-mtn-group-rcs-capability
- collection_type: open
  name: Communication Management
  slug: open-mtn-group-rcs-communication
- collection_type: open
  name: Resource Configuration API
  slug: open-mtn-group-resource-config-v1
- collection_type: open
  name: TMF685 - Resource Pool Management - BSS
  slug: open-mtn-group-resource-pool-management
- collection_type: open
  name: MTN Customer Risk Management API
  slug: open-mtn-group-risk-management
- collection_type: open
  name: Party Management API
  slug: open-mtn-group-rwanda-party-management
- collection_type: open
  name: API Sales
  slug: open-mtn-group-sales-management
- collection_type: open
  name: API Service Activation and Configuration
  slug: open-mtn-group-service-activation-and-configuration
- collection_type: open
  name: API ServiceOrdering
  slug: open-mtn-group-service-ordering
- collection_type: open
  name: MTN Siebel API
  slug: open-mtn-group-siebel
- collection_type: open
  name: Sim Management
  slug: open-mtn-group-sim-management-staging
- collection_type: open
  name: SIM Swap Verification API
  slug: open-mtn-group-sim-swap-verification-v1
- collection_type: open
  name: MTN Customer SIM Verification API
  slug: open-mtn-group-simverification
- collection_type: open
  name: Short Message Service (SMS) API
  slug: open-mtn-group-sms-v3-api
- collection_type: open
  name: Api Documentation
  slug: open-mtn-group-subscriber-details
- collection_type: open
  name: Subscriber Management API
  slug: open-mtn-group-subscriber-management
- collection_type: open
  name: Api Documentation
  slug: open-mtn-group-subscriber-type
- collection_type: open
  name: Taxation
  slug: open-mtn-group-taxation-v1
- collection_type: open
  name: ServiceNow - Remedy Incident synchronisation
  slug: open-mtn-group-ticket
- collection_type: open
  name: Digital Identity Management
  slug: open-mtn-group-tmf-720-digital-identity-management
- collection_type: open
  name: API CustomerBill
  slug: open-mtn-group-tmf-customer-bill-management
- collection_type: open
  name: Document Management
  slug: open-mtn-group-tmf-document-management-tmf667
- collection_type: open
  name: LoyaltySwagger
  slug: open-mtn-group-tmf-loyalty-management-tmf658
- collection_type: open
  name: Party Interaction
  slug: open-mtn-group-tmf-party-interaction-tmf683
- collection_type: open
  name: MTN TMF632 Party Management Aggregator Service
  slug: open-mtn-group-tmf-party-management
- collection_type: open
  name: TMF676 Payment Management
  slug: open-mtn-group-tmf-payment-management-tmf676
- collection_type: open
  name: Prepay Balance Management
  slug: open-mtn-group-tmf-prepay-balance-management-tmf654
- collection_type: open
  name: Product Catalog Management
  slug: open-mtn-group-tmf-product-catalog-tmf620
- collection_type: open
  name: Product Ordering
  slug: open-mtn-group-tmf-product-ordering-tmf622
- collection_type: open
  name: Resource Ordering Management
  slug: open-mtn-group-tmf-resource-ordering-tmf652
- collection_type: open
  name: API Resource Inventory Management
  slug: open-mtn-group-tmf-resourceinventorymanagement-tmf639
- collection_type: open
  name: service-activation-aggregator
  slug: open-mtn-group-tmf-service-activation-tmf678
- collection_type: open
  name: TMF621 Trouble Ticket Management  Aggregator
  slug: open-mtn-group-tmf-trouble-ticket-tmf621
- collection_type: open
  name: Usage Consumption API
  slug: open-mtn-group-tmf-usage-consumption-tmf677
- collection_type: open
  name: MTN Usage Management
  slug: open-mtn-group-tmf-usage-management-tmf635
- collection_type: open
  name: TMF629- Customer Management
  slug: open-mtn-group-tmf629-customer-management
- collection_type: open
  name: MTN Shopping Cart Management API
  slug: open-mtn-group-tmf633-shopping-cart-management
- collection_type: open
  name: Communication Management API TMF-681
  slug: open-mtn-group-tmf681-communication-management
- collection_type: open
  name: Event Streaming API
  slug: open-mtn-group-tmf688-event-management
- collection_type: open
  name: Api Documentation Unified Balance
  slug: open-mtn-group-unified-balance-v1
- collection_type: open
  name: Usage Consumption API
  slug: open-mtn-group-usage-consumption
- collection_type: open
  name: MTN Usage Management
  slug: open-mtn-group-usage-management
- collection_type: open
  name: MTN Messaging USSD API
  slug: open-mtn-group-ussd
- collection_type: open
  name: Mobile Money Withdrawals v1
  slug: open-mtn-group-withdrawals-v1
common:
- group: design
  href: https://artifacts.apis.io/mtn-group/rules/mtn-group-rules.yml
  title: ''
  type: Spectral
  url: rules/mtn-group-rules.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/json-ld/mtn-group-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mtn-group-context.jsonld
- group: design
  href: https://artifacts.apis.io/mtn-group/vocabulary/mtn-group-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mtn-group-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/errors/mtn-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mtn-group-problem-types.yml
- group: other
  href: https://artifacts.apis.io/mtn-group/hosts/mtn-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mtn-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/mtn-group/vendors/mtn-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mtn-group-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.mtn.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.mtn.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.mtn.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.mtn.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mtn.com/feed/
- group: other
  href: https://artifacts.apis.io/mtn-group/capabilities/mtn-group-capability-edges.yml
  title: MTN Group Business Capability Map
  type: CapabilityMap
  url: capabilities/mtn-group-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-account-decisioning-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-account-decisioning-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-customer-bill-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-customer-bill-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-loans-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-loans-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-subscriber-details-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-subscriber-details-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-subscriber-type-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-subscriber-type-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-provisioning-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-provisioning-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-unified-balance-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-unified-balance-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-resourceinventorymanagement-tmf639-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-resourceinventorymanagement-tmf639-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-sales-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-sales-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-service-activation-and-configuration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-service-activation-and-configuration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-service-ordering-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-service-ordering-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-bss-tt-oauth-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-bss-tt-oauth-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-balance-management-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-balance-management-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-callmeback-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-callmeback-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-callmeback-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-callmeback-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-rcs-communication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-rcs-communication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-communication-management-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-communication-management-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf681-communication-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf681-communication-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-ayo-preapproval-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-ayo-preapproval-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-content-push-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-content-push-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-bill-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-bill-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-billing-token-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-billing-token-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-nigeria-data-gifting-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-nigeria-data-gifting-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-nigeria-customer-datashare-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-nigeria-customer-datashare-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-delivery-booking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-delivery-booking-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-identification-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-identification-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-kyc-consent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-kyc-consent-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-loyalty-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-loyalty-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-management-coe-za-preprod-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-management-coe-za-preprod-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-pin-management-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-pin-management-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-promotion-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-promotion-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-survey-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-survey-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-data-transfer-ng-prod-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-data-transfer-ng-prod-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-datatransfer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-datatransfer-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-device-swap-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-device-swap-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-720-digital-identity-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-720-digital-identity-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-digital-partner-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-digital-partner-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-document-managment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-document-managment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-document-management-tmf667-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-document-management-tmf667-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf688-event-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf688-event-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-eec-token-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-eec-token-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-insurance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-insurance-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-iot-device-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-iot-device-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-hcm-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-hcm-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-logback-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-logback-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-loyalty-management-tmf658-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-loyalty-management-tmf658-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-rcs-capability-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-rcs-capability-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-medallia-sms-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-medallia-sms-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-advertising-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-advertising-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-advertising-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-advertising-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mobile-customer-information-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mobile-customer-information-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-withdrawals-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-withdrawals-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-momo-verification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-momo-verification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-ayoaccountholderinfo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-ayoaccountholderinfo-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-agent-profile-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-agent-profile-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-account-management-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-account-management-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-kyc-api-v1-product-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-kyc-api-v1-product-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-kyc-verification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-kyc-verification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-loans-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-loans-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-locations-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-locations-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-customer-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-customer-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-plans-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-plans-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-profiles-api-v2-product-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-profiles-api-v2-product-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-risk-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-risk-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-customer-score-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-customer-score-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-simverification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-simverification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-subscription-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-subscription-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-g2m-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-g2m-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-oauth-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-oauth-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-merchant-provisioning-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-merchant-provisioning-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-sms-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-sms-api-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-ussd-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-ussd-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-product-offering-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-product-offering-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-product-offering-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-product-offering-api-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-ng-retailer-productivity-tracking-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-ng-retailer-productivity-tracking-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf633-shopping-cart-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf633-shopping-cart-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-siebel-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-siebel-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-party-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-party-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-usage-management-tmf635-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-usage-management-tmf635-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-usage-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-usage-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtnid-getinfo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtnid-getinfo-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-notification-production-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-notification-production-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-notification-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-notification-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-order-fulfillment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-order-fulfillment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-party-interaction-tmf683-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-party-interaction-tmf683-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-party-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-party-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-rwanda-party-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-rwanda-party-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-payment-methods-management-sa-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-payment-methods-management-sa-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-payments-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-payments-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-prepay-balance-management-tmf654-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-prepay-balance-management-tmf654-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-product-catalog-coe-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-product-catalog-coe-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-product-catalog-management-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-product-catalog-management-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-product-catalogue-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-product-catalogue-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-product-catalog-tmf620-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-product-catalog-tmf620-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-product-ordering-coe-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-product-ordering-coe-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-product-ordering-tmf622-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-product-ordering-tmf622-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-resource-config-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-resource-config-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-resource-ordering-tmf652-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-resource-ordering-tmf652-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-service-activation-tmf678-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-service-activation-tmf678-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-job-card-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-job-card-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-ticket-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-ticket-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-mtn-sms-interface-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-mtn-sms-interface-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-sms-v3-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-sms-v3-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-sim-management-staging-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-sim-management-staging-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-sim-swap-verification-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-sim-swap-verification-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-subscriber-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-subscriber-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-taxation-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-taxation-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-trouble-ticket-tmf621-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-trouble-ticket-tmf621-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf629-customer-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf629-customer-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf637-product-inventory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf637-product-inventory-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-account-management-coe-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-account-management-coe-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-payment-management-tmf676-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-payment-management-tmf676-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-resource-pool-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-resource-pool-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-tmf-usage-consumption-tmf677-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-tmf-usage-consumption-tmf677-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mtn-group/overlays/mtn-group-usage-consumption-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mtn-group-usage-consumption-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mtn-group/agentic-access/mtn-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mtn-group-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mtn-group/security/mtn-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mtn-group-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mtn-group/scopes/mtn-group-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mtn-group-scopes.yml
- group: auth
  href: https://artifacts.apis.io/mtn-group/authentication/mtn-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mtn-group-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.mtn.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.mtn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.mtn.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.mtn.com/products
- group: start
  title: ''
  type: DeveloperPortal
  url: https://momodeveloper.mtn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://momodeveloper.mtn.com/api-documentation
- group: start
  title: ''
  type: SignUp
  url: https://developers.mtn.com/register
- group: start
  title: ''
  type: SignUp
  url: https://momodeveloper.mtn.com/signup
- group: auth
  title: ''
  type: Authentication
  url: https://developers.mtn.com/getting-started
- group: operate
  title: ''
  type: FAQ
  url: https://developers.mtn.com/faq
- group: operate
  title: ''
  type: Support
  url: https://developers.mtn.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.mtn.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developers.mtn.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MTN-Group
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mtn/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/MTNGroup
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/TheMTNGroup
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.mtn.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.mtn.com/news/
- group: operate
  title: ''
  type: Community
  url: https://momodevelopercommunity.mtn.com/
- group: operate
  title: ''
  type: Support
  url: https://momodeveloper.mtn.com/contact-support
- group: start
  title: ''
  type: Login
  url: https://developers.mtn.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://momodeveloper.mtn.com/API-collections
- group: other
  title: ''
  type: BestPractices
  url: https://momodeveloper.mtn.com/best-practices
- group: design
  title: ''
  type: ErrorCodes
  url: https://developers.mtn.com/getting-started/response-and-error-codes
- group: agent
  href: https://artifacts.apis.io/mtn-group/mcp/mtn-group-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mtn-group-mcp.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/conformance/mtn-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mtn-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/errors/mtn-group-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mtn-group-error-codes.yml
- group: build
  href: https://artifacts.apis.io/mtn-group/errors/mtn-group-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/mtn-group-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/lifecycle/mtn-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mtn-group-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.mtn.com/getting-started/things-every-developer-should-know
- group: start
  href: https://artifacts.apis.io/mtn-group/sandbox/mtn-group-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mtn-group-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/conventions/mtn-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mtn-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/conventions/mtn-group-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mtn-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/components/mtn-group-components.yml
  title: ''
  type: Components
  url: components/mtn-group-components.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/data-model/mtn-group-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mtn-group-data-model.yml
- group: design
  href: https://artifacts.apis.io/mtn-group/asyncapi/mtn-group-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mtn-group-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/mtn-group-send-sms.md
  title: Send an SMS and track delivery
  type: AgentSkill
  url: skills/mtn-group-send-sms.md
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/mtn-group-collect-a-payment.md
  title: Collect and reconcile a payment
  type: AgentSkill
  url: skills/mtn-group-collect-a-payment.md
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/mtn-group-momo-request-to-pay.md
  title: Request a MoMo payment and handle the callback
  type: AgentSkill
  url: skills/mtn-group-momo-request-to-pay.md
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/mtn-group-place-a-product-order.md
  title: Place a TM Forum product order
  type: AgentSkill
  url: skills/mtn-group-place-a-product-order.md
- group: agent
  href: https://artifacts.apis.io/mtn-group/skills/mtn-group-manage-subscriptions.md
  title: Subscribe a customer to a value-added service
  type: AgentSkill
  url: skills/mtn-group-manage-subscriptions.md
- group: commercial
  href: https://artifacts.apis.io/mtn-group/terms/mtn-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mtn-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mtn-group/privacy/mtn-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mtn-group-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/mtn-group/deprecation/mtn-group-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/mtn-group-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/mtn-group/eligibility/mtn-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mtn-group-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mtn-group/ai-preferences/mtn-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mtn-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mtn-group/data-license/mtn-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mtn-group-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: OpenAPI spec downloads require login, blocking unauthenticated access.
  evidence:
  - status: 302
    url: https://developers.mtn.com/products/mtn-advertising-api-v1/download/swagger
  reason: auth-required
  state: gated
created: '2026-07-25'
description: 'MTN Group is Africa''s largest mobile network operator, headquartered in Johannesburg, South Africa, serving roughly 290 million subscribers across around 16 markets in Africa. Beyond mobile voice, data and enterprise connectivity it runs MoMo, one of the continent''s largest mobile-money platforms. Unusually for a carrier, MTN publishes a genuinely open developer surface: the MTN Developer Platform (MADAPI) at developers.mtn.com lists 221 API products across 15 African markets and lets anyone download the OpenAPI/Swagger definition for a product without an account, and momodeveloper.mtn.com is a self-serve Azure API Management portal with a sandbox for the MoMo Collection, Disbursements and Remittance APIs. Its catalogue is heavily TM Forum Open API shaped (TMF620, TMF621, TMF622, TMF629, TMF632, TMF633, TMF635, TMF637, TMF639, TMF652, TMF654, TMF658, TMF666, TMF667, TMF676, TMF677, TMF678, TMF681, TMF683, TMF685, TMF688, TMF720). MTN South Africa is a GSMA Open Gateway participant
  — it announced Number Verification and SIM Swap with Cell C and Telkom in February 2024 — but nothing in its published catalogue is CAMARA-shaped: its SIM Swap and Device Swap APIs are MTN-proprietary designs secured with OAuth2 client-credentials rather than the CAMARA OIDC/CIBA profile, and no CAMARA API is callable from either portal. MTN is not an Aduna shareholder. Sandbox access is self-serve; production access is vetted and commercially negotiated.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccountDecisioningDetails
  property_count: 3
  slug: mtn-group-account-decisioning-details
- name: AccountStatusResponse
  property_count: 3
  slug: mtn-group-account-status-response
- name: AccountholderStatus
  property_count: 6
  slug: mtn-group-accountholder-status
- name: ActHLRfresh
  property_count: 2
  slug: mtn-group-act-hlrfresh
- name: ActivateTokenRequest
  property_count: 2
  slug: mtn-group-activate-token-request
- name: Add_User_Response
  property_count: 6
  slug: mtn-group-add-user-response
- name: Add_User
  property_count: 6
  slug: mtn-group-add-user
- name: Admin_Suspend_Response
  property_count: 1
  slug: mtn-group-admin-suspend-response
- name: Admin_Suspend
  property_count: 1
  slug: mtn-group-admin-suspend
- name: AffordabilityRequest
  property_count: 4
  slug: mtn-group-affordability-request
- name: agentFLAG
  property_count: 6
  slug: mtn-group-agent-flag
- name: AgentLinks
  property_count: 1
  slug: mtn-group-agent-links
- name: Agent
  property_count: 6
  slug: mtn-group-agent
- name: ApiResponse
  property_count: 6
  slug: mtn-group-api-response
- name: APIResponse
  property_count: 1
  slug: mtn-group-apiresponse
- name: ApplicationRequest
  property_count: 6
  slug: mtn-group-application-request
- name: ApplicationResponse
  property_count: 4
  slug: mtn-group-application-response
- name: AppliedCustomerBillingRate
  property_count: 18
  slug: mtn-group-applied-customer-billing-rate
- name: assetDetailsResponse
  property_count: 4
  slug: mtn-group-asset-details-response
- name: AuthResponse
  property_count: 6
  slug: mtn-group-auth-response
- name: ayoSummaryResponse
  property_count: 6
  slug: mtn-group-ayo-summary-response
- name: BalanceTopUpRequest
  property_count: 5
  slug: mtn-group-balance-top-up-request
- name: BalanceTopUpResponse
  property_count: 3
  slug: mtn-group-balance-top-up-response
- name: BalanceTransferBody
  property_count: 6
  slug: mtn-group-balance-transfer-body
- name: bankDetails
  property_count: 5
  slug: mtn-group-bank-details
- name: BasicKYCRequestData
  property_count: 14
  slug: mtn-group-basic-kycrequest-data
- name: BokuCallbackResponse
  property_count: 5
  slug: mtn-group-boku-callback-response
- name: BokuCallback
  property_count: 9
  slug: mtn-group-boku-callback
- name: bookingAvailabilityResponse
  property_count: 5
  slug: mtn-group-booking-availability-response
- name: BucketBalance
  property_count: 13
  slug: mtn-group-bucket-balance
- name: CallMeBackRequest
  property_count: 3
  slug: mtn-group-call-me-back-request
- name: CallbackInfo
  property_count: 3
  slug: mtn-group-callback-info
- name: CallbackResponse
  property_count: 4
  slug: mtn-group-callback-response
- name: callmeback_response
  property_count: 4
  slug: mtn-group-callmeback-response
- name: cancelBookingRequest
  property_count: 5
  slug: mtn-group-cancel-booking-request
- name: cancelPreapprovalRequest
  property_count: 3
  slug: mtn-group-cancel-preapproval-request
- name: cancelPreapprovalResponse
  property_count: 2
  slug: mtn-group-cancel-preapproval-response
- name: CancelProductOrderResponse
  property_count: 6
  slug: mtn-group-cancel-product-order-response
- name: ChangePinResponse
  property_count: 5
  slug: mtn-group-change-pin-response
- name: checkResponse
  property_count: 4
  slug: mtn-group-check-response
- name: CommunicationMessage_2
  property_count: 5
  slug: mtn-group-communication-message-2
- name: CommunicationMessage_Create2
  property_count: 9
  slug: mtn-group-communication-message-create2
- name: CommunicationMessage_outboundMessageWithMedia
  property_count: 5
  slug: mtn-group-communication-message-outbound-message-with-media
- name: CommunicationMessage
  property_count: 4
  slug: mtn-group-communication-message
- name: ConsentRequest
  property_count: 4
  slug: mtn-group-consent-request
- name: ConsumerInformation
  property_count: 8
  slug: mtn-group-consumer-information
- name: ConsumersListResponse
  property_count: 5
  slug: mtn-group-consumers-list-response
- name: createCaseRequest
  property_count: 4
  slug: mtn-group-create-case-request
- name: createCaseResponse
  property_count: 3
  slug: mtn-group-create-case-response
- name: CreateLoyaltyBurn
  property_count: 2
  slug: mtn-group-create-loyalty-burn
- name: CreateLoyaltyMember
  property_count: 6
  slug: mtn-group-create-loyalty-member-ref
- name: CreateOrderResponse
  property_count: 4
  slug: mtn-group-create-order-response
- name: CreatePinResponse
  property_count: 4
  slug: mtn-group-create-pin-response
- name: CreateRequest
  property_count: 13
  slug: mtn-group-create-request
- name: createSalesLeadResponse
  property_count: 5
  slug: mtn-group-create-sales-lead-response
- name: createUrlRequest
  property_count: 3
  slug: mtn-group-create-url-request
- name: createUrlResponse
  property_count: 4
  slug: mtn-group-create-url-response
- name: createVASRequestV4
  property_count: 16
  slug: mtn-group-create-vasrequest-v4
- name: createVASRequestV5
  property_count: 17
  slug: mtn-group-create-vasrequest-v5
- name: createVASRequestV6
  property_count: 19
  slug: mtn-group-create-vasrequest-v6
- name: Credential
  property_count: 2
  slug: mtn-group-credential
- name: CreditInfoRequest
  property_count: 1
  slug: mtn-group-credit-info-request
- name: CustomerBillOnDemand_Create
  property_count: 10
  slug: mtn-group-customer-bill-on-demand-create
- name: CustomerBillOnDemand
  property_count: 12
  slug: mtn-group-customer-bill-on-demand
- name: CustomerBill
  property_count: 25
  slug: mtn-group-customer-bill
- name: CustomerBill_Update
  property_count: 4
  slug: mtn-group-customer-bill-update
- name: Customer_Create_Response
  property_count: 5
  slug: mtn-group-customer-create-response
- name: Customer_Create
  property_count: 8
  slug: mtn-group-customer-create
- name: customerDetails_Request
  property_count: 11
  slug: mtn-group-customer-details-request
- name: CustomerPremium
  property_count: 3
  slug: mtn-group-customer-premium
- name: Customer
  property_count: 18
  slug: mtn-group-customer
- name: CustomerSetLangResponse
  property_count: 7
  slug: mtn-group-customer-set-lang-response
- name: Customer_Update_Response
  property_count: 2
  slug: mtn-group-customer-update-response
- name: Customer_Update
  property_count: 15
  slug: mtn-group-customer-update
- name: CustomerVerificationResponse
  property_count: 7
  slug: mtn-group-customer-verification-response
- name: DataGiftingResponse
  property_count: 5
  slug: mtn-group-data-gifting-response
- name: DataResponse
  property_count: 6
  slug: mtn-group-data-response
- name: DeactivateTokenRequest
  property_count: 10
  slug: mtn-group-deactivate-token-request
- name: debitRequest
  property_count: 11
  slug: mtn-group-debit-request
- name: debitResponse
  property_count: 5
  slug: mtn-group-debit-response
- name: deliveryStatusResponse
  property_count: 5
  slug: mtn-group-delivery-status-response
- name: deviceSwapRequest
  property_count: 3
  slug: mtn-group-device-swap-request
- name: deviceSwapResponse
  property_count: 5
  slug: mtn-group-device-swap-response
- name: Devices
  property_count: 1
  slug: mtn-group-devices
- name: Document_Create
  property_count: 16
  slug: mtn-group-document-create
- name: Document
  property_count: 19
  slug: mtn-group-document
- name: Document_Update
  property_count: 5
  slug: mtn-group-document-update
- name: Document2
  property_count: 18
  slug: mtn-group-document2
- name: DynamicProductOffering
  property_count: 4
  slug: mtn-group-dynamic-product-offering
- name: EecTokenResponse
  property_count: 5
  slug: mtn-group-eec-token-response
- name: eligibilityCheckResponse
  property_count: 10
  slug: mtn-group-eligibility-check-response
- name: Eligibility
  property_count: 3
  slug: mtn-group-eligibility
- name: Error
  property_count: 5
  slug: mtn-group-error
- name: Event_Create
  property_count: 17
  slug: mtn-group-event-create
- name: Event
  property_count: 17
  slug: mtn-group-event
- name: EventSubscriptionInput
  property_count: 2
  slug: mtn-group-event-subscription-input
- name: EventSubscription
  property_count: 3
  slug: mtn-group-event-subscription
- name: externalBookingRequest
  property_count: 38
  slug: mtn-group-external-booking-request
- name: FaceMatchingRequest
  property_count: 7
  slug: mtn-group-face-matching-request
- name: FinancialTransactionList
  property_count: 1
  slug: mtn-group-financial-transaction-list
- name: FinancialTransaction
  property_count: 35
  slug: mtn-group-financial-transaction
- name: findBookingResponse
  property_count: 5
  slug: mtn-group-find-booking-response
- name: fraudRiskAssessment
  property_count: 5
  slug: mtn-group-fraud-risk-assessment
- name: fullVetAssessmentResponse
  property_count: 5
  slug: mtn-group-full-vet-assessment-response
- name: GenerateOTPResponse
  property_count: 5
  slug: mtn-group-generate-otpresponse
- name: generateQAResponse
  property_count: 6
  slug: mtn-group-generate-qaresponse
- name: geoTagging
  property_count: 4
  slug: mtn-group-geo-tagging
- name: getBalancesResponse
  property_count: 12
  slug: mtn-group-get-balances-response
- name: getBookingResponse
  property_count: 5
  slug: mtn-group-get-booking-response
- name: GetDealsResponse
  property_count: 4
  slug: mtn-group-get-deals-response
- name: GetProfileDetailsResponse
  property_count: 4
  slug: mtn-group-get-profile-details-response
- name: getUserResponse
  property_count: 5
  slug: mtn-group-get-user-response
- name: Hub_Create
  property_count: 5
  slug: mtn-group-hub-create
- name: Hub
  property_count: 6
  slug: mtn-group-hub
- name: identityStatusResponse
  property_count: 5
  slug: mtn-group-identity-status-response
- name: InboundRequest
  property_count: 8
  slug: mtn-group-inbound-request
- name: InboundResponse
  property_count: 5
  slug: mtn-group-inbound-response
- name: inboundSMSMessageResponse
  property_count: 5
  slug: mtn-group-inbound-smsmessage-response
- name: Individual
  property_count: 36
  slug: mtn-group-individual
- name: installationConfirmationDetailsRequest
  property_count: 7
  slug: mtn-group-installation-confirmation-details-request
- name: InvitationReqObject
  property_count: 9
  slug: mtn-group-invitation-req-object
- name: InvitationRespObject
  property_count: 5
  slug: mtn-group-invitation-resp-object
- name: KYCRequestDataScore
  property_count: 9
  slug: mtn-group-kycrequest-data-score
- name: KYCVerificationResponse
  property_count: 7
  slug: mtn-group-kycverification-response
- name: lastChangeDateResponse
  property_count: 5
  slug: mtn-group-last-change-date-response
- name: leaveBalanceResponse
  property_count: 5
  slug: mtn-group-leave-balance-response
- name: LicenseRequest
  property_count: 16
  slug: mtn-group-license-request
- name: LinkAccountData
  property_count: 5
  slug: mtn-group-link-account-data
- name: Loan
  property_count: 3
  slug: mtn-group-loan
- name: LoyaltyBurn
  property_count: 9
  slug: mtn-group-loyalty-burn-create-ref
- name: LoyaltyBalanceTransferResponse
  property_count: 3
  slug: mtn-group-loyalty-success-response
- name: LoyaltyTransaction
  property_count: 13
  slug: mtn-group-loyalty-transaction-ref
- name: MediaResponse
  property_count: 3
  slug: mtn-group-media-response
- name: MessageMediaResponse
  property_count: 4
  slug: mtn-group-message-media-response
- name: MessageSentResponse
  property_count: 1
  slug: mtn-group-message-sent-response-sms
- name: MomoRegistrationResponse
  property_count: 4
  slug: mtn-group-momo-registration-response
- name: MonitorAttributeValueChangeEvent
  property_count: 11
  slug: mtn-group-monitor-attribute-value-change-event
- name: Monitor
  property_count: 9
  slug: mtn-group-monitor
- name: newTicket
  property_count: 21
  slug: mtn-group-new-ticket
- name: OfferCategoryResponse
  property_count: 6
  slug: mtn-group-offer-category-response
- name: OfferResponse
  property_count: 6
  slug: mtn-group-offer-response
- name: openOrdersResponse
  property_count: 4
  slug: mtn-group-open-orders-response
- name: optinRequest
  property_count: 3
  slug: mtn-group-optin-request
- name: optinResponse
  property_count: 4
  slug: mtn-group-optin-response
- name: orderVetAssessmentResponse
  property_count: 5
  slug: mtn-group-order-vet-assessment-response
- name: Organization_Create
  property_count: 16
  slug: mtn-group-organization-create
- name: Organization
  property_count: 25
  slug: mtn-group-organization
- name: Organization_Update
  property_count: 21
  slug: mtn-group-organization-update
- name: OutboundPollResponse
  property_count: 4
  slug: mtn-group-outbound-poll-response
- name: OutboundRequest
  property_count: 5
  slug: mtn-group-outbound-request
- name: OutboundResponse
  property_count: 5
  slug: mtn-group-outbound-response
- name: outboundSMSMessageRequest
  property_count: 4
  slug: mtn-group-outbound-smsmessage-request
- name: outboundSubscriptionDeleteResponse
  property_count: 5
  slug: mtn-group-outbound-subscription-delete-response
- name: OutstandingAmount
  property_count: 5
  slug: mtn-group-outstanding-amount
- name: PartyAccount
  property_count: 5
  slug: mtn-group-party-account
- name: PartyInteraction_Create
  property_count: 18
  slug: mtn-group-party-interaction-create
- name: PartyInteraction
  property_count: 21
  slug: mtn-group-party-interaction
- name: PartyRoleRiskAssessment_Create
  property_count: 7
  slug: mtn-group-party-role-risk-assessment-create
- name: PaymentMethodType
  property_count: 3
  slug: mtn-group-payment-method-type
- name: PCMData
  property_count: 1
  slug: mtn-group-pcmdata
- name: PostVASRequestV3
  property_count: 8
  slug: mtn-group-post-vasrequest-v3
- name: PostVASResponseV2
  property_count: 4
  slug: mtn-group-post-vasresponse-v2
- name: preapprovalRequest
  property_count: 8
  slug: mtn-group-preapproval-request
- name: preapprovalResponse
  property_count: 4
  slug: mtn-group-preapproval-response
- name: PremiumRequest
  property_count: 8
  slug: mtn-group-premium-request
- name: ProductEligibilityResponse
  property_count: 11
  slug: mtn-group-product-eligibility-response
- name: ProductOrder_Create2
  property_count: 9
  slug: mtn-group-product-order-create2
- name: productOrderDelete
  property_count: 5
  slug: mtn-group-product-order-delete
- name: ProductProgramUpdate
  property_count: 5
  slug: mtn-group-product-program-categories-response-data
- name: ProductProgram
  property_count: 10
  slug: mtn-group-product-program-ref
- name: Product
  property_count: 2
  slug: mtn-group-product
- name: ProviderEligibilityResponse
  property_count: 4
  slug: mtn-group-provider-eligibility-response
- name: ProviderShareResponse
  property_count: 5
  slug: mtn-group-provider-share-response
- name: provinceResponse
  property_count: 5
  slug: mtn-group-province-response
- name: provisionResponse
  property_count: 6
  slug: mtn-group-provision-response
- name: PurchaseCustomerRequest
  property_count: 22
  slug: mtn-group-purchase-customer-request
- name: QnABody
  property_count: 1
  slug: mtn-group-qn-abody
- name: queryData
  property_count: 3
  slug: mtn-group-query-data
- name: queryResponse
  property_count: 4
  slug: mtn-group-query-response
- name: QuotationRequest
  property_count: 3
  slug: mtn-group-quotation-request
- name: QuotationResponse
  property_count: 4
  slug: mtn-group-quotation-response
- name: ReceivePollResponse
  property_count: 2
  slug: mtn-group-receive-poll-response
- name: ReconRequest
  property_count: 3
  slug: mtn-group-recon-request
- name: ReconResponse
  property_count: 4
  slug: mtn-group-recon-response
- name: refundRequest
  property_count: 9
  slug: mtn-group-refund-request
- name: refundResponse
  property_count: 5
  slug: mtn-group-refund-response
- name: RegistrationRequestBody
  property_count: 4
  slug: mtn-group-registration-request-body
- name: reportWrapper
  property_count: 2
  slug: mtn-group-report-wrapper
- name: resetPinResponse
  property_count: 4
  slug: mtn-group-reset-pin-response
- name: ResourceAttributeValueChangeEvent
  property_count: 11
  slug: mtn-group-resource-attribute-value-change-event
- name: Resource_Create
  property_count: 21
  slug: mtn-group-resource-create
- name: ResourceFunction
  property_count: 21
  slug: mtn-group-resource-function
- name: ResourceOrder_Create
  property_count: 20
  slug: mtn-group-resource-order-create
- name: ResourceOrder
  property_count: 22
  slug: mtn-group-resource-order
- name: resourceReference
  property_count: 5
  slug: mtn-group-resource-reference
- name: resourceReferencev3
  property_count: 4
  slug: mtn-group-resource-referencev3
- name: Resource
  property_count: 23
  slug: mtn-group-resource
- name: Resource_Update
  property_count: 21
  slug: mtn-group-resource-update
- name: Response_Catalog
  property_count: 4
  slug: mtn-group-response-catalog
- name: Response_Catalog2
  property_count: 4
  slug: mtn-group-response-catalog2
- name: Response_Category_ID
  property_count: 4
  slug: mtn-group-response-category-id
- name: Response_LinkedNumber
  property_count: 4
  slug: mtn-group-response-linked-number
- name: Response_ProductCatalogue
  property_count: 6
  slug: mtn-group-response-product-catalogue
- name: Response_ProductOffering
  property_count: 9
  slug: mtn-group-response-product-offering
- name: response
  property_count: 3
  slug: mtn-group-response
- name: Response_Subscriber
  property_count: 4
  slug: mtn-group-response-subscriber
- name: ResponseUsageConsumptionDetailedReport
  property_count: 4
  slug: mtn-group-response-usage-consumption-detailed-report
- name: ResponseUsageConsumptionSummary
  property_count: 4
  slug: mtn-group-response-usage-consumption-summary
- name: Result
  property_count: 3
  slug: mtn-group-result
- name: returnToSender_Response
  property_count: 5
  slug: mtn-group-return-to-sender-response
- name: RevisionPatchResponse
  property_count: 9
  slug: mtn-group-revision-patch-response
- name: RevisionRequest
  property_count: 3
  slug: mtn-group-revision-request
- name: RevisionResponse
  property_count: 7
  slug: mtn-group-revision-response
- name: roamingProductOffering
  property_count: 6
  slug: mtn-group-roaming-product-offering
- name: RoleRequest
  property_count: 1
  slug: mtn-group-role-request
- name: Header
  property_count: 6
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-banktech-crb-record-header
- name: PersonalProfile
  property_count: 10
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-banktech-crb-record-personal-profile
- name: ScoreOutput
  property_count: 7
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-banktech-crb-record-score-output
- name: Summary
  property_count: 7
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-banktech-crb-record-summary
- name: UsageDataResponse
  property_count: 69
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-data-usage-data-response
- name: MomoTransactionResponse
  property_count: 12
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-res-momo-transaction-response
- name: RechargeResponse
  property_count: 13
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-res-recharge-response
- name: UsageChargeResponse
  property_count: 11
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-res-usage-charge-response
- name: UsageResponse
  property_count: 23
  slug: mtn-group-rw-co-mtn-usage-aggregator-model-res-usage-response
- name: SalesLead_Create
  property_count: 4
  slug: mtn-group-sales-lead-create
- name: ScoreReportResponse
  property_count: 5
  slug: mtn-group-score-report-response
- name: SendInvitaionResponse
  property_count: 4
  slug: mtn-group-send-invitaion-response
- name: SendSMS
  property_count: 5
  slug: mtn-group-send-sms
- name: ServiceAttributeValueChangeEvent
  property_count: 11
  slug: mtn-group-service-attribute-value-change-event
- name: Service_Create
  property_count: 27
  slug: mtn-group-service-create
- name: Service
  property_count: 14
  slug: mtn-group-service
- name: Service_Update
  property_count: 26
  slug: mtn-group-service-update
- name: ShortCodeSubscription
  property_count: 4
  slug: mtn-group-short-code-subscription
- name: SIMActivationStatus
  property_count: 6
  slug: mtn-group-simactivation-status
- name: SIMRecycleStatus
  property_count: 6
  slug: mtn-group-simrecycle-status
- name: simswapIndicatorResponse
  property_count: 5
  slug: mtn-group-simswap-indicator-response
- name: simswapResponse
  property_count: 5
  slug: mtn-group-simswap-response
- name: SIMSwapStatus
  property_count: 6
  slug: mtn-group-simswap-status
- name: SMSData
  property_count: 1
  slug: mtn-group-smsdata
- name: SubscriberAttributeV2Response
  property_count: 22
  slug: mtn-group-subscriber-attribute-v2-response
- name: SubscriberAttributeV3Response
  property_count: 7
  slug: mtn-group-subscriber-attribute-v3-response
- name: subscriberTypeResponse
  property_count: 6
  slug: mtn-group-subscriber-type-response
- name: SubscriptionRequest
  property_count: 3
  slug: mtn-group-subscription-request
- name: SubscriptionResponse
  property_count: 5
  slug: mtn-group-subscription-response
- name: subscription
  property_count: 15
  slug: mtn-group-subscription
- name: suburbResponse
  property_count: 5
  slug: mtn-group-suburb-response
- name: SuccessConsentResponse
  property_count: 4
  slug: mtn-group-success-consent-response
- name: SuccessResponse
  property_count: 6
  slug: mtn-group-success-response
- name: Success
  property_count: 4
  slug: mtn-group-success
- name: SuccessToken
  property_count: 14
  slug: mtn-group-success-token
- name: surveyInvitationResponse
  property_count: 5
  slug: mtn-group-survey-invitation-response
- name: ticketResponse
  property_count: 6
  slug: mtn-group-ticket-response
- name: TicketTrackResponse
  property_count: 4
  slug: mtn-group-ticket-track-response
- name: TopicChangeEvent
  property_count: 14
  slug: mtn-group-topic-change-event
- name: TopicCreateEvent
  property_count: 12
  slug: mtn-group-topic-create-event
- name: Topic_Create
  property_count: 6
  slug: mtn-group-topic-create
- name: TopicDeleteEvent
  property_count: 12
  slug: mtn-group-topic-delete-event
- name: Topic
  property_count: 8
  slug: mtn-group-topic
- name: townResponse
  property_count: 5
  slug: mtn-group-town-response
- name: TransferBalance
  property_count: 27
  slug: mtn-group-transfer-balance
- name: TroubleTicketResponse
  property_count: 51
  slug: mtn-group-trouble-ticket-response
- name: unsubscribe
  property_count: 5
  slug: mtn-group-unsubscribe
- name: updateBookingRequest
  property_count: 39
  slug: mtn-group-update-booking-request
- name: UpdateFRIResponse
  property_count: 4
  slug: mtn-group-update-friresponse
- name: UpdateIncidentRequest
  property_count: 6
  slug: mtn-group-update-incident-request
- name: UpdateSubscriptionRequest
  property_count: 5
  slug: mtn-group-update-subscription-request
- name: UpdateTicketRequest
  property_count: 9
  slug: mtn-group-update-ticket-request
- name: updateTicket
  property_count: 26
  slug: mtn-group-update-ticket
- name: usageLimitRequest
  property_count: 7
  slug: mtn-group-usage-limit-request
- name: usageLimitResponse
  property_count: 4
  slug: mtn-group-usage-limit-response
- name: userIdentityResponse
  property_count: 5
  slug: mtn-group-user-identity-response
- name: UserReqObject
  property_count: 2
  slug: mtn-group-user-req-object
- name: ValidateCustomerRequest
  property_count: 8
  slug: mtn-group-validate-customer-request
- name: ValidateCustomerResponse
  property_count: 4
  slug: mtn-group-validate-customer-response
- name: ValidatePinResponse
  property_count: 4
  slug: mtn-group-validate-pin-response
- name: ValidateQnAResponse
  property_count: 4
  slug: mtn-group-validate-qn-aresponse
- name: ValidateSecurityAnswerResponse
  property_count: 4
  slug: mtn-group-validate-security-answer-response
- name: VASResponseV9
  property_count: 8
  slug: mtn-group-vasresponse-v9
- name: VerifyOTPResponse
  property_count: 5
  slug: mtn-group-verify-otpresponse
- name: VerifyRequest
  property_count: 3
  slug: mtn-group-verify-request
- name: ViewActiveVAS
  property_count: 4
  slug: mtn-group-view-active-vas
- name: WebData
  property_count: 1
  slug: mtn-group-web-data
- name: wigPushResponse
  property_count: 5
  slug: mtn-group-wig-push-response
- name: WithdrawalRequest
  property_count: 12
  slug: mtn-group-withdrawal-request
- name: WithdrawalResponse
  property_count: 3
  slug: mtn-group-withdrawal-response
jsonld:
- class_count: 120
  name: Mtn Group Context
  property_count: 154
  slug: mtn-group-context
layout: provider
modified: '2026-10-06'
name: MTN Group
nav: Providers
network: true
overview: 'MTN Group publishes 111 API contracts, indexed on the [APIs.io](https://apis.io/) network as 145 APIs, including Accessible to 3PP API, Accessible to USSD Gateway API, Activation API, and 142 more. Tagged areas include Telecommunications, South Africa, Africa, Mobile Network Operator, and Network APIs.


  The MTN Group catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MTN Group''s developer surface includes engineering blog, authentication, documentation, API reference, signup flow, FAQ, support, and 173 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: MTN Group API Rules
  rule_count: 63
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 24
  slug: mtn-group-rules
scopes:
- name: MTN Group Scopes
  scope_count: 2
  slug: mtn-group-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.6
      facet: regulatory
      mean: 20.4
      score: 37.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 52.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.5
  coverage:
    artifact_dirs: 44
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 62.9
    developer_ergonomics: 64.5
    discoverability: 82.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 89.3
      derived: 0
      marker_coverage: 0.0
      total: 141
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 37.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/mtn-group/mtn-group-2026-08-07T184423.png
security:
- kind: authentication
  name: MTN Group Authentication
  slug: mtn-group-authentication
  summary_line: apiKey/http/oauth2 · 7 schemes
- kind: domain-security
  name: MTN Group Domain Security
  slug: mtn-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Collect and reconcile a payment
  slug: mtn-group-collect-a-payment
  url: https://artifacts.apis.io/mtn-group/skills/mtn-group-collect-a-payment.md
- name: Subscribe a customer to a value-added service
  slug: mtn-group-manage-subscriptions
  url: https://artifacts.apis.io/mtn-group/skills/mtn-group-manage-subscriptions.md
- name: Request a MoMo payment and handle the callback
  slug: mtn-group-momo-request-to-pay
  url: https://artifacts.apis.io/mtn-group/skills/mtn-group-momo-request-to-pay.md
- name: Place a TM Forum product order
  slug: mtn-group-place-a-product-order
  url: https://artifacts.apis.io/mtn-group/skills/mtn-group-place-a-product-order.md
- name: Send an SMS and track delivery
  slug: mtn-group-send-sms
  url: https://artifacts.apis.io/mtn-group/skills/mtn-group-send-sms.md
slug: mtn-group
tags:
- Telecommunications
- South Africa
- Africa
- Mobile Network Operator
- Network APIs
- Open Gateway
- TM Forum
- BSS
- Mobile Money
- Messaging
- SMS
- USSD
- IoT
- SIM Swap
- Identity Verification
- Payments
website: https://www.mtn.com
---
