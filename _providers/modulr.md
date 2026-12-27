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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 138
  human_in_the_loop: 3
  name: Modulr Agentic Access
  operation_count: 212
  slug: modulr-agentic-access
  summary_line: 212 operations · 138 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Access Group
  name: Modulr Access Group API
  phrasing_intents:
  - id: updateAccessGroup
    intent: Rename an access group or change its accounts
    question: Can I rename an access group?
  - id: getAccessGroups
    intent: List access groups
    question: Which access groups does my customer have?
  - id: createAccessGroup
    intent: Create an access group
    question: How do I create a new access group?
  - id: getAccessGroup
    intent: Get an access group
    question: What accounts are in a given access group?
  phrasing_ops: 4
  slug: modulr-access-group-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Accounts
  name: Modulr Accounts API
  phrasing_intents:
  - id: getAccount
    intent: Get an account's details
    question: What are the details of a specific account?
  - id: editAccount
    intent: Edit an account's details
    question: How do I change an account's external reference?
  - id: updateSecuredFundingLimit
    intent: Set an account's secured funding limit
    question: How do I cap how much an account can borrow?
  - id: getAccountsByCustomer
    intent: List a customer's accounts
    question: Which accounts belong to a customer?
  - id: createAccount
    intent: Create an account for a customer
    question: How do I open a new account for a customer?
  - id: unblockAccount
    intent: Unblock an account
    question: How do I unblock an account that's been blocked?
  - id: closeAccount
    intent: Close an account
    question: How do I close an account?
  - id: blockAccount
    intent: Block an account
    question: How do I block an account?
  phrasing_ops: 9
  slug: modulr-accounts-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Asynchronous card task operations
  name: Modulr Async API
  phrasing_intents:
  - id: getAsyncTasks
    intent: List card tasks
    question: Which card tasks are still in progress?
  - id: getAsyncTask
    intent: Get a card task
    question: Has my card task finished?
  - id: getCreatePhysicalCardAsyncTasksByAccount
    intent: List create-physical-card tasks
    question: What card requests are pending for an account?
  phrasing_ops: 3
  slug: modulr-async-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Beneficiaries
  name: Modulr Beneficiaries API
  phrasing_intents:
  - id: createBeneficiary
    intent: Add a beneficiary for a customer
    question: How do I add a new beneficiary to a customer's account?
  - id: deleteBeneficiaries
    intent: Delete a customer's beneficiaries
    question: How do I remove beneficiaries from a customer's account?
  - id: getBeneficiaries
    intent: Find beneficiaries
    question: Which beneficiaries have been added to a customer's account?
  - id: getLocks
    intent: See what locked a beneficiary
    question: Why is a beneficiary locked, and which payments or rules caused it?
  phrasing_ops: 4
  slug: modulr-beneficiaries-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Cards Simulator API
  name: Modulr Card Simulator API
  phrasing_intents:
  - id: reverseCreditAuthorisation
    intent: Reverse a credit authorisation
    question: Can I reverse a pending credit authorisation before it becomes a charge?
  - id: createSettlement
    intent: Submit a settlement without an authorisation
    question: Can I post a settlement directly to reconciliation without a prior authorisation?
  - id: refund
    intent: Simulate a standalone card refund
    question: How do I simulate a refund on a card without a prior charge?
  - id: createOriginalCredit
    intent: Submit an original credit
    question: How do I post an original credit to a card?
  - id: reverseOriginalCredit
    intent: Reverse an original credit
    question: How do I reverse an original credit I posted earlier?
  - id: createOfflineTransaction
    intent: Simulate an offline transaction
    question: How do I simulate a card transaction that happens offline?
  - id: expireCard
    intent: Simulate a card expiry
    question: How do I simulate a card being expired?
  - id: createCreditAuthorisation
    intent: Submit a credit authorisation
    question: How do I submit a credit authorisation for a card?
  phrasing_ops: 17
  slug: modulr-card-simulator-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Cards API
  name: Modulr Cards API
  phrasing_intents:
  - id: updateCardAuthentication
    intent: Set knowledge-based authentication answers for a card
    question: How do I set the KBA answers for a cardholder's card?
  - id: getNotificationConfigurationsForAGivenPartnerAndReportType
    intent: Get a partner's card report notification settings
    question: Which emails receive a partner's card report notifications?
  - id: updateNotificationConfigurationsForAGivenPartnerAndReportType
    intent: Set a partner's card report notification emails
    question: How do I change the email addresses that get a partner's card report notifications?
  - id: deleteAllNotificationConfigurationsForAGivenPartnerAndReportType
    intent: Remove a partner's card report notification settings
    question: How do I stop a partner from getting card report notifications for one report type?
  - id: toggleNotificationsForAGivenPartnerAndReportType
    intent: Turn a partner's card report notifications on or off
    question: How do I turn card report notifications on or off for a partner?
  - id: bulkCreatePartnerCustomFieldKeys
    intent: Create custom field keys for a partner
    question: How do I add custom field keys to a partner?
  - id: getNotificationConfigurationsForAGivenCustomerAndReportType
    intent: Get a card report email config
    question: Which emails receive a card report type notification?
  - id: updateNotificationConfigurationsForAGivenCustomerAndReportType
    intent: Set card report email recipients
    question: How do I change who gets a card report notification?
  phrasing_ops: 51
  slug: modulr-cards-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Cards Bulk Operations API from Modulr — 3 operation(s) for cards bulk operations.
  name: Modulr Cards Bulk Operations API
  phrasing_intents:
  - id: getActiveBulkCardRequests
    intent: List my bulk card requests
    question: Which bulk card requests have I submitted that are still active?
  - id: submitBulkCardOperations
    intent: Submit bulk card operations
    question: How do I create, update or cancel many cards in one batch?
  - id: uploadBulkCards
    intent: Upload a CSV of bulk card operations
    question: Can I upload a CSV file to create, update or change card statuses in bulk?
  - id: getBulkCardsInfo
    intent: Get a bulk card request
    question: What is the status of a bulk card request I submitted?
  - id: deleteBulkRequest
    intent: Delete a bulk card request
    question: Can I delete a bulk card request that hasn't been processed yet?
  phrasing_ops: 5
  slug: modulr-cards-bulk-operations-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Channel Manager Card API from Modulr — 9 operation(s) for channel manager card.
  name: Modulr Channel Manager Card API
  phrasing_intents:
  - id: channelManagerUpdateCard
    intent: Update a virtual card
    question: Can I change the authorisation limit on a virtual card?
  - id: channelManagerUpdateCard_1
    intent: Remove a card's cancellation date
    question: Can I remove the cancellation date from a card without replacing it?
  - id: channelManagerReplaceCard
    intent: Replace a card
    question: How do I issue a replacement card after a card is stolen?
  - id: channelManagerUpdateCardCustomFields
    intent: Set a card's custom fields
    question: Can I update the custom fields on a card?
  - id: channelManagerCardEnquiry
    intent: Look up a card by PAN
    question: How do I find a card's details from its PAN?
  - id: channelManagerCreateCard
    intent: Create a virtual card
    question: How do I issue a new virtual card for a customer?
  - id: channelManagerGetCards
    intent: List cards
    question: Which cards does a customer hold?
  - id: channelManagerGetCardActivities
    intent: List card activities
    question: What transactions have happened on a card?
  phrasing_ops: 10
  slug: modulr-channel-manager-card-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Channel Manager Webhook Notifications API from Modulr — 3 operation(s) for channel manager webhook notifications.
  name: Modulr Channel Manager Webhook Notifications API
  phrasing_intents:
  - id: channelManagerGetWebhookNotifications
    intent: List webhook notification configurations
    question: Which webhook destinations are configured for my channel manager?
  - id: channelManagerCreateWebhookNotification
    intent: Create a webhook notification configuration
    question: How do I send channel manager webhook notifications to my own URL?
  - id: channelManagerGetWebhookNotification
    intent: Get one webhook notification configuration
    question: What destination and secret does a specific webhook notification use?
  - id: channelManagerUpdateWebhookNotification
    intent: Update a webhook notification configuration
    question: Can I change the destination of an existing webhook notification?
  - id: channelManagerGetWebhookNotifications_1
    intent: List a webhook's delivery failures
    question: Which deliveries of a webhook notification failed?
  phrasing_ops: 5
  slug: modulr-channel-manager-webhook-notifications-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Account Name Checks
  name: Modulr Confirmation of Payee API
  phrasing_intents:
  - id: createOutboundCop
    intent: Check a payee's account name
    question: Is a payee's bank account name confirmed before I pay them?
  - id: createOutboundCheckForPnv
    intent: Check a Direct Debit payer's name
    question: Can I verify a payer's name matches their bank account for Direct Debits?
  - id: getSrdAccounts
    intent: List sort codes needing secondary reference data
    question: Which sort codes require secondary reference data in account name checks?
  phrasing_ops: 3
  slug: modulr-confirmation-of-payee-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Customers
  name: Modulr Customers API
  phrasing_intents:
  - id: getCustomer
    intent: Get a customer by reference
    question: How do I look up a customer's details from their customer ID?
  - id: editCustomer
    intent: Edit a customer's details
    question: Can I change a customer's external reference after it was created?
  - id: patchCustomer
    intent: Patch a customer's compliance data
    question: Can I update only a customer's compliance data without touching the rest?
  - id: getCustomers
    intent: Find customers by reference or status
    question: How do I find customers by name or external reference?
  - id: createCustomer
    intent: Create a new customer
    question: How do I create a limited company customer with its directors?
  - id: createSdkKey
    intent: Create a customer verification SDK key
    question: How do I generate a short-lived key for a customer verification session?
  - id: createApplication
    intent: Create a new onboarding application
    question: How do I start a new onboarding application for a customer?
  - id: verifyApplication
    intent: Submit an application for KYB/KYC review
    question: How do I submit an application for initial KYB and KYC review?
  phrasing_ops: 27
  slug: modulr-customers-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Direct Debit Outbound Mandate Operations API from Modulr — 3 operation(s) for direct debit outbound mandate operations.
  name: Modulr Direct Debit Outbound Mandate Operations API
  phrasing_intents:
  - id: rejectCollection
    intent: Reject a direct debit collection
    question: How do I reject a direct debit collection claim?
  - id: cancelDdosMandate
    intent: Cancel a direct debit mandate
    question: How do I cancel a direct debit mandate?
  - id: retrieveMandates
    intent: List direct debit mandates for an account
    question: Which direct debit mandates does an account have?
  phrasing_ops: 3
  slug: modulr-direct-debit-outbound-mandate-operations-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Direct Debit operations
  name: Modulr Direct Debits API
  phrasing_intents:
  - id: createCollectionSchedule
    intent: Set up a direct debit collection schedule
    question: How do I set up a recurring direct debit collection for a mandate?
  - id: cancelMandate
    intent: Cancel a direct debit mandate
    question: How do I cancel a direct debit mandate?
  - id: createBulkMandate
    intent: Bulk create direct debit mandates
    question: Can I create many direct debit mandates in one request?
  - id: cancelBulkMandate
    intent: Bulk cancel direct debit mandates
    question: Can I cancel several mandates at once?
  - id: cancelCollectionSchedule
    intent: Cancel a direct debit collection schedule
    question: Can I stop a recurring direct debit collection schedule?
  - id: cancelCollection
    intent: Cancel a direct debit collection
    question: How do I cancel a single direct debit collection?
  - id: representCollection
    intent: Represent a direct debit collection
    question: How do I represent a direct debit collection?
  - id: createMandate
    intent: Set up a direct debit mandate
    question: How do I set up a direct debit mandate for a payee?
  phrasing_ops: 14
  slug: modulr-direct-debits-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Documents
  name: Modulr Document API
  phrasing_intents:
  - id: upload
    intent: Upload a document to the repository
    question: How do I upload a scanned ID or proof of address to the document repository?
  - id: upload_1
    intent: Upload a KYC or KYB document for a customer
    question: How do I upload a customer's ID or company documents during KYC?
  phrasing_ops: 2
  slug: modulr-document-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Upload payment files
  name: Modulr File Upload API
  phrasing_intents:
  - id: upload-payment-file
    intent: Upload a payment file for batch payments
    question: How do I upload a batch of payments as a file?
  - id: proceed
    intent: Create payments from an uploaded file
    question: How do I turn an uploaded payment file into batch payments?
  - id: proceed_1
    intent: Create payments from several uploaded files
    question: Can I create payments from multiple uploaded files in one request?
  - id: status
    intent: Check the status of an uploaded payment file
    question: Has my uploaded payment file been processed yet?
  - id: summaries
    intent: List summaries of child files in a payment file
    question: What child files were split out of a delegate payment file?
  phrasing_ops: 5
  slug: modulr-file-upload-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Inbound payments
  name: Modulr Inbound Payments API
  phrasing_intents:
  - id: createPayments
    intent: Credit an account with an inbound payment
    question: How do I credit a customer's account with a payment in sandbox?
  phrasing_ops: 1
  slug: modulr-inbound-payments-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Integration Notification API from Modulr — 3 operation(s) for integration notification.
  name: Modulr Integration Notification API
  phrasing_intents:
  - id: getCustomerWebhookNotificationSubscription
    intent: Get one webhook notification subscription
    question: What URL and retry settings does a customer's webhook subscription use?
  - id: editCustomerWebhookNotificationSubscription
    intent: Update a webhook notification subscription
    question: How do I change the URL a customer's webhook notification subscription posts to?
  - id: deleteCustomerWebhookNotificationSubscription
    intent: Delete a webhook notification subscription
    question: How do I stop a customer's webhook notifications from being sent?
  - id: getAllCustomerWebhookNotificationSubscriptions
    intent: List a customer's webhook notification subscriptions
    question: Which webhook notification subscriptions does a customer have set up?
  - id: addCustomerWebhookNotificationSubscription
    intent: Set up a webhook notification subscription
    question: How do I start receiving webhook notifications for a customer?
  - id: getFailedWebhookNotifications
    intent: List failed webhook notifications
    question: Which webhook notifications failed to deliver since a given time?
  phrasing_ops: 6
  slug: modulr-integration-notification-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Notifications
  name: Modulr Notification API
  phrasing_intents:
  - id: getPartnerNotification
    intent: Get a partner's notification
    question: What emails or webhooks is a partner notification sent to?
  - id: editPartnerNotification
    intent: Update a partner's notification
    question: How do I deactivate a partner notification or add another email to it?
  - id: getCustomerNotification
    intent: Get a customer's notification
    question: Which emails receive a customer's notification?
  - id: editCustomerNotification
    intent: Update a customer notification
    question: Can I deactivate a customer notification by setting its status?
  - id: getAllPartnerNotifications
    intent: List a partner's notifications
    question: What notifications are set up for a partner?
  - id: addPartnerNotification
    intent: Set up a notification for a partner
    question: How do I get a partner notification ID so I can update it later?
  - id: getAllCustomerNotifications
    intent: List a customer's notifications
    question: What notifications are configured for a customer?
  - id: addCustomerNotification
    intent: Set up a notification for a customer
    question: How do I get a customer notification ID for future updates?
  phrasing_ops: 9
  slug: modulr-notification-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Payment Initiations API from Modulr — 5 operation(s) for payment initiations.
  name: Modulr Payment Initiations API
  phrasing_intents:
  - id: createStandingOrderInitiation
    intent: Start a standing order
    question: How do I set up a recurring standing order from an ASPSP account?
  - id: createPaymentInitiation
    intent: Pay a recipient from an ASPSP account
    question: How do I send a one-off payment to a bank account?
  - id: getStandingOrderInitiation
    intent: Get a standing order initiation request
    question: What are the details of a standing order I initiated?
  - id: getPaymentInitiation
    intent: Get a payment initiation's details
    question: What are the details of a payment initiation I sent?
  - id: getAspsProviders
    intent: List supported ASPSPs
    question: Which banks can I send payments to?
  phrasing_ops: 5
  slug: modulr-payment-initiations-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Payments
  name: Modulr Payments API
  phrasing_intents:
  - id: getPayments
    intent: List payments
    question: Which payments have been made to a particular account?
  - id: sendPayment
    intent: Send a payment
    question: How do I pay a supplier from my account?
  - id: getBatchPayments
    intent: List batch payments
    question: Which batch payments have I submitted?
  - id: submitBatchPayments
    intent: Submit a batch payment
    question: How do I send many payments in one request?
  - id: cancelBatchPayments
    intent: Cancel a batch payment
    question: Can I cancel a batch payment that hasn't been processed yet?
  - id: getBatchPayment
    intent: Get a batch payment
    question: What are the details of a batch payment I submitted?
  phrasing_ops: 6
  slug: modulr-payments-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Restricted access API calls
  name: Modulr Restricted API
  phrasing_intents:
  - id: unsuspendCard
    intent: Unsuspend a card
    question: How do I restore a card that was suspended by the issuer?
  - id: suspendCard
    intent: Suspend a card
    question: How do I temporarily stop a card from accepting new authorisations?
  - id: expireAuthorisation
    intent: Expire an authorisation
    question: How do I cancel an existing authorisation?
  phrasing_ops: 3
  slug: modulr-restricted-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Rules
  name: Modulr Rules API
  phrasing_intents:
  - id: modifyRule
    intent: Edit an account rule
    question: How do I change the configuration of an existing rule on an account?
  - id: createRule
    intent: Create an account rule
    question: How do I set up a new sweep, split or funding rule on an account?
  - id: removeRules
    intent: Delete account rules
    question: How do I remove a rule from an account?
  - id: getRules
    intent: List an account's rules
    question: What rules are set up on an account?
  - id: getRule
    intent: Get one rule type on an account
    question: What are the settings of a specific rule type on an account?
  phrasing_ops: 5
  slug: modulr-rules-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Share secure card details operations
  name: Modulr Share secure card details API
  phrasing_intents:
  - id: getShareSecureCardDetailsById
    intent: Get one share-secure card details token
    question: How do I look up a single share-secure details token for a card?
  - id: updateShareSecureDetails
    intent: Update a share-secure details token
    question: Can I change how many times a share-secure link can be accessed?
  - id: getShareSecureCardDetails
    intent: List share-secure details tokens for a card
    question: Which share-secure details tokens exist for a card?
  - id: createShareSecureDetails
    intent: Share secure card details by email or return
    question: How do I generate a link to share a card's secure details by email?
  - id: deleteShareSecureDetailsCardLink
    intent: Delete all share-secure details for a card
    question: How do I revoke every share-secure details link on a card?
  - id: getShareSecureCardDetailsTokenActivity
    intent: Get access activity for a share token
    question: Who has accessed a share-secure details token and when?
  - id: deleteShareSecureDetails
    intent: Delete a share-secure details token
    question: How do I delete a share-secure details token by its id?
  phrasing_ops: 7
  slug: modulr-share-secure-card-details-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: Operations on Transactions
  name: Modulr Transactions API
  phrasing_intents:
  - id: getTransactionsByAccount
    intent: List an account's transactions
    question: What payments have gone in and out of an account over the last 6 months?
  phrasing_ops: 1
  slug: modulr-transactions-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Variable Recurring Payments API from Modulr — 5 operation(s) for variable recurring payments.
  name: Modulr Variable Recurring Payments API
  phrasing_intents:
  - id: initiateVrpPayment
    intent: Pay a variable recurring amount under an existing consent
    question: How do I make a variable recurring payment using a consent I already have?
  - id: initiateConsentCreation
    intent: Create a variable recurring payment consent
    question: How do I authorise a variable recurring payment to a payee?
  - id: confirmFunds
    intent: Check funds are available before a recurring payment
    question: Can I check funds are available before making a variable recurring payment?
  - id: getVrpPayment
    intent: Get a variable recurring payment
    question: What are the details of a recurring payment I initiated?
  - id: getVrpConsent
    intent: Get a variable recurring payment consent
    question: What limits does a VRP consent have?
  - id: revokeVrpConsent
    intent: Revoke a variable recurring payment consent
    question: How do I stop a recurring payment consent from being used?
  phrasing_ops: 6
  slug: modulr-variable-recurring-payments-api
- baseURL: https://api.modulrfinance.com
  baseurl_source: declared
  description: The Verification of Payee API from Modulr — 1 operation(s) for verification of payee.
  name: Modulr Verification of Payee API
  phrasing_intents:
  - id: createOutboundVop
    intent: Check payee details before a payment
    question: Can I verify a payee's name and IBAN before sending a payment?
  phrasing_ops: 1
  slug: modulr-verification-of-payee-api
artifact_total: 42
asyncapis:
- description: ''
  name: Modulr Webhooks
  slug: modulr-webhooks
collections:
- collection_type: open
  name: Modulr API
  slug: open-modulr-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.modulrfinance.com/newsroom
- group: company
  title: ''
  type: BlogRSS
  url: https://www.modulrfinance.com/newsroom/rss.xml
- group: commercial
  href: https://artifacts.apis.io/modulr/plans/modulr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modulr-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/modulr/capabilities/modulr-capability-edges.yml
  title: Modulr Business Capability Map
  type: CapabilityMap
  url: capabilities/modulr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/modulr/agentic-access/modulr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modulr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/modulr/security/modulr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modulr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/modulr/authentication/modulr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modulr-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.modulrfinance.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://modulr.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://modulr.readme.io/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://modulr.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://modulr.readme.io/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://modulr.readme.io/docs/authentication
- group: docs
  href: https://artifacts.apis.io/modulr/openapi/_original/modulr-api.json
  title: ''
  type: OpenAPI
  url: openapi/_original/modulr-api.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Modulr-finance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/modulr-finance
- group: operate
  title: ''
  type: StatusPage
  url: https://status.modulrfinance.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.modulrfinance.com/knowledge-hub
- group: operate
  title: ''
  type: ChangeLog
  url: https://modulr.readme.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.modulrfinance.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.modulrfinance.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modulrfinance.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/modulr/llms/modulr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modulr-llms.txt
- group: agent
  href: https://artifacts.apis.io/modulr/mcp/modulr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modulr-mcp.yml
- group: build
  href: https://artifacts.apis.io/modulr/mcp/modulr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/modulr-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/modulr/packages/modulr-packages.yml
  title: ''
  type: Packages
  url: packages/modulr-packages.yml
- group: build
  href: https://artifacts.apis.io/modulr/packages/modulr-packages.yml
  title: ''
  type: SDKs
  url: packages/modulr-packages.yml
- group: design
  href: https://artifacts.apis.io/modulr/conventions/modulr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modulr-conventions.yml
- group: design
  href: https://artifacts.apis.io/modulr/conventions/modulr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/modulr-conventions.yml
- group: design
  href: https://artifacts.apis.io/modulr/errors/modulr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modulr-problem-types.yml
- group: build
  href: https://artifacts.apis.io/modulr/errors/modulr-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/modulr-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/modulr/lifecycle/modulr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modulr-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/modulr/sandbox/modulr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/modulr-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/modulr/changelog/modulr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/modulr-changelog.yml
- group: design
  href: https://artifacts.apis.io/modulr/conformance/modulr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modulr-conformance.yml
- group: design
  href: https://artifacts.apis.io/modulr/asyncapi/modulr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/modulr-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/modulr/rate-limits/modulr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modulr-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/modulr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/modulr/overlays/modulr-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modulr-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/modulr/data-model/modulr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modulr-data-model.yml
- group: other
  href: https://artifacts.apis.io/modulr/privacy/modulr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modulr-privacy-policy.yml
created: '2026-07-24'
description: 'Modulr is a United Kingdom-based embedded payments and Banking-as-a-Service platform that lets businesses and software platforms open programmable eMoney accounts and move money automatically via a single API. As a licensed e-money institution and direct participant in the UK Faster Payments and Bacs schemes (with SEPA reach in the EU through its Dutch entity), Modulr provides the underlying accounts, payment rails, card issuing, and Open Banking connectivity that fintechs, payroll providers, lenders, marketplaces, and travel and accounting platforms embed into their own products. Its REST API covers account creation, inbound and outbound payments (including bulk, batch, future-dated and SWIFT international), virtual and physical card issuing, Bacs Direct Debit collection, KYC/KYB customer onboarding, Confirmation of Payee and Verification of Payee, Payment Initiation Services and Variable Recurring Payments under Open Banking, plus a rich webhook notification layer. Modulr
  is API-native: it publishes a genuine public developer portal on ReadMe with reference docs and a downloadable OpenAPI 3.1 definition, and offers a self-serve sandbox.'
finops:
- has_sources: true
  method: derived
  name: Modulr Finops
  primary_unit: payment
  service_category: ''
  slug: modulr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at modulr.readme.io over HTTP; 6 tools listed.
  name: Modulr MCP Server
  slug: modulr
modified: '2026-10-06'
name: Modulr
nav: Providers
network: true
overview: 'Modulr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Access Group API, Accounts API, Async API, and 23 more. Tagged areas include Payments, United Kingdom, Banking as a Service, Embedded Finance, and Payment Processing.


  The Modulr catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Modulr''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, changelog, pricing, and 34 more developer resources.'
plans:
- name: Modulr Plans Pricing
  plan_count: 12
  slug: modulr-plans-pricing
- name: Modulr Price Estimates
  plan_count: 0
  slug: modulr-price-estimates
random_paper: 19
rate_limits:
- limit_count: 2
  name: Modulr Rate Limits
  slug: modulr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Modulr API Rules
  rule_count: 65
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 13
  slug: modulr-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.89
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 60.4
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: UK
      standard: uk-open-banking
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/modulr/modulr-2026-08-07T184038.png
security:
- kind: authentication
  name: Modulr Authentication
  slug: modulr-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Modulr Domain Security
  slug: modulr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Collect via Bacs Direct Debit
  slug: modulr-direct-debit-collection
  url: https://artifacts.apis.io/modulr/skills/modulr-direct-debit-collection.md
- name: Issue and manage a card
  slug: modulr-issue-card
  url: https://artifacts.apis.io/modulr/skills/modulr-issue-card.md
- name: Onboard a customer and make a payment
  slug: modulr-onboard-and-pay
  url: https://artifacts.apis.io/modulr/skills/modulr-onboard-and-pay.md
- name: Verify a payee (CoP / VoP)
  slug: modulr-verify-payee
  url: https://artifacts.apis.io/modulr/skills/modulr-verify-payee.md
- name: Set up and execute a Variable Recurring Payment
  slug: modulr-vrp-payment
  url: https://artifacts.apis.io/modulr/skills/modulr-vrp-payment.md
slug: modulr
tags:
- Payments
- United Kingdom
- Banking as a Service
- Embedded Finance
- Payment Processing
- Account-to-Account
- Open Banking
- Faster Payments
- Card Issuing
- Direct Debit
- Confirmation of Payee
- Variable Recurring Payments
website: https://www.modulrfinance.com/
---
